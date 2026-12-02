# Dispatch event-bus gRPC callbacks on the context that owns the call or the endpoint

## Description

The `vertx-grpc-eventbus` module carries gRPC calls over the Vert.x event bus.
Its flow control is hand-rolled: every call keeps its own pending-message list
and its own writability bookkeeping, and it registers its event-bus consumers
and sends its event-bus requests without saying which context the resulting
callbacks belong to. Two things follow from that. A call's handlers can run on a
context other than the one that owns them, which is the context a client call
was made on and the context the server was created on, so user code loses the
ordering and threading guarantees a Vert.x context is supposed to give it. And
the per-call bookkeeping duplicates flow-control machinery the core library
already owns, so back-pressure is not propagated across the event bus.

Rework the module so that flow control in both directions is delegated to the
core library's own flow-control queues, and so that every callback is dispatched
on the context that owns it: the context a client call was made on, and the
context the server was created on.

## Expected Behavior

- A call made on a particular context delivers that call's response
  callbacks — per-message and end-of-stream alike — on that same context. A
  server created on a particular context delivers that call's request callbacks
  — per-message and end-of-stream alike — on that same context. This holds for
  unary calls and for bidirectional streaming calls, and for event-loop
  contexts as well as worker contexts.
- Inbound flow control is delegated to the core library, so pausing and
  resuming a call's read stream propagates to the peer across the event bus
  instead of letting the receiving side buffer without bound.
- Outbound flow control is delegated to the core library: a write issued while
  the stream is not writable is queued and its completion is reported once the
  stream drains, and writability changes stay observable as they are today.
- Keep-alive still works: an idle stream that is pinged stays alive rather than
  being closed.
- Everything else the module already does — message encoding, headers,
  trailers, cancellation, unknown-method handling, and the client and server
  invocation APIs — behaves exactly as before, and the module's public API is
  unchanged.

The context-aware entry points the transport needs on the core event bus, and
the queue abstractions it must delegate to, live in the read-only reference
repository `eclipse-vertx/vert.x` at its pinned, unreleased commit; read it
before you change the transport, so that you build against the exact
declarations the module depends on.

Keep the module compiling offline against that checkout, do not hand-edit
generated protobuf code, and run the module's own tests before you finish.

The repository is at `vertx-grpc`, checked out at commit
`43bd068a30f9de4ac766127100c659c1ede0eef9`.

---

## Workspace

The following repositories are pre-installed in your workspace and available for import:

| Repository | Path |
|---|---|
| `eclipse-vertx/vertx-grpc` | `vertx-grpc` |
| `eclipse-vertx/vert.x` | `vert.x` |

Consult `vert.x` to determine the exact declarations the target expects. Do not modify anything under that checkout, and do not edit tests or fixtures.
