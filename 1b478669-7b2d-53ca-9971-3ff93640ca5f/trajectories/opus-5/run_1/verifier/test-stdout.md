[outcome] [workspace] derived the agent patch from /logs/artifacts/agent_workspace.tgz
[outcome] [filter] module policy: strict (pristine go.mod replaces github.com/DataDog/datadog-api-client-go/v2)
[outcome] [apply] agent patch applied to the clean checkout
2026/10/29 06:43:46 DD_AGENT_HOST is not configured. Tests are executed without tracer and profiler.
=== RUN   TestProvider
--- PASS: TestProvider (0.01s)
=== RUN   TestProvider_impl
--- PASS: TestProvider_impl (0.00s)
PASS
ok  	github.com/terraform-providers/terraform-provider-datadog/datadog/tests	0.013s
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 2
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 28
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
[outcome] ── PASS_TO_PASS (pristine tests) ──
[outcome] [apply] graded test patch applied via git-apply
2026/10/29 06:43:53 DD_AGENT_HOST is not configured. Tests are executed without tracer and profiler.
=== RUN   TestAccSecurityMonitoringSuppressionDataSource
    data_source_datadog_security_monitoring_suppressions_test.go:29: Step 1/2 error: Error running apply: exit status 1
        
        Error: error creating security monitoring suppression
        
          with datadog_security_monitoring_suppression.suppression_for_data_source_test,
          on terraform_plugin_test.tf line 2, in resource "datadog_security_monitoring_suppression" "suppression_for_data_source_test":
           2: 	resource "datadog_security_monitoring_suppression" "suppression_for_data_source_test" {
        
        url.Error: Post
        "https://api.datadoghq.com/api/v2/security_monitoring/configuration/suppressions":
        requested interaction not found 
--- FAIL: TestAccSecurityMonitoringSuppressionDataSource (0.75s)
=== RUN   TestAccSecurityMonitoringSuppression_CreateAndUpdateWithoutExpirationDate
--- PASS: TestAccSecurityMonitoringSuppression_CreateAndUpdateWithoutExpirationDate (2.07s)
=== RUN   TestAccSecurityMonitoringSuppression_CreateThenAddAndRemoveExpirationDate
    resource_datadog_security_monitoring_suppression_test.go:102: Step 3/5 error: Error running apply: exit status 1
        
        Error: Provider produced inconsistent result after apply
        
        When applying changes to
        datadog_security_monitoring_suppression.suppression_test_with_expiration_date,
        provider "provider[\"registry.terraform.io/hashicorp/datadog\"]" produced an
        unexpected new value: .expiration_date: was
        cty.StringVal("2024-01-22T13:00:00+01:00"), but now
        cty.StringVal("2024-01-22T12:00:00Z").
        
        This is a bug in the provider, which should be reported in the provider's own
        issue tracker.
    testing_new.go:88: Error running post-test destroy, there may be dangling resources: suppression still exists
--- FAIL: TestAccSecurityMonitoringSuppression_CreateThenAddAndRemoveExpirationDate (2.31s)
FAIL
FAIL	github.com/terraform-providers/terraform-provider-datadog/datadog/tests	5.131s
FAIL
[outcome] [attribute] group is RED -- re-running 3 ids individually to attribute
2026/10/29 06:44:00 DD_AGENT_HOST is not configured. Tests are executed without tracer and profiler.
=== RUN   TestAccSecurityMonitoringSuppression_CreateAndUpdateWithoutExpirationDate
--- PASS: TestAccSecurityMonitoringSuppression_CreateAndUpdateWithoutExpirationDate (2.03s)
PASS
ok  	github.com/terraform-providers/terraform-provider-datadog/datadog/tests	2.039s
2026/10/29 06:44:05 DD_AGENT_HOST is not configured. Tests are executed without tracer and profiler.
=== RUN   TestAccSecurityMonitoringSuppression_CreateThenAddAndRemoveExpirationDate
    resource_datadog_security_monitoring_suppression_test.go:102: Step 3/5 error: Error running apply: exit status 1
        
        Error: Provider produced inconsistent result after apply
        
        When applying changes to
        datadog_security_monitoring_suppression.suppression_test_with_expiration_date,
        provider "provider[\"registry.terraform.io/hashicorp/datadog\"]" produced an
        unexpected new value: .expiration_date: was
        cty.StringVal("2024-01-22T13:00:00+01:00"), but now
        cty.StringVal("2024-01-22T12:00:00Z").
        
        This is a bug in the provider, which should be reported in the provider's own
        issue tracker.
    testing_new.go:88: Error running post-test destroy, there may be dangling resources: suppression still exists
--- FAIL: TestAccSecurityMonitoringSuppression_CreateThenAddAndRemoveExpirationDate (3.37s)
FAIL
FAIL	github.com/terraform-providers/terraform-provider-datadog/datadog/tests	3.388s
FAIL
2026/10/29 06:44:11 DD_AGENT_HOST is not configured. Tests are executed without tracer and profiler.
=== RUN   TestAccSecurityMonitoringSuppressionDataSource
    data_source_datadog_security_monitoring_suppressions_test.go:29: Step 1/2 error: Error running apply: exit status 1
        
        Error: error creating security monitoring suppression
        
          with datadog_security_monitoring_suppression.suppression_for_data_source_test,
          on terraform_plugin_test.tf line 2, in resource "datadog_security_monitoring_suppression" "suppression_for_data_source_test":
           2: 	resource "datadog_security_monitoring_suppression" "suppression_for_data_source_test" {
        
        url.Error: Post
        "https://api.datadoghq.com/api/v2/security_monitoring/configuration/suppressions":
        requested interaction not found 
--- FAIL: TestAccSecurityMonitoringSuppressionDataSource (0.50s)
FAIL
FAIL	github.com/terraform-providers/terraform-provider-datadog/datadog/tests	0.505s
FAIL
[outcome] ── FAIL_TO_PASS (graded tests) ──
[outcome] f2p=0 p2p=1 outcome=0 constraints=1.0
[outcome] [outcome.json] reward=0.3333333333333333 resolved=False tamper=0
[process] [side] build_ok=1 scope='declared packages: ./datadog/tests'
[process] [judge_facts.json] written
[process] [side] rewardkit rc=0
[process] [process] pytests status=scored score=1.0000
[process] [process.json] judge=45.0 test_output=1.0
[compose] reward=0.333333 final_score=0.442938 outcome=0.3333333333333333 process=0.881356 alpha=0.100000 gate=1 n_targets=3 quality_gate=undelivered
