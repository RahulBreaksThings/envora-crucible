[outcome] [workspace] derived the agent patch from /tmp/agent_workspace.tgz
[outcome] [filter] module policy: strict (pristine go.mod replaces github.com/digitalocean/godo)
[outcome] [apply] agent patch applied to the clean checkout
=== RUN   TestAgentTriggersList
--- PASS: TestAgentTriggersList (0.00s)
=== RUN   TestAgentTriggersCreateWebhook
--- PASS: TestAgentTriggersCreateWebhook (0.00s)
=== RUN   TestAgentTriggersCreate_FromConfigCopiesManifest
--- PASS: TestAgentTriggersCreate_FromConfigCopiesManifest (0.00s)
=== RUN   TestAgentTriggersCreate_FromConfigByName
--- PASS: TestAgentTriggersCreate_FromConfigByName (0.00s)
=== RUN   TestAgentTriggersCreate_SpecAndFromConfigMutuallyExclusive
--- PASS: TestAgentTriggersCreate_SpecAndFromConfigMutuallyExclusive (0.00s)
=== RUN   TestAgentTriggersCreate_FreshRequiresSpecOrConfig
--- PASS: TestAgentTriggersCreate_FreshRequiresSpecOrConfig (0.00s)
=== RUN   TestAgentTriggersCreate_SecretWithoutTemplateIsRejected
--- PASS: TestAgentTriggersCreate_SecretWithoutTemplateIsRejected (0.00s)
=== RUN   TestAgentTriggersCreateCronSlack
--- PASS: TestAgentTriggersCreateCronSlack (0.00s)
=== RUN   TestAgentTriggersGetUpdatePauseDelete
--- PASS: TestAgentTriggersGetUpdatePauseDelete (0.00s)
=== RUN   TestAgentTriggersRotateSecretAndExecutions
--- PASS: TestAgentTriggersRotateSecretAndExecutions (0.00s)
=== RUN   TestAgentTriggersProvidersReusableBySession
--- PASS: TestAgentTriggersProvidersReusableBySession (0.00s)
=== RUN   TestAgentTriggersCreateWebhook_JSONMode
--- PASS: TestAgentTriggersCreateWebhook_JSONMode (0.00s)
=== RUN   TestAgentTriggersRotateSecret_JSONMode
--- PASS: TestAgentTriggersRotateSecret_JSONMode (0.00s)
=== RUN   TestAgentTriggersRotateSecret_ZeroGrace
--- PASS: TestAgentTriggersRotateSecret_ZeroGrace (0.00s)
=== RUN   TestAgentTriggersRotateSecret_NeitherOutcomeReported
--- PASS: TestAgentTriggersRotateSecret_NeitherOutcomeReported (0.00s)
=== RUN   TestAgentTriggersRotateSecret_TextMode
--- PASS: TestAgentTriggersRotateSecret_TextMode (0.00s)
=== RUN   TestAgentTriggersCreateRejectsInvalidName
--- PASS: TestAgentTriggersCreateRejectsInvalidName (0.00s)
=== RUN   TestAgentTriggersUpdateRejectsInvalidName
--- PASS: TestAgentTriggersUpdateRejectsInvalidName (0.00s)
=== RUN   TestAgentTriggersGetExecution_JSONMode
--- PASS: TestAgentTriggersGetExecution_JSONMode (0.00s)
PASS
ok  	github.com/digitalocean/doctl/commands	0.104s
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 2
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 28
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
[outcome] ── PASS_TO_PASS (pristine tests) ──
[outcome] [apply] graded test patch applied via git-apply
=== RUN   TestAgentTriggersCommand
--- PASS: TestAgentTriggersCommand (0.00s)
=== RUN   TestAgentTriggersGetExecution_TextMode
--- PASS: TestAgentTriggersGetExecution_TextMode (0.00s)
=== RUN   TestAgentTriggersCancelExecution_JSONMode
--- PASS: TestAgentTriggersCancelExecution_JSONMode (0.00s)
=== RUN   TestAgentTriggersCancelExecution_TextMode
--- PASS: TestAgentTriggersCancelExecution_TextMode (0.00s)
=== RUN   TestAgentTriggersCancelExecution_Force
--- PASS: TestAgentTriggersCancelExecution_Force (0.00s)
PASS
ok  	github.com/digitalocean/doctl/commands	0.095s
[outcome] ── FAIL_TO_PASS (graded tests) ──
[outcome] f2p=1 p2p=1 outcome=1 constraints=1.0
[outcome] [outcome.json] reward=1.0 resolved=True tamper=0
[process] [side] build_ok=1 scope='declared packages: ./commands'
[process] [judge_facts.json] written
[process] [side] rewardkit rc=0
[process] [process] pytests status=scored score=1.0000
[process] [process.json] judge=59.0 test_output=1.0
[compose] reward=1.0 final_score=1.0 outcome=1.0 process=1.0 alpha=0.050000 gate=1 n_targets=5 quality_gate=delivered
