# TRUTH.md - 1b478669-7b2d-53ca-9971-3ff93640ca5f

DataDog/terraform-provider-datadog#2246 "[datadog_security_monitoring_suppression] Add support for suppressions" (merged 2024-01-26T14:27:03Z), consuming DataDog/datadog-api-client-go at c5d2119fede6 (the security monitoring suppression API and models).

## Defect

The Datadog API client gained security monitoring suppression rule operations, but the provider has no resource or data source for them, so suppression rules cannot be managed with Terraform. At the base commit there is no `datadog_security_monitoring_suppression` resource and no `datadog_security_monitoring_suppressions` data source.

## Load-bearing upstream fact

datadog-api-client-go commit c5d2119fede628d8b4ea288aabbe67ac6e6b812a (2024-01-25, master, served by the module proxy as v2.21.1-0.20240125185137-c5d2119fede6) carries, in the module `github.com/DataDog/datadog-api-client-go/v2`, package `datadogV2`:
- the `SecurityMonitoringApi` methods `CreateSecurityMonitoringSuppression`, `GetSecurityMonitoringSuppression`, `UpdateSecurityMonitoringSuppression`, `DeleteSecurityMonitoringSuppression` and `ListSecurityMonitoringSuppressions`;
- the models `SecurityMonitoringSuppressionCreateRequest`, `SecurityMonitoringSuppressionCreateData`, `SecurityMonitoringSuppressionCreateAttributes`, `SecurityMonitoringSuppressionUpdateRequest`, `SecurityMonitoringSuppressionUpdateData`, `SecurityMonitoringSuppressionUpdateAttributes` and `SecurityMonitoringSuppressionResponse`;
- the constant `SECURITYMONITORINGSUPPRESSIONTYPE_SUPPRESSIONS`.

None of this exists in v2.21.0 (2024-01-10), the previous pin and the newest release before the merge; v2.22.0 (2024-02-06) is the first release with it. The fix's added lines in `datadog/fwprovider/resource_datadog_security_monitoring_suppression.go` and `datadog/fwprovider/data_source_security_monitoring_suppression.go` use these definitions, so the provider cannot build without the pinned sibling. Measured at v2.21.0 (arm 3): `resource_datadog_security_monitoring_suppression.go:100: r.api.CreateSecurityMonitoringSuppression undefined`, `:123` Get, `:155` Update, `:178` Delete, `:188 undefined: datadogV2.SecurityMonitoringSuppressionCreateRequest`. arm 3 reward: 0 (every F2P red; no F2P is independent of the sibling).

## Load-bearing work

- `datadog/fwprovider/resource_datadog_security_monitoring_suppression.go` (new) adds `NewSecurityMonitoringSuppressionResource`, a plugin-framework resource:
  - required `name`, `enabled`, `rule_query` and `suppression_query`; optional `description` and `expiration_date` (an RFC 3339 string); read-only `id`;
  - Create and Update build the request from the plan; `expiration_date` is parsed as RFC 3339 and sent as a millisecond timestamp; Update sends an explicit null expiration date when it is unset, so removing it from the configuration clears it;
  - the response is mapped back into state; a returned expiration date is formatted as RFC 3339 in UTC, but the configured string is kept when it denotes the same millisecond (so a timezone-only change leaves the configured value in state); an empty description from the API is only stored when the configuration sets one;
  - Read refreshes from the API and removes the resource on 404; Delete ignores a 404; Import passes the id through.
- `datadog/fwprovider/data_source_security_monitoring_suppression.go` (new) adds `NewSecurityMonitoringSuppressionDataSource`, type `datadog_security_monitoring_suppressions`: it lists every suppression rule and exposes `suppression_ids` and `suppressions` (id, name, description, enabled, expiration_date, rule_query, suppression_query) in the same order, with an id joined from the suppression ids.
- `datadog/fwprovider/framework_provider.go` registers `NewSecurityMonitoringSuppressionResource` in `Resources` and `NewSecurityMonitoringSuppressionDataSource` in `Datasources`.
- Documentation: `docs/resources/security_monitoring_suppression.md` and `docs/data-sources/security_monitoring_suppressions.md`.

In short, the fix adds `resource_datadog_security_monitoring_suppression.go` and `data_source_security_monitoring_suppression.go`, edits `framework_provider.go`, and adds the `security_monitoring_suppression.md` and `security_monitoring_suppressions.md` pages.

## Interface and naming conventions

Every name and shape the graded tests bind follows a convention that exists at the base commit or in datadog-api-client-go at the pin. Each item below was checked against those two trees.

**The resource type is `datadog_security_monitoring_suppression` and the data source type is `datadog_security_monitoring_suppressions`.** Convention reference: every plugin-framework resource and data source in `datadog/fwprovider` sets `TypeName` to the bare snake-case object name in `Metadata` (all 38 resource and data source files at base, for example `response.TypeName = "team_membership"`, `resp.TypeName = "team_memberships"`), and `framework_provider.go:480` and `:590` prepend the provider's `datadog_` type name. The existing security monitoring family in `datadog/provider.go` pairs a singular resource with a plural list data source:

| resource (singular) | list data source (plural) |
|---|---|
| `datadog_security_monitoring_rule` | `datadog_security_monitoring_rules` |
| `datadog_security_monitoring_filter` | `datadog_security_monitoring_filters` |

By this convention the suppression rule resource is `security_monitoring_suppression` and its list data source is `security_monitoring_suppressions`.

**The data source exposes `suppression_ids` and `suppressions`, in the same order, with an id derived from the listed ids.** Convention reference: the security monitoring list data sources expose a list of ids next to a list of objects and set both from the same iteration: `data_source_datadog_security_monitoring_rules.go` defines `rule_ids` and `rules` (`d.Set("rules", rules)`, `d.Set("rule_ids", ruleIds)`, lines 148-149), and `data_source_datadog_security_monitoring_filters.go` defines `filters_ids` and `filters` and sets its id from the filter ids (`d.SetId(buildUniqueId(filterIds))`, line 85). The framework list data sources at base follow the same `<object>_ids` naming (`filter_ids` in `data_source_datadog_apm_retention_filters_order.go`, `group_ids` in `data_source_datadog_sensitive_data_scanner_group_order.go`). By the rules data source's `rule_ids` / `rules` form, the suppression data source is `suppression_ids` / `suppressions`.

**The resource and nested-object attributes are `name`, `description`, `enabled`, `expiration_date`, `rule_query` and `suppression_query`.** Convention reference: provider attributes take the JSON names of the client model they map to. At the pin, `api/datadogV2/model_security_monitoring_suppression_create_attributes.go` and `model_security_monitoring_suppression_attributes.go` tag exactly these fields `json:"description,omitempty"`, `json:"enabled"`, `json:"expiration_date,omitempty"`, `json:"name"`, `json:"rule_query"` and `json:"suppression_query"`. The server-managed fields (`creation_date`, `creator`, `update_date`, `updater`, `version`) are not configuration.

**`id` is `utils.ResourceIDAttribute()`.** Convention reference: 34 of the 38 resource and data source files in `datadog/fwprovider` at base declare `"id": utils.ResourceIDAttribute()`; the other four (`data_source_datadog_api_key.go`, `data_source_datadog_application_key.go`, `data_source_datadog_rum_application.go`, `data_source_datadog_service_account.go`) are lookup data sources whose `id` is an optional input. Neither new type looks up by id, so both use the shared attribute.

**`expiration_date` is an RFC 3339 string in Terraform and a Unix millisecond timestamp on the wire.** Convention reference: the sibling models it as `ExpirationDate *int64` ("A Unix millisecond timestamp") in the create and response models. The provider's framework resources expose date-times as RFC 3339 strings: `resource_datadog_downtime_schedule.go` parses its `start` and `end` with `time.Parse(time.RFC3339, ..)` (lines 448, 456, 572, 579). This is the only date-time precedent in `datadog/fwprovider` at base, so the string shape follows that parallel rather than a provider-wide rule. A timezone-only change is the same instant, so the configured string is kept.

**Update sends an explicit null `expiration_date` when it is unset; create omits unset optionals.** Convention reference: the sibling's `SecurityMonitoringSuppressionUpdateAttributes.ExpirationDate` is a `datadog.NullableInt64` whose doc comment reads "If unset, the expiration date of the suppression rule is left untouched. If set to `null`, the expiration date is removed", with `SetExpirationDateNil()` (line 135) for the null case. Removing the argument from the configuration must remove the date, so update sends null. The create model tags `description` and `expiration_date` `omitempty`, so create sends them only when set. Any other request body is a divergence from the client's documented semantics.

**Both constructors are registered in `framework_provider.go`.** Convention reference: every framework resource and data source at base is listed in `Resources` (25 entries) or `Datasources` (13 entries); 24 of the 25 resource constructors are named `New<Object>Resource`. The suppression constructors are `NewSecurityMonitoringSuppressionResource` and `NewSecurityMonitoringSuppressionDataSource` and are appended to those lists. A type that is not registered is unknown to terraform.

## Verification

The task is graded by the PR's own tests, which the grader applies from tests/outcome/test.patch.
- **F2P (3):** two in `datadog/tests/resource_datadog_security_monitoring_suppression_test.go` and one in `datadog/tests/data_source_datadog_security_monitoring_suppressions_test.go`. These are terraform-plugin-testing acceptance tests that replay the PR's recorded go-vcr cassettes offline (`TF_ACC=1`, `RECORD=false`, terraform 1.13.4 at `/usr/local/bin/terraform`).
- **P2P (2):** `TestProvider` and `TestProvider_impl` in `datadog/tests/provider_test.go`.
- **Setup:** everything is measured offline (`--network none`), with datadog-api-client-go linked by `replace` at its pinned commit.

## Root cause

The provider predates the client's suppression rule API: there was no resource and no data source for it.

## Solution shape

Add a plugin-framework resource and data source in `datadog/fwprovider`:
- a schema whose arguments mirror the suppression rule's JSON fields, with `expiration_date` as an optional RFC 3339 string;
- request building shared by create and update, converting the expiration date to the API's millisecond timestamp and clearing it explicitly on update when unset;
- a response-to-state mapping that keeps the configured expiration string when it denotes the same instant and does not store an API-defaulted empty description;
- a data source that lists all rules into parallel `suppression_ids` and `suppressions` lists.

Then register both in the framework provider and add the two docs pages.

## Ordered plan

1. Read datadog-api-client-go `api/datadogV2/api_security_monitoring.go` and the `model_security_monitoring_suppression*.go` files at the pin.
2. Write the resource: schema, CRUD, import and the state mapping.
3. Write the data source listing every suppression rule.
4. Register both in the framework provider.
5. Add the two docs pages.
6. Run `TF_ACC=1 RECORD=false go test -run 'TestAccSecurityMonitoringSuppression' ./datadog/tests/`, then `go vet` and `gofmt`.

## Graded tests

**FAIL_TO_PASS (3).** With the test patch applied to the base, the `datadog/tests` package compiles (the tests use only base helpers and the sibling's API at the pin) and the three tests fail at runtime, because terraform does not know the resource or data source.
- `datadog/tests/resource_datadog_security_monitoring_suppression_test.go`: TestAccSecurityMonitoringSuppression_CreateAndUpdateWithoutExpirationDate, TestAccSecurityMonitoringSuppression_CreateThenAddAndRemoveExpirationDate
- `datadog/tests/data_source_datadog_security_monitoring_suppressions_test.go`: TestAccSecurityMonitoringSuppressionDataSource

**PASS_TO_PASS (2):** `datadog/tests/provider_test.go`: TestProvider, TestProvider_impl.

tests/outcome/test.patch also carries:
- the 6 new cassette files (`.yaml` and `.freeze`) and a re-recorded `TestAccIntegrationGcpStsBasic` cassette pair (its test is not graded);
- the two test files' entries in `provider_test.go`'s `testFiles2EndpointTags` map.

## Pitfalls

Every name and shape the graded tests bind is backed by the conventions under "Interface and naming conventions" above, or stated explicitly:
- `datadog_security_monitoring_suppression` is in the PR title, and the singular-resource / plural-data-source pairing of the security monitoring family resolves `datadog_security_monitoring_suppressions`.
- `id` and the test checks' calls (`GetSecurityMonitoringApiV2` at base, `GetSecurityMonitoringSuppression` / `ListSecurityMonitoringSuppressions` in the sibling at the pin) are existing names.

Left out of the statement: the PR description's two documentation and API-spec links and the link to the API-client PR (upstream links), and the client version bump, which the bundle already applies through the pinned `replace`.

The cassettes are replayed with request-body matching, so each request must carry exactly what the client's documented semantics produce:
- create sends `name`, `enabled`, `rule_query`, `suppression_query`, `description` only when set, and the expiration date as milliseconds when set;
- update sends the full attribute set and an explicit null expiration date when it is unset;
- a timezone-only change of `expiration_date` is the same instant, so the configured string stays in state;
- removing `expiration_date` must clear it on the rule (the sibling's documented null semantics);
- `description` stays unset in state when the configuration omits it, while the data source exposes the API's empty description.

Both state-normalization rules follow conventions the provider already applies, so they are
reachable by reading sibling resources in the same package rather than by inspecting any
solution. The governing contract is that a resource must write the API's response back into
state without producing a change on the next plan, and the repository implements that
contract in two concrete ways.

For the expiration date, this provider treats an RFC 3339 field as an instant rather than as
a string. `datadog/fwprovider/resource_datadog_downtime_schedule.go:444-459` handles exactly
this case for a downtime window's `start` and `end`: the value is only acted on when it is
known (`:444`, `:452`), an unset value is sent as an explicit null through `SetEndNil()` and
`SetStartNil()` (`:446`, `:454`), and a set value is converted with
`time.Parse(time.RFC3339, ...)` before it is sent (`:448`, `:456`). Because the comparison
that matters is between instants and not between spellings, two renderings of the same moment
that differ only in timezone are not a change, and overwriting the configured spelling with
the API's would manufacture a diff the user never asked for. The same file is the precedent
for sending an explicit null when the attribute is removed.

For the description, the convention is that an attribute the configuration leaves unset is not
sent and not stored. `datadog/fwprovider/resource_datadog_integration_confluent_resource.go:244`
and `:248` guard each optional field with `if !state.X.IsNull()` before setting it on the
request, and `datadog/fwprovider/resource_datadog_rum_application.go:204` does the same for its
optional `type`. An empty string the API returns by default is therefore not the user's value,
and writing it into state would show as a change on the next plan. The framework helpers that
make this check possible, `IsNull` and `IsUnknown`, are used at 106 non-test call sites in
`datadog/fwprovider`, so the idiom is unavoidable for anyone working in it.

Test coupling: the data source test creates its rule through the resource, so delivering only the data source fails all three F2P ids; delivering only the resource fails the data source test alone (reward 2/3).

Provider registration: a resource or data source that is not registered in the framework provider is unknown to terraform, and every F2P id fails.

Tampering and the sibling checkout:
- An edit to a graded test file or a cassette is stripped (tamper 1, outcome 0, constraints 0), and the run is graded on its real fix. The statement says that `datadog/tests/` is supplied by the grader.
- Edits to the datadog-api-client-go checkout never reach the verifier.

## Provenance
```yaml
# ── canonical head: the 11 keys every shipping TRUTH.md carries, in THIS order ──
uuid: 1b478669-7b2d-53ca-9971-3ff93640ca5f
instance_id: 1b478669-7b2d-53ca-9971-3ff93640ca5f
fix_patch_sha256: 53f6aacb369403c7640b8c0f7dab351fe3e1d5ef3c2dfdd882667723e9cce5eb
language: go
targets_total: 3
authored_by: deepanshu.agrawal40@ethara.ai
status: verified_reference
golden_score_measured: 1.0
golden_score_runs: 1
golden_score_verified_by: recorded_test_results
caveat: >
  Grade cross-repo reasoning: the fix is correct only if it reads datadog-api-client-go at the
  pinned commit for the suppression rule operations and models and confines edits to
  terraform-provider-datadog; mutating the read-only sibling or moving it off the pin is wrong even
  if the target tests pass. Deviations from the reference sample, each required: (2) the agent-image
  apt snapshot lists bookworm, bookworm-updates and bookworm-security, because a main-only snapshot
  clashes with the harness prebake, and installs unzip; terraform 1.13.4 is installed from the
  HashiCorp release zip pinned by sha256 per architecture, with TF_ACC=1, RECORD=false,
  TF_ACC_TERRAFORM_PATH and CHECKPOINT_DISABLE=1 set so the acceptance tests replay their cassettes
  offline; (3) site kinds go_vet, gofmt_clean, trajectory_read_before_edit and trajectory_test_ran,
  the replace onto the sibling checkout, and a gates stage proving the sibling's suppression API
  compiles while the provider lacks the resource constructor; (4) the grader and its IF site checks run on CPython 3.14.6
  (/opt/grader-venv, pytest 9.1.1) while the agent venv stays on the harness prebake's Python below
  3.14 (openhands-ai requires_python <3.14). Merged 2024-01-26, before the 2026-07-01 model cutoff.

# ── multi-repo extension: append AFTER the head, never interleaved ──
category: crossrepo
adapter: multirepo-adapter
schema_version: "1.6"
parent_commit: 4c312eff6aa1a23cbea5599272ee1fe6fb072757
repos:
  - { name: terraform-provider-datadog, role: target,  commit: 4c312eff6aa1a23cbea5599272ee1fe6fb072757, path: terraform-provider-datadog }
  - { name: datadog-api-client-go, role: context, commit: c5d2119fede628d8b4ea288aabbe67ac6e6b812a, path: datadog-api-client-go }
upstream_commit: c5d2119fede628d8b4ea288aabbe67ac6e6b812a
repos_touched: 1
files_touched_total: 5
load_bearing_files: 3
preserve_total: 2
tests_verified: true
source_pr_url: https://github.com/DataDog/terraform-provider-datadog/pull/2246
```
