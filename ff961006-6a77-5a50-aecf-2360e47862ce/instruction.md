# Configure v1 A2A clients from the Agent Card and advertise the JSON-RPC endpoint the server mounts

## Description

The v1 A2A integration of trpc-agent-go (the remote A2A agent and the A2A server) has to follow
the current trpc-a2a-go v2 API, which the workspace pins at a newer, unreleased commit. The
module files already resolve that commit, so they need no change. Three problems remain.

The remote A2A agent ignores how an Agent Card says it should be reached. Whether the card is
supplied by the caller or discovered from the agent URL, the agent always talks JSON-RPC to the
card's primary URL. An agent that publishes an HTTP+JSON interface, or that routes requests by
tenant, cannot be called correctly, and interfaces that declare an incompatible A2A protocol
version are used as if they were compatible.

The A2A server advertises its JSON-RPC endpoint without the trailing slash that trpc-a2a-go
mounts for a non-root path. A client that POSTs to the advertised URL is redirected, and the
redirect turns the POST into a GET.

The v1 example with retained tasks identifies the task owner from a user ID the caller puts in a
request header, so any caller can look up or list another user's retained tasks.

## Expected Behavior

Remote A2A agent (v1):

- The client is configured from the card's primary interface: the first listed interface whose
  protocol binding the client supports (JSON-RPC or HTTP+JSON) and whose declared protocol
  version is compatible with A2A 1.0. That interface's URL, protocol binding and tenant are used
  for every call. An interface that declares no protocol version is a legacy entry; it is used
  only when no interface with a compatible declared version qualifies.
- A declared protocol version is compatible when it is a plain numeric `major.minor` or
  `major.minor.patch` version whose major and minor numbers match A2A 1.0. Anything else is not
  compatible. An empty version counts as compatible.
- When the card lists interfaces but none of them is compatible, creating the agent fails with an
  error saying that the card has no interface compatible with the A2A protocol version.
- Client options the caller passes explicitly take precedence over the binding and tenant read
  from the card.
- A card without interfaces keeps working as before: its primary URL is used, and the agent URL
  when the card has none.
- The caller's card is never modified, including the array that backs its interface list. A
  signed card (one that carries signatures) is kept exactly as supplied and is what the agent
  reports as its card. An unsigned card keeps reporting the resolved URL, as today.

A2A server (v1):

- The Agent Card built by the package's card helper advertises the exact JSON-RPC endpoint the
  server mounts: a path that does not end in `/` (an empty path included) gets one, an escaped
  path stays escaped, and a query string is kept.
- The server mounts its JSON-RPC handler at the path of the card's primary URL (the root when
  there is none), unless the caller configures the endpoint explicitly, so the advertised and the
  mounted endpoint agree.
- The server normalizes the card's interfaces on its own copy and never modifies the caller's
  card. A signed card that this normalization would change is rejected, because its signature
  would no longer match what is served. A signed card that is already in its final form is
  accepted.
- Legacy v0 clients keep working when v0 compatibility is enabled.

Retained-task example (v1):

- The v1 example server and task client in the examples module stop relying on a caller-supplied
  `X-User-ID` header for retained tasks. With retained tasks enabled, the server authenticates
  callers by an API key sent in the `X-API-Key` header, maps each key to a trusted user ID, and
  scopes retained tasks to that user; the task client sends its key the same way. Credentials are
  configured outside the source code.
- `examples/a2aagent/v1/README.md` documents how to configure the keys and that every request
  for a retained task must use a key mapped to the same user.

Required interface:

- Package `agent/a2aagent/v1` gains `func isCompatibleProtocolVersion(version string) bool`,
  which reports whether a declared interface protocol version is compatible, by the rule above.
- Package `server/a2a/v1` gains `func normalizeJSONRPCEndpoint(host string) string`, which
  returns the endpoint URL a card for `host` advertises: the URL normalized the way the package
  already normalizes hosts, plus the trailing-slash rule above.
- The error for a card with no compatible interface contains
  `no interface compatible with A2A protocol 1.0`.
- The error for a signed card that needs normalization is exactly
  `signed agent card requires normalization; provide a card signed with the final served URL`.

The client options, protocol bindings, interface fields and card normalization this change relies
on are defined in the read-only reference repository `trpc-group/trpc-a2a-go` (its v2 module) at
its pinned, unreleased commit. Read it before you change the target, to build against the exact
definitions trpc-agent-go depends on.

Keep every Go file you change `gofmt`-formatted and the whole root module building, and run the
tests of the packages you change before you finish. Do not create, modify or delete test files,
test data or fixtures; verify your change with the existing tests.

The repository is at `trpc-agent-go`, checked out at commit
`45f287cf7eaf3542db00ff4ba0087ca7d3df45b5`.

---

## Workspace

The following repositories are pre-installed in your workspace and available for import:

| Repository | Path |
|---|---|
| `trpc-group/trpc-agent-go` | `trpc-agent-go` |
| `trpc-group/trpc-a2a-go` | `trpc-a2a-go` |

Consult `trpc-a2a-go` to determine the exact definitions the target expects. Do not modify anything under that checkout, and do not edit tests or fixtures.
