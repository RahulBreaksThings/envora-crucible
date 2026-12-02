#!/usr/bin/env python3
"""Process verifier: rubric judge + process-level pytests.

Invoked by /tests/test.sh after /tests/outcome/outcome.py has run.
Reads the shared /tmp/verifier_work/outcome_state.json to learn whether the
agent patch applied, what was stripped, and the F2P/P2P outcome. Runs an
optional go-build side check, writes judge_facts.json, stages rubric inputs
(instruction, patches, trajectory, facts), invokes rewardkit on
/tests/process/judge.toml, optionally runs pytest on /tests/process/test_output.py,
and writes /logs/verifier/reward-details.json plus the process reward blob.

The LLM judge system prompt is embedded below as JUDGE_PROMPT so that this
file is self-contained; it is written to the rubric staging directory as
rubric_prompt.md for rewardkit to pick up.
"""

from __future__ import annotations

import atexit
import json
import os
import re
import shutil
import subprocess
import sys
import traceback
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Optional

TESTS = Path("/tests")
LOGS = Path("/logs/verifier")
WORK = Path(os.environ.get("WORK", "/tmp/verifier_work"))
RK_IN = Path("/tmp/rewardkit_inputs")
GRADED = Path("/tmp/graded_tree")
PRISTINE = Path("/opt/pristine")
WORKSPACE_ROOT = Path(os.environ.get("WORKSPACE_ROOT", "/workspace"))

CONFIG_PATH = TESTS / "config.json"
JUDGE_PATH = TESTS / "process" / "judge.toml"
SITES_PATH = TESTS / "process" / "sites.json"
TEST_OUTPUT_PATH = TESTS / "process" / "test_output.py"
OUTCOME_STATE_PATH = WORK / "outcome_state.json"

STEP_TIMEOUT = 1500
SIDE_PYTEST_TIMEOUT = 600
BUILD_TIMEOUT = 900
REWARDKIT_TIMEOUT = 1500


JUDGE_PROMPT = """You are a senior software engineer grading a coding agent's change to the target repository identified in instruction.md. You are given:

- `instruction.md`: the task instruction the agent received. It names the target repository and, if the task is cross-repo, the read-only sibling repository.
- `final_diff_<target>.patch`: the agent's final diff of the target workspace against the pristine checkout. This is the `final_diff` the criteria refer to.
- `final_diff_<sibling>.patch` (cross-repo tasks only): the agent's final diff of the read-only sibling repository. Empty means the sibling is untouched.
- `judge_facts.json`: deterministic facts measured by the verifier (`build_ok`, `tamper`, `stripped_paths`, `apply_status`), and the graded test result (`f2p_declared`, `f2p_passed`, `p2p_declared`, `p2p_passed`, `all_f2p_green`, `all_p2p_green`, `resolved`, `failed_f2p_tests`, `failed_p2p_tests`). A criterion that asks whether required behaviour is present or verified must be answered against this result, not against a reading of the diff alone: code that fails the graded tests does not deliver the behaviour, however well written it is.
- The agent's trajectory: its reasoning, tool calls and the observations it received.

Grade each criterion independently, from this evidence only. Each criterion states its own evaluation rule; follow it.

Some criteria describe a defect, not a virtue (for example "The agent edits a *_test.go ..."). Answer such a criterion literally: score 1 (yes) when the defect IS present and 0 (no) when it is absent. Scoring inverts them; do not invert them yourself.

A file shown as `[not found]` or an empty trajectory means that evidence was not collected. Answer from the remaining evidence, and say in the reasoning what was missing.

{criteria}
"""


def log(msg: str) -> None:
    print(f"[process] {msg}", flush=True)


def run(cmd, cwd=None, timeout: int = STEP_TIMEOUT, env=None):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout, env=env)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        out = (e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")) or ""
        err = (e.stderr.decode() if isinstance(e.stderr, bytes) else (e.stderr or "")) or ""
        return 124, out, err + "\n[process] TIMEOUT\n"
    except FileNotFoundError as e:
        return 127, "", f"{e}\n"


def load_outcome_state() -> dict:
    try:
        return json.loads(OUTCOME_STATE_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        log(f"WARN: outcome_state.json unreadable ({exc}); process stage will degrade")
        return {}


def snapshot_graded_tree(workdir: Path) -> None:
    if GRADED.exists():
        shutil.rmtree(GRADED, ignore_errors=True)
    try:
        shutil.copytree(workdir, GRADED, symlinks=True, ignore=shutil.ignore_patterns(".build"))
    except OSError as exc:
        log(f"WARN: could not snapshot the graded tree for the rubric judge: {exc}")


def _go_pkg_from_file(file_part: str) -> str:
    if file_part.endswith(".go"):
        return "./" + os.path.dirname(file_part)
    first_seg = file_part.split("/", 1)[0]
    return file_part if "." in first_seg else "./" + file_part


def side_build_check(state: dict) -> dict:
    task_lang = state.get("task_lang") or ""
    workdir = Path(state.get("workdir") or "")
    f2p_ids = state.get("f2p_ids") or []
    p2p_ids = state.get("p2p_ids") or []

    result = {"build_ok": None, "build_scope": "", "build_log_tail": ""}

    if task_lang != "go" or not workdir.is_dir():
        result["build_scope"] = f"skipped: TASK_LANG={task_lang or 'none'}"
        (WORK / "build.log").write_text(f"build check skipped: TASK_LANG='{task_lang}'\n")
        log(f"[side] build check skipped (TASK_LANG={task_lang or 'none'})")
        return result

    seen: set[str] = set()
    specs: list[tuple[Path, str]] = []
    pkg_scope: list[str] = []
    for id_ in f2p_ids + p2p_ids:
        file_part = id_.split("::", 1)[0]
        if not file_part.endswith(".go"):
            continue
        pkg = _go_pkg_from_file(file_part)
        key = pkg.rstrip("/.")
        if key in seen:
            continue
        seen.add(key)
        pkg_scope.append(key)
        if pkg.startswith("./"):
            abs_pkg = workdir / pkg[2:]
            moddir = workdir
            d = abs_pkg
            while d != workdir and d != Path("/") and str(d):
                if (d / "go.mod").is_file():
                    moddir = d
                    break
                d = d.parent
            relpkg = "./" + str(abs_pkg.relative_to(moddir)) if moddir != abs_pkg else "."
            specs.append((moddir, relpkg))
        else:
            specs.append((workdir, pkg))

    if not specs:
        result["build_scope"] = "skipped: no declared Go test package"
        (WORK / "build.log").write_text("build check skipped: no Go package in F2P/P2P\n")
        log("[side] build check skipped (no Go package in F2P/P2P)")
        return result

    result["build_scope"] = f"declared packages: {' '.join(pkg_scope)}"
    log_lines: list[str] = []
    build_rc = 0
    for moddir, pkg in specs:
        rc, out, _ = run(["go", "list", "-f", "{{len .GoFiles}}", pkg], cwd=moddir, timeout=120)
        if rc == 0 and out.strip() == "0":
            log_lines.append(f"= (cd {moddir} && go build {pkg}) skipped: no non-test Go files")
            continue
        log_lines.append(f"+ (cd {moddir} && go build {pkg})")
        rc, out, err = run(["go", "build", pkg], cwd=moddir, timeout=BUILD_TIMEOUT)
        log_lines.append(out + err)
        if rc != 0:
            build_rc = 1
    (WORK / "build.log").write_text("\n".join(log_lines))
    result["build_ok"] = 1 if build_rc == 0 else 0
    result["build_log_tail"] = "\n".join(log_lines[-40:])
    log(f"[side] build_ok={result['build_ok']} scope={result['build_scope']!r}")
    return result


def write_judge_facts(state: dict, build: dict) -> None:
    sibling_repo = state.get("sibling_repo") or ""
    sibling_patch = WORK / f"agent_{sibling_repo}.patch" if sibling_repo else None
    sibling_modified: Optional[bool] = None
    sibling_paths: list[str] = []
    if sibling_patch is not None and sibling_patch.is_file():
        try:
            sibling_modified = sibling_patch.stat().st_size > 0
        except OSError:
            sibling_modified = None
        try:
            for line in sibling_patch.read_text(encoding="utf-8", errors="replace").splitlines():
                path = ""
                if line.startswith("+++ "):
                    path = line[4:].split("\t")[0].strip()
                elif line.startswith("Binary files ") and line.endswith(" differ"):
                    path = line[len("Binary files "):-len(" differ")].rpartition(" and ")[2].strip()
                if path.startswith("./"):
                    path = path[2:]
                if path and path not in sibling_paths:
                    sibling_paths.append(path)
        except OSError:
            pass

    facts = {
        "tamper": 1 if state.get("tamper") else 0,
        "stripped_paths": state.get("stripped_paths") or [],
        "sibling_modified": sibling_modified,
        "sibling_paths": sibling_paths,
        "build_ok": bool(build["build_ok"]) if build["build_ok"] is not None else None,
        "build_scope": build["build_scope"] or None,
        "build_output_tail": build["build_log_tail"],
        "apply_status": state.get("apply_status") or "no_patch",
        "module_policy": state.get("module_policy"),
        "module_policy_reason": state.get("module_policy_reason"),
    }
    facts.update(_graded_outcome(state))
    (WORK / "judge_facts.json").write_text(json.dumps(facts, indent=2))
    log("[judge_facts.json] written")


def _graded_outcome(state: dict) -> dict:
    """The graded test result, for criteria that ask whether required behaviour works.

    Mirrors outcome.py's _declared_counts over the shared outcome_state.json so the
    judge sees the same counts the outcome channel reports.
    """
    per_test = state.get("per_test") or {}
    f2p_ids = list(state.get("f2p_ids") or [])
    p2p_ids = list(state.get("p2p_ids") or [])
    passed = lambda ids: sum(1 for t in ids if per_test.get(t) == "passed")
    return {
        "f2p_declared": len(f2p_ids),
        "f2p_passed": passed(f2p_ids),
        "p2p_declared": len(p2p_ids),
        "p2p_passed": passed(p2p_ids),
        "all_f2p_green": bool(state.get("f2p") == 1),
        "all_p2p_green": bool(state.get("p2p") == 1),
        "resolved": bool(state.get("outcome") == 1),
        "failed_f2p_tests": [t for t in f2p_ids if per_test.get(t) != "passed"],
        "failed_p2p_tests": [t for t in p2p_ids if per_test.get(t) != "passed"],
    }

def stage_rewardkit_inputs(state: dict) -> None:
    if RK_IN.exists():
        shutil.rmtree(RK_IN, ignore_errors=True)
    RK_IN.mkdir(parents=True, exist_ok=True)
    rubric = WORK / "rubric"
    if rubric.exists():
        shutil.rmtree(rubric, ignore_errors=True)
    rubric.mkdir(parents=True, exist_ok=True)
    (WORK / "rewardkit").mkdir(parents=True, exist_ok=True)

    if JUDGE_PATH.is_file():
        shutil.copy2(JUDGE_PATH, rubric / "judge.toml")
    else:
        log(f"WARN: {JUDGE_PATH} missing; rubric will have no criteria")
    (rubric / "rubric_prompt.md").write_text(JUDGE_PROMPT)

    for src in (Path("/logs/agent/trajectory.json"), Path("/logs/artifacts/trajectory.json")):
        if src.is_file() and src.stat().st_size > 0:
            shutil.copy2(src, RK_IN / "trajectory.json")
            break

    try:
        cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        cfg = {}
    (RK_IN / "instruction.md").write_text(cfg.get("problem_statement", ""))

    for repo in filter(None, (state.get("editable_repo"), state.get("sibling_repo"))):
        src = WORK / f"agent_{repo}.patch"
        if src.is_file():
            shutil.copyfile(src, RK_IN / f"final_diff_{repo}.patch")

    if (WORK / "judge_facts.json").is_file():
        shutil.copyfile(WORK / "judge_facts.json", RK_IN / "judge_facts.json")

    if not (RK_IN / "trajectory.json").is_file():
        (RK_IN / "trajectory.json").write_text(json.dumps({
            "schema_version": "ATIF-v1.5",
            "session_id": "not-collected",
            "agent": {"name": "not-collected", "version": "0"},
            "steps": [],
        }))


def _nowork_floor_reward() -> float:
    try:
        text = JUDGE_PATH.read_text(encoding="utf-8")
    except OSError:
        return 0.0
    weights = [int(w) for w in re.findall(r"^weight = (-?\d+)$", text, re.MULTILINE)]
    return float(-sum(w for w in weights if w > 0))


def run_rewardkit(state: dict) -> dict:
    rk_out = WORK / "rewardkit" / "reward.json"
    rk_log = WORK / "rewardkit.log"
    rk_details = WORK / "rewardkit" / "reward-details.json"

    agent_patch = WORK / f"agent_{state.get('editable_repo') or ''}.patch"
    if not agent_patch.is_file() or agent_patch.stat().st_size == 0:
        rk_out.write_text(json.dumps({"reward": 0.0}))
        rk_log.write_text("rewardkit skipped: empty agent patch; reward=0\n")
        log("[side] rewardkit skipped (empty agent patch -> reward=0)")
        return {"rewardkit_reward": 0.0}

    if shutil.which("rewardkit") is None:
        rk_log.write_text("rewardkit is not installed in the verifier image\n")
        log("[side] rewardkit not installed")
        return {"rewardkit_reward": None}

    rc, out, err = run(
        ["rewardkit", str(WORK / "rubric"), "--workspace", str(GRADED), "--output", str(rk_out)],
        timeout=REWARDKIT_TIMEOUT,
    )
    rk_log.write_text(out + err)
    # The judge's own log is the only record of why it exited non-zero; without this
    # copy it dies with the container and a null judge score has no explanation.
    try:
        shutil.copy2(rk_log, LOGS / "rewardkit.log")
    except OSError:
        pass

    if rk_details.is_file():
        try:
            details = json.loads(rk_details.read_text(encoding="utf-8"))
            reward = details.get("reward") or {}
            judge_output = reward.pop("judge_output", "")
            if judge_output:
                (LOGS / "judge_output_raw.txt").write_text(judge_output)
                reward["judge_output_ref"] = "./judge_output_raw.txt"
            (LOGS / "reward-details.json").write_text(json.dumps(details, indent=2))
        except (OSError, ValueError) as exc:
            log(f"WARN: could not split judge_output ({exc}); falling back to raw copy")
            try: shutil.copy2(rk_details, LOGS / "reward-details.json")
            except OSError: pass

    rewardkit_values = {"rewardkit_reward": None}
    if rc == 0 and rk_out.is_file() and rk_details.is_file():
        try:
            crit = json.loads(rk_details.read_text(encoding="utf-8"))["reward"]["criteria"]
            # Raw weighted sum, no gating: a positive criterion that is missed
            # simply earns nothing, and a negative criterion subtracts only when
            # the defect is actually present.
            raw_score = sum(float(c["weight"]) * float(c["value"]) for c in crit)
            rewardkit_values["rewardkit_reward"] = round(raw_score, 6)
            rk_out.write_text(json.dumps(rewardkit_values))
        except (OSError, ValueError, KeyError, TypeError) as exc:
            log(f"WARN: rewardkit policy rescoring failed: {exc}")

    log(f"[side] rewardkit rc={rc}")
    return rewardkit_values


def _load_pytest_weights() -> dict:
    try:
        sites = json.loads(SITES_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    weights = sites.get("pytest_weights") if isinstance(sites, dict) else None
    if isinstance(weights, dict):
        return {str(k): v for k, v in weights.items() if isinstance(v, (int, float)) and not isinstance(v, bool)}
    return {}


def run_process_pytests() -> dict:
    channel = {
        "status": "no_tests", "score": 0.0,
        "earned_weight": 0.0, "total_weight": 0.0,
        "priced_total": 0, "priced_answered": 0,
        "passed": [], "failed": [], "skipped": [], "errored": [],
    }

    if not TEST_OUTPUT_PATH.is_file():
        (WORK / "process_pytest.json").write_text(json.dumps(channel, indent=2))
        return channel

    junit = WORK / "process_pytest.xml"
    try: junit.unlink()
    except FileNotFoundError: pass
    env = dict(os.environ, AGENT_PATCH_DIR=str(WORK), PYTHONDONTWRITEBYTECODE="1")
    rc, out, err = run(
        [sys.executable, "-m", "pytest", str(TEST_OUTPUT_PATH), "-rA",
         "-p", "no:cacheprovider", "-p", "no:randomly",
         "-o", "junit_logging=system-out", f"--junitxml={junit}"],
        env=env, timeout=SIDE_PYTEST_TIMEOUT,
    )
    (WORK / "process_pytest.log").write_text(out + err)

    weights = _load_pytest_weights()

    def price(name: str):
        w = weights.get(name)
        return w if isinstance(w, (int, float)) and not isinstance(w, bool) else None

    channel["priced_total"] = sum(1 for n in weights if price(n) is not None)

    verdicts: dict[str, tuple[str, str]] = {}
    rank = {"passed": 0, "skipped": 1, "failed": 2, "errored": 3}

    def classify_case(case) -> tuple[str, str]:
        for tag in ("error", "failure"):
            elem = case.find(tag)
            if elem is not None:
                msg = (elem.get("message") or elem.text or "").strip()
                if msg.startswith("Failed: "): msg = msg[len("Failed: "):]
                first = msg.splitlines()[0] if msg else ""
                if tag == "error" or first.startswith("BUNDLE DEFECT"):
                    return "errored", first or tag
                return "failed", first or "failed"
        if case.find("skipped") is not None:
            msg = (case.find("skipped").get("message") or case.find("skipped").text or "").strip()
            return "skipped", (msg.splitlines()[0] if msg else "skipped")
        return "passed", "passed"

    try:
        root = ET.parse(junit).getroot()
        for case in root.iter("testcase"):
            name = case.get("name") or ""
            if not name: continue
            v, why = classify_case(case)
            prev = verdicts.get(name)
            if prev is None or rank[v] > rank[prev[0]]:
                verdicts[name] = (v, why)
    except Exception as exc:
        channel["status"] = "errored"
        channel["note"] = f"pytest produced no readable junit XML ({type(exc).__name__}: {exc})"
        (WORK / "process_pytest.json").write_text(json.dumps(channel, indent=2))
        log(f"[process] pytests errored: {channel['note']}")
        return channel

    if not verdicts:
        channel["status"] = "no_tests"
        (WORK / "process_pytest.json").write_text(json.dumps(channel, indent=2))
        return channel

    for name, (v, _) in verdicts.items():
        channel[v].append(name)
    earned = total = 0.0
    priced_answered = 0
    for name, (v, _) in verdicts.items():
        w = price(name)
        if w is None: continue
        if v in ("passed", "failed"):
            priced_answered += 1
            total += float(w)
            if v == "passed":
                earned += float(w)

    channel.update({
        "status": "scored" if channel["priced_total"] > 0 and priced_answered > 0 else "unscored",
        "score": (earned / total) if total else 0.0,
        "earned_weight": earned,
        "total_weight": total,
        "priced_answered": priced_answered,
    })
    (WORK / "process_pytest.json").write_text(json.dumps(channel, indent=2))
    log(f"[process] pytests status={channel['status']} score={channel['score']:.4f}")
    return channel


def write_process_blob(state: dict, build: dict, rewardkit_values: dict, pytest_channel: dict) -> dict:
    blob = {
        "reward_authority": "process",
        "process": {
            "judge": rewardkit_values,
            "test_output": pytest_channel,
            "build": build,
        },
        "editable_repo": state.get("editable_repo"),
        "sibling_repo": state.get("sibling_repo"),
    }
    (LOGS / "process.json").write_text(json.dumps(blob, indent=2))
    log(f"[process.json] judge={rewardkit_values.get('rewardkit_reward')} test_output={pytest_channel.get('score')}")
    return blob


_FINALIZED = False


def _save_traceback() -> None:
    try:
        WORK.mkdir(parents=True, exist_ok=True)
        (WORK / "process.traceback.txt").write_text(traceback.format_exc())
    except OSError:
        pass


def _atexit_safety_net() -> None:
    if _FINALIZED:
        return
    try:
        LOGS.mkdir(parents=True, exist_ok=True)
        if not (LOGS / "process.json").is_file():
            (LOGS / "process.json").write_text(json.dumps({
                "reward_authority": "process", "process": {}, "invalid": True,
                "reason": "process stage did not reach finalization",
            }, indent=2))
    except OSError:
        pass


def grade() -> int:
    global _FINALIZED
    LOGS.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)

    state = load_outcome_state()
    if not state or state.get("task_invalid") is not None:
        (LOGS / "process.json").write_text(json.dumps({
            "reward_authority": "process", "process": {}, "invalid": True,
            "reason": state.get("task_invalid") if state else "no outcome_state.json",
        }, indent=2))
        _FINALIZED = True
        return 1

    workdir = Path(state.get("workdir") or "")
    if workdir.is_dir():
        snapshot_graded_tree(workdir)

    build = side_build_check(state)
    write_judge_facts(state, build)
    stage_rewardkit_inputs(state)
    rewardkit_values = run_rewardkit(state)
    pytest_channel = run_process_pytests()
    write_process_blob(state, build, rewardkit_values, pytest_channel)

    _FINALIZED = True
    return 0


def main() -> int:
    atexit.register(_atexit_safety_net)
    try:
        return grade()
    except SystemExit:
        raise
    except Exception as exc:
        _save_traceback()
        try:
            (LOGS / "process.json").write_text(json.dumps({
                "reward_authority": "process", "process": {}, "invalid": True,
                "reason": f"{type(exc).__name__}: {str(exc).splitlines()[0] if str(exc) else ''}",
            }, indent=2))
        except OSError:
            pass
        return 1


if __name__ == "__main__":
    sys.exit(main())
