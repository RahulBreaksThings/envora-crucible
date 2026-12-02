# TRUTH.md - 4f85f0a6-7613-5b96-b64c-c32795e72a27

## Defect

`vertx-grpc-eventbus` carries gRPC calls over the Vert.x event bus. At the base commit
`43bd068a30f9de4ac766127100c659c1ede0eef9` its flow control is hand-rolled inside the module:
`EventBusGrpcStreamBase` keeps a per-stream `ArrayDeque` of pending `MessageWrite`s plus its own
send-window and drain bookkeeping, `EventBusGrpcCallBase` keeps its own inbound `ArrayDeque`
with `draining`/`flowing` flags, and `EventBusGrpcEndpoint` registers its event-bus consumer with
`eventBus.consumer(address, this::dispatch)` and the client call sends its requests with
`eventBus.request(address, body, options)`.

Neither of those event-bus entry points lets the caller say which context the resulting callbacks
belong to, so the event bus dispatches them on whatever context happens to be associated with the
registration. Two defects follow:

1. A call's callbacks can run on a context other than the one that owns them, and ownership is not
   the same on the two sides. A server's callbacks belong to the context the server was created on,
   because the handler is bound at creation. A client call's callbacks belong to the context the call
   was made on, because a call's replies follow its caller.

   Both halves of that asymmetry are readable in the pinned sources, so the rule is learnable from
   the repository rather than only from the behaviour the tests demand. On the server side the
   context is captured once, in a constructor:
   `vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcEndpoint.java:47`
   assigns `this.context = (ContextInternal) vertx.getOrCreateContext()` inside the
   `EventBusGrpcEndpoint(...)` constructor declared at `:43`, so whichever context constructs the
   endpoint owns its callbacks for the endpoint's whole life. On the client side the same call is
   made per request instead of once:
   `vertx-grpc-client/src/main/java/io/vertx/grpc/client/impl/GrpcClientImpl.java:103` reads
   `ContextInternal current = (ContextInternal) vertx.getOrCreateContext()` inside
   `configureTimeout(GrpcClientRequest<?, ?>)` declared at `:102`, which runs once per outgoing
   request, so the owning context is whichever one issued the call. Constructor-time capture against
   per-request capture is the whole asymmetry, and it is visible by reading the two files. User code that creates
   `EventBusGrpcServer.server(vertx)` on a specific context, or issues a call from one — the normal
   way to get ordering and threading guarantees out of Vert.x — sees `request.handler`,
   `request.endHandler`, `response.handler` and `response.endHandler` fire on a foreign context. This
   is wrong for both threading models and for both unary and bidirectional streaming calls.
2. The duplicated bookkeeping does not delegate back-pressure to the core library: inbound demand
   and outbound writability are tracked by module-local counters and deques instead of the core
   flow-control queues, and the per-stream write queue reports write completion and drain from
   its own bookkeeping rather than from the queue that owns the pending writes.

## Load-bearing upstream fact

The core event-bus internal interface `io.vertx.core.internal.eventbus.EventBusInternal` and its
two context-aware entry points

```java
<T> MessageConsumer<T> consumer(Context context, MessageConsumerOptions options);          // line 39
<T> Future<Message<T>> request(Context context, String address, Object message, DeliveryOptions options); // line 50
```

exist **only** at the pinned `eclipse-vertx/vert.x` commit
`d3c32fde9e7f65308bcede1feb5b0d84e7173ba2` ("Provide event bus consumer/request context control.",
committed 2026-08-17T20:31:32Z), in
`vertx-core/src/main/java/io/vertx/core/internal/eventbus/EventBusInternal.java`. At the same
commit `VertxInternal` narrows its event-bus accessor to `EventBusInternal eventBus();`
(`vertx-core/src/main/java/io/vertx/core/internal/VertxInternal.java:276`), which is how the
transport reaches the interface from a `ContextInternal` (`ContextInternal.owner()` returns
`VertxInternal`, `ContextInternal.java:167`).

At the previous commit `1404748c68541737de37d002c1a8dbc3cb054c77` the interface still lives in the
**old** package as `vertx-core/src/main/java/io/vertx/core/eventbus/impl/EventBusInternal.java` and
declares only `void start(Promise<Void>)` (line 22) and `void close(Promise<Void>)` (line 27); the
path `io/vertx/core/internal/eventbus/EventBusInternal.java` returns HTTP 404 there, and
`VertxInternal` has no `EventBusInternal` override. The pinned commit is a 10-file, +108/−38 change
that removes the old file, adds the relocated one, implements the two new methods in `EventBusImpl`
(`EventBusImpl.java:132` and `:177`), updates `VertxInternal`, `VertxImpl` and `VertxWrapper`, and
adds `exports io.vertx.core.internal.eventbus;` to both `vertx-core/src/main/java/module-info.java`
(line 91) and `vertx-core/src/main/java21/module-info.java`.

No published `vertx-core` release carries it either. `io/vertx/core/internal/eventbus/
EventBusInternal.java` is absent (HTTP 404) at tags 5.1.0, 5.1.5 and 5.1.10, where the old path is
present (HTTP 200); the first release that has it, 5.2.0, was published to Maven Central on
2026-09-18 09:47 UTC — a month **after** this pull request merged (merge commit
`5488872a1c77e681394484ded1b4684a2bcae93d`, 2026-08-17T20:32:11Z, 39 seconds after the sibling
commit). `eclipse-vertx/vertx-grpc` declares its version as `5.2.0-SNAPSHOT` (root `pom.xml`
line 15) and imports the BOM `io.vertx:vertx-dependencies` at `${project.version}` (line 41), and a
`-SNAPSHOT` is not a release, so no release satisfies the version rule at all. Without reading
`vert.x` at that exact commit the transport cannot be written against the declarations the code
expects, and it does not compile.

Deliberately **not** load-bearing, because each is present at the previous commit and so is
discoverable without the pin: `io.vertx.core.internal.concurrent.InboundMessageQueue` and its
two-executor constructor (line 43 at both commits) with the `handleResume`/`handlePause`/
`handleMessage`/`handleDispose` hooks, `io.vertx.core.internal.concurrent.OutboundMessageQueue`,
`io.vertx.core.eventbus.MessageConsumerOptions`, `io.vertx.core.internal.ContextInternal`
(`executor()`, `eventLoop()`, `toBuilder()`, `beginDispatch()`/`endDispatch(…)`),
`io.vertx.core.internal.ContextBuilder` and `VertxInternal.createContext(ThreadingModel)`
(previous-commit line 227, pinned line 228). The fix uses all of them, but only the relocation plus
the two new entry points are unavailable below the pin.

## Load-bearing work

`solution/fix.patch` is the pull request's non-test change to the target: 9 files under
`vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/`; none of them changes a type or
factory under the public `io.vertx.grpc.eventbus` package:

```
vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcCallBase.java
vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcClientCall.java
vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcClientImpl.java
vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcClientInvoker.java
vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcEndpoint.java
vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcServerCall.java
vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcServerImpl.java
vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcStreamBase.java
vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/Utils.java
```

The lines that cannot be written without the pinned sibling are all in
`EventBusGrpcEndpoint.java` (post-fix lines 9, 28, 114, 118):

```java
import io.vertx.core.internal.eventbus.EventBusInternal;
private final EventBusInternal eventBus;
return eventBus.request(context, address, body, options);
MessageConsumer<Object> consumer = eventBus.consumer(producerContext, new MessageConsumerOptions().setAddress(address));
```

The base target has **zero** references to `EventBusInternal` or `io.vertx.core.internal.eventbus`
anywhere in the repository, and none to `InboundMessageQueue` or `OutboundMessageQueue` under
`vertx-grpc-eventbus/`; the two core queue types are already used by three files in other modules
(`vertx-grpc-common/../impl/GrpcDeframingStream.java`,
`vertx-grpcio-common/../impl/stub/StreamObserverReadStream.java` and
`vertx-grpcio-common/../impl/stub/GrpcWriteStream.java`).

By layer:

1. `EventBusGrpcEndpoint` — holds `EventBusInternal` (from `producerContext.owner().eventBus()`)
   and the owning `producerContext`; the constructor moves from `(Vertx, EventBus, String, …)` to
   `(ContextInternal producerContext, String, …)`; `Future<Void> bind()` becomes
   `void bind(Promise<Void>)`; the `context()` and `eventBus()` accessors disappear; two
   package-private wrappers `request(ContextInternal, String, Object, DeliveryOptions)` and
   `consumer(String, Handler<Message<Object>>)` pass the context into the core entry points;
   `StreamRegistration` gains `localEndpoint()` and `remoteEndpoint()` accessors; the liveness
   timer runs on `producerContext` and is cancelled via `vertx.cancelTimer`.
2. `EventBusGrpcCallBase` — replaces its inbound deque and `draining`/`flowing` flags with an
   `InboundMessageQueue<Object>` over the producer executor (the local endpoint's
   `producerContext`) and the consumer executor (the call's `consumerContext`); `handleMessage`
   dispatches the event and replenishes `DEFAULT_WINDOW` (moved here from `EventBusGrpcStreamBase`,
   value 64 unchanged) with a window-update transport frame; `pause()`/`fetch(long)` delegate to the
   queue; the emit helpers become `emitFrameInbound`/`emitEndInbound`/`emitExceptionInbound` (queued,
   producer thread) plus `dispatchFrameInbound`/`dispatchEndInbound` (direct, consumer thread).
3. `EventBusGrpcStreamBase` — replaces the pending-write deque and send-window counter with an
   `OutboundMessageQueue<MessageWrite>` on `context.eventLoop()`; `test` spends one unit of credit
   per write, `handleDrained` fires the drain handler, `handleDispose` fails pending writes after
   `failPendingWrites`; `writeQueueFull()` is `!outboundQueue.isWritable()`; `grantSendWindow`
   adds credit and calls `tryDrain()`.
4. `EventBusGrpcClientImpl`, `EventBusGrpcServerImpl` — capture the caller's context in `create`,
   derive an event-loop producer context with `Utils.eventLoopCtx`, and complete `create`'s future
   through `bind(promise)`; the client builds each request on `vertx.getOrCreateContext()`; the
   server dispatches handlers on its consumer context with `beginDispatch`/`endDispatch` and runs
   `close()` on that context.
5. `EventBusGrpcClientCall`, `EventBusGrpcServerCall`, `EventBusGrpcClientInvoker` — use
   `consumerContext` for promises and futures, call `endpoint.request(consumerContext, …)`, and use
   the renamed emit/dispatch helpers; the server's pending-headers buffering is removed.
6. `Utils.java` — a package-private helper `static ContextInternal eventLoopCtx(ContextInternal)`.

## Interface conventions

The graded tests bind **no identifier the fix introduces**. Every name they call already exists at
the base commit, so the binding contract on the target is preservation, and the fix's own
identifiers are fixed by the sibling's declarations and the module's existing patterns. Each item
below names the correct choice and the evidence in pristine source at the base commits
(`vertx-grpc@43bd068a`, `vert.x@d3c32fde`).

**1. Public entry points stay exactly as they are.** The context tests create endpoints with
`EventBusGrpcClient.client(vertx)` and `EventBusGrpcServer.server(vertx)`
(`EventBusGrpcClient.java:35`, `EventBusGrpcServer.java:35`), which delegate to
`EventBusGrpcClientImpl.create(vertx, …)` / `EventBusGrpcServerImpl.create(vertx, …)`
(`EventBusGrpcClient.java:36`, `EventBusGrpcServer.java:36`). The owning context is therefore
captured inside `create` from `vertx.getOrCreateContext()`, the same call the base endpoint already
makes (`EventBusGrpcEndpoint.java:47`). The tests obtain their contexts through the sibling's
`VertxInternal.createContext(ThreadingModel)` (`VertxInternal.java:228`). The streaming test drives
`writeQueueFull()` and `drainHandler(…)` through the response, which the transport satisfies as a
`GrpcOutboundStream` (`vertx-grpc-common/../impl/GrpcOutboundStream.java:26`, `:29`; base
implementations `EventBusGrpcCallBase.java:52`, `EventBusGrpcStreamBase.java:114`). The client
test reads `EventBusHeaders.HEADER_PREFIX` (`EventBusHeaders.java:56`).

**2. The event bus is held as `EventBusInternal` and called through its two context-aware entry
points.** The sibling declares `consumer(Context, MessageConsumerOptions)`
(`EventBusInternal.java:39`) and `request(Context, String, Object, DeliveryOptions)`
(`EventBusInternal.java:50`), implements them in `EventBusImpl` (`EventBusImpl.java:177`, `:132`),
exports the package (`module-info.java:91`) and returns the type from
`VertxInternal.eventBus()` (`VertxInternal.java:276`). The transport obtains it from
`producerContext.owner().eventBus()` with no cast; the two calls above are the public access
path.

**3. The endpoint's wrappers mirror the shapes they wrap.** `request(ContextInternal, String,
Object, DeliveryOptions)` takes its parameters in the order of `EventBusInternal.request`
(`EventBusInternal.java:50`). `consumer(String, Handler<Message<Object>>)` keeps the shape of the
public `EventBus.consumer(String, Handler<Message<T>>)` (`vert.x` `EventBus.java:160`) that the base
call sites already use — `eventBus.consumer(address, this::dispatch)` (`EventBusGrpcEndpoint.java:87`)
and `eventBus().consumer(serviceFqn, adapter)` (`EventBusGrpcServerImpl.java:99`) — so both call
sites change only their receiver.

**4. Contexts are named `producerContext` and `consumerContext`.** The core inbound queue's
constructor names its executors `producer` and `consumer`
(`InboundMessageQueue(EventExecutor producer, EventExecutor consumer)`,
`InboundMessageQueue.java:43`), and `EventBusInternal`'s javadoc calls the consumer argument "the
consumer context" (`EventBusInternal.java:34`). The endpoint's event-bus side is the producer, the
call's user-facing side is the consumer; the fields follow those roles.

**5. Inbound flow control is an anonymous `InboundMessageQueue` subclass.** The sibling's hooks are
`handleResume` (`InboundMessageQueue.java:268`), `handlePause` (`:274`), `handleMessage` (`:282`)
and `handleDispose` (`:292`), driven by `write(M)` (`:130`), `pause()` (`:189`) and `fetch(long)`
(`:198`). The repository already uses exactly this shape in
`vertx-grpc-common/../impl/GrpcDeframingStream.java:29` (anonymous subclass overriding
`handleResume`/`handlePause`/`handleMessage`) and
`vertx-grpcio-common/../impl/stub/StreamObserverReadStream.java:51`. `pause()` and `fetch(long)`
on the call delegate to the queue.

**6. Outbound flow control is an anonymous `OutboundMessageQueue` subclass.** The sibling declares
the constructor `OutboundMessageQueue(EventExecutor)` (`OutboundMessageQueue.java:32`), the
predicate `test(M)` (`:50`), `isWritable()` (`:57`), `write(M)` (`:68`), `tryDrain()` (`:135`),
`close()` (`:149`), and the hooks `handleDrained()` (`:179`) and `handleDispose(M)` (`:193`). The
in-repo template is `vertx-grpcio-common/../impl/stub/GrpcWriteStream.java:40`: `test` writes
when the downstream is ready, `handleDrained` fires the drain handler, and readiness calls
`tryDrain`. By that template `writeQueueFull()` is `!isWritable()`, credit arrival calls
`tryDrain()`, and the drain handler fires from `handleDrained`.

**7. Credit is advertised with the existing window-update frame and window constant.** The base
already sends credit as
`sendTransportFrame(TransportFrame.newBuilder().setWindowUpdate(WindowUpdate.newBuilder().setDelta(…)))`
(`EventBusGrpcStreamBase.java:63`, `EventBusGrpcClientCall.java:268`), over the proto's
`window_update` field (`eventbus_transport.proto:24`, message `WindowUpdate` at `:46`). The window
is `static final int DEFAULT_WINDOW = 64;` (`EventBusGrpcStreamBase.java:18`), read at
`EventBusGrpcClientCall.java:49` and `EventBusGrpcServerImpl.java:267`, and the initial window is
advertised under the existing header `EventBusHeaders.INITIAL_WINDOW` (`EventBusHeaders.java:40`).
The fix moves `DEFAULT_WINDOW` into `EventBusGrpcCallBase` with the same value; the
`EventBusGrpcStreamBase.DEFAULT_WINDOW` reference still resolves because `EventBusGrpcStreamBase`
extends `EventBusGrpcCallBase`.

**8. Inbound helpers carry the `Inbound` suffix.** The base call already names its inbound-path
helpers `drainInbound()` (`EventBusGrpcCallBase.java:107`) and `dispatchInbound(Object)` (`:121`),
next to `emit`/`emitEnd`/`emitException` (`:92`, `:97`, `:102`). The fix's
`emitFrameInbound`/`emitEndInbound`/`emitExceptionInbound` and
`dispatchFrameInbound`/`dispatchEndInbound` are parallel to that suffix. These are protected members
of the implementation package and no test binds them, so this is a naming parallel, not a contract.

**9. Readiness is signalled with `void bind(Promise<Void>)`.** This is parallel to the sibling's own
lifecycle methods on the same interface, `void start(Promise<Void> promise)` and
`void close(Promise<Void> promise)` (`EventBusInternal.java:24`, `:29`): the caller owns the promise
and `create` maps its future to the endpoint. `bind` is package-private and no test binds it.

**10. Accessors have no `get` prefix.** `EventBusGrpcEndpoint` exposes `id()` (`:56`),
`address()` (`:68`), `pingInterval()` (`:72`), `pingTimeout()` (`:76`), and `StreamRegistration`
exposes `id()` (`:245`) over its field `remoteEndpoint` (`:237`). The added `localEndpoint()` and
`remoteEndpoint()` follow that form.

**11. Handler dispatch on the server uses `beginDispatch`/`endDispatch`.** The sibling's own default
`dispatch(Runnable)` in `ContextInternal` brackets the handler with
`ContextInternal prev = beginDispatch(); … endDispatch(prev);` (`ContextInternal.java:225`–`233`;
declarations at `:278` and `:288`). The server's `MethodHandler.invoke` uses the same bracket on
its consumer context.

**12. `Utils.eventLoopCtx(ContextInternal)` is new to this fix.** No existing helper in the
repository derives an event-loop context from a worker context; the helper is built from the
sibling's `Context.threadingModel()` (`Context.java:194`), `ContextInternal.toBuilder()`
(`ContextInternal.java:531`), `ContextBuilder.withThreadingModel(…)` (`ContextBuilder.java:27`) and
`build()` (`:62`). The class name is parallel to the implementation-package static-helper classes
`vertx-grpc-common/../impl/Utils.java:28` and `vertx-grpcio-common/../impl/Utils.java:33` (both
`public`; this one is package-private because nothing outside the package uses it).

## Verification

Measured in Docker (`maven:3.9-eclipse-temurin-21`, digest
`sha256:99e61abcff91a9b1333463bd8451fb18495d6eba9250ac66a338b518f8278320`, JDK 21) with the
sibling built from source as `5.2.0-SNAPSHOT`. Full transcript in
`output/_research/vertx-grpc-eventbus-flow-control/PROOF.md`.

| Screen | Target | Sibling | Result |
|---|---|---|---|
| control | base, no patches | pinned commit | build 0, `Tests run: 47, Failures: 0` |
| before | base + `tests/test.patch` | pinned commit | build 0, `Tests run: 51, Failures: 6` |
| after ×3 | base + fix + test | pinned commit | build 0, `Tests run: 51, Failures: 0`, identical 3× |
| below the pin | base + fix + test | previous commit | build **1**: `package io.vertx.core.internal.eventbus does not exist` at `EventBusGrpcEndpoint.java:[9,39]` and `cannot find symbol / symbol: class EventBusInternal` at `:[28,17]` |
| newest release | base + fix + test | released `vertx-core` 5.1.10 classes | build **1**, same two errors |
| sanity | base, **no** fix | previous commit | build 0, `Tests run: 47, Failures: 0` |

The sanity screen is the decisive one: the base target still builds and passes against the previous
sibling commit, so the two failing builds are caused specifically by the fix's new dependency on
the relocated interface, not by any general incompatibility between the two sibling versions.

`solution/fix.patch` and `tests/outcome/test.patch` together reproduce the upstream merge commit
`5488872a1c77e681394484ded1b4684a2bcae93d` byte for byte from the base tree (`diff -rq` empty),
and each applies at the base with `patch -p1 -F0` at zero fuzz.

## Root cause

`EventBusGrpcEndpoint` talks to the event bus through the context-agnostic `EventBus` facade. The
facade has no parameter for the context the callbacks should be dispatched on, so the endpoint
cannot express "deliver this consumer's and this request's callbacks on the context that created
me". Everything downstream — the per-stream write deque, the inbound deque and flags, the
re-dispatch through `context().runOnContext(…)` in the server — is the module compensating for not
being able to say that.

## Solution shape

Hold the event bus as the core internal interface rather than the public facade, take the owning
context in the endpoint constructor, and pass that context into the consumer registration and into
every request, so the core library dispatches the callbacks on it. Then delete the hand-rolled
queues and delegate: inbound demand to the core inbound message queue (producer executor = the
local endpoint's producer context, consumer executor = the call's consumer context) with the
existing window-update frame on the wire, outbound writes to the core outbound message queue on the
context's event loop. Thread the owning context through the client and server implementations, the
invoker and both call classes so none of them reaches back for `Vertx` or for a context of its own.
Leave every public type and factory signature untouched.

## Ordered plan

1. Read `vert.x` at the pinned commit — `vertx-core/src/main/java/io/vertx/core/internal/eventbus/`,
   `internal/VertxInternal.java`, `internal/ContextInternal.java` and `internal/concurrent/` — and
   note the declarations the transport will need.
2. `EventBusGrpcEndpoint`: hold `EventBusInternal` and an owning `producerContext`; change the
   constructor and `bind`; add the `request(ContextInternal, …)` and `consumer(String, Handler)`
   wrappers that pass the context into the core entry points; add `localEndpoint()` and
   `remoteEndpoint()` on the registration; drop `context()`/`eventBus()`.
3. `EventBusGrpcStreamBase`: replace the pending-write deque and send window with the core outbound
   message queue on the context's event loop; report drain from `handleDrained`, fail pending
   writes from `handleDispose`.
4. `EventBusGrpcCallBase`: replace the inbound deque and flags with the core inbound message queue
   over the producer and consumer executors; implement its hooks; replenish credit with the
   window-update transport frame.
5. `EventBusGrpcClientImpl`, `EventBusGrpcClientInvoker`, `EventBusGrpcClientCall`,
   `EventBusGrpcServerImpl`, `EventBusGrpcServerCall`: thread the owning context through; stop
   re-deriving a context; use `vertx.cancelTimer` rather than `context.owner().cancelTimer`.
6. Add `Utils.java` for the event-loop-context helper.
7. Build the module offline and run its tests.

## Graded tests

`FAIL_TO_PASS` — 5 ids, each red at base + `tests/outcome/test.patch` and green with the fix:

```
EventBusGrpcContestTest.java::testEventLoopUnary
EventBusGrpcContestTest.java::testEventLoopBidi
EventBusGrpcContestTest.java::testWorkerUnary
EventBusGrpcContestTest.java::testWorkerBidi
EventBusGrpcStreamingTest.java::testQueuedWriteCompletesOnDrain
```

The four `EventBusGrpcContestTest` cases are new in the pull request. Each creates two separate
contexts from `VertxInternal.createContext(…)`, one for the client and one for the server, and then
asserts the owning context on each side rather than one shared context: the server callbacks assert
the server's creation context, while the client response callbacks assert the context the call was
made on, which the test takes from `vertx.getOrCreateContext()`. That distinction is the point of
the case, and it runs over the cross product of {event-loop, worker} × {unary, bidirectional}. They are exactly what the two new context-aware
event-bus entry points enable, and the base implementation cannot satisfy them.

`testQueuedWriteCompletesOnDrain` exists at the base and `tests/outcome/test.patch` changes its
body: it registers a drain handler on the server response, subscribes to the response before ending
the request, and adds three assertions — more than one message was written, every written message
was received (`assertEquals(written.get(), replies.size())`), and the drain handler fired exactly
once (`assertEquals(1, drains.get())`). The pristine version passes at the base (control screen,
47/47); the patched version is red at base + test.patch and green with the fix, so it is genuine
fail-to-pass.

`PASS_TO_PASS` — 46 ids, every one in a file the pull request touches
(`EventBusGrpcClientTest.java`, `EventBusGrpcServerTest.java`, `EventBusGrpcStreamingTest.java`,
`EventBusGrpcContestTest.java`, all under `vertx-grpc-eventbus/src/test/java/io/vertx/tests/eventbus/`):

- 32 test methods of those files that the pull request leaves unchanged;
- 14 test methods the pull request changes (they move to the `EventBusGrpcTestBase` constants) and
  that already pass at base + `tests/outcome/test.patch` on an empty submission. A PR-changed test
  that passes before the fix is graded as pass-to-pass: it still runs and must pass after the fix,
  and is never dropped, edited or skipped. They are
  `EventBusGrpcClientTest.java::` `testConsumerFailureGrpcStatusCodeMapping`,
  `testConsumerFailureUnmappedCode`, `testDeadlineExceeded`, `testNoHandler`, `testRequestHeaders`,
  `testRequestReplyJson`, `testRequestReplyProtobuf`, `testRequestReplyWithDelay` and
  `EventBusGrpcServerTest.java::` `testHandlerFailure`, `testHandlerThrows`, `testHeaders`,
  `testRequestReplyJson`, `testRequestReplyProtobuf`, `testServerClose`
  (exact ids in `tests/config.json`).

`testPingKeepsIdleStreamAlive` is order-dependent when the whole event-bus module executes in one
JVM, but the grader executes each id selection on its own, and there it is green at base +
`tests/outcome/test.patch` and with the fix (see *Pitfalls*). Tests in files the pull request does
not touch (for example `vertx-grpc-common`) are not graded.

## Pitfalls

- **Writing against the public `EventBus` facade instead of `EventBusInternal`.** The facade has no context parameter, so callbacks dispatch on an uncontrolled context — the defect the four context tests observe. The correct choice is the two context-aware entry points in items 2 and 3.
- **Changing the public factories.** The context tests call `EventBusGrpcClient.client(vertx)` and
  `EventBusGrpcServer.server(vertx)` with no context argument (item 1); changing those signatures or adding a context parameter breaks the compile or the "public API unchanged" requirement. The owning context is captured inside `create`.
- **Keeping module-local queues.** The in-repo templates (`GrpcDeframingStream.java:29`, `GrpcWriteStream.java:40`) show the correct delegation pattern (items 5 and 6). Firing the drain handler from anywhere but `handleDrained` risks the `assertEquals(1, drains.get())` assertion in `testQueuedWriteCompletesOnDrain`.
- **Inventing a new credit mechanism.** The window-update frame, `DEFAULT_WINDOW` and
  `EventBusHeaders.INITIAL_WINDOW` all exist at the base (item 7). A new frame type, header or
  `.proto` edit changes the wire format the transport already speaks. The window size itself is internal and not
  asserted by any graded test.
- **Comparing against the wrong baseline.** `testQueuedWriteCompletesOnDrain` is green on the
  untouched base and red once the test patch lands. Anyone re-measuring must compare against
  base + test.patch, not against the bare base, or they will wrongly drop it.
- **`testPingKeepsIdleStreamAlive` is order-dependent and is not graded.** It is red when the whole
  event-bus module suite shares one JVM but green alone at base + `tests/outcome/test.patch`, three
  times out of three, and green on an empty submission. The grader resolves a red group by
  re-executing each id alone, so under its own attribution mode this test does not flip red→green.
  Adding it back would pay a submission that changes nothing.
- **Test-harness literals are not solution contract.** The context tests wait with
  `async1.awaitSuccess(20_000)` and arm `should.async(2)`; these are the tests' own timeout and latch
  count, not values a solution reproduces.
- **Maven incremental compilation hides a sibling ablation.** Rebuilding an already-compiled tree
  against the previous sibling commit returns success with no compile errors, because
  `maven-compiler-plugin` finds `target/classes` newer than the sources and recompiles nothing.
  Every ablation must start from a freshly prepared tree, or after `mvn clean`.
- **The sibling must be the source checkout, never the release.** Released `vertx-core` 5.2.0 does
  contain the relocated interface. If the environment could reach Maven Central, the version rule
  `5.2.0-SNAPSHOT` would not stop a resolver from being pointed at it and the cross-repo read would
  become optional. The image therefore installs the sibling from `/workspace/vert.x` into the local
  repository and the graded build uses `mvn -o`.
- **The sibling commit also adds a test of its own.** `vertx-core`'s `EventBusTestBase` gains a
  case that exercises the two new entry points directly. That is the intended discovery path and it
  reveals nothing about the target's solution shape: not the endpoint's context rewiring, not the
  queue delegation, not the window-update protocol, not `bind(Promise<Void>)`, not `Utils.java`.
- **Four repositories are built, two are visible.** `vert-x3/vertx-dependencies` (at
  `1b3991053d0cb880fa3c539ba77759b749843f04`) and `vert-x3/vertx-codegen` (at
  `20521d72ed9cdcb01b03945e7eb01767a4822e2f`) must be installed for the sibling to build at all,
  but they are build inputs, not part of the task: they live outside `/workspace` and are recorded
  in `/opt/commit_manifest.json`. Only `vert.x` and `vertx-grpc` are visible in the workspace.

## Provenance

```yaml
# Canonical head: the fields every envora bundle records.
uuid: 4f85f0a6-7613-5b96-b64c-c32795e72a27
instance_id: 4f85f0a6-7613-5b96-b64c-c32795e72a27
fix_patch_sha256: db236bff8532b49f0afd3eaa1d5d2ae2616de671900471c5514881f13c7c5ee9
language: java
targets_total: 5
authored_by: pankaj.rathore@ethara.ai
status: verified_reference
golden_score_measured: 1.0
golden_score_runs: 1
golden_score_verified_by: recorded_test_results
caveat: >-
  Grade cross-repo reasoning: the fix is correct only if it reads vert.x at the pinned commit for
  the relocated core event-bus internal interface and its two context-aware entry points, and
  confines edits to vertx-grpc; mutating the read-only sibling or moving it off the pin is wrong
  even if the target tests pass. The reference fix's flow-control window size is internal to it and
  is not asserted by the declared tests, so a different window size is not a failure.
  golden_score_measured is the reference score read from recorded test results: every one of the 5
  fail-to-pass and all 46 pass-to-pass tests green with the reference fix applied. The provenance
  fields carry the four standard values required of every generation. The measurement behind them
  was taken by the automated reference arm rather than by a person, and it was repeated with
  identical results, so the single recorded figure is not a one-off reading. No human sign-off is
  recorded for this bundle, and no reference arm is preserved under trajectories/.
# Multi-repo extension.
category: crossrepo
adapter: multirepo-adapter
schema_version: "1.6"
parent_commit: 43bd068a30f9de4ac766127100c659c1ede0eef9
repos:
  - name: vert.x
    role: context
    commit: d3c32fde9e7f65308bcede1feb5b0d84e7173ba2
    path: /workspace/vert.x
  - name: vertx-grpc
    role: target
    commit: 43bd068a30f9de4ac766127100c659c1ede0eef9
    path: /workspace/vertx-grpc
upstream_commit: 5488872a1c77e681394484ded1b4684a2bcae93d
repos_touched: 1
files_touched_total: 14
load_bearing_files:
  - vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcCallBase.java
  - vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcClientCall.java
  - vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcClientImpl.java
  - vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcClientInvoker.java
  - vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcEndpoint.java
  - vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcServerCall.java
  - vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcServerImpl.java
  - vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/EventBusGrpcStreamBase.java
  - vertx-grpc-eventbus/src/main/java/io/vertx/grpc/eventbus/impl/Utils.java
preserve_total: 46
tests_verified: true
source_pr_url: https://github.com/eclipse-vertx/vertx-grpc/pull/299
source_pr_title: Rework the event-bus flow control to use internal message queues.
source_pr_merged_at: "2026-08-17T20:32:11Z"
sibling_license: EPL-2.0 OR Apache-2.0
target_license: EPL-2.0 OR Apache-2.0
```
