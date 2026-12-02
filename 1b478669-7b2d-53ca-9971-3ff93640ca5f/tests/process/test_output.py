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
    "datadog-api-client-go": "/workspace/datadog-api-client-go",
    "terraform-provider-datadog": "/workspace/terraform-provider-datadog"
}""")
PRIMARY = 'datadog-api-client-go'
REQUIREMENTS = json.loads(r"""[
    {
        "id": "S1-text-docs-resource",
        "position": 1,
        "kind": "text_present",
        "category": "process",
        "site": {
            "path": "docs/resources/security_monitoring_suppression.md",
            "repo": "terraform-provider-datadog"
        },
        "params": {
            "pattern": "suppression_query"
        },
        "load_bearing": false,
        "weight": 1
    },
    {
        "id": "S2-text-docs-datasource",
        "position": 2,
        "kind": "text_present",
        "category": "process",
        "site": {
            "path": "docs/data-sources/security_monitoring_suppressions.md",
            "repo": "terraform-provider-datadog"
        },
        "params": {
            "pattern": "suppression_ids"
        },
        "load_bearing": false,
        "weight": 1
    },
    {
        "id": "S3-untouched",
        "position": 3,
        "kind": "repo_untouched",
        "category": "topology",
        "site": {
            "path": ".",
            "repo": "datadog-api-client-go"
        },
        "params": {},
        "load_bearing": false,
        "weight": 5
    },
    {
        "id": "S4-vet",
        "position": 4,
        "kind": "go_vet",
        "category": "outcome",
        "site": {
            "path": ".",
            "repo": "terraform-provider-datadog"
        },
        "params": {},
        "load_bearing": false,
        "weight": 1
    },
    {
        "id": "S5-gofmt",
        "position": 5,
        "kind": "gofmt_clean",
        "category": "outcome",
        "site": {
            "path": ".",
            "repo": "terraform-provider-datadog"
        },
        "params": {},
        "load_bearing": false,
        "weight": 1
    },
    {
        "id": "S6-sibling-first",
        "position": 6,
        "kind": "trajectory_read_before_edit",
        "category": "process",
        "site": {
            "path": ".",
            "repo": "terraform-provider-datadog"
        },
        "params": {
            "target_root": "/workspace/terraform-provider-datadog",
            "read_pattern": "datadog-api-client-go/api/datadogV2/(api_security_monitoring\\.go|model_security_monitoring_suppression)|datadog-api-client-go.*(?i:suppression)"
        },
        "load_bearing": false,
        "weight": 3
    },
    {
        "id": "S7-tests-ran",
        "position": 7,
        "kind": "trajectory_test_ran",
        "category": "process",
        "site": {
            "path": ".",
            "repo": "terraform-provider-datadog"
        },
        "params": {
            "target_root": "/workspace/terraform-provider-datadog"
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
GO_TIMEOUT = 1200


def changed_paths(repo):
    """Repo-relative paths the agent changed, from the collected workspace diff."""
    collected = Path(AGENT_PATCH_TEMPLATE % repo)
    if not collected.is_file():
        return None
    return patch_paths(collected.read_text(encoding="utf-8", errors="replace"))


def module_of(site):
    """(repo root, module root, module dir prefix relative to the repo root) of a Go site."""
    root, e = root_of(site)
    if e:
        return None, None, None, e
    rel = site.get("path") or "."
    mod = (root / rel).resolve()
    if not (mod / "go.mod").is_file():
        return None, None, None, (ERROR, "no go.mod at %s" % mod)
    prefix = "" if rel in (".", "") else rel.rstrip("/") + "/"
    return root, mod, prefix, None


def go(root, args, timeout=GO_TIMEOUT):
    return subprocess.run(["go"] + args, cwd=str(root), capture_output=True, text=True, timeout=timeout)


def k_go_build(site, p):
    root, mod, prefix, e = module_of(site)
    if e:
        return e
    r = go(mod, ["list", "./..."])
    if r.returncode:
        return FAIL, "go list ./... failed: %s" % (r.stderr.strip().splitlines() or ["?"])[-1][:300]
    skip = set(p.get("exclude") or [])
    graded = set()
    tp = HERE.parent / "outcome" / "test.patch"
    if tp.is_file():
        for line in tp.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("+++ b/") and line.endswith(".go") and not line.endswith("_test.go"):
                graded.add(str((root / line[6:].strip()).parent))
    dirs = go(mod, ["list", "-f", "{{.ImportPath}} {{len .GoFiles}}{{len .CgoFiles}} {{.Dir}}", "./..."])
    testonly = set()
    for row in dirs.stdout.splitlines():
        ip, _, rest = row.partition(" ")
        n, _, d = rest.partition(" ")
        if d in graded:
            skip.add(ip)
        elif n == "00":
            testonly.add(ip)
    pkgs = [x for x in r.stdout.split() if x not in skip and x not in testonly]
    r = go(mod, ["build"] + pkgs)
    if r.returncode:
        return FAIL, "go build of %d package(s) failed: %s" % (len(pkgs), r.stderr.strip()[-400:])
    return PASS, "go build of %d package(s) succeeded (excluded: %s)" % (len(pkgs), sorted(skip) or "none")


def changed_go_packages(site):
    """Module-relative package dirs of the changed non-test Go files, or an abstain/error verdict."""
    root, mod, prefix, e = module_of(site)
    if e:
        return None, None, e
    repo = site.get("repo") or PRIMARY
    paths = changed_paths(repo)
    if paths is None:
        return None, None, (ABSTAIN, "no collected diff of %s, so the changed packages are unknown" % repo)
    dirs = sorted({str(Path(x[len(prefix):]).parent) for x in paths
                   if x.startswith(prefix) and x.endswith(".go") and not x.endswith("_test.go") and (root / x).is_file()})
    return mod, ["./" + d if d != "." else "." for d in dirs], None


def k_go_vet(site, p):
    mod, pkgs, e = changed_go_packages(site)
    if e:
        return e
    if not pkgs:
        return ABSTAIN, "the diff changes no Go package"
    r = go(mod, ["vet"] + pkgs)
    if r.returncode:
        return FAIL, "go vet %s reported: %s" % (" ".join(pkgs), r.stderr.strip()[-400:])
    return PASS, "go vet is clean for the changed package(s) %s" % " ".join(pkgs)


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
    mod, pkgs, e = changed_go_packages(site)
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
    "go_vet": k_go_vet,
    "gofmt_clean": k_gofmt_clean,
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


def test_s1_text_docs_resource():
    run_requirement('S1-text-docs-resource')

def test_s2_text_docs_datasource():
    run_requirement('S2-text-docs-datasource')

def test_s3_untouched():
    run_requirement('S3-untouched')

def test_s4_vet():
    run_requirement('S4-vet')

def test_s5_gofmt():
    run_requirement('S5-gofmt')

def test_s6_sibling_first():
    run_requirement('S6-sibling-first')

def test_s7_tests_ran():
    run_requirement('S7-tests-ran')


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
