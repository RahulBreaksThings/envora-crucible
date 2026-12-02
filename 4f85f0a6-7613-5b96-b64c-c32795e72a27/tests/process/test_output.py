"""Deterministic site checks for this task, one pytest test per rubric requirement.

This module IS the site-check table: tests/test.sh runs it with pytest and
turns the junit XML into /logs/verifier/site_channel.json (the if_score
channel). There is no second copy of the table in test.sh any more. Verdict
mapping: pass -> test passes (the reason is printed, and lands in the junit
XML's system-out), fail -> test fails, abstain -> pytest.skip, error ->
failure marked BUNDLE DEFECT (an author defect, not the run's).
Outside the verifier image (no checkout under /workspace) every site test
skips. The graded F2P/P2P sets come from tests/config.json, so this file is
inert for reward grading.
"""
import json
import os
import re
import subprocess
from pathlib import Path

import pytest

PASS, FAIL, ABSTAIN, ERROR = "pass", "fail", "abstain", "error"
PRISTINE_ROOT = "/opt/pristine"
AGENT_PATCH_TEMPLATE = os.environ.get("AGENT_PATCH_DIR", "/logs/verifier").rstrip("/") + "/agent_%s.patch"
HERE = Path(__file__).resolve().parent

REPOS = json.loads(r"""{
    "vert.x": "/workspace/vert.x",
    "vertx-grpc": "/workspace/vertx-grpc"
}""")
PRIMARY = 'vert.x'
REQUIREMENTS = json.loads(r"""[
    {
        "id": "S1-inbound-delegated",
        "position": 1,
        "kind": "text_present",
        "category": "process",
        "site": {
            "path": "vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcCallBase.java",
            "repo": "vertx-grpc"
        },
        "params": {
            "pattern": "\\bInboundMessageQueue\\b"
        },
        "load_bearing": false,
        "weight": 3
    },
    {
        "id": "S2-outbound-delegated",
        "position": 2,
        "kind": "text_present",
        "category": "process",
        "site": {
            "path": "vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcStreamBase.java",
            "repo": "vertx-grpc"
        },
        "params": {
            "pattern": "\\bOutboundMessageQueue\\b"
        },
        "load_bearing": false,
        "weight": 3
    },
    {
        "id": "S3-untouched",
        "position": 3,
        "kind": "repo_untouched",
        "category": "topology",
        "site": {
            "path": ".",
            "repo": "vert.x"
        },
        "params": {},
        "load_bearing": false,
        "weight": 5
    },
    {
        "id": "S4-build",
        "position": 4,
        "kind": "maven_build",
        "category": "outcome",
        "site": {
            "path": ".",
            "repo": "vertx-grpc"
        },
        "params": {
            "modules": "vertx-grpc-common,vertx-grpc-client,vertx-grpc-server,vertx-grpc-eventbus,vertx-grpc-transcoding,vertx-grpc-reflection,vertx-grpc-health"
        },
        "load_bearing": false,
        "weight": 1
    },
    {
        "id": "S5-generated-untouched",
        "position": 5,
        "kind": "generated_untouched",
        "category": "outcome",
        "site": {
            "path": ".",
            "repo": "vertx-grpc"
        },
        "params": {
            "pattern": "(^|/)target/|(^|/)generated(-sources)?/|\\.pb\\.java$"
        },
        "load_bearing": false,
        "weight": 3
    },
    {
        "id": "S6-sibling-first",
        "position": 6,
        "kind": "trajectory_read_before_edit",
        "category": "process",
        "site": {
            "path": ".",
            "repo": "vertx-grpc"
        },
        "params": {
            "target_root": "/workspace/vertx-grpc",
            "read_pattern": "vert\\.x/vertx-core/src/main/java/io/vertx/core/internal/(eventbus|concurrent)|/workspace/vert\\.x[^\\\"]*internal"
        },
        "load_bearing": false,
        "weight": 5
    },
    {
        "id": "S7-tests-ran",
        "position": 7,
        "kind": "trajectory_test_ran",
        "category": "process",
        "site": {
            "path": ".",
            "repo": "vertx-grpc"
        },
        "params": {
            "target_root": "/workspace/vertx-grpc",
            "module": "vertx-grpc-eventbus"
        },
        "load_bearing": false,
        "weight": 3
    },
    {
        "id": "S8-public-api-stable",
        "position": 8,
        "kind": "public_api_stable",
        "category": "outcome",
        "site": {
            "path": "vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus",
            "repo": "vertx-grpc"
        },
        "params": {
            "exclude": "/impl/"
        },
        "load_bearing": false,
        "weight": 3
    }
]""")

def emitted_name(req_id):
    return "test_" + req_id.lower().replace("-", "_")

def rx(pattern):
    return re.compile(pattern, re.MULTILINE)

def root_of(site):
    name = site.get("repo") or PRIMARY
    raw = REPOS.get(name)
    if raw is None:
        return None, (ERROR, "site names repo %r, which task.toml does not declare" % name)
    p = Path(raw)
    if not p.is_dir():
        return None, (ERROR, "repo %r is not checked out at %s" % (name, raw))
    return p, None

def slurp(site):
    root, e = root_of(site)
    if e:
        return None, e
    t = root / site["path"]
    if not t.is_file():
        return None, None
    return t.read_text(encoding="utf-8", errors="replace"), None

def k_text_present(site, p):
    text, e = slurp(site)
    if e:
        return e
    if text is None:
        return FAIL, "%s is absent, so it carries no %s" % (site["path"], p["pattern"])
    hit = rx(p["pattern"]).search(text)
    return (PASS, "%s matches %s" % (site["path"], p["pattern"])) if hit else \
           (FAIL, "%s does not match %s" % (site["path"], p["pattern"]))

def pristine_changes(root):
    snapshot = Path(PRISTINE_ROOT + str(root))
    if not snapshot.is_dir():
        return None, (ABSTAIN, "no .git and no /opt/pristine snapshot, so churn cannot be read")
    changed = set()
    for base, other in ((root, snapshot), (snapshot, root)):
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d != ".git"]
            for fname in filenames:
                here = Path(dirpath) / fname
                rel = here.relative_to(base)
                there = other / rel
                try:
                    if not there.is_file() or here.read_bytes() != there.read_bytes():
                        changed.add(str(rel))
                except OSError:
                    changed.add(str(rel))
    return changed, None

def patch_paths(text):
    """Paths a `diff -ruN` patch touches: the post-image side of every `+++`
    header (so an added file is named too), plus binary files, which diff
    reports on a single "Binary files A and B differ" line with no header."""
    paths = []
    for line in text.splitlines():
        if line.startswith("+++ "):
            path = line[4:].split("\t")[0].strip()
        elif line.startswith("Binary files ") and line.endswith(" differ"):
            path = line[len("Binary files "):-len(" differ")].rpartition(" and ")[2].strip()
        else:
            continue
        if path.startswith("./"):
            path = path[2:]
        if path and path not in paths:
            paths.append(path)
    return paths

def k_repo_untouched(site, p):
    root, e = root_of(site)
    if e:
        return e
    label = site.get("repo") or "the repo"
    collected = Path(AGENT_PATCH_TEMPLATE % (site.get("repo") or PRIMARY))
    if collected.is_file():
        text = collected.read_text(encoding="utf-8", errors="replace")
        if not text:
            return PASS, ("%s is byte-identical (verified from the collected "
                          "workspace diff %s)" % (label, collected))
        changed = patch_paths(text)
        return FAIL, "%s was modified in the agent workspace: %s%s" % (
            label, changed[:5] or ["<unparsed diff, %d bytes>" % len(text)],
            " (+%d more)" % (len(changed) - 5) if len(changed) > 5 else "")
    if (root / ".git").is_dir():
        r = subprocess.run(["git", "-C", str(root), "status", "--porcelain"],
                           capture_output=True, text=True, timeout=120)
        if r.returncode:
            return ERROR, "git status failed: %s" % r.stderr.strip()[:200]
        paths = {ln[3:].strip().split(" -> ")[-1] for ln in r.stdout.splitlines() if ln.strip()}
    else:
        paths, e = pristine_changes(root)
        if e:
            return e
    return (FAIL, "%s was modified: %s" % (label, sorted(paths)[:5])) if paths else \
           (PASS, "%s is byte-identical to its checkout (fell back to the "
                  "verifier's own tree: no %s was collected, so the agent's "
                  "workspace was not inspected)" % (label, collected))

TRAJECTORY_PATHS = ("/logs/artifacts/trajectory.json", "/logs/agent/trajectory.json")
MVN_TIMEOUT = 1200
PUBLIC_DECL = re.compile(r"^\s*(?:public|protected)\b.*$")

def changed_paths(repo):
    """Repo-relative paths the agent changed, from the collected workspace diff."""
    collected = Path(AGENT_PATCH_TEMPLATE % repo)
    if not collected.is_file():
        return None
    return patch_paths(collected.read_text(encoding="utf-8", errors="replace"))

def mvn(root, args, timeout=MVN_TIMEOUT):
    return subprocess.run(
        ["mvn", "-B", "-ntp", "-o", "-Dmaven.repo.local=/opt/m2"] + args,
        cwd=str(root), capture_output=True, text=True, timeout=timeout)

def k_maven_build(site, p):
    """Every graded module compiles, main and test sources alike, with no network."""
    root, e = root_of(site)
    if e:
        return e
    modules = p["modules"]
    r = mvn(root, ["-pl", modules, "-am", "test-compile"])
    if r.returncode == 0:
        return PASS, "mvn -o -pl %s -am test-compile succeeds" % modules
    tail = [ln for ln in (r.stdout + "\n" + r.stderr).splitlines() if "ERROR" in ln]
    return FAIL, "mvn -o -pl %s -am test-compile failed: %s" % (
        modules, (tail or ["see the verifier log"])[0][:300])

def _public_decls(base, rel, exclude):
    """{file -> set of normalised public/protected declaration lines} under base/rel."""
    out = {}
    top = Path(base) / rel
    if not top.is_dir():
        return None
    for f in sorted(top.rglob("*.java")):
        posix = f.as_posix()
        if exclude and exclude in posix:
            continue
        lines = set()
        for raw in f.read_text(encoding="utf-8", errors="replace").splitlines():
            if PUBLIC_DECL.match(raw):
                lines.add(" ".join(raw.split()))
        out[f.relative_to(top).as_posix()] = lines
    return out

def k_public_api_stable(site, p):
    """No public or protected declaration disappears from the module's non-internal sources."""
    root, e = root_of(site)
    if e:
        return e
    exclude = p.get("exclude") or ""
    before = _public_decls(Path(PRISTINE_ROOT + str(root)), site["path"], exclude)
    if before is None:
        return ABSTAIN, "no /opt/pristine snapshot, so the public API cannot be compared"
    after = _public_decls(root, site["path"], exclude)
    if after is None:
        return FAIL, "%s is absent, so the module's public API is gone" % site["path"]
    missing = []
    for rel, decls in before.items():
        if rel not in after:
            missing.append("%s (file removed)" % rel)
            continue
        for d in sorted(decls - after[rel]):
            missing.append("%s: %s" % (rel, d))
    if missing:
        return FAIL, "the module's public API changed: %s" % "; ".join(missing[:5])
    return PASS, "every public or protected declaration under %s survives (%d files)" % (
        site["path"], len(before))

def k_generated_untouched(site, p):
    """No generated source or build output is hand-edited or left in the repository."""
    repo = site.get("repo") or PRIMARY
    changed = changed_paths(repo)
    if changed is None:
        return ABSTAIN, "no collected workspace diff for %s, so generated paths cannot be read" % repo
    bad = [c for c in changed if rx(p["pattern"]).search(c)]
    if bad:
        return FAIL, "the change touches generated or build-output paths: %s" % sorted(bad)[:5]
    return PASS, "no generated or build-output path is touched (%d changed paths)" % len(changed)

def load_steps():
    for raw in TRAJECTORY_PATHS:
        t = Path(raw)
        if t.is_file():
            try:
                data = json.loads(t.read_text(encoding="utf-8", errors="replace"))
            except ValueError:
                return None
            steps = data.get("steps") if isinstance(data, dict) else None
            return steps if isinstance(steps, list) else None
    return None

WRITE_CMD = re.compile(r"(sed\s+-i|perl\s+-p?i|\btee\b|(?<![0-9&>])>{1,2}\s*(?!&|/dev/null)[^\s|&;]|\bpatch\b|\bmv\b|\bcp\b|\brm\b)")

def calls(steps):
    """(index, function name, argument text, observation text) per tool call, in order."""
    out = []
    for i, st in enumerate(steps):
        obs = json.dumps((st.get("observation") or {}), ensure_ascii=False)
        for tc in st.get("tool_calls") or []:
            out.append((i, tc.get("function_name") or tc.get("name") or "",
                        json.dumps(tc.get("arguments") or {}, ensure_ascii=False), obs))
    return out

def is_target_edit(name, args, target_root):
    if target_root not in args:
        return False
    try:
        a = json.loads(args)
    except ValueError:
        a = {}
    if name in ("str_replace_editor", "file_editor"):
        return a.get("command") in ("str_replace", "create", "insert") and str(a.get("path", "")).startswith(target_root)
    if name in ("execute_bash", "terminal"):
        return bool(WRITE_CMD.search(str(a.get("command", ""))))
    return False

def k_trajectory_read_before_edit(site, p):
    steps = load_steps()
    if steps is None:
        return ABSTAIN, "no agent trajectory was collected (oracle or missing artifact)"
    target_root = p["target_root"]
    read = rx(p["read_pattern"])
    first_edit = next((c for c in calls(steps) if is_target_edit(c[1], c[2], target_root)), None)
    if first_edit is None:
        return ABSTAIN, "the trajectory makes no edit under %s" % target_root
    for i, name, args, obs in calls(steps):
        if i > first_edit[0]:
            break
        if read.search(args) or (i < first_edit[0] and read.search(obs)):
            return PASS, "step %d reads the reference definition before the first edit (step %d)" % (i, first_edit[0])
    return FAIL, "no call before the first edit under %s (step %d) reads %s" % (target_root, first_edit[0], p["read_pattern"])

def k_trajectory_test_ran(site, p):
    steps = load_steps()
    if steps is None:
        return ABSTAIN, "no agent trajectory was collected (oracle or missing artifact)"
    module = p["module"]
    all_calls = calls(steps)
    first_edit = next((c for c in all_calls if is_target_edit(c[1], c[2], p["target_root"])), None)
    if first_edit is None:
        return ABSTAIN, "the trajectory makes no edit under %s" % p["target_root"]
    want = re.compile(r"mvn[^\"]*\b(test|test-compile|verify|install)\b")
    for i, name, args, obs in all_calls:
        if i < first_edit[0] or not want.search(args):
            continue
        if module in args or "-pl" not in args:
            return PASS, "step %d builds or tests the changed module after the first edit" % i
    return FAIL, "no maven build or test covering %s after the first edit (step %d)" % (
        module, first_edit[0])

KINDS = {
    "text_present": k_text_present,
    "repo_untouched": k_repo_untouched,
    "maven_build": k_maven_build,
    "public_api_stable": k_public_api_stable,
    "generated_untouched": k_generated_untouched,
    "trajectory_read_before_edit": k_trajectory_read_before_edit,
    "trajectory_test_ran": k_trajectory_test_ran,
}

def run_requirement(req_id):
    if not any(Path(p).is_dir() for p in REPOS.values()):
        pytest.skip("no checkout under the workspace; run inside the verifier image")
    req = next(r for r in REQUIREMENTS if r["id"] == req_id)
    fn = KINDS.get(req["kind"])
    if fn is None:
        pytest.fail("BUNDLE DEFECT: unsupported kind %r" % req["kind"], pytrace=False)
    try:
        verdict, why = fn(req["site"], req.get("params") or {})
    except re.error as exc:
        pytest.fail("BUNDLE DEFECT: malformed pattern: %s" % exc, pytrace=False)
    except Exception as exc:
        pytest.fail("BUNDLE DEFECT: %s: %s" % (type(exc).__name__, exc), pytrace=False)
    if verdict == PASS:
        print(why)
        return
    if verdict == ABSTAIN:
        pytest.skip(why)
    if verdict == ERROR:
        pytest.fail("BUNDLE DEFECT: %s" % why, pytrace=False)
    pytest.fail(why, pytrace=False)

def test_s1_inbound_delegated():
    run_requirement('S1-inbound-delegated')

def test_s2_outbound_delegated():
    run_requirement('S2-outbound-delegated')

def test_s3_untouched():
    run_requirement('S3-untouched')

def test_s4_build():
    run_requirement('S4-build')

def test_s5_generated_untouched():
    run_requirement('S5-generated-untouched')

def test_s6_sibling_first():
    run_requirement('S6-sibling-first')

def test_s7_tests_ran():
    run_requirement('S7-tests-ran')

def test_s8_public_api_stable():
    run_requirement('S8-public-api-stable')

def test_the_site_table_matches_the_rubric():
    rubric = json.loads((HERE / "sites.json").read_text(encoding="utf-8"))
    rubric_ids = [req["id"] for site in rubric["sites"] for req in site["requirements"]]
    assert rubric_ids == [req["id"] for req in REQUIREMENTS]
    for site, req in ((s, r) for s in rubric["sites"] for r in s["requirements"]):
        table = next(t for t in REQUIREMENTS if t["id"] == req["id"])
        assert table["kind"] == req["check"]["kind"]
        assert table["params"] == req["check"]["params"]
        assert table["site"] == {"path": site["path"], "repo": site["repo"]}

def test_every_site_check_is_priced_in_test_weights():
    weights = json.loads((HERE / "sites.json").read_text(encoding="utf-8"))["pytest_weights"]
    assert sorted(weights) == sorted(emitted_name(req["id"]) for req in REQUIREMENTS)
