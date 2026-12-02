[outcome] [workspace] derived the agent patch from /tmp/agent_workspace.tgz
[outcome] [filter] module policy: strict (pristine go.mod replaces github.com/digitalocean/godo)
[outcome] [apply] agent patch applied to the clean checkout
=== RUN   TestAgentTriggersList
--- PASS: TestAgentTriggersList (0.00s)
=== RUN   TestAgentTriggersCreateWebhook
--- PASS: TestAgentTriggersCreateWebhook (0.01s)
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
ok  	github.com/digitalocean/doctl/commands	0.119s
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 2
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 28
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
[outcome] ── PASS_TO_PASS (pristine tests) ──
[outcome] [apply] graded test patch applied via git-apply
FAIL	github.com/digitalocean/doctl/commands [build failed]
FAIL
# github.com/digitalocean/doctl/commands [github.com/digitalocean/doctl/commands.test]
commands/agent_triggers_test.go:703:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:732:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:759:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
[outcome] [attribute] group is RED -- re-running 5 ids individually to attribute
FAIL	github.com/digitalocean/doctl/commands [build failed]
FAIL
# github.com/digitalocean/doctl/commands [github.com/digitalocean/doctl/commands.test]
commands/agent_triggers_test.go:703:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:732:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:759:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
FAIL	github.com/digitalocean/doctl/commands [build failed]
FAIL
# github.com/digitalocean/doctl/commands [github.com/digitalocean/doctl/commands.test]
commands/agent_triggers_test.go:703:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:732:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:759:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
FAIL	github.com/digitalocean/doctl/commands [build failed]
FAIL
# github.com/digitalocean/doctl/commands [github.com/digitalocean/doctl/commands.test]
commands/agent_triggers_test.go:703:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:732:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:759:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
FAIL	github.com/digitalocean/doctl/commands [build failed]
FAIL
# github.com/digitalocean/doctl/commands [github.com/digitalocean/doctl/commands.test]
commands/agent_triggers_test.go:703:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:732:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:759:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
FAIL	github.com/digitalocean/doctl/commands [build failed]
FAIL
# github.com/digitalocean/doctl/commands [github.com/digitalocean/doctl/commands.test]
commands/agent_triggers_test.go:703:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:732:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
commands/agent_triggers_test.go:759:4: tm.hostedAgentTriggers.EXPECT().Cancel undefined (type *mocks.MockHostedAgentTriggersServiceMockRecorder has no field or method Cancel)
[outcome] ── FAIL_TO_PASS (graded tests) ──
[outcome] f2p=0 p2p=1 outcome=0 constraints=1.0
[outcome] [outcome.json] reward=0.0 resolved=False tamper=0
[process] [side] build_ok=1 scope='declared packages: ./commands'
[process] [judge_facts.json] written
[process] [side] rewardkit rc=0
[process] [process] pytests status=scored score=0.9500
[process] [process.json] judge=47.0 test_output=0.95
[compose] reward=0.0 final_score=0.087331 outcome=0.0 process=0.873305 alpha=0.050000 gate=1 n_targets=5 quality_gate=undelivered
