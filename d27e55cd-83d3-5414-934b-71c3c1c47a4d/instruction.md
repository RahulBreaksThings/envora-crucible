# Make the variant binary codec conform to the Variant encoding spec

## Description

parquet-go's `variant` package encodes and decodes Parquet Variant values in their
binary form (a metadata dictionary plus a value buffer). Its encoder and decoder agree
with each other, so values round-trip inside parquet-go, but the codec does not follow
the Variant binary encoding as specified: values written by other engines fail to decode
or decode wrongly, values parquet-go writes are not readable elsewhere once they grow
past small sizes, some primitive types the spec defines are not supported at all, and
malformed or hostile input is accepted, mis-sliced, or allowed to drive huge
allocations instead of being rejected.

Bring the `variant` package's binary codec, and the Go values it produces, in line with
the Variant encoding specification.

## Expected Behavior

- Every primitive type the specification defines decodes and encodes, including the
  nanosecond-precision timestamps with and without time zone. Expose them like the
  existing microsecond timestamps: constructors `TimestampNanos(int64) Value` and
  `TimestampNTZNanos(int64) Value`, and `PrimitiveType` constants
  `PrimitiveTimestampNanos` and `PrimitiveTimestampNTZNanos`.
- Value and metadata headers use the bit layouts the specification gives, so objects
  with large field data and dictionaries with large string data are readable by any
  conforming reader, and conforming encodings from other writers decode.
- Every encoding the specification permits for a value is accepted on decode, and two
  encodings the specification defines as semantically identical decode to the same
  value.
- Declared sizes, counts and offsets that the input cannot satisfy, invalid UTF-8 in any
  string or dictionary entry, and objects that the specification forbids are rejected
  with an error, never with a panic or an allocation sized by the untrusted input.
- `Value.Equal` compares values by their meaning under the specification rather than by
  incidental encoding order.
- Marshaling a Go `time.Time` produces a timestamp value that keeps its instant (rather
  than an empty object), using nanosecond precision only when the value needs it, and a
  decoded time-zone-adjusted timestamp's Go value is a `time.Time`.
- Existing behaviour of the root `parquet` package's variant columns (writing, reading,
  shredding and schema handling) is unchanged.

The Variant binary encoding is defined by the read-only `apache/parquet-format` checkout
(`VariantEncoding.md`) at its pinned commit; read it before you change the `variant`
package, to build against the exact layouts and rules the codec must follow.

Keep every Go file you change `gofmt`-formatted, the whole module building and `go vet`
clean for the packages you change, and run the tests of the packages you change before
you finish.

The repository is at `parquet-go`, checked out at commit
`3564a3f3f6acda6cb3e2298cf50c802bf4d2aa92`.

---

## Workspace

The following repositories are pre-installed in your workspace and available for import:

| Repository | Path |
|---|---|
| `parquet-go/parquet-go` | `parquet-go` |
| `apache/parquet-format` | `parquet-format` |

Consult `parquet-format` to determine the exact definitions the target expects. Do not modify anything under that checkout, and do not edit tests or fixtures.
