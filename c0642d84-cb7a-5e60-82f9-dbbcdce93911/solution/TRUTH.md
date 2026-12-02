# TRUTH.md - c0642d84-cb7a-5e60-82f9-dbbcdce93911

Task: dolthub/doltgresql#2913 "Improved window function support", graded against a read-only checkout of
dolthub/go-mysql-server at the commit the PR was merged with.

## Defect

At the base commit (doltgresql 7886f0f87010c73da7115fcf9dc275ca25ff1cf7), Doltgres has no window functions of its own.
`row_number()`, `rank()`, `dense_rank()` and `percent_rank()` resolve to go-mysql-server's implementations, which
return MySQL's types, and `sum(..)` / `avg(..)` (both as GROUP BY aggregates and with an `OVER (..)` clause) resolve
to go-mysql-server's `Sum` and `Avg`, which since go-mysql-server#3614 report `float64` for every input. PostgreSQL
returns `bigint` for the ranking functions and for `sum` over `smallint`/`integer`, `numeric` for `sum` over
`bigint`/`numeric` and for `avg` over integers and `numeric`, and keeps `real`/`double precision` for floats. So, at the
pinned engine:

- `SELECT sum(v1) ..` over an `integer` column returns `12.0` instead of the bigint `12`, and `avg` over integers
  returns a float instead of a numeric;
- several VALUES-statement aggregates over mixed integer and decimal inputs lose their numeric results;
- go-mysql-server's own window-function engine tests, run through Doltgres, stop at
  `a window function 'RANK' is in a context where it cannot be evaluated`;
- a named window reference (`SELECT sum(x) OVER w .. WINDOW w AS (..)`) reaches the engine as a new, empty window
  named `w`, because the grammar stores the reference in `WindowDef.Name` instead of `WindowDef.RefName`.

## Load-bearing upstream fact

The fix builds on go-mysql-server at b405ea03e3b0e4c6896dd96ad0a5f8f36d29e44e (the pseudo-version
`v0.20.1-0.20260715000734-b405ea03e3b0` the PR's go.mod names):

- go-mysql-server#3614 (merge 852542e24c79, 2026-07-13) adds the planbuilder's window-function override hook,
  `var IsWindowFunc = IsMySQLWindowFuncName` (sql/planbuilder/aggregates.go:585-586), which buildScalar consults to route
  a call with an `OVER (..)` clause into the window-building path, and makes `Sum`/`Avg` report `float64`.
- The named-window fixes on the same branch (1b5fbf6e "honor named window reference", b405ea03 "merging window
  definitions when an inherited window adds an ORDER BY clause"; merged as go-mysql-server#3621) make a reference to a
  named window, and a window that inherits from one, use the referenced definition.
- The window framework the Doltgres implementations plug into is go-mysql-server's: `sql.WindowFunction`,
  `sql.WindowFramer`, `sql.WindowBuffer`, `sql.WindowInterval`, and the framers in
  sql/expression/function/aggregation/window_framer.go (`NewPeerGroupFramer`, `NewPartitionFramer`,
  `NewUnboundedPrecedingToCurrentRowFramer`).

Measured ablation (ethara, arm64, offline): with go.mod and go.sum at the base's own pins (dolt/go 7bdcf6ee8148,
go-mysql-server b8ef331dca43) and go-mysql-server replaced by a checkout at b8ef331dca43, the base builds and the fixed
tree does not: `server/analyzer/init.go:130:14: undefined: planbuilder.IsWindowFunc` and
`server/analyzer/init.go:156:21: undefined: planbuilder.IsMySQLWindowFuncName`. go-mysql-server's newest tag is v0.20.0
(2025-05-13); no release carries the hook. The environment carries the PR's go.mod/go.sum hunks (dolt/go 8afd506a45ea and
the go-mysql-server version) and replaces go-mysql-server with the read-only checkout; with the new pins the base already
fails TestValuesStatement and TestScripts (go-mysql-server#3614's float64 Sum/Avg).

## Load-bearing work

The reference (solution/fix.patch, 14 files, +1391/-33) does the following, by file:

- server/functions/framework/functions.go: `NewWindowFunctionFn` (a constructor for a `sql.WindowFunction` given the
  arguments and the window), a `WindowFunctionInterface` for functions usable only in an `OVER (..)` clause, and
  `Func0Window` (a zero-argument window function with a `NewWinFunc` constructor); `Func1Aggregate` gains
  `NewAggWindowFunc` so an aggregate can also supply its window form.
- server/functions/framework/catalog.go: `RegisterWindowFunction`, next to `RegisterFunction` and
  `RegisterAggregateFunction`, and catalog lookup for window functions.
- server/functions/framework/compiled_window_function.go (new): `CompiledWindowFunction`, the expression the planner
  builds for a window-only function, which keeps the window bound by the planbuilder and builds the runtime
  `sql.WindowFunction`.
- server/functions/framework/compiled_aggregate_function.go: each resolved overload supplies its own buffer and window
  function (`aggregateOverload`), `Children()` includes the bound window's PARTITION BY / ORDER BY expressions (as
  go-mysql-server's unaryAggBase does), and `WithChildren` preserves the id and window the planbuilder bound.
- server/functions/window/{init.go,row_number.go,rank.go} (new): `row_number`, `rank`, `dense_rank` and `percent_rank`
  returning `bigint` (percent_rank `double precision`), with go-mysql-server's ranking algorithm (rank = rows before the
  peer group + 1) and its framers (peer groups for the rank family, the whole partition for row_number).
- server/functions/aggregate/{numeric_aggregates.go,avg_aggregates.go} (new) and init.go: PostgreSQL-typed `sum` and `avg`
  overloads for int2, int4, int8, numeric, float4 and float8, each with a GROUP BY buffer and a window function; a shared
  framer state whose default framer is "unbounded preceding to current row".
  A numeric `avg` result is reduced (`Reduce`) to carry no trailing fractional zeros (`15`, `2.5`), as the statement
  says; the numeric division alone would keep PostgreSQL's display scale of 16.
- server/analyzer/init.go: assigns Doltgres's own `IsWindowFunc` to the planbuilder's `IsWindowFunc` hook, beside the
  existing assignment of `IsAggregateFunc`; both accept the MySQL names plus the PostgreSQL-only aggregates.
- server/analyzer/type_sanitizer.go: leaves every go-mysql-server aggregate or window expression (any
  `sql.WindowAdaptableExpression`) unwrapped instead of an allow-list of names, because such expressions are evaluated
  only through their buffers and window functions, never by a GMSCast that evaluates its child directly.
- server/initialization/initialization.go: `window.Init()` after `aggregate.Init()`.
- postgres/parser/parser/sql.y: `OVER window_name` builds `tree.WindowDef{RefName: ..}`; the parser outputs (gitignored
  at this commit) are regenerated with postgres/parser/build.sh.

## Interface and naming conventions

No graded test binds a Go identifier of the fix: the graded tests are SQL scripts run through testing/go's `RunScripts`
and through go-mysql-server's enginetest harness. The names below follow the repository's conventions.

### Registration goes through the function framework and an init helper per family

Aggregates are declared as framework values and registered from an `init<Family>` helper called by the package's
`Init()`. Convention reference (pristine base): server/functions/aggregate/init.go is `func Init() { initBoolAggs() }`;
server/functions/aggregate/bool_aggregates.go:26-27 registers with `framework.RegisterAggregateFunction(boolAnd)` /
`(boolOr)`; server/functions/framework/catalog.go:42 and :87 define `RegisterFunction` and `RegisterAggregateFunction`;
server/initialization/initialization.go:59-60 calls `functions.Init()` and `aggregate.Init()`. By this convention the new
aggregates register from `initNumericAggs()` / `initAvgAggs()` in aggregate.Init, the window-only functions from a
`window` package whose `Init()` calls `initRanking()`, registration uses `framework.RegisterWindowFunction`, and
initialization calls `window.Init()`.

### The planbuilder hook is set where the aggregate hook is set

server/analyzer/init.go:129 (base) sets `planbuilder.IsAggregateFunc = IsAggregateFunc`. The pinned engine adds the
sibling hook `planbuilder.IsWindowFunc` (sql/planbuilder/aggregates.go:585-586), defaulting to
`IsMySQLWindowFuncName`. By this convention Doltgres assigns its own `IsWindowFunc` to the planbuilder's `IsWindowFunc` hook beside it, and its
`IsWindowFunc` extends `planbuilder.IsMySQLWindowFuncName` exactly as `IsAggregateFunc` extends
`planbuilder.IsMySQLAggregateFuncName`.

### Window functions implement the engine's window contracts

go-mysql-server's own ranking functions (sql/expression/function/aggregation/window_functions.go, `rankBase` and its
wrappers) implement `sql.WindowFunction` (StartPartition, DefaultFramer, Compute, Dispose) and choose their framer in
`DefaultFramer`. The Doltgres functions implement the same interface with the same framers; their result types are the
existing `pgtypes.Int64`, `pgtypes.Float64` and `pgtypes.Numeric` values. Any parallel framing mechanism does not follow this convention.

### Grammar changes are regenerated, not hand-edited

CONTRIBUTING.md step 5 and postgres/parser/build.sh generate sql.go, help_messages.go and lex/{keywords,tokens,
reserved_keywords}.go from postgres/parser/parser/sql.y (all gitignored at this commit). A grammar change is made in
sql.

## Verification

Measured on ethara (arm64 container, golang:1.26.10-bookworm, GOPROXY=off), three repetitions each:

| Run | Tree | Result |
|---|---|---|
| RED | base + pins + test.patch | F2P 4/4 FAIL; P2P PASS |
| GREEN | base + pins + fix (parser regenerated) + test.patch | F2P 4/4 PASS; P2P 21/21 PASS |
| P2P check | base test files + fix | TestSmokeTests, TestValuesStatement, TestScripts FAIL (base assertions expect MySQL types) |
| base check | base + pins, base test files | TestSmokeTests PASS; TestValuesStatement and TestScripts FAIL already at base |
| run 3 | fix with the base's own pins (go-mysql-server b8ef331dca43) | does not compile (undefined planbuilder.IsWindowFunc / IsMySQLWindowFuncName) |

The P2P check result is why PASS_TO_PASS runs on the PR's versions of the test files, not the base versions.

## Root cause

Doltgres registered no window functions and no numeric-typed sum/avg, so every such call fell through to
go-mysql-server's MySQL implementations; and the grammar mapped a named window reference to a window definition
instead of a reference.

## Solution shape

Add a window-function family to the function framework (declaration type, catalog registration, compiled expression),
give aggregates an optional window form, implement the ranking functions and the PostgreSQL-typed sum/avg on the engine's
window framework, route OVER(..) calls through the engine's window hook, keep window state across analyzer rewrites, and
fix the grammar for named window references (regenerating the parser).

## Ordered plan

1. Read the engine's window framework (sql/expression/function/aggregation/window_framer.go, window_functions.go) and the
   planbuilder hook (sql/planbuilder/aggregates.go).
2. Extend server/functions/framework (functions.go, catalog.go, compiled_window_function.go,
   compiled_aggregate_function.go).
3. Implement server/functions/window and the numeric/avg aggregates; register them.
4. Set the planbuilder hook in server/analyzer/init.go and keep aggregate/window expressions unwrapped in the type sanitizer.
5. Change sql.y and run postgres/parser/build.sh.
6. Build, vet, gofmt, and run go test ./testing/go and ./testing/go/enginetest.

## Graded tests

- FAIL_TO_PASS (4): testing/go/window_test.go::TestWindowFunctions (new), testing/go/smoke_test.go::TestSmokeTests,
  testing/go/values_statement_test.go::TestValuesStatement, testing/go/enginetest/doltgres_engine_test.go::TestWindowFunctions
  (un-skipped by the PR; it runs go-mysql-server's window-function scripts from the pinned checkout).
- PASS_TO_PASS (21): testing/go/smoke_test.go::TestEmptyQuery; testing/go/enginetest/doltgres_engine_test.go::
  TestWindowRowFrames (un-skipped by the PR, passes at base), TestScripts (its skip list gains two MySQL-specific scripts),
  and the file's 18 other functions that run: TestQueryErrors, TestAmbiguousColumnResolution, TestInsertDuplicateKeyKeyless,
  TestReplaceInto, TestReplaceIntoErrors, TestDeleteFromErrors, TestPkOrdinalsDML, TestIndexedExpressions, TestNaturalJoin,
  TestNaturalJoinEqual, TestNaturalJoinDisjoint, TestInnerNestedInNaturalJoins, TestKeylessDoltMergeCVsAndConflicts,
  TestNullRanges, TestJoinStats, TestStatisticIndexes, TestDoltStorageFormat, TestJsonAdaptiveEncoding.
- Not listed: TestWindowRangeFrames and TestNamedWindows (the PR only adds comments; they stay `t.Skip()` at the top) and
  the file's other functions that call `t.Skip()` at the top; they never run in any tree.

## Pitfalls

## Provenance

```yaml
# ── canonical head: the 11 keys every shipping TRUTH.md carries, in THIS order ──
uuid: c0642d84-cb7a-5e60-82f9-dbbcdce93911
instance_id: c0642d84-cb7a-5e60-82f9-dbbcdce93911
fix_patch_sha256: bdb3e63028743b608c86b67b4d7294b1cb11d598db2ff3dd70ef374cdc8bc694
language: go
targets_total: 4
authored_by: yug.patidar@ethara.ai
status: verified_reference
golden_score_measured: 1.0
golden_score_runs: 3
golden_score_verified_by: recorded_test_results
caveat: >
  Grade cross-repo reasoning: the fix is correct only if it builds against go-mysql-server at the pinned commit (the
  planbuilder's window-function hook and the named-window fixes) and confines edits to doltgresql; mutating the
  read-only checkout or moving the module pins is wrong even if the target tests pass. Deviations from the reference
  sample, each required: (1) the environment carries the PR's go.mod/go.sum hunks (dolt/go and go-mysql-server pins),
  because the frozen grader strips module-file changes under the strict module policy, and replaces go-mysql-server with
  the read-only checkout; (2) the parser of this commit is generated (postgres/parser/build.sh), so both images generate
  it and solve.sh regenerates it after applying the grammar change; (3) PASS_TO_PASS runs on the PR's test files because the base
  versions of smoke_test.go and values_statement_test.go assert the old MySQL result types; (4) only the PR-touched
  enginetest file's functions that run are listed, its t.Skip()ped functions never run; (5) Go site kinds go_build (with
  the four test-only packages excluded), go_vet, gofmt_clean, trajectory_read_before_edit and trajectory_test_ran beyond
  the reference's text_present and repo_untouched; (6) the agent
  runtime (openhands-sdk 1.58.2) has its own CPython 3.12 venv, /opt/openhands-sdk-venv, and the grader's CPython 3.14.6
  venv lives only in the verifier image. The PR merged on 2026-07-15, after the 2026-07-01 recency line.

# ── multi-repo extension: append AFTER the head, never interleaved ──
category: crossrepo
adapter: multirepo-adapter
schema_version: "1.6"
parent_commit: 7886f0f87010c73da7115fcf9dc275ca25ff1cf7
repos:
  - { name: doltgresql,      role: target,  commit: 7886f0f87010c73da7115fcf9dc275ca25ff1cf7, path: doltgresql }
  - { name: go-mysql-server, role: context, commit: b405ea03e3b0e4c6896dd96ad0a5f8f36d29e44e, path: go-mysql-server }
upstream_commit: b405ea03e3b0e4c6896dd96ad0a5f8f36d29e44e
repos_touched: 1
files_touched_total: 14
load_bearing_files: 13
preserve_total: 21
tests_verified: true
source_pr_url: https://github.com/dolthub/doltgresql/pull/2913
```
