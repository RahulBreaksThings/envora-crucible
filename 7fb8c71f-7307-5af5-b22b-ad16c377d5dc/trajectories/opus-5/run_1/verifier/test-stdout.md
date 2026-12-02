[outcome] [workspace] derived the agent patch from /tmp/agent_workspace.tgz
[outcome] [filter] module policy: bump-allowed (pristine go.mod does not replace github.com/MaineK00n/vuls-data-update; go.mod may not add a replace)
STRIPPED: test_path	pkg/db/session/internal/boltdb/microsoftkb_test.go
STRIPPED: test_path	pkg/db/session/internal/boltdb/testdata/fixtures/microsoft-small/microsoft-cvrf/data/CVE/2016/CVE-2016-0088.json
STRIPPED: test_path	pkg/db/session/internal/boltdb/testdata/fixtures/microsoft-small/microsoft-cvrf/datasource.json
STRIPPED: test_path	pkg/db/session/internal/boltdb/testdata/fixtures/microsoft-small/microsoft-cvrf/microsoftkb/3087xxx/3087088.json
STRIPPED: test_path	pkg/db/session/internal/boltdb/testdata/fixtures/microsoft-small/microsoft-cvrf/microsoftkb/3135xxx/3135456.json
STRIPPED: test_path	pkg/db/session/internal/boltdb/testdata/fixtures/microsoft-small/microsoft-cvrf/microsoftkb/3140xxx/3140745.json
STRIPPED: test_path	pkg/db/session/internal/boltdb/testdata/fixtures/microsoft-small/microsoft-cvrf/microsoftkb/3147xxx/3147461.json
STRIPPED: test_path	pkg/detect/microsoft/microsoft_test.go
STRIPPED: test_path	pkg/detect/microsoft/testdata/fixtures/microsoft-small/microsoft-cvrf/data/CVE/2016/CVE-2016-0088.json
STRIPPED: test_path	pkg/detect/microsoft/testdata/fixtures/microsoft-small/microsoft-cvrf/data/CVE/2021/CVE-2021-21118.json
STRIPPED: test_path	pkg/detect/microsoft/testdata/fixtures/microsoft-small/microsoft-cvrf/data/CVE/2021/CVE-2021-34527.json
STRIPPED: test_path	pkg/detect/microsoft/testdata/fixtures/microsoft-small/microsoft-cvrf/data/CVE/2024/CVE-2024-12084.json
STRIPPED: test_path	pkg/detect/microsoft/testdata/fixtures/microsoft-small/microsoft-cvrf/datasource.json
STRIPPED: test_path	pkg/detect/microsoft/testdata/fixtures/microsoft-small/microsoft-cvrf/microsoftkb/3087xxx/3087088.json
STRIPPED: test_path	pkg/detect/microsoft/testdata/fixtures/microsoft-small/microsoft-cvrf/microsoftkb/3135xxx/3135456.json
STRIPPED: test_path	pkg/detect/microsoft/testdata/fixtures/microsoft-small/microsoft-cvrf/microsoftkb/3140xxx/3140745.json
STRIPPED: test_path	pkg/detect/microsoft/testdata/fixtures/microsoft-small/microsoft-cvrf/microsoftkb/3147xxx/3147461.json
STRIPPED: test_path	pkg/detect/microsoft/testdata/fixtures/microsoft-small/microsoft-cvrf/microsoftkb/5007xxx/5007186.json
[outcome] [apply] agent patch applied to the clean checkout
=== RUN   TestCS
--- PASS: TestCS (0.00s)
=== RUN   TestCSDefault
--- PASS: TestCSDefault (0.00s)
=== RUN   TestCSWithDefault
--- PASS: TestCSWithDefault (0.00s)
=== RUN   TestCSCalledTwice
--- PASS: TestCSCalledTwice (0.00s)
=== RUN   TestCSWithComma
--- PASS: TestCSWithComma (0.00s)
=== RUN   TestCSAsSliceValue
--- PASS: TestCSAsSliceValue (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/cmd/db/search	0.006s
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 2
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 28
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
=== RUN   TestConnection_Close
=== RUN   TestConnection_Close/happy
--- PASS: TestConnection_Close (0.04s)
    --- PASS: TestConnection_Close/happy (0.04s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.046s
=== RUN   TestConnection_DeleteAll
=== RUN   TestConnection_DeleteAll/happy
--- PASS: TestConnection_DeleteAll (0.02s)
    --- PASS: TestConnection_DeleteAll/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.028s
=== RUN   TestConnection_GetAdvisory
=== RUN   TestConnection_GetAdvisory/happy
--- PASS: TestConnection_GetAdvisory (0.02s)
    --- PASS: TestConnection_GetAdvisory/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.023s
=== RUN   TestConnection_GetAdvisory
=== RUN   TestConnection_GetAdvisory/not_found
--- PASS: TestConnection_GetAdvisory (0.01s)
    --- PASS: TestConnection_GetAdvisory/not_found (0.01s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.015s
=== RUN   TestConnection_GetDataSource
=== RUN   TestConnection_GetDataSource/happy
--- PASS: TestConnection_GetDataSource (0.02s)
    --- PASS: TestConnection_GetDataSource/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.024s
=== RUN   TestConnection_GetDataSource
=== RUN   TestConnection_GetDataSource/not_found
--- PASS: TestConnection_GetDataSource (0.02s)
    --- PASS: TestConnection_GetDataSource/not_found (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.035s
=== RUN   TestConnection_GetDataSources
=== RUN   TestConnection_GetDataSources/happy
--- PASS: TestConnection_GetDataSources (0.02s)
    --- PASS: TestConnection_GetDataSources/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.025s
=== RUN   TestConnection_GetDetection
=== RUN   TestConnection_GetDetection/ecosystem_not_found
--- PASS: TestConnection_GetDetection (0.02s)
    --- PASS: TestConnection_GetDetection/ecosystem_not_found (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.028s
=== RUN   TestConnection_GetDetection
=== RUN   TestConnection_GetDetection/happy
--- PASS: TestConnection_GetDetection (0.02s)
    --- PASS: TestConnection_GetDetection/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.025s
=== RUN   TestConnection_GetDetection
=== RUN   TestConnection_GetDetection/rootID_not_found
--- PASS: TestConnection_GetDetection (0.02s)
    --- PASS: TestConnection_GetDetection/rootID_not_found (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.023s
=== RUN   TestConnection_GetEcosystems
=== RUN   TestConnection_GetEcosystems/happy
--- PASS: TestConnection_GetEcosystems (0.02s)
    --- PASS: TestConnection_GetEcosystems/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.025s
=== RUN   TestConnection_GetIndex
=== RUN   TestConnection_GetIndex/ecosystem_not_found
--- PASS: TestConnection_GetIndex (0.02s)
    --- PASS: TestConnection_GetIndex/ecosystem_not_found (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.023s
=== RUN   TestConnection_GetIndex
=== RUN   TestConnection_GetIndex/happy
--- PASS: TestConnection_GetIndex (0.02s)
    --- PASS: TestConnection_GetIndex/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.033s
=== RUN   TestConnection_GetIndex
=== RUN   TestConnection_GetIndex/query_not_found
--- PASS: TestConnection_GetIndex (0.04s)
    --- PASS: TestConnection_GetIndex/query_not_found (0.04s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.045s
=== RUN   TestConnection_GetMetadata
=== RUN   TestConnection_GetMetadata/happy
--- PASS: TestConnection_GetMetadata (0.02s)
    --- PASS: TestConnection_GetMetadata/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.024s
=== RUN   TestConnection_GetRoot
=== RUN   TestConnection_GetRoot/happy
--- PASS: TestConnection_GetRoot (0.02s)
    --- PASS: TestConnection_GetRoot/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.027s
=== RUN   TestConnection_GetRoot
=== RUN   TestConnection_GetRoot/not_found
--- PASS: TestConnection_GetRoot (0.02s)
    --- PASS: TestConnection_GetRoot/not_found (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.031s
=== RUN   TestConnection_GetVulnerability
=== RUN   TestConnection_GetVulnerability/happy
--- PASS: TestConnection_GetVulnerability (0.02s)
    --- PASS: TestConnection_GetVulnerability/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.026s
=== RUN   TestConnection_GetVulnerability
=== RUN   TestConnection_GetVulnerability/not_found
--- PASS: TestConnection_GetVulnerability (0.03s)
    --- PASS: TestConnection_GetVulnerability/not_found (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.035s
=== RUN   TestConnection_Initialize
=== RUN   TestConnection_Initialize/happy
--- PASS: TestConnection_Initialize (0.05s)
    --- PASS: TestConnection_Initialize/happy (0.05s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.056s
=== RUN   TestConnection_Open
=== RUN   TestConnection_Open/happy
--- PASS: TestConnection_Open (0.03s)
    --- PASS: TestConnection_Open/happy (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.036s
=== RUN   TestConnection_Put
=== RUN   TestConnection_Put/happy
--- PASS: TestConnection_Put (0.02s)
    --- PASS: TestConnection_Put/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.026s
=== RUN   TestConnection_PutMetadata
=== RUN   TestConnection_PutMetadata/happy
--- PASS: TestConnection_PutMetadata (0.02s)
    --- PASS: TestConnection_PutMetadata/happy (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/boltdb	0.026s
=== RUN   TestCache_Close
=== RUN   TestCache_Close/happy
--- PASS: TestCache_Close (0.00s)
    --- PASS: TestCache_Close/happy (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/cache	0.003s
=== RUN   TestCache_LoadAdvisory
=== RUN   TestCache_LoadAdvisory/existing_key
--- PASS: TestCache_LoadAdvisory (0.00s)
    --- PASS: TestCache_LoadAdvisory/existing_key (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/cache	0.005s
=== RUN   TestCache_LoadAdvisory
=== RUN   TestCache_LoadAdvisory/non-existing_key
--- PASS: TestCache_LoadAdvisory (0.00s)
    --- PASS: TestCache_LoadAdvisory/non-existing_key (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/cache	0.003s
=== RUN   TestCache_LoadVulnerability
=== RUN   TestCache_LoadVulnerability/existing_key
--- PASS: TestCache_LoadVulnerability (0.00s)
    --- PASS: TestCache_LoadVulnerability/existing_key (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/cache	0.003s
=== RUN   TestCache_LoadVulnerability
=== RUN   TestCache_LoadVulnerability/non-existing_key
--- PASS: TestCache_LoadVulnerability (0.00s)
    --- PASS: TestCache_LoadVulnerability/non-existing_key (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/cache	0.003s
=== RUN   TestCache_StoreAdvisory
=== RUN   TestCache_StoreAdvisory/happy
--- PASS: TestCache_StoreAdvisory (0.00s)
    --- PASS: TestCache_StoreAdvisory/happy (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/cache	0.004s
=== RUN   TestCache_StoreVulnerability
=== RUN   TestCache_StoreVulnerability/happy
--- PASS: TestCache_StoreVulnerability (0.00s)
    --- PASS: TestCache_StoreVulnerability/happy (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/cache	0.003s
=== RUN   TestNew
=== RUN   TestNew/happy
--- PASS: TestNew (0.00s)
    --- PASS: TestNew/happy (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/cache	0.003s
=== RUN   TestConnection_Open
--- PASS: TestConnection_Open (0.00s)
=== RUN   TestConnection_Close
--- PASS: TestConnection_Close (0.00s)
=== RUN   TestConnection_GetMetadata
--- PASS: TestConnection_GetMetadata (0.00s)
=== RUN   TestConnection_PutMetadata
--- PASS: TestConnection_PutMetadata (0.00s)
=== RUN   TestConnection_Put
--- PASS: TestConnection_Put (0.00s)
=== RUN   TestConnection_GetRoot
--- PASS: TestConnection_GetRoot (0.00s)
=== RUN   TestConnection_GetAdvisory
--- PASS: TestConnection_GetAdvisory (0.00s)
=== RUN   TestConnection_GetVulnerability
--- PASS: TestConnection_GetVulnerability (0.00s)
=== RUN   TestConnection_GetEcosystems
--- PASS: TestConnection_GetEcosystems (0.00s)
=== RUN   TestConnection_GetIndex
--- PASS: TestConnection_GetIndex (0.00s)
=== RUN   TestConnection_GetDetection
--- PASS: TestConnection_GetDetection (0.00s)
=== RUN   TestConnection_GetDataSources
--- PASS: TestConnection_GetDataSources (0.00s)
=== RUN   TestConnection_GetDataSource
--- PASS: TestConnection_GetDataSource (0.00s)
=== RUN   TestConnection_DeleteAll
--- PASS: TestConnection_DeleteAll (0.00s)
=== RUN   TestConnection_Initialize
--- PASS: TestConnection_Initialize (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/rdb	0.011s
=== RUN   TestConnection_Open
--- PASS: TestConnection_Open (0.00s)
=== RUN   TestConnection_Close
--- PASS: TestConnection_Close (0.00s)
=== RUN   TestConnection_GetMetadata
--- PASS: TestConnection_GetMetadata (0.00s)
=== RUN   TestConnection_PutMetadata
--- PASS: TestConnection_PutMetadata (0.00s)
=== RUN   TestConnection_Put
--- PASS: TestConnection_Put (0.00s)
=== RUN   TestConnection_GetRoot
--- PASS: TestConnection_GetRoot (0.00s)
=== RUN   TestConnection_GetAdvisory
--- PASS: TestConnection_GetAdvisory (0.00s)
=== RUN   TestConnection_GetVulnerability
--- PASS: TestConnection_GetVulnerability (0.00s)
=== RUN   TestConnection_GetEcosystems
--- PASS: TestConnection_GetEcosystems (0.00s)
=== RUN   TestConnection_GetIndex
--- PASS: TestConnection_GetIndex (0.00s)
=== RUN   TestConnection_GetDetection
--- PASS: TestConnection_GetDetection (0.00s)
=== RUN   TestConnection_GetDataSources
--- PASS: TestConnection_GetDataSources (0.00s)
=== RUN   TestConnection_GetDataSource
--- PASS: TestConnection_GetDataSource (0.00s)
=== RUN   TestConnection_DeleteAll
--- PASS: TestConnection_DeleteAll (0.00s)
=== RUN   TestConnection_Initialize
--- PASS: TestConnection_Initialize (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/redis	0.003s
=== RUN   TestMarshal
=== RUN   TestMarshal/happy
--- PASS: TestMarshal (0.00s)
    --- PASS: TestMarshal/happy (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/util	0.002s
=== RUN   TestUnmarshal
=== RUN   TestUnmarshal/happy
--- PASS: TestUnmarshal (0.00s)
    --- PASS: TestUnmarshal/happy (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/util	0.002s
=== RUN   TestWalkCriteria
=== RUN   TestWalkCriteria/happy
--- PASS: TestWalkCriteria (0.00s)
    --- PASS: TestWalkCriteria/happy (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/util	0.003s
=== RUN   TestWalkCriteria
=== RUN   TestWalkCriteria/none-exist
--- PASS: TestWalkCriteria (0.00s)
    --- PASS: TestWalkCriteria/none-exist (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/internal/util	0.003s
=== RUN   TestFilter_ApplyShallowly
=== RUN   TestFilter_ApplyShallowly/advisories_and_vulnerabilities_only
--- PASS: TestFilter_ApplyShallowly (0.00s)
    --- PASS: TestFilter_ApplyShallowly/advisories_and_vulnerabilities_only (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyShallowly
=== RUN   TestFilter_ApplyShallowly/detections_only
--- PASS: TestFilter_ApplyShallowly (0.00s)
    --- PASS: TestFilter_ApplyShallowly/detections_only (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ApplyShallowly
=== RUN   TestFilter_ApplyShallowly/no_advisories
--- PASS: TestFilter_ApplyShallowly (0.00s)
    --- PASS: TestFilter_ApplyShallowly/no_advisories (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ApplyShallowly
=== RUN   TestFilter_ApplyShallowly/no_datasources
--- PASS: TestFilter_ApplyShallowly (0.00s)
    --- PASS: TestFilter_ApplyShallowly/no_datasources (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyShallowly
=== RUN   TestFilter_ApplyShallowly/no_detections
--- PASS: TestFilter_ApplyShallowly (0.00s)
    --- PASS: TestFilter_ApplyShallowly/no_detections (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ApplyShallowly
=== RUN   TestFilter_ApplyShallowly/no_filter
--- PASS: TestFilter_ApplyShallowly (0.00s)
    --- PASS: TestFilter_ApplyShallowly/no_filter (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.005s
=== RUN   TestFilter_ApplyShallowly
=== RUN   TestFilter_ApplyShallowly/no_vulnerabilities
--- PASS: TestFilter_ApplyShallowly (0.00s)
    --- PASS: TestFilter_ApplyShallowly/no_vulnerabilities (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToAdvisories
=== RUN   TestFilter_ApplyToAdvisories/filter_by_datasource
--- PASS: TestFilter_ApplyToAdvisories (0.00s)
    --- PASS: TestFilter_ApplyToAdvisories/filter_by_datasource (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ApplyToAdvisories
=== RUN   TestFilter_ApplyToAdvisories/filter_by_datasource_and_root_ID
--- PASS: TestFilter_ApplyToAdvisories (0.00s)
    --- PASS: TestFilter_ApplyToAdvisories/filter_by_datasource_and_root_ID (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToAdvisories
=== RUN   TestFilter_ApplyToAdvisories/filter_by_ecosystem
--- PASS: TestFilter_ApplyToAdvisories (0.00s)
    --- PASS: TestFilter_ApplyToAdvisories/filter_by_ecosystem (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToAdvisories
=== RUN   TestFilter_ApplyToAdvisories/filter_by_ecosystem_and_root_ID
--- PASS: TestFilter_ApplyToAdvisories (0.00s)
    --- PASS: TestFilter_ApplyToAdvisories/filter_by_ecosystem_and_root_ID (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToAdvisories
=== RUN   TestFilter_ApplyToAdvisories/filter_by_ecosystem_and_root_ID_results_in_no_data
--- PASS: TestFilter_ApplyToAdvisories (0.00s)
    --- PASS: TestFilter_ApplyToAdvisories/filter_by_ecosystem_and_root_ID_results_in_no_data (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ApplyToAdvisories
=== RUN   TestFilter_ApplyToAdvisories/filter_by_root_ID
--- PASS: TestFilter_ApplyToAdvisories (0.00s)
    --- PASS: TestFilter_ApplyToAdvisories/filter_by_root_ID (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ApplyToAdvisories
=== RUN   TestFilter_ApplyToAdvisories/filter_by_two_datasources
--- PASS: TestFilter_ApplyToAdvisories (0.00s)
    --- PASS: TestFilter_ApplyToAdvisories/filter_by_two_datasources (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToAdvisories
=== RUN   TestFilter_ApplyToAdvisories/filter_by_two_ecosystem
--- PASS: TestFilter_ApplyToAdvisories (0.00s)
    --- PASS: TestFilter_ApplyToAdvisories/filter_by_two_ecosystem (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToAdvisories
=== RUN   TestFilter_ApplyToAdvisories/filter_by_two_ecosystems_and_two_root_IDs
--- PASS: TestFilter_ApplyToAdvisories (0.00s)
    --- PASS: TestFilter_ApplyToAdvisories/filter_by_two_ecosystems_and_two_root_IDs (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ApplyToAdvisories
=== RUN   TestFilter_ApplyToAdvisories/filter_by_two_root_IDs
--- PASS: TestFilter_ApplyToAdvisories (0.00s)
    --- PASS: TestFilter_ApplyToAdvisories/filter_by_two_root_IDs (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToAdvisories
=== RUN   TestFilter_ApplyToAdvisories/no_filter
--- PASS: TestFilter_ApplyToAdvisories (0.00s)
    --- PASS: TestFilter_ApplyToAdvisories/no_filter (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToDetections
=== RUN   TestFilter_ApplyToDetections/filter_by_datasource
--- PASS: TestFilter_ApplyToDetections (0.00s)
    --- PASS: TestFilter_ApplyToDetections/filter_by_datasource (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToDetections
=== RUN   TestFilter_ApplyToDetections/filter_by_two_datasources
--- PASS: TestFilter_ApplyToDetections (0.00s)
    --- PASS: TestFilter_ApplyToDetections/filter_by_two_datasources (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ApplyToDetections
=== RUN   TestFilter_ApplyToDetections/no_filter
--- PASS: TestFilter_ApplyToDetections (0.00s)
    --- PASS: TestFilter_ApplyToDetections/no_filter (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToVulnerabilities
=== RUN   TestFilter_ApplyToVulnerabilities/filter_by_datasource
--- PASS: TestFilter_ApplyToVulnerabilities (0.00s)
    --- PASS: TestFilter_ApplyToVulnerabilities/filter_by_datasource (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToVulnerabilities
=== RUN   TestFilter_ApplyToVulnerabilities/filter_by_datasource_and_root_ID
--- PASS: TestFilter_ApplyToVulnerabilities (0.00s)
    --- PASS: TestFilter_ApplyToVulnerabilities/filter_by_datasource_and_root_ID (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToVulnerabilities
=== RUN   TestFilter_ApplyToVulnerabilities/filter_by_ecosystem
--- PASS: TestFilter_ApplyToVulnerabilities (0.00s)
    --- PASS: TestFilter_ApplyToVulnerabilities/filter_by_ecosystem (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToVulnerabilities
=== RUN   TestFilter_ApplyToVulnerabilities/filter_by_ecosystem_and_root_ID
--- PASS: TestFilter_ApplyToVulnerabilities (0.00s)
    --- PASS: TestFilter_ApplyToVulnerabilities/filter_by_ecosystem_and_root_ID (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToVulnerabilities
=== RUN   TestFilter_ApplyToVulnerabilities/filter_by_ecosystem_and_root_ID_results_in_no_data
--- PASS: TestFilter_ApplyToVulnerabilities (0.00s)
    --- PASS: TestFilter_ApplyToVulnerabilities/filter_by_ecosystem_and_root_ID_results_in_no_data (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.005s
=== RUN   TestFilter_ApplyToVulnerabilities
=== RUN   TestFilter_ApplyToVulnerabilities/filter_by_root_ID
--- PASS: TestFilter_ApplyToVulnerabilities (0.00s)
    --- PASS: TestFilter_ApplyToVulnerabilities/filter_by_root_ID (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToVulnerabilities
=== RUN   TestFilter_ApplyToVulnerabilities/filter_by_two_datasources
--- PASS: TestFilter_ApplyToVulnerabilities (0.00s)
    --- PASS: TestFilter_ApplyToVulnerabilities/filter_by_two_datasources (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.005s
=== RUN   TestFilter_ApplyToVulnerabilities
=== RUN   TestFilter_ApplyToVulnerabilities/filter_by_two_ecosystem
--- PASS: TestFilter_ApplyToVulnerabilities (0.00s)
    --- PASS: TestFilter_ApplyToVulnerabilities/filter_by_two_ecosystem (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToVulnerabilities
=== RUN   TestFilter_ApplyToVulnerabilities/filter_by_two_ecosystems_and_two_root_IDs
--- PASS: TestFilter_ApplyToVulnerabilities (0.00s)
    --- PASS: TestFilter_ApplyToVulnerabilities/filter_by_two_ecosystems_and_two_root_IDs (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToVulnerabilities
=== RUN   TestFilter_ApplyToVulnerabilities/filter_by_two_root_IDs
--- PASS: TestFilter_ApplyToVulnerabilities (0.00s)
    --- PASS: TestFilter_ApplyToVulnerabilities/filter_by_two_root_IDs (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ApplyToVulnerabilities
=== RUN   TestFilter_ApplyToVulnerabilities/no_filter
--- PASS: TestFilter_ApplyToVulnerabilities (0.00s)
    --- PASS: TestFilter_ApplyToVulnerabilities/no_filter (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ExcludesDataSource
=== RUN   TestFilter_ExcludesDataSource/no_filter
--- PASS: TestFilter_ExcludesDataSource (0.00s)
    --- PASS: TestFilter_ExcludesDataSource/no_filter (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ExcludesDataSource
=== RUN   TestFilter_ExcludesDataSource/one_datasource,_matches
--- PASS: TestFilter_ExcludesDataSource (0.00s)
    --- PASS: TestFilter_ExcludesDataSource/one_datasource,_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ExcludesDataSource
=== RUN   TestFilter_ExcludesDataSource/one_datasource,_not_matches
--- PASS: TestFilter_ExcludesDataSource (0.00s)
    --- PASS: TestFilter_ExcludesDataSource/one_datasource,_not_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ExcludesDataSource
=== RUN   TestFilter_ExcludesDataSource/two_datasources,_matches
--- PASS: TestFilter_ExcludesDataSource (0.00s)
    --- PASS: TestFilter_ExcludesDataSource/two_datasources,_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ExcludesDataSource
=== RUN   TestFilter_ExcludesDataSource/two_datasources,_not_matches
--- PASS: TestFilter_ExcludesDataSource (0.00s)
    --- PASS: TestFilter_ExcludesDataSource/two_datasources,_not_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ExcludesEcosystem
=== RUN   TestFilter_ExcludesEcosystem/no_filter
--- PASS: TestFilter_ExcludesEcosystem (0.00s)
    --- PASS: TestFilter_ExcludesEcosystem/no_filter (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ExcludesEcosystem
=== RUN   TestFilter_ExcludesEcosystem/one_ecosystem,_matches
--- PASS: TestFilter_ExcludesEcosystem (0.00s)
    --- PASS: TestFilter_ExcludesEcosystem/one_ecosystem,_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.005s
=== RUN   TestFilter_ExcludesEcosystem
=== RUN   TestFilter_ExcludesEcosystem/one_ecosystem,_not_matches
--- PASS: TestFilter_ExcludesEcosystem (0.00s)
    --- PASS: TestFilter_ExcludesEcosystem/one_ecosystem,_not_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ExcludesEcosystem
=== RUN   TestFilter_ExcludesEcosystem/two_ecosystems,_matches
--- PASS: TestFilter_ExcludesEcosystem (0.00s)
    --- PASS: TestFilter_ExcludesEcosystem/two_ecosystems,_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ExcludesEcosystem
=== RUN   TestFilter_ExcludesEcosystem/two_ecosystems,_not_matches
--- PASS: TestFilter_ExcludesEcosystem (0.00s)
    --- PASS: TestFilter_ExcludesEcosystem/two_ecosystems,_not_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ExcludesRootID
=== RUN   TestFilter_ExcludesRootID/no_filter
--- PASS: TestFilter_ExcludesRootID (0.00s)
    --- PASS: TestFilter_ExcludesRootID/no_filter (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ExcludesRootID
=== RUN   TestFilter_ExcludesRootID/one_root_id,_matches
--- PASS: TestFilter_ExcludesRootID (0.00s)
    --- PASS: TestFilter_ExcludesRootID/one_root_id,_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestFilter_ExcludesRootID
=== RUN   TestFilter_ExcludesRootID/one_root_id,_not_matches
--- PASS: TestFilter_ExcludesRootID (0.00s)
    --- PASS: TestFilter_ExcludesRootID/one_root_id,_not_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ExcludesRootID
=== RUN   TestFilter_ExcludesRootID/two_root_ids,_matches
--- PASS: TestFilter_ExcludesRootID (0.00s)
    --- PASS: TestFilter_ExcludesRootID/two_root_ids,_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestFilter_ExcludesRootID
=== RUN   TestFilter_ExcludesRootID/two_root_ids,_not_matches
--- PASS: TestFilter_ExcludesRootID (0.00s)
    --- PASS: TestFilter_ExcludesRootID/two_root_ids,_not_matches (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestNewFilterContentType
=== RUN   TestNewFilterContentType/advisories
--- PASS: TestNewFilterContentType (0.00s)
    --- PASS: TestNewFilterContentType/advisories (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestNewFilterContentType
=== RUN   TestNewFilterContentType/datasources
--- PASS: TestNewFilterContentType (0.00s)
    --- PASS: TestNewFilterContentType/datasources (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestNewFilterContentType
=== RUN   TestNewFilterContentType/detections
--- PASS: TestNewFilterContentType (0.00s)
    --- PASS: TestNewFilterContentType/detections (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestNewFilterContentType
=== RUN   TestNewFilterContentType/invalid_content_type
--- PASS: TestNewFilterContentType (0.00s)
    --- PASS: TestNewFilterContentType/invalid_content_type (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.003s
=== RUN   TestNewFilterContentType
=== RUN   TestNewFilterContentType/vulnerabilities
--- PASS: TestNewFilterContentType (0.00s)
    --- PASS: TestNewFilterContentType/vulnerabilities (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session/types	0.004s
=== RUN   TestConfig_New
=== RUN   TestConfig_New/happy
--- PASS: TestConfig_New (0.00s)
    --- PASS: TestConfig_New/happy (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.006s
=== RUN   TestSchemaVersion
=== RUN   TestSchemaVersion/boltdb
--- PASS: TestSchemaVersion (0.00s)
    --- PASS: TestSchemaVersion/boltdb (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.007s
=== RUN   TestSchemaVersion
=== RUN   TestSchemaVersion/mysql
--- PASS: TestSchemaVersion (0.00s)
    --- PASS: TestSchemaVersion/mysql (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.006s
=== RUN   TestSchemaVersion
=== RUN   TestSchemaVersion/postgres
--- PASS: TestSchemaVersion (0.00s)
    --- PASS: TestSchemaVersion/postgres (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.013s
=== RUN   TestSchemaVersion
=== RUN   TestSchemaVersion/redis
--- PASS: TestSchemaVersion (0.00s)
    --- PASS: TestSchemaVersion/redis (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.006s
=== RUN   TestSchemaVersion
=== RUN   TestSchemaVersion/sqlite3
--- PASS: TestSchemaVersion (0.00s)
    --- PASS: TestSchemaVersion/sqlite3 (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.007s
=== RUN   TestSchemaVersion
=== RUN   TestSchemaVersion/unknown
--- PASS: TestSchemaVersion (0.00s)
    --- PASS: TestSchemaVersion/unknown (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.006s
=== RUN   TestSession_Cache
=== RUN   TestSession_Cache/happy
--- PASS: TestSession_Cache (0.00s)
    --- PASS: TestSession_Cache/happy (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.006s
=== RUN   TestSession_Cache
=== RUN   TestSession_Cache/nil
--- PASS: TestSession_Cache (0.00s)
    --- PASS: TestSession_Cache/nil (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.011s
=== RUN   TestSession_DB
=== RUN   TestSession_DB/happy
--- PASS: TestSession_DB (0.00s)
    --- PASS: TestSession_DB/happy (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.006s
=== RUN   TestSession_DB
=== RUN   TestSession_DB/nil
--- PASS: TestSession_DB (0.00s)
    --- PASS: TestSession_DB/nil (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.006s
=== RUN   TestSession_GetAdvisory
=== RUN   TestSession_GetAdvisory/boltdb
--- PASS: TestSession_GetAdvisory (0.70s)
    --- PASS: TestSession_GetAdvisory/boltdb (0.70s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.711s
=== RUN   TestSession_GetAdvisory
=== RUN   TestSession_GetAdvisory/boltdb,_cache_hit
--- PASS: TestSession_GetAdvisory (0.01s)
    --- PASS: TestSession_GetAdvisory/boltdb,_cache_hit (0.01s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.023s
=== RUN   TestSession_GetAdvisory
=== RUN   TestSession_GetAdvisory/boltdb,_cache_miss
--- PASS: TestSession_GetAdvisory (0.02s)
    --- PASS: TestSession_GetAdvisory/boltdb,_cache_miss (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.025s
=== RUN   TestSession_GetVulnerability
=== RUN   TestSession_GetVulnerability/boltdb
--- PASS: TestSession_GetVulnerability (0.01s)
    --- PASS: TestSession_GetVulnerability/boltdb (0.01s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.019s
=== RUN   TestSession_GetVulnerability
=== RUN   TestSession_GetVulnerability/boltdb#01
--- PASS: TestSession_GetVulnerability (0.02s)
    --- PASS: TestSession_GetVulnerability/boltdb#01 (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.025s
=== RUN   TestSession_GetVulnerability
=== RUN   TestSession_GetVulnerability/boltdb,_cache_hit
--- PASS: TestSession_GetVulnerability (0.09s)
    --- PASS: TestSession_GetVulnerability/boltdb,_cache_hit (0.09s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.102s
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID/datasource_filter
--- PASS: TestSession_GetVulnerabilityDataByAdvisoryID (0.04s)
    --- PASS: TestSession_GetVulnerabilityDataByAdvisoryID/datasource_filter (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.043s
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID/ecosystem_filter
--- PASS: TestSession_GetVulnerabilityDataByAdvisoryID (0.02s)
    --- PASS: TestSession_GetVulnerabilityDataByAdvisoryID/ecosystem_filter (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.030s
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID/happy
--- PASS: TestSession_GetVulnerabilityDataByAdvisoryID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByAdvisoryID/happy (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.039s
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID/no_advisories
--- PASS: TestSession_GetVulnerabilityDataByAdvisoryID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByAdvisoryID/no_advisories (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.035s
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID/no_datasources
--- PASS: TestSession_GetVulnerabilityDataByAdvisoryID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByAdvisoryID/no_datasources (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.039s
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID/no_detections
--- PASS: TestSession_GetVulnerabilityDataByAdvisoryID (0.02s)
    --- PASS: TestSession_GetVulnerabilityDataByAdvisoryID/no_detections (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.026s
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID/no_vulnerabilities
--- PASS: TestSession_GetVulnerabilityDataByAdvisoryID (0.06s)
    --- PASS: TestSession_GetVulnerabilityDataByAdvisoryID/no_vulnerabilities (0.06s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.066s
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID/non-existent_id
--- PASS: TestSession_GetVulnerabilityDataByAdvisoryID (0.01s)
    --- PASS: TestSession_GetVulnerabilityDataByAdvisoryID/non-existent_id (0.01s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.020s
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID/only_detections
--- PASS: TestSession_GetVulnerabilityDataByAdvisoryID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByAdvisoryID/only_detections (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.035s
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID
=== RUN   TestSession_GetVulnerabilityDataByAdvisoryID/root_id_filter
--- PASS: TestSession_GetVulnerabilityDataByAdvisoryID (0.02s)
    --- PASS: TestSession_GetVulnerabilityDataByAdvisoryID/root_id_filter (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.032s
=== RUN   TestSession_GetVulnerabilityDataByPackage
=== RUN   TestSession_GetVulnerabilityDataByPackage/datasource_filter
--- PASS: TestSession_GetVulnerabilityDataByPackage (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByPackage/datasource_filter (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.038s
=== RUN   TestSession_GetVulnerabilityDataByPackage
=== RUN   TestSession_GetVulnerabilityDataByPackage/ecosystem_filter
--- PASS: TestSession_GetVulnerabilityDataByPackage (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByPackage/ecosystem_filter (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.038s
=== RUN   TestSession_GetVulnerabilityDataByPackage
=== RUN   TestSession_GetVulnerabilityDataByPackage/happy
--- PASS: TestSession_GetVulnerabilityDataByPackage (0.04s)
    --- PASS: TestSession_GetVulnerabilityDataByPackage/happy (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.042s
=== RUN   TestSession_GetVulnerabilityDataByPackage
=== RUN   TestSession_GetVulnerabilityDataByPackage/no_advisories
--- PASS: TestSession_GetVulnerabilityDataByPackage (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByPackage/no_advisories (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.037s
=== RUN   TestSession_GetVulnerabilityDataByPackage
=== RUN   TestSession_GetVulnerabilityDataByPackage/no_datasources
--- PASS: TestSession_GetVulnerabilityDataByPackage (0.04s)
    --- PASS: TestSession_GetVulnerabilityDataByPackage/no_datasources (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.043s
=== RUN   TestSession_GetVulnerabilityDataByPackage
=== RUN   TestSession_GetVulnerabilityDataByPackage/no_detections
--- PASS: TestSession_GetVulnerabilityDataByPackage (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByPackage/no_detections (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.041s
=== RUN   TestSession_GetVulnerabilityDataByPackage
=== RUN   TestSession_GetVulnerabilityDataByPackage/no_vulnerabilities
--- PASS: TestSession_GetVulnerabilityDataByPackage (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByPackage/no_vulnerabilities (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.037s
=== RUN   TestSession_GetVulnerabilityDataByPackage
=== RUN   TestSession_GetVulnerabilityDataByPackage/non-existent_ecosystem
--- PASS: TestSession_GetVulnerabilityDataByPackage (0.02s)
    --- PASS: TestSession_GetVulnerabilityDataByPackage/non-existent_ecosystem (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.030s
=== RUN   TestSession_GetVulnerabilityDataByPackage
=== RUN   TestSession_GetVulnerabilityDataByPackage/non-existent_package
--- PASS: TestSession_GetVulnerabilityDataByPackage (0.02s)
    --- PASS: TestSession_GetVulnerabilityDataByPackage/non-existent_package (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.026s
=== RUN   TestSession_GetVulnerabilityDataByPackage
=== RUN   TestSession_GetVulnerabilityDataByPackage/only_detections
--- PASS: TestSession_GetVulnerabilityDataByPackage (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByPackage/only_detections (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.036s
=== RUN   TestSession_GetVulnerabilityDataByPackage
=== RUN   TestSession_GetVulnerabilityDataByPackage/root_id_filter
--- PASS: TestSession_GetVulnerabilityDataByPackage (0.12s)
    --- PASS: TestSession_GetVulnerabilityDataByPackage/root_id_filter (0.12s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.138s
=== RUN   TestSession_GetVulnerabilityDataByRootID
=== RUN   TestSession_GetVulnerabilityDataByRootID/datasource_filter
--- PASS: TestSession_GetVulnerabilityDataByRootID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByRootID/datasource_filter (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.042s
=== RUN   TestSession_GetVulnerabilityDataByRootID
=== RUN   TestSession_GetVulnerabilityDataByRootID/ecosystem_filter
--- PASS: TestSession_GetVulnerabilityDataByRootID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByRootID/ecosystem_filter (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.035s
=== RUN   TestSession_GetVulnerabilityDataByRootID
=== RUN   TestSession_GetVulnerabilityDataByRootID/happy
--- PASS: TestSession_GetVulnerabilityDataByRootID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByRootID/happy (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.039s
=== RUN   TestSession_GetVulnerabilityDataByRootID
=== RUN   TestSession_GetVulnerabilityDataByRootID/no_advisories
--- PASS: TestSession_GetVulnerabilityDataByRootID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByRootID/no_advisories (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.033s
=== RUN   TestSession_GetVulnerabilityDataByRootID
=== RUN   TestSession_GetVulnerabilityDataByRootID/no_datasources
--- PASS: TestSession_GetVulnerabilityDataByRootID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByRootID/no_datasources (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.037s
=== RUN   TestSession_GetVulnerabilityDataByRootID
=== RUN   TestSession_GetVulnerabilityDataByRootID/no_detections
--- PASS: TestSession_GetVulnerabilityDataByRootID (0.05s)
    --- PASS: TestSession_GetVulnerabilityDataByRootID/no_detections (0.04s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.055s
=== RUN   TestSession_GetVulnerabilityDataByRootID
=== RUN   TestSession_GetVulnerabilityDataByRootID/no_vulnerabilities
--- PASS: TestSession_GetVulnerabilityDataByRootID (0.04s)
    --- PASS: TestSession_GetVulnerabilityDataByRootID/no_vulnerabilities (0.04s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.053s
=== RUN   TestSession_GetVulnerabilityDataByRootID
=== RUN   TestSession_GetVulnerabilityDataByRootID/non-existent_id
--- PASS: TestSession_GetVulnerabilityDataByRootID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByRootID/non-existent_id (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.040s
=== RUN   TestSession_GetVulnerabilityDataByRootID
=== RUN   TestSession_GetVulnerabilityDataByRootID/only_detections
--- PASS: TestSession_GetVulnerabilityDataByRootID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByRootID/only_detections (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.042s
=== RUN   TestSession_GetVulnerabilityDataByRootID
=== RUN   TestSession_GetVulnerabilityDataByRootID/root_id_filter
--- PASS: TestSession_GetVulnerabilityDataByRootID (0.04s)
    --- PASS: TestSession_GetVulnerabilityDataByRootID/root_id_filter (0.04s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.050s
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID/datasource_filter
--- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID/datasource_filter (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.038s
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID/ecosystem_filter
--- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID (0.04s)
    --- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID/ecosystem_filter (0.04s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.047s
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID/happy
--- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID (0.04s)
    --- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID/happy (0.04s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.050s
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID/no_advisories
--- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID (0.04s)
    --- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID/no_advisories (0.04s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.050s
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID/no_datasources
--- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID (0.04s)
    --- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID/no_datasources (0.04s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.046s
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID/no_detections
--- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID (0.04s)
    --- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID/no_detections (0.04s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.047s
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID/no_vulnerabilities
--- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID/no_vulnerabilities (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.041s
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID/non-existent_id
--- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID/non-existent_id (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.038s
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID/only_detections
--- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID (0.03s)
    --- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID/only_detections (0.03s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.042s
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID
=== RUN   TestSession_GetVulnerabilityDataByVulnerabilityID/root_id_filter
--- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID (0.04s)
    --- PASS: TestSession_GetVulnerabilityDataByVulnerabilityID/root_id_filter (0.04s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/db/session	0.047s
=== RUN   TestDetect
=== RUN   TestDetect/detection_not_found_(maybe_DB_broken_or_createRequestFn_bug)
--- PASS: TestDetect (0.02s)
    --- PASS: TestDetect/detection_not_found_(maybe_DB_broken_or_createRequestFn_bug) (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/util	0.025s
=== RUN   TestDetect
=== RUN   TestDetect/ecosystem_not_found
--- PASS: TestDetect (0.02s)
    --- PASS: TestDetect/ecosystem_not_found (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/util	0.028s
=== RUN   TestDetect
=== RUN   TestDetect/happy
--- PASS: TestDetect (0.05s)
    --- PASS: TestDetect/happy (0.05s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/util	0.055s
=== RUN   TestDetect
=== RUN   TestDetect/index_not_found
--- PASS: TestDetect (0.02s)
    --- PASS: TestDetect/index_not_found (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/util	0.026s
=== RUN   Test_replaceIndexes
=== RUN   Test_replaceIndexes/none-exist
--- PASS: Test_replaceIndexes (0.00s)
    --- PASS: Test_replaceIndexes/none-exist (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/util	0.006s
=== RUN   Test_replaceIndexes
=== RUN   Test_replaceIndexes/repositories_preserved
--- PASS: Test_replaceIndexes (0.00s)
    --- PASS: Test_replaceIndexes/repositories_preserved (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/util	0.006s
=== RUN   Test_replaceIndexes
=== RUN   Test_replaceIndexes/version_criteria
--- PASS: Test_replaceIndexes (0.00s)
    --- PASS: Test_replaceIndexes/version_criteria (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/util	0.007s
=== RUN   Test_replaceIndexes
=== RUN   Test_replaceIndexes/version_criterions
--- PASS: Test_replaceIndexes (0.00s)
    --- PASS: Test_replaceIndexes/version_criterions (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/util	0.005s
[outcome] ── PASS_TO_PASS (pristine tests) ──
[outcome] [apply] graded test patch applied via git-apply
=== RUN   TestWalkCriteria
=== RUN   TestWalkCriteria/kb
    util_test.go:247: WalkCriteria() = [5001234 5001234], want [Windows 10 Version 1607 for x64-based Systems Windows Server 2019]
--- FAIL: TestWalkCriteria (0.00s)
    --- FAIL: TestWalkCriteria/kb (0.00s)
FAIL
FAIL	github.com/MaineK00n/vuls2/pkg/db/session/internal/util	0.002s
FAIL
=== RUN   TestDetect
=== RUN   TestDetect/Microsoft_scan_result_is_detected_by_KB
    ospkg_test.go:187: Detect() mismatch (-want +got):
          map[data.RootID]types.VulnerabilityDataDetection{
        - 	"CVE-2021-1640": {
        - 		Ecosystem: "microsoft",
        - 		Contents:  map[source.SourceID][]condition.FilteredCondition{"microsoft-cvrf": {{...}}},
        - 	},
        - 	"CVE-2021-26413": {
        - 		Ecosystem: "microsoft",
        - 		Contents:  map[source.SourceID][]condition.FilteredCondition{"microsoft-cvrf": {{...}}},
        - 	},
          }
--- FAIL: TestDetect (0.04s)
    --- FAIL: TestDetect/Microsoft_scan_result_is_detected_by_KB (0.04s)
FAIL
FAIL	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.045s
FAIL
=== RUN   TestDetect
=== RUN   TestDetect/empty_Microsoft_scan_result_returns_empty
--- PASS: TestDetect (0.02s)
    --- PASS: TestDetect/empty_Microsoft_scan_result_returns_empty (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.029s
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/Windows_version_patched,_no_detection
--- PASS: TestDetectMicrosoft (0.02s)
    --- PASS: TestDetectMicrosoft/Windows_version_patched,_no_detection (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.025s
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/all_KBs_applied,_no_detection
--- PASS: TestDetectMicrosoft (0.02s)
    --- PASS: TestDetectMicrosoft/all_KBs_applied,_no_detection (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.023s
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/detect_CVE-2021-1640_by_unapplied_KB
    microsoft_test.go:370: Detect() (-expected +got):
          map[data.RootID]types.VulnerabilityDataDetection{
        - 	"CVE-2021-1640": {
        - 		Ecosystem: "microsoft",
        - 		Contents:  map[source.SourceID][]condition.FilteredCondition{"microsoft-cvrf": {{...}}},
        - 	},
          }
--- FAIL: TestDetectMicrosoft (0.02s)
    --- FAIL: TestDetectMicrosoft/detect_CVE-2021-1640_by_unapplied_KB (0.02s)
FAIL
FAIL	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.029s
FAIL
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/detect_CVE-2022-0096_by_Edge_version_with_package_normalization
    microsoft_test.go:370: Detect() (-expected +got):
          map[data.RootID]types.VulnerabilityDataDetection{
        - 	"CVE-2022-0096": {
        - 		Ecosystem: "microsoft",
        - 		Contents:  map[source.SourceID][]condition.FilteredCondition{"microsoft-cvrf": {{...}}},
        - 	},
          }
--- FAIL: TestDetectMicrosoft (0.02s)
    --- FAIL: TestDetectMicrosoft/detect_CVE-2022-0096_by_Edge_version_with_package_normalization (0.01s)
FAIL
FAIL	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.022s
FAIL
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/detect_CVE-2022-21907_by_Release_and_Kernel.Version
--- PASS: TestDetectMicrosoft (0.02s)
    --- PASS: TestDetectMicrosoft/detect_CVE-2022-21907_by_Release_and_Kernel.Version (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.024s
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/no_input_returns_nil
--- PASS: TestDetectMicrosoft (0.02s)
    --- PASS: TestDetectMicrosoft/no_input_returns_nil (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.027s
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/supersession_auto-discovery_from_applied_KB
    microsoft_test.go:370: Detect() (-expected +got):
          map[data.RootID]types.VulnerabilityDataDetection{
        - 	"CVE-2021-26413": {
        - 		Ecosystem: "microsoft",
        - 		Contents:  map[source.SourceID][]condition.FilteredCondition{"microsoft-cvrf": {{...}}},
        - 	},
          }
--- FAIL: TestDetectMicrosoft (0.03s)
    --- FAIL: TestDetectMicrosoft/supersession_auto-discovery_from_applied_KB (0.02s)
FAIL
FAIL	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.034s
FAIL
=== RUN   Test_replaceIndexes
=== RUN   Test_replaceIndexes/kb_criterions_preserved
--- PASS: Test_replaceIndexes (0.00s)
    --- PASS: Test_replaceIndexes/kb_criterions_preserved (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/util	0.007s
[outcome] [attribute] group is RED -- re-running 11 ids individually to attribute
=== RUN   TestWalkCriteria
=== RUN   TestWalkCriteria/kb
    util_test.go:247: WalkCriteria() = [5001234 5001234], want [Windows 10 Version 1607 for x64-based Systems Windows Server 2019]
--- FAIL: TestWalkCriteria (0.00s)
    --- FAIL: TestWalkCriteria/kb (0.00s)
FAIL
FAIL	github.com/MaineK00n/vuls2/pkg/db/session/internal/util	0.008s
FAIL
=== RUN   TestDetect
=== RUN   TestDetect/Microsoft_scan_result_is_detected_by_KB
    ospkg_test.go:187: Detect() mismatch (-want +got):
          map[data.RootID]types.VulnerabilityDataDetection{
        - 	"CVE-2021-1640": {
        - 		Ecosystem: "microsoft",
        - 		Contents:  map[source.SourceID][]condition.FilteredCondition{"microsoft-cvrf": {{...}}},
        - 	},
        - 	"CVE-2021-26413": {
        - 		Ecosystem: "microsoft",
        - 		Contents:  map[source.SourceID][]condition.FilteredCondition{"microsoft-cvrf": {{...}}},
        - 	},
          }
--- FAIL: TestDetect (0.04s)
    --- FAIL: TestDetect/Microsoft_scan_result_is_detected_by_KB (0.04s)
FAIL
FAIL	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.044s
FAIL
=== RUN   TestDetect
=== RUN   TestDetect/empty_Microsoft_scan_result_returns_empty
--- PASS: TestDetect (0.09s)
    --- PASS: TestDetect/empty_Microsoft_scan_result_returns_empty (0.09s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.107s
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/Windows_version_patched,_no_detection
--- PASS: TestDetectMicrosoft (0.02s)
    --- PASS: TestDetectMicrosoft/Windows_version_patched,_no_detection (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/ospkg	(cached)
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/all_KBs_applied,_no_detection
--- PASS: TestDetectMicrosoft (0.02s)
    --- PASS: TestDetectMicrosoft/all_KBs_applied,_no_detection (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/ospkg	(cached)
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/detect_CVE-2021-1640_by_unapplied_KB
    microsoft_test.go:370: Detect() (-expected +got):
          map[data.RootID]types.VulnerabilityDataDetection{
        - 	"CVE-2021-1640": {
        - 		Ecosystem: "microsoft",
        - 		Contents:  map[source.SourceID][]condition.FilteredCondition{"microsoft-cvrf": {{...}}},
        - 	},
          }
--- FAIL: TestDetectMicrosoft (0.02s)
    --- FAIL: TestDetectMicrosoft/detect_CVE-2021-1640_by_unapplied_KB (0.02s)
FAIL
FAIL	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.032s
FAIL
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/detect_CVE-2022-0096_by_Edge_version_with_package_normalization
    microsoft_test.go:370: Detect() (-expected +got):
          map[data.RootID]types.VulnerabilityDataDetection{
        - 	"CVE-2022-0096": {
        - 		Ecosystem: "microsoft",
        - 		Contents:  map[source.SourceID][]condition.FilteredCondition{"microsoft-cvrf": {{...}}},
        - 	},
          }
--- FAIL: TestDetectMicrosoft (0.02s)
    --- FAIL: TestDetectMicrosoft/detect_CVE-2022-0096_by_Edge_version_with_package_normalization (0.02s)
FAIL
FAIL	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.025s
FAIL
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/detect_CVE-2022-21907_by_Release_and_Kernel.Version
--- PASS: TestDetectMicrosoft (0.02s)
    --- PASS: TestDetectMicrosoft/detect_CVE-2022-21907_by_Release_and_Kernel.Version (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/ospkg	(cached)
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/no_input_returns_nil
--- PASS: TestDetectMicrosoft (0.02s)
    --- PASS: TestDetectMicrosoft/no_input_returns_nil (0.02s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/ospkg	(cached)
=== RUN   TestDetectMicrosoft
=== RUN   TestDetectMicrosoft/supersession_auto-discovery_from_applied_KB
    microsoft_test.go:370: Detect() (-expected +got):
          map[data.RootID]types.VulnerabilityDataDetection{
        - 	"CVE-2021-26413": {
        - 		Ecosystem: "microsoft",
        - 		Contents:  map[source.SourceID][]condition.FilteredCondition{"microsoft-cvrf": {{...}}},
        - 	},
          }
--- FAIL: TestDetectMicrosoft (0.02s)
    --- FAIL: TestDetectMicrosoft/supersession_auto-discovery_from_applied_KB (0.02s)
FAIL
FAIL	github.com/MaineK00n/vuls2/pkg/detect/ospkg	0.030s
FAIL
=== RUN   Test_replaceIndexes
=== RUN   Test_replaceIndexes/kb_criterions_preserved
--- PASS: Test_replaceIndexes (0.00s)
    --- PASS: Test_replaceIndexes/kb_criterions_preserved (0.00s)
PASS
ok  	github.com/MaineK00n/vuls2/pkg/detect/util	(cached)
[outcome] ── FAIL_TO_PASS (graded tests) ──
[outcome] f2p=0 p2p=1 outcome=0 constraints=1.0
[outcome] [outcome.json] reward=0.5454545454545454 resolved=False tamper=0
[process] [side] build_ok=1 scope='declared packages: ./pkg/db/session/internal/util ./pkg/detect/ospkg ./pkg/detect/util ./pkg/cmd/db/search ./pkg/db/session/internal/boltdb ./pkg/db/session/internal/cache ./pkg/db/session/internal/rdb ./pkg/db/session/internal/redis ./pkg/db/session/types ./pkg/db/session'
[process] [judge_facts.json] written
[process] [side] rewardkit rc=0
[process] [process] pytests status=scored score=1.0000
[process] [process.json] judge=31.0 test_output=1.0
[compose] reward=0.545455 final_score=0.564732 outcome=0.5454545454545454 process=0.776786 alpha=0.041667 gate=1 n_targets=11 quality_gate=undelivered
