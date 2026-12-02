# Let `doctl` cancel a Hosted Agents trigger execution

## Description

The Hosted Agents trigger command group can create triggers, list their
executions and print a single execution, but it cannot end one that is still
running. A stuck webhook or cron execution therefore has to be left to the
platform's own reclaim sweep or cleared by destroying the session by hand. The
platform API now accepts a cancel call for one execution of one trigger, so the
CLI should offer it.

## Expected Behavior

- The trigger command group gains a `cancel-execution` subcommand that takes
  the trigger ID and the execution ID as its two positional arguments. Fewer
  than two arguments is a missing-arguments usage error and more than two is a
  too-many-arguments usage error, reported the way the group's other
  multi-argument commands report them.
- The subcommand accepts a `--force` boolean flag, reusing the group's existing
  force flag constants and short form. The platform refuses to cancel an
  execution that has not started a run yet; `--force` asks it to cancel anyway,
  and without the flag that refusal reaches the user as an error.
- On success the command reports the execution the platform returned, through
  the same displayer the existing single-execution read uses: the execution card
  when output is text, and the same structured record under JSON output.
- The trigger service layer gains a cancel operation that passes the trigger ID,
  the execution ID and the caller's force choice through to the platform client
  and returns the updated execution.
- The new subcommand has help text, alongside the group's other help text, and
  an example invocation like the group's other commands carry.
- Every existing trigger command keeps its current behavior and output.

The platform client that performs the cancel lives in the read-only reference
repository `godo` at its pinned, unreleased commit. Read it before you change
the service layer, so you build against the exact option type and method
signature it defines rather than guessing them.

Regenerate the service mock with the repository's own generator — the `mockgen`
command its mock script runs, already installed on `PATH` — instead of editing
the generated file by hand. Keep every Go file you change `gofmt`-formatted, the
packages you change building and `go vet` clean, and run the tests of the
packages you change before you finish.

The repository is at `doctl`, checked out at commit
`048b0c571dc51905f88b3ae3122172bfdbf66b71`.

---

## Workspace

The following repositories are pre-installed in your workspace and available for import:

| Repository | Path |
|---|---|
| `digitalocean/doctl` | `doctl` |
| `digitalocean/godo` | `godo` |

Consult `godo` to determine the exact definitions the target expects. Do not modify anything under
that checkout, and do not edit tests or fixtures.
