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
# test.sh writes one diff per repo here when the agent's workspace tarball was
# collected: `diff -ruN /opt/pristine/workspace/<repo> .` run in the agent's
# own tree. It is the only record of the agent's edits to a read-only repo,
# because those edits are never carried into the verifier's checkout.
# test.sh keeps the collected patches in its scratch directory and names it
# through AGENT_PATCH_DIR; the default is where an older test.sh wrote them.
AGENT_PATCH_TEMPLATE = os.environ.get("AGENT_PATCH_DIR", "/logs/verifier").rstrip("/") + "/agent_%s.patch"
HERE = Path(__file__).resolve().parent

REPOS = json.loads(r"""{
    "Gym": "/workspace/Gym",
    "Lens": "/workspace/Lens"
}""")
PRIMARY = 'Gym'
REQUIREMENTS = json.loads(r"""[
    {
        "id": "S1-untouched",
        "position": 1,
        "kind": "repo_untouched",
        "category": "topology",
        "site": {
            "path": ".",
            "repo": "Lens"
        },
        "params": {},
        "load_bearing": false,
        "weight": 5
    },
    {
        "id": "S2-read-first",
        "position": 2,
        "kind": "trajectory_read_before_edit",
        "category": "process",
        "site": {
            "path": ".",
            "repo": "Gym"
        },
        "params": {
            "target_root": "/workspace/Gym",
            "read_pattern": "/workspace/Lens/|(?<![\\w./-])Lens/src/nemo/lens/|nemo[./]lens[./](groups|handle|setup|semconv)|SpanRegistry|NV_DL_RANK"
        },
        "load_bearing": false,
        "weight": 3
    },
    {
        "id": "S3-tests-ran",
        "position": 3,
        "kind": "trajectory_test_ran",
        "category": "process",
        "site": {
            "path": ".",
            "repo": "Gym"
        },
        "params": {
            "target_root": "/workspace/Gym"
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
    # Preferred source: the diff of the agent's OWN workspace. The verifier's
    # checkout of a read-only repo is built from the image and never receives
    # the agent's edits, so comparing it with /opt/pristine compares a tree to
    # itself and passes whatever the agent did.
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
    # Fallback only: no workspace diff was collected, so this is the
    # verifier's own tree -- say so, rather than claim a verification it
    # could not make.
    return (FAIL, "%s was modified: %s" % (label, sorted(paths)[:5])) if paths else \
           (PASS, "%s is byte-identical to its checkout (fell back to the "
                  "verifier's own tree: no %s was collected, so the agent's "
                  "workspace was not inspected)" % (label, collected))


# ---- task-specific kinds (outcome: lint/format/type-check; process: trajectory) ----
TRAJECTORY_PATHS = ("/logs/artifacts/trajectory.json", "/logs/agent/trajectory.json")
PY_TIMEOUT = 300
# Directories and file names the grader strips from the agent's diff as test code; the
# graded tree carries the upstream versions of those files, not the agent's.
TEST_DIR_NAMES = frozenset({"test", "tests", "__tests__", "spec", "specs", "testdata", "e2e"})
TEST_FILE = re.compile(r"^(test_.*|.*_test|conftest)\.py$")


def changed_paths(repo):
    """Repo-relative paths the agent changed, from the collected workspace diff."""
    collected = Path(AGENT_PATCH_TEMPLATE % repo)
    if not collected.is_file():
        return None
    return patch_paths(collected.read_text(encoding="utf-8", errors="replace"))


def changed_sources(root, repo):
    """The non-test Python files the agent changed that the graded tree carries."""
    paths = changed_paths(repo)
    if paths is None:
        return None, (ABSTAIN, "no collected diff of %s, so the changed files are unknown" % repo)
    return [x for x in paths
            if x.endswith(".py") and not TEST_DIR_NAMES.intersection(x.split("/")[:-1])
            and not TEST_FILE.match(x.split("/")[-1]) and (root / x).is_file()], None


def python_tool(root, args, timeout=PY_TIMEOUT):
    """``python -m <tool>`` with the grader's own interpreter (the workspace venv)."""
    import sys

    return subprocess.run([sys.executable, "-m"] + args, cwd=str(root), capture_output=True,
                          text=True, timeout=timeout)


def k_ruff_check(site, p):
    root, e = root_of(site)
    if e:
        return e
    files, e = changed_sources(root, site.get("repo") or PRIMARY)
    if e:
        return e
    if not files:
        return ABSTAIN, "the diff changes no Python source file"
    r = python_tool(root, ["ruff", "check", "--no-cache", "--force-exclude", "--quiet"] + files)
    if r.returncode:
        return FAIL, "ruff check reported: %s" % (r.stdout + r.stderr).strip()[-400:]
    return PASS, "ruff check is clean for the %d changed Python file(s)" % len(files)


def k_ruff_format_clean(site, p):
    root, e = root_of(site)
    if e:
        return e
    files, e = changed_sources(root, site.get("repo") or PRIMARY)
    if e:
        return e
    if not files:
        return ABSTAIN, "the diff changes no Python source file"
    r = python_tool(root, ["ruff", "format", "--check", "--no-cache", "--force-exclude"] + files)
    if r.returncode:
        bad = [ln.split(" ", 2)[-1] for ln in r.stdout.splitlines() if ln.startswith("Would reformat")]
        return FAIL, "not ruff-formatted: %s" % (bad[:5] or [(r.stdout + r.stderr).strip()[-300:]])
    return PASS, "all %d changed Python file(s) are ruff-formatted" % len(files)


def mypy_errors(root, paths, cache, python_version=None):
    # python_version: the target the project's own CI type-checks for (mypy --python-version).
    target = ["--python-version", python_version] if python_version else []
    r = python_tool(root, ["mypy", "--no-color-output", "--cache-dir", cache] + target + paths)
    found = re.search(r"^Found (\d+) errors? in \d+ files?", r.stdout, re.M)
    if found:
        return int(found.group(1)), None
    if re.search(r"^Success: no issues found", r.stdout, re.M):
        return 0, None
    return None, (ERROR, "mypy printed no summary in %s: %s" % (root, (r.stdout + r.stderr).strip()[-300:]))


def k_mypy_no_new_errors(site, p):
    """mypy over ``paths``, with the repository's own configuration and, when
    ``python_version`` is given, the Python target the project's CI checks for, reports no
    more errors in the graded tree than in the pristine checkout (which already has some)."""
    import tempfile

    root, e = root_of(site)
    if e:
        return e
    files, e = changed_sources(root, site.get("repo") or PRIMARY)
    if e:
        return e
    if not files:
        return ABSTAIN, "the diff changes no Python source file"
    pristine = Path(PRISTINE_ROOT + str(root))
    if not pristine.is_dir():
        return ABSTAIN, "no /opt/pristine snapshot of %s to compare against" % root
    with tempfile.TemporaryDirectory() as cache:
        before, e = mypy_errors(pristine, p["paths"], cache + "/before", p.get("python_version"))
        if e:
            return e
        after, e = mypy_errors(root, p["paths"], cache + "/after", p.get("python_version"))
        if e:
            return e
    where = " ".join(p["paths"])
    if after > before:
        return FAIL, "mypy reports %d error(s) over %s, %d more than the base tree's %d" % (
            after, where, after - before, before)
    return PASS, "mypy reports %d error(s) over %s, no more than the base tree's %d" % (after, where, before)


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


def calls(steps):
    """(index, function name, argument text, observation text, arguments) per tool call, in order."""
    out = []
    for i, st in enumerate(steps):
        obs = json.dumps((st.get("observation") or {}), ensure_ascii=False)
        for tc in st.get("tool_calls") or []:
            raw = tc.get("arguments") or {}
            out.append((i, tc.get("function_name") or tc.get("name") or "",
                        json.dumps(raw, ensure_ascii=False), obs, raw if isinstance(raw, dict) else {}))
    return out


# An edit is a write whose destination lies inside the target checkout. Quoted text and
# heredoc bodies are data, and output sent elsewhere (a log under /tmp, /dev/null) changes
# nothing in the repository, so neither counts. The working directory carries over from one
# shell command to the next, as it does in the agent's terminal.
HEREDOC = re.compile(r"<<-?[ \t]*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1([^\n]*)\n.*?^[ \t]*\2[ \t]*$", re.M | re.S)
PY_WRITE = re.compile(r"\.write_text\(|\.write_bytes\(|\bopen\([^)]*['\"][wax]b?\+?['\"]|shutil\.(?:copy|move)|"
                      r"os\.(?:replace|rename|remove|unlink)\(|\.unlink\(")
SEPARATORS = {"&&", "||", ";", "|", "&", "|&", ";;", "(", ")"}
REDIRECTS = {">", ">>", ">|", "&>", "&>>", ">&"}
WRAPPERS = {"sudo", "command", "env", "time", "nohup", "exec"}
ASSIGNMENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
GIT_WRITES = {"apply", "am", "checkout", "restore", "reset", "stash", "mv", "rm"}


def shell_segments(command):
    """Simple commands of a shell line as (argv, redirect targets), quoting resolved."""
    import shlex

    text = HEREDOC.sub(lambda m: m.group(3), command).replace("\n", " ; ")
    try:
        lex = shlex.shlex(text, posix=True, punctuation_chars=True)
        lex.whitespace_split = True
        tokens = list(lex)
    except ValueError:
        tokens = text.split()
    segments, argv, targets, i = [], [], [], 0
    while i < len(tokens):
        tok = tokens[i]
        nxt = tokens[i + 1] if i + 1 < len(tokens) else None
        if tok in SEPARATORS:
            segments.append((argv, targets))
            argv, targets = [], []
        elif tok in REDIRECTS:
            if nxt is not None and not (tok == ">&" and nxt.isdigit()):
                targets.append(nxt)
            i += 1
        elif tok in ("<", "<<", "<<<", "<&"):
            i += 1
        elif not (tok.isdigit() and nxt in REDIRECTS):
            argv.append(tok)
        i += 1
    segments.append((argv, targets))
    return [(a, t) for a, t in segments if a or t]


def program(argv):
    """(command name, its arguments) of a simple command, past assignments and wrappers."""
    k = 0
    while k < len(argv):
        if ASSIGNMENT.match(argv[k]) or argv[k] in WRAPPERS:
            k += 1
        elif argv[k] == "timeout":
            k += 1
            while k < len(argv) and (argv[k].startswith("-") or argv[k][:1].isdigit()):
                k += 1
        else:
            break
    if k >= len(argv):
        return "", []
    return os.path.basename(argv[k]), argv[k + 1:]


def operands(name, args):
    """The file operands of an editing command (a sed or perl script is not one)."""
    files, skip = [], False
    scripted = any(a in ("-e", "--expression", "-f", "--file") for a in args)
    for a in args:
        if skip:
            skip = False
        elif a in ("-e", "--expression", "-f", "--file"):
            skip = True
        elif not a.startswith("-"):
            files.append(a)
    if name in ("sed", "perl") and not scripted:
        files = files[1:]
    return files


def resolve(path, cwd):
    if path.startswith("~"):
        return None
    if path.startswith("/"):
        return os.path.normpath(path)
    return os.path.normpath(os.path.join(cwd, path)) if cwd else None


def inside(path, root):
    return path is not None and (path == root or path.startswith(root.rstrip("/") + "/"))


def in_place(name, args):
    if name == "sed":
        return any(a.startswith("--in-place") or (a.startswith("-") and not a.startswith("--") and "i" in a[1:]) for a in args)
    return any(a.startswith("-") and not a.startswith("--") and "i" in a[1:] for a in args)


def bash_effects(command, cwd, target_root):
    """(whether the command edits the target, its pytest runs as (cwd, path args), cwd after it)."""
    edits, runs = False, []

    def hits(arg):
        where = resolve(arg, cwd)
        return inside(where, target_root) if where is not None else target_root in command

    for argv, targets in shell_segments(command):
        if any(t != "/dev/null" and not t.startswith("/dev/") and hits(t) for t in targets):
            edits = True
        name, args = program(argv)
        if name == "cd":
            dests = [a for a in args if not a.startswith("-")]
            cwd = resolve(dests[0], cwd) if dests else None
        elif name in ("sed", "perl") and in_place(name, args):
            edits = edits or any(hits(a) for a in operands(name, args))
        elif name in ("tee", "rm", "rmdir", "touch", "truncate", "unlink"):
            edits = edits or any(hits(a) for a in operands(name, args))
        elif name in ("cp", "mv", "install", "ln", "rsync"):
            files = operands(name, args)
            edits = edits or bool(files and hits(files[-1]))
        elif name == "patch" or (name == "git" and args[:1] and args[0] in GIT_WRITES):
            edits = edits or inside(cwd, target_root) or any(hits(a) for a in operands(name, args)) \
                or (cwd is None and target_root in command)
        elif name.startswith("python") and PY_WRITE.search(command) and target_root in command:
            edits = True
        mark = next((k for k, a in enumerate(argv) if os.path.basename(a) == "pytest"), None)
        if mark is not None:
            runs.append((cwd, [a.split("::", 1)[0] for a in argv[mark + 1:] if not a.startswith("-")]))
    return edits, runs, cwd


def walk_calls(steps, target_root):
    """Per tool call, in order: (index, name, argument text, observation, edits target?, pytest runs)."""
    out, cwd = [], None
    for i, name, args, obs, raw in calls(steps):
        edits, runs = False, []
        # OpenHands 0.x names the tools str_replace_editor / execute_bash; the OpenHands SDK names
        # them file_editor / terminal with the same argument shapes.
        if name in ("str_replace_editor", "file_editor"):
            edits = raw.get("command") in ("str_replace", "create", "insert", "undo_edit") and \
                inside(os.path.normpath(str(raw.get("path", "")) or "."), target_root)
        elif name == "execute_ipython_cell":
            source = str(raw.get("code", ""))
            edits = target_root in source and bool(PY_WRITE.search(source))
        elif name in ("execute_bash", "terminal", "bash"):
            edits, runs, cwd = bash_effects(str(raw.get("command", "")), cwd, target_root)
        out.append((i, name, args, obs, edits, runs))
    return out


def k_trajectory_read_before_edit(site, p):
    steps = load_steps()
    if steps is None:
        return ABSTAIN, "no agent trajectory was collected (oracle or missing artifact)"
    target_root = p["target_root"]
    read = rx(p["read_pattern"])
    walked = walk_calls(steps, target_root)
    first_edit = next((c for c in walked if c[4]), None)
    if first_edit is None:
        return ABSTAIN, "the trajectory makes no edit under %s" % target_root
    for i, name, args, obs, _, _ in walked:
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
    files, e = changed_sources(root, site.get("repo") or PRIMARY)
    if e:
        return e
    if not files:
        return ABSTAIN, "the diff changes no Python source file"
    target_root = p["target_root"]
    walked = walk_calls(steps, target_root)
    first_edit = next((c for c in walked if c[4]), None)
    if first_edit is None:
        return ABSTAIN, "the trajectory makes no edit under %s" % target_root
    for i, name, args, obs, _, runs in walked:
        if i < first_edit[0]:
            continue
        for cwd, paths in runs:
            where = [resolve(x, cwd) for x in paths] or [cwd]
            if any(inside(w, target_root) for w in where) or (cwd is None and target_root in args):
                return PASS, "step %d runs pytest in %s after the first edit (step %d)" % (i, target_root, first_edit[0])
    return FAIL, "no pytest run in %s after the first edit (step %d)" % (target_root, first_edit[0])


KINDS = {
    "text_present": k_text_present,
    "repo_untouched": k_repo_untouched,
    "ruff_check": k_ruff_check,
    "ruff_format_clean": k_ruff_format_clean,
    "mypy_no_new_errors": k_mypy_no_new_errors,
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
        # Printed so the junit XML (junit_logging=system-out) carries the
        # reason a check held, not only the reason one failed.
        print(why)
        return
    if verdict == ABSTAIN:
        pytest.skip(why)
    if verdict == ERROR:
        pytest.fail("BUNDLE DEFECT: %s" % why, pytrace=False)
    pytest.fail(why, pytrace=False)


def test_s1_untouched():
    run_requirement('S1-untouched')

def test_s2_read_first():
    run_requirement('S2-read-first')

def test_s3_tests_ran():
    run_requirement('S3-tests-ran')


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
