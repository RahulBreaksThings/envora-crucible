[outcome] [workspace] derived the agent patch from /tmp/agent_workspace.tgz
[outcome] [filter] module policy: bump-allowed (pristine go.mod does not replace github.com/andig/mbserver; go.mod may not add a replace)
[outcome] [apply] agent patch applied to the clean checkout
=== RUN   TestConcurrentRead
--- PASS: TestConcurrentRead (0.06s)
=== RUN   TestReadCoils
--- PASS: TestReadCoils (0.00s)
=== RUN   TestUpstreamTimeout
--- PASS: TestUpstreamTimeout (0.10s)
PASS
ok  	github.com/evcc-io/evcc/server/modbus	0.168s
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 2
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 28
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
=== RUN   TestReadReissuesAfterPeerClose
--- PASS: TestReadReissuesAfterPeerClose (0.00s)
PASS
ok  	github.com/evcc-io/evcc/util/modbus	0.004s
[outcome] ── PASS_TO_PASS (pristine tests) ──
[outcome] [apply] graded test patch applied via git-apply
=== RUN   TestRawFunctionCodes
=== RUN   TestRawFunctionCodes/forwarded
=== RUN   TestRawFunctionCodes/vendor_exception_passed_through
=== RUN   TestRawFunctionCodes/rejected_if_read-only_true
=== RUN   TestRawFunctionCodes/rejected_if_read-only_deny
=== RUN   TestRawFunctionCodes/rejected_for_non-tcp_downstream
=== RUN   TestRawFunctionCodes/upstream_timeout_reported_as_gateway_target_failure
--- PASS: TestRawFunctionCodes (0.10s)
    --- PASS: TestRawFunctionCodes/forwarded (0.00s)
    --- PASS: TestRawFunctionCodes/vendor_exception_passed_through (0.00s)
    --- PASS: TestRawFunctionCodes/rejected_if_read-only_true (0.00s)
    --- PASS: TestRawFunctionCodes/rejected_if_read-only_deny (0.00s)
    --- PASS: TestRawFunctionCodes/rejected_for_non-tcp_downstream (0.00s)
    --- PASS: TestRawFunctionCodes/upstream_timeout_reported_as_gateway_target_failure (0.10s)
=== RUN   TestVendorExceptionPassedThrough
--- PASS: TestVendorExceptionPassedThrough (0.00s)
=== RUN   TestRawConcurrentClients
--- PASS: TestRawConcurrentClients (0.01s)
PASS
ok  	github.com/evcc-io/evcc/server/modbus	0.117s
FAIL	github.com/evcc-io/evcc/util/modbus [build failed]
FAIL
# github.com/evcc-io/evcc/util/modbus [github.com/evcc-io/evcc/util/modbus.test]
util/modbus/connection_test.go:100:34: undefined: maxRawDataLength
util/modbus/connection_test.go:195:25: undefined: ErrRawUnsupported
util/modbus/connection_test.go:204:43: undefined: maxRawDataLength
[outcome] [attribute] group is RED -- re-running 8 ids individually to attribute
=== RUN   TestRawFunctionCodes
=== RUN   TestRawFunctionCodes/forwarded
=== RUN   TestRawFunctionCodes/vendor_exception_passed_through
=== RUN   TestRawFunctionCodes/rejected_if_read-only_true
=== RUN   TestRawFunctionCodes/rejected_if_read-only_deny
=== RUN   TestRawFunctionCodes/rejected_for_non-tcp_downstream
=== RUN   TestRawFunctionCodes/upstream_timeout_reported_as_gateway_target_failure
--- PASS: TestRawFunctionCodes (0.10s)
    --- PASS: TestRawFunctionCodes/forwarded (0.00s)
    --- PASS: TestRawFunctionCodes/vendor_exception_passed_through (0.00s)
    --- PASS: TestRawFunctionCodes/rejected_if_read-only_true (0.00s)
    --- PASS: TestRawFunctionCodes/rejected_if_read-only_deny (0.00s)
    --- PASS: TestRawFunctionCodes/rejected_for_non-tcp_downstream (0.00s)
    --- PASS: TestRawFunctionCodes/upstream_timeout_reported_as_gateway_target_failure (0.10s)
PASS
ok  	github.com/evcc-io/evcc/server/modbus	0.108s
=== RUN   TestVendorExceptionPassedThrough
--- PASS: TestVendorExceptionPassedThrough (0.00s)
PASS
ok  	github.com/evcc-io/evcc/server/modbus	0.005s
=== RUN   TestRawConcurrentClients
--- PASS: TestRawConcurrentClients (0.01s)
PASS
ok  	github.com/evcc-io/evcc/server/modbus	0.016s
FAIL	github.com/evcc-io/evcc/util/modbus [build failed]
FAIL
# github.com/evcc-io/evcc/util/modbus [github.com/evcc-io/evcc/util/modbus.test]
util/modbus/connection_test.go:100:34: undefined: maxRawDataLength
util/modbus/connection_test.go:195:25: undefined: ErrRawUnsupported
util/modbus/connection_test.go:204:43: undefined: maxRawDataLength
FAIL	github.com/evcc-io/evcc/util/modbus [build failed]
FAIL
# github.com/evcc-io/evcc/util/modbus [github.com/evcc-io/evcc/util/modbus.test]
util/modbus/connection_test.go:100:34: undefined: maxRawDataLength
util/modbus/connection_test.go:195:25: undefined: ErrRawUnsupported
util/modbus/connection_test.go:204:43: undefined: maxRawDataLength
FAIL	github.com/evcc-io/evcc/util/modbus [build failed]
FAIL
# github.com/evcc-io/evcc/util/modbus [github.com/evcc-io/evcc/util/modbus.test]
util/modbus/connection_test.go:100:34: undefined: maxRawDataLength
util/modbus/connection_test.go:195:25: undefined: ErrRawUnsupported
util/modbus/connection_test.go:204:43: undefined: maxRawDataLength
FAIL	github.com/evcc-io/evcc/util/modbus [build failed]
FAIL
# github.com/evcc-io/evcc/util/modbus [github.com/evcc-io/evcc/util/modbus.test]
util/modbus/connection_test.go:100:34: undefined: maxRawDataLength
util/modbus/connection_test.go:195:25: undefined: ErrRawUnsupported
util/modbus/connection_test.go:204:43: undefined: maxRawDataLength
FAIL	github.com/evcc-io/evcc/util/modbus [build failed]
FAIL
# github.com/evcc-io/evcc/util/modbus [github.com/evcc-io/evcc/util/modbus.test]
util/modbus/connection_test.go:100:34: undefined: maxRawDataLength
util/modbus/connection_test.go:195:25: undefined: ErrRawUnsupported
util/modbus/connection_test.go:204:43: undefined: maxRawDataLength
[outcome] ── FAIL_TO_PASS (graded tests) ──
[outcome] f2p=0 p2p=1 outcome=0 constraints=1.0
[outcome] [outcome.json] reward=0.375 resolved=False tamper=0
[process] [side] build_ok=1 scope='declared packages: ./server/modbus ./util/modbus'
[process] [judge_facts.json] written
[process] [side] rewardkit rc=0
[process] [process] pytests status=scored score=0.9286
[process] [process.json] judge=47.0 test_output=0.9285714285714286
[compose] reward=0.375 final_score=0.431548 outcome=0.375 process=0.883929 alpha=0.055556 gate=1 n_targets=8 quality_gate=undelivered
