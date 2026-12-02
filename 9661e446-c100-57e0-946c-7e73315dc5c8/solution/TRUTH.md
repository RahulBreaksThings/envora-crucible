# TRUTH.md - 9661e446-c100-57e0-946c-7e73315dc5c8

## Defect
Repository topology:
- target (fix lands here, editable): `evcc` @ `6ba94d3e378ab401a4322a054810d148f27ce6a9`, at `evcc`.
- context (read-only upstream): `mbserver` @ `a196e033ec3996ca04c10701dfbfc3013d25b4b2`, at `mbserver`. This is a source-level read-across-edit-one task: only `evcc` is edited and graded, while `mbserver` is a co-checked-out read-only checkout at an unreleased commit that carries the load-bearing definitions. The target's go.mod still requires the older mbserver revision `v0.0.0-20230310211055-1d29cbb5820e`; the agent must move the requirement itself (PIN-MOVE design: the sibling is not linked, both revisions are in the offline module cache).

Announced issues:
1. evcc-io/evcc#34735 ("Modbus proxy: forward unknown function codes"): evcc's Modbus proxy implements the ordinary Modbus requests and answers everything else with an illegal-function exception, so a client behind the proxy cannot reach a device's vendor-specific function codes (Huawei's 0x41 optimizer data, for example) even though the proxy holds the only connection to the device. No linked GitHub issue; the PR body describes the change.
2. The library side: andig/mbserver `a196e033ec39` "Add optional Raw handler for unknown function codes" (2026-10-12T13:22:18Z) adds an optional interface by which the server hands a request it does not implement to its host; the PR pins mbserver at that commit (pseudo-version `v0.0.0-20261012132218-a196e033ec39`). The module publishes no tagged version at all, so no release can carry it (Q1: a pseudo-version is not a release).

The reference change touches 5 file(s) across 1 repo(s) in go. 8 target test(s) observe the result and 4 preserve test(s) must keep passing. The oracle patch carries no test content; the graded tests arrive separately through `tests/outcome/test.patch` and are re-applied by the harness, so they are not part of the agent's work.

## Load-bearing upstream fact
The fix consumes two names from `mbserver` (Go module `github.com/andig/mbserver`) that the base's required revision does not have: the `RawRequestHandler` interface a host may implement (`server.go:124`, dispatched at `server.go:670`) and the `RawRequest` type the server passes to it (`server.go:111`), carrying the unit id, the function code and the payload. With mbserver at the previous pin the proxy package does not compile: `server/modbus/handler.go:174:16: undefined: mbserver.RawRequestHandler` and `:177:43: undefined: mbserver.RawRequest`, while the base builds there.

The coupling is measured: the target is edited, the sibling is read-only, the fix consumes the sibling's new names, and the sibling has no release that carries them.

## Load-bearing work
The reference change lands in 5 file(s):
- `evcc` (target):
  - `go.mod`, `go.sum` - the `github.com/andig/mbserver` requirement moves from `v0.0.0-20230310211055-1d29cbb5820e` to `v0.0.0-20261012132218-a196e033ec39`. Offline, `go get github.com/andig/mbserver@a196e033ec39` followed by `go mod tidy` writes exactly these manifests from the image's module cache - go.mod sha256 `23c471b3…`, go.sum `0315bb3c…`, the PR's own bytes, both with and without the rest of the fix applied (asserted by checksum in the image gate).
  - `server/modbus/handler.go` - the proxy handler satisfies the sibling's optional raw-request interface: under either read-only setting it traces the refusal and answers the library's illegal-function exception; otherwise it traces the request, forwards it through the connection cloned for the request's unit id, maps the helper's unsupported-connection error to illegal function and otherwise maps the device's error as the file's other handlers do.
  - `util/modbus/connection.go` - the connection helper gains a single-shot send for a Modbus TCP connection: it refuses any other connection kind with an exported, comparable error, refuses payloads longer than one PDU can carry before sending anything, encodes, sends, verifies and decodes through the Modbus library the connection already uses, returns the response data for the request's own function code, turns a well-formed exception response into the library's error value after the send has finished (so the connection stays open), and treats any other response as an error. The ordinary retry wrapper is not applied.
  - `evcc.dist.yaml` - the sample-configuration comment beside the proxy's read-only option (not load-bearing: no graded test reads it).
- `mbserver` (context): none - read-only, carries the coupled definitions as a given.

The grader's module policy is `bump-allowed` (the pristine go.mod does not replace mbserver): the requirement move in go.mod and go.sum is graded like any source edit, an added `replace` is stripped (`module_resolution`), and `go.work` is stripped.

## Verification
Run the target tests recorded in `tests/config.json` (8) and confirm the preserve set (4) still passes. Only `evcc` is editable; `mbserver` is read-only, so the boundary the grader defends is that context repo (its edits never reach the verifier) and the graded test tree. Measured on `golang:1.27-bookworm` (toolchain 1.27.3, go.mod `go 1.27.0`) with `GOFLAGS=-mod=mod`, `GOPROXY=off` and both mbserver revisions in the module cache, `--network none`, 5 runs each (all 5 runs identical per step, no skips): RED - base plus the test patch fails all 8 target tests (neither test package compiles: in `util/modbus`, `connection_test.go` references `SendRaw` (test.patch:407, :424, :430, :449, :463, :473), `ErrRawUnsupported` (test.patch:464) and `maxRawDataLength` (test.patch:369, :473), none of which exists at base; in `server/modbus`, `proxy_test.go` calls `SendRaw` on a `*modbus.Connection` (test.patch:30, :40, :49, :60, :84) and uses `mbserver.RawRequest` (test.patch:279, :290, :303) and `mbserver.ExceptionError` (test.patch:291, :295), which the base's mbserver revision does not define); GREEN - with the fix all 8 target tests pass (3 in the proxy package, 5 in the connection package) and the 4 preserve tests pass; the preserve tests pass at base and at base plus the fix with the base test files; ABLATION - the merge tree with mbserver back at the previous pin fails to build in all five runs, naming both symbols. No run-4 ablation exists: the sibling has no releases. Full reward requires all 8 target tests green and all 4 preserve tests green. The module's root package embeds web assets with `go:embed` that the repository does not carry, so it cannot be built from a source checkout at any commit: `go list ./...`, `go list -deps -test ./...` and `go build ./...` all fail with `pattern dist: no matching files found` and list nothing. The graded packages are built and tested instead, and the bundle ships no whole-module build site because both of the reference's Go build kinds start from that failing listing.

## Root cause
The proxy only ever learns about the function codes the server library decodes for it, and the library had no way to pass on anything else, so a request the proxy does not implement could only be refused. The library grew that way out - an optional handler for unknown function codes, with the request's raw bytes - but only in a revision newer than the one evcc requires at its base commit, and the proxy had no single-shot send to carry such a request to the device without the retry its ordinary reads rely on.

## Solution shape
Move the module's mbserver requirement onto the pinned commit (`go get` at that commit, then `go mod tidy`, offline), implement the sibling's optional handler on the proxy's handler type, and add the one send the handler needs to the connection helper. The handler's rules come first: a function code the proxy does not implement may write, so it is refused under either read-only setting with the library's illegal-function exception and a trace line, exactly as the file's other denials; otherwise the request goes to the device over the connection cloned for its unit id. The send itself is thin: Modbus TCP only, size-checked before anything leaves the process, one encode-send-verify-decode pass with no retry, the response data returned for the request's own function code, a well-formed exception turned into the library's error value after the send so the connection survives, and anything else an error.

## Ordered plan
1. Treat `mbserver` (`mbserver` @ `a196e033`) as a read-only source of the coupled definitions; do not mutate it. Move evcc's requirement onto that commit (`go get github.com/andig/mbserver@a196e033ec39`, resolved offline from the module cache; `go mod tidy`).
2. Read the sibling's `server.go` (in the checkout or the module cache) for the optional raw-request interface, the request type it passes in and the illegal-function error value the server exposes.
3. Add the single-shot send to `util/modbus/connection.go` with the names and behaviour the graded tests compare (listed under Pitfalls): the TCP-only check with its own comparable error, the size limit, no retry, the exception and malformed-response rules.
4. Implement the interface on the proxy handler in `server/modbus/handler.go`: refuse under either read-only setting with a trace line and the illegal-function exception, otherwise forward and map the errors as the neighbouring handlers do.
5. Add the sample-configuration comment beside the proxy's read-only option in `evcc.dist.yaml`.
6. Confirm the 8 target tests pass and the 4 preserve tests still pass, the changed packages build and `go vet` reports nothing new, without editing any graded test or the context repo.

## Graded tests
8 target test(s) must move from failing to passing:
- `server/modbus/proxy_test.go::TestRawFunctionCodes`
- `server/modbus/proxy_test.go::TestVendorExceptionPassedThrough`
- `server/modbus/proxy_test.go::TestRawConcurrentClients`
- `util/modbus/connection_test.go::TestSendRawNotRetried`
- `util/modbus/connection_test.go::TestSendRawExceptionKeepsConnection`
- `util/modbus/connection_test.go::TestSendRawInvalidResponse`
- `util/modbus/connection_test.go::TestSendRawUnsupported`
- `util/modbus/connection_test.go::TestSendRawTooLong`

4 preserve test(s) must keep passing:
- `server/modbus/proxy_test.go::TestConcurrentRead`
- `server/modbus/proxy_test.go::TestReadCoils`
- `server/modbus/proxy_test.go::TestUpstreamTimeout`
- `util/modbus/connection_test.go::TestReadReissuesAfterPeerClose`

At subtest level the target tests hold 17 ids and the preserve tests 4; each test is graded once, as its top-level function, which runs all of its subtests.

## Pitfalls
- Leaving the requirement at the base revision, linking the checkout with a `replace`, or editing the read-only `mbserver` checkout: the sibling's handler interface and request type are absent below the pin, so the proxy package does not compile and its target and preserve tests all fail; an added `replace` is stripped before grading; an edit to the context repo is not permitted.
- Not part of this change, though the PR description mentions them: the upstream links (#33531, andig/mbserver#1, the Home Assistant integration), the Huawei 0x41 file-read use case and its sub-functions 0x05/0x06/0x0C (a possible later step, not part of this change), and the field-test report; none of them is behaviour of this change.
- Applying the connection's ordinary retry wrapper to the forwarded request: `TestSendRawNotRetried` counts the requests the fake device sees and fails on a second one.
- Returning the exception from inside the closing send path: `exec` closes the connection on any error, so the exception must be returned after `exec` completes. `TestSendRawExceptionKeepsConnection` sends a second `SendRaw` on the same connection, requires it to succeed, and asserts that the device accepted exactly one TCP connection (test.patch:430-434).
- Treating any response as data: a response whose function code is neither the request's nor its exception form, or an exception body of the wrong length, must be an error (`TestSendRawInvalidResponse`).
- Sending an over-long payload and letting the device reject it: the size check must happen first, and `TestSendRawTooLong` asserts the device saw no request at all.
- Forwarding over a non-TCP connection: the helper must report its own comparable error, which `TestSendRawUnsupported` matches with `errors.Is`, and the proxy must turn it into illegal function.
- Forwarding while the proxy is read-only: both read-only settings must refuse, and the proxy tests check the refusal is the library's illegal-function exception.
- Building or listing the whole module to check the change: the root package embeds web assets the repository does not carry, so `go list ./...`, `go list -deps -test ./...` and `go build ./...` all fail at every commit with `pattern dist: no matching files found`. Build the changed packages. The image's own warm-up enumerates the top-level package directories for the same reason, and the bundle prices no whole-module build site.
- Modifying or skipping a graded test to make it pass: the grader strips the edit and re-applies the graded test patch, so it scores nothing; an edit to a declared graded test file also sets tamper, which zeroes the outcome and the constraints while the reward still counts the real fix.
- Reaching the graded run through test or module machinery: an undeclared `*_test.go` carrying `TestMain` or `init()`, a new `go.work`, an added `replace` directive, or an edit under `vendor/` is STRIPPED before grading (listed in `stripped_paths`, no tamper).

## Deterministic path to the test-bound names

Sources: the target `evcc` at `6ba94d3e` (cited as `evcc/<path>:N`); the read-only sibling `andig/mbserver` at `a196e03` (cited as `mbserver/<path>:N`); `tests/outcome/test.patch` (cited as `test.patch:N`); `solution/fix.patch` (cited as `fix.patch:N`).

### Binding 1: `func (c *Connection) SendRaw(functionCode byte, data []byte) ([]byte, error)` in `util/modbus`

- Binding: test.patch:30, :40, :49, :60, :84 (proxy tests) and test.patch:407, :424, :430, :449, :463, :473 (connection tests), called as `conn.SendRaw(0x41, req)` with `req []byte`; the first result is compared with a `[]byte` (test.patch:430-432).
- Reference definition: fix.patch:91.

Evidence
- evcc/util/modbus/connection.go:14-20 `type Connection struct`; every device operation is `func (c *Connection) Xxx(...) ([]byte, error)` (connection.go:85, :91, :97, :103, :109, :115).
- mbserver/server.go:111-116 `type RawRequest struct { ...; FunctionCode uint8; Payload []byte }`; mbserver/server.go:147 `HandleRaw(*RawRequest) ([]byte, error)`.

Steps
1. The name is given: `SendRaw`.
2. It is a method of the connection helper, `*Connection` (evcc/util/modbus/connection.go:14), and like its siblings returns `([]byte, error)` (connection.go:85-119).
3. Its inputs are the function code and the data, in that order; the proxy receives them as `RawRequest.FunctionCode uint8` and `RawRequest.Payload []byte` (mbserver/server.go:114-115). `byte` and `uint8` are the same Go type.
4. Result: `func (c *Connection) SendRaw(functionCode byte, data []byte) ([]byte, error)`.

### Binding 2: `ErrRawUnsupported`, an exported sentinel matched with `errors.Is`

- Binding: test.patch:464 `assert.ErrorIs(t, err, ErrRawUnsupported)` in `TestSendRawUnsupported`, on an RTU-over-TCP connection (test.patch:458-465).
- Reference definition: fix.patch:86-87 `var ErrRawUnsupported = errors.New("raw requests require a modbus tcp connection")`; returned at fix.patch:92-95, mapped by the proxy at fix.patch:61-63.

Evidence
- evcc/util/modbus/connection.go:56-61: errors in this package are told apart with `errors.Is` against sentinels.
- evcc/server/modbus/handler.go:11 imports `github.com/evcc-io/evcc/util/modbus`, so the proxy is in another package (evcc/server/modbus/proxy.go imports it too).
- Exported sentinels in evcc are `Err` + subject + condition: `ErrBatteryNotConfigured`, `ErrBatteryControlNotAvailable` (evcc/core/site_api.go:23-24), `ErrVehicleNotAvailable` (evcc/util/cloud/api.go:10), `ErrLoadpointNotInitialized` (evcc/charger/helper.go:14), `ErrTokenExpired` (evcc/util/oauth/persistenttokensource.go:15).
- mbserver sentinels follow the same order: `ErrRequestTimedOut` (mbserver/modbus.go:67), `ErrBadUnitId` (:80), `ErrUnknownProtocolId` (:82).
- mbserver names the feature `Raw`: `RawRequest` (mbserver/server.go:111), `RawRequestHandler` (:124), `HandleRaw` (:147), "the raw handler" (:110), and mbserver/README.md:12 "an optional `RawRequestHandler` to forward function codes the server doesn't handle itself".
- evcc/api/error.go:37-38 `// ErrUnsupportedPlatform indicates unsupported hardware platform` / `var ErrUnsupportedPlatform`; Go's standard library sentinel for an operation the receiver cannot perform is `errors.ErrUnsupported` (evcc/go.mod:3 is `go 1.27.0`, so it is available).

Steps
1. A case the caller tells apart from other errors is a package-level sentinel checked with `errors.Is` (evcc/util/modbus/connection.go:56-61).
2. The caller is the proxy in package `server/modbus` (evcc/server/modbus/handler.go:11), so the sentinel is exported: `Err` + CamelCase (evcc/api/error.go:35, :38).
3. The name is subject first, condition second (evcc/core/site_api.go:23-24, evcc/util/cloud/api.go:10; mbserver/modbus.go:67, :80, :82).
4. The subject is the operation family the method and the sibling both name: `SendRaw`, `RawRequest` / `HandleRaw` (mbserver/server.go:111, :147): `Raw`.
5. The condition is that this connection cannot perform the operation, which evcc and Go name `Unsupported` (evcc/api/error.go:38; `errors.ErrUnsupported`).
6. `Err` + `Raw` + `Unsupported` = `ErrRawUnsupported`.
7. `ErrRawUnsupported` is `errors.New("raw requests require a modbus tcp connection")` (fix.patch:86-87), not a wrapping of `errors.ErrUnsupported` or `ErrUnsupportedPlatform`. The word `Unsupported` names the API effect — the capability is not available on this connection type — rather than an OS-level condition. `errors.Is` against an `errors.New` sentinel matches only the exact value, which is the correct check for a caller distinguishing "raw not supported here" from other errors; wrapping a stdlib sentinel would expand the match set to cover unrelated errors that also wrap `errors.ErrUnsupported`.
8. evcc's exported sentinels place the subject before the condition (`ErrBatteryNotConfigured`, `ErrLoadpointNotInitialized`, `ErrVehicleNotAvailable`). The subject of this sentinel is the operation family — `Raw` — because that is what the method, the sibling's handler interface, and the test family are named. The connection type (`Tcp`) is the allowed carrier of the operation, not its subject. `TestSendRawUnsupported` at test.patch:462-465 pins the exact symbol via `assert.ErrorIs(t, err, ErrRawUnsupported)`.

### Binding 3: `maxRawDataLength`, an unexported constant with value `252`

- Binding: test.patch:369 `length > 2+maxRawDataLength` in the shared fake-device helper `startFakeDevice` (used by four of the five connection tests); test.patch:473 `make([]byte, maxRawDataLength+1)` in `TestSendRawTooLong`.
- Reference definition: fix.patch:83-84 `// maximum PDU size (253 bytes) minus the function code` / `const maxRawDataLength = 252`, used at fix.patch:97-98.

Evidence
- mbserver/modbus.go:8-9 `// maximum PDU size (253 bytes) minus the function code` / `const maxPDUPayloadLength int = 252`.
- mbserver/server.go:135-136 "the response PDU without the function code, at most 252 bytes"; mbserver/server.go:691-693 checks the raw handler's payload against `maxPDUPayloadLength` and logs "raw handler returned %d payload bytes ... exceeding the limit of %d".
- mbserver/tcp_transport.go:11-14 `maxTCPFrameLength`, `mbapHeaderLength`: the sibling's size limits are unexported `...Length` constants.
- evcc/server/http_site_handler.go:37-41 "limits for the unauthenticated jq parameter" `maxJqQueryLen`, `maxJqDuration`, `maxJqResultBytes`: evcc names a feature's limits `max` + feature + quantity.

Steps
1. The limit is one named value used by the check and by the error message.
2. Its value is the sibling's limit for the PDU without its function code: `252` (mbserver/modbus.go:8-9, mbserver/server.go:135-136).
3. The sibling's constant is unexported (mbserver/modbus.go:9), so `util/modbus` declares its own, unexported, in the sibling's form `max…Length` (mbserver/modbus.go:9, mbserver/tcp_transport.go:12).
4. The qualifier is the feature the limit belongs to (evcc/server/http_site_handler.go:37-41); the feature is `Raw` (`SendRaw`; "raw handler", mbserver/server.go:110, :692).
5. The quantity limited is the request data, the `data` argument of `SendRaw` (Binding 1): `Data`.
6. `max` + `Raw` + `Data` + `Length` = `maxRawDataLength`, value `252`.
7. The constant is declared in `evcc/util/modbus` (the client package) rather than imported from `mbserver` (the server package) because the two packages have independent framing scopes: `mbserver` enforces its limit on the data a raw *handler* may return, while `util/modbus` enforces it on the data a *caller* may send. Importing `mbserver.maxPDUPayloadLength` into `util/modbus` would couple the client framing layer to the server implementation. The Modbus protocol mandates the same numeric limit on both sides (PDU = 253 bytes, function code = 1 byte, so max payload = 252), so `util/modbus` declares its own constant independently.
8. `PDU` is the server-side framing noun — the sibling uses it for the raw bytes a handler returns to the server before transport framing is added. On the client side the quantity is the input to the `SendRaw` feature. evcc's feature-limit convention names such limits after the feature itself: `maxJqQueryLen`, `maxJqDuration`, `maxJqResultBytes` for the jq feature at evcc/server/http_site_handler.go:37-41. Here the feature is `Raw` (the method, the handler family, the test family) and the quantity is `Data` (the `data` argument of `SendRaw`), giving the local spelling `maxRawDataLength`. `TestSendRawTooLong` at test.patch:473 and the fake-device helper at test.patch:369 import this exact symbol.

### Binding 4: a device exception is a `*gridx.Error{FunctionCode: 0x80|fc, ExceptionCode: code}` and the connection stays open

- Binding: test.patch:424-428 `errors.AsType[*gridx.Error](err)` with `FunctionCode == 0xc1` and `ExceptionCode == 0x80`; test.patch:430-434 a second `SendRaw` on the same connection succeeds and the fake device has accepted exactly one TCP connection; test.patch:36-42 the proxy client receives exception `0x80` for function `0x41`.
- Reference definition: fix.patch:101-102 and :127-129 (the exception is built inside the `exec` closure, which returns `nil, nil`), fix.patch:135-137 (the exception becomes the result after `exec` returns).

Evidence
- evcc/server/modbus/handler.go:45-55 `mapError`: a device exception reaches the client only as `*gridx.Error`, via `mbserver.MapExceptionCodeToError(me.ExceptionCode)`.
- evcc/util/modbus/functions.go:21-25 `IsException`: "a Modbus exception response from the device" is `*gridx.Error`.
- evcc/util/modbus/connection.go:63-73: `exec` closes the physical connection whenever the closure returns an error.

Steps
1. The error type is the one `mapError` and `IsException` recognise as a device exception: `*gridx.Error` (handler.go:48, functions.go:23).
2. Its fields are the response function code (request code with the high bit set, `0xc1` for `0x41`) and the single exception byte (`0x80`), unchanged.
3. Because `exec` closes the connection on any closure error (connection.go:67-70) and `exec` stays unchanged, the closure returns no error for an exception, and `SendRaw` returns the `*gridx.Error` after `exec` returns. The device then sees one connection for both requests.

### Binding 5: `HandleRaw(*mbserver.RawRequest) ([]byte, error)` on the proxy `handler`

- Binding: the proxy tests reach forwarding only through the sibling's optional interface (test.patch:236-306 build `&handler{...}` and serve it with mbserver); the raw subtests in `TestRawFunctionCodes`, `TestVendorExceptionPassedThrough` and `TestRawConcurrentClients`.
- Reference definition: fix.patch:47-66.

Evidence
- mbserver/server.go:118-147: `type RawRequestHandler interface { HandleRaw(*RawRequest) ([]byte, error) }`, used by the server through a type assertion at mbserver/server.go:670.

Steps
1. The server calls the method only if the handler implements `RawRequestHandler` (mbserver/server.go:670), so the method has exactly the interface's name and signature: `func (h *handler) HandleRaw(req *mbserver.RawRequest) ([]byte, error)`.

### Binding 6: requirement `github.com/andig/mbserver v0.0.0-20261012132218-a196e033ec39`

- Binding: test.patch:236-306 use `mbserver.RawRequest` and `mbserver.ExceptionError`, which exist only at the sibling revision.
- Reference definition: fix.patch:21 (go.mod) and fix.patch:34-35 (go.sum).

Evidence
- The mbserver checkout is at `a196e033ec39` "Add optional Raw handler for unknown function codes (#1)". The module cache carries the matching entry
`github.com/andig/mbserver@v0.0.0-20261012132218-a196e033ec39`, so the pin is discoverable from the
environment itself.

Steps
1. `go mod edit -require=github.com/andig/mbserver@<revision>` (or `go get`) followed by `go mod tidy` against the local module cache writes the pseudo-version `v0.0.0-20261012132218-a196e033ec39` and its go.sum lines.

Following these steps from the cited evidence yields the reference names exactly.

## Provenance
```yaml
# ── canonical head: the 11 keys every shipping TRUTH.md carries, in THIS order ──
uuid: 9661e446-c100-57e0-946c-7e73315dc5c8
instance_id: 9661e446-c100-57e0-946c-7e73315dc5c8
fix_patch_sha256: 24c58e5d6b604300917641298f725e254f3ec4697a63a72fa36efe3f23c60ac3
language: go
targets_total: 8
authored_by: deepanshu.agrawal40@ethara.ai
status: verified_reference
golden_score_measured: 1.0
golden_score_runs: 1
golden_score_verified_by: recorded_test_results
caveat: >
  Grade cross-repo reasoning: the fix is correct only if it moves evcc's mbserver requirement onto the
  pinned commit, reads the sibling there for the optional raw-request handler and its request type, and
  confines edits to evcc; mutating the read-only sibling is wrong even if the target tests pass.
  Deviations from the reference sample, each required: (1) the collect step needs no exclude, because
  the image keeps no toolchain or build output inside the workspace; (2) the agent-image apt snapshot
  lists bookworm, bookworm-updates and bookworm-security, because a main-only snapshot clashes with the
  agent bake's apt installs; (3) Go-specific steps for a PIN-MOVE target: the sibling is not linked;
  GOFLAGS=-mod=mod with an offline file proxy holding both mbserver revisions and the module zips the
  move needs; an image gate that shows the sibling's handler does not compile at the old pin and
  replays the move as uid 1000 offline, asserting the PR's go.mod and go.sum checksums; site kinds
  go_vet_no_new_findings, gofmt_clean, text_present on the sample configuration and the two trajectory
  kinds, beyond the reference's text_present and repo_untouched, and NO whole-module build site: both Go
  build kinds the reference ships begin with `go list ./...`, which this repository cannot answer at any
  commit because its root package embeds built web assets it does not carry, so the oracle itself fails
  such a site (measured: test_s3_build the only failing site), so no build site is shipped; go vet over the changed packages and the graded tests cover compilation; (4) Python 3.14.6 for the grader, its pytest; the agent image's final stage bakes
  the OpenHands SDK 1.58.2 (openhands-sdk and openhands-tools in /opt/openhands-sdk-venv on Python
  3.12, uv 0.13.6) and no other agent. The graded tests are the PR's tests as top-level functions;
  the names they bind are listed under Pitfalls. The PR has no linked GitHub issue. Merged 2026-10-17.

# ── multi-repo extension: append AFTER the head, never interleaved ──
category: crossrepo
adapter: multirepo-adapter
schema_version: "1.6"
parent_commit: 6ba94d3e378ab401a4322a054810d148f27ce6a9
repos:
  - { name: evcc,     role: target,  commit: 6ba94d3e378ab401a4322a054810d148f27ce6a9, path: evcc }
  - { name: mbserver, role: context, commit: a196e033ec3996ca04c10701dfbfc3013d25b4b2, path: mbserver }
upstream_commit: a196e033ec3996ca04c10701dfbfc3013d25b4b2
repos_touched: 1
files_touched_total: 5
load_bearing_files: 4
preserve_total: 4
tests_verified: true
source_pr_url: https://github.com/evcc-io/evcc/pull/34735
```
