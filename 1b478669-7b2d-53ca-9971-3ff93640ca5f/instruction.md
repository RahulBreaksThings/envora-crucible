# Manage Datadog security monitoring suppression rules with a `datadog_security_monitoring_suppression` resource

## Description

Datadog security monitoring suppression rules keep matching security signals
from being generated. The Datadog Go API client in
`DataDog/datadog-api-client-go` now has operations to create, read, update,
delete and list suppression rules in its `datadogV2` package, but this
Terraform provider has no support for suppression rules, so they can only be
managed by hand. Add Terraform support for suppression rules to the provider's
plugin-framework provider.

## Expected Behavior

- A `datadog_security_monitoring_suppression` resource manages one suppression
  rule through its whole lifecycle, with its arguments mirroring the
  suppression rule's fields in the API client.
- A data source lists the existing suppression rules so they can be used in
  other resources.
- Document the resource in `docs/resources/security_monitoring_suppression.md`
  and the data source in
  `docs/data-sources/security_monitoring_suppressions.md`.

### Required interface

- The resource's `expiration_date` argument is an optional string holding an
  RFC 3339 timestamp.
- The data source is `datadog_security_monitoring_suppressions`. It takes no
  arguments and exposes two read-only lists: `suppression_ids`, the ids of all
  suppression rules, and `suppressions`, one object per suppression rule in the
  same order as `suppression_ids`, carrying the rule's `id` and the same
  attributes as the resource.

The suppression rule operations and models are defined in the read-only
reference repository `DataDog/datadog-api-client-go` at its pinned, unreleased
commit. Read its suppression rule API before you change the provider, to build
against the exact definitions the provider depends on. The module is already
required by this repository's `go.mod` at that commit and resolved from that
checkout.

Keep every Go file you change `gofmt`-formatted and `go vet` clean, and run the
tests of the packages you change before you finish.

The repository is at `terraform-provider-datadog`, checked out at commit
`4c312eff6aa1a23cbea5599272ee1fe6fb072757`.

---

## Workspace

The following repositories are pre-installed in your workspace and available for import:

| Repository | Path |
|---|---|
| `DataDog/terraform-provider-datadog` | `terraform-provider-datadog` |
| `DataDog/datadog-api-client-go` | `datadog-api-client-go` |

Consult `datadog-api-client-go` to determine the exact definitions the target expects. Do not modify anything under that checkout, and do not edit tests or fixtures.

Everything under `terraform-provider-datadog/datadog/tests/`, including the acceptance-test registry in `datadog/tests/provider_test.go`, is supplied by the grader and replaced at grading time. Do not modify any file in that directory; new acceptance tests are registered there for you.
