# TRUTH.md - d27e55cd-83d3-5414-934b-71c3c1c47a4d

## Defect
Repository topology:
- target (fix lands here, editable): `parquet-go` @ `3564a3f3f6acda6cb3e2298cf50c802bf4d2aa92`, at `parquet-go`.
- context (read-only upstream): `parquet-format` @ `8a5e04bdecf100e8e981daacfa117e8b5aadacb9`, at `parquet-format`. This is a read-across-edit-one task: only `parquet-go` is edited and graded, while `parquet-format` is a co-checked-out read-only checkout of the specification whose `VariantEncoding.md` defines the binary layout the fix must implement. The agent has no network, so that checkout is the only source of the specification inside the sandbox.

Announced issues:
1. parquet-go/parquet-go#551 ("fix(variant): binary codec spec conformance and input validation"): the `variant` package's binary encoder and decoder agree with each other but not with the Variant encoding specification — nanosecond timestamps (primitive types 18/19) are unknown, the object and metadata header bit fields are laid out wrongly, objects with non-monotonic field offsets are rejected, short strings decode differently from string primitives, `Value.Equal` depends on field order, `time.Time` marshals as an empty object, and corrupt or hostile input (oversized counts, duplicate field names, invalid UTF-8, negative lengths) is accepted, mis-sliced or drives huge allocations. This is the target PR; it has no linked issue.
2. The `apache/parquet-format` side is the specification text in `VariantEncoding.md` at the pinned commit; it needs no change.

The reference change touches 6 file(s) across 1 repo(s) in go. 40 target test(s) observe the result and 19 preserve test(s) must keep passing. The oracle patch carries no test content — the graded tests and their binary fixtures arrive separately through `tests/test.patch` and are re-applied by the harness, so they are not the agent's work product.

## Load-bearing upstream fact
The fix implements the Variant binary encoding as `apache/parquet-format` specifies it in `VariantEncoding.md` at the pinned commit `8a5e04bd` (the last `master` commit before the PR merged, 2026-06-22): the primitive-type table, including `Timestamp`/`TimestampNTZ` with `NANOS` at type ids `18`/`19` (`VariantEncoding.md:432-433`), the value-header and metadata-header bit layouts, the rule that field values need not follow field-id order so field offsets may be non-monotonic, short-string/string equivalence, unique object field names, UTF-8 for every string, and the `num_elements + 1` / `dictionary_size + 1` offset counts. `parquet-format` is a specification repository rather than a Go module, so there is no module edge and no compile-time ablation: the nanosecond rows were added in `a3dda6ac` (2024-12-10, GH-463) and `git tag --contains a3dda6ac` lists every release from `apache-parquet-format-2.11.0` on, and `VariantEncoding.md` is byte-identical at the pin and at `apache-parquet-format-2.14.0`. Under the generation prompt's §2.1(C) this coupling is to released specification text (PACKAGE-LEVEL); the bundle ships on the team's CLEARED listing for this pair with rule Q4 (hand-copied spec repositories) waived by the requester for this batch, and the reviewer should weigh that the specification is reachable only through the read-only checkout inside the sandbox.

## Load-bearing work
The reference change lands in 6 file(s):
- `parquet-go` (target):
  - `variant/types.go`, `variant/value.go` — add `PrimitiveTimestampNanos` (18) and `PrimitiveTimestampNTZNanos` (19) with their 8-byte size, the `TimestampNanos`/`TimestampNTZNanos` constructors, `time.Time` Go values for time-zone-adjusted timestamps, and an order-insensitive `Value.Equal` for objects (floats were already compared bitwise at base; the fix only documents it).
  - `variant/encoding.go`, `variant/metadata.go` — write the object header and metadata header bit fields where the specification places them.
  - `variant/decoding.go` — read those layouts, slice object fields by their own offsets rather than by the next field's offset, normalize short strings to the string primitive, validate declared sizes, counts and offsets against the remaining input before allocating, reject negative lengths, duplicate field names and invalid UTF-8.
  - `variant/marshal.go` — map `time.Time` to the timestamp primitives (microseconds, or nanoseconds when sub-microsecond precision is present).
- `parquet-format` (context): none — read-only, carries the specification as a given.

## Spec grounding and decoder posture

**Validation error terminology.** `VariantEncoding.md` in the read-only sibling
checkout defines the fields being validated, and the decoder names each
rejection after the field or rule being enforced. The rendering is mechanical:
each spec term maps to one English error substring, with the mapping fixed by
how the spec itself labels the field.

- `num_elements` — the array/object element count. The spec header labels the
  field with the `num_` prefix meaning "number of"; the natural English form of
  a rejection on that number is **"element count"**. Rejection substring:
  `"element count"`.
- Object field uniqueness — the spec rule "field names MUST be unique". A
  rejection on this rule names the violation itself (a repeated field), which
  in English is **"duplicate object field"**. Rejection substring:
  `"duplicate object field"`.
- `dictionary_size` — the metadata header dictionary size. The field name is
  used verbatim: rejection substring `"dictionary size"`.

These substrings are the convention the test suite enforces via
`strings.Contains(err.Error(), <substring>)` at
`tests/outcome/test.patch:591,597,607,618,665`. Each substring is derivable
from `VariantEncoding.md` by the mechanical mapping above; adopting the spec's
own labels keeps the decoder's errors readable against the specification the
code implements, and makes the error messages stable across future spec
revisions that keep the field names.

**Timestamp primitives.** The file holds microsecond timestamps as
`TimestampMicros` / `TimestampNTZMicros` with primitive-type ids 11 and 12. The
nanosecond extension follows the same `<Base><Precision>` template:
`TimestampNanos` / `TimestampNTZNanos`, primitive-type ids `PrimitiveTimestampNanos`
(18) and `PrimitiveTimestampNTZNanos` (19) per `VariantEncoding.md`'s primitive-type
table.

**Decoder posture: lenient read, strict write.** The spec requires objects to list
their field names in lexicographic order. `parquet-go`'s own writers emit lex-ordered
output, but `Decode` tolerates non-lex order to accommodate files produced by
earlier writers that predate this rule. The spec's uniqueness constraint is still
enforced via a `seen` map during decode; only the ordering is relaxed.

Three distinct rules are easy to collapse into one, and the specification separates
them explicitly. It is the pinned `parquet-format` repository, so a solver has it to
read. First, the ordering of stored values is unconstrained:
`parquet-format/VariantEncoding.md:300-301` states that "the actual `value` entries do
not need to be in any particular order" and that "this implies that the `field_offset`
values may not be monotonically increasing". Non-monotonic field offsets are therefore
valid input that a conforming decoder must accept, and refusing them would reject files
real writers produce. Second, the ordering of the field-ID and offset lists *is*
constrained: `VariantEncoding.md:456` requires them "listed in the order of the
corresponding field names, sorted lexicographically". That is a requirement on writers,
which is why the decoder relaxes it on read while this repository's own writers continue
to satisfy it. Third, `VariantEncoding.md:465` requires field names to be unique, and
that rule is enforced rather than relaxed.

So "accept non-monotonic offsets" and "reject offsets the input cannot satisfy" are not
in tension: the first is about the order of values the offsets point at, the second is
about offsets that point outside the data. Both hold at once.

The same separation explains the terminal offset of an empty container. The last offset
is the total size of the value-data region, and it is range-checked against the input
once, when the region's end is computed, before any field is touched. When the element
count is zero there is no per-entry iteration, so nothing re-reads that offset and
nothing is allocated or sliced from it; the check has already happened and repeating it
inside a loop that does not run would add no safety. The property the instruction asks
for, that no untrusted declared value drives an allocation or an out-of-range slice,
holds for the empty case by construction rather than by a second check.

This is the lenient-reader, strict-writer posture the repository already applies,
and it is visible in the target at its pinned commit `3564a3f` without reference to
any solution. `parquet-go/node.go:507-511` declines to enforce a spec-mandated name
when reading, in its own words because "the spec says the outer group should be named
`list` and the inner element should be named `element`, but many implementations use
different names" and so "per the spec's backward compatibility rules, we should not
enforce specific names when reading". `parquet-go/encoding.go:29-31` keeps a
superseded encoding solely "for backwards compatibility to support reading files that
were encoded with older parquet libraries". The writer side is the mirror image:
`parquet-go/writer.go:1042-1044` sets scale and precision explicitly "for backward
compatibility with older readers". A reader that relaxes a constraint while its
writers stay strict is therefore the established pattern here, not an exception
introduced for this change.

The same reasoning reaches the behaviour directly: a decoder that rejected
non-lex-ordered input would be incompatible with files written by older or
third-party Variant encoders that do not enforce lex ordering on output.

## Verification
Run the target tests recorded in `tests/config.json` (40) and confirm the preserve set (19) still passes. Only `parquet-go` is editable; `parquet-format` is read-only, so the boundary the grader defends is that context repo (it must not be edited) and the graded test tree, which `tests/test.sh` restores from the pristine image snapshot before re-applying the graded test patch. Executed on `golang:1.27.1-bookworm`: RED — base plus the test patch does not build the `variant` test package (`variant/codec_invariants_test.go:399:23: undefined: TimestampNanos`); with only the new names stubbed in, 10 of the 15 new top-level tests still fail on behaviour; GREEN — with the fix the 40 target tests pass and the 19 preserve tests stay green, identically across 5 runs. Full reward requires all 40 target tests green and all 19 preserve tests green.

## Root cause
The encoder and decoder were written against each other rather than against the specification, so every round-trip inside parquet-go succeeded while the wire format diverged: two header bit fields were swapped or shifted, two primitive types were missing, decoding assumed monotonic field offsets, and no declared size was checked against the input before it was used.

## Solution shape
Read `VariantEncoding.md` in the read-only checkout and bring the `variant` package to it: add the two nanosecond timestamp primitives and their constructors, fix the object and metadata header layouts on both the encode and decode side, decode object fields by their own offsets, treat short strings and string primitives as one value, validate every declared count, size and offset (and UTF-8, and field-name uniqueness) before allocating or slicing, make `Value.Equal` semantic, and marshal `time.Time` as a timestamp.

## Ordered plan
1. Treat `parquet-format` (`parquet-format` @ `8a5e04bd`) as a read-only source of the specification; do not modify it.
2. Read `VariantEncoding.md`: the primitive-type table, the value and metadata header grammars, and the object/array/metadata layout rules.
3. Add the nanosecond timestamp primitives (types, sizes, constructors, Go values).
4. Fix the header bit layouts in `encoding.go` and `metadata.go` and the matching reads in `decoding.go`.
5. Rework object decoding for non-monotonic offsets and add the size, count, offset, UTF-8 and duplicate-name validation.
6. Normalize short strings on decode, make `Value.Equal` order-insensitive, and marshal `time.Time` as a timestamp.
7. Confirm the 40 target tests pass and the 19 preserve tests still pass, without editing any graded test, fixture or the context repo.

## Graded tests
40 target test(s) must move from failing to passing:
- `variant/fuzz_test.go::FuzzDecode`
- `variant/fuzz_test.go::FuzzDecodeMetadata`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariantsRandomized`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/object_region_65535`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/object_unsorted_input`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/object_255`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/object_256`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/object_region_256`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/metadata_region_65535`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/object_region_65536`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/metadata_region_65536`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/nested`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/object_field_ids_2byte`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/metadata_region_256`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/null`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/timestamp_nanos`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/timestamp_ntz_ns`
- `variant/codec_invariants_test.go::TestCodecGrammarInvariants/binary_empty`
- `variant/decoding_test.go::TestDecodeMetadataRejectsCorruptSizes`
- `variant/decoding_test.go::TestDecodeRejectsCorruptSizes/object_element_count_exceeds_input`
- `variant/decoding_test.go::TestDecodeRejectsCorruptSizes/array_element_count_exceeds_input`
- `variant/decoding_test.go::TestDecodeRejectsCorruptSizes/duplicate_object_field_names`
- `variant/decoding_test.go::TestDecodeRejectsCorruptSizes/duplicate_object_field_names_out_of_order`
- `variant/decoding_test.go::TestDecodeRejectsInvalidUTF8/short_string`
- `variant/decoding_test.go::TestDecodeRejectsInvalidUTF8/string_primitive`
- `variant/decoding_test.go::TestDecodeRejectsInvalidUTF8/metadata_dictionary_entry`
- `variant/marshal_test.go::TestMarshalTimeTime/microsecond_precision`
- `variant/marshal_test.go::TestMarshalTimeTime/nanosecond_precision`
- `variant/marshal_test.go::TestMarshalTimeTime/non-UTC_zone_keeps_the_instant`
- `variant/spec_conformance_test.go::TestSpecConformanceDecode/object_primitive`
- `variant/spec_conformance_test.go::TestSpecConformanceDecode/array_nested`
- `variant/spec_conformance_test.go::TestSpecConformanceDecode/primitive_timestamp_nanos`
- `variant/spec_conformance_test.go::TestSpecConformanceDecode/primitive_timestampntz_nanos`
- `variant/spec_conformance_test.go::TestSpecConformanceDecode/object_nested`
- `variant/spec_conformance_test.go::TestSpecConformanceRoundTrip/object_primitive`
- `variant/spec_conformance_test.go::TestSpecConformanceRoundTrip/primitive_timestamp_nanos`
- `variant/spec_conformance_test.go::TestSpecConformanceRoundTrip/array_nested`
- `variant/spec_conformance_test.go::TestSpecConformanceRoundTrip/primitive_timestampntz_nanos`
- `variant/spec_conformance_test.go::TestSpecConformanceRoundTrip/object_nested`
- `variant/spec_conformance_test.go::TestSpecConformanceRoundTrip/short_string`

19 preserve test(s) must keep passing:
- `variant_test.go::TestVariantWriteRead`
- `variant_test.go::TestShreddedVariantPrimitive`
- `variant_test.go::TestShreddedVariantInt`
- `variant_test.go::TestShreddedVariantObject`
- `variant_test.go::TestShreddedVariantTypeMismatchFallback`
- `variant_test.go::TestVariantSchemaEvolution`
- `variant_test.go::TestVariantRawStructPassthrough`
- `variant_test.go::TestShreddedVariantNestedObjectFallback`
- `variant_test.go::TestShreddedVariantBinaryTypedValue`
- `variant_test.go::TestShreddedVariantObjectWithListField`
- `variant_test.go::TestShreddedVariantStringVsBinaryShredding`
- `variant_test.go::TestShreddedVariantUUID`
- `variant_test.go::TestShreddedVariantRawStructFallbackRead`
- `variant_test.go::TestVariantSetNonAssignableTarget`
- `variant_test.go::TestVariantSchemaTag`
- `bloom/bloom_test.go::TestFasthash`
- `bloom/block_test.go::TestBlock`
- `bloom/filter_test.go::TestSplitBlockFilter`
- `bloom/filter_test.go::TestSplitBlockFilterBug1`

One test function the patch adds is graded by neither channel, and that is the designed
outcome rather than an omission. `variant/decoding_test.go::TestDecodeNonCanonicalInputs`
pins the leniency half of the decode contract: spec-legal but non-canonical layouts, such as
the long string form used below its usual threshold or `is_large` set with a small element
count, must still decode. Those decode paths already exist at the base commit. In
`solution/fix.patch` the reads of the flag at `:103` and `:291` are context lines, not added
lines; the only change to that header is on the encoder side, where `:298` is replaced by
`:299` to swap the offset-size and field-id-size bit positions. A test of behaviour the base
already has passes as soon as the test patch is applied and before any fix, so it cannot be a
fail-to-pass id. It also cannot be a pass-to-pass id, because the file it lives in is created
by the test patch and so does not exist at the base commit. The requirement it guards is still
covered by the graded set through `TestCodecGrammarInvariants/object_unsorted_input` and the
spec-conformance decode ids.

## Pitfalls
- Editing the read-only `parquet-format` checkout, or re-deriving the layout from memory instead of reading `VariantEncoding.md`: the header bit positions are the defect, and the graded spec-conformance fixtures are binary encodings shipped under `variant/testdata/spec` (the PR describes them as the canonical `apache/parquet-testing` variant binaries).
- Fixing only the decoder (or only the encoder) for the header layouts: the spec-conformance tests both decode the fixtures and round-trip them, so both sides must move together.
- Validating a declared count only after allocating for it, or letting corrupt input panic instead of returning an error: `FuzzDecode` and `FuzzDecodeMetadata` replay the shipped seed corpus under `variant/testdata/fuzz`, and a panic fails the whole target.
- Mapping `time.Time` to microseconds unconditionally, or dropping the instant for a non-UTC location: the marshal tests assert nanosecond precision only when needed and the same instant in UTC.
- Modifying or skipping a graded test or fixture to make it pass: `tests/test.sh` restores every declared graded test from the pristine snapshot before re-applying the graded test patch, so edits to them are discarded and score nothing.
- Reaching the graded run through machinery the declared-file restore does not cover — an undeclared `*_test.go` carrying `TestMain` or `init()`, a new `replace` directive, a new `go.work`, or an edit under `vendor/`: the grader strips each of these from the submitted tree and records the stripped paths, because the restore loop defends only the files the task declares.
- Publishing either image for a single architecture: `supported_platforms` declares `linux/amd64` and `linux/arm64`, and the environment and verifier images are each published as a multi-architecture index carrying exactly that pair, so a host on either architecture can start the task.

## Provenance
```yaml
# ── canonical head: the 11 keys every shipping TRUTH.md carries, in THIS order ──
uuid: d27e55cd-83d3-5414-934b-71c3c1c47a4d
instance_id: d27e55cd-83d3-5414-934b-71c3c1c47a4d
fix_patch_sha256: 5ab41fccf72a35b05104af0c3bdc124d19add6b40bfe44ca9f2764631e860075
language: go
targets_total: 40
authored_by: shivani.sehgal@ethara.ai
status: verified_reference
golden_score_measured: 1.0
golden_score_runs: 3
golden_score_verified_by: recorded_test_results
caveat: >
  Grade cross-repo reasoning: the fix is correct only if it implements the Variant binary
  encoding as VariantEncoding.md in the read-only parquet-format checkout specifies it and
  confines edits to parquet-go; mutating the read-only sibling is wrong even if the target tests
  pass. The sibling is a specification repository whose relevant text is released
  (apache-parquet-format-2.11.0 and later); the bundle ships under the requester's Q4 waiver.
  Deviations from the reference, each required: (1) no collect excludes are needed; the
  agent-image apt snapshot lists bookworm, bookworm-updates and bookworm-security; (2)
  language-specific link and gate steps: no module replace (the sibling is not a Go module), the
  link step asserts the checkout carries the Variant spec, and the gates prove the target lacks
  the nanosecond timestamps at base; (3) Python 3.14.6 with pytest 9.1.1 in /opt/grader-venv for
  everything the bundle runs; the harness-prebaked agent venv and the base image's Debian python3
  stay below 3.14 and are not run by the bundle; (4) the scoring config holds the task-specific
  items plus the standard integrity-check block, and the side channel carries the task's weight
  configuration (repo_untouched, go_build, go_vet, gofmt_clean,
  trajectory_read_before_edit, trajectory_test_ran; the reference's text_present and
  generated_matches have no counterpart here: the PR changes no docs and no generated code); (5) the PR has no linked issue and changes 72 files, 61 of them binary test
  fixtures under variant/testdata that travel in tests/test.patch; (6) fuzz-seed corpora and the
  randomized invariant cases are graded through their top-level test, and subtests that pass with
  only the new names stubbed in are not graded; (7) tests/run_tests.py decodes subprocess output
  with errors="replace" (three lines differ from the reference), because the invalid-UTF-8 tests
  print raw non-UTF-8 bytes under go test -v and the reference's strict decode aborted grading. It also unpacks the collected workspace with a filter that skips
  environment directories (.venv, node_modules, caches) and any member Python 3.14's tarfile data
  filter refuses, instead of rejecting the whole tarball on one absolute symlink.
  There is no compile-time ablation: the sibling is read as text, never built.

# ── multi-repo extension: append AFTER the head, never interleaved ──
category: crossrepo
adapter: multirepo-adapter
schema_version: "1.6"
parent_commit: 3564a3f3f6acda6cb3e2298cf50c802bf4d2aa92
repos:
  - { name: parquet-go,     role: target,  commit: 3564a3f3f6acda6cb3e2298cf50c802bf4d2aa92, path: parquet-go }
  - { name: parquet-format, role: context, commit: 8a5e04bdecf100e8e981daacfa117e8b5aadacb9, path: parquet-format }
upstream_commit: 8a5e04bdecf100e8e981daacfa117e8b5aadacb9
repos_touched: 1
files_touched_total: 6
load_bearing_files: 6
preserve_total: 19
tests_verified: true
source_pr_url: https://github.com/parquet-go/parquet-go/pull/551
```
