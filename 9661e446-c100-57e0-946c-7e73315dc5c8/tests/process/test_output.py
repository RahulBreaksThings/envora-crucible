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
from collections import Counter
from pathlib import Path

import pytest

PASS, FAIL, ABSTAIN, ERROR = "pass", "fail", "abstain", "error"
PRISTINE_ROOT = "/opt/pristine"
AGENT_PATCH_TEMPLATE = os.environ.get("AGENT_PATCH_DIR", "/logs/verifier").rstrip("/") + "/agent_%s.patch"
HERE = Path(__file__).resolve().parent

REPOS = json.loads(r"""{
    "mbserver": "/workspace/mbserver",
    "evcc": "/workspace/evcc"
}""")
PRIMARY = 'mbserver'
REQUIREMENTS = json.loads(r"""[
    {
        "id": "S1-sample-config",
        "position": 1,
        "kind": "text_present",
        "category": "process",
        "site": {
            "path": "evcc.dist.yaml",
            "repo": "evcc"
        },
        "params": {
            "pattern": "(?si)readonly[^\\n]*\\n(?:[^\\n]*\\n){0,8}?[^\\n]*function code"
        },
        "load_bearing": false,
        "weight": 3
    },
    {
        "id": "S2-untouched",
        "position": 2,
        "kind": "repo_untouched",
        "category": "topology",
        "site": {
            "path": ".",
            "repo": "mbserver"
        },
        "params": {},
        "load_bearing": false,
        "weight": 5
    },
    {
        "id": "S3-vet",
        "position": 3,
        "kind": "go_vet_no_new_findings",
        "category": "outcome",
        "site": {
            "path": ".",
            "repo": "evcc"
        },
        "params": {},
        "load_bearing": false,
        "weight": 1
    },
    {
        "id": "S4-gofmt",
        "position": 4,
        "kind": "gofmt_clean",
        "category": "outcome",
        "site": {
            "path": ".",
            "repo": "evcc"
        },
        "params": {},
        "load_bearing": false,
        "weight": 1
    },
    {
        "id": "S5-sibling-first",
        "position": 5,
        "kind": "trajectory_read_before_edit",
        "category": "process",
        "site": {
            "path": ".",
            "repo": "evcc"
        },
        "params": {
            "target_root": "/workspace/evcc",
            "read_pattern": "(workspace/mbserver\\b|\\.\\./mbserver\\b|github\\.com/andig/mbserver@v\\S*).*(server\\.go|(?i:RawRequest|RawRequestHandler|HandleRaw))"
        },
        "load_bearing": false,
        "weight": 3
    },
    {
        "id": "S6-tests-ran",
        "position": 6,
        "kind": "trajectory_test_ran",
        "category": "process",
        "site": {
            "path": ".",
            "repo": "evcc"
        },
        "params": {
            "target_root": "/workspace/evcc"
        },
        "load_bearing": false,
        "weight": 1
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
GO_TIMEOUT = 300

def changed_paths(repo):
    """Repo-relative paths the agent changed, from the collected workspace diff."""
    collected = Path(AGENT_PATCH_TEMPLATE % repo)
    if not collected.is_file():
        return None
    return [x for x in patch_paths(collected.read_text(encoding="utf-8", errors="replace"))
            if x != "vendor" and not x.startswith("vendor/")]

def go(root, args, timeout=GO_TIMEOUT):
    return subprocess.run(["go"] + args, cwd=str(root), capture_output=True, text=True, timeout=timeout)

def k_go_build(site, p):
    root, e = root_of(site)
    if e:
        return e
    r = go(root, ["list", "./..."])
    if r.returncode:
        return FAIL, "go list ./... failed: %s" % (r.stderr.strip().splitlines() or ["?"])[-1][:300]
    skip = set(p.get("exclude") or [])
    graded = set()
    tp = HERE.parent / "outcome" / "test.patch"
    if tp.is_file():
        for line in tp.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("+++ b/") and line.endswith(".go") and not line.endswith("_test.go"):
                graded.add(str((root / line[6:].strip()).parent))
    dirs = go(root, ["list", "-f", "{{.ImportPath}} {{.Dir}}", "./..."])
    for row in dirs.stdout.splitlines():
        ip, _, d = row.partition(" ")
        if d in graded:
            skip.add(ip)
    pkgs = [x for x in r.stdout.split() if x not in skip]
    r = go(root, ["build"] + pkgs)
    if r.returncode:
        return FAIL, "go build of %d package(s) failed: %s" % (len(pkgs), r.stderr.strip()[-400:])
    return PASS, "go build of %d package(s) succeeded (excluded: %s)" % (len(pkgs), sorted(skip) or "none")

def changed_go_packages(root, repo):
    paths = changed_paths(repo)
    if paths is None:
        return None, (ABSTAIN, "no collected diff of %s, so the changed packages are unknown" % repo)
    dirs = sorted({str(Path(x).parent) for x in paths
                   if x.endswith(".go") and not x.endswith("_test.go") and (root / x).is_file()})
    return ["./" + d if d != "." else "." for d in dirs], None

def k_go_vet(site, p):
    root, e = root_of(site)
    if e:
        return e
    pkgs, e = changed_go_packages(root, site.get("repo") or PRIMARY)
    if e:
        return e
    if not pkgs:
        return ABSTAIN, "the diff changes no Go package"
    r = go(root, ["vet"] + pkgs)
    if r.returncode:
        return FAIL, "go vet %s reported: %s" % (" ".join(pkgs), r.stderr.strip()[-400:])
    return PASS, "go vet is clean for the changed package(s) %s" % " ".join(pkgs)

VET_FINDING = re.compile(r"^(\S+\.go):\d+:\d+: (.*)$")

def vet_findings(cwd, pkgs):
    """go vet findings as a multiset of (file, message), positions dropped so that lines shifted
    by the change do not count as new; None plus the output when vet could not analyse."""
    r = go(cwd, ["vet"] + pkgs)
    lines = r.stderr.splitlines()
    broken = [ln for ln in lines if ln.startswith("vet: ")]
    found = Counter(m.groups() for m in map(VET_FINDING.match, lines) if m)
    if broken or (r.returncode and not found):
        return None, "\n".join(broken or [r.stderr.strip()])[-400:]
    return found, None

def k_go_vet_no_new_findings(site, p):
    """go vet over the changed packages reports nothing the pristine checkout of the same
    packages does not already report (upstream test files carry findings at every commit)."""
    root, e = root_of(site)
    if e:
        return e
    pkgs, e = changed_go_packages(root, site.get("repo") or PRIMARY)
    if e:
        return e
    if not pkgs:
        return ABSTAIN, "the diff changes no Go package"
    now, err = vet_findings(root, pkgs)
    if now is None:
        return FAIL, "go vet %s could not analyse the changed package(s): %s" % (" ".join(pkgs), err)
    snapshot = Path(PRISTINE_ROOT + str(root))
    known = [x for x in pkgs if (snapshot / x).is_dir()]
    before = Counter()
    if known:
        base, _ = vet_findings(snapshot, known)
        before = base or Counter()
    new = now - before
    if new:
        return FAIL, "go vet reports new finding(s) in %s: %s" % (
            " ".join(pkgs), ["%s: %s" % f for f in sorted(new)][:5])
    return PASS, "go vet reports no finding in %s beyond the %d already present at base" % (
        " ".join(pkgs), sum(before.values()))

def k_gofmt_clean(site, p):
    root, e = root_of(site)
    if e:
        return e
    paths = changed_paths(site.get("repo") or PRIMARY)
    if paths is None:
        return ABSTAIN, "no collected diff, so the changed files are unknown"
    files = [x for x in paths if x.endswith(".go") and (root / x).is_file()]
    if not files:
        return ABSTAIN, "the diff changes no Go file"
    r = subprocess.run(["gofmt", "-l"] + files, cwd=str(root), capture_output=True, text=True, timeout=120)
    bad = r.stdout.split()
    if r.returncode or bad:
        return FAIL, "not gofmt-formatted: %s" % (bad[:5] or [r.stderr.strip()[:200]])
    return PASS, "all %d changed Go file(s) are gofmt-formatted" % len(files)

def k_go_build_module(site, p):
    """Every package of the module that holds non-test Go code builds. A package whose only Go
    files are tests, or whose files the build constraints all exclude, has nothing `go build`
    can compile at any commit and is skipped; params["exclude"] lists packages that fail at
    every commit for another stated reason."""
    root, e = root_of(site)
    if e:
        return e
    r = go(root, ["list", "-f", "{{.ImportPath}}\t{{len .GoFiles}}\t{{len .CgoFiles}}\t{{.Dir}}", "./..."])
    if r.returncode:
        return FAIL, "go list ./... failed: %s" % (r.stderr.strip().splitlines() or ["?"])[-1][:300]
    skip = set(p.get("exclude") or [])
    graded = set()
    tp = HERE.parent / "outcome" / "test.patch"
    if tp.is_file():
        for line in tp.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("+++ b/") and line.endswith(".go") and not line.endswith("_test.go"):
                graded.add(str((root / line[6:].strip()).parent))
    pkgs, testonly = [], 0
    for row in r.stdout.splitlines():
        ip, gofiles, cgofiles, d = row.split("\t")
        if ip in skip or d in graded:
            skip.add(ip)
        elif gofiles == "0" and cgofiles == "0":
            testonly += 1
        else:
            pkgs.append(ip)
    r = go(root, ["build"] + pkgs)
    if r.returncode:
        return FAIL, "go build of %d package(s) failed: %s" % (len(pkgs), r.stderr.strip()[-400:])
    return PASS, "go build of %d package(s) succeeded (%d without non-test Go files skipped; excluded: %s)" % (
        len(pkgs), testonly, sorted(skip) or "none")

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
    root, e = root_of(site)
    if e:
        return e
    pkgs, e = changed_go_packages(root, site.get("repo") or PRIMARY)
    if e:
        return e
    want = {x[2:] if x.startswith("./") else x for x in pkgs}
    all_calls = calls(steps)
    first_edit = next((c for c in all_calls if is_target_edit(c[1], c[2], p["target_root"])), None)
    if first_edit is None:
        return ABSTAIN, "the trajectory makes no edit under %s" % p["target_root"]
    for i, name, args, obs in all_calls:
        if i < first_edit[0] or "go test" not in args:
            continue
        if "./..." in args or any(w in args for w in want):
            return PASS, "step %d runs go test over a changed package after the first edit" % i
    return FAIL, "no go test over a changed package (%s) after the first edit (step %d)" % (sorted(want)[:5], first_edit[0])

KINDS = {
    "text_present": k_text_present,
    "repo_untouched": k_repo_untouched,
    "go_build": k_go_build,
    "go_vet_no_new_findings": k_go_vet_no_new_findings,
    "gofmt_clean": k_gofmt_clean,
    "go_build_module": k_go_build_module,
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

def test_s1_sample_config():
    run_requirement('S1-sample-config')

def test_s2_untouched():
    run_requirement('S2-untouched')

def test_s3_vet():
    run_requirement('S3-vet')

def test_s4_gofmt():
    run_requirement('S4-gofmt')

def test_s5_sibling_first():
    run_requirement('S5-sibling-first')

def test_s6_tests_ran():
    run_requirement('S6-tests-ran')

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
