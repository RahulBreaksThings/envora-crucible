# Run the bps submit stages as HTCondor batch jobs

## Description

Add the code the HTCondor plugin needs to run the `bps submit` processes as
batch jobs ("Allow bps submit stages to be run in compute jobs"). This is
limited to the same cluster with shared filesystems, and it includes handling
of lazy subdags. Along with it:

- make writing the DOT file optional;
- update the handling of job environments and file transfers;
- fix reporting a `finalJob` failure when only the DAG failed;
- add the run site to reports;
- fix reports crashing when files are missing.

A release note in `doc/changes` describes the user-visible change.

## Expected Behavior

Job command lines:

- `bpsMakeCommand` true (the default): the command line is built as before,
  and it carries `getenv = "True"`.
- `bpsMakeCommand` false: the job runs `/bin/bash` (`transfer_executable` is
  `"False"`, no `getenv`) with arguments `-c '<command>'`. `<command>` is the
  label's `payloadCommand` with all newlines removed, with `{gwjobCommand}`
  replaced by the job's executable followed by its placeholder-replaced
  arguments, and with `{gwjobExports}` replaced by `export NAME='value';`
  statements for the job's environment (nothing when `bpsUseHTCEnvironment`
  is true).
  In this mode, `<ENV:NAME>` in the executable or arguments becomes `${NAME}`.
  An executable that is to be transferred is added to the job's input files
  (a WMS-transferred file named like the generic executable) and run as
  `chmod u+x <file name>; ./<file name> <arguments>`.
- Environment values are always single-quoted (`NAME='value'`), and
  `<ENV:NAME>` in them becomes `${NAME}`. The HTCondor `environment` command is
  set only when `bpsUseHTCEnvironment` is true.
- Submit description files write `arguments` double-quoted, as they already
  do for `environment`.
- Automatic release also covers jobs held because an output file could not be
  transferred: the clauses after `JobStatus == 5 && NumJobStarts <= JobMaxRetries && `
  become `(HoldReasonCode =?= 12 || <memory clause> || <user clause>)`, with
  each clause present only when it applies. When neither a memory nor a user
  clause applies, the transfer clause is also omitted and the release
  expression stays empty.

Per-label values (`_gather_label_values(config, label)`) now include the
compute-site values. They are looked up with the label's search options from
`ctrl_bps`, so a site value overrides a global one. The result holds exactly:

- `attrs` and `profile`, from the label's `profile.condor`;
- `overwriteJobFiles`, true when unset;
- `releaseExpr`, when set;
- `bpsUseShared`, false when unset;
- `memoryLimit`, when set or found in the pool;
- `nodeset`, when set;
- `bpsMakeCommand`, true when unset;
- `bpsUseHTCEnvironment`, defaulting to the `bpsMakeCommand` value;
- `payloadCommand`, only when `bpsMakeCommand` is false, with
  `{gwjobCommand}` and `{gwjobExports}` left unexpanded;
- every other key of the job's `site.<computeSite>` section that is not
  already present.

The plugin defaults set `bpsMakeCommand: true` and give a default
`payloadCommand` that runs `{gwjobCommand}`.

`HTCondorService.run_submission_checks()` checks the configuration only when
`bpsMakeCommand` is false. It raises `KeyError` in these cases:

- `Missing 'payloadCommand'` when no `payloadCommand` is set;
- `Missing 'setupEnv'` when the `payloadCommand` text, as written in the
  configuration, mentions `setupEnv` and no `setupEnv` is set;
- `Missing 'lsstVersion'` when that `setupEnv` text, also as written, mentions
  `lsstVersion` and no `lsstVersion` is set.

Otherwise it returns `None`.

DOT file and DAG writing:

- The DAG file gets its `DOT <name>.dot` line only when the DAG's `write_dot`
  graph value is true.
- `_generic_workflow_to_htcondor_dag` sets that value from `saveHTCdot`
  (true/false, default false: whether condor_dagman outputs a DOT
  representation of the workflow DAG).
- Lazy-group nodes (`GenericWorkflowNodeType.LAZY_GROUP`) become DAG jobs, as
  payload jobs do.
- The DAG records which job generates the sub-workflow in its
  `bps_lazy_mapping` attribute, as `<sub-workflow name>:<generating job name>`.

Job summaries and restart:

- `_update_job_summary(subworkflow_name, subworkflow_summary, submit_path)`
  reads the DAGMan job information in `submit_path` and adds
  `subworkflow_summary` to the DAG job's `bps_job_summary`, joined by `;`. It
  goes right after the `<generating job>:1` entry when `bps_lazy_mapping`
  names this sub-workflow, and at the end otherwise. The function then writes
  the information back to the same file.
- `HTCondorWorkflow.add_to_parent_workflow(config)` calls it with the
  workflow's name, its DAG's `bps_job_summary` attribute and
  `config[".bps_defined.submitPath"]`.
- `restart` reads the run's DAGMan job information before it backs up the
  previous attempt. After resubmitting, it writes the new information to that
  same file, keeping the previous `bps_job_summary` and `bps_run_quanta`
  values.

The read-only reference repository `lsst/ctrl_bps`, at its pinned, unreleased
commit `b0742c23eba591d59de6df520c145e2abef2afc1`, carries the submit-side
changes this one builds on.

The workspace's Python environment is complete and works offline: run the
tests from `ctrl_bps_htcondor` with `python -m pytest` without installing or
upgrading packages, and run them before you finish. Keep every Python file
you change clean under the repository's ruff hooks.

## Required interface

Use these exact names and shapes:

- `lsst.ctrl.bps.htcondor.prepare_utils._translate_command_line(cached_vals,
  generic_workflow, gwjob)` returns the dict of the job's command-line submit
  commands (`executable`, `transfer_executable`, `arguments`, `getenv`,
  `environment`), leaving out those that do not apply. It reads `bpsMakeCommand`, `bpsUseHTCEnvironment`,
  `payloadCommand` and `bpsUseShared` from `cached_vals`, and
  `_translate_job_cmds` uses it.
- `prepare_utils._update_job_summary(subworkflow_name: str,
  subworkflow_summary: str, submit_path: str) -> None`, imported into
  `htcondor_workflow`, which calls it by that module-level name.
- `HTCondorWorkflow.add_to_parent_workflow(self, config: BpsConfig) -> None`
  and `HTCondorService.run_submission_checks(self)`.
- `lssthtc.read_dag_info(wms_path)` returns `(filename, dag_info)`, where
  `filename` is the `pathlib.Path` of the info file. `htcondor_service`
  imports it, and `restart` calls it by that module-level name.
- `lssthtc.write_dag_info(filename, schedd_dag_info)` returns `filename`.
- Configuration keys `bpsMakeCommand`, `bpsUseHTCEnvironment`,
  `payloadCommand` (placeholders `{gwjobCommand}` and `{gwjobExports}`),
  `setupEnv`, `lsstVersion` and `saveHTCdot`; DAG graph value `write_dot`; DAG
  attribute `bps_lazy_mapping`.

The repository is at `ctrl_bps_htcondor`, checked out at commit
`034e77108caa2161aa3c9c47daadb3b91d7f9223`.

---

## Workspace

The following repositories are pre-installed in your workspace and available for import:

| Repository | Path |
|---|---|
| `lsst/ctrl_bps_htcondor` | `ctrl_bps_htcondor` |
| `lsst/ctrl_bps` | `ctrl_bps` |

Consult `ctrl_bps` to determine the exact definitions the target expects. Do not modify anything under that checkout, and do not add or edit tests or fixtures, even where your change makes an existing test fail or stop running.
