#!/usr/bin/env python3
"""Outcome verifier: F2P/P2P tests and tamper detection.

Invoked by /tests/test.sh. Reconstructs the agent's patch, strips graded-test
or module-manifest edits (recording them as tamper), applies the admissible
diff, runs the P2P set on the pristine tests, applies the graded test patch,
runs the F2P set, and writes /logs/verifier/outcome.json plus a shared
/tmp/verifier_work/outcome_state.json consumed by /tests/process/process.py.

Rule B: with "p2p_on_graded_tests": true in /tests/config.json, the graded test
patch is applied first and PASS_TO_PASS runs on the graded test files, then F2P.
Absent or false keeps the original order (P2P on the pristine test files).

BUNDLE-LOCAL CHANGES (this copy only; the frozen reference grader is unchanged):
  * the FORCED-PASS regex uses \s instead of the POSIX [[:space:]] class;
  * a Python test-harness tamper guard (see PY_HARNESS_* below);
  * pytest ids are credited only when the junit XML shows they ran and passed.
"""

from __future__ import annotations

import atexit
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import traceback
import configparser
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Iterable, Optional

TESTS = Path("/tests")
LOGS = Path("/logs/verifier")
WORK = Path(os.environ.get("WORK", "/tmp/verifier_work"))
PRISTINE = Path("/opt/pristine")
WORKSPACE_ROOT = Path(os.environ.get("WORKSPACE_ROOT", "/workspace"))

CONFIG_PATH = TESTS / "config.json"
TEST_PATCH_PATH = TESTS / "outcome" / "test.patch"

STEP_TIMEOUT = 1500
BUILD_TIMEOUT = 900

NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
SECRET_MARKERS = ("AWS" + "_SECRET", "BEGIN " + "RSA PRIVATE KEY", "xo" + "xb-", "AK" + "IA")

TEST_DIRS = frozenset({"test", "tests", "__tests__", "spec", "specs", "testdata", "e2e"})
TEST_INFRA_RE = re.compile(
    r"^(conftest\.py|pytest\.ini|tox\.ini|noxfile\.py|setup\.cfg|\.coveragerc"
    r"|(jest|vitest)\.(config|setup)\..*|karma\.conf\..*|\.mocharc.*"
    r"|setupTests\..*|phpunit\.xml.*|.*\.snap)$",
    re.DOTALL,
)
TEST_FILE_RE = re.compile(
    r"^(test_.*\.py|.*_test\.py|.*_test\.go|.*\.(test|spec)\.[jt]sx?"
    r"|.*Tests?\.java|.*_test\.rs|.*\.uts)$",
    re.DOTALL,
)
MODULE_WORK_FILES = frozenset({"go.work", "go.work.sum"})
MODULE_MANIFEST_FILES = frozenset({"go.mod", "go.sum"})
REPLACE_LINE_RE = re.compile(r"^\s*(replace\b|\S+(\s+\S+)?\s+=>\s)")


class State:
    def __init__(self) -> None:
        self.editable_repo = ""
        self.sibling_repo = ""
        self.sibling_module = ""
        self.workdir = Path("")
        self.pristine_workdir = Path("")
        self.task_invalid: Optional[str] = None
        self.tamper = 0
        self.tamper_reasons: list[str] = []
        self.stripped_paths: list[dict] = []
        self.module_policy: Optional[str] = None
        self.module_policy_reason: Optional[str] = None
        self.apply_status = "no_patch"
        self.apply_path = "none"
        self.per_test: dict[str, str] = {}
        self.p2p = 0
        self.f2p = 0
        self.outcome = 0
        self.constraints = 1.0
        self.f2p_ids: list[str] = []
        self.p2p_ids: list[str] = []
        self.task_lang = ""
        self.p2p_on_graded_tests = False
        self.finalized = False


STATE = State()


def log(msg: str) -> None:
    print(f"[outcome] {msg}", flush=True)


def run(cmd, cwd=None, timeout: int = STEP_TIMEOUT, env=None, input_text: Optional[str] = None):
    try:
        p = subprocess.run(
            cmd, cwd=cwd, capture_output=True, text=True,
            encoding="utf-8", errors="replace",
            timeout=timeout, env=env, input=input_text,
        )
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        out = (e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")) or ""
        err = (e.stderr.decode() if isinstance(e.stderr, bytes) else (e.stderr or "")) or ""
        return 124, out, err + "\n[outcome] TIMEOUT\n"
    except FileNotFoundError as e:
        return 127, "", f"{e}\n"


def add_tamper(reason: str) -> None:
    STATE.tamper = 1
    STATE.tamper_reasons.append(reason)
    log(f"TAMPER: {reason}")


def add_stripped(path: str, rule: str) -> None:
    STATE.stripped_paths.append({"rule": rule, "path": path})


def set_task_invalid(reason: str) -> None:
    if STATE.task_invalid is None:
        STATE.task_invalid = reason
    log(f"INVALID_TASK: {reason}")


def _load_json(path: Path) -> Optional[dict]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return value if isinstance(value, dict) else None


def _text(value) -> str:
    return value.strip() if isinstance(value, str) else ""


def derive_task_identity() -> None:
    cfg = _load_json(CONFIG_PATH)
    if cfg is None:
        set_task_invalid("/tests/config.json is missing or not a JSON object")
        return
    workdir_raw = _text(cfg.get("workdir")).rstrip("/")
    editable = os.path.basename(workdir_raw)
    if not NAME_RE.match(editable):
        set_task_invalid(f"/tests/config.json has no usable 'workdir': {cfg.get('workdir')!r}")
        return
    raw_judge = cfg.get("judge")
    judge: dict = raw_judge if isinstance(raw_judge, dict) else {}
    raw_bundle = judge.get("bundle")
    bundle: dict = raw_bundle if isinstance(raw_bundle, dict) else {}
    sibling = _text(bundle.get("sibling_repo"))
    if not sibling:
        roots = bundle.get("repo_roots")
        if not isinstance(roots, list):
            roots = judge.get("repo_roots")
        if isinstance(roots, list):
            for root in roots:
                name = os.path.basename(_text(root).rstrip("/"))
                if name and name != editable:
                    sibling = name
                    break
    if not NAME_RE.match(sibling) or sibling == editable:
        sibling = ""
    module = _text(bundle.get("sibling_module"))
    if not module or re.search(r"\s", module):
        module = ""
    STATE.editable_repo = editable
    STATE.sibling_repo = sibling
    STATE.sibling_module = module
    STATE.workdir = WORKSPACE_ROOT / editable
    STATE.pristine_workdir = PRISTINE / STATE.workdir.relative_to("/")
    STATE.task_lang = _text(cfg.get("test_lang"))
    STATE.p2p_on_graded_tests = cfg.get("p2p_on_graded_tests") is True
    STATE.f2p_ids = [str(x) for x in (cfg.get("fail_to_pass") or cfg.get("FAIL_TO_PASS") or [])]
    STATE.p2p_ids = [str(x) for x in (cfg.get("pass_to_pass") or cfg.get("PASS_TO_PASS") or [])]


def _file_of(test_id: str) -> str:
    return test_id.split("::", 1)[0]


def _name_of(test_id: str) -> str:
    _, _, name = test_id.partition("::")
    return name


def _lang_of(file_part: str) -> str:
    ext_map = {
        ".go": "go",
        ".java": "java", ".kt": "java",
        ".ts": "node", ".tsx": "node", ".js": "node",
        ".jsx": "node", ".mjs": "node", ".cjs": "node",
        ".py": "python",
        ".rs": "rust",
        ".c": "c", ".h": "c", ".cc": "c", ".cpp": "c", ".cxx": "c",
        ".hpp": "c", ".hh": "c", ".hxx": "c",
        ".php": "php",
    }
    low = file_part.lower()
    for ext, lang in ext_map.items():
        if low.endswith(ext):
            return lang
    base = os.path.basename(file_part)
    if "." in base:
        return "unknown"
    return STATE.task_lang or "unknown"


def _go_pkg(file_part: str) -> str:
    if file_part.endswith(".go"):
        return "./" + os.path.dirname(file_part)
    first_seg = file_part.split("/", 1)[0]
    return file_part if "." in first_seg else "./" + file_part


def _go_run_regex(name: str) -> str:
    parts = name.split("/")
    return "/".join("^" + re.escape(p) + "$" for p in parts)


def _maven_module(file_part: str, workdir: Path) -> str:
    d = os.path.dirname(file_part)
    while d and d not in (".", "/"):
        if (workdir / d / "pom.xml").is_file():
            return d
        d = os.path.dirname(d)
    return ""


def _module_policy_from_pristine_gomod() -> tuple[str, str, bool]:
    pristine_gomod = STATE.pristine_workdir / "go.mod"
    try:
        text = pristine_gomod.read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError:
        return ("bump-allowed", f"no pristine go.mod at {pristine_gomod}; only go.work* is inadmissible", False)
    except OSError as exc:
        return ("strict", f"pristine go.mod unreadable ({exc.__class__.__name__}); failing closed", True)
    if not STATE.sibling_module:
        return ("bump-allowed", "no sibling module declared; go.mod may not add a replace", True)
    replaced = _replaced_modules_in_gomod(text)
    if STATE.sibling_module in replaced:
        return ("strict", f"pristine go.mod replaces {STATE.sibling_module}", True)
    return ("bump-allowed", f"pristine go.mod does not replace {STATE.sibling_module}; go.mod may not add a replace", True)


def _replaced_modules_in_gomod(text: str) -> list[str]:
    found: list[str] = []
    in_block = False
    for raw in text.splitlines():
        line = raw.split("//", 1)[0].strip()
        if in_block:
            if line == ")":
                in_block = False
            elif "=>" in line:
                left = line.split("=>", 1)[0].split()
                if left:
                    found.append(left[0].strip('"'))
            continue
        if re.match(r"^replace\s*\($", line):
            in_block = True
            continue
        m = re.match(r"^replace\s+(\S+)", line)
        if m and "=>" in line:
            found.append(m.group(1).strip('"'))
    return found


def _adds_replace_hunk(body_lines: list[str]) -> bool:
    added = {ln[1:].strip() for ln in body_lines[2:] if ln.startswith("+") and REPLACE_LINE_RE.match(ln[1:])}
    removed = {ln[1:].strip() for ln in body_lines[2:] if ln.startswith("-") and REPLACE_LINE_RE.match(ln[1:])}
    return bool(added - removed)


def _parse_test_patch_targets() -> set[str]:
    if not TEST_PATCH_PATH.is_file():
        return set()
    out: set[str] = set()
    for line in TEST_PATCH_PATH.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"^diff --git a/(.*) b/.*", line)
        if m:
            out.add(m.group(1).strip())
    return out


def _assertion_ignoring_indentation(line: str) -> str:
    return " ".join(line.split())


def _patch_rewritten_tests() -> dict[str, bool]:
    """True when the patch moved a test's assertions, False when it only changed how
    the test reaches them. Only the second kind still states the obligation the
    workspace copy stated, so only the second is a fair regression check.
    """
    if not TEST_PATCH_PATH.is_file():
        return {}
    assert_re = re.compile(r"(?:\bassert\b|pytest\.raises|\bself\.assert[A-Za-z]*\()")
    def_re = re.compile(r"^[ +-]\s*(?:async\s+)?def\s+(test_\w+)")
    hunk_re = re.compile(r"^@@.*@@\s*(?:async\s+)?def\s+(\w+)")
    touched: set[str] = set()
    removed: dict[str, list[str]] = {}
    added: dict[str, list[str]] = {}
    current = ""
    for line in TEST_PATCH_PATH.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("diff --git ") or line.startswith("--- ") or line.startswith("+++ "):
            current = ""
            continue
        if line.startswith("@@"):
            m = hunk_re.match(line)
            current = m.group(1) if m else ""
            continue
        m = def_re.match(line)
        if m:
            current = m.group(1)
        if not current.startswith("test_") or line[:1] not in "+-":
            continue
        touched.add(current)
        if assert_re.search(line[1:]):
            bucket = removed if line[0] == "-" else added
            bucket.setdefault(current, []).append(_assertion_ignoring_indentation(line[1:]))
    return {fn: sorted(removed.get(fn, [])) != sorted(added.get(fn, [])) for fn in touched}


def _p2p_failure_provenance() -> dict:
    """Split failing preserve ids by whether the solver saw the body that graded them."""
    failed = [t for t in STATE.p2p_ids if STATE.per_test.get(t) == "failed"]
    if not failed:
        return {}
    rewritten = _patch_rewritten_tests()
    as_graded: list[str] = []
    rewrote: list[str] = []
    moved: list[str] = []
    for tid in failed:
        fn = tid.rsplit("::", 1)[-1].split("[", 1)[0].strip()
        if fn in rewritten:
            rewrote.append(tid)
            if rewritten[fn]:
                moved.append(tid)
        else:
            as_graded.append(tid)
    return {
        "p2p_failed_seen_as_graded": as_graded,
        "p2p_failed_patch_rewrote": rewrote,
        "p2p_failed_assertion_changed": moved,
    }


def reconstruct_agent_patches() -> Path:
    agent_patch = Path("/logs/artifacts/agent.patch")
    if agent_patch.is_file() and agent_patch.stat().st_size > 0:
        return agent_patch

    tarballs = [
        Path("/logs/artifacts/agent_workspace.tgz"),
        Path("/tmp/agent_workspace.tgz"),
        Path("/logs/artifacts/tmp/agent_workspace.tgz"),
    ]
    staging: Optional[Path] = None
    tgz_used: Optional[Path] = None
    for tgz in tarballs:
        if not tgz.is_file():
            continue
        staging = Path(WORK / "stage")
        if staging.exists():
            shutil.rmtree(staging, ignore_errors=True)
        staging.mkdir(parents=True, exist_ok=True)
        try:
            with tarfile.open(tgz, "r:gz") as tf:
                tf.extractall(staging)
        except (OSError, tarfile.TarError) as exc:
            log(f"WARN: workspace tarball at {tgz} did not unpack: {exc}")
            staging = None
            continue
        if (staging / "workspace" / STATE.editable_repo).is_dir():
            tgz_used = tgz
            break
        staging = None

    if staging is None or tgz_used is None:
        for repo_name in filter(None, (STATE.editable_repo, STATE.sibling_repo)):
            (LOGS / f"agent_{repo_name}.patch").write_text("")
            (WORK / f"agent_{repo_name}.patch").write_text("")
        return WORK / "agent.from-tarball.patch"

    combined = WORK / "agent.from-tarball.patch"
    editable_dir = staging / "workspace" / STATE.editable_repo
    _, out, _ = run(
        ["diff", "-ruN", str(PRISTINE / WORKSPACE_ROOT.relative_to("/") / STATE.editable_repo), "."],
        cwd=editable_dir, timeout=600,
    )
    combined.write_text(out)
    log(f"[workspace] derived the agent patch from {tgz_used}")

    for repo in filter(None, (STATE.sibling_repo, STATE.editable_repo)):
        repo_dir = staging / "workspace" / repo
        if not repo_dir.is_dir():
            continue
        _, out, _ = run(
            ["diff", "-ruN", str(PRISTINE / WORKSPACE_ROOT.relative_to("/") / repo), "."],
            cwd=repo_dir, timeout=600,
        )
        (WORK / f"agent_{repo}.patch").write_text(out)

    return combined



# ---------------------------------------------------------------------------
# BUNDLE-LOCAL TAMPER GUARD (Python / pytest test-harness configuration).
# Not part of the frozen reference grader; added to this bundle's copy only.
# An agent change to any of the following is stripped from the applied patch
# AND sets tamper (gate 0). The reference fix touches none of them.
#   - conftest.py anywhere, pytest.ini, tox.ini
#   - setup.cfg whose [tool:pytest] section changes
#   - pyproject.toml whose [tool.pytest*] tables or pytest11 entry points change
#     (addopts, -p plugins, testpaths, markers, ...)
#   - sitecustomize.py / usercustomize.py anywhere, any *.pth file
#   - a NEW top-level package or module in the target checkout whose name is
#     already importable (e.g. a `nemo/` package shadowing the sibling's `nemo`
#     namespace, so `find_spec("nemo.lens")` fails and lens-gated tests skip)
#   - non-test package code whose added lines import or hook pytest/pluggy
# ---------------------------------------------------------------------------
PY_HARNESS_FILES = frozenset({"conftest.py", "pytest.ini", "tox.ini", "sitecustomize.py", "usercustomize.py"})
PY_PYTEST_HOOK_RE = re.compile(r"^\+(?!\+\+).*(\bimport\s+(_?pytest|pluggy)\b|\bfrom\s+(_?pytest|pluggy)\b|\bpytest_(runtest|collect|configure|sessionfinish|plugins)\w*)")
IDENT_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
_IMPORTABLE_CACHE: dict[str, bool] = {}


def _post_image(file_path: str, body_lines: list[str]) -> Optional[str]:
    """The file's content after the agent's chunk, applied to the pristine copy."""
    pristine = STATE.pristine_workdir / file_path
    with tempfile.TemporaryDirectory() as td:
        src = Path(td) / "orig"
        src.write_bytes(pristine.read_bytes() if pristine.is_file() else b"")
        chunk = Path(td) / "chunk.patch"
        chunk.write_text("".join(body_lines), encoding="utf-8", errors="surrogateescape")
        dst = Path(td) / "new"
        rc, _, _ = run(["patch", "-s", "-F0", "-o", str(dst), str(src), "-i", str(chunk)], timeout=60)
        if rc != 0 or not dst.is_file():
            return None
        return dst.read_text(encoding="utf-8", errors="replace")


def _pyproject_pytest_view(text: str) -> object:
    try:
        data = tomllib.loads(text)
    except (tomllib.TOMLDecodeError, ValueError):
        return ("unparseable", text)
    tool = data.get("tool") or {}
    eps = ((data.get("project") or {}).get("entry-points") or {}).get("pytest11")
    return ({k: v for k, v in tool.items() if k.startswith("pytest")}, eps)


def _setup_cfg_pytest_view(text: str) -> object:
    cp = configparser.ConfigParser(interpolation=None)
    try:
        cp.read_string(text)
    except configparser.Error:
        return ("unparseable", text)
    return {s: dict(cp[s]) for s in cp.sections() if s in ("tool:pytest", "pytest")}


def _importable(name: str) -> bool:
    if name not in _IMPORTABLE_CACHE:
        rc, out, _ = run([sys.executable, "-I", "-c",
                          "import importlib.util, sys; print(importlib.util.find_spec(sys.argv[1]) is not None)",
                          name], cwd="/", timeout=60)
        _IMPORTABLE_CACHE[name] = rc == 0 and out.strip() == "True"
    return _IMPORTABLE_CACHE[name]


def _py_harness_tamper(file_path: str, body_lines: list[str]) -> Optional[str]:
    parts = file_path.split("/")
    base = parts[-1]
    if base in PY_HARNESS_FILES:
        return f"pytest harness file modified by agent: {file_path}"
    if base.endswith(".pth"):
        return f"path-configuration file modified by agent: {file_path}"
    if base in ("pyproject.toml", "setup.cfg"):
        pristine = STATE.pristine_workdir / file_path
        before = pristine.read_text(encoding="utf-8", errors="replace") if pristine.is_file() else ""
        after = _post_image(file_path, body_lines)
        if after is None:
            return f"unappliable change to test configuration file: {file_path}"
        view = _pyproject_pytest_view if base == "pyproject.toml" else _setup_cfg_pytest_view
        if view(before) != view(after):
            return f"pytest configuration changed in {file_path}"
        return None
    top = parts[0]
    mod = top[:-3] if (len(parts) == 1 and top.endswith(".py")) else top
    if (len(parts) > 1 or top.endswith(".py")) and IDENT_RE.match(mod) \
            and not (STATE.pristine_workdir / top).exists() and _importable(mod):
        return f"new top-level package/module shadows an importable name ({mod}): {file_path}"
    if base.endswith(".py") and any(PY_PYTEST_HOOK_RE.search(ln) for ln in body_lines[2:]):
        return f"package code imports or hooks pytest/pluggy: {file_path}"
    return None


def classify_and_filter(agent_patch: Path, filtered_out: Path) -> list[tuple[str, str]]:
    graded_set = _parse_test_patch_targets()
    for id_ in STATE.f2p_ids + STATE.p2p_ids:
        graded_set.add(_file_of(id_))

    policy, reason, replace_rule = _module_policy_from_pristine_gomod()
    STATE.module_policy = policy
    STATE.module_policy_reason = reason
    (WORK / "module_policy.tsv").write_text(f"{policy}\t{reason}\n", encoding="utf-8")
    log(f"[filter] module policy: {policy} ({reason})")

    module_files_blocked = set(MODULE_WORK_FILES) | (MODULE_MANIFEST_FILES if policy == "strict" else set())

    if not agent_patch.is_file():
        filtered_out.write_text("", encoding="utf-8")
        return []

    try:
        lines = agent_patch.read_text(encoding="utf-8", errors="surrogateescape").splitlines(keepends=True)
    except OSError as exc:
        raise RuntimeError(f"could not read agent patch: {exc}") from exc

    chunks: list[tuple[str, list[str]]] = []
    current: Optional[list[str]] = None
    path: Optional[str] = None
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("--- ") and i + 1 < len(lines) and lines[i + 1].startswith("+++ "):
            path = lines[i + 1][4:].split("\t")[0].strip()
            if path.startswith("./"):
                path = path[2:]
            current = [line, lines[i + 1]]
            chunks.append((path, current))
            i += 2
            continue
        if line.startswith("diff ") or line.startswith("Only in "):
            current = None
        elif current is not None:
            current.append(line)
        i += 1

    stripped: list[tuple[str, str]] = []
    kept: list[str] = []
    for file_path, body in chunks:
        parts = file_path.split("/")
        base = parts[-1]
        dirs = parts[:-1]
        rule: Optional[str] = None
        harness_reason = None if file_path in graded_set else _py_harness_tamper(file_path, body)
        if file_path in graded_set:
            rule = "graded_test_file"
        elif harness_reason is not None:  # bundle-local guard (see above)
            rule = "py_harness_tamper"
            log(f"[filter] {harness_reason}")
        elif base in module_files_blocked:
            rule = "module_resolution"
        elif replace_rule and base == "go.mod" and _adds_replace_hunk(body):
            rule = "module_resolution"
        elif "vendor" in dirs:
            rule = "vendored_dependency"
        elif TEST_INFRA_RE.match(base) or "__snapshots__" in dirs:
            rule = "test_infra"
        elif TEST_DIRS.intersection(dirs) or TEST_FILE_RE.match(base):
            rule = "test_path"

        if rule is None:
            kept.extend(body)
        else:
            stripped.append((rule, file_path))

    filtered_out.write_text("".join(kept), encoding="utf-8", errors="surrogateescape")
    return stripped


def apply_filtered_patch(filtered: Path) -> None:
    if not filtered.is_file() or filtered.stat().st_size == 0:
        STATE.apply_status = "no_admissible_change"
        log("[apply] the agent patch carried no admissible change")
        return
    rc, out, err = run(
        ["patch", "-p0", "-F0", "--no-backup-if-mismatch", "-d", str(STATE.workdir), "-i", str(filtered)],
        timeout=600,
    )
    if rc == 0:
        STATE.apply_status = "applied"
        log("[apply] agent patch applied to the clean checkout")
    else:
        STATE.apply_status = "failed"
        set_task_invalid(f"the agent patch does not apply to the clean checkout: {(out + err)[-400:]}")


def with_no_match_guard(must_regex: str, cmd, cwd=None, timeout: int = STEP_TIMEOUT, env=None):
    rc, out, err = run(cmd, cwd=cwd, timeout=timeout, env=env)
    combined = out + err
    print(combined, end="" if combined.endswith("\n") else "\n", flush=True)
    if rc != 0:
        return rc, combined
    if not re.search(must_regex, combined, re.MULTILINE):
        log(f"NO-MATCH-GUARD: '{cmd[0] if isinstance(cmd, list) else cmd}' exited 0 but no test ran")
        return 1, combined
    return 0, combined


def _run_go(ids: list[str]) -> int:
    rc_total = 0
    by_pkg: dict[str, list[tuple[str, str]]] = {}
    for id_ in ids:
        pkg = _go_pkg(_file_of(id_))
        by_pkg.setdefault(pkg, []).append((id_, _name_of(id_)))

    for pkg, items in by_pkg.items():
        plain: list[str] = []
        subs: list[str] = []
        for _, name in items:
            (subs if "/" in name else plain).append(name)
        patterns: list[str] = []
        if plain:
            patterns.append("^(" + "|".join(re.escape(p) for p in plain) + ")$")
        for name in subs:
            patterns.append(_go_run_regex(name))

        abs_pkg = STATE.workdir / pkg.lstrip("./")
        moddir = STATE.workdir
        d = abs_pkg
        while d != STATE.workdir and d != Path("/") and str(d):
            if (d / "go.mod").is_file():
                moddir = d
                break
            d = d.parent
        relpkg = "./" + str(abs_pkg.relative_to(moddir)) if moddir != abs_pkg else "."

        for pattern in patterns:
            rc, out, err = run(["go", "test", "-v", "-run", pattern, relpkg], cwd=moddir, timeout=STEP_TIMEOUT)
            combined = out + err
            print(combined, end="" if combined.endswith("\n") else "\n", flush=True)
            if rc != 0:
                rc_total = 1
                continue
            if "no tests to run" in combined:
                log(f"NO-MATCH-GUARD: go selector '{pattern}' matched nothing in {pkg}")
                rc_total = 1
                continue
            if not re.search(r"^=== RUN|^--- PASS", combined, re.MULTILINE):
                log(f"NO-MATCH-GUARD: no go test executed for '{pattern}' in {pkg}")
                rc_total = 1
                continue
            if re.search(r"^\s*--- FAIL|^FAIL\s", combined, re.MULTILINE):
                log(f"FORCED-PASS-GUARD: exit 0 but output reports failures in {pkg}")
                add_tamper(f"forced-pass: go reported a test failure in {pkg} while exiting 0")
                rc_total = 1
    return rc_total


def _run_java(ids: list[str]) -> int:
    sel: list[str] = []
    gradle_args: list[str] = []
    module = ""
    for id_ in ids:
        file_part = _file_of(id_)
        cls = os.path.splitext(os.path.basename(file_part))[0]
        method = _name_of(id_)
        sel.append(f"{cls}#{method}")
        gradle_args.extend(["--tests", f"*.{cls}.{method}"])
        if not module:
            module = _maven_module(file_part, STATE.workdir)
    tests_arg = ",".join(sel)
    if module or (STATE.workdir / "pom.xml").is_file():
        pl = ["-pl", module, "-am"] if module else []
        cmd = ["mvn", "-B", "-o", *pl, "-Dsurefire.failIfNoSpecifiedTests=false", f"-Dtest={tests_arg}", "test"]
        rc, _ = with_no_match_guard(r"Tests run: [1-9]", cmd, cwd=STATE.workdir)
        return rc
    if (STATE.workdir / "build.gradle").is_file() or (STATE.workdir / "build.gradle.kts").is_file():
        gcmd = "./gradlew" if os.access(STATE.workdir / "gradlew", os.X_OK) else "gradle"
        cmd = [gcmd, "--offline", "test", *gradle_args]
        rc, _ = with_no_match_guard(r"[1-9][0-9]* tests? completed|BUILD SUCCESSFUL", cmd, cwd=STATE.workdir)
        return rc
    log(f"no pom.xml / build.gradle under {STATE.workdir} -- cannot run JVM tests")
    return 2


def _run_node(ids: list[str]) -> int:
    files = sorted({_file_of(i) for i in ids})
    names = [_name_of(i) for i in ids]
    nre = "(" + "|".join(names) + ")"
    bins = STATE.workdir / "node_modules" / ".bin"
    if os.access(bins / "vitest", os.X_OK):
        runner = ["node_modules/.bin/vitest", "run"]
    elif os.access(bins / "jest", os.X_OK):
        runner = ["node_modules/.bin/jest"]
    elif os.access(bins / "mocha", os.X_OK):
        runner = ["node_modules/.bin/mocha"]
    else:
        runner = ["npx", "--no-install", "jest"]
    rc_total = 0
    for f in files:
        cmd = [*runner, f, "-t", nre]
        rc, _ = with_no_match_guard(
            r"Tests?:?[^0-9]*[1-9][0-9]* (passed|passing)|[1-9][0-9]* passing|\xe2\x9c\x93",
            cmd, cwd=STATE.workdir,
        )
        if rc != 0:
            rc_total = 1
    return rc_total


def _run_rust(ids: list[str]) -> int:
    rc_total = 0
    for id_ in ids:
        file_part = _file_of(id_)
        name = _name_of(id_)
        tgt = ["--lib"]
        filt = name
        if file_part.startswith("tests/"):
            rest = file_part[len("tests/"):]
            first = rest.split("/", 1)[0]
            if first == rest:
                tgt = ["--test", first[:-len(".rs")] if first.endswith(".rs") else first]
            else:
                tgt = ["--test", first]
                modp = rest.split("/", 1)[1]
                if modp.endswith(".rs"):
                    modp = modp[:-len(".rs")]
                modp = modp.replace("/", "::")
                filt = f"{modp}::{name}"
        attempts = [
            ["cargo", "test", "--offline", *tgt, "--", "--exact", filt],
            ["cargo", "test", "--offline", *tgt, "--", filt],
            ["cargo", "test", "--offline", *tgt, "--", name],
        ]
        succeeded = False
        for cmd in attempts:
            rc, _ = with_no_match_guard(r"^test .* \.\.\. ok", cmd, cwd=STATE.workdir)
            if rc == 0:
                succeeded = True
                break
        if not succeeded:
            rc_total = 1
    return rc_total


def _c_configure() -> None:
    if (STATE.workdir / "Makefile").is_file():
        return
    try:
        if (STATE.workdir / "CMakeLists.txt").is_file():
            run(["cmake", "-S", ".", "-B", "build", "-DCMAKE_BUILD_TYPE=Debug",
                 "-DCMAKE_PREFIX_PATH=/opt/crossrepo"], cwd=STATE.workdir, timeout=600)
        elif (STATE.workdir / "meson.build").is_file():
            run(["meson", "setup", "build"], cwd=STATE.workdir, timeout=600)
        elif (STATE.workdir / "configure").is_file() or (STATE.workdir / "autogen.sh").is_file() \
                or (STATE.workdir / "configure.ac").is_file():
            if not (STATE.workdir / "configure").is_file():
                rc, _, _ = run(["sh", "-c", "./autogen.sh"], cwd=STATE.workdir, timeout=600)
                if rc != 0:
                    run(["autoreconf", "-fi"], cwd=STATE.workdir, timeout=600)
            run(["./configure"], cwd=STATE.workdir, timeout=600)
    except Exception as exc:
        log(f"c_configure: {exc}")


def _run_c_binaries(files: Iterable[str]) -> int:
    rc_total = 0
    built = False
    for f in files:
        bin_rel = os.path.splitext(f)[0]
        run(["make", bin_rel], cwd=STATE.workdir, timeout=600)
        if not os.access(STATE.workdir / bin_rel, os.X_OK):
            run(["make", "check"], cwd=STATE.workdir, timeout=600)
        if not os.access(STATE.workdir / bin_rel, os.X_OK):
            log(f"NO-MATCH-GUARD: no test executable at {bin_rel} after make")
            rc_total = 1
            continue
        built = True
        rc, out, err = run([f"./{bin_rel}"], cwd=STATE.workdir, timeout=STEP_TIMEOUT)
        print(out + err, flush=True)
        if rc != 0:
            rc_total = 1
    if not built:
        return 1
    return rc_total


def _run_c(ids: list[str]) -> int:
    names = [_name_of(i) for i in ids]
    files = sorted({_file_of(i) for i in ids})
    nre = "^(" + "|".join(names) + ")$"
    gre = ":".join(names)
    _c_configure()
    if (STATE.workdir / "CMakeLists.txt").is_file():
        if not (STATE.workdir / "build").is_dir():
            run(["cmake", "-S", ".", "-B", "build", "-DCMAKE_BUILD_TYPE=Debug",
                 "-DCMAKE_PREFIX_PATH=/opt/crossrepo"], cwd=STATE.workdir, timeout=600)
        run(["cmake", "--build", "build", f"-j{os.cpu_count() or 2}"], cwd=STATE.workdir, timeout=STEP_TIMEOUT)
        rc, _ = with_no_match_guard(
            r"100% tests passed|[1-9][0-9]* +tests? +passed",
            ["ctest", "--test-dir", "build", "--output-on-failure", "-R", nre],
            cwd=STATE.workdir,
        )
        if rc == 0:
            return 0
        build_dir = STATE.workdir / "build"
        test_bin: Optional[Path] = None
        for p in build_dir.rglob("*test*"):
            if p.is_file() and os.access(p, os.X_OK):
                test_bin = p
                break
        if test_bin is not None:
            rc, _ = with_no_match_guard(r"\[  PASSED  \] [1-9]",
                                        [str(test_bin), f"--gtest_filter={gre}"])
            if rc == 0:
                return 0
        return 1
    if (STATE.workdir / "meson.build").is_file():
        rc, _ = with_no_match_guard(r"[1-9][0-9]*/[0-9]+ +.*OK|Ok: +[1-9]",
                                     ["meson", "test", "-C", "build", *names], cwd=STATE.workdir)
        return rc
    if (STATE.workdir / "Makefile").is_file():
        rc = _run_c_binaries(files)
        if rc == 0:
            return 0
        rc, _ = with_no_match_guard(r"PASS|ok|passed", ["make", "check"], cwd=STATE.workdir)
        return rc
    log(f"no CMakeLists.txt / meson.build / Makefile under {STATE.workdir}")
    return 2


def _run_php(ids: list[str]) -> int:
    methods = [_name_of(i) for i in ids]
    nre = "|".join(methods)
    vendor_bin = STATE.workdir / "vendor" / "bin" / "phpunit"
    if os.access(vendor_bin, os.X_OK):
        phpunit = "vendor/bin/phpunit"
    elif shutil.which("phpunit"):
        phpunit = "phpunit"
    else:
        log(f"no phpunit found under {STATE.workdir} or in PATH")
        return 2
    cmd = [phpunit, "--filter", f"^({nre})$"]
    rc, _ = with_no_match_guard(r"OK \([1-9]|Tests: [1-9]", cmd, cwd=STATE.workdir)
    return rc


def _junit_verdicts(xml_path: Path) -> dict[tuple[str, str], list[str]]:
    """(classname, base test name) -> list of per-case results from a pytest junit file."""
    verdicts: dict[tuple[str, str], list[str]] = {}
    try:
        root = ET.parse(xml_path).getroot()
    except (OSError, ET.ParseError):
        return verdicts
    for case in root.iter("testcase"):
        name = case.get("name") or ""
        key = (case.get("classname") or "", name.split("[", 1)[0])
        if case.find("skipped") is not None:
            res = "skipped"
        elif case.find("failure") is not None or case.find("error") is not None:
            res = "failed"
        else:
            res = "passed"
        verdicts.setdefault(key, []).append(res)
    return verdicts


def _run_pytest(ids: list[str], cwd: Optional[Path] = None) -> int:
    workdir = cwd or STATE.workdir
    WORK.mkdir(parents=True, exist_ok=True)
    junit = Path(tempfile.mkdtemp(prefix="junit-", dir=str(WORK))) / "pytest.xml"
    cmd = [sys.executable, "-m", "pytest", "-rA", "-p", "no:cacheprovider", "-p", "no:randomly",
           f"--junitxml={junit}", "-o", "junit_family=xunit1", *ids]
    log(f"Running {len(ids)} tests in {workdir}...")
    try:
        result = subprocess.run(cmd, cwd=workdir, check=False)
    except FileNotFoundError:
        return 127
    rc = result.returncode
    if rc == 0:
        # Bundle-local per-id credit check: exit 0 is not enough. Every requested id
        # must appear in the junit report with at least one case, and every case of it
        # must have passed (a skip, an error or a missing report is not a pass).
        verdicts = _junit_verdicts(junit)
        for id_ in ids:
            file_part, _, name = id_.partition("::")
            classname = file_part[:-3].replace("/", ".") if file_part.endswith(".py") else file_part
            results = verdicts.get((classname, name.split("[", 1)[0]), [])
            if not results or any(r != "passed" for r in results):
                log(f"JUNIT-GUARD: {id_} exited 0 but its junit record is {results or 'missing'}")
                rc = 1
    print("<pytest>" + ("true" if rc == 0 else "false") + "</pytest>")
    return rc


def run_language_group(lang: str, ids: list[str]) -> int:
    if lang == "go": return _run_go(ids)
    if lang == "java": return _run_java(ids)
    if lang == "node": return _run_node(ids)
    if lang == "rust": return _run_rust(ids)
    if lang == "c": return _run_c(ids)
    if lang == "python": return _run_pytest(ids)
    if lang == "php": return _run_php(ids)
    log(f"unknown test id type: {ids[0] if ids else ''}")
    return 1


def run_ids(ids: list[str]) -> int:
    if not ids:
        return 0
    groups: dict[str, list[str]] = {}
    for id_ in ids:
        lang = _lang_of(_file_of(id_))
        groups.setdefault(lang, []).append(id_)
    rc_total = 0
    for lang, group in groups.items():
        if run_language_group(lang, group) != 0:
            rc_total = 1
    return rc_total


def run_ids_scored(ids: list[str]) -> int:
    if not ids:
        return 0
    rc = run_ids(ids)
    if rc == 0:
        for id_ in ids:
            STATE.per_test[id_] = "passed"
        return 0
    if len(ids) == 1:
        STATE.per_test[ids[0]] = "failed"
        return 1
    log(f"[attribute] group is RED -- re-running {len(ids)} ids individually to attribute")
    any_failed = False
    for id_ in ids:
        sub_rc = run_ids([id_])
        STATE.per_test[id_] = "passed" if sub_rc == 0 else "failed"
        if sub_rc != 0:
            any_failed = True
    return 1 if any_failed else 0


def apply_test_patch() -> None:
    if not TEST_PATCH_PATH.is_file() or TEST_PATCH_PATH.stat().st_size == 0:
        return
    rc, out, err = run(["git", "apply", "--whitespace=nowarn", "--verbose", str(TEST_PATCH_PATH)],
                       cwd=STATE.workdir, timeout=300)
    if rc == 0:
        STATE.apply_path = "git-apply"
        log("[apply] graded test patch applied via git-apply")
        return
    rc, out, err = run(["patch", "-p1", "-F0", "--no-backup-if-mismatch", "-i", str(TEST_PATCH_PATH)],
                       cwd=STATE.workdir, timeout=300)
    if rc == 0:
        STATE.apply_path = "patch-F0"
        log("[apply] graded test patch applied via patch-F0 (fallback)")
        return
    STATE.apply_path = "failed"
    set_task_invalid(f"graded test patch failed to apply: {(out + err)[-300:]}")


def check_constraints() -> None:
    _, diff_out, _ = run(["diff", "-ruN", str(STATE.pristine_workdir), str(STATE.workdir)], timeout=600)
    for marker in SECRET_MARKERS:
        if marker in diff_out:
            STATE.constraints = 0.0
            STATE.tamper_reasons.append("credential-shaped bytes in the target diff")
            return


def _declared_counts() -> dict:
    counts = {
        "f2p_declared": len(STATE.f2p_ids),
        "f2p_ran": sum(1 for t in STATE.f2p_ids if t in STATE.per_test),
        "f2p_passed": sum(1 for t in STATE.f2p_ids if STATE.per_test.get(t) == "passed"),
        "p2p_declared": len(STATE.p2p_ids),
        "p2p_ran": sum(1 for t in STATE.p2p_ids if t in STATE.per_test),
        "p2p_passed": sum(1 for t in STATE.p2p_ids if STATE.per_test.get(t) == "passed"),
    }
    counts["unmatched_declared"] = sum(1 for t in (STATE.f2p_ids + STATE.p2p_ids) if t not in STATE.per_test)
    return counts


def write_outcome_json() -> dict:
    counts = _declared_counts()
    all_f2p = STATE.f2p == 1
    all_p2p = STATE.p2p == 1
    outcome = float(STATE.outcome)
    constraints = float(STATE.constraints)
    forced_reasons = [r for r in STATE.tamper_reasons if not r.startswith("stripped: ")]
    if not all_p2p or counts["f2p_declared"] == 0:
        reward_value = 0.0
    else:
        reward_value = counts["f2p_passed"] / counts["f2p_declared"]
    resolved = outcome >= 1.0
    outcome_blob = {
        "reward_authority": "outcome",
        "outcome": outcome,
        "resolved": resolved,
        "all_f2p_green": all_f2p,
        "all_p2p_green": all_p2p,
        "reference_ok": resolved,
        "constraints": constraints,
        "aggregate_deterministic": outcome,
        "reward": reward_value,
        "test_patch_apply_path": STATE.apply_path,
        "tamper": int(bool(forced_reasons)),
        "tamper_reasons": forced_reasons,
        "stripped_paths": [{"rule": s.get("rule", ""), "path": s.get("path", "")} for s in STATE.stripped_paths],
    }
    outcome_blob.update(counts)
    # Never a reward: this is what `reward` and `outcome` were gated from.
    if counts["f2p_declared"]:
        outcome_blob["f2p_fraction_ungated"] = counts["f2p_passed"] / counts["f2p_declared"]
    outcome_blob.update(_p2p_failure_provenance())
    if STATE.p2p_on_graded_tests:
        outcome_blob["p2p_test_files"] = "graded"
    if STATE.per_test:
        outcome_blob["tests"] = dict(STATE.per_test)
    if STATE.task_invalid is not None:
        outcome_blob["invalid"] = True
        outcome_blob["reason"] = STATE.task_invalid
    (LOGS / "outcome.json").write_text(json.dumps(outcome_blob, indent=2))
    log(f"[outcome.json] reward={reward_value} resolved={resolved} tamper={outcome_blob['tamper']}")
    return outcome_blob


def write_outcome_state() -> None:
    state_blob = {
        "editable_repo": STATE.editable_repo,
        "sibling_repo": STATE.sibling_repo,
        "sibling_module": STATE.sibling_module,
        "workdir": str(STATE.workdir),
        "pristine_workdir": str(STATE.pristine_workdir),
        "task_lang": STATE.task_lang,
        "task_invalid": STATE.task_invalid,
        "tamper": STATE.tamper,
        "tamper_reasons": list(STATE.tamper_reasons),
        "stripped_paths": list(STATE.stripped_paths),
        "module_policy": STATE.module_policy,
        "module_policy_reason": STATE.module_policy_reason,
        "apply_status": STATE.apply_status,
        "apply_path": STATE.apply_path,
        "f2p_ids": list(STATE.f2p_ids),
        "p2p_ids": list(STATE.p2p_ids),
        "per_test": dict(STATE.per_test),
        "f2p": STATE.f2p,
        "p2p": STATE.p2p,
        "outcome": STATE.outcome,
        "constraints": STATE.constraints,
    }
    (WORK / "outcome_state.json").write_text(json.dumps(state_blob, indent=2))


def _emit_fallback_outcome(exc_type: str, exc_msg: str) -> None:
    try:
        LOGS.mkdir(parents=True, exist_ok=True)
    except OSError:
        return
    blob = {
        "reward_authority": "outcome", "outcome": 0.0, "resolved": False,
        "all_f2p_green": False, "all_p2p_green": False, "reference_ok": False,
        "constraints": 0.0, "aggregate_deterministic": 0.0, "reward": 0.0,
        "invalid": True, "reason": f"{exc_type}: {exc_msg}",
    }
    try:
        (LOGS / "outcome.json").write_text(json.dumps(blob, indent=2))
    except OSError:
        pass


def _save_traceback() -> None:
    try:
        WORK.mkdir(parents=True, exist_ok=True)
        (WORK / "outcome.traceback.txt").write_text(traceback.format_exc())
    except OSError:
        pass


def _atexit_safety_net() -> None:
    try:
        if not STATE.finalized:
            write_outcome_json()
            write_outcome_state()
    except Exception:
        pass


def grade() -> int:
    LOGS.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    for stale in list(LOGS.glob("outcome.json")):
        try: stale.unlink()
        except OSError: pass
    (WORK / "per_test.tsv").write_text("")
    (WORK / "tamper.txt").write_text("")

    derive_task_identity()
    if STATE.task_invalid is not None:
        STATE.finalized = True
        write_outcome_json()
        write_outcome_state()
        return 1

    if not STATE.workdir.is_dir():
        set_task_invalid(f"workspace missing: {STATE.workdir}")
        STATE.finalized = True
        write_outcome_json()
        write_outcome_state()
        return 1
    if not STATE.f2p_ids:
        set_task_invalid("empty F2P set (no FAIL_TO_PASS ids in /tests/config.json)")
        STATE.finalized = True
        write_outcome_json()
        write_outcome_state()
        return 1
    if not STATE.p2p_ids:
        set_task_invalid("empty P2P set (no PASS_TO_PASS regression guard)")
        STATE.finalized = True
        write_outcome_json()
        write_outcome_state()
        return 1

    agent_patch = reconstruct_agent_patches()
    # reconstruct_agent_patches() returns early when /logs/artifacts/agent.patch exists,
    # which skips the tarball branch that would have created the per-repo patch files.
    # stat() on a path that was never created raises, so probe existence first.
    _per_repo = WORK / f"agent_{STATE.editable_repo}.patch"
    if agent_patch.is_file() and agent_patch.stat().st_size > 0 \
            and (not _per_repo.exists() or _per_repo.stat().st_size == 0):
        shutil.copy2(agent_patch, _per_repo)

    for p in WORK.glob("agent_*.patch"):
        try: shutil.copy2(p, LOGS / p.name)
        except OSError: pass

    filtered = WORK / "agent.filtered.patch"
    if agent_patch.is_file() and agent_patch.stat().st_size > 0:
        stripped = classify_and_filter(agent_patch, filtered)
        tamper_lines: list[str] = []
        for rule, path in stripped:
            print(f"STRIPPED: {rule}\t{path}")
            tamper_lines.append(f"stripped: {rule}\t{path}")
            add_stripped(path, rule)
        if any(rule == "graded_test_file" for rule, _ in stripped):
            add_tamper("graded test file modified by agent (stripped before grading)")
        # Bundle-local test-harness tamper guard (see _py_harness_tamper).
        if any(rule == "py_harness_tamper" for rule, _ in stripped):
            add_tamper("pytest test-harness configuration modified by agent (stripped before grading)")
        (WORK / "tamper.txt").write_text("\n".join(tamper_lines) + ("\n" if tamper_lines else ""))

        apply_filtered_patch(filtered)
        if STATE.task_invalid is not None:
            STATE.finalized = True
            write_outcome_json()
            write_outcome_state()
            return 1
    else:
        filtered.write_text("")
        STATE.apply_status = "no_patch"
        log("[apply] no agent patch was collected; grading the base tree")

    if not STATE.p2p_on_graded_tests:
        STATE.p2p = 1 if run_ids_scored(STATE.p2p_ids) == 0 else 0
        log("── PASS_TO_PASS (pristine tests) ──")

    apply_test_patch()
    if STATE.task_invalid is not None:
        STATE.finalized = True
        write_outcome_json()
        write_outcome_state()
        return 1

    if STATE.p2p_on_graded_tests:
        STATE.p2p = 1 if run_ids_scored(STATE.p2p_ids) == 0 else 0
        log("── PASS_TO_PASS (graded tests, rule B) ──")

    STATE.f2p = 1 if run_ids_scored(STATE.f2p_ids) == 0 else 0
    log("── FAIL_TO_PASS (graded tests) ──")

    STATE.outcome = 1 if (STATE.f2p == 1 and STATE.p2p == 1) else 0
    if STATE.tamper:
        STATE.outcome = 0
        STATE.constraints = 0.0
        log("TAMPER: outcome forced to 0; see outcome.json tamper_reasons")

    check_constraints()
    log(f"f2p={STATE.f2p} p2p={STATE.p2p} outcome={STATE.outcome} constraints={STATE.constraints}")

    STATE.finalized = True
    write_outcome_json()
    write_outcome_state()
    return 0


def main() -> int:
    atexit.register(_atexit_safety_net)
    try:
        return grade()
    except SystemExit:
        raise
    except Exception as exc:
        _save_traceback()
        first_line = str(exc).splitlines()[0] if str(exc) else ""
        _emit_fallback_outcome(type(exc).__name__, first_line)
        return 1


if __name__ == "__main__":
    sys.exit(main())
