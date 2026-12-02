# Collapse repeated cloud host observations from the pmg proxy

## Description

pmg's proxy records a host observation every time a package manager opens a
connection through it. The audit layer translates each observation into a cloud
tool event and appends it to the cloud write-ahead log, from which events are
delivered to SafeDep Cloud. A single install opens many connections to the same
registry host with the same request method, and today every one of them becomes
its own cloud event: the log, the upload and the cloud side each carry one row
per request, even though the rows describe the same thing happening repeatedly.
Host observations should instead be collapsed: a burst of identical
observations should cost the first event plus, once the burst is over, one
further event recording how many observations it stands for.

## Expected Behavior

- The first host observation for a given hostname and request method is
  delivered as it is today, immediately.
- A later host observation with the same hostname and method, arriving inside a
  fifteen-minute window that opens with that first observation and is not
  extended by the repeats, is not delivered as a second event. It is held and
  counted.
- Once a window has expired, the last observation held for that key is
  delivered one more time, carrying how many observations it accounts for,
  itself included — so the first event plus that number equal every raw
  observation of the key. A burst of repeats therefore costs two delivered
  events in all, rather than one per observation.
- That delivery happens when an expired window is next swept: on a later
  observation, or when a pmg process closes. Nothing is on a timer of its own,
  and nothing is delivered before its window has expired.
- Observations that differ in hostname, or in method, belong to different keys
  and never suppress one another. Hostnames and methods are compared exactly as
  they were recorded; nothing is normalised first.
- Cloud events that are not host observations — package decisions, malware
  blocks, session summaries and the rest — are delivered exactly as before:
  never held, never counted, never carrying a repeat count.
- Suppression is shared by every pmg process writing to the same cloud
  write-ahead log, so two invocations that run one after another, or at the same
  time, against the same log collapse exactly as repeats inside one process do:
  one first event between them, and one carrier for the rest.
- Closing a pmg process is one such sweep: it delivers what an already expired
  window was holding, and leaves a window that has not expired alone.
- The local JSONL event log is unchanged: it still records every observation.

Both audit cloud paths — the event emitter and the sync client — must be
constructed so the same rule applies to each; neither may keep the old
undeduplicated behaviour.

The deduplication machinery itself — how a rule is described, how a key is
derived from an event, and how the held state is kept in the log, counted and
swept — lives in the shared cloud library pmg builds against, and only at that
library's pinned, unreleased commit in the read-only reference checkout. The
storage, the counting and the expiry are the library's; what is missing is which
events collapse and by what key. Read it before you change the audit package, so
you build against the exact definitions it
provides — the names it gives those types and options, the arguments they take
and what they return — instead of guessing at them.

Keep every Go file you change `gofmt`-formatted, keep the whole module building
and `go vet` clean for the packages you change, and run the tests of the
packages you change before you finish.

The repository is at `pmg`, checked out at commit
`c3769e0ad4e83826d2f6970b62c26d65a4135f06`.

---

## Workspace

The following repositories are pre-installed in your workspace and available for import:

| Repository | Path |
|---|---|
| `safedep/pmg` | `pmg` |
| `safedep/dry` | `dry` |

Consult `dry` to determine the exact definitions the target expects. Do not modify anything under that checkout, and do not edit tests or fixtures.
