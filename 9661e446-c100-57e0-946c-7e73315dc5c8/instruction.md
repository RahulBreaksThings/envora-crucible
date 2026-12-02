# Forward unknown Modbus function codes through the proxy

## Description

evcc's Modbus proxy sits between a client and a device and implements the ordinary Modbus requests:
reading and writing coils, discrete inputs, holding and input registers. Anything else it answers with
an "illegal function" exception, because the proxy server it is built on only ever asked it about the
function codes it knows. Several inverters need more than that — Huawei's optimizer data arrives under a
vendor-specific function code, for instance — so a client that speaks to the device through the proxy
cannot reach those registers at all, even though the proxy holds the only connection to the device.

The proxy server library in the read-only reference repository next to this checkout has grown an
optional way to hand a request the server itself does not implement to its host, at a revision this
module does not yet require. Use it: let the proxy pass such a request on to the device and return the
device's answer.

## Expected Behavior

- The module's requirement on `github.com/andig/mbserver` in `go.mod` moves to the revision checked out
  in the workspace (a requirement change, not a `replace` directive), with `go.sum` in step. The
  workspace is offline; Go resolves that revision from its local module cache.
- The proxy accepts a request whose function code it does not implement itself and forwards it to the
  device, returning the device's response data unchanged to the client.
- The forwarding goes through a new `SendRaw()` method of the Modbus connection helper in
  `util/modbus`, which sends one request with the given function code and data and returns the
  device's response data.
- Forwarding is a write path, because an unknown function code may change the device: it happens only
  when the proxy is not read-only. Under either read-only setting the proxy answers "illegal function"
  and records the refusal in its trace log, as its other denied writes do.
- Only a Modbus TCP connection to the device can carry such a request; RTU framing would require
  knowing the response length of every function code. For any other connection the proxy answers
  "illegal function" as well, and `SendRaw()` reports that case as its own error so the proxy can tell
  it apart from a device error.
- A forwarded request is sent once. The retry that the proxy's ordinary reads use must not apply to it,
  because resending a write is not safe.
- When the device answers with a Modbus exception, the client receives that exception code unchanged,
  including vendor-specific codes such as Huawei's 0x80, and the connection to the device stays open
  and usable for the next request. With the updated `mbserver`, a device exception for one of the
  standard function codes the proxy implements also reaches the client unchanged; until now it became
  a server device failure.
- A response that is neither the answer to the request's own function code nor a well-formed exception
  for it is an error, not data handed back to the client.
- Request data larger than a single Modbus PDU can carry is refused before anything is sent — the
  device must see no request at all — and the error says what the limit is.
- The sample configuration gains a comment next to the proxy's existing read-only option saying that
  function codes the proxy does not implement may write and are only forwarded when it is not
  read-only, for Modbus TCP devices.
- Nothing else about the proxy, the connection helper or the rest of evcc changes.

The optional handler the proxy server offers, and the request type it passes in, are defined in the
read-only reference repository `andig/mbserver` at its pinned, unreleased commit; this module's `go.mod`
still names an older revision. Read it before you change evcc, to build against the exact definitions
it depends on.

Keep every Go file you change `gofmt`-formatted, the packages you change building, and `go vet`
reporting nothing new for them. Run the tests of the packages you change before you finish. The
repository's root package embeds web assets that this checkout does not carry, so it cannot be built
from source here; build the packages you change instead.

The repository is at `evcc`, checked out at commit
`6ba94d3e378ab401a4322a054810d148f27ce6a9`.

---

## Workspace

The following repositories are pre-installed in your workspace and available for import:

| Repository | Path |
|---|---|
| `evcc-io/evcc` | `evcc` |
| `andig/mbserver` | `mbserver` |

Consult `mbserver` to determine the exact definitions the target expects. Do not modify anything under that checkout, and do not edit tests or fixtures.
