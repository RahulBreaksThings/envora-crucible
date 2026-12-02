# TRUTH.md - 7f500fcd-71b9-5629-975a-565311e8ff42

## Defect

`doctl`'s Hosted Agents trigger command group can create triggers, list their
executions and print one execution, but it cannot end an execution that is still
running. A stuck webhook or cron execution has to be left to the platform's own
reclaim sweep or cleared by destroying the session by hand. The platform gained a
cancel call for a single execution of a single trigger, and `godo` — the API client
`doctl` builds on — gained the option type and the client method for it, but `doctl`
exposes neither.

## Load-bearing upstream fact

The cancel call reaches the platform through `godo`'s
`HostedAgentTriggersService.Cancel(ctx, triggerID, executionID, *godo.HostedAgentTriggerCancelExecutionOptions)`.
Both the method on the interface and the `HostedAgentTriggerCancelExecutionOptions`
type (whose `Force` field is what `--force` sets) exist only at the pinned, unreleased
`godo` commit `187a35d4a8036a4f097af30d3addca6311b8a406`, committed 2026-09-24T16:25:40Z,
five days before this PR merged on 2026-09-30T12:08:19Z.

`doctl` required `godo v1.215.0` before this PR. That release, published
2026-09-24T11:24:30Z, is the newest `godo` release allowed by `doctl`'s module rule
before the merge, and it does not contain the option type; neither does any earlier
release on any reachable major line (checked 0 and 1 over 268 published versions).
The target therefore cannot be made to compile against any release `doctl`'s own
dependency rule admits — only against the pinned commit.

Measured: with the sibling checkout swapped to `v1.215.0` and the fix applied, the
build fails with
`do/agent_triggers.go:185:74: undefined: godo.HostedAgentTriggerCancelExecutionOptions`.

## Load-bearing work

Four layers, all additive:

1. `do/agent_triggers.go` — a `Cancel` operation on the `HostedAgentTriggersService`
   interface and its implementation, forwarding the trigger ID, the execution ID and
   the caller's force choice into the sibling's option type.
2. `do/mocks/HostedAgentTriggersService.go` — the mock for that interface, regenerated.
3. `commands/agent_triggers.go` — the `cancel-execution` subcommand, its `--force`
   flag, its example, and the runner that validates exactly two positional arguments,
   reads the flag, calls the service and renders the returned execution through the
   displayer the single-execution read already uses.
4. `commands/agents_help.go` — the help text constant the registration references.

## Interface conventions

The `HostedAgentTriggersService` interface in `do/agent_triggers.go` follows a strict
1:1 godo-wrapping convention: every method's name equals the godo client method's
name it forwards to.

| doctl method              | godo client method        |
|---------------------------|---------------------------|
| `List`                    | `List`                    |
| `Create`                  | `Create`                  |
| `Get`                     | `Get`                     |
| `Update`                  | `Update`                  |
| `Delete`                  | `Delete`                  |
| `RotateSecret`            | `RotateSecret`            |
| `ListExecutions`          | `ListExecutions`          |
| `GetExecution`            | `GetExecution`            |
| `GetBySession`            | `GetBySession`            |
| `ListReusableSessions`    | `ListReusableSessions`    |
| `ListWebhookProviders`    | `ListWebhookProviders`    |

The added cancel method extends this list. Since godo defines `Cancel` on the same
service, the doctl wrapper's name is `Cancel`. The `(triggerID, executionID, force)`
parameter signature already carries the "execution" context; the method name does
not repeat it, consistent with the rest of the interface.

## Verification

Measured in Docker with the network off, on the cross-repo-linked tree (doctl's
`vendor/` removed, `replace github.com/digitalocean/godo => /workspace/godo`):

| Screen | Expectation | Result |
|---|---|---|
| S1 base + test.patch | every F2P fails | 5/5 fail; `undefined: RunAgentTriggersCancelExecution` |
| S2 S1 + fix | every F2P passes | 5/5 pass |
| S3 pristine tests + fix | every P2P passes | 19/19 pass |
| S4 base, no fix | every P2P passes | 19/19 pass |
| Ablation, sibling at `v1.215.0` | fails naming the symbol | `undefined: godo.HostedAgentTriggerCancelExecutionOptions` |

S1–S4 were repeated three times with identical results. No graded id is skipped; no
graded id needs a live service, a container or the network.

## Root cause

`doctl`'s trigger service layer is a thin forwarder over `godo`. The platform's cancel
endpoint had no forwarder, so no command could reach it. The work is not inventing
behaviour but threading an operation that already exists one layer below through the
service interface, its generated mock, and the command surface.

## Solution shape

Mirror the shape of the group's existing single-execution read. Add the operation to
the service interface next to `GetExecution`, implement it as a one-line forward that
constructs the sibling's option type from the caller's force choice, regenerate the
mock with the repository's own generator, register the subcommand with the same
builder, writer and displayer wiring the siblings use, add its `--force` flag using
the repository's existing force-flag constants, and give it help text alongside the
group's other help text.

## Ordered plan

1. Read the pinned `godo` checkout to find the cancel method on the trigger service
   interface and the option type it takes.
2. Add the operation to `HostedAgentTriggersService` and implement it in
   `hostedAgentTriggersService`, forwarding the force choice.
3. Regenerate the mock for the changed interface with the repository's own generator.
4. Add the help text constant.
5. Register the `cancel-execution` subcommand with its `--force` flag and example, and
   write the runner: two positional arguments, distinct missing/too-many errors, flag
   read, service call, displayer for structured output, card otherwise.
6. Run the tests of the changed packages.

## Graded tests

F2P (5), all in `commands/agent_triggers_test.go`: `TestAgentTriggersCommand` and
`TestAgentTriggersGetExecution_TextMode` (both changed by the PR),
`TestAgentTriggersCancelExecution_JSONMode`, `TestAgentTriggersCancelExecution_TextMode`
and `TestAgentTriggersCancelExecution_Force` (added).

P2P (19): the unchanged test functions of that same file, measured passing at base and
with the fix.

F2P and P2P share one package. The F2P fail at base as a package build failure, because
the added tests reference the new command runner; the P2P run on the pristine test file,
which the fix leaves compiling because every change is additive.

## Pitfalls

- `TestAgentTriggersCommand` asserts the group's registered command list, so the
  subcommand is spelled exactly `cancel-execution`, as the user-facing CLI verb.
- The repository's own `scripts/regenmocks.sh` runs `go install go.uber.org/mock/mockgen@latest`,
  which a sealed run cannot resolve. The image pins `mockgen v0.6.0`, measured to be the
  version whose output is byte-identical to the mocks committed in this tree; the S6 site
  runs the script's own command line with that binary. The statement therefore points at
  the generator on `PATH`, not at `make mocks`.
- `doctl` vendors `godo` upstream. The environment deletes `vendor/` and replaces the
  module with the read-only sibling checkout, so the agent compiles against the pinned
  `godo` source itself. `fix.patch` consequently carries none of the PR's `go.mod`,
  `go.sum` or `vendor/` hunks — those are environment setup, not the answer.
- The `integration` package does not build at any commit, base included: its non-test
  files reference helpers that exist only in its build-tagged test files. The whole-module
  build site excludes it for that reason.
- Agent-added test files, module-file edits and `vendor/` edits are stripped by the
  grader without raising tamper; only a change to a graded test file sets tamper. Planted
  test machinery is stripped, not scored zero.

- Publishing either image for a single architecture: `supported_platforms` declares
  `linux/amd64` and `linux/arm64`, and the environment and verifier images are each
  published as a multi-architecture index carrying exactly that pair. The uv note in the
  caveat below explains why the musl static tarball is used on the amd64 half.

## Provenance

```yaml
# Canonical head: the fields every envora bundle records.
uuid: 7f500fcd-71b9-5629-975a-565311e8ff42
instance_id: 7f500fcd-71b9-5629-975a-565311e8ff42
fix_patch_sha256: 8556be532bb6ea02bdc0cb301dd5b54c3bde3cad143d23da4a845d4048b8fa56
language: go
targets_total: 5
authored_by: gourav.singh@ethara.ai
status: verified_reference
golden_score_measured: 1.0
golden_score_runs: 3
golden_score_verified_by: recorded_test_results
caveat: >-
  Measured on the cross-repo-linked tree outside Harbor (S1-S4 and the sibling ablation,
  three runs, network off); the Harbor arms and the pinned-image arm are open, and the
  image pins are absent until the registry push is authorised. Allowed deviations that
  apply: language-specific site kinds and Dockerfile build/link/gate steps; the task's
  scoring configuration; CPython 3.14 for everything the bundle controls. Two
  further deviations are specific to this task: doctl's vendor/ tree is deleted and the
  module replaced with the read-only sibling checkout, and mockgen is pinned at v0.6.0
  because the repository's own script installs it at @latest, which a sealed run cannot
  resolve. A third: the images install uv 0.11.22 from the musl static tarball,
  sha256-pinned per architecture, rather than the installer's glibc build, because the
  glibc build segfaults under QEMU on the amd64 half of the multi-arch build; the version
  is identical and the harness's own version assertion is kept.
# Multi-repo extension.
category: crossrepo
adapter: multirepo-adapter
schema_version: "1.6"
parent_commit: 048b0c571dc51905f88b3ae3122172bfdbf66b71
repos:
  - name: godo
    role: context
    commit: 187a35d4a8036a4f097af30d3addca6311b8a406
    path: /workspace/godo
  - name: doctl
    role: target
    commit: 048b0c571dc51905f88b3ae3122172bfdbf66b71
    path: /workspace/doctl
upstream_commit: f72a7cebc8b5378ca3e35ffd830f137c8824221a
repos_touched: 1
files_touched_total: 4
load_bearing_files:
  - do/agent_triggers.go
  - commands/agent_triggers.go
preserve_total: 19
tests_verified: true
source_pr_url: https://github.com/digitalocean/doctl/pull/1995
source_pr_title: Add cancel-execution command for Hosted Agents triggers
source_pr_merged_at: "2026-09-30T12:08:19Z"
sibling_license: MIT
target_license: Apache-2.0
```
