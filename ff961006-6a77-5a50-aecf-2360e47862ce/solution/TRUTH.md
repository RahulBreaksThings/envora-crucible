# TRUTH.md - ff961006-6a77-5a50-aecf-2360e47862ce

## Defect
Repository topology:
- target (fix lands here, editable): `trpc-agent-go` @ `45f287cf7eaf3542db00ff4ba0087ca7d3df45b5`, at `trpc-agent-go`.
- context (read-only upstream): `trpc-a2a-go` @ `aed2c1f02f9cb43e8d7eb9bd62f51585fbd2030a`, at `trpc-a2a-go`. This is a source-level read-across-edit-one task: only `trpc-agent-go` is edited and graded, while `trpc-a2a-go` is a co-checked-out read-only checkout at an unreleased commit of its v2 module (`trpc.group/trpc-go/trpc-a2a-go/v2`) that carries the load-bearing definitions the fix consumes. The environment requires that commit's pseudo-version and `replace`s the v2 module onto the checkout in the root, `test/` and `examples/` modules, so the pinned source is what the target builds against.

Announced issues:
1. trpc-group/trpc-agent-go#2472 ("a2a/v1: align with latest trpc-a2a-go v2"): the v1 remote A2A agent always talks JSON-RPC to the card's primary URL and ignores the card's interfaces (binding, tenant, protocol version); the v1 A2A server advertises its JSON-RPC endpoint without the trailing slash trpc-a2a-go mounts, so POSTs are redirected into GETs; the v1 retained-task example trusts a caller-supplied user header. This is the target PR.
2. The `trpc-a2a-go` side that adds the HTTP+JSON binding, the protocol binding names and the client binding and tenant options. Its commit is the pinned read-only commit.

The reference change touches 6 file(s) in 1 repo (3 library files, 2 example programs, 1 README) in go. 15 target test(s) observe the result and 38 preserve test(s) must keep passing. The oracle patch carries no test content: the graded tests arrive separately through `tests/outcome/test.patch` and are re-applied by the grader, so they are not the agent's work product.

## Load-bearing upstream fact
The fix consumes `client.WithProtocolBinding` (`client/options.go:29` in `trpc-a2a-go` at the pin), `client.WithTenant` (`client/options.go:39`) and the binding names `protocol.ProtocolBindingJSONRPC` / `protocol.ProtocolBindingHTTPJSON` (recognised in `client/binding.go:126-129`). They first appear in trpc-a2a-go commit `a12d84a6` (2026-08-06, "feat: support HTTP+JSON protocol binding") and are present at the pin `aed2c1f0` (2026-08-13). They are absent at the previous pin `f4f0b6dd` (2026-07-28) and from every v2 version on proxy.golang.org published before the PR merged on 2026-08-24: the only v2 versions are the pre-releases `v2.0.0-alpha.1`, `alpha.2` and `alpha.3` (newest 2026-07-22), and `alpha.3`'s source has no occurrence. `trpc-agent-go` consumes the v2 module through a go.mod pseudo-version, which admits exactly one commit. A measured ablation confirms this: with the sibling at the previous pin the fixed tree does not compile (`agent/a2aagent/v1/a2a_agent.go:207:49: undefined: client.WithProtocolBinding`), and with `v2.0.0-alpha.3` it fails on the same names plus `v0.WithDefaultBlocking`, which the base already needs.

## Load-bearing work
The reference change lands in 6 file(s):
- `trpc-agent-go` (target):
  - `agent/a2aagent/v1/a2a_agent.go` — `New` copies the card (and its interface slice) before use, normalizes a separate copy for signed cards so the stored signed card stays as supplied, and builds the working client from `resolveClientConfig`: `firstSupportedInterface` picks the first interface with a JSON-RPC or HTTP+JSON binding and a compatible declared version (a versionless entry only as fallback), `firstCompatibleVersionInterface` covers cards whose bindings are all unsupported, the selected binding and tenant become `client.WithProtocolBinding` / `client.WithTenant`, and the caller's explicit options are appended last. A card with interfaces but no compatible one fails with `agent card has no interface compatible with A2A protocol 1.0`. `isCompatibleProtocolVersion` accepts the empty version and numeric `1.0` / `1.0.x` only. An unsigned card still reports the resolved URL.
  - `server/a2a/v1/agent_card.go` — `NewAgentCard` advertises `normalizeJSONRPCEndpoint(host)`: the existing URL normalization plus a trailing slash on the escaped path, keeping escapes and the query.
  - `server/a2a/v1/server.go` — `buildA2AServer` copies the card's interface slice, calls the sibling's `NormalizeInterfaces`, rejects a signed card that normalization changed (`signed agent card requires normalization; provide a card signed with the final served URL`), and mounts JSON-RPC at the card's base path (`/` when empty) through `a2a.WithJSONRPCEndpoint`, before any extra option the caller passes.
  - `examples/a2aagent/v1/server/main.go`, `examples/a2aagent/v1/taskclient/main.go`, `examples/a2aagent/v1/README.md` — with `-retain-tasks` the example server reads API keys from `A2A_TASK_API_KEYS` (JSON key → user ID), authenticates `X-API-Key` with the sibling's API-key auth provider, advertises the scheme on the card and resolves task owners from the authenticated user; the task client sends `A2A_TASK_API_KEY` in `X-API-Key` instead of `X-User-ID`; the README documents both.
- `trpc-a2a-go` (context): none — read-only, carries the coupled definitions as a given.

Moving the workspace onto the pinned, unreleased `trpc-a2a-go` commit is done by the environment; the reference PR additionally bumped the go.mod/go.sum pins of the root, `test/` and `examples/` modules, but those manifests are not part of the shipped oracle patch because the environment already supplies the pinned source.

## Design rationale
Interface conventions, each verified by grep against the pristine image (`/opt/pristine/workspace/trpc-agent-go`, `/workspace/trpc-a2a-go`):
- Unexported predicates in these packages are named `is<Condition>` (`isToolCallEvent`, `isCodeExecutionEvent`, `isFinalStreamingEvent`, `isStructuredTaskErrorEvent` in `server/a2a`), and URL/payload rewrites are named `normalize<Thing>` (`normalizeProtocolMessage`, `normalizeTask`, `normalizeStreamingResult` in `server/a2a/server.go`; `ia2a.NormalizeURL` in `internal/a2a/url.go:25`). The two helpers the fix introduces, `isCompatibleProtocolVersion` and `normalizeJSONRPCEndpoint`, follow that scheme.
- The supported protocol version is the sibling constant `protocol.ProtocolVersionV1 = "1.0"` (`protocol/agentcard.go:78`); the compatibility error renders it, which yields the substring `no interface compatible with A2A protocol 1.0`.
- Card validation errors in `server/a2a/v1/server.go` are `errors.New` values returned from construction (`"agent card name is required"` at lines 95 and 136); the signed-card rejection is one more such value, matching the family.
- The sibling owns interface normalization (`(*AgentCard).NormalizeInterfaces`, `protocol/agentcard.go:84`) and primary-URL resolution (`PrimaryURL`, line 70); the target calls them instead of re-deriving the primary interface.
- Explicit client options are applied after card-derived ones because trpc-a2a-go options are last-writer-wins functional options; the order is what makes "explicit options take precedence" hold.
- `firstCompatibleVersionInterface` (the fallback path in `resolveClientConfig`, fix.patch:93-100) returns a versionless card entry when no declared binding version matches `1.0`. This path exists so that a caller who supplies `client.WithProtocolBinding` via `WithProtocolBinding` can bind to a card that carries no supported binding declaration: the versionless entry provides a resolved URL and base options, and then the caller's explicit option — appended last — overrides the binding via last-writer-wins semantics. Without this fallback the constructor would reject every card whose declared bindings are all unsupported, leaving callers with no way to override the binding programmatically.
- `buildA2AServer` compares a copy of the card after calling `NormalizeInterfaces` against the original and rejects any difference (fix.patch:499-502, `!reflect.DeepEqual(originalAgentCard, agentCard)`). The guard is necessary because `NormalizeInterfaces` may rewrite the primary URL or interface URL fields that are covered by the card's signatures; serving a card whose bytes differ from the signed bytes would invalidate every signature. A card that already carries its final served URL normalizes to itself, so `reflect.DeepEqual` is true and construction succeeds.

## Verification
Run the target tests recorded in `tests/config.json` (15) and confirm the preserve set (38) still passes. Only `trpc-agent-go` is editable; `trpc-a2a-go` is read-only, so the boundary the grader defends is that context repo and the graded test tree. Executed on `golang:1.26.10-bookworm` with `trpc-a2a-go` built from the pinned source, offline (`--network none`, `GOPROXY=off`): RED — base plus the test patch fails, because `isCompatibleProtocolVersion` and `normalizeJSONRPCEndpoint` are undefined, so neither graded library package compiles; GREEN — with the fix the 15 target tests pass and the 38 preserve tests stay green, identically in 3 runs; ABLATION — with `trpc-a2a-go` at the previous pin or at `v2.0.0-alpha.3` the fixed packages do not compile and every target test fails. Preserve tests run on the PR's version of the test files, because one preserve test exists only there. Full reward requires all 15 target tests green and all 38 preserve tests green.

## Root cause
trpc-a2a-go v2 grew an HTTP+JSON binding, binding and tenant client options, and interface normalization, and its JSON-RPC server mounts a non-root base path with a trailing slash; the v1 integration in trpc-agent-go predates all of it, so it neither configures the client from the card's interfaces nor advertises the endpoint the server actually mounts. The binding names and options live only in a newer, unreleased `trpc-a2a-go` revision than the one the workspace resolves at its base commit.

## Solution shape
In the remote agent's constructor, copy the card, keep signed cards untouched, select the first interface with a supported binding and a compatible version (versionless entries as fallback), configure the client with the sibling's binding and tenant options followed by the caller's options, and fail when the card has interfaces but none is compatible. In the server, advertise the endpoint with a trailing slash from the card helper, normalize a copy of the card, reject signed cards that normalization changes, and mount JSON-RPC at the card's base path unless the caller overrides it. In the retained-task example, authenticate API keys mapped to user IDs and scope tasks to that user, and document it.

## Ordered plan
1. Treat `trpc-a2a-go` (`trpc-a2a-go` @ `aed2c1f0`) as a read-only source of the coupled definitions; do not fetch or mutate it, and keep the dependency pinned to that unreleased commit.
2. Read the sibling's client options (`client/options.go`, `client/binding.go`), the protocol binding names and `AgentInterface`/`AgentCard` (`protocol/agentcard.go`), and the server's endpoint option (`server/options.go`).
3. Add `isCompatibleProtocolVersion` and the interface selection in `agent/a2aagent/v1/a2a_agent.go`, and build the client from the selected interface.
4. Add `normalizeJSONRPCEndpoint` in `server/a2a/v1/agent_card.go` and use it in `NewAgentCard`.
5. Copy and normalize the card, reject changed signed cards, and set the JSON-RPC endpoint in `server/a2a/v1/server.go`.
6. Move the retained-task example to API-key authentication with owner-scoped tasks and document it in `examples/a2aagent/v1/README.md`.
7. Confirm the 15 target tests pass and the 38 preserve tests still pass, without editing any graded test or the context repo.

## Graded tests
15 target test(s) must move from failing to passing:
- `agent/a2aagent/v1/a2a_agent_test.go::TestNewDoesNotMutateSuppliedAgentCardInterfaceBackingArray`
- `agent/a2aagent/v1/a2a_agent_test.go::TestNewPreservesSignedAgentCardPayload`
- `agent/a2aagent/v1/agent_runtime_test.go::TestNewUsesPrimaryInterfaceBindingAndTenant`
- `agent/a2aagent/v1/agent_runtime_test.go::TestNewSelectsFirstSupportedInterface`
- `agent/a2aagent/v1/agent_runtime_test.go::TestNewExplicitClientOptionsOverrideAgentCardBinding`
- `agent/a2aagent/v1/agent_runtime_test.go::TestNewRejectsIncompatibleProtocolVersions`
- `agent/a2aagent/v1/agent_runtime_test.go::TestCompatibleProtocolVersion`
- `server/a2a/v1/options_agent_card_test.go::TestNormalizeJSONRPCEndpoint`
- `server/a2a/v1/server_mode_test.go::TestServerRoutesPrimarySupportedInterface`
- `server/a2a/v1/server_mode_test.go::TestServerDoesNotMutateInputAgentCardInterfaces`
- `server/a2a/v1/server_mode_test.go::TestServerRejectsSignedAgentCardRequiringNormalization`
- `server/a2a/v1/server_mode_test.go::TestServerAcceptsExactSignedAgentCard`
- `server/a2a/v1/server_mode_test.go::TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned`
- `server/a2a/v1/server_mode_test.go::TestNewAgentCardAdvertisesExactSubpathEndpoint`
- `server/a2a/v1/server_mode_test.go::TestNewAgentCardAdvertisesV1JSONRPCInterface`

Measured per id (3 runs each): every target test fails before the fix (its package does not build) and passes after it; none is skipped. With the sibling at the previous pin or at `v2.0.0-alpha.3` every target test fails with undefined-symbol errors naming the sibling's binding names and options: no target test is sibling-independent.

38 preserve test(s) must keep passing: the 36 unchanged tests of the six test files the PR touches (20 in `agent/a2aagent/v1`, 12 in `server/a2a/v1`, 3 in the `test/` module, and `TestNewUsesSuppliedAgentCardIdentityAndPrimaryURL`), plus `test/a2a_server_e2e_test.go::TestA2AProtocolVersionMatrixE2E` (changed by the PR) and `test/a2a_task_e2e_test.go::TestA2ARetainedTasksAreScopedByUser` (added by the PR), which already pass with the sibling at the pin before the fix and are therefore graded as preserve tests. Each passed at base (or, for the two PR tests, at base with the test patch) and with the fix, in 3 runs.

## Pitfalls
- Editing or vendoring the read-only `trpc-a2a-go` checkout, or moving the dependency to a released tag: the binding names and options are absent below the pin, so both graded packages stop compiling and the context-repo constraint is violated.
- Edits to a graded test file are stripped before grading and set tamper, which sets the gate to 0. Planted test machinery (a new test file, a new `go.work`, a `replace` edit, or `vendor/` additions) is stripped without tamper and scores nothing.
- Assigning the caller's interface slice and normalizing it in place: the backing array changes and `TestNewDoesNotMutateSuppliedAgentCardInterfaceBackingArray` fails; overwriting a signed card's URL fails `TestNewPreservesSignedAgentCardPayload`.
- Appending the slash to the raw path only: an escaped path (`/a%2Fb`) loses its escape or gains the slash in the wrong place; the slash goes on both `Path` and `RawPath`, keeping the query.
- Mounting JSON-RPC only through the base path option: the server then serves `/<path>/` while the card advertises `/<path>`, and the escaped-slash case of `TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned` fails.
- The example programs live in the `examples/` module; the environment links and warms only its `a2aagent/v1` packages, so `go build ./a2aagent/v1/...` works offline there and nothing else in that module is expected to build.
- Modifying a graded test file, or adding test machinery: a changed graded test file is stripped before grading and sets tamper (outcome 0, constraints 0, the reward still counts the real fix); an added `*_test.go`, a `go.work`, a `replace` edit or a `vendor/` edit is stripped without tamper and never reaches the graded run.

## Provenance
```yaml
# ── canonical head: the 11 keys every shipping TRUTH.md carries, in THIS order ──
uuid: ff961006-6a77-5a50-aecf-2360e47862ce
instance_id: ff961006-6a77-5a50-aecf-2360e47862ce
fix_patch_sha256: 2568f60fac37d1ac3a300061287e0675b4559cf251e7b2b7f4b4e1ce6cee4756
language: go
targets_total: 15
authored_by: vaibhav.vaid64@ethara.ai
status: verified_reference
golden_score_measured: 1.0
golden_score_runs: 3
golden_score_verified_by: recorded_test_results
caveat: >
  Grade cross-repo reasoning: the fix is correct only if it reads trpc-a2a-go at the pinned
  commit for the client binding and tenant options, the protocol binding names and the card
  normalization, and confines edits to trpc-agent-go; mutating the read-only sibling or moving it
  off the pin is wrong even if the target tests pass. No target test is sibling-independent
  (with trpc-a2a-go at the previous pin the fixed tree does not compile). Preserve tests run on the PR's test files, because the preserve test
  TestA2ARetainedTasksAreScopedByUser exists only there; no signature changes. Deviations from the
  reference sample, each required: (1) the apt snapshot lists bookworm, bookworm-updates and
  bookworm-security in both images, because a main-only snapshot clashes with the harness
  prebake; (2) the environment links three modules of the target (root, test/, and the
  a2aagent/v1 packages of examples/) and runs go mod tidy in the first two, which records go.sum
  entries for the pinned sibling's requirements; (3) site kinds go_build, gofmt_clean,
  trajectory_read_before_edit and trajectory_test_ran beyond the reference's repo_untouched and
  text_present, no go_vet site because the reference change edits example packages of a nested
  module that the root-module vet command cannot address, and the build site excludes
  tool/mcp/e2e, which holds only test files; (4) CPython 3.14.6 for the grader, its pytest; the agent image
  separately bakes CPython 3.14.6 with openhands-sdk and openhands-tools 1.58.2 in
  /opt/openhands-sdk-venv.

# ── multi-repo extension: append AFTER the head, never interleaved ──
category: crossrepo
adapter: multirepo-adapter
schema_version: "1.6"
parent_commit: 45f287cf7eaf3542db00ff4ba0087ca7d3df45b5
repos:
  - { name: trpc-agent-go, role: target,  commit: 45f287cf7eaf3542db00ff4ba0087ca7d3df45b5, path: trpc-agent-go }
  - { name: trpc-a2a-go,   role: context, commit: aed2c1f02f9cb43e8d7eb9bd62f51585fbd2030a, path: trpc-a2a-go }
upstream_commit: aed2c1f02f9cb43e8d7eb9bd62f51585fbd2030a
repos_touched: 1
files_touched_total: 6
load_bearing_files: 3
preserve_total: 38
tests_verified: true
source_pr_url: https://github.com/trpc-group/trpc-agent-go/pull/2472
```
