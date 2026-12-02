[outcome] [workspace] derived the agent patch from /tmp/agent_workspace.tgz
[outcome] [filter] module policy: strict (pristine go.mod replaces trpc.group/trpc-go/trpc-a2a-go/v2)
[outcome] [apply] agent patch applied to the clean checkout
[outcome] [apply] graded test patch applied via git-apply
=== RUN   TestRunNonStreamingRequestsNoTaskHistory
--- PASS: TestRunNonStreamingRequestsNoTaskHistory (0.00s)
=== RUN   TestServerAndAgentRoundTrip
=== RUN   TestServerAndAgentRoundTrip/non-streaming
=== RUN   TestServerAndAgentRoundTrip/streaming
--- PASS: TestServerAndAgentRoundTrip (0.00s)
    --- PASS: TestServerAndAgentRoundTrip/non-streaming (0.00s)
    --- PASS: TestServerAndAgentRoundTrip/streaming (0.00s)
=== RUN   TestProcessStreamingEventsRequiresTaskEnd
--- PASS: TestProcessStreamingEventsRequiresTaskEnd (0.00s)
=== RUN   TestProcessStreamingEventsAcceptsTaskEnd
=== RUN   TestProcessStreamingEventsAcceptsTaskEnd/TASK_STATE_COMPLETED
=== RUN   TestProcessStreamingEventsAcceptsTaskEnd/TASK_STATE_INPUT_REQUIRED
=== RUN   TestProcessStreamingEventsAcceptsTaskEnd/TASK_STATE_AUTH_REQUIRED
--- PASS: TestProcessStreamingEventsAcceptsTaskEnd (0.00s)
    --- PASS: TestProcessStreamingEventsAcceptsTaskEnd/TASK_STATE_COMPLETED (0.00s)
    --- PASS: TestProcessStreamingEventsAcceptsTaskEnd/TASK_STATE_INPUT_REQUIRED (0.00s)
    --- PASS: TestProcessStreamingEventsAcceptsTaskEnd/TASK_STATE_AUTH_REQUIRED (0.00s)
=== RUN   TestProcessStreamingEventsAggregatesFileParts
--- PASS: TestProcessStreamingEventsAggregatesFileParts (0.00s)
=== RUN   TestProcessStreamingEventsPreservesMixedContentPartOrder
--- PASS: TestProcessStreamingEventsPreservesMixedContentPartOrder (0.00s)
=== RUN   TestProcessStreamingEventsReplacesArtifactSnapshot
--- PASS: TestProcessStreamingEventsReplacesArtifactSnapshot (0.00s)
=== RUN   TestProcessStreamingEventsPreservesCustomReplacementMessage
--- PASS: TestProcessStreamingEventsPreservesCustomReplacementMessage (0.00s)
=== RUN   TestMarkArtifactReplacementSnapshotMovesExtendedDeltaPayload
=== RUN   TestMarkArtifactReplacementSnapshotMovesExtendedDeltaPayload/tool_call
=== RUN   TestMarkArtifactReplacementSnapshotMovesExtendedDeltaPayload/tool_id
=== RUN   TestMarkArtifactReplacementSnapshotMovesExtendedDeltaPayload/tool_name
=== RUN   TestMarkArtifactReplacementSnapshotMovesExtendedDeltaPayload/reasoning_signature
--- PASS: TestMarkArtifactReplacementSnapshotMovesExtendedDeltaPayload (0.00s)
    --- PASS: TestMarkArtifactReplacementSnapshotMovesExtendedDeltaPayload/tool_call (0.00s)
    --- PASS: TestMarkArtifactReplacementSnapshotMovesExtendedDeltaPayload/tool_id (0.00s)
    --- PASS: TestMarkArtifactReplacementSnapshotMovesExtendedDeltaPayload/tool_name (0.00s)
    --- PASS: TestMarkArtifactReplacementSnapshotMovesExtendedDeltaPayload/reasoning_signature (0.00s)
=== RUN   TestNewUsesSuppliedAgentCardIdentityAndPrimaryURL
--- PASS: TestNewUsesSuppliedAgentCardIdentityAndPrimaryURL (0.00s)
=== RUN   TestNewDiscoversCardAndInstallsDefaultMapper
2026-10-29T13:38:07Z	[34mINFO[0m	v1/a2a_agent.go:125	agent card or agent card url not set
2026-10-29T13:38:07Z	[33mWARN[0m	v1/a2a_agent.go:106	WithA2ADataPartMapper is ignored because WithCustomEventConverter provided a custom converter
--- PASS: TestNewDiscoversCardAndInstallsDefaultMapper (0.00s)
=== RUN   TestNewDiscoversCardFromPathPrefixWithLegacyFallback
--- PASS: TestNewDiscoversCardFromPathPrefixWithLegacyFallback (0.00s)
=== RUN   TestRunValidationAndStreamingSelection
--- PASS: TestRunValidationAndStreamingSelection (0.00s)
=== RUN   TestRunRejectsInvalidRequestOptionBeforeNetwork
--- PASS: TestRunRejectsInvalidRequestOptionBeforeNetwork (0.00s)
=== RUN   TestStreamingSetupAndConverterErrorsBecomeEvents
--- PASS: TestStreamingSetupAndConverterErrorsBecomeEvents (0.00s)
=== RUN   TestProcessStreamingEventsFlushesAndStopsOnTerminalError
--- PASS: TestProcessStreamingEventsFlushesAndStopsOnTerminalError (0.00s)
=== RUN   TestProcessStreamingEventsUsesBufferedResponseIDWhenFlushing
=== RUN   TestProcessStreamingEventsUsesBufferedResponseIDWhenFlushing/preserves_buffered_response_ID
=== RUN   TestProcessStreamingEventsUsesBufferedResponseIDWhenFlushing/falls_back_to_triggering_response_ID
=== RUN   TestProcessStreamingEventsUsesBufferedResponseIDWhenFlushing/resets_buffered_response_ID_after_each_flush
--- PASS: TestProcessStreamingEventsUsesBufferedResponseIDWhenFlushing (0.00s)
    --- PASS: TestProcessStreamingEventsUsesBufferedResponseIDWhenFlushing/preserves_buffered_response_ID (0.00s)
    --- PASS: TestProcessStreamingEventsUsesBufferedResponseIDWhenFlushing/falls_back_to_triggering_response_ID (0.00s)
    --- PASS: TestProcessStreamingEventsUsesBufferedResponseIDWhenFlushing/resets_buffered_response_ID_after_each_flush (0.00s)
=== RUN   TestProcessStreamingEventsFlushesV1ArtifactSnapshot
--- PASS: TestProcessStreamingEventsFlushesV1ArtifactSnapshot (0.00s)
=== RUN   TestProcessStreamingEventsSnapshotToolCallOwnsText
--- PASS: TestProcessStreamingEventsSnapshotToolCallOwnsText (0.00s)
=== RUN   TestProcessStreamingEventsConverterErrorAndCancellation
--- PASS: TestProcessStreamingEventsConverterErrorAndCancellation (0.00s)
=== RUN   TestStreamingLifecycleAndAggregationHelpers
--- PASS: TestStreamingLifecycleAndAggregationHelpers (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/agent/a2aagent/v1	0.015s
/tests/outcome/outcome.py:489: FutureWarning: Possible nested set at position 2
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
/tests/outcome/outcome.py:489: FutureWarning: Possible nested set at position 28
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
=== RUN   TestAgentCardValidationToolsAndHandler
=== RUN   TestAgentCardValidationToolsAndHandler/get
=== RUN   TestAgentCardValidationToolsAndHandler/options
=== RUN   TestAgentCardValidationToolsAndHandler/post
--- PASS: TestAgentCardValidationToolsAndHandler (0.00s)
    --- PASS: TestAgentCardValidationToolsAndHandler/get (0.00s)
    --- PASS: TestAgentCardValidationToolsAndHandler/options (0.00s)
    --- PASS: TestAgentCardValidationToolsAndHandler/post (0.00s)
=== RUN   TestServerContextAuthenticationAndOptions
2026-10-29T13:38:08Z	[33mWARN[0m	v1/server_option.go:46	NewContextWithUserID: ctx is nil, do nothing
--- PASS: TestServerContextAuthenticationAndOptions (0.00s)
=== RUN   TestStateDeltaRoundTripAndInvalidInput
--- PASS: TestStateDeltaRoundTripAndInvalidInput (0.00s)
=== RUN   TestNewRequiresRunnerAndAgentCard
=== RUN   TestNewRequiresRunnerAndAgentCard/runner
=== RUN   TestNewRequiresRunnerAndAgentCard/agent_card
=== RUN   TestNewRequiresRunnerAndAgentCard/runner_before_agent_card
--- PASS: TestNewRequiresRunnerAndAgentCard (0.00s)
    --- PASS: TestNewRequiresRunnerAndAgentCard/runner (0.00s)
    --- PASS: TestNewRequiresRunnerAndAgentCard/agent_card (0.00s)
    --- PASS: TestNewRequiresRunnerAndAgentCard/runner_before_agent_card (0.00s)
=== RUN   TestMessageProcessorManagerModes
=== RUN   TestMessageProcessorManagerModes/stateless_returns_request-local_Task
=== RUN   TestMessageProcessorManagerModes/explicit_manager_returns_Task
2026-10-29T13:38:08Z	[33mWARN[0m	memory/memory_engine.go:748	memory TaskManager: artifact response-id for task task-de8cedf7-7cb7-4c9e-80ce-e0ac7deb5064 used append=true with no prior chunk; stored as a new artifact
=== RUN   TestMessageProcessorManagerModes/stateless_preserves_final-only_response
=== RUN   TestMessageProcessorManagerModes/stateless_deduplicates_no-ID_multimodal_snapshot
--- PASS: TestMessageProcessorManagerModes (0.00s)
    --- PASS: TestMessageProcessorManagerModes/stateless_returns_request-local_Task (0.00s)
    --- PASS: TestMessageProcessorManagerModes/explicit_manager_returns_Task (0.00s)
    --- PASS: TestMessageProcessorManagerModes/stateless_preserves_final-only_response (0.00s)
    --- PASS: TestMessageProcessorManagerModes/stateless_deduplicates_no-ID_multimodal_snapshot (0.00s)
=== RUN   TestConverterTaskEndStateIsRetained
--- PASS: TestConverterTaskEndStateIsRetained (0.00s)
=== RUN   TestResponseRewriterRunsBeforeTaskAggregation
--- PASS: TestResponseRewriterRunsBeforeTaskAggregation (0.00s)
=== RUN   TestResponseRewriterCanEmptyArtifactParts
--- PASS: TestResponseRewriterCanEmptyArtifactParts (0.00s)
=== RUN   TestTaskManagerBuilderPropagatesError
--- PASS: TestTaskManagerBuilderPropagatesError (0.00s)
=== RUN   TestDataPartUsesJSONRepresentation
--- PASS: TestDataPartUsesJSONRepresentation (0.00s)
=== RUN   TestRunnerClosureBeforeCompletionFailsTask
--- PASS: TestRunnerClosureBeforeCompletionFailsTask (0.00s)
=== RUN   TestTerminalAgentErrorFailsTaskByDefault
--- PASS: TestTerminalAgentErrorFailsTaskByDefault (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/server/a2a/v1	0.007s
=== RUN   TestA2AProtocolVersionMatrixE2E
=== RUN   TestA2AProtocolVersionMatrixE2E/unary
=== RUN   TestA2AProtocolVersionMatrixE2E/unary/v0_client_to_v0_server
=== RUN   TestA2AProtocolVersionMatrixE2E/unary/v1_client_to_v1_server
=== RUN   TestA2AProtocolVersionMatrixE2E/unary/v0_client_to_v1_compatible_server
=== RUN   TestA2AProtocolVersionMatrixE2E/unary/v1_client_to_v0_server
2026-10-29T13:38:11Z	[33mWARN[0m	server/server.go:397	Method not found: SendMessage (Request ID: a436669f-2ca5-4097-8110-828ecfe7cfbb)
=== RUN   TestA2AProtocolVersionMatrixE2E/unary/v0_client_to_v1_server_without_compatibility
=== RUN   TestA2AProtocolVersionMatrixE2E/streaming
=== RUN   TestA2AProtocolVersionMatrixE2E/streaming/v0_client_to_v0_server
=== RUN   TestA2AProtocolVersionMatrixE2E/streaming/v1_client_to_v1_server
=== RUN   TestA2AProtocolVersionMatrixE2E/streaming/v0_client_to_v1_compatible_server
=== RUN   TestA2AProtocolVersionMatrixE2E/streaming/v1_client_to_v0_server
2026-10-29T13:38:11Z	[33mWARN[0m	server/server.go:397	Method not found: SendStreamingMessage (Request ID: 67a424db-3236-4576-869a-f92bdce18987)
=== RUN   TestA2AProtocolVersionMatrixE2E/streaming/v0_client_to_v1_server_without_compatibility
--- PASS: TestA2AProtocolVersionMatrixE2E (0.02s)
    --- PASS: TestA2AProtocolVersionMatrixE2E/unary (0.01s)
        --- PASS: TestA2AProtocolVersionMatrixE2E/unary/v0_client_to_v0_server (0.00s)
        --- PASS: TestA2AProtocolVersionMatrixE2E/unary/v1_client_to_v1_server (0.00s)
        --- PASS: TestA2AProtocolVersionMatrixE2E/unary/v0_client_to_v1_compatible_server (0.00s)
        --- PASS: TestA2AProtocolVersionMatrixE2E/unary/v1_client_to_v0_server (0.00s)
        --- PASS: TestA2AProtocolVersionMatrixE2E/unary/v0_client_to_v1_server_without_compatibility (0.00s)
    --- PASS: TestA2AProtocolVersionMatrixE2E/streaming (0.01s)
        --- PASS: TestA2AProtocolVersionMatrixE2E/streaming/v0_client_to_v0_server (0.00s)
        --- PASS: TestA2AProtocolVersionMatrixE2E/streaming/v1_client_to_v1_server (0.00s)
        --- PASS: TestA2AProtocolVersionMatrixE2E/streaming/v0_client_to_v1_compatible_server (0.00s)
        --- PASS: TestA2AProtocolVersionMatrixE2E/streaming/v1_client_to_v0_server (0.00s)
        --- PASS: TestA2AProtocolVersionMatrixE2E/streaming/v0_client_to_v1_server_without_compatibility (0.00s)
=== RUN   TestA2ARichEventCompatibilityE2E
=== RUN   TestA2ARichEventCompatibilityE2E/unary
=== RUN   TestA2ARichEventCompatibilityE2E/unary/v0_client_to_v0_server
=== RUN   TestA2ARichEventCompatibilityE2E/unary/v1_client_to_v1_server
=== RUN   TestA2ARichEventCompatibilityE2E/unary/v0_client_to_v1_compatible_server
=== RUN   TestA2ARichEventCompatibilityE2E/streaming
=== RUN   TestA2ARichEventCompatibilityE2E/streaming/v0_client_to_v0_server
=== RUN   TestA2ARichEventCompatibilityE2E/streaming/v1_client_to_v1_server
=== RUN   TestA2ARichEventCompatibilityE2E/streaming/v0_client_to_v1_compatible_server
--- PASS: TestA2ARichEventCompatibilityE2E (0.01s)
    --- PASS: TestA2ARichEventCompatibilityE2E/unary (0.01s)
        --- PASS: TestA2ARichEventCompatibilityE2E/unary/v0_client_to_v0_server (0.00s)
        --- PASS: TestA2ARichEventCompatibilityE2E/unary/v1_client_to_v1_server (0.00s)
        --- PASS: TestA2ARichEventCompatibilityE2E/unary/v0_client_to_v1_compatible_server (0.00s)
    --- PASS: TestA2ARichEventCompatibilityE2E/streaming (0.01s)
        --- PASS: TestA2ARichEventCompatibilityE2E/streaming/v0_client_to_v0_server (0.00s)
        --- PASS: TestA2ARichEventCompatibilityE2E/streaming/v1_client_to_v1_server (0.00s)
        --- PASS: TestA2ARichEventCompatibilityE2E/streaming/v0_client_to_v1_compatible_server (0.00s)
=== RUN   TestA2ARetainingTaskManagerE2E
2026-10-29T13:38:11Z	[34mINFO[0m	server/server.go:169	push: enabled, no JWKS handler configured
=== RUN   TestA2ARetainingTaskManagerE2E/v0_task_is_shared_with_v1
=== RUN   TestA2ARetainingTaskManagerE2E/v1_task_is_shared_with_v0
2026-10-29T13:38:11Z	[31mERROR[0m	server/server.go:869	Error calling OnPushNotificationGet for task task-649e7989-ed71-4049-9095-b6632b27cf15: a2a error TASK_NOT_FOUND: Task not found: Task 'task-649e7989-ed71-4049-9095-b6632b27cf15' has no push notification config.
=== RUN   TestA2ARetainingTaskManagerE2E/cancel_through_both_protocols
--- PASS: TestA2ARetainingTaskManagerE2E (0.01s)
    --- PASS: TestA2ARetainingTaskManagerE2E/v0_task_is_shared_with_v1 (0.00s)
    --- PASS: TestA2ARetainingTaskManagerE2E/v1_task_is_shared_with_v0 (0.00s)
    --- PASS: TestA2ARetainingTaskManagerE2E/cancel_through_both_protocols (0.00s)
=== RUN   TestA2ARetainedTasksAreScopedByUser
2026-10-29T13:38:11Z	[31mERROR[0m	server/server.go:869	Error calling OnGetTask for task task-f2304a10-850c-4df7-87c5-4461adf68dd5: a2a error TASK_NOT_FOUND: Task not found: Task with ID 'task-f2304a10-850c-4df7-87c5-4461adf68dd5' was not found.
--- PASS: TestA2ARetainedTasksAreScopedByUser (0.00s)
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E
2026-10-29T13:38:11Z	[31mERROR[0m	server/server.go:869	Error calling OnSendMessage for task : a2a error UNSUPPORTED_OPERATION: This operation is not supported: Operation 'SendMessage with returnImmediately for a Task response' is not supported by this agent
2026-10-29T13:38:11Z	[31mERROR[0m	v1/server.go:1117	failed to send streaming message event: context canceled
2026-10-29T13:38:11Z	[31mERROR[0m	v0/jsonrpc_server.go:378	compat/v0: error calling OnSendMessage: a2a error UNSUPPORTED_OPERATION: This operation is not supported: Operation 'SendMessage with returnImmediately for a Task response' is not supported by this agent
2026-10-29T13:38:11Z	[31mERROR[0m	v1/server.go:1117	failed to send streaming message event: context canceled
2026-10-29T13:38:11Z	[31mERROR[0m	v0/jsonrpc_server.go:378	compat/v0: error calling OnSendMessage: a2a error PUSH_NOTIFICATION_NOT_SUPPORTED: Push Notification is not supported: This agent does not support push notifications
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v1_push_set
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v1_push_get
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v0_get
2026-10-29T13:38:11Z	[31mERROR[0m	v0/jsonrpc_server.go:378	compat/v0: error calling OnGetTask: a2a error TASK_NOT_FOUND: Task not found: Task with ID 'missing' was not found.
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v0_resubscribe
2026-10-29T13:38:11Z	[31mERROR[0m	v0/jsonrpc_server.go:378	compat/v0: error calling OnResubscribe: a2a error TASK_NOT_FOUND: Task not found: Task with ID 'missing' was not found.
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v1_resubscribe
2026-10-29T13:38:11Z	[31mERROR[0m	server/server.go:869	Error calling OnResubscribe for task missing: a2a error TASK_NOT_FOUND: Task not found: Task with ID 'missing' was not found.
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v1_push_list
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v1_push_delete
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v0_cancel
2026-10-29T13:38:11Z	[31mERROR[0m	v0/jsonrpc_server.go:378	compat/v0: error calling OnCancelTask: a2a error TASK_NOT_FOUND: Task not found: Task with ID 'missing' was not found.
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v0_push_set
2026-10-29T13:38:11Z	[31mERROR[0m	v0/jsonrpc_server.go:378	compat/v0: error calling OnPushNotificationSet: a2a error PUSH_NOTIFICATION_NOT_SUPPORTED: Push Notification is not supported: This agent does not support push notifications
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v0_push_get
2026-10-29T13:38:11Z	[31mERROR[0m	v0/jsonrpc_server.go:378	compat/v0: error calling OnPushNotificationGet: a2a error PUSH_NOTIFICATION_NOT_SUPPORTED: Push Notification is not supported: This agent does not support push notifications
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v1_get
2026-10-29T13:38:11Z	[31mERROR[0m	server/server.go:869	Error calling OnGetTask for task missing: a2a error TASK_NOT_FOUND: Task not found: Task with ID 'missing' was not found.
=== RUN   TestA2AStatelessTaskAPIBoundariesE2E/v1_cancel
2026-10-29T13:38:11Z	[31mERROR[0m	server/server.go:869	Error calling OnCancelTask for task missing: a2a error TASK_NOT_FOUND: Task not found: Task with ID 'missing' was not found.
--- PASS: TestA2AStatelessTaskAPIBoundariesE2E (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v1_push_set (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v1_push_get (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v0_get (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v0_resubscribe (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v1_resubscribe (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v1_push_list (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v1_push_delete (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v0_cancel (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v0_push_set (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v0_push_get (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v1_get (0.00s)
    --- PASS: TestA2AStatelessTaskAPIBoundariesE2E/v1_cancel (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/test	0.050s
[outcome] ── PASS_TO_PASS (graded tests, rule B) ──
=== RUN   TestNewDoesNotMutateSuppliedAgentCardInterfaceBackingArray
--- PASS: TestNewDoesNotMutateSuppliedAgentCardInterfaceBackingArray (0.00s)
=== RUN   TestNewPreservesSignedAgentCardPayload
--- PASS: TestNewPreservesSignedAgentCardPayload (0.00s)
=== RUN   TestNewUsesPrimaryInterfaceBindingAndTenant
--- PASS: TestNewUsesPrimaryInterfaceBindingAndTenant (0.00s)
=== RUN   TestNewSelectsFirstSupportedInterface
--- PASS: TestNewSelectsFirstSupportedInterface (0.00s)
=== RUN   TestNewExplicitClientOptionsOverrideAgentCardBinding
    agent_runtime_test.go:300: New failed: agent card remote has no interface compatible with A2A protocol 1.0
--- FAIL: TestNewExplicitClientOptionsOverrideAgentCardBinding (0.00s)
=== RUN   TestNewRejectsIncompatibleProtocolVersions
--- PASS: TestNewRejectsIncompatibleProtocolVersions (0.00s)
=== RUN   TestCompatibleProtocolVersion
--- PASS: TestCompatibleProtocolVersion (0.00s)
FAIL
FAIL	trpc.group/trpc-go/trpc-agent-go/agent/a2aagent/v1	0.007s
FAIL
=== RUN   TestNormalizeJSONRPCEndpoint
--- PASS: TestNormalizeJSONRPCEndpoint (0.00s)
=== RUN   TestServerRoutesPrimarySupportedInterface
    server_mode_test.go:572: served primary URL = "http://example.com/primary/", want "http://example.com/primary"
--- FAIL: TestServerRoutesPrimarySupportedInterface (0.00s)
=== RUN   TestServerDoesNotMutateInputAgentCardInterfaces
--- PASS: TestServerDoesNotMutateInputAgentCardInterfaces (0.00s)
=== RUN   TestServerRejectsSignedAgentCardRequiringNormalization
--- PASS: TestServerRejectsSignedAgentCardRequiringNormalization (0.00s)
=== RUN   TestServerAcceptsExactSignedAgentCard
    server_mode_test.go:633: New failed: signed agent card requires normalization; provide a card signed with the final served URL
--- FAIL: TestServerAcceptsExactSignedAgentCard (0.00s)
=== RUN   TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned
=== RUN   TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned/explicit_endpoint
    server_mode_test.go:689: served endpoint = "http://127.0.0.1:38817/rpc/", want "http://127.0.0.1:38817/rpc"
=== RUN   TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned/escaped_slash
    server_mode_test.go:689: served endpoint = "http://127.0.0.1:43845/a%2Fb/", want "http://127.0.0.1:43845/a%2Fb"
--- FAIL: TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned (0.00s)
    --- FAIL: TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned/explicit_endpoint (0.00s)
    --- FAIL: TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned/escaped_slash (0.00s)
=== RUN   TestNewAgentCardAdvertisesExactSubpathEndpoint
--- PASS: TestNewAgentCardAdvertisesExactSubpathEndpoint (0.00s)
=== RUN   TestNewAgentCardAdvertisesV1JSONRPCInterface
--- PASS: TestNewAgentCardAdvertisesV1JSONRPCInterface (0.00s)
FAIL
FAIL	trpc.group/trpc-go/trpc-agent-go/server/a2a/v1	0.009s
FAIL
[outcome] [attribute] group is RED -- re-running 15 ids individually to attribute
=== RUN   TestNewDoesNotMutateSuppliedAgentCardInterfaceBackingArray
--- PASS: TestNewDoesNotMutateSuppliedAgentCardInterfaceBackingArray (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/agent/a2aagent/v1	0.007s
=== RUN   TestNewPreservesSignedAgentCardPayload
--- PASS: TestNewPreservesSignedAgentCardPayload (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/agent/a2aagent/v1	0.006s
=== RUN   TestNewUsesPrimaryInterfaceBindingAndTenant
--- PASS: TestNewUsesPrimaryInterfaceBindingAndTenant (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/agent/a2aagent/v1	0.008s
=== RUN   TestNewSelectsFirstSupportedInterface
--- PASS: TestNewSelectsFirstSupportedInterface (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/agent/a2aagent/v1	0.009s
=== RUN   TestNewExplicitClientOptionsOverrideAgentCardBinding
    agent_runtime_test.go:300: New failed: agent card remote has no interface compatible with A2A protocol 1.0
--- FAIL: TestNewExplicitClientOptionsOverrideAgentCardBinding (0.00s)
FAIL
FAIL	trpc.group/trpc-go/trpc-agent-go/agent/a2aagent/v1	0.007s
FAIL
=== RUN   TestNewRejectsIncompatibleProtocolVersions
--- PASS: TestNewRejectsIncompatibleProtocolVersions (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/agent/a2aagent/v1	0.006s
=== RUN   TestCompatibleProtocolVersion
--- PASS: TestCompatibleProtocolVersion (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/agent/a2aagent/v1	0.005s
=== RUN   TestNormalizeJSONRPCEndpoint
--- PASS: TestNormalizeJSONRPCEndpoint (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/server/a2a/v1	0.006s
=== RUN   TestServerRoutesPrimarySupportedInterface
    server_mode_test.go:572: served primary URL = "http://example.com/primary/", want "http://example.com/primary"
--- FAIL: TestServerRoutesPrimarySupportedInterface (0.00s)
FAIL
FAIL	trpc.group/trpc-go/trpc-agent-go/server/a2a/v1	0.006s
FAIL
=== RUN   TestServerDoesNotMutateInputAgentCardInterfaces
--- PASS: TestServerDoesNotMutateInputAgentCardInterfaces (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/server/a2a/v1	0.005s
=== RUN   TestServerRejectsSignedAgentCardRequiringNormalization
--- PASS: TestServerRejectsSignedAgentCardRequiringNormalization (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/server/a2a/v1	0.005s
=== RUN   TestServerAcceptsExactSignedAgentCard
    server_mode_test.go:633: New failed: signed agent card requires normalization; provide a card signed with the final served URL
--- FAIL: TestServerAcceptsExactSignedAgentCard (0.00s)
FAIL
FAIL	trpc.group/trpc-go/trpc-agent-go/server/a2a/v1	0.005s
FAIL
=== RUN   TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned
=== RUN   TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned/explicit_endpoint
    server_mode_test.go:689: served endpoint = "http://127.0.0.1:36895/rpc/", want "http://127.0.0.1:36895/rpc"
=== RUN   TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned/escaped_slash
    server_mode_test.go:689: served endpoint = "http://127.0.0.1:38545/a%2Fb/", want "http://127.0.0.1:38545/a%2Fb"
--- FAIL: TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned (0.00s)
    --- FAIL: TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned/explicit_endpoint (0.00s)
    --- FAIL: TestServerKeepsAdvertisedAndMountedJSONRPCEndpointAligned/escaped_slash (0.00s)
FAIL
FAIL	trpc.group/trpc-go/trpc-agent-go/server/a2a/v1	0.009s
FAIL
=== RUN   TestNewAgentCardAdvertisesExactSubpathEndpoint
--- PASS: TestNewAgentCardAdvertisesExactSubpathEndpoint (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/server/a2a/v1	0.006s
=== RUN   TestNewAgentCardAdvertisesV1JSONRPCInterface
--- PASS: TestNewAgentCardAdvertisesV1JSONRPCInterface (0.00s)
PASS
ok  	trpc.group/trpc-go/trpc-agent-go/server/a2a/v1	0.006s
[outcome] ── FAIL_TO_PASS (graded tests) ──
[outcome] f2p=0 p2p=1 outcome=0 constraints=1.0
[outcome] [outcome.json] reward=0.7333333333333333 resolved=False tamper=0
[process] [side] build_ok=1 scope='declared packages: ./agent/a2aagent/v1 ./server/a2a/v1 ./test'
[process] [judge_facts.json] written
[process] [side] rewardkit rc=0
[process] [process] pytests status=scored score=1.0000
[process] [process.json] judge=27.0 test_output=1.0
[compose] reward=0.733333 final_score=0.734375 outcome=0.7333333333333333 process=0.75 alpha=0.031250 gate=1 n_targets=15 quality_gate=undelivered
