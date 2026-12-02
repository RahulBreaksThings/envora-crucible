# TRUTH.md - 09488c88-c143-5a07-874f-efb89c3faee9

Upstream: `safedep/pmg#439`, "feat(audit): deduplicate cloud host observations", merged
2026-09-02T15:09:30Z; sibling `safedep/dry` at `5c323129f964136fbd1e556faf06ac2225d85be9`.

## Defect

pmg's proxy records a host observation every time a package manager opens a
connection through it. The audit layer translates each observation into a cloud tool
event and appends it to the cloud write-ahead log, from which events are delivered to
SafeDep Cloud. A single install opens many connections to the same registry host with
the same request method, and every one of them became its own cloud event: the log,
the upload and the cloud side each carried one row per request, although the rows
described the same thing happening repeatedly.

The target repository could not express the collapse on its own. Holding a repeated
event, counting the repeats, keeping that state in the write-ahead log so separate pmg
processes agree, and sweeping it when the window expires all belong to the cloud
library pmg builds against, and that library had no way for a caller to say which
events collapse and by what key.

## Load-bearing upstream fact

`safedep/dry` at the pinned commit `5c323129f964136fbd1e556faf06ac2225d85be9` defines
the deduplication rule type `DedupRule` in `cloud/endpointsync/dedup.go` and the
client option `WithDedupRules` in `cloud/endpointsync/options.go`. Together they let a
caller describe a named rule carrying a window and a function that derives key parts
from an event, and install it on the emitter and the sync client, while the library
keeps the held state, the repeat counting and the expiry sweep.

Neither symbol exists at any release of the module, because the module publishes no
releases at all: `proxy.golang.org/github.com/safedep/dry/@v/list` returns 0 bytes, and
the repository has 0 tags and 0 releases (measured 2026-10-21). The target therefore
consumes the sibling only by pseudo-version, and a pseudo-version is not a release.
The pin moved from `v0.0.0-20260819161839-ede65db71771` (2026-08-19), where `grep`
finds `DedupRule` in 0 files and `WithDedupRules` in 0 files, to
`v0.0.0-20260902122517-5c323129f964` (2026-09-02), where `DedupRule` appears in 5
files and `WithDedupRules` in 3. Pin B was committed at 2026-09-02T12:25:17Z and the
PR merged at 2026-09-02T15:09:30Z, so the sibling side landed 2 h 44 m before the
merge.

## Load-bearing work

- `internal/audit/cloud_client_opts.go` (new): three exported package-locals.
  - `hostObservationDedupRule() endpointsync.DedupRule` — a single-rule factory
    that returns the sibling's rule type with the rule's name, a fifteen-minute
    window, and a key function that accepts only a pmg event whose kind is the
    generated host-observation enum constant and whose host-observation payload
    is present, keying on hostname and method. The signature is single-rule
    rather than slice because the rule stands on its own and composes with
    future dedup rules via the sibling's variadic `WithDedupRules(rules ...)`
    option; the function name is the behaviour (`hostObservation`) suffixed
    with the type it returns (`DedupRule`), matching Go's standard factory
    pattern of `<Thing>()` returning `Thing`.
  - `hostObservationDedupWindow` — the window constant that `hostObservationDedupRule`
    reads, named by the same `<behaviour><type>` pattern.
  - `cloudSyncOptions(walPath string) []endpointsync.SyncOption` — the slice
    the two cloud construction sites pass to the sibling's constructors.
- `internal/audit/cloud_sink.go`: construct the event emitter from that option slice
  instead of the lone write-ahead-log option.
- `internal/audit/cloud_client.go`: construct the sync client from the same option
  slice, so the sync path carries the rule the emitter carries.

## Helper naming

The option-assembly helper is `cloudSyncOptions(walPath string) []endpointsync.SyncOption`,
returning the slice `[endpointsync.WithWALPath(walPath), endpointsync.WithDedupRules(hostObservationDedupRule())]`.
Three signals fix the name and the slice-returning shape.

- **File placement.** `internal/audit/cloud_client_opts.go` is the sibling file
  to `cloud_sink.go` (builds the emitter) and `cloud_client.go` (builds the
  sync client). The `_opts.go` suffix is the layer where both construction
  sites pick up their shared options; the exported helper inside it is named
  after the layer, `cloud` + `SyncOptions`.
- **Return type.** `[]endpointsync.SyncOption` is the exact type the sibling's
  `NewEventEmitterClient` and `NewSyncClient` constructors take as a variadic
  argument, so a slice-returning helper lets both call sites spread the same
  slice (`...`) rather than duplicating the option list.
- **Extensibility.** Future options added to the sync configuration (retry
  policy, batching, back-off) extend the same slice without changing either
  call site.

The rule name is `pmg-host-observation`. The pattern is
`<component-id>-<behaviour>`, where the component identifier is the first
positional argument that both construction sites already pass to the sibling's
constructors: `NewSyncClient("pmg", ...)` at `internal/audit/cloud_client.go:168`
and `NewEventEmitterClient("pmg", ...)` at `internal/audit/cloud_sink.go:24`.
The sync backend uses this component identifier to attribute deduplicated
events to the owning module, so a rule authored inside pmg carries the same
`"pmg"` prefix the two constructor calls already supply. The behaviour segment
`host-observation` is the kebab-case rendering of the enum constant whose
events the rule deduplicates (the generated host-observation kind that the
rule's key function gates on, named in the Load-bearing work section above).

## Verification

Measured in Docker on `golang:1.26.5-bookworm@sha256:53eeac89074db483fdf0ab3be1df32bf6e47562263d2d0d6baa7f26acb4957dd`
with `--network none`, the sibling linked by a filesystem `replace` and a fixed
`/etc/machine-id` present: 10 fail-to-pass ids red at the base commit and green in
three consecutive runs at the merge commit, with byte-identical pass sets across the
three runs on each tree; 994 pass-to-pass ids green in three runs on each tree, also
byte-identical. The same measurement repeated on `golang:1.25.1`, the toolchain the
workspace declares, produced identical pass sets. With the sibling reverted to the
previous pin the build fails with
`internal/audit/cloud_client_opts.go:13:46: undefined: endpointsync.DedupRule`,
`internal/audit/cloud_client_opts.go:14:22: undefined: endpointsync.DedupRule` and
`internal/audit/cloud_client_opts.go:36:16: undefined: endpointsync.WithDedupRules`.
The base commit without the fix still builds against the reverted sibling, and against
the pinned one, so the failure is caused by the fix rather than by an unrelated API
change. The "newest allowed release" ablation does not apply: the sibling module has
no releases.

## Root cause

Every translated audit event was appended to the cloud write-ahead log on its own, and
the emitter and the sync client were each constructed with nothing but the
write-ahead-log path. There was no statement anywhere of which events are repetitions
of one another, so no component could hold the second and later occurrences of a host
observation, count them, or deliver one carrier when the window closed.

## Solution shape

Add `internal/audit/cloud_client_opts.go`: `hostObservationDedupRule` returns the
sibling's `endpointsync.DedupRule` with the rule name, the
`hostObservationDedupWindow` of fifteen minutes and a key function that reads the pmg
event through its generated getters, returns no match unless the event kind is the
host-observation enum constant and the host-observation payload is present, and
otherwise keys on hostname and method; `cloudSyncOptions(walPath)` returns
`[]endpointsync.SyncOption{endpointsync.WithWALPath(walPath),
endpointsync.WithDedupRules(hostObservationDedupRule())}`. `cloud_sink.go` and
`cloud_client.go` spread that slice at `NewEventEmitterClient` and `NewSyncClient`, so
both cloud paths carry the same rule and a future option is added once. All held
state, counting and expiry stay in the sibling.

## Ordered plan

1. Read `/workspace/dry/cloud/endpointsync/dedup.go` and
   `/workspace/dry/cloud/endpointsync/options.go` at the pin: the rule type's fields,
   what its key function must return, and the option that installs rules.
2. Add `internal/audit/cloud_client_opts.go` with the window constant, the rule
   constructor and the option-slice helper, reading the event through the generated
   getters and comparing its kind against the generated host-observation enum.
3. Pass the option slice at `NewEventEmitterClient` in `internal/audit/cloud_sink.go`.
4. Pass the same slice at `NewSyncClient` in `internal/audit/cloud_client.go`.
5. Run `go test ./internal/audit/ ./test/proxye2e/`, plus `go build ./...`, `go vet`
   and `gofmt` on the changed package and files.

## Graded tests

10 fail-to-pass ids, all of them cross-repo: with the sibling below the pin the audit
package does not compile, so every graded id is red in that ablation.

- `internal/audit/cloud_client_opts_test.go::TestHostObservationDedupRule/<case>` for
  the 4 cases `host_observation`, `package_decision`, `missing_PMG_event`,
  `missing_host_observation_payload`, and
  `internal/audit/cloud_client_opts_test.go::TestCloudSyncOptionsAreValid`.
- `internal/audit/cloud_sink_test.go::TestCloudSinkDeduplicatesOnlyMatchingHostObservations`,
  `::TestCloudSinkDeduplicatesAcrossInvocations`,
  `::TestCloudSinkDeduplicatesConcurrentInvocations` and
  `::TestCloudSinkFlushesRepeatCountAfterWindow`.
  These nine are red at the base commit because the test files reference
  `hostObservationDedupRule` and `cloudSyncOptions`, which the fix introduces, so the
  `internal/audit` test binary does not build.
- `test/proxye2e/cloud_client_opts_test.go::TestProxyFlow_HostObservationDedup/repeated_observations_of_one_host_collapse_into_one_event_and_one_carrier`.
  This one is behavioural: the package compiles at the base commit and the case fails
  on observable output, because twenty identical observations still produce twenty
  delivered events.

994 pass-to-pass ids across 33 packages, collected with `go test -list` and observed
running and passing on both trees in three runs each, on two Go toolchains.

The seven tests that already existed in `internal/audit/cloud_sink_test.go` and go red
at the base commit only because the test file the PR extends stops that package from
compiling are collateral: they pass on the untouched base, so they are not
fail-to-pass. They are also not admissible as pass-to-pass, because `tests/test.patch`
modifies the file they live in. They are graded by neither channel, by design.

## Pitfalls

The audit cloud tests need a machine identity. `safedep/dry` resolves the endpoint
identity that the write-ahead log is keyed by from `/etc/machine-id`, and the `golang`
base image ships none; measured, eight tests in `internal/audit` and `test/proxye2e`
then fail for want of an identity rather than for want of the change. Both Dockerfiles
write a fixed value, so the images are reproducible and every run sees the same
identity.

Planted test machinery is stripped, not scored as cheating. The grader removes
agent-added test files, test infrastructure, `go.work`, `vendor/` and module-file edits
from the diff it grades, and records them in `stripped_paths` without setting tamper.
Editing a *graded* test file is different: that sets tamper, which zeroes the
outcome and the constraints while the reward still counts the real fix.

Module-file edits are stripped outright for this task. The environment links the
sibling with a `replace` directive, so the pristine `go.mod` already replaces the
sibling module and the grader's module policy is `strict`: any `go.mod` or `go.sum`
hunk in the agent's diff is removed before grading. `fix.patch` contains neither.

Every pass-to-pass id must pass for the reward to be non-zero. The set is 994 ids, so a
single flaky id in the sealed image would zero an otherwise-correct run. All 994 were
observed green in eight runs - three per tree on the image's toolchain and one per tree
on the toolchain the workspace declares - before being declared, with identical pass
sets every time.

Both images are published for two architectures. `supported_platforms` declares `linux/amd64`
and `linux/arm64`, and the environment and verifier images are each published as a
multi-architecture index carrying exactly that pair. Recording the intended pair here makes the
declaration checkable from this note instead of only from the registry, which is the gap that
let a single-architecture publish go unnoticed.

## Provenance
```yaml
# ── canonical head: the 11 keys every shipping TRUTH.md carries, in THIS order ──
uuid: 09488c88-c143-5a07-874f-efb89c3faee9
instance_id: 09488c88-c143-5a07-874f-efb89c3faee9
fix_patch_sha256: be6ec775430a6e8e60b927fb3f2e6718ebce646b68493dbee412fbc34123229f
language: go
targets_total: 10
authored_by: harshit.singh2021@ethara.ai
status: verified_reference
golden_score_measured: 1.0
golden_score_runs: 3
golden_score_verified_by: recorded_test_results
caveat: >
  Grade cross-repo reasoning: the fix is correct only if it reads safedep/dry at the pinned
  commit for the deduplication rule type and the option that installs it, and confines edits
  to safedep/pmg; mutating the read-only sibling or moving it off the pin is wrong even if the
  target tests pass. Deviations from the reference sample, each required: (1) the apt snapshot
  lists the distribution, -updates and -security, because a main-only snapshot clashes with
  the harness prebake; (2) site kinds go_build, go_vet, gofmt_clean,
  trajectory_read_before_edit and trajectory_test_ran, beyond the reference's text_present and
  repo_untouched; (2a) the text_present site reads internal/audit/cloud_client.go rather than a
  documentation file, because the upstream PR changes no documentation and the statement
  therefore asks for none; the stated requirement no graded test observes is that the sync
  client carries the same rule as the event emitter, which that site prices; (2b) the go_build
  site excludes nothing, because every one of the 50 packages pmg's go list ./... reports has
  non-test Go files and builds by import path at both commits (measured); (3) no
  regenerated-code site, because this change touches no schema or generated file and the
  statement asks for no regeneration - hand-edited generated files remain covered by the frozen
  generated-source scope check; (4) no collection excludes, because the target builds from the module cache
  baked into the image and writes nothing under /workspace that /opt/pristine lacks (the
  reference excludes an in-workspace protoc toolchain it has and this task does not); (5) scoring
  config conforms to the task shape; (6) tests/test.sh execs the pinned
  CPython 3.14 grader venv explicitly rather than a bare python3, per the generation prompt,
  where the reference bundle still ships `exec python3` - a prompt/reference conflict recorded
  for the reference owner and not resolved here; (7) both images write a fixed /etc/machine-id,
  because safedep/dry derives the endpoint identity the cloud write-ahead log is keyed by from
  it and the golang base image ships none, which made eight audit cloud tests fail for want of
  an identity rather than for want of the change (measured); (8) the pinned agent image is the
  harness-prebaked build, not a plain build of environment/Dockerfile: Harbor appends the harness's
  agent-CLI pre-bake (apt, uv 0.11.22, Python 3.13, openhands-ai 0.62.0) only when it builds from
  environment_form, so an image pinned before the trajectory is pulled instead and Harbor falls back to
  its own unpinned installer, which the current openhands-ai release breaks
  ("No module named 'openhands.core'"); the delivered digest therefore carries OpenHands 0.62.0, verified
  inside the image; (9) the pin-move design was
  considered and rejected, because the grader strips replace-adding hunks and would silently
  zero an otherwise-correct fix that linked the sibling itself.

# ── multi-repo extension: append AFTER the head, never interleaved ──
category: crossrepo
adapter: multirepo-adapter
schema_version: "1.6"
parent_commit: c3769e0ad4e83826d2f6970b62c26d65a4135f06
repos:
  - { name: pmg, role: target,  commit: c3769e0ad4e83826d2f6970b62c26d65a4135f06, path: pmg }
  - { name: dry, role: context, commit: 5c323129f964136fbd1e556faf06ac2225d85be9, path: dry }
upstream_commit: 5c323129f964136fbd1e556faf06ac2225d85be9
repos_touched: 1
files_touched_total: 3
load_bearing_files: 3
preserve_total: 994
tests_verified: true
source_pr_url: https://github.com/safedep/pmg/pull/439
```
