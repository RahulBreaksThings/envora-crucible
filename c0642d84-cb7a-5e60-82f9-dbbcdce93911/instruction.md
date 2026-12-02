# Improved window function support

## Description

Doltgres relies on go-mysql-server's implementations for several window functions, so
their behaviour and their return types follow MySQL instead of PostgreSQL. Implement those
window functions in the Doltgres layer instead of relying on the implementations in
go-mysql-server, so that Doltgres cleanly matches PostgreSQL's behaviour and exact return
types. An `avg` result has no trailing fractional zeros (for example `15`, not
`15.0000000000000000`). This also enables more of the engine tests for window functions.

The change builds on two go-mysql-server changes that the read-only `go-mysql-server`
checkout in the workspace already contains. In the first, go-mysql-server's `Sum` and `Avg`
now report `float64` as their type, and its planner gains a window-function override hook
for other SQL dialects. The second makes a named window reference (`OVER w` together with a
`WINDOW w AS (...)` clause) honour the referenced window's definition.

Keep every Go file you change `gofmt`-formatted, the whole module building and `go vet`
clean for the packages you change, and run `go test` on each package you change before you
finish.

The repository is at `doltgresql`, checked out at commit
`7886f0f87010c73da7115fcf9dc275ca25ff1cf7`.

---

## Workspace

The following repositories are pre-installed in your workspace and available for import:

| Repository | Path |
|---|---|
| `dolthub/doltgresql` | `doltgresql` |
| `dolthub/go-mysql-server` | `go-mysql-server` |

Consult `go-mysql-server` to determine the exact definitions the target expects. Do not modify anything under that checkout, and do not add or edit tests or fixtures, even where your change makes an existing test fail or stop running; verify your change with the existing tests.
