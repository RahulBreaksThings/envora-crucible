# TRUTH.md - 7fb8c71f-7307-5af5-b22b-ad16c377d5dc

## Defect
Repository topology:
- target (fix lands here, editable): `vuls2` @ `aa9e76f6361160277e57cbadb0aaea1cffdcb657`, at `vuls2`.
- context (read-only upstream): `vuls-data-update` @ `36c62680c94a5bd8f70146f58b6bf4649b063ce1`, at `vuls-data-update`. This is a source-level read-across-edit-one task: only `vuls2` is edited and graded, while `vuls-data-update` (the vulnerability-data extractor whose types vuls2 stores and detects with) is a co-checked-out read-only checkout of the unreleased commit the change targets (`v0.0.0-20260401073927-36c62680c94a`). The target is not `replace`d onto the checkout; it keeps its old requirement `github.com/MaineK00n/vuls-data-update v0.0.0-20260303093643-b8a08531c5a9` and must move the pin through the offline module cache, where the new commit is pre-warmed.

Announced issues:
1. MaineK00n/vuls2#343 ("feat(detect): support KBCriterion"): vuls2 cannot ingest vuls-data-update's new Microsoft data (CVRF and security bulletins), whose detection conditions use a KB criterion and which ships a Microsoft KB supersedence dataset, and it cannot detect Windows vulnerabilities from a host's applied/unapplied updates. This is the target PR.
2. vuls-data-update #741/#740/#729/#746 (the commits up to `36c6268`): add the Microsoft CVRF and bulletin extractors, the `kbcriterion` criterion kind and the `microsoftkb` dataset, and rename windowskb to microsoftkb. They are the read-only checkout's history and need no change.

The reference change touches 18 file(s) across 1 repo(s) in go (16 Go source file(s) and `go.mod`/`go.sum`). 11 target test(s) observe the result and 189 preserve test(s) must keep passing. The oracle patch carries no test content — the graded tests arrive separately through `tests/outcome/test.patch` and are re-applied by the grader, so they are not part of the solution.

## Load-bearing upstream fact
The KB criterion is `kbcriterion.Criterion{Product, KBID}`, matched through `kbcriterion.Query{UnappliedKBs, ..}` and carried as `criterion.CriterionTypeKB` with an `AcceptQueries.KB` flag (`pkg/extract/types/data/detection/condition/criteria/criterion`), and the supersedence dataset is `microsoftkb.KB` (`pkg/extract/types/microsoftkb`, with `SupersededBy` and per-update `SupersededBy` links), stored under `microsoftkb/` next to each datasource's `data/`. They were added by vuls-data-update commit `6a9ad1f4` (2026-04-01) and finalised by `36c6268` (2026-04-01T07:39:27Z), two days before the vuls2 merge (`76e4aac2`, 2026-04-03T06:19:47Z). vuls2's base pin `v0.0.0-20260303093643-b8a08531c5a9` (vuls-data-update `b8a08531`, 2026-03-03) has neither the KB criterion nor the `microsoft` ecosystem, and vuls-data-update has no tagged release at all, so the sibling was unreleased at the merge (Q2 holds). Ablation: with fix.patch applied but go.mod/go.sum left at the base pin, vuls2 does not build (`pkg/db/session/session.go:21:2: cannot find module providing package github.com/MaineK00n/vuls-data-update/pkg/extract/types/microsoftkb`, `pkg/detect/ospkg/microsoft/microsoft.go:14:2: .. criterion/kbcriterion`); at the moved pin it builds and all target tests pass.

## Load-bearing work
The reference change lands in 18 file(s):
- `vuls2` (target):
  - `pkg/scan/types/scan.go` — the scan result gains `microsoft_kb` (`applied`, `unapplied`).
  - `pkg/db/session/session.go`, `pkg/db/session/types/types.go`, `pkg/db/session/internal/boltdb/boltdb.go` (and not-implemented stubs in `rdb`/`redis`) — the storage interface and the boltdb backend store the Microsoft KB dataset at population time and serve it by KB id, with a not-found error.
  - `pkg/db/session/internal/util/util.go`, `pkg/detect/util/detect.go` — criteria walking and index replacement accept KB criteria.
  - `pkg/detect/ospkg/ospkg.go` with the new `pkg/detect/ospkg/microsoft/microsoft.go` and `pkg/detect/ospkg/base/base.go` — OS-package detection routes the `microsoft` ecosystem to a Microsoft path that computes the missing updates (unapplied plus superseding updates not applied, following the supersedence chains), queries KB and version criteria, and maps scan package names (Microsoft Edge, Visual Studio Code, Teams) to the advisories' product names; the previous OS-package path moves unchanged into `base`.
  - `pkg/detect/detect.go`, `pkg/detect/cpe/cpe.go`, `pkg/scan/scan.go`, `pkg/db/search/search.go`, `pkg/cmd/db/search/search.go` — detection runs the OS-package path for every scan result, CPE detection returns early without CPEs, the vuls0 scan conversion adds the Windows release as a synthetic package, and `db search` gains a Microsoft KB lookup.
  - `go.mod`, `go.sum` — move `github.com/MaineK00n/vuls-data-update` from `v0.0.0-20260303093643-b8a08531c5a9` to `v0.0.0-20260401073927-36c62680c94a` (pulling in `github.com/MaineK00n/go-microsoft-version`).
- `vuls-data-update` (context): none — read-only, carries the KB criterion and the KB dataset as a given.

## Interface conventions
Every identifier the fix introduces follows a pattern the base tree already uses; each one below was checked against vuls2 at `aa9e76f6` and vuls-data-update at `36c62680`.

- **The scan-result field is `MicrosoftKB MicrosoftKB` with tag `json:"microsoft_kb,omitzero"`, and its type has `Applied`/`Unapplied []string` with tags `applied`/`unapplied` (`omitempty`).** `pkg/scan/types/scan.go` gives every `ScanResult` field a snake_case JSON tag; struct-typed fields use `omitzero` (`Kernel Kernel` `json:"kernel,omitzero"`) and slices use `omitempty` (`OSPackages`, `CPE`). The instruction fixes the JSON key and its two lists, so this is the field and nested type. If a scan result omits the key, the result is the zero value, and detection for that result stays as it was. Any other key or tag form breaks the documented scan-result JSON.
- **The storage method is `GetMicrosoftKB(string) (map[sourceTypes.SourceID]microsoftkbTypes.KB, error)` on `session.Storage`.** The interface in `pkg/db/session/session.go` names every read `Get<Thing>` (`GetMetadata`, `GetRoot`, `GetAdvisory`, `GetVulnerability`, `GetEcosystems`, `GetIndex`, `GetDetection`, `GetDataSources`, `GetDataSource`). Reads of per-source data return a map keyed by `sourceTypes.SourceID` (`GetAdvisory`, `GetVulnerability`, `GetDetection`). The value type is the sibling's `microsoftkb.KB`, so `GetMicrosoftKB` returns `map[SourceID]KB`.
- **A KB that is not stored returns the sentinel `ErrNotFoundMicrosoftKB` (`errors.New("microsoft kb not found")`).** `pkg/db/session/types/types.go` declares one `ErrNotFound<Thing>` sentinel per stored kind (8 at base: Metadata, Root, Advisory, Vulnerability, Ecosystem, Index, Detection, DataSource). The boltdb getters wrap these with `errors.Wrapf(dbTypes.ErrNotFound<Thing>, "%q not found", "<path>")`, and callers test them with `errors.Is`. The new kind gets its own sentinel in the same block, wrapped the same way.
- **boltdb stores KB data through a private `putMicrosoftKB(tx, kb)` and serves it from `(*Connection).GetMicrosoftKB`. The `rdb` and `redis` backends each get a stub that returns `errors.New("not implemented yet")`.** `pkg/db/session/internal/boltdb/boltdb.go` writes each kind through a `put<Thing>(tx *bolt.Tx, ..)` helper (`putMetadata`, `putDetection`, `putAdvisory`, `putVulnerability`, `putRoot`, `putDataSource`). At base, `rdb.go` and `redis.go` each implement all 13 storage methods as `errors.New("not implemented yet")` stubs.
- **The `db search` subcommand is built by `newKBCmd()` and backed by `search.SearchKB(queries, datasources, opts..)`.** `pkg/cmd/db/search/search.go` builds each subcommand with a `new<Thing>Cmd()` constructor (`newRootCmd`, `newAdvisoryCmd`, `newVulnerabilityCmd`, …). `pkg/db/search/search.go` exposes each lookup as `Search<Thing>` (`SearchRoot`, `SearchVulnerability`, `SearchPackage`, …).
- **Detection per OS-package family is a package with `Detect(s session.Storage, ecosystem, sr scanTypes.ScanResult, concurrency int)`: `pkg/detect/ospkg/base` (the existing path, moved unchanged) and `pkg/detect/ospkg/microsoft`. `ospkg.Detect` keeps its public signature and dispatches on the ecosystem.** At base, `pkg/detect` already splits detection kinds into packages that each export `Detect(s session.Storage, sr scanTypes.ScanResult, concurrency int)` (`cpe`, `ospkg`). The new packages keep that shape and add the ecosystem that `ospkg.Detect` already resolves. Graded tests call only the existing `ospkg.Detect`.

  The Microsoft package lives at `pkg/detect/ospkg/microsoft/`. `pkg/detect/ospkg/ospkg.go` is the OS-package family dispatcher at base — a single `Detect(s session.Storage, sr scanTypes.ScanResult, concurrency int)` that resolves the ecosystem from `sr.Family`/`sr.Release` and runs OS-package detection for that ecosystem inline, carrying the full ubuntu/alpine/redhat/… switch in ~434 lines that this fix hoists unchanged into `base/base.go`. Microsoft is an OS-package family: its scan input is the host's installed/missing updates carried on `OSPackages` plus the new `MicrosoftKB` field, so adding it extends ospkg's dispatch. The base-tree sibling `pkg/detect/cpe` is a different detection modality — it fuzzy-matches advisories by CPE string, consumes `ScanResult.CPE`, and resolves no ecosystem — which is why it sits as a peer of `pkg/detect/ospkg/`. The graded `pkg/detect/ospkg/ospkg_test.go::TestDetect` cases call `ospkg.Detect` directly, so the Microsoft implementation reaches them from within the ospkg sub-tree.
- **The sibling's types are used as they are: `criterion.CriterionTypeKB` with `kbcriterion.Criterion`/`kbcriterion.Query`, and `microsoftkb.KB`, read from `microsoftkb/` next to each datasource's `data/`.** These are defined in the read-only checkout at `36c62680`. Copying or redefining them in vuls2 makes them different types, so vuls2 can no longer decode the data vuls-data-update writes.
- **The supersedence walk is the sibling's own, not an invention of the fix.** `vuls-data-update` at `36c62680` already derives supersedence in `pkg/extract/microsoft/bulletin/bulletin.go`: `parseSupersedes(raw string) []string` at `:268` splits the raw supersedence column, the local `kbSupersededBy` map at `:349` carries old KBID to the set of new KBIDs and is filled at `:489-492` then drained at `:523`, `:534`, `:538` and `:542`, and `NormalizeProductName(s string) string` at `pkg/extract/microsoft/util/util.go:31` canonicalises the product string the KB rows are keyed by. The concrete `SupersededBy` struct it feeds is `pkg/extract/types/microsoftkb/supersededby/supersededby.go:6`. Reading that file is what fixes both the direction of the mapping and the normalisation step.
- **The instruction states behaviour and leaves the naming to be derived; the bullets above fix the public surface and the base and sibling trees fix the rest.** No graded test names any of the thirteen introduced identifiers, so the naming is settled by reading rather than by the graded set. The strongest anchor is cross-repo: the sibling declares `NormalizeProductName(s string) string` at `pkg/extract/microsoft/util/util.go:31@36c62680`, the canonicaliser for the product string KB rows are keyed by, so the target's package-name counterpart is `normalizeMicrosoftPackageName` and the rule helper beside it is `normalizeRule`. The sibling supplies the verb families the remaining helpers take: eight `extract<Thing>` functions including `ExtractDotgitTarZst` and `extractApplicationStreams`, giving `extractOSSuffix`, and `filterBranch` with `filterProductTree`, giving `filterMicrosoftKBProduct`. The tree walk is a convention in both repositories at once, `walkDB` and `WalkCriteria` in the target against `walkProductTree` and `walkVulnerabilities` in the sibling, so the new traversal is `walk`. `vcpkgToOSIdx` is named from the two things it maps between, both already named in the file being changed, `vcpkgs` at `pkg/detect/ospkg/ospkg.go:31` and `:39` and the positional `idx` at `:74` in `qs = append(qs, vcpkgs[idx])`. Two names rest on vocabulary rather than a dedicated family and are recorded as such: `computeUnappliedKBs` is verb plus object over the KB vocabulary the sibling establishes, and `microsoftPackageNameRules` is a data table named for its subject, with no `*Rules` precedent in either repository.

## Verification
Run the target tests recorded in `tests/config.json` (11) and confirm the preserve set (189) still passes. Only `vuls2` is editable; `vuls-data-update` is read-only, so the boundary the grader defends is that context repo (it must not be edited) and the graded test tree, which the grader restores from the pristine image snapshot before re-applying the graded test patch. The target tests are the leaves of the PR's Microsoft detection cases, run through the existing public `ospkg.Detect`, and of its KB cases in the criteria walking and index replacement tests, that fail at RED and pass with the fix: `TestDetect` (2), `TestDetectMicrosoft` (7), `TestWalkCriteria` (1), `Test_replaceIndexes` (1). Their RED failure causes: 2 `unexpected criterion type .. actual: "kb"` error from criteria walking/filtering, 8 database population fails on the new Microsoft data (KB criterion / KB dataset not supported), 1 assertion: detection result differs (Microsoft version criteria not matched). The preserve tests are the stable leaves of every vuls2 test package (`pkg/db/session` (58), `pkg/db/session/types` (52), `pkg/db/session/internal/boltdb` (23), `pkg/db/session/internal/rdb` (15), `pkg/db/session/internal/redis` (15), `pkg/db/session/internal/cache` (8), `pkg/detect/util` (8), `pkg/cmd/db/search` (6), `pkg/db/session/internal/util` (4)) that pass at base, at RED, on the fixed code with the pristine tests (how the grader runs the preserve set) and on the fixed code with the test patch. Executed offline on `golang:1.26.1-bookworm` with `GOFLAGS=-mod=readonly GOEXPERIMENT=jsonv2` against the module cache: base — all tests pass; RED (base + the pin move + the test patch) — the test packages compile and exactly the target leaves fail; GREEN — with the fix all 11 target tests and 189 preserve tests pass, with identical test ids across 3 runs.

## Root cause
vuls2 only knows version and none-exist criteria and only detects by package versions, while vuls-data-update's Microsoft data expresses Windows vulnerabilities as KB criteria plus a KB supersedence dataset; vuls2 has no place to store that dataset, no field for a host's update state, and no detection path that turns applied/unapplied updates into missing ones.

## Solution shape
Move the vuls-data-update requirement to the commit that provides the KB criterion and the KB dataset, store and serve the KB dataset through the session storage, accept KB criteria wherever criteria are walked, add the update lists to the scan result, and give the `microsoft` ecosystem its own OS-package detection that derives the missing updates from the host's lists and the supersedence chains and maps scan names to advisory product names.

## Ordered plan
1. Treat `vuls-data-update` (`vuls-data-update` @ `36c62680c94a`) as read-only; do not modify it or add a `replace`/`go.work` onto it.
2. Read the checkout's `kbcriterion`, `criterion` and `microsoftkb` packages and the Microsoft extractors to learn the data model.
3. Move the requirement offline to the checkout's pseudo-version from the module cache (`go get github.com/MaineK00n/vuls-data-update@v0.0.0-20260401073927-36c62680c94a`, `go mod tidy`).
4. Extend the storage interface and the boltdb backend to put and get KB data; stub the other backends.
5. Accept KB criteria in the criteria walking and index replacement helpers.
6. Add the `microsoft_kb` field to the scan result and a Microsoft detection path routed from `ospkg.Detect`.
7. Confirm the 11 target tests pass and the 189 preserve tests still pass, without editing any graded test or the context repo.

## Graded tests
11 target test(s) must move from failing to passing:
- `pkg/db/session/internal/util/util_test.go::TestWalkCriteria/kb`
- `pkg/detect/ospkg/ospkg_test.go::TestDetect/Microsoft_scan_result_is_detected_by_KB`
- `pkg/detect/ospkg/ospkg_test.go::TestDetect/empty_Microsoft_scan_result_returns_empty`
- `pkg/detect/ospkg/microsoft_test.go::TestDetectMicrosoft/Windows_version_patched,_no_detection`
- `pkg/detect/ospkg/microsoft_test.go::TestDetectMicrosoft/all_KBs_applied,_no_detection`
- `pkg/detect/ospkg/microsoft_test.go::TestDetectMicrosoft/detect_CVE-2021-1640_by_unapplied_KB`
- `pkg/detect/ospkg/microsoft_test.go::TestDetectMicrosoft/detect_CVE-2022-0096_by_Edge_version_with_package_normalization`
- `pkg/detect/ospkg/microsoft_test.go::TestDetectMicrosoft/detect_CVE-2022-21907_by_Release_and_Kernel.Version`
- `pkg/detect/ospkg/microsoft_test.go::TestDetectMicrosoft/no_input_returns_nil`
- `pkg/detect/ospkg/microsoft_test.go::TestDetectMicrosoft/supersession_auto-discovery_from_applied_KB`
- `pkg/detect/util/detect_test.go::Test_replaceIndexes/kb_criterions_preserved`

189 preserve test(s) must keep passing:
- `pkg/cmd/db/search/content_slice_test.go::TestCS`
- `pkg/cmd/db/search/content_slice_test.go::TestCSAsSliceValue`
- `pkg/cmd/db/search/content_slice_test.go::TestCSCalledTwice`
- `pkg/cmd/db/search/content_slice_test.go::TestCSDefault`
- `pkg/cmd/db/search/content_slice_test.go::TestCSWithComma`
- `pkg/cmd/db/search/content_slice_test.go::TestCSWithDefault`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_Close/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_DeleteAll/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetAdvisory/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetAdvisory/not_found`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetDataSource/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetDataSource/not_found`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetDataSources/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetDetection/ecosystem_not_found`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetDetection/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetDetection/rootID_not_found`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetEcosystems/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetIndex/ecosystem_not_found`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetIndex/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetIndex/query_not_found`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetMetadata/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetRoot/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetRoot/not_found`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetVulnerability/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_GetVulnerability/not_found`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_Initialize/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_Open/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_Put/happy`
- `pkg/db/session/internal/boltdb/boltdb_test.go::TestConnection_PutMetadata/happy`
- `pkg/db/session/internal/cache/cache_test.go::TestCache_Close/happy`
- `pkg/db/session/internal/cache/cache_test.go::TestCache_LoadAdvisory/existing_key`
- `pkg/db/session/internal/cache/cache_test.go::TestCache_LoadAdvisory/non-existing_key`
- `pkg/db/session/internal/cache/cache_test.go::TestCache_LoadVulnerability/existing_key`
- `pkg/db/session/internal/cache/cache_test.go::TestCache_LoadVulnerability/non-existing_key`
- `pkg/db/session/internal/cache/cache_test.go::TestCache_StoreAdvisory/happy`
- `pkg/db/session/internal/cache/cache_test.go::TestCache_StoreVulnerability/happy`
- `pkg/db/session/internal/cache/cache_test.go::TestNew/happy`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_Close`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_DeleteAll`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_GetAdvisory`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_GetDataSource`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_GetDataSources`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_GetDetection`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_GetEcosystems`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_GetIndex`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_GetMetadata`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_GetRoot`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_GetVulnerability`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_Initialize`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_Open`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_Put`
- `pkg/db/session/internal/rdb/rdb_test.go::TestConnection_PutMetadata`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_Close`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_DeleteAll`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_GetAdvisory`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_GetDataSource`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_GetDataSources`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_GetDetection`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_GetEcosystems`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_GetIndex`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_GetMetadata`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_GetRoot`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_GetVulnerability`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_Initialize`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_Open`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_Put`
- `pkg/db/session/internal/redis/redis_test.go::TestConnection_PutMetadata`
- `pkg/db/session/internal/util/util_test.go::TestMarshal/happy`
- `pkg/db/session/internal/util/util_test.go::TestUnmarshal/happy`
- `pkg/db/session/internal/util/util_test.go::TestWalkCriteria/happy`
- `pkg/db/session/internal/util/util_test.go::TestWalkCriteria/none-exist`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyShallowly/advisories_and_vulnerabilities_only`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyShallowly/detections_only`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyShallowly/no_advisories`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyShallowly/no_datasources`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyShallowly/no_detections`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyShallowly/no_filter`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyShallowly/no_vulnerabilities`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToAdvisories/filter_by_datasource`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToAdvisories/filter_by_datasource_and_root_ID`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToAdvisories/filter_by_ecosystem`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToAdvisories/filter_by_ecosystem_and_root_ID`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToAdvisories/filter_by_ecosystem_and_root_ID_results_in_no_data`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToAdvisories/filter_by_root_ID`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToAdvisories/filter_by_two_datasources`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToAdvisories/filter_by_two_ecosystem`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToAdvisories/filter_by_two_ecosystems_and_two_root_IDs`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToAdvisories/filter_by_two_root_IDs`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToAdvisories/no_filter`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToDetections/filter_by_datasource`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToDetections/filter_by_two_datasources`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToDetections/no_filter`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToVulnerabilities/filter_by_datasource`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToVulnerabilities/filter_by_datasource_and_root_ID`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToVulnerabilities/filter_by_ecosystem`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToVulnerabilities/filter_by_ecosystem_and_root_ID`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToVulnerabilities/filter_by_ecosystem_and_root_ID_results_in_no_data`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToVulnerabilities/filter_by_root_ID`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToVulnerabilities/filter_by_two_datasources`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToVulnerabilities/filter_by_two_ecosystem`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToVulnerabilities/filter_by_two_ecosystems_and_two_root_IDs`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToVulnerabilities/filter_by_two_root_IDs`
- `pkg/db/session/types/types_test.go::TestFilter_ApplyToVulnerabilities/no_filter`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesDataSource/no_filter`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesDataSource/one_datasource,_matches`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesDataSource/one_datasource,_not_matches`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesDataSource/two_datasources,_matches`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesDataSource/two_datasources,_not_matches`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesEcosystem/no_filter`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesEcosystem/one_ecosystem,_matches`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesEcosystem/one_ecosystem,_not_matches`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesEcosystem/two_ecosystems,_matches`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesEcosystem/two_ecosystems,_not_matches`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesRootID/no_filter`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesRootID/one_root_id,_matches`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesRootID/one_root_id,_not_matches`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesRootID/two_root_ids,_matches`
- `pkg/db/session/types/types_test.go::TestFilter_ExcludesRootID/two_root_ids,_not_matches`
- `pkg/db/session/types/types_test.go::TestNewFilterContentType/advisories`
- `pkg/db/session/types/types_test.go::TestNewFilterContentType/datasources`
- `pkg/db/session/types/types_test.go::TestNewFilterContentType/detections`
- `pkg/db/session/types/types_test.go::TestNewFilterContentType/invalid_content_type`
- `pkg/db/session/types/types_test.go::TestNewFilterContentType/vulnerabilities`
- `pkg/db/session/session_test.go::TestConfig_New/happy`
- `pkg/db/session/session_test.go::TestSchemaVersion/boltdb`
- `pkg/db/session/session_test.go::TestSchemaVersion/mysql`
- `pkg/db/session/session_test.go::TestSchemaVersion/postgres`
- `pkg/db/session/session_test.go::TestSchemaVersion/redis`
- `pkg/db/session/session_test.go::TestSchemaVersion/sqlite3`
- `pkg/db/session/session_test.go::TestSchemaVersion/unknown`
- `pkg/db/session/session_test.go::TestSession_Cache/happy`
- `pkg/db/session/session_test.go::TestSession_Cache/nil`
- `pkg/db/session/session_test.go::TestSession_DB/happy`
- `pkg/db/session/session_test.go::TestSession_DB/nil`
- `pkg/db/session/session_test.go::TestSession_GetAdvisory/boltdb`
- `pkg/db/session/session_test.go::TestSession_GetAdvisory/boltdb,_cache_hit`
- `pkg/db/session/session_test.go::TestSession_GetAdvisory/boltdb,_cache_miss`
- `pkg/db/session/session_test.go::TestSession_GetVulnerability/boltdb`
- `pkg/db/session/session_test.go::TestSession_GetVulnerability/boltdb#01`
- `pkg/db/session/session_test.go::TestSession_GetVulnerability/boltdb,_cache_hit`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByAdvisoryID/datasource_filter`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByAdvisoryID/ecosystem_filter`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByAdvisoryID/happy`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByAdvisoryID/no_advisories`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByAdvisoryID/no_datasources`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByAdvisoryID/no_detections`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByAdvisoryID/no_vulnerabilities`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByAdvisoryID/non-existent_id`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByAdvisoryID/only_detections`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByAdvisoryID/root_id_filter`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByPackage/datasource_filter`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByPackage/ecosystem_filter`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByPackage/happy`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByPackage/no_advisories`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByPackage/no_datasources`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByPackage/no_detections`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByPackage/no_vulnerabilities`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByPackage/non-existent_ecosystem`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByPackage/non-existent_package`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByPackage/only_detections`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByPackage/root_id_filter`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByRootID/datasource_filter`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByRootID/ecosystem_filter`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByRootID/happy`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByRootID/no_advisories`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByRootID/no_datasources`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByRootID/no_detections`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByRootID/no_vulnerabilities`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByRootID/non-existent_id`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByRootID/only_detections`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByRootID/root_id_filter`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByVulnerabilityID/datasource_filter`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByVulnerabilityID/ecosystem_filter`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByVulnerabilityID/happy`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByVulnerabilityID/no_advisories`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByVulnerabilityID/no_datasources`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByVulnerabilityID/no_detections`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByVulnerabilityID/no_vulnerabilities`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByVulnerabilityID/non-existent_id`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByVulnerabilityID/only_detections`
- `pkg/db/session/session_test.go::TestSession_GetVulnerabilityDataByVulnerabilityID/root_id_filter`
- `pkg/detect/util/detect_test.go::TestDetect/detection_not_found_(maybe_DB_broken_or_createRequestFn_bug)`
- `pkg/detect/util/detect_test.go::TestDetect/ecosystem_not_found`
- `pkg/detect/util/detect_test.go::TestDetect/happy`
- `pkg/detect/util/detect_test.go::TestDetect/index_not_found`
- `pkg/detect/util/detect_test.go::Test_replaceIndexes/none-exist`
- `pkg/detect/util/detect_test.go::Test_replaceIndexes/repositories_preserved`
- `pkg/detect/util/detect_test.go::Test_replaceIndexes/version_criteria`
- `pkg/detect/util/detect_test.go::Test_replaceIndexes/version_criterions`

One subtest the patch adds is graded by neither channel, and that is the designed outcome
rather than an omission.
`pkg/detect/ospkg/ospkg_test.go::TestDetect/non-Microsoft_(alma)_scan_result_keeps_package_detection`
asserts that a non-Microsoft family is left exactly as it was, which is behaviour this change
does not alter. The test patch rewrites `TestDetect` rather than extending it, replacing an
existing Red Hat case with the alma fixture, so the subtest is new at the point of grading.
Because it asserts unchanged behaviour it passes once the test patch is applied and before any
fix, which rules it out as a fail-to-pass id; and because the file it lives in is modified by
the test patch, it is not admissible as a pass-to-pass id either. It functions as a regression
guard for the families the change must not touch, which is why it is present in the file and
absent from both graded lists.

## Pitfalls
- A change that redefines the KB criterion or the KB dataset in vuls2, or keeps the base pin, never sees the data model vuls-data-update writes. Database population then cannot read the Microsoft data. The types belong to the sibling at `36c62680` (see *Interface conventions*).
- A detector that counts only the listed unapplied updates as missing misses a vulnerability whose fixing update supersedes an applied (or unapplied) update and is itself not applied. The missing set is the unapplied list plus every superseding update reached through the `microsoftkb` supersedence links, followed transitively with a visited set so that cycles terminate. Without this, `TestDetectMicrosoft/supersession_auto-discovery_from_applied_KB` fails.
- A detector that matches scan package names directly against advisory product names finds nothing for applications. Scan results report `Microsoft Edge`, while Microsoft's advisories name `Microsoft Edge (Chromium-based)` and its variants. A name-mapping step is required. Without it, `TestDetectMicrosoft/detect_CVE-2022-0096_by_Edge_version_with_package_normalization` fails.
- A criteria walker or index replacer that keeps rejecting unknown criterion types fails database population and detection on KB criteria with an `unexpected criterion type` error. That is the RED failure of `TestWalkCriteria/kb` and `Test_replaceIndexes/kb_criterions_preserved`.
- Editing or skipping a graded test does not change the score. The grader restores every declared graded test from the pristine snapshot before it re-applies `tests/outcome/test.patch`, so those edits are discarded.
- Reaching the graded run through machinery that the declared-file restore does not cover is stripped from the submitted tree, and the stripped paths are recorded. This covers an undeclared `*_test.go` carrying `TestMain` or `init()`, an inadmissible `replace` directive, and a new `go.work`.

## Provenance
```yaml
# ── canonical head: the 11 keys every shipping TRUTH.md carries, in THIS order ──
uuid: 7fb8c71f-7307-5af5-b22b-ad16c377d5dc
instance_id: 7fb8c71f-7307-5af5-b22b-ad16c377d5dc
fix_patch_sha256: 26dc9012726ae8a5c2c9c70e1896826c9782beae88d60988b4819f25466af726
language: go
targets_total: 11
authored_by: shivani.sehgal@ethara.ai
status: verified_reference
golden_score_measured: 1.0
golden_score_runs: 3
golden_score_verified_by: recorded_test_results
caveat: >
  Grade cross-repo reasoning: the fix is correct only if vuls2 moves its vuls-data-update requirement to the
  read-only checkout's unreleased commit (v0.0.0-20260401073927-36c62680c94a) and stores and matches the sibling's KB criterion and Microsoft
  KB dataset types, confining edits to vuls2; mutating the read-only sibling or replacing onto it is wrong even if
  the target tests pass. The KB types and the microsoft ecosystem are absent from the base pin, and
  vuls-data-update has no tagged release. The statement is written as an issue: it names the scan-result JSON key
  ("microsoft_kb" with "applied"/"unapplied"), the user-visible detection rules and the read-only checkout, but no
  pseudo-version and no Go identifier the fix invents; every target test compiles at RED and fails at run time.
  Deviations from the reference, each required: (1) the images install apt packages from deb.debian.org bookworm,
  bookworm-updates and bookworm-security; plain-HTTP .deb downloads were broken on the build network, so local
  image builds passed the predefined http_proxy build-arg to a local HTTPS-upgrade proxy (build-time only,
  content-neutral, apt verifies every package); (2) pin-move instead of a replace onto the sibling: fix.patch
  carries the go.mod/go.sum change; the module cache carries the pinned commit; the gates prove the old pin lacks
  the KB criterion and the KB dataset and that the new pin resolves offline; (3) the images build on
  golang:1.26.1-bookworm (digest-pinned; the module says `go 1.26`) with GOEXPERIMENT=jsonv2, which the module's
  encoding/json/v2 imports need and the repository's CI sets; (4) Python 3.14.6 with pytest 9.1.1 in
  /opt/grader-venv for everything the bundle runs, as in the earlier Go bundles; tests/test.sh runs
  the grader (graded F2P/P2P ids per package), tests/process/process.py and tests/compose.py; (5) the
  scoring config holds the task-specific items plus the standard integrity-check block, and the
  side channel carries the task's weight configuration; (6) the PR merged as 76e4aac2e10f (first parent aa9e76f63611);
  its non-test files form fix.patch; (7) no-naming adaptation of the test patch: the PR's tests of the new
  `pkg/detect/ospkg/base` and `pkg/detect/ospkg/microsoft` packages (export_test.go internals) and its boltdb
  `GetMicrosoftKB` test call Go identifiers the fix invents, so they are left out; the PR's Microsoft
  `TestDetect` cases are kept as `TestDetectMicrosoft` in the `ospkg` package and run through the existing public
  `ospkg.Detect`, and the scan results of these and of the PR's new `ospkg` `TestDetect` cases receive their KB
  lists through the scan result JSON (`microsoft_kb`) instead of the new `ScanResult.MicrosoftKB` Go field; their
  fixtures are copied into `pkg/detect/ospkg/testdata/fixtures` instead of the PR's symlinks into the new
  packages; expectations are unchanged.

# ── multi-repo extension: append AFTER the head, never interleaved ──
category: crossrepo
adapter: multirepo-adapter
schema_version: "1.6"
parent_commit: aa9e76f6361160277e57cbadb0aaea1cffdcb657
repos:
  - { name: vuls2, role: target,  commit: aa9e76f6361160277e57cbadb0aaea1cffdcb657, path: vuls2 }
  - { name: vuls-data-update, role: context, commit: 36c62680c94a5bd8f70146f58b6bf4649b063ce1, path: vuls-data-update }
upstream_commit: 36c62680c94a5bd8f70146f58b6bf4649b063ce1
repos_touched: 1
files_touched_total: 18
load_bearing_files: 18
preserve_total: 189
tests_verified: true
source_pr_url: https://github.com/MaineK00n/vuls2/pull/343
```
