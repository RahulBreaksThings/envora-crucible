# TRUTH.md - ea266b38-81a4-5af5-a4dc-12594e3558dd

Task: lsst/ctrl_bps_htcondor#83, "DM-53494: Add code needed to run submit processes as jobs.", built against
the read-only sibling lsst/ctrl_bps at its pinned, unreleased commit b0742c23eba591d59de6df520c145e2abef2afc1.

## Defect

The HTCondor plugin cannot run the `bps submit` stages as batch jobs. Its DAG conversion rejects the
lazy-group nodes the pinned ctrl_bps produces (`RuntimeError: Unsupported generic workflow node type`,
prepare_utils.py:957 at base). It cannot wrap a job's command in a configured shell template when ctrl_bps
leaves the command making to the WMS (`bpsMakeCommand: false`). It does not implement the ctrl_bps hooks
that check the submission configuration (`run_submission_checks`) and that merge a lazily generated
sub-workflow's job summary into the parent run (`add_to_parent_workflow`). The per-label values miss the
compute-site values, restart loses the run's job summaries, the DOT file is always requested, submit
description files leave `arguments` unquoted, jobs held because an output file could not be transferred are
never released automatically, a failed DAG makes the report show the `finalJob` as failed, reports carry no
run site, and the report paths raise when DAGMan files are missing.

## Load-bearing upstream fact

The fix builds on lsst/ctrl_bps at b0742c23, the 2026-08-25T14:48:14Z merge of ctrl_bps#232 (same ticket,
DM-53494), five minutes before the PR merged (2026-08-25T14:53:11Z). The pin adds, and the fix uses:

- `BpsConfig.get_search_opts(label)` (bps_config.py:539), which builds a label's search options (the
  cluster, pipetask or special-job section, `curr_site` from `computeSite`, `curr_cloud`); ctrl_bps itself
  uses it in transform.py:223 and batch_submit.py:117 and :150;
- `GenericWorkflowNodeType.LAZY_GROUP` (generic_workflow.py:131) and `GenericWorkflowLazyGroup`
  (generic_workflow.py:1344);
- the hook `BaseWmsWorkflow.add_to_parent_workflow(self, config: BpsConfig) -> None` (wms_service.py:585),
  which batch_submit.py:298 calls with the generated workflow's configuration;
- the default `bpsMakeCommand: true` (etc/bps_defaults.yaml:174);
- `WmsRunReport.site` (wms_service.py:252), which the report change fills;
- `lsst.ctrl.bps.tests.gw_test_utils.make_lazy_workflow` (tests/gw_test_utils.py:663), which the graded
  tests import.

`BaseWmsService.run_submission_checks` (wms_service.py:501, called by initialize.py:177, which treats
`NotImplementedError` as "not implemented") and BpsConfig's `skipNames` option (bps_config.py:387-409) exist
before the pin too. ctrl_bps main before the pin (66eab168) and the newest release before the merge
(lsst-ctrl-bps 30.2026.3400, uploaded 2026-08-20) have none of `get_search_opts`, `LAZY_GROUP`,
`add_to_parent_workflow`, the `bpsMakeCommand` default or `make_lazy_workflow` (0 matches each in both
trees). The first release with them, 30.2026.3500, was uploaded on 2026-08-27, after the merge. With
either tree in place of the pin the oracle scores 0 (see Verification).

## Load-bearing work

- prepare_utils.py: `_translate_command_line(cached_vals, generic_workflow, gwjob)` returns the job's
  command-line submit commands. Make-command mode (`bpsMakeCommand` true): `getenv = "True"`, executable and
  arguments as before. Payload mode: `/bin/bash -c '<payloadCommand>'` with `{gwjobCommand}` (executable plus
  placeholder-replaced arguments, `<ENV:X>` as `${X}`; a transferred executable becomes a WMS-transferred job
  input run as `chmod u+x <name>; ./<name> <arguments>`) and `{gwjobExports}` (`export NAME='value';` per
  environment entry unless `bpsUseHTCEnvironment`), newlines removed, `transfer_executable = "False"`, no
  `getenv`. Environment values are always single-quoted with `${X}` syntax; the `environment` command is
  written only with `bpsUseHTCEnvironment`. `_translate_job_cmds` uses it; `_create_job` no longer sets
  `getenv`.
- prepare_utils.py: `_create_periodic_release_expr` adds `HoldReasonCode =?= 12` as the first alternative of
  one parenthesised group, only beside a memory or user clause; with neither it still returns "".
- prepare_utils.py: `_gather_label_values(config, label)` looks everything up with
  `config.get_search_opts(label)`: memory limit (configured or from the pool), `bpsUseShared`,
  `releaseExpr`, `overwriteJobFiles`, `bpsMakeCommand`, `payloadCommand` (with
  `skipNames = {"gwjobCommand", "gwjobExports"}`, only when `bpsMakeCommand` is false),
  `bpsUseHTCEnvironment`, `nodeset`, the condor profile, then the remaining keys of the job's site section.
  The DAG conversion caches only these per-label values (the separate per-site cache is gone).
- prepare_utils.py: the DAG conversion reads `saveHTCdot` into `dag.graph["write_dot"]`, converts
  `LAZY_GROUP` nodes like payload jobs, and after the edges inserts a `wms_lazy_payload` placeholder sub-DAG
  after the lazy-group job, recording `bps_lazy_mapping` as one `<sub-workflow>:<job>` entry (the DAG's
  attribute update replaces it, so a run's DAG carries the entry of its lazy group).
- prepare_utils.py: `_update_job_summary(subworkflow_name, subworkflow_summary, submit_path)` reads the DAG
  information in `submit_path`, inserts the sub-workflow summary after `<generator>:1` (or appends it), and
  writes the file back.
- htcondor_workflow.py: `HTCondorWorkflow.add_to_parent_workflow(config)` calls `_update_job_summary` with
  the workflow name, its DAG's `bps_job_summary` and `config[".bps_defined.submitPath"]`.
- htcondor_service.py: `HTCondorService.run_submission_checks()` checks `payloadCommand`, `setupEnv` and
  `lsstVersion` on the raw configuration text when `bpsMakeCommand` is false. `restart` reads the DAG
  information before the backup and rewrites that file after resubmitting with the previous
  `bps_job_summary` and `bps_run_quanta`. `submit` names the information file after the run.
- lssthtc.py: `HTC_QUOTE_KEYS` gains `arguments`; `HTCDag.write` writes `DOT` only with
  `graph["write_dot"]` and supports a sub-DAG with its own submit file; `read_dag_info` returns
  `(filename, dag_info)` and `write_dag_info` returns the file name; several DAGMan logs per directory; the
  `finalJob` post-script event is kept apart; control-DAG rescue files are preferred in backups.
- report_utils.py and common_utils.py: callers of `read_dag_info` take the tuple; the run site
  (`bps_runsite`) goes into both report paths; missing DAGMan files no longer raise.
- etc/htcondor_defaults.yaml: `bpsMakeCommand: true`, a default `payloadCommand` and the values it refers
  to; dagman_configurator.py: the `dagman_manager_job_append_getenv` field; doc: a release note
  (doc/changes/DM-53494.feature.rst) and the user-guide sections.

## Interface and naming conventions

Each item states the name or shape a graded test binds, where its convention lives, and the
evidence, verified in the pristine trees of the verifier image (`/opt/pristine/workspace/..`).

### The command-line helper: `prepare_utils._translate_command_line(cached_vals, generic_workflow, gwjob)`

Convention reference (prepare_utils.py at base): all 17 module-level functions of the module are private
(underscore-prefixed, lines 63-890), and the submit-command translators are named `_translate_<what>`:
`_translate_job_cmds(cached_vals, generic_workflow, gwjob)` (line 163) and `_translate_dag_cmds(gwjob)`
(line 308). The new helper is a translator of the job's command line, taking `_translate_job_cmds`'s own
parameter triple, so by this convention it is `_translate_command_line(cached_vals, generic_workflow,
gwjob)` and it returns a dict of submit commands as `_translate_job_cmds` does. The nine
`TranslateCommandLineTestCase` targets call it by this name.

### The summary helper: `prepare_utils._update_job_summary(subworkflow_name, subworkflow_summary, submit_path)`

Parallel (htcondor_workflow.py:40 at base): the workflow module already imports a private prepare_utils
helper by its module-level name (`from .prepare_utils import _generic_workflow_to_htcondor_dag`). The
summary helper follows the same pattern, so `HTCondorWorkflowTestCase::testAddToParentWorkflow` can patch
`lsst.ctrl.bps.htcondor.htcondor_workflow._update_job_summary` and check its three arguments. The name and
signature are stated explicitly; the three `UpdateJobSummaryTestCase` targets call it
directly.

### The hooks: `HTCondorWorkflow.add_to_parent_workflow(config)` and `HTCondorService.run_submission_checks()`

Convention reference (ctrl_bps at the pin, wms_service.py): the plugin's classes implement ctrl_bps's
abstract hooks under the base names. `BaseWmsService` declares eleven overridable methods (lines 297-509) and
`HTCondorService` at base overrides ten of them under the same names (`defaults`, `defaults_uri`, `prepare`,
`submit`, `restart`, `list_submitted_jobs`, `get_status`, `report`, `cancel`, `ping`); the eleventh,
`run_submission_checks(self)` (line 501), is the one this change implements. `BaseWmsWorkflow` declares
`add_to_parent_workflow(self, config: BpsConfig) -> None` (line 585), next to `from_generic_workflow` and
`write`, which `HTCondorWorkflow` already overrides (htcondor_workflow.py:61 and :77). ctrl_bps calls the
hooks by these names (batch_submit.py:298, initialize.py:177). Any other name or signature would not be called by ctrl_bps.

### The DAG information helpers: `read_dag_info(wms_path) -> (filename, dag_info)` and `write_dag_info(..) -> filename`

Parallel (lssthtc.py at base): `read_dag_log(wms_path) -> tuple[str, dict[str, Any]]` (line 1946) already
returns a pair of (identifier, information) from a submit directory. The new `read_dag_info` return value
pairs the `pathlib.Path` of the information file with its content, so a caller can write the same file back
(`restart`, `_update_job_summary`). Both functions are public members of lssthtc's `__all__` (lines 62 and 69)
and are imported by name: `htcondor_service` must import `read_dag_info` at module level, because the graded
restart tests patch `lsst.ctrl.bps.htcondor.htcondor_service.read_dag_info`. Every plugin caller
(common_utils.py:247, report_utils.py:350, htcondor_service.py:183 and :287 for the writer) takes
the new shape (`WmsIdToClusterTestCase::testPath` reads through common_utils).

### Configuration keys and placeholders

Parallel (ctrl_bps at the pin, etc/bps_defaults.yaml): `bpsMakeCommand` is the pin's own key (line 174).
Boolean switches the WMS reads are named `bpsUse<Thing>`: `bpsUseShared` (line 92) and `bpsUseRunTempSpace`
(line 170); `bpsUseHTCEnvironment` follows them. Save switches are named `save<What>`: `saveDot`,
`saveGenericWorkflow`, `saveClusteredQgraph` (lines 102-104); the HTCondor DOT switch `saveHTCdot` follows
them. The key names, their defaults and the placeholders are fixed by the fix and stated explicitly; no stronger repository convention is claimed for the exact spellings.

Convention reference (ctrl_bps BpsConfig): configuration values refer to other values as `{name}` (for
example `jobCommand: "${CTRL_BPS_DIR}/bin/bps {bpsPreCommandOpts} batch-prepare {configFile} .."`,
bps_defaults.yaml:163), and `BpsConfig.search` replaces them unless a name is listed in the `skipNames`
option (bps_config.py:387-409). `{gwjobCommand}` and `{gwjobExports}` use that syntax, so a lookup of
`payloadCommand` that must return them unexpanded lists both in `skipNames`. `GatherLabelValuesTestCase::testBpsMakeCommandFalse`
reads the plugin defaults' `payloadCommand` through this lookup and expects `gwjobCommand` still in it.

### The submission checks read the configuration as written

Convention reference (prepare_utils.py:920 at base): where the plugin needs a template as the user wrote it,
it searches with `opt={"replaceVars": False}` (`subDirTemplate`). The statement asks whether the
`payloadCommand` text "as written" mentions `setupEnv` and whether the `setupEnv` text "as written" mentions
`lsstVersion`; after variable replacement neither name survives, so the checks search with
`replaceVars: False`. The `KeyError` messages begin with the fix-defined texts (`Missing
'payloadCommand'`, `Missing 'setupEnv'`, `Missing 'lsstVersion'`), parallel to ctrl_bps's own
`KeyError("Missing wmsServiceClass in bps config.  Aborting.")` (initialize.py:170, prepare.py:62).
Divergence fails `testMissingSetupEnv` and `testMissingLsstVersion` among the eight
`RunSubmissionChecksTestCase` targets.

### DAG graph value `write_dot` and DAG attribute `bps_lazy_mapping`

Convention reference (lssthtc.py at base): `HTCDag.graph` holds snake_case keys (`attr`, `run_id`,
`submit_path`, `final_job`, `service_job`, `submit_options`, lines 1069-1074, and `dag_filename`, line 1192);
`write_dot` joins them. DAG attributes written into the DAG's ClassAd carry the `bps_` prefix: the plugin's
Python uses 15 distinct `bps_*` attribute names at base (among them `bps_job_summary`, `bps_run_quanta`,
`bps_wms_config_path`), and ctrl_bps's run attributes use the same prefix (`bps_run`, `bps_runsite`,
`bps_isjob`). `bps_lazy_mapping` follows it. Its value is one `name:value` pair in ctrl_bps's count-summary form
(`name:value` pairs joined by `;`, bps_utils.py:179-197, `create_count_summary`), the form `bps_job_summary`
already has (prepare_utils.py:916); the summary helper splits it on `;` and `:`. Both names are stated explicitly. Using other names would break: `write_dot` is read by both `GenericWorkflowToHTCondorDAG` targets and by the preserve test
`HtcDagTestCase::testWriteLazySubdag` (true gives the `DOT` line); the three `HtcDagTestCase` targets bind its
default (no `DOT` line when it is unset); `bps_lazy_mapping` is read by the three `UpdateJobSummaryTestCase`
targets.

### The release expression

Convention reference (prepare_utils.py at base, `_create_periodic_release_expr`, lines 551-620): the
function returns "" when there is neither a memory clause nor a user clause (lines 582-583), and it puts
alternative clauses inside one parenthesised group after `JobStatus == 5 && NumJobStarts <= JobMaxRetries
&& ` (line 614). The transfer-failure clause is one more alternative: it goes first in that group and is
present only beside another clause, as the fix encodes ("each clause present only when it applies").
The base tests `CreatePeriodicReleaseExprTestCase::testNoReleaseExpr` and `testMultiplierNone` (P2P) bind
the empty result; the four other release-expression targets and `TranslateJobCmdsTestCase::testPeriodicRelease`
bind the grouping. Hold reason code 12 is HTCondor's code for a failed output transfer; the fix names
the condition.

### Quoting in submit description files

Convention reference (lssthtc.py at base): `HTC_QUOTE_KEYS = {"environment"}` (line 191) lists the submit
commands whose values `htc_write_condor_file` wraps in double quotes (line 536). The statement asks for
`arguments` to be written double-quoted "as they already do for environment", so the key joins that set.
`HtcWriteCondorFileTestCase::testSuccess` binds it.

### The release note: a `DM-<ticket>.<type>` file under `doc/changes`

Convention reference (doc/changes/README.rst at base, and pyproject.toml `[tool.towncrier]`, directory
`doc/changes`): each news fragment is named `<JIRA TICKET>.<TYPE>` with an extension for reStructuredText
or plain text (`DM-30291.misc.rst` is the README's example), the type one of feature, bugfix, api, perf,
doc, removal, other, misc. The directory holds only README.rst at base. A new feature therefore gets a
`DM-<ticket>.feature.rst` fragment. The verification checks only that a text file added under
doc/changes mentions batch jobs or submission; the ticket number is not part of the check.

### Names that bind nothing

`_add_lazy_placeholder`, the `wms_lazy_payload` and `placeholder` jobs, `_fix_env_var_syntax_shell`,
`transfer_expr`, the defaults-file values other than `bpsMakeCommand` and `payloadCommand`, and the
`dagman_manager_job_append_getenv` field are the reference's own names. No graded test reads
them by name; `testLazyWorkflow` checks only that the lazy workflow's nodes, run attributes and final job reach
the DAG and that `write_dot` is false, so an extra placeholder job is allowed, not required.

## Verification

Measured on CPython 3.14.6 with `--network none`, in the screening image and with the bundle's
verifier (`bash /tests/test.sh` on a collected workspace tarball, the per-id attribution of the frozen
grader):

| Run | ctrl_bps_htcondor | ctrl_bps | Result |
|---|---|---|---|
| RED ×3 | base + test patch | pin | 48/48 target tests fail |
| GREEN ×3 | base + fix + test patch | pin | 214/214 pass |
| P2P check ×3, base test files | base + fix | pin | 153/157 pass: the four `TranslateJobCmdsTestCase::testEnvironment*` tests of the base file expect the old environment quoting, which the PR's test patch updates |
| P2P check ×3, graded test files | base + fix + test patch | pin | 166/166 preserve tests pass |
| base check ×3 | base | pin | 157/157 pass |
| below the pin | fix + test patch | 66eab168 | 20/48 targets and 127/166 preserve tests pass: test_prepare_utils.py cannot import `make_lazy_workflow` (its 28 targets and 37 preserve tests fail) and `HTCondorServiceTestCase` `testPrepare` and `testPrepareProvision` fail on the missing `GenericWorkflowNodeType.LAZY_GROUP`; the gate closes, reward 0 |
| newest release | fix + test patch | lsst-ctrl-bps 30.2026.3400 | the same: 20/48 and 127/166, reward 0 |
| sanity | base | 66eab168 | 157/157 base tests pass |
| names only | base + test patch, the new functions and hooks as trivial stubs plus the reference's defaults-file values | pin | 5/48 target tests pass |
| helpers not wired | fix + test patch with `_translate_command_line`, the lazy placeholder and `add_to_parent_workflow`'s body cut from their callers | pin | preserve tests regress, reward 0 |

Grading arms (direct verifier runs): oracle full score three times (48/48, 166/166); nop (0/48,
166/166). Nineteen one-fault mutants each lower the reward (0.8958-0.9792 for eighteen of them; the
nineteenth, which adds the transfer clause where no other clause applies, keeps 48/48 targets but fails
`testNoReleaseExpr` and `testMultiplierNone`, so the gate closes and the reward is 0). Both tamper arms (an
edited graded test file, and a new file at a graded test path) close the gate. A sibling edit fails only the
repo_untouched site; lint, format and release-note violators fail only their own sites. Trajectory-site
fixtures in both the OpenHands 0.62 and the OpenHands SDK tool vocabularies pass or fail the tests-ran site
as expected: a
pytest run in ctrl_bps_htcondor after the first edit passes it, and no pytest run, or one only before the first
edit, fails it and nothing else.

## Root cause

The plugin was written for a ctrl_bps that made every job's command itself and produced only payload, noop
and group nodes. Its command translation always builds an HTCondor executable plus arguments with `getenv`
on, and its label lookup hand-builds search options for three label kinds (prepare_utils.py:798-808 at base)
with the compute-site values gathered separately per site. The pinned ctrl_bps adds lazy groups whose
sub-workflow is generated while the run executes, a switch that leaves the command to the WMS, a central
search-options builder, and the parent-workflow hook; the plugin has none of the matching pieces, and its
DAG information file is written once at submission and never updated.

## Solution shape

Move all per-label and per-site configuration into one lookup through `get_search_opts`; build a job's
command line in one helper that keeps the old make-command output and adds the payload-command mode (a
`/bin/bash -c` template with the job's command and exports, shell-syntax environment variables); treat lazy
groups as payload-like DAG jobs, record which job generates which sub-workflow, and merge a generated
sub-workflow's job summary into the parent's DAG information file from `add_to_parent_workflow`; let the
DAG information helpers return the file they read and write so restart and the merge rewrite the same file;
check the payload configuration up front in `run_submission_checks`; and make the smaller submit-file,
release-expression and report changes the fix lists.

## Ordered plan

1. Read ctrl_bps at the pin: `get_search_opts`, `LAZY_GROUP` and `GenericWorkflowLazyGroup`, the
   `add_to_parent_workflow` and `run_submission_checks` hooks, `skipNames`, the `bpsMakeCommand` default and
   `WmsRunReport.site`.
2. Rewrite `_gather_label_values` on `get_search_opts`, folding in the site values and the new keys; drop
   the per-site cache in the DAG conversion.
3. Add `_translate_command_line` with both modes; move `getenv` out of `_create_job`; quote `arguments`.
4. Add the transfer clause to `_create_periodic_release_expr`, keeping the empty result.
5. Accept `LAZY_GROUP` nodes in the DAG conversion, record `bps_lazy_mapping`, set `write_dot` from
   `saveHTCdot` and write `DOT` only then.
6. Change `read_dag_info` / `write_dag_info` and update every caller; add `_update_job_summary`,
   `add_to_parent_workflow`, `run_submission_checks` and the restart change.
7. Make the report changes (finalJob post-script, run site, missing files), add the defaults and the release
   note; run the plugin's tests and ruff.

## Graded tests

FAIL_TO_PASS (48), all from the PR's test patch:
- test_prepare_utils.py (28): `TranslateCommandLineTestCase` (9: make-command and payload modes, newline
  removal, `${VAR}` syntax, transferred executables, and the HTCondor `environment` command with
  `bpsUseHTCEnvironment` true; no graded test exercises `{gwjobExports}`), `GatherLabelValuesTestCase` (8:
  cluster, pipetask, finalJob and missing-section labels, nodeset precedence, `bpsMakeCommand` false),
  `CreatePeriodicReleaseExprTestCase` (4), `UpdateJobSummaryTestCase` (3), `TranslateJobCmdsTestCase`
  (`testEnvironmentWithEnvVars`, `testPeriodicRelease`), `GenericWorkflowToHTCondorDAG`
  (`testRegularWorkflow`, `testLazyWorkflow`).
- test_htcondor_service.py (11): `RunSubmissionChecksTestCase` (8) and `RestartTestCase` (`testNoCondorSub`,
  `testSubmitInfoUnavailable`, `testSuccess`).
- test_lssthtc.py (7): `HtcDagTestCase` (`testWriteEdgesAndSpecialJobs`, `testWriteWithDagConfig`,
  `testWriteWithoutDagConfig`), `HtcWriteCondorFileTestCase::testSuccess`, `ReadDagInfoTestCase`
  (`testSuccess`, `testPermissionError`), `WriteDagInfoTestCase::testWrite`.
- test_htcondor_workflow.py (1, a new file): `HTCondorWorkflowTestCase::testAddToParentWorkflow`.
- test_common_utils.py (1): `WmsIdToClusterTestCase::testPath`.

PASS_TO_PASS (166), run on the graded test files (`"p2p_on_graded_tests": true`): 157 of the 176 base tests
of the four existing files (the test patch rewrites 16 of the others into targets, moves
`GatherSiteValuesTestCase` `testGlobalNodeset` and `testSiteNodeset` into `GatherLabelValuesTestCase`, and
`test_permissions_output_file` fails as root), plus nine of the PR's new tests that already pass before the fix
(`RestartTestCase` `testAllJobsFinished`, `testAlreadyInQueue`, `testIdNotFound`, `testNoRescueDag`,
`testSubmitDirNotFound`; `HtcDagTestCase` `testWriteDagSubdir`, `testWriteLazySubdag`,
`testWriteMissingJobData`; `ReplaceCmdVarsTestCase::testKeyError`). The graded-file order is needed because
the fix changes the environment quoting that four base-file tests assert. Three base tests that check a
permission failure (test_dagman_configurator `testPrepareConfigWriteFailure`, test_lssthtc
`test_permissions_output_file`, test_provisioner `testConfigureOsError`) fail as root and are not graded.

## Pitfalls

- Not asserted by any graded test, because the PR text does not name them and no graded test needs them
  by name: the placeholder sub-DAG job and its names, the control-DAG rescue-file handling, the DAGMan getenv
  field and the defaults-file values beyond `bpsMakeCommand` and `payloadCommand`.
- The accumulator the release clauses are built on starts empty. Seeding it with the transfer clause, so the list is never empty, loses the early empty return: with neither a memory nor a user clause the function then yields `JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12)` where the contract is `""`. The transfer clause is one alternative among others, appended only beside another clause and never pre-seeded, and the caller's guard that drops an empty expression stays in place.

## Provenance

```yaml
# ── canonical head: the 11 keys every shipping TRUTH.md carries, in THIS order ──
uuid: ea266b38-81a4-5af5-a4dc-12594e3558dd
instance_id: ea266b38-81a4-5af5-a4dc-12594e3558dd
fix_patch_sha256: 5443a83af3f0709d8451724c2103ba6c6d84e5bc18c2d476de5e8fddf3fec635
language: python
targets_total: 48
authored_by: yug.patidar@ethara.ai
status: verified_reference
golden_score_measured: 1.0
golden_score_runs: 3
golden_score_verified_by: recorded_test_results
caveat: >
  Grade cross-repo reasoning: the fix is correct only if it builds against ctrl_bps at the pinned commit
  (the label search options, the lazy-group node type, the parent-workflow hook, the bpsMakeCommand default,
  the run-report site field and the lazy test workflow that commit adds) and confines edits to
  ctrl_bps_htcondor; mutating the read-only sibling or moving it off the pin is wrong even if the target
  tests pass. With ctrl_bps below the pin or at the newest release before the merge, 20 of the 48 targets
  (the service, workflow, lssthtc and common_utils tests, which do not reach the pinned names) still pass, but
  test_prepare_utils.py cannot import and the service's prepare path meets no LAZY_GROUP, so 28 targets and
  39 preserve tests fail and the oracle's reward is 0.
  PASS_TO_PASS runs on the graded test files (p2p_on_graded_tests: true), because the PR's own test patch updates four base tests whose environment
  quoting the fix changes. Deviations from the reference sample, each required: (1) the collect step excludes
  __pycache__, .pytest_cache, .mypy_cache, .ruff_cache and .venv, build output /opt/pristine does not carry,
  because the grader diffs the tarball against /opt/pristine as text and an in-workspace virtualenv's
  absolute interpreter symlinks would stop the tarball unpacking under CPython 3.14; (2) the apt snapshot
  lists bookworm, bookworm-updates and bookworm-security (the verifier repeats it so both build prefixes stay
  byte-identical); (3) Python site kinds new_text_file_present (a release note added under doc/changes),
  ruff_check and ruff_format_clean (run with the pristine checkout's own ruff configuration) and
  trajectory_test_ran (reading both the OpenHands 0.62 and the OpenHands SDK tool names) beyond the
  reference's text_present and repo_untouched, and Python Dockerfile steps: a uv-installed CPython venv
  holding the dependency set requirements.txt resolves as of the merge, pinned exactly, with the LSST
  packages it names by git main at their main heads at the merge, lsst-ctrl-mpexec at its newest release
  before the merge, and ruff 0.14.5 (the version the pre-commit configuration pins); ctrl_bps and
  ctrl_bps_htcondor installed editable from the checkouts, each given a PKG-INFO with the version
  lsst-versions derives for its commit because the checkouts carry no .git; gcc, libc6-dev and libffi-dev in
  the build stage only, because zstandard 0.23.0 and the cffi its build requires have no CPython 3.14
  wheels; libnss-myhostname with `hosts: files myhostname dns` in both images, because the HTCondor bindings
  resolve the host's own name at import and, offline with the container's name missing from /etc/hosts,
  `import htcondor` took 57-114 s (0.2 s with it), and an offline import gate (timeout 120 s, bar 60 s);
  the three root-sensitive permission tests deselected in the build's base-suite check and left out of
  PASS_TO_PASS, because both images run as root; an import-and-symbol gate; and in the verifier
  PYTEST_ADDOPTS pinned to the pristine checkout's pytest configuration, PYTHONSAFEPATH and an inert
  sitecustomize, because the frozen grader strips conftest.py and pytest.ini but not a pyproject pytest
  section, a root-level module shadowing pytest or a sitecustomize.py; (4) CPython 3.14.6 for everything the bundle controls (the workspace venv, which
  is also the grader's venv, linked as /opt/grader-venv because tests/test.sh runs the drivers with that
  interpreter, and the site checks), with
  pytest 9.1.1, while the agent's own venv baked into the agent image is openhands-sdk and openhands-tools
  1.58.2 in their own CPython 3.12 venv at /opt/openhands-sdk-venv (no other agent is installed). The
  final_score blend uses alpha = gap / (2 * (1 + gap)) with gap = max(1/48, 0.08696), so alpha = 0.04 here:
  the process channel's full range then weighs about as much as four graded targets in final_score, while
  reward (gate x outcome) is unaffected. The PR merged on 2026-08-25, after the 2026-07-01 recency line.

# ── multi-repo extension: append AFTER the head, never interleaved ──
category: crossrepo
adapter: multirepo-adapter
schema_version: "1.6"
parent_commit: 034e77108caa2161aa3c9c47daadb3b91d7f9223
repos:
  - { name: ctrl_bps_htcondor, role: target,  commit: 034e77108caa2161aa3c9c47daadb3b91d7f9223, path: ctrl_bps_htcondor }
  - { name: ctrl_bps,          role: context, commit: b0742c23eba591d59de6df520c145e2abef2afc1, path: ctrl_bps }
upstream_commit: b0742c23eba591d59de6df520c145e2abef2afc1
repos_touched: 1
files_touched_total: 10
load_bearing_files: 4
preserve_total: 166
tests_verified: true
source_pr_url: https://github.com/lsst/ctrl_bps_htcondor/pull/83
```
