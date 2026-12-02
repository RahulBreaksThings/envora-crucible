[outcome] [workspace] derived the agent patch from /tmp/agent_workspace.tgz
[outcome] [filter] module policy: strict (pristine go.mod replaces github.com/safedep/dry)
STRIPPED: test_path	internal/audit/cloud_dedup_test.go
[outcome] [apply] agent patch applied to the clean checkout
=== RUN   TestMalysisCachingAnalyzer_Hit
--- PASS: TestMalysisCachingAnalyzer_Hit (0.00s)
=== RUN   TestMalysisCachingAnalyzer_MissDelegatesAndSets
--- PASS: TestMalysisCachingAnalyzer_MissDelegatesAndSets (0.00s)
=== RUN   TestMalysisCachingAnalyzer_FailSoft
--- PASS: TestMalysisCachingAnalyzer_FailSoft (0.00s)
=== RUN   TestMalysisCachingAnalyzer_AnalyzeErrorNotCached
--- PASS: TestMalysisCachingAnalyzer_AnalyzeErrorNotCached (0.00s)
=== RUN   TestNewMalysisAnalyzer_CommunityWhenCredentialsUnavailable
--- PASS: TestNewMalysisAnalyzer_CommunityWhenCredentialsUnavailable (0.00s)
=== RUN   TestNewMalysisAnalyzer_FallbackWrappedWhenCredentialsAvailable
--- PASS: TestNewMalysisAnalyzer_FallbackWrappedWhenCredentialsAvailable (0.00s)
=== RUN   TestMalysisFallbackAnalyzer_DegradesToFallbackOnAuthError
=== RUN   TestMalysisFallbackAnalyzer_DegradesToFallbackOnAuthError/unauthenticated
=== RUN   TestMalysisFallbackAnalyzer_DegradesToFallbackOnAuthError/permission_denied
--- PASS: TestMalysisFallbackAnalyzer_DegradesToFallbackOnAuthError (0.00s)
    --- PASS: TestMalysisFallbackAnalyzer_DegradesToFallbackOnAuthError/unauthenticated (0.00s)
    --- PASS: TestMalysisFallbackAnalyzer_DegradesToFallbackOnAuthError/permission_denied (0.00s)
=== RUN   TestMalysisFallbackAnalyzer_DegradeIsSticky
--- PASS: TestMalysisFallbackAnalyzer_DegradeIsSticky (0.00s)
=== RUN   TestMalysisFallbackAnalyzer_NonAuthErrorsPropagate
=== RUN   TestMalysisFallbackAnalyzer_NonAuthErrorsPropagate/unavailable
=== RUN   TestMalysisFallbackAnalyzer_NonAuthErrorsPropagate/deadline_exceeded
=== RUN   TestMalysisFallbackAnalyzer_NonAuthErrorsPropagate/not_found
=== RUN   TestMalysisFallbackAnalyzer_NonAuthErrorsPropagate/non_grpc_error
--- PASS: TestMalysisFallbackAnalyzer_NonAuthErrorsPropagate (0.00s)
    --- PASS: TestMalysisFallbackAnalyzer_NonAuthErrorsPropagate/unavailable (0.00s)
    --- PASS: TestMalysisFallbackAnalyzer_NonAuthErrorsPropagate/deadline_exceeded (0.00s)
    --- PASS: TestMalysisFallbackAnalyzer_NonAuthErrorsPropagate/not_found (0.00s)
    --- PASS: TestMalysisFallbackAnalyzer_NonAuthErrorsPropagate/non_grpc_error (0.00s)
=== RUN   TestMalysisFallbackAnalyzer_PrimarySuccessPassesThrough
--- PASS: TestMalysisFallbackAnalyzer_PrimarySuccessPassesThrough (0.00s)
=== RUN   TestMalysisFallbackAnalyzer_ConcurrentAuthFailures
--- PASS: TestMalysisFallbackAnalyzer_ConcurrentAuthFailures (0.00s)
=== RUN   TestMalysisFallbackAnalyzer_Name
--- PASS: TestMalysisFallbackAnalyzer_Name (0.00s)
=== RUN   TestMalysisQueryAnalyzer_DefaultAllowWhenNotMalicious
--- PASS: TestMalysisQueryAnalyzer_DefaultAllowWhenNotMalicious (0.00s)
=== RUN   TestMalysisQueryAnalyzer_ConfirmOnSuspiciousWhenNotParanoid
--- PASS: TestMalysisQueryAnalyzer_ConfirmOnSuspiciousWhenNotParanoid (0.00s)
=== RUN   TestMalysisQueryAnalyzer_BlockOnSuspiciousWhenParanoid
--- PASS: TestMalysisQueryAnalyzer_BlockOnSuspiciousWhenParanoid (0.00s)
=== RUN   TestMalysisQueryAnalyzer_AlwaysBlockOnVerifiedMalware
--- PASS: TestMalysisQueryAnalyzer_AlwaysBlockOnVerifiedMalware (0.00s)
=== RUN   TestMalysisQueryAnalyzer_HonorsExclusionForFlaggedPackage
--- PASS: TestMalysisQueryAnalyzer_HonorsExclusionForFlaggedPackage (0.00s)
=== RUN   TestMalysisQueryAnalyzer_IgnoresExclusionWhenNotEnabled
--- PASS: TestMalysisQueryAnalyzer_IgnoresExclusionWhenNotEnabled (0.00s)
=== RUN   TestMalysisQueryAnalyzer_IgnoresEmptyExclusionId
--- PASS: TestMalysisQueryAnalyzer_IgnoresEmptyExclusionId (0.00s)
=== RUN   TestMalysisQueryAnalyzer_ExclusionDoesNotAffectCleanPackage
--- PASS: TestMalysisQueryAnalyzer_ExclusionDoesNotAffectCleanPackage (0.00s)
PASS
ok  	github.com/safedep/pmg/analyzer	0.025s
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 2
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 28
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
=== RUN   TestStatsAndClearEmpty
--- PASS: TestStatsAndClearEmpty (0.69s)
=== RUN   TestSetGetRoundTrip
--- PASS: TestSetGetRoundTrip (0.16s)
=== RUN   TestSetSkipsWriteWhenTTLNonPositive
--- PASS: TestSetSkipsWriteWhenTTLNonPositive (0.15s)
=== RUN   TestSetSkipsNonCacheable
--- PASS: TestSetSkipsNonCacheable (0.11s)
=== RUN   TestGetMissAndExpiry
--- PASS: TestGetMissAndExpiry (0.06s)
=== RUN   TestCacheable
=== RUN   TestCacheable/clean_allow
=== RUN   TestCacheable/block
=== RUN   TestCacheable/allow_but_malware
=== RUN   TestCacheable/excluded_malware_downgrade
=== RUN   TestCacheable/nil
--- PASS: TestCacheable (0.00s)
    --- PASS: TestCacheable/clean_allow (0.00s)
    --- PASS: TestCacheable/block (0.00s)
    --- PASS: TestCacheable/allow_but_malware (0.00s)
    --- PASS: TestCacheable/excluded_malware_downgrade (0.00s)
    --- PASS: TestCacheable/nil (0.00s)
=== RUN   TestKeyAndReconstruct
--- PASS: TestKeyAndReconstruct (0.00s)
PASS
ok  	github.com/safedep/pmg/analyzer/malysiscache	1.404s
=== RUN   TestSyncFailureError
=== RUN   TestSyncFailureError/sync_already_in_progress
=== RUN   TestSyncFailureError/missing_credentials_maps_to_setup_guidance
=== RUN   TestSyncFailureError/authentication_failure_gets_credential_guidance
=== RUN   TestSyncFailureError/entitlement_failure_passes_through
=== RUN   TestSyncFailureError/entitlement_failure_with_re-wrapped_details_passes_through
=== RUN   TestSyncFailureError/permission_denied_without_entitlement_detail_gets_credential_guidance
=== RUN   TestSyncFailureError/server_internal_error_passes_through
=== RUN   TestSyncFailureError/unclassifiable_error_falls_back_to_network
--- PASS: TestSyncFailureError (0.01s)
    --- PASS: TestSyncFailureError/sync_already_in_progress (0.00s)
    --- PASS: TestSyncFailureError/missing_credentials_maps_to_setup_guidance (0.00s)
    --- PASS: TestSyncFailureError/authentication_failure_gets_credential_guidance (0.00s)
    --- PASS: TestSyncFailureError/entitlement_failure_passes_through (0.00s)
    --- PASS: TestSyncFailureError/entitlement_failure_with_re-wrapped_details_passes_through (0.00s)
    --- PASS: TestSyncFailureError/permission_denied_without_entitlement_detail_gets_credential_guidance (0.00s)
    --- PASS: TestSyncFailureError/server_internal_error_passes_through (0.00s)
    --- PASS: TestSyncFailureError/unclassifiable_error_falls_back_to_network (0.00s)
PASS
ok  	github.com/safedep/pmg/cmd/cloud	0.029s
=== RUN   TestStartDaemonRejectsConfigLoadErrorBeforeLaunch
--- PASS: TestStartDaemonRejectsConfigLoadErrorBeforeLaunch (0.03s)
=== RUN   TestDaemonArgsPrependsChangedConfigFlags
--- PASS: TestDaemonArgsPrependsChangedConfigFlags (0.00s)
=== RUN   TestStopExitError
=== RUN   TestStopExitError/no_flag,_blocks_present_->_nil
=== RUN   TestStopExitError/flag,_no_blocks_->_nil
=== RUN   TestStopExitError/flag,_blocks_present_->_error
=== RUN   TestStopExitError/flag,_crash_(unverified_state)_->_fail_closed
=== RUN   TestStopExitError/no_flag,_crash_->_nil
--- PASS: TestStopExitError (0.00s)
    --- PASS: TestStopExitError/no_flag,_blocks_present_->_nil (0.00s)
    --- PASS: TestStopExitError/flag,_no_blocks_->_nil (0.00s)
    --- PASS: TestStopExitError/flag,_blocks_present_->_error (0.00s)
    --- PASS: TestStopExitError/flag,_crash_(unverified_state)_->_fail_closed (0.00s)
    --- PASS: TestStopExitError/no_flag,_crash_->_nil (0.00s)
PASS
ok  	github.com/safedep/pmg/cmd/proxy	0.112s
=== RUN   TestAllow_PositionalSaved
--- PASS: TestAllow_PositionalSaved (0.00s)
=== RUN   TestAllow_LastAllPromotesFromCache
--- PASS: TestAllow_LastAllPromotesFromCache (0.01s)
=== RUN   TestAllow_LastPromotesPrimaryOnly
--- PASS: TestAllow_LastPromotesPrimaryOnly (0.00s)
=== RUN   TestAllow_LastNoCacheErrors
--- PASS: TestAllow_LastNoCacheErrors (0.00s)
=== RUN   TestAllow_RefusesSensitiveTargetWithoutForce
--- PASS: TestAllow_RefusesSensitiveTargetWithoutForce (0.00s)
=== RUN   TestAllow_SensitiveTargetWithForceSaves
--- PASS: TestAllow_SensitiveTargetWithForceSaves (0.00s)
=== RUN   TestAllow_Dedupes
--- PASS: TestAllow_Dedupes (0.00s)
=== RUN   TestAllow_NothingToSaveErrors
--- PASS: TestAllow_NothingToSaveErrors (0.00s)
=== RUN   TestAllow_AllWithoutLastErrors
--- PASS: TestAllow_AllWithoutLastErrors (0.00s)
=== RUN   TestAllow_InvalidPositionalRejected
--- PASS: TestAllow_InvalidPositionalRejected (0.00s)
=== RUN   TestAllow_RefusedUnderLockdown
--- PASS: TestAllow_RefusedUnderLockdown (0.00s)
=== RUN   TestAllow_LastNormalizesRelativeTargets
--- PASS: TestAllow_LastNormalizesRelativeTargets (0.00s)
=== RUN   TestAllow_LastRefusesOutputDerivedReport
--- PASS: TestAllow_LastRefusesOutputDerivedReport (0.00s)
=== RUN   TestAllow_LastPromotesEnvScrub
--- PASS: TestAllow_LastPromotesEnvScrub (0.00s)
=== RUN   TestAllow_SecretEnvNameNeedsForce
--- PASS: TestAllow_SecretEnvNameNeedsForce (0.00s)
=== RUN   TestFilterByDriver
=== RUN   TestFilterByDriver/driver=
=== RUN   TestFilterByDriver/driver=seatbelt
=== RUN   TestFilterByDriver/driver=bubblewrap
=== RUN   TestFilterByDriver/driver=landlock
--- PASS: TestFilterByDriver (0.00s)
    --- PASS: TestFilterByDriver/driver= (0.00s)
    --- PASS: TestFilterByDriver/driver=seatbelt (0.00s)
    --- PASS: TestFilterByDriver/driver=bubblewrap (0.00s)
    --- PASS: TestFilterByDriver/driver=landlock (0.00s)
=== RUN   TestExitCodeForResults
=== RUN   TestExitCodeForResults/all_ok
=== RUN   TestExitCodeForResults/warn_is_ok
=== RUN   TestExitCodeForResults/skipped_is_ok
=== RUN   TestExitCodeForResults/fail_trips
=== RUN   TestExitCodeForResults/empty_is_ok
--- PASS: TestExitCodeForResults (0.00s)
    --- PASS: TestExitCodeForResults/all_ok (0.00s)
    --- PASS: TestExitCodeForResults/warn_is_ok (0.00s)
    --- PASS: TestExitCodeForResults/skipped_is_ok (0.00s)
    --- PASS: TestExitCodeForResults/fail_trips (0.00s)
    --- PASS: TestExitCodeForResults/empty_is_ok (0.00s)
=== RUN   TestRenderHuman_ContainsKeySubstrings
--- PASS: TestRenderHuman_ContainsKeySubstrings (0.00s)
=== RUN   TestRunDoctor_JSONRoundtrip
--- PASS: TestRunDoctor_JSONRoundtrip (0.00s)
=== RUN   TestRunDoctor_HumanSuccess
--- PASS: TestRunDoctor_HumanSuccess (0.00s)
=== RUN   TestRunDoctor_UnknownDriver
--- PASS: TestRunDoctor_UnknownDriver (0.00s)
=== RUN   TestDoctorCommandRejectsUnexpectedArgsWithUsage
--- PASS: TestDoctorCommandRejectsUnexpectedArgsWithUsage (0.00s)
=== RUN   TestDoctorCommandRuntimeErrorUsesSandboxErrorExit
--- PASS: TestDoctorCommandRuntimeErrorUsesSandboxErrorExit (0.00s)
=== RUN   TestRunDoctor_DriverFilter
--- PASS: TestRunDoctor_DriverFilter (0.00s)
=== RUN   TestDoctorFailError_ExitCode
--- PASS: TestDoctorFailError_ExitCode (0.00s)
=== RUN   TestExplainLastEmptyCache
--- PASS: TestExplainLastEmptyCache (0.00s)
=== RUN   TestExplainLastRendersHuman
--- PASS: TestExplainLastRendersHuman (0.00s)
=== RUN   TestExplainLastJSON
--- PASS: TestExplainLastJSON (0.00s)
=== RUN   TestExplainLastRejectsCacheRecordWithNilReport
--- PASS: TestExplainLastRejectsCacheRecordWithNilReport (0.01s)
=== RUN   TestExplainStdinValid
--- PASS: TestExplainStdinValid (0.00s)
=== RUN   TestExplainStdinInvalidJSON
--- PASS: TestExplainStdinInvalidJSON (0.00s)
=== RUN   TestExplainStdinSchemaVersion
=== RUN   TestExplainStdinSchemaVersion/missing_schema_version
=== RUN   TestExplainStdinSchemaVersion/unknown_schema_version
--- PASS: TestExplainStdinSchemaVersion (0.00s)
    --- PASS: TestExplainStdinSchemaVersion/missing_schema_version (0.00s)
    --- PASS: TestExplainStdinSchemaVersion/unknown_schema_version (0.00s)
=== RUN   TestExplainMutualExclusion
--- PASS: TestExplainMutualExclusion (0.00s)
=== RUN   TestExplainRejectsUnexpectedArgsWithUsage
--- PASS: TestExplainRejectsUnexpectedArgsWithUsage (0.00s)
=== RUN   TestExplainNoMode
--- PASS: TestExplainNoMode (0.00s)
=== RUN   TestExplainLastJSONEnvScrubRemediation
--- PASS: TestExplainLastJSONEnvScrubRemediation (0.00s)
=== RUN   TestExplainLastJSONEnvRemediationSurvivesDenialPrimary
--- PASS: TestExplainLastJSONEnvRemediationSurvivesDenialPrimary (0.00s)
=== RUN   TestExplainLastJSONEnvRemediationOmitsOddNames
--- PASS: TestExplainLastJSONEnvRemediationOmitsOddNames (0.00s)
=== RUN   TestExplainLastJSONEnvRemediationOmitsSecretNames
--- PASS: TestExplainLastJSONEnvRemediationOmitsSecretNames (0.00s)
=== RUN   TestWrapUsefulPreservesContextForConvertibleErrors
--- PASS: TestWrapUsefulPreservesContextForConvertibleErrors (0.00s)
=== RUN   TestWrapUsefulLeavesExistingUsefulErrorsUnchanged
--- PASS: TestWrapUsefulLeavesExistingUsefulErrorsUnchanged (0.00s)
=== RUN   TestPresetListHuman
--- PASS: TestPresetListHuman (0.00s)
=== RUN   TestPresetListFilters
=== RUN   TestPresetListFilters/label_filter
=== RUN   TestPresetListFilters/author_filter_case-insensitive
=== RUN   TestPresetListFilters/no_matches
--- PASS: TestPresetListFilters (0.01s)
    --- PASS: TestPresetListFilters/label_filter (0.00s)
    --- PASS: TestPresetListFilters/author_filter_case-insensitive (0.00s)
    --- PASS: TestPresetListFilters/no_matches (0.00s)
=== RUN   TestPresetShow
=== RUN   TestPresetShow/human_output_includes_YAML_with_threat_notes
=== RUN   TestPresetShow/json_output_includes_rules
=== RUN   TestPresetShow/unknown_preset_is_NotFound
--- PASS: TestPresetShow (0.00s)
    --- PASS: TestPresetShow/human_output_includes_YAML_with_threat_notes (0.00s)
    --- PASS: TestPresetShow/json_output_includes_rules (0.00s)
    --- PASS: TestPresetShow/unknown_preset_is_NotFound (0.00s)
=== RUN   TestPresetLint
=== RUN   TestPresetLint/valid_file_passes
=== RUN   TestPresetLint/invalid_file_fails_with_count
--- PASS: TestPresetLint (0.00s)
    --- PASS: TestPresetLint/valid_file_passes (0.00s)
    --- PASS: TestPresetLint/invalid_file_fails_with_count (0.00s)
=== RUN   TestAllowPresetEntries
=== RUN   TestAllowPresetEntries/known_preset_saves_to_overlay_by_reference
=== RUN   TestAllowPresetEntries/unknown_preset_fails_at_save_time
--- PASS: TestAllowPresetEntries (0.00s)
    --- PASS: TestAllowPresetEntries/known_preset_saves_to_overlay_by_reference (0.00s)
    --- PASS: TestAllowPresetEntries/unknown_preset_fails_at_save_time (0.00s)
=== RUN   TestPresetInit
=== RUN   TestPresetInit/scaffolds_a_valid_preset_that_loads_from_the_user_dir
=== RUN   TestPresetInit/refuses_builtin_names
=== RUN   TestPresetInit/refuses_existing_files
=== RUN   TestPresetInit/refuses_invalid_names
--- PASS: TestPresetInit (0.01s)
    --- PASS: TestPresetInit/scaffolds_a_valid_preset_that_loads_from_the_user_dir (0.00s)
    --- PASS: TestPresetInit/refuses_builtin_names (0.00s)
    --- PASS: TestPresetInit/refuses_existing_files (0.00s)
    --- PASS: TestPresetInit/refuses_invalid_names (0.00s)
=== RUN   TestPresetEdit
=== RUN   TestPresetEdit/valid_edit_passes
=== RUN   TestPresetEdit/edit_that_breaks_the_preset_fails_validation
=== RUN   TestPresetEdit/builtin_preset_is_not_editable
=== RUN   TestPresetEdit/unknown_preset_is_not_found
=== RUN   TestPresetEdit/shadowed_user_preset_warns
--- PASS: TestPresetEdit (0.02s)
    --- PASS: TestPresetEdit/valid_edit_passes (0.01s)
    --- PASS: TestPresetEdit/edit_that_breaks_the_preset_fails_validation (0.01s)
    --- PASS: TestPresetEdit/builtin_preset_is_not_editable (0.00s)
    --- PASS: TestPresetEdit/unknown_preset_is_not_found (0.00s)
    --- PASS: TestPresetEdit/shadowed_user_preset_warns (0.00s)
=== RUN   TestProfileDiffSameProfileNoOutput
--- PASS: TestProfileDiffSameProfileNoOutput (0.00s)
=== RUN   TestProfileDiffDistinctProfiles
--- PASS: TestProfileDiffDistinctProfiles (0.00s)
=== RUN   TestProfileDiffDriverNative
--- PASS: TestProfileDiffDriverNative (4.69s)
=== RUN   TestProfileDiffUnknownProfile
--- PASS: TestProfileDiffUnknownProfile (0.01s)
=== RUN   TestProfileDiffUnknownDriver
--- PASS: TestProfileDiffUnknownDriver (0.00s)
=== RUN   TestProfileDiffMissingProfileShowsUsage
--- PASS: TestProfileDiffMissingProfileShowsUsage (0.00s)
=== RUN   TestProfileDiffCWDOverride
--- PASS: TestProfileDiffCWDOverride (0.01s)
=== RUN   TestDiffPresentErrorExitCode
--- PASS: TestDiffPresentErrorExitCode (0.00s)
=== RUN   TestDiffOpErrorExitCode
--- PASS: TestDiffOpErrorExitCode (0.00s)
=== RUN   TestProfileEdit_HappyPath
--- PASS: TestProfileEdit_HappyPath (0.02s)
=== RUN   TestProfileEdit_VisualTakesPrecedenceOverEditor
--- PASS: TestProfileEdit_VisualTakesPrecedenceOverEditor (0.01s)
=== RUN   TestProfileEdit_BuiltinRefused
--- PASS: TestProfileEdit_BuiltinRefused (0.01s)
=== RUN   TestProfileEdit_UnknownProfile
--- PASS: TestProfileEdit_UnknownProfile (0.00s)
=== RUN   TestProfileEdit_EditorFailure
--- PASS: TestProfileEdit_EditorFailure (0.01s)
=== RUN   TestProfileEdit_InvalidAfterEditKeepsFile
--- PASS: TestProfileEdit_InvalidAfterEditKeepsFile (0.01s)
=== RUN   TestProfileEdit_LintWarningsShown
--- PASS: TestProfileEdit_LintWarningsShown (0.01s)
=== RUN   TestProfileEdit_ShadowedProfileWarns
--- PASS: TestProfileEdit_ShadowedProfileWarns (0.00s)
=== RUN   TestProfileInit_HappyPath_InheritsBuiltin
--- PASS: TestProfileInit_HappyPath_InheritsBuiltin (0.01s)
=== RUN   TestProfileInit_Standalone
--- PASS: TestProfileInit_Standalone (0.01s)
=== RUN   TestProfileInit_DefaultPackageManager
--- PASS: TestProfileInit_DefaultPackageManager (0.01s)
=== RUN   TestProfileInit_RefuseOverwrite
--- PASS: TestProfileInit_RefuseOverwrite (0.02s)
=== RUN   TestProfileInit_MissingNameShowsInstruction
--- PASS: TestProfileInit_MissingNameShowsInstruction (0.00s)
=== RUN   TestProfileInit_InvalidName
=== RUN   TestProfileInit_InvalidName/relative_traversal
=== RUN   TestProfileInit_InvalidName/absolute
=== RUN   TestProfileInit_InvalidName/space
=== RUN   TestProfileInit_InvalidName/leading_dash
=== RUN   TestProfileInit_InvalidName/leading_underscore
=== RUN   TestProfileInit_InvalidName/empty
=== RUN   TestProfileInit_InvalidName/slash
--- PASS: TestProfileInit_InvalidName (0.00s)
    --- PASS: TestProfileInit_InvalidName/relative_traversal (0.00s)
    --- PASS: TestProfileInit_InvalidName/absolute (0.00s)
    --- PASS: TestProfileInit_InvalidName/space (0.00s)
    --- PASS: TestProfileInit_InvalidName/leading_dash (0.00s)
    --- PASS: TestProfileInit_InvalidName/leading_underscore (0.00s)
    --- PASS: TestProfileInit_InvalidName/empty (0.00s)
    --- PASS: TestProfileInit_InvalidName/slash (0.00s)
=== RUN   TestProfileInit_UnknownBuiltin
--- PASS: TestProfileInit_UnknownBuiltin (0.00s)
=== RUN   TestProfileInit_StdoutIsExactlyThePath
--- PASS: TestProfileInit_StdoutIsExactlyThePath (0.03s)
=== RUN   TestProfileInit_CreatesMissingParentDir
--- PASS: TestProfileInit_CreatesMissingParentDir (0.01s)
=== RUN   TestProfileNameRegex
--- PASS: TestProfileNameRegex (0.00s)
=== RUN   TestProfileInit_ScaffoldSnippet
--- PASS: TestProfileInit_ScaffoldSnippet (0.02s)
=== RUN   TestProfileLint_BuiltinClean
--- PASS: TestProfileLint_BuiltinClean (0.00s)
=== RUN   TestProfileLint_JSONOutput
--- PASS: TestProfileLint_JSONOutput (0.02s)
=== RUN   TestProfileLint_StrictFailsOnWarn
--- PASS: TestProfileLint_StrictFailsOnWarn (0.01s)
=== RUN   TestProfileLint_NoStrictWarnSucceeds
--- PASS: TestProfileLint_NoStrictWarnSucceeds (0.01s)
=== RUN   TestProfileLint_VerboseShowsInfo
=== RUN   TestProfileLint_VerboseShowsInfo/default_hides_info
=== RUN   TestProfileLint_VerboseShowsInfo/verbose_shows_info
--- PASS: TestProfileLint_VerboseShowsInfo (0.01s)
    --- PASS: TestProfileLint_VerboseShowsInfo/default_hides_info (0.00s)
    --- PASS: TestProfileLint_VerboseShowsInfo/verbose_shows_info (0.01s)
=== RUN   TestProfileLint_UnknownProfile
--- PASS: TestProfileLint_UnknownProfile (0.00s)
=== RUN   TestProfileLintMissingTargetShowsUsage
--- PASS: TestProfileLintMissingTargetShowsUsage (0.00s)
=== RUN   TestProfileLint_InvalidYAMLReturnsInvalidArgument
--- PASS: TestProfileLint_InvalidYAMLReturnsInvalidArgument (0.01s)
=== RUN   TestProfileLint_LiteralPath
--- PASS: TestProfileLint_LiteralPath (0.03s)
=== RUN   TestProfileListHuman
--- PASS: TestProfileListHuman (0.00s)
=== RUN   TestProfileListJSON
--- PASS: TestProfileListJSON (0.01s)
=== RUN   TestProfileListShadowedTag
--- PASS: TestProfileListShadowedTag (0.01s)
=== RUN   TestProfileListRegistryFailureReturnsUseful
--- PASS: TestProfileListRegistryFailureReturnsUseful (0.00s)
=== RUN   TestProfileListRegistryPermissionErrorReturnsPermissionDenied
--- PASS: TestProfileListRegistryPermissionErrorReturnsPermissionDenied (0.00s)
=== RUN   TestProfileListRejectsUnexpectedArgs
--- PASS: TestProfileListRejectsUnexpectedArgs (0.00s)
=== RUN   TestProfileShowRaw
--- PASS: TestProfileShowRaw (0.01s)
=== RUN   TestProfileShowResolved
--- PASS: TestProfileShowResolved (0.01s)
=== RUN   TestProfileShowJSONRaw
--- PASS: TestProfileShowJSONRaw (0.01s)
=== RUN   TestProfileShowUnknownDriver
--- PASS: TestProfileShowUnknownDriver (0.00s)
=== RUN   TestProfileShowUnknownProfileReturnsNotFound
--- PASS: TestProfileShowUnknownProfileReturnsNotFound (0.00s)
=== RUN   TestProfileShowMissingNameShowsUsage
--- PASS: TestProfileShowMissingNameShowsUsage (0.00s)
=== RUN   TestProfileShowDriverNative
--- PASS: TestProfileShowDriverNative (0.16s)
=== RUN   TestProfileShowDriverNonNativeErrors
--- PASS: TestProfileShowDriverNonNativeErrors (0.01s)
=== RUN   TestProjectList_Empty
--- PASS: TestProjectList_Empty (0.00s)
=== RUN   TestProjectList_Human
--- PASS: TestProjectList_Human (0.00s)
=== RUN   TestProjectList_JSON
--- PASS: TestProjectList_JSON (0.00s)
=== RUN   TestProjectList_JSONEmpty
--- PASS: TestProjectList_JSONEmpty (0.00s)
=== RUN   TestProjectReset_RequiresYes
--- PASS: TestProjectReset_RequiresYes (0.00s)
=== RUN   TestProjectReset_WithYesDeletes
--- PASS: TestProjectReset_WithYesDeletes (0.00s)
=== RUN   TestProjectReset_MissingIsNoop
--- PASS: TestProjectReset_MissingIsNoop (0.00s)
=== RUN   TestProjectShow_Empty
--- PASS: TestProjectShow_Empty (0.00s)
=== RUN   TestProjectShow_WithEntries
--- PASS: TestProjectShow_WithEntries (0.00s)
=== RUN   TestProjectShow_JSON
--- PASS: TestProjectShow_JSON (0.00s)
=== RUN   TestProjectShow_JSONEmpty
--- PASS: TestProjectShow_JSONEmpty (0.00s)
=== RUN   TestViolationsList_EmptyCache
--- PASS: TestViolationsList_EmptyCache (0.00s)
=== RUN   TestViolationsList_TwoEntriesNewestFirst
--- PASS: TestViolationsList_TwoEntriesNewestFirst (0.00s)
=== RUN   TestViolationsList_LimitOne
--- PASS: TestViolationsList_LimitOne (0.00s)
=== RUN   TestViolationsListRejectsUnexpectedArgs
--- PASS: TestViolationsListRejectsUnexpectedArgs (0.00s)
=== RUN   TestViolationsListRejectsNegativeLimit
--- PASS: TestViolationsListRejectsNegativeLimit (0.00s)
=== RUN   TestViolationsList_LimitZeroReturnsAll
--- PASS: TestViolationsList_LimitZeroReturnsAll (0.00s)
=== RUN   TestViolationsList_JSON
--- PASS: TestViolationsList_JSON (0.00s)
=== RUN   TestViolationsList_NoViolations_RendersDash
--- PASS: TestViolationsList_NoViolations_RendersDash (0.00s)
=== RUN   TestViolationsList_NoViolations_JSONOmitsPrimary
--- PASS: TestViolationsList_NoViolations_JSONOmitsPrimary (0.00s)
=== RUN   TestViolationsList_JSONNamesScrubbedEnv
--- PASS: TestViolationsList_JSONNamesScrubbedEnv (0.00s)
=== RUN   TestViolationsList_JSONOmitsScrubbedEnvWhenNoScrubs
--- PASS: TestViolationsList_JSONOmitsScrubbedEnvWhenNoScrubs (0.00s)
PASS
ok  	github.com/safedep/pmg/cmd/sandbox	5.418s
=== RUN   TestRunCache_NoFile
--- PASS: TestRunCache_NoFile (0.01s)
=== RUN   TestCertInstallGeneratesSavesAndInstalls
--- PASS: TestCertInstallGeneratesSavesAndInstalls (0.09s)
=== RUN   TestCertInstallIdempotentWhenAlreadyTrusted
--- PASS: TestCertInstallIdempotentWhenAlreadyTrusted (0.08s)
=== RUN   TestCertInstallLinuxUserNoopIsFriendly
--- PASS: TestCertInstallLinuxUserNoopIsFriendly (0.10s)
=== RUN   TestCertInstallForceRotates
--- PASS: TestCertInstallForceRotates (0.22s)
=== RUN   TestErrIfRunningUnderSudo
--- PASS: TestErrIfRunningUnderSudo (0.00s)
=== RUN   TestCertInstallReplacesCorruptedCA
--- PASS: TestCertInstallReplacesCorruptedCA (0.14s)
=== RUN   TestCertUninstallPurgeDeletesFiles
--- PASS: TestCertUninstallPurgeDeletesFiles (0.07s)
=== RUN   TestCertStatusReportsDrift

PMG CA Certificate
--------------------
Cert Present             : true
Expires                  : 2036-10-25T20:22:56Z
Fingerprint              : 12e5f3089a608bb2e108371aa8155bb30f4958b6009977c1f3c508c7b24481c0
Key Present              : false
Trusted (system)         : false
Trusted (user)           : false
--- PASS: TestCertStatusReportsDrift (0.05s)
=== RUN   TestCACheckAbsentIsWarn
--- PASS: TestCACheckAbsentIsWarn (0.00s)
=== RUN   TestCACheckTrustedIsPass
--- PASS: TestCACheckTrustedIsPass (0.14s)
=== RUN   TestCACheckOnDiskNotTrustedMacWinIsFail
--- PASS: TestCACheckOnDiskNotTrustedMacWinIsFail (0.04s)
=== RUN   TestCACheckOnDiskNotTrustedLinuxIsWarn
--- PASS: TestCACheckOnDiskNotTrustedLinuxIsWarn (0.27s)
=== RUN   TestPathContainsDir
--- PASS: TestPathContainsDir (0.00s)
=== RUN   TestSystemInstallAliasesPassDoesNotActivateInterception
--- PASS: TestSystemInstallAliasesPassDoesNotActivateInterception (0.00s)
=== RUN   TestAliasesInstalledActivatesInterception
--- PASS: TestAliasesInstalledActivatesInterception (0.00s)
=== RUN   TestShimInPathImpliesInterception
--- PASS: TestShimInPathImpliesInterception (0.00s)
=== RUN   TestClassifyPackageManagerResolutions
--- PASS: TestClassifyPackageManagerResolutions (0.00s)
=== RUN   TestClassifyPackageManagerResolutionsAcceptsEitherShimDir
--- PASS: TestClassifyPackageManagerResolutionsAcceptsEitherShimDir (0.00s)
=== RUN   TestCheckSystemBinaryResult
--- PASS: TestCheckSystemBinaryResult (0.00s)
=== RUN   TestCheckEventLogDirResult
=== RUN   TestCheckEventLogDirResult/skipped_when_event_logging_disabled
=== RUN   TestCheckEventLogDirResult/missing_directory_fails
=== RUN   TestCheckEventLogDirResult/file_instead_of_directory_fails
=== RUN   TestCheckEventLogDirResult/writable_directory_passes
=== RUN   TestCheckEventLogDirResult/unwritable_directory_fails_with_triaged_remedy
    doctor_test.go:144: running as root: directory permissions are not enforced
--- PASS: TestCheckEventLogDirResult (0.00s)
    --- PASS: TestCheckEventLogDirResult/skipped_when_event_logging_disabled (0.00s)
    --- PASS: TestCheckEventLogDirResult/missing_directory_fails (0.00s)
    --- PASS: TestCheckEventLogDirResult/file_instead_of_directory_fails (0.00s)
    --- PASS: TestCheckEventLogDirResult/writable_directory_passes (0.00s)
    --- SKIP: TestCheckEventLogDirResult/unwritable_directory_fails_with_triaged_remedy (0.00s)
=== RUN   TestCheckProxyRegistriesResult
=== RUN   TestCheckProxyRegistriesResult/load_error_fails
=== RUN   TestCheckProxyRegistriesResult/no_registries_passes
=== RUN   TestCheckProxyRegistriesResult/https_endpoints_pass
=== RUN   TestCheckProxyRegistriesResult/plain_http_endpoint_warns
=== RUN   TestCheckProxyRegistriesResult/endpoint_on_a_built-in_host_fails_like_proxy_startup
=== RUN   TestCheckProxyRegistriesResult/endpoint_on_a_reserved_go_host_fails_like_proxy_startup
--- PASS: TestCheckProxyRegistriesResult (0.00s)
    --- PASS: TestCheckProxyRegistriesResult/load_error_fails (0.00s)
    --- PASS: TestCheckProxyRegistriesResult/no_registries_passes (0.00s)
    --- PASS: TestCheckProxyRegistriesResult/https_endpoints_pass (0.00s)
    --- PASS: TestCheckProxyRegistriesResult/plain_http_endpoint_warns (0.00s)
    --- PASS: TestCheckProxyRegistriesResult/endpoint_on_a_built-in_host_fails_like_proxy_startup (0.00s)
    --- PASS: TestCheckProxyRegistriesResult/endpoint_on_a_reserved_go_host_fails_like_proxy_startup (0.00s)
=== RUN   TestRequireSystemInstallSupported
--- PASS: TestRequireSystemInstallSupported (0.00s)
=== RUN   TestInstallSystemRequiresRoot
--- PASS: TestInstallSystemRequiresRoot (0.00s)
=== RUN   TestDeriveStatus
=== RUN   TestDeriveStatus/no_interception_is_unprotected
=== RUN   TestDeriveStatus/insecure_installation_forces_unprotected_despite_active_interception
=== RUN   TestDeriveStatus/empty_results_is_unprotected
=== RUN   TestDeriveStatus/intercepting_and_all_pass_is_protected
=== RUN   TestDeriveStatus/intercepting_with_a_warn_is_degraded
=== RUN   TestDeriveStatus/intercepting_via_aliases_with_a_fail_elsewhere_is_degraded_not_unprotected
=== RUN   TestDeriveStatus/failing_protection_probe_overrides_active_interception
--- PASS: TestDeriveStatus (0.00s)
    --- PASS: TestDeriveStatus/no_interception_is_unprotected (0.00s)
    --- PASS: TestDeriveStatus/insecure_installation_forces_unprotected_despite_active_interception (0.00s)
    --- PASS: TestDeriveStatus/empty_results_is_unprotected (0.00s)
    --- PASS: TestDeriveStatus/intercepting_and_all_pass_is_protected (0.00s)
    --- PASS: TestDeriveStatus/intercepting_with_a_warn_is_degraded (0.00s)
    --- PASS: TestDeriveStatus/intercepting_via_aliases_with_a_fail_elsewhere_is_degraded_not_unprotected (0.00s)
    --- PASS: TestDeriveStatus/failing_protection_probe_overrides_active_interception (0.00s)
=== RUN   TestStatusString
--- PASS: TestStatusString (0.00s)
=== RUN   TestToStatusChecks
--- PASS: TestToStatusChecks (0.00s)
=== RUN   TestCountStatuses
--- PASS: TestCountStatuses (0.00s)
=== RUN   TestBuildDoctorReport
=== RUN   TestBuildDoctorReport/degraded_superset_carries_layers,_shell,_and_summary
=== RUN   TestBuildDoctorReport/failing_protection_probe_forces_unprotected_despite_active_shims
=== RUN   TestBuildDoctorReport/insecure_installation_reports_unprotected_with_threat_intel_off
--- PASS: TestBuildDoctorReport (0.01s)
    --- PASS: TestBuildDoctorReport/degraded_superset_carries_layers,_shell,_and_summary (0.00s)
    --- PASS: TestBuildDoctorReport/failing_protection_probe_forces_unprotected_despite_active_shims (0.00s)
    --- PASS: TestBuildDoctorReport/insecure_installation_reports_unprotected_with_threat_intel_off (0.00s)
=== RUN   TestCollectShellIntegration
=== RUN   TestCollectShellIntegration/aliases_and_shims_active
=== RUN   TestCollectShellIntegration/system_install:_aliases_not_interception,_shim_path_failing
--- PASS: TestCollectShellIntegration (0.00s)
    --- PASS: TestCollectShellIntegration/aliases_and_shims_active (0.00s)
    --- PASS: TestCollectShellIntegration/system_install:_aliases_not_interception,_shim_path_failing (0.00s)
=== RUN   TestFindCheck
--- PASS: TestFindCheck (0.00s)
=== RUN   TestWriteStatusJSONSchema
--- PASS: TestWriteStatusJSONSchema (0.00s)
=== RUN   TestCollectConfigInfo
=== RUN   TestCollectConfigInfo/user_config_source
--- PASS: TestCollectConfigInfo (0.00s)
    --- PASS: TestCollectConfigInfo/user_config_source (0.00s)
=== RUN   TestCollectSecurityInfo
--- PASS: TestCollectSecurityInfo (0.00s)
=== RUN   TestCollectSandboxPolicies
=== RUN   TestCollectSandboxPolicies/no_policies_is_nil
=== RUN   TestCollectSandboxPolicies/enabled_maps_to_profile,_disabled_maps_to_disabled
--- PASS: TestCollectSandboxPolicies (0.00s)
    --- PASS: TestCollectSandboxPolicies/no_policies_is_nil (0.00s)
    --- PASS: TestCollectSandboxPolicies/enabled_maps_to_profile,_disabled_maps_to_disabled (0.00s)
=== RUN   TestCollectCloudInfo
=== RUN   TestCollectCloudInfo/disabled_cloud_is_omitted
=== RUN   TestCollectCloudInfo/enabled_cloud_carries_endpoint_and_sync_details
--- PASS: TestCollectCloudInfo (0.01s)
    --- PASS: TestCollectCloudInfo/disabled_cloud_is_omitted (0.00s)
    --- PASS: TestCollectCloudInfo/enabled_cloud_carries_endpoint_and_sync_details (0.01s)
=== RUN   TestStatusReportJSONParity
--- PASS: TestStatusReportJSONParity (0.00s)
PASS
ok  	github.com/safedep/pmg/cmd/setup	1.256s
=== RUN   TestCloudAutoSyncDefaults
--- PASS: TestCloudAutoSyncDefaults (0.00s)
=== RUN   TestCloudAutoSyncEnvOverridesDefaults
=== RUN   TestCloudAutoSyncEnvOverridesDefaults/PMG_CLOUD_AUTO_SYNC_ENABLED=false_flips_the_default
=== RUN   TestCloudAutoSyncEnvOverridesDefaults/PMG_CLOUD_AUTO_SYNC_MIN_INTERVAL_is_parsed_as_duration
=== RUN   TestCloudAutoSyncEnvOverridesDefaults/PMG_CLOUD_AUTO_SYNC_TIMEOUT_is_parsed_as_duration
--- PASS: TestCloudAutoSyncEnvOverridesDefaults (0.01s)
    --- PASS: TestCloudAutoSyncEnvOverridesDefaults/PMG_CLOUD_AUTO_SYNC_ENABLED=false_flips_the_default (0.00s)
    --- PASS: TestCloudAutoSyncEnvOverridesDefaults/PMG_CLOUD_AUTO_SYNC_MIN_INTERVAL_is_parsed_as_duration (0.00s)
    --- PASS: TestCloudAutoSyncEnvOverridesDefaults/PMG_CLOUD_AUTO_SYNC_TIMEOUT_is_parsed_as_duration (0.00s)
=== RUN   TestCloudAutoSyncConfigFileMerge
--- PASS: TestCloudAutoSyncConfigFileMerge (0.00s)
=== RUN   TestCloudSyncPathHelpers
--- PASS: TestCloudSyncPathHelpers (0.00s)
=== RUN   TestRejectManagedFlagOverrides
=== RUN   TestRejectManagedFlagOverrides/locked_blocks_a_managed_flag
=== RUN   TestRejectManagedFlagOverrides/locked_blocks_sandbox-allow
=== RUN   TestRejectManagedFlagOverrides/locked_allows_dry-run
=== RUN   TestRejectManagedFlagOverrides/locked_allows_no_flags
=== RUN   TestRejectManagedFlagOverrides/unlocked_allows_a_managed_flag
--- PASS: TestRejectManagedFlagOverrides (0.00s)
    --- PASS: TestRejectManagedFlagOverrides/locked_blocks_a_managed_flag (0.00s)
    --- PASS: TestRejectManagedFlagOverrides/locked_blocks_sandbox-allow (0.00s)
    --- PASS: TestRejectManagedFlagOverrides/locked_allows_dry-run (0.00s)
    --- PASS: TestRejectManagedFlagOverrides/locked_allows_no_flags (0.00s)
    --- PASS: TestRejectManagedFlagOverrides/unlocked_allows_a_managed_flag (0.00s)
=== RUN   TestRejectManagedFlagOverridesDetectsInheritedFlag
Error: these flags cannot override the globally managed configuration (/global/config.yml): --sandbox
Usage:
  pmg install [flags]

Flags:
  -h, --help   help for install

Global Flags:
      --dry-run                     Dry run skips execution of package manager
      --paranoid                    Enable high-security defaults (treat suspicious as malicious)
      --sandbox                     Enable sandbox mode to isolate package manager processes (EXPERIMENTAL)
      --sandbox-allow stringArray   Add runtime sandbox allow rule (type=value). Types: read, write, exec, net-connect, net-bind, env, preset
      --sandbox-enforce             Apply sandbox to all commands, not just install commands (requires --sandbox)
      --sandbox-profile string      Override sandbox policy profile (built-in name or path to custom YAML)
      --skip-dependency-cooldown    Skip dependency cooldown enforcement
      --skip-event-log              Skip event logging

--- PASS: TestRejectManagedFlagOverridesDetectsInheritedFlag (0.00s)
=== RUN   TestChangedConfigFlagArgs
--- PASS: TestChangedConfigFlagArgs (0.00s)
=== RUN   TestConfigFlagSpecsSSOT
--- PASS: TestConfigFlagSpecsSSOT (0.00s)
=== RUN   TestTemplateParsesAsYAML
--- PASS: TestTemplateParsesAsYAML (0.00s)
=== RUN   TestTemplateMatchesDefaults
--- PASS: TestTemplateMatchesDefaults (0.00s)
=== RUN   TestTemplateHasCommentedRegistryExample
--- PASS: TestTemplateHasCommentedRegistryExample (0.00s)
=== RUN   TestConfigIsNeverNil
--- PASS: TestConfigIsNeverNil (0.00s)
=== RUN   TestConfigHasDefaultValues
=== RUN   TestConfigHasDefaultValues/with_non-existent_config_directory
=== RUN   TestConfigHasDefaultValues/when_no_config_directory_is_set
--- PASS: TestConfigHasDefaultValues (0.00s)
    --- PASS: TestConfigHasDefaultValues/with_non-existent_config_directory (0.00s)
    --- PASS: TestConfigHasDefaultValues/when_no_config_directory_is_set (0.00s)
=== RUN   TestPartialConfigFallsBackToDefaults
--- PASS: TestPartialConfigFallsBackToDefaults (0.00s)
=== RUN   TestPartialConfigWithNestedOverride
--- PASS: TestPartialConfigWithNestedOverride (0.00s)
=== RUN   TestProxyInstallOnlyConfig
=== RUN   TestProxyInstallOnlyConfig/defaults_to_false
=== RUN   TestProxyInstallOnlyConfig/can_be_set_to_true_via_config_file
--- PASS: TestProxyInstallOnlyConfig (0.00s)
    --- PASS: TestProxyInstallOnlyConfig/defaults_to_false (0.00s)
    --- PASS: TestProxyInstallOnlyConfig/can_be_set_to_true_via_config_file (0.00s)
=== RUN   TestConfigPrecedence
=== RUN   TestConfigPrecedence/env_var_sets_legacy_flat_field
=== RUN   TestConfigPrecedence/config_file_overrides_default
=== RUN   TestConfigPrecedence/telemetry_can_be_disabled_via_config
=== RUN   TestConfigPrecedence/env_var_works_without_a_config_file
=== RUN   TestConfigPrecedence/default_is_used_when_neither_env_var_nor_config_file_sets_the_key
=== RUN   TestConfigPrecedence/cobra_flag_overrides_env_var
--- PASS: TestConfigPrecedence (0.01s)
    --- PASS: TestConfigPrecedence/env_var_sets_legacy_flat_field (0.00s)
    --- PASS: TestConfigPrecedence/config_file_overrides_default (0.00s)
    --- PASS: TestConfigPrecedence/telemetry_can_be_disabled_via_config (0.00s)
    --- PASS: TestConfigPrecedence/env_var_works_without_a_config_file (0.00s)
    --- PASS: TestConfigPrecedence/default_is_used_when_neither_env_var_nor_config_file_sets_the_key (0.00s)
    --- PASS: TestConfigPrecedence/cobra_flag_overrides_env_var (0.00s)
=== RUN   TestConfigureSandbox
=== RUN   TestConfigureSandbox/sandbox_disabled_stays_disabled_regardless_of_command
=== RUN   TestConfigureSandbox/sandbox_enabled_with_download_command_stays_enabled
=== RUN   TestConfigureSandbox/sandbox_enabled_with_non-download_command_gets_disabled
=== RUN   TestConfigureSandbox/enforce_always_keeps_sandbox_enabled_for_non-download_command
=== RUN   TestConfigureSandbox/enforce_always_with_download_command_stays_enabled
--- PASS: TestConfigureSandbox (0.00s)
    --- PASS: TestConfigureSandbox/sandbox_disabled_stays_disabled_regardless_of_command (0.00s)
    --- PASS: TestConfigureSandbox/sandbox_enabled_with_download_command_stays_enabled (0.00s)
    --- PASS: TestConfigureSandbox/sandbox_enabled_with_non-download_command_gets_disabled (0.00s)
    --- PASS: TestConfigureSandbox/enforce_always_keeps_sandbox_enabled_for_non-download_command (0.00s)
    --- PASS: TestConfigureSandbox/enforce_always_with_download_command_stays_enabled (0.00s)
=== RUN   TestLocalDBLocation
--- PASS: TestLocalDBLocation (0.00s)
=== RUN   TestWriteTemplateConfigMergesExistingConfig
--- PASS: TestWriteTemplateConfigMergesExistingConfig (0.00s)
=== RUN   TestWriteTemplateConfigCreatesNewFile
--- PASS: TestWriteTemplateConfigCreatesNewFile (0.00s)
=== RUN   TestProxyConfigSection
=== RUN   TestProxyConfigSection/defaults_to_install_only_false
=== RUN   TestProxyConfigSection/reads_proxy_section_from_config_file
=== RUN   TestProxyConfigSection/falls_back_to_legacy_keys_from_config_file
=== RUN   TestProxyConfigSection/falls_back_to_legacy_keys_from_env_vars
=== RUN   TestProxyConfigSection/new_proxy_section_takes_precedence_over_old_keys
--- PASS: TestProxyConfigSection (0.01s)
    --- PASS: TestProxyConfigSection/defaults_to_install_only_false (0.00s)
    --- PASS: TestProxyConfigSection/reads_proxy_section_from_config_file (0.00s)
    --- PASS: TestProxyConfigSection/falls_back_to_legacy_keys_from_config_file (0.00s)
    --- PASS: TestProxyConfigSection/falls_back_to_legacy_keys_from_env_vars (0.00s)
    --- PASS: TestProxyConfigSection/new_proxy_section_takes_precedence_over_old_keys (0.00s)
=== RUN   TestIsTrustedPackageRef
--- PASS: TestIsTrustedPackageRef (0.00s)
=== RUN   TestIsTrustedPackageAllVersions
--- PASS: TestIsTrustedPackageAllVersions (0.00s)
=== RUN   TestCooldownSkip
=== RUN   TestCooldownSkip/empty_skip_list
=== RUN   TestCooldownSkip/empty_package_name
=== RUN   TestCooldownSkip/version-less_entry_skips_all_versions
=== RUN   TestCooldownSkip/version-pinned_entry_skips_only_that_version
=== RUN   TestCooldownSkip/multiple_version-pinned_entries
=== RUN   TestCooldownSkip/version-less_wins_over_version-pinned_for_same_package
=== RUN   TestCooldownSkip/name_mismatch
=== RUN   TestCooldownSkip/ecosystem_mismatch
=== RUN   TestCooldownSkip/pypi_version-less_entry
=== RUN   TestCooldownSkip/invalid_purl_skipped,_valid_match_still_found
--- PASS: TestCooldownSkip (0.00s)
    --- PASS: TestCooldownSkip/empty_skip_list (0.00s)
    --- PASS: TestCooldownSkip/empty_package_name (0.00s)
    --- PASS: TestCooldownSkip/version-less_entry_skips_all_versions (0.00s)
    --- PASS: TestCooldownSkip/version-pinned_entry_skips_only_that_version (0.00s)
    --- PASS: TestCooldownSkip/multiple_version-pinned_entries (0.00s)
    --- PASS: TestCooldownSkip/version-less_wins_over_version-pinned_for_same_package (0.00s)
    --- PASS: TestCooldownSkip/name_mismatch (0.00s)
    --- PASS: TestCooldownSkip/ecosystem_mismatch (0.00s)
    --- PASS: TestCooldownSkip/pypi_version-less_entry (0.00s)
    --- PASS: TestCooldownSkip/invalid_purl_skipped,_valid_match_still_found (0.00s)
=== RUN   TestCooldownSkipInfo_ExemptsVersion
--- PASS: TestCooldownSkipInfo_ExemptsVersion (0.00s)
=== RUN   TestCooldownSkipIsSkipListOnly
--- PASS: TestCooldownSkipIsSkipListOnly (0.00s)
=== RUN   TestManagedConfigTakesPrecedenceAndIgnoresUserFile
--- PASS: TestManagedConfigTakesPrecedenceAndIgnoresUserFile (0.01s)
=== RUN   TestManagedConfigFallsBackToUserWhenGlobalAbsent
--- PASS: TestManagedConfigFallsBackToUserWhenGlobalAbsent (0.00s)
=== RUN   TestWriteTemplateConfigNoOpWhenManaged
--- PASS: TestWriteTemplateConfigNoOpWhenManaged (0.01s)
=== RUN   TestSetConfigValueRefusedWhenManaged
--- PASS: TestSetConfigValueRefusedWhenManaged (0.00s)
=== RUN   TestEnvDoesNotOverrideLockedConfig
--- PASS: TestEnvDoesNotOverrideLockedConfig (0.00s)
=== RUN   TestEnvOverridesManagedConfigWhenNotLocked
--- PASS: TestEnvOverridesManagedConfigWhenNotLocked (0.00s)
=== RUN   TestEnvOverridesUserConfigWhenNotManaged
--- PASS: TestEnvOverridesUserConfigWhenNotManaged (0.00s)
=== RUN   TestInsecureInstallationEnvIgnoredWhenLocked
--- PASS: TestInsecureInstallationEnvIgnoredWhenLocked (0.00s)
=== RUN   TestInsecureInstallationHonoredWhenManagedNotLocked
--- PASS: TestInsecureInstallationHonoredWhenManagedNotLocked (0.00s)
=== RUN   TestInsecureInstallationEnvHonoredWhenNotManaged
--- PASS: TestInsecureInstallationEnvHonoredWhenNotManaged (0.00s)
=== RUN   TestMalformedGlobalConfigFailsClosed
--- PASS: TestMalformedGlobalConfigFailsClosed (0.00s)
=== RUN   TestRemoveUserConfigFileNeverTouchesGlobal
--- PASS: TestRemoveUserConfigFileNeverTouchesGlobal (0.00s)
=== RUN   TestWriteAndRemoveSystemTemplateConfig
--- PASS: TestWriteAndRemoveSystemTemplateConfig (0.00s)
=== RUN   TestRejectRemovedProxyOptOut
=== RUN   TestRejectRemovedProxyOptOut/no_config_file_and_no_env
=== RUN   TestRejectRemovedProxyOptOut/config_without_proxy_keys
=== RUN   TestRejectRemovedProxyOptOut/proxy.enabled_false_in_config
=== RUN   TestRejectRemovedProxyOptOut/proxy.enabled_true_in_config
=== RUN   TestRejectRemovedProxyOptOut/proxy_section_without_enabled_key
=== RUN   TestRejectRemovedProxyOptOut/legacy_proxy_mode_false_in_config
=== RUN   TestRejectRemovedProxyOptOut/legacy_proxy_mode_true_in_config
=== RUN   TestRejectRemovedProxyOptOut/legacy_proxy_mode_false_ignored_when_proxy_section_exists
=== RUN   TestRejectRemovedProxyOptOut/PMG_PROXY_ENABLED_false_in_env
=== RUN   TestRejectRemovedProxyOptOut/PMG_PROXY_MODE_false_in_env
=== RUN   TestRejectRemovedProxyOptOut/env_true_wins_over_config_false
=== RUN   TestRejectRemovedProxyOptOut/unrecognized_PMG_PROXY_ENABLED_value_falls_back_to_proxy_default
=== RUN   TestRejectRemovedProxyOptOut/proxy.enabled_numeric_0_in_config
=== RUN   TestRejectRemovedProxyOptOut/legacy_proxy_mode_numeric_0_in_config
=== RUN   TestRejectRemovedProxyOptOut/PMG_PROXY_MODE_true_does_not_override_proxy.enabled_false_in_file
=== RUN   TestRejectRemovedProxyOptOut/PMG_PROXY_MODE_false_is_inert_when_proxy_section_exists
=== RUN   TestRejectRemovedProxyOptOut/null_proxy_section_makes_legacy_proxy_mode_inert
=== RUN   TestRejectRemovedProxyOptOut/PMG_PROXY_MODE_true_wins_over_flat_proxy_mode_false_in_file
=== RUN   TestRejectRemovedProxyOptOut/PMG_PROXY_ENABLED_true_wins_over_legacy_flat_proxy_mode_false
=== RUN   TestRejectRemovedProxyOptOut/capitalized_Proxy_section_with_enabled_false
=== RUN   TestRejectRemovedProxyOptOut/capitalized_Enabled_key_in_proxy_section
=== RUN   TestRejectRemovedProxyOptOut/literal_dotted_proxy.enabled_key
=== RUN   TestRejectRemovedProxyOptOut/capitalized_legacy_Proxy_Mode_key
=== RUN   TestRejectRemovedProxyOptOut/literal_dotted_proxy.enabled_true_is_not_an_opt-out
=== RUN   TestRejectRemovedProxyOptOut/case-variant_Proxy_section_does_not_gate_the_legacy_flat_key
=== RUN   TestRejectRemovedProxyOptOut/dotted_proxy.enabled_false_was_overridden_by_legacy_proxy_mode_true
=== RUN   TestRejectRemovedProxyOptOut/null_proxy_key_with_dotted_proxy.enabled_false_is_deterministic
=== RUN   TestRejectRemovedProxyOptOut/PMG_PROXY_MODE_unparseable_value_coerced_to_false_like_cast.ToBool
=== RUN   TestRejectRemovedProxyOptOut/flat_proxy_mode_unparseable_value_coerced_to_false
=== RUN   TestRejectRemovedProxyOptOut/unrecognized_proxy.enabled_value_falls_back_to_proxy_default
--- PASS: TestRejectRemovedProxyOptOut (0.07s)
    --- PASS: TestRejectRemovedProxyOptOut/no_config_file_and_no_env (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/config_without_proxy_keys (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/proxy.enabled_false_in_config (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/proxy.enabled_true_in_config (0.01s)
    --- PASS: TestRejectRemovedProxyOptOut/proxy_section_without_enabled_key (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/legacy_proxy_mode_false_in_config (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/legacy_proxy_mode_true_in_config (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/legacy_proxy_mode_false_ignored_when_proxy_section_exists (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/PMG_PROXY_ENABLED_false_in_env (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/PMG_PROXY_MODE_false_in_env (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/env_true_wins_over_config_false (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/unrecognized_PMG_PROXY_ENABLED_value_falls_back_to_proxy_default (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/proxy.enabled_numeric_0_in_config (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/legacy_proxy_mode_numeric_0_in_config (0.01s)
    --- PASS: TestRejectRemovedProxyOptOut/PMG_PROXY_MODE_true_does_not_override_proxy.enabled_false_in_file (0.01s)
    --- PASS: TestRejectRemovedProxyOptOut/PMG_PROXY_MODE_false_is_inert_when_proxy_section_exists (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/null_proxy_section_makes_legacy_proxy_mode_inert (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/PMG_PROXY_MODE_true_wins_over_flat_proxy_mode_false_in_file (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/PMG_PROXY_ENABLED_true_wins_over_legacy_flat_proxy_mode_false (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/capitalized_Proxy_section_with_enabled_false (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/capitalized_Enabled_key_in_proxy_section (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/literal_dotted_proxy.enabled_key (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/capitalized_legacy_Proxy_Mode_key (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/literal_dotted_proxy.enabled_true_is_not_an_opt-out (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/case-variant_Proxy_section_does_not_gate_the_legacy_flat_key (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/dotted_proxy.enabled_false_was_overridden_by_legacy_proxy_mode_true (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/null_proxy_key_with_dotted_proxy.enabled_false_is_deterministic (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/PMG_PROXY_MODE_unparseable_value_coerced_to_false_like_cast.ToBool (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/flat_proxy_mode_unparseable_value_coerced_to_false (0.00s)
    --- PASS: TestRejectRemovedProxyOptOut/unrecognized_proxy.enabled_value_falls_back_to_proxy_default (0.00s)
=== RUN   TestRejectRemovedProxyOptOutLockedIgnoresEnv
=== RUN   TestRejectRemovedProxyOptOutLockedIgnoresEnv/env_opt-out_is_inert_under_lockdown
=== RUN   TestRejectRemovedProxyOptOutLockedIgnoresEnv/env_enable_cannot_rescue_a_file_opt-out_under_lockdown
--- PASS: TestRejectRemovedProxyOptOutLockedIgnoresEnv (0.01s)
    --- PASS: TestRejectRemovedProxyOptOutLockedIgnoresEnv/env_opt-out_is_inert_under_lockdown (0.01s)
    --- PASS: TestRejectRemovedProxyOptOutLockedIgnoresEnv/env_enable_cannot_rescue_a_file_opt-out_under_lockdown (0.01s)
=== RUN   TestRejectRemovedProxyOptOutDeterministic
--- PASS: TestRejectRemovedProxyOptOutDeterministic (0.00s)
=== RUN   TestValidateProxyRegistries
=== RUN   TestValidateProxyRegistries/valid_npm_registry
=== RUN   TestValidateProxyRegistries/valid_pypi_registry_with_escaped_path
=== RUN   TestValidateProxyRegistries/duplicate_name
=== RUN   TestValidateProxyRegistries/empty_name
=== RUN   TestValidateProxyRegistries/whitespace_name
=== RUN   TestValidateProxyRegistries/name_with_surrounding_whitespace
=== RUN   TestValidateProxyRegistries/unsupported_ecosystem
=== RUN   TestValidateProxyRegistries/missing_ecosystem
=== RUN   TestValidateProxyRegistries/no_endpoints
=== RUN   TestValidateProxyRegistries/empty_endpoint_url
=== RUN   TestValidateProxyRegistries/relative_endpoint_url
=== RUN   TestValidateProxyRegistries/endpoint_url_without_host
=== RUN   TestValidateProxyRegistries/unsupported_endpoint_scheme
=== RUN   TestValidateProxyRegistries/endpoint_url_credentials
=== RUN   TestValidateProxyRegistries/endpoint_url_query
=== RUN   TestValidateProxyRegistries/endpoint_url_fragment
=== RUN   TestValidateProxyRegistries/duplicate_normalized_endpoint_across_registries
=== RUN   TestValidateProxyRegistries/duplicate_endpoint_with_leading_zero_default_port
=== RUN   TestValidateProxyRegistries/duplicate_endpoint_with_escaped_path_casing
--- PASS: TestValidateProxyRegistries (0.00s)
    --- PASS: TestValidateProxyRegistries/valid_npm_registry (0.00s)
    --- PASS: TestValidateProxyRegistries/valid_pypi_registry_with_escaped_path (0.00s)
    --- PASS: TestValidateProxyRegistries/duplicate_name (0.00s)
    --- PASS: TestValidateProxyRegistries/empty_name (0.00s)
    --- PASS: TestValidateProxyRegistries/whitespace_name (0.00s)
    --- PASS: TestValidateProxyRegistries/name_with_surrounding_whitespace (0.00s)
    --- PASS: TestValidateProxyRegistries/unsupported_ecosystem (0.00s)
    --- PASS: TestValidateProxyRegistries/missing_ecosystem (0.00s)
    --- PASS: TestValidateProxyRegistries/no_endpoints (0.00s)
    --- PASS: TestValidateProxyRegistries/empty_endpoint_url (0.00s)
    --- PASS: TestValidateProxyRegistries/relative_endpoint_url (0.00s)
    --- PASS: TestValidateProxyRegistries/endpoint_url_without_host (0.00s)
    --- PASS: TestValidateProxyRegistries/unsupported_endpoint_scheme (0.00s)
    --- PASS: TestValidateProxyRegistries/endpoint_url_credentials (0.00s)
    --- PASS: TestValidateProxyRegistries/endpoint_url_query (0.00s)
    --- PASS: TestValidateProxyRegistries/endpoint_url_fragment (0.00s)
    --- PASS: TestValidateProxyRegistries/duplicate_normalized_endpoint_across_registries (0.00s)
    --- PASS: TestValidateProxyRegistries/duplicate_endpoint_with_leading_zero_default_port (0.00s)
    --- PASS: TestValidateProxyRegistries/duplicate_endpoint_with_escaped_path_casing (0.00s)
=== RUN   TestValidateProxyRegistriesNesting
=== RUN   TestValidateProxyRegistriesNesting/same_ecosystem_nested_base_paths_in_one_registry
=== RUN   TestValidateProxyRegistriesNesting/same_ecosystem_nested_base_paths_across_registries
=== RUN   TestValidateProxyRegistriesNesting/bare_origin_nests_with_a_deeper_base
=== RUN   TestValidateProxyRegistriesNesting/cross-ecosystem_nested_base_paths_(npm_prefix_of_pypi)
=== RUN   TestValidateProxyRegistriesNesting/cross-ecosystem_nested_base_paths_in_reverse_declaration_order
=== RUN   TestValidateProxyRegistriesNesting/cross-ecosystem_disjoint_subtrees_share_a_host_(npm_and_pypi)
=== RUN   TestValidateProxyRegistriesNesting/segment-sibling_paths_are_not_nested
=== RUN   TestValidateProxyRegistriesNesting/endpoint_with_a_dot-segment_base_path
=== RUN   TestValidateProxyRegistriesNesting/endpoint_with_an_empty_base_path_segment
--- PASS: TestValidateProxyRegistriesNesting (0.00s)
    --- PASS: TestValidateProxyRegistriesNesting/same_ecosystem_nested_base_paths_in_one_registry (0.00s)
    --- PASS: TestValidateProxyRegistriesNesting/same_ecosystem_nested_base_paths_across_registries (0.00s)
    --- PASS: TestValidateProxyRegistriesNesting/bare_origin_nests_with_a_deeper_base (0.00s)
    --- PASS: TestValidateProxyRegistriesNesting/cross-ecosystem_nested_base_paths_(npm_prefix_of_pypi) (0.00s)
    --- PASS: TestValidateProxyRegistriesNesting/cross-ecosystem_nested_base_paths_in_reverse_declaration_order (0.00s)
    --- PASS: TestValidateProxyRegistriesNesting/cross-ecosystem_disjoint_subtrees_share_a_host_(npm_and_pypi) (0.00s)
    --- PASS: TestValidateProxyRegistriesNesting/segment-sibling_paths_are_not_nested (0.00s)
    --- PASS: TestValidateProxyRegistriesNesting/endpoint_with_a_dot-segment_base_path (0.00s)
    --- PASS: TestValidateProxyRegistriesNesting/endpoint_with_an_empty_base_path_segment (0.00s)
=== RUN   TestValidateProxyRegistriesEndpointHosts
=== RUN   TestValidateProxyRegistriesEndpointHosts/localhost
=== RUN   TestValidateProxyRegistriesEndpointHosts/loopback_ipv4
=== RUN   TestValidateProxyRegistriesEndpointHosts/loopback_ipv6
=== RUN   TestValidateProxyRegistriesEndpointHosts/unspecified_ipv4
=== RUN   TestValidateProxyRegistriesEndpointHosts/unspecified_ipv6
=== RUN   TestValidateProxyRegistriesEndpointHosts/subdomain_of_localhost
=== RUN   TestValidateProxyRegistriesEndpointHosts/unicode_hostname
=== RUN   TestValidateProxyRegistriesEndpointHosts/private_ipv4_is_fine
=== RUN   TestValidateProxyRegistriesEndpointHosts/private_ipv6_is_fine
--- PASS: TestValidateProxyRegistriesEndpointHosts (0.00s)
    --- PASS: TestValidateProxyRegistriesEndpointHosts/localhost (0.00s)
    --- PASS: TestValidateProxyRegistriesEndpointHosts/loopback_ipv4 (0.00s)
    --- PASS: TestValidateProxyRegistriesEndpointHosts/loopback_ipv6 (0.00s)
    --- PASS: TestValidateProxyRegistriesEndpointHosts/unspecified_ipv4 (0.00s)
    --- PASS: TestValidateProxyRegistriesEndpointHosts/unspecified_ipv6 (0.00s)
    --- PASS: TestValidateProxyRegistriesEndpointHosts/subdomain_of_localhost (0.00s)
    --- PASS: TestValidateProxyRegistriesEndpointHosts/unicode_hostname (0.00s)
    --- PASS: TestValidateProxyRegistriesEndpointHosts/private_ipv4_is_fine (0.00s)
    --- PASS: TestValidateProxyRegistriesEndpointHosts/private_ipv6_is_fine (0.00s)
=== RUN   TestNormalizeProxyRegistryURL
=== RUN   TestNormalizeProxyRegistryURL/canonicalizes_leading_zero_default_port_and_trailing_slash
=== RUN   TestNormalizeProxyRegistryURL/canonicalizes_escaped_path_casing_without_decoding_slash
=== RUN   TestNormalizeProxyRegistryURL/canonicalizes_IPv6_default_port
=== RUN   TestNormalizeProxyRegistryURL/canonicalizes_root_trailing_slash
=== RUN   TestNormalizeProxyRegistryURL/canonicalizes_repeated_trailing_slashes
=== RUN   TestNormalizeProxyRegistryURL/canonicalizes_repeated_root_slashes
=== RUN   TestNormalizeProxyRegistryURL/rejects_zero_port
=== RUN   TestNormalizeProxyRegistryURL/rejects_out_of_range_port
--- PASS: TestNormalizeProxyRegistryURL (0.00s)
    --- PASS: TestNormalizeProxyRegistryURL/canonicalizes_leading_zero_default_port_and_trailing_slash (0.00s)
    --- PASS: TestNormalizeProxyRegistryURL/canonicalizes_escaped_path_casing_without_decoding_slash (0.00s)
    --- PASS: TestNormalizeProxyRegistryURL/canonicalizes_IPv6_default_port (0.00s)
    --- PASS: TestNormalizeProxyRegistryURL/canonicalizes_root_trailing_slash (0.00s)
    --- PASS: TestNormalizeProxyRegistryURL/canonicalizes_repeated_trailing_slashes (0.00s)
    --- PASS: TestNormalizeProxyRegistryURL/canonicalizes_repeated_root_slashes (0.00s)
    --- PASS: TestNormalizeProxyRegistryURL/rejects_zero_port (0.00s)
    --- PASS: TestNormalizeProxyRegistryURL/rejects_out_of_range_port (0.00s)
=== RUN   TestProxyRegistriesConfig
--- PASS: TestProxyRegistriesConfig (0.00s)
=== RUN   TestProxyRegistriesLoader
=== RUN   TestProxyRegistriesLoader/activates_valid_registries
=== RUN   TestProxyRegistriesLoader/invalid_registries_abort_config_load
--- PASS: TestProxyRegistriesLoader (0.00s)
    --- PASS: TestProxyRegistriesLoader/activates_valid_registries (0.00s)
    --- PASS: TestProxyRegistriesLoader/invalid_registries_abort_config_load (0.00s)
=== RUN   TestProxyRegistriesLoadErrorKeepsConfigReadable
--- PASS: TestProxyRegistriesLoadErrorKeepsConfigReadable (0.00s)
=== RUN   TestUnwritableConfigDirRemedy
=== RUN   TestUnwritableConfigDirRemedy/dir_inside_real_home_suggests_chown
=== RUN   TestUnwritableConfigDirRemedy/dir_outside_real_home_blames_leaked_env,_never_suggests_chown
=== RUN   TestUnwritableConfigDirRemedy/explicit_PMG_CONFIG_DIR_gets_its_own_remedy
=== RUN   TestUnwritableConfigDirRemedy/sibling_dir_with_home_prefix_is_outside_home
=== RUN   TestUnwritableConfigDirRemedy/unresolvable_home_falls_back_to_chown_for_own_dir
--- PASS: TestUnwritableConfigDirRemedy (0.00s)
    --- PASS: TestUnwritableConfigDirRemedy/dir_inside_real_home_suggests_chown (0.00s)
    --- PASS: TestUnwritableConfigDirRemedy/dir_outside_real_home_blames_leaked_env,_never_suggests_chown (0.00s)
    --- PASS: TestUnwritableConfigDirRemedy/explicit_PMG_CONFIG_DIR_gets_its_own_remedy (0.00s)
    --- PASS: TestUnwritableConfigDirRemedy/sibling_dir_with_home_prefix_is_outside_home (0.00s)
    --- PASS: TestUnwritableConfigDirRemedy/unresolvable_home_falls_back_to_chown_for_own_dir (0.00s)
=== RUN   TestClassifyUnwritableDir
--- PASS: TestClassifyUnwritableDir (0.00s)
=== RUN   TestCurrentUserHomeDirRejectsEmptyPasswdHome
--- PASS: TestCurrentUserHomeDirRejectsEmptyPasswdHome (0.00s)
=== RUN   TestConfigDirUnderSudoIgnoresPreservedHome
--- PASS: TestConfigDirUnderSudoIgnoresPreservedHome (0.00s)
=== RUN   TestConfigDirGenuineRootHonorsEnv
--- PASS: TestConfigDirGenuineRootHonorsEnv (0.00s)
=== RUN   TestConfigDirAsNonRootUsesEnvHome
--- PASS: TestConfigDirAsNonRootUsesEnvHome (0.00s)
=== RUN   TestConfigDirEnvOverrideWinsUnderSudo
--- PASS: TestConfigDirEnvOverrideWinsUnderSudo (0.00s)
=== RUN   TestCacheDirUnderSudoIgnoresPreservedHome
--- PASS: TestCacheDirUnderSudoIgnoresPreservedHome (0.00s)
=== RUN   TestCacheDirGenuineRootHonorsEnv
--- PASS: TestCacheDirGenuineRootHonorsEnv (0.00s)
=== RUN   TestCacheDirAsNonRootUsesEnvHome
--- PASS: TestCacheDirAsNonRootUsesEnvHome (0.00s)
=== RUN   TestRootDirsFallBackToEnvWhenPasswdUnavailable
--- PASS: TestRootDirsFallBackToEnvWhenPasswdUnavailable (0.00s)
=== RUN   TestUserDataDirUnderSudoIgnoresPreservedHome
--- PASS: TestUserDataDirUnderSudoIgnoresPreservedHome (0.00s)
=== RUN   TestUserDataDirAsNonRootUsesEnvHome
--- PASS: TestUserDataDirAsNonRootUsesEnvHome (0.00s)
=== RUN   TestUserDataDirHonorsXdgDataHome
--- PASS: TestUserDataDirHonorsXdgDataHome (0.00s)
=== RUN   TestUserDataDirDefaultsToLocalShare
--- PASS: TestUserDataDirDefaultsToLocalShare (0.00s)
=== RUN   TestUserHomeDirUnderSudoIgnoresPreservedHome
--- PASS: TestUserHomeDirUnderSudoIgnoresPreservedHome (0.00s)
=== RUN   TestUserHomeDirAsNonRootUsesEnvHome
--- PASS: TestUserHomeDirAsNonRootUsesEnvHome (0.00s)
=== RUN   TestUserHomeDirFallsBackToEnvWhenPasswdUnavailable
--- PASS: TestUserHomeDirFallsBackToEnvWhenPasswdUnavailable (0.00s)
=== RUN   TestParseSandboxAllowOverrides_ValidFormats
=== RUN   TestParseSandboxAllowOverrides_ValidFormats/write_with_relative_path
=== RUN   TestParseSandboxAllowOverrides_ValidFormats/write_with_absolute_path
=== RUN   TestParseSandboxAllowOverrides_ValidFormats/write_with_glob_pattern
=== RUN   TestParseSandboxAllowOverrides_ValidFormats/read_with_absolute_path
=== RUN   TestParseSandboxAllowOverrides_ValidFormats/read_with_glob_pattern
=== RUN   TestParseSandboxAllowOverrides_ValidFormats/exec_with_absolute_path
=== RUN   TestParseSandboxAllowOverrides_ValidFormats/net-connect_with_host:port
=== RUN   TestParseSandboxAllowOverrides_ValidFormats/net-bind_with_localhost
=== RUN   TestParseSandboxAllowOverrides_ValidFormats/net-bind_with_localhost_wildcard_port
=== RUN   TestParseSandboxAllowOverrides_ValidFormats/write_with_relative_path_no_dot_prefix
--- PASS: TestParseSandboxAllowOverrides_ValidFormats (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_ValidFormats/write_with_relative_path (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_ValidFormats/write_with_absolute_path (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_ValidFormats/write_with_glob_pattern (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_ValidFormats/read_with_absolute_path (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_ValidFormats/read_with_glob_pattern (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_ValidFormats/exec_with_absolute_path (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_ValidFormats/net-connect_with_host:port (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_ValidFormats/net-bind_with_localhost (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_ValidFormats/net-bind_with_localhost_wildcard_port (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_ValidFormats/write_with_relative_path_no_dot_prefix (0.00s)
=== RUN   TestParseSingleOverride_ExpandsSandboxVariables
=== RUN   TestParseSingleOverride_ExpandsSandboxVariables/write_expands_CWD_glob
=== RUN   TestParseSingleOverride_ExpandsSandboxVariables/read_expands_HOME
=== RUN   TestParseSingleOverride_ExpandsSandboxVariables/write_expands_TMPDIR
=== RUN   TestParseSingleOverride_ExpandsSandboxVariables/exec_expands_CWD
=== RUN   TestParseSingleOverride_ExpandsSandboxVariables/absolute_path_without_variables_is_unchanged
--- PASS: TestParseSingleOverride_ExpandsSandboxVariables (0.00s)
    --- PASS: TestParseSingleOverride_ExpandsSandboxVariables/write_expands_CWD_glob (0.00s)
    --- PASS: TestParseSingleOverride_ExpandsSandboxVariables/read_expands_HOME (0.00s)
    --- PASS: TestParseSingleOverride_ExpandsSandboxVariables/write_expands_TMPDIR (0.00s)
    --- PASS: TestParseSingleOverride_ExpandsSandboxVariables/exec_expands_CWD (0.00s)
    --- PASS: TestParseSingleOverride_ExpandsSandboxVariables/absolute_path_without_variables_is_unchanged (0.00s)
=== RUN   TestParseSandboxAllowOverrides_Env
=== RUN   TestParseSandboxAllowOverrides_Env/exact_name
=== RUN   TestParseSandboxAllowOverrides_Env/glob_name_kept_verbatim
=== RUN   TestParseSandboxAllowOverrides_Env/not_path_resolved
--- PASS: TestParseSandboxAllowOverrides_Env (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_Env/exact_name (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_Env/glob_name_kept_verbatim (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_Env/not_path_resolved (0.00s)
=== RUN   TestParseSandboxAllowOverrides_EnvInvalid
--- PASS: TestParseSandboxAllowOverrides_EnvInvalid (0.00s)
=== RUN   TestParseSandboxAllowOverrides_MultipleValues
--- PASS: TestParseSandboxAllowOverrides_MultipleValues (0.00s)
=== RUN   TestParseSandboxAllowOverrides_EmptySlice
--- PASS: TestParseSandboxAllowOverrides_EmptySlice (0.00s)
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/missing_separator
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/missing_type
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/empty_value
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/unknown_type
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/net_shorthand_rejected
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/exec_with_glob_pattern
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/net-connect_with_wildcard_host
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/net-connect_with_glob_host
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/net-connect_with_wildcard_port
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/net-bind_with_host_wildcard
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/net-bind_with_full_wildcard
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/net-connect_missing_port
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/net-bind_missing_port
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/tilde_path_for_write
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/tilde_path_for_read
=== RUN   TestParseSandboxAllowOverrides_InvalidFormats/tilde_path_for_exec
--- PASS: TestParseSandboxAllowOverrides_InvalidFormats (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/missing_separator (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/missing_type (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/empty_value (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/unknown_type (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/net_shorthand_rejected (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/exec_with_glob_pattern (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/net-connect_with_wildcard_host (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/net-connect_with_glob_host (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/net-connect_with_wildcard_port (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/net-bind_with_host_wildcard (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/net-bind_with_full_wildcard (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/net-connect_missing_port (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/net-bind_missing_port (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/tilde_path_for_write (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/tilde_path_for_read (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_InvalidFormats/tilde_path_for_exec (0.00s)
=== RUN   TestParseSandboxAllowOverrides_ValueWithEquals
--- PASS: TestParseSandboxAllowOverrides_ValueWithEquals (0.00s)
=== RUN   TestParseSandboxAllowOverrides_PathCleaning
--- PASS: TestParseSandboxAllowOverrides_PathCleaning (0.00s)
=== RUN   TestParseSandboxAllowOverrides_NetBindNonLocalhost
--- PASS: TestParseSandboxAllowOverrides_NetBindNonLocalhost (0.00s)
=== RUN   TestParseSandboxAllowOverrides_FirstErrorStops
--- PASS: TestParseSandboxAllowOverrides_FirstErrorStops (0.00s)
=== RUN   TestParseSingleOverride_Exported
--- PASS: TestParseSingleOverride_Exported (0.00s)
=== RUN   TestParseSingleOverride_ExportedRejectsInvalid
--- PASS: TestParseSingleOverride_ExportedRejectsInvalid (0.00s)
=== RUN   TestParseSandboxAllowOverrides_Preset
=== RUN   TestParseSandboxAllowOverrides_Preset/valid_preset_name
=== RUN   TestParseSandboxAllowOverrides_Preset/dashed_preset_name
=== RUN   TestParseSandboxAllowOverrides_Preset/uppercase_rejected
=== RUN   TestParseSandboxAllowOverrides_Preset/path_rejected
=== RUN   TestParseSandboxAllowOverrides_Preset/leading_dash_rejected
--- PASS: TestParseSandboxAllowOverrides_Preset (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_Preset/valid_preset_name (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_Preset/dashed_preset_name (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_Preset/uppercase_rejected (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_Preset/path_rejected (0.00s)
    --- PASS: TestParseSandboxAllowOverrides_Preset/leading_dash_rejected (0.00s)
=== RUN   TestSandboxProfileDir
=== RUN   TestSandboxProfileDir/default_under_user_config_dir
=== RUN   TestSandboxProfileDir/honors_PMG_CONFIG_DIR_override
--- PASS: TestSandboxProfileDir (0.00s)
    --- PASS: TestSandboxProfileDir/default_under_user_config_dir (0.00s)
    --- PASS: TestSandboxProfileDir/honors_PMG_CONFIG_DIR_override (0.00s)
=== RUN   TestSandboxProfileDirRespectsXDGConfigHome
--- PASS: TestSandboxProfileDirRespectsXDGConfigHome (0.00s)
=== RUN   TestSandboxOverlayDir
=== RUN   TestSandboxOverlayDir/default_under_user_config_dir
=== RUN   TestSandboxOverlayDir/honors_PMG_CONFIG_DIR_override
--- PASS: TestSandboxOverlayDir (0.00s)
    --- PASS: TestSandboxOverlayDir/default_under_user_config_dir (0.00s)
    --- PASS: TestSandboxOverlayDir/honors_PMG_CONFIG_DIR_override (0.00s)
=== RUN   TestSandboxViolationCacheDir
=== RUN   TestSandboxViolationCacheDir/default_under_user_cache_dir
=== RUN   TestSandboxViolationCacheDir/honors_PMG_CACHE_DIR_override
--- PASS: TestSandboxViolationCacheDir (0.00s)
    --- PASS: TestSandboxViolationCacheDir/default_under_user_cache_dir (0.00s)
    --- PASS: TestSandboxViolationCacheDir/honors_PMG_CACHE_DIR_override (0.00s)
=== RUN   TestSandboxViolationCacheDirRespectsXDGCacheHome
--- PASS: TestSandboxViolationCacheDirRespectsXDGCacheHome (0.00s)
=== RUN   TestSandboxConfigPolicyFor
=== RUN   TestSandboxConfigPolicyFor/legacy_default_re-mapped_for_npm
=== RUN   TestSandboxConfigPolicyFor/legacy_default_re-mapped_for_yarn
=== RUN   TestSandboxConfigPolicyFor/legacy_default_re-mapped_for_bun
=== RUN   TestSandboxConfigPolicyFor/custom_profile_kept_verbatim
=== RUN   TestSandboxConfigPolicyFor/legacy_pnpm-restrictive_re-mapped_for_pnpm
=== RUN   TestSandboxConfigPolicyFor/legacy_profile_for_unrelated_package_manager_kept_verbatim
=== RUN   TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_pip
=== RUN   TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_pip3
=== RUN   TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_pipx
=== RUN   TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_poetry
=== RUN   TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_uv
=== RUN   TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_uvx
=== RUN   TestSandboxConfigPolicyFor/template_override_disables_re-mapping
=== RUN   TestSandboxConfigPolicyFor/missing_package_manager
--- PASS: TestSandboxConfigPolicyFor (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/legacy_default_re-mapped_for_npm (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/legacy_default_re-mapped_for_yarn (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/legacy_default_re-mapped_for_bun (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/custom_profile_kept_verbatim (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/legacy_pnpm-restrictive_re-mapped_for_pnpm (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/legacy_profile_for_unrelated_package_manager_kept_verbatim (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_pip (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_pip3 (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_pipx (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_poetry (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_uv (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/legacy_pypi-restrictive_re-mapped_for_uvx (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/template_override_disables_re-mapping (0.00s)
    --- PASS: TestSandboxConfigPolicyFor/missing_package_manager (0.00s)
=== RUN   TestSandboxConfigPolicyForDoesNotMutateConfig
--- PASS: TestSandboxConfigPolicyForDoesNotMutateConfig (0.00s)
=== RUN   TestWriteSystemTemplateConfigReadableUnderRestrictiveUmask
--- PASS: TestWriteSystemTemplateConfigReadableUnderRestrictiveUmask (0.00s)
=== RUN   TestIsTrustedPackageVersion
=== RUN   TestIsTrustedPackageVersion/nil_package_version_returns_false
=== RUN   TestIsTrustedPackageVersion/empty_trusted_packages_list_returns_false
=== RUN   TestIsTrustedPackageVersion/exact_match_with_version_returns_true
=== RUN   TestIsTrustedPackageVersion/match_without_version_in_trusted_package_returns_true
=== RUN   TestIsTrustedPackageVersion/version_mismatch_returns_false
=== RUN   TestIsTrustedPackageVersion/name_mismatch_returns_false
=== RUN   TestIsTrustedPackageVersion/ecosystem_mismatch_returns_false
=== RUN   TestIsTrustedPackageVersion/pypi_package_exact_match_returns_true
=== RUN   TestIsTrustedPackageVersion/canonical-case_cargo_purl_matches_normalized_crate_name
=== RUN   TestIsTrustedPackageVersion/multiple_trusted_packages_finds_correct_match
=== RUN   TestIsTrustedPackageVersion/multiple_trusted_packages_no_match_returns_false
=== RUN   TestIsTrustedPackageVersion/invalid_purl_in_trusted_packages_skips_and_returns_false
=== RUN   TestIsTrustedPackageVersion/invalid_purl_skipped_but_valid_match_found
=== RUN   TestIsTrustedPackageVersion/package_version_without_version_field_matches_versionless_trusted_package
=== RUN   TestIsTrustedPackageVersion/package_version_without_version_field_does_not_match_versioned_trusted_package
--- PASS: TestIsTrustedPackageVersion (0.00s)
    --- PASS: TestIsTrustedPackageVersion/nil_package_version_returns_false (0.00s)
    --- PASS: TestIsTrustedPackageVersion/empty_trusted_packages_list_returns_false (0.00s)
    --- PASS: TestIsTrustedPackageVersion/exact_match_with_version_returns_true (0.00s)
    --- PASS: TestIsTrustedPackageVersion/match_without_version_in_trusted_package_returns_true (0.00s)
    --- PASS: TestIsTrustedPackageVersion/version_mismatch_returns_false (0.00s)
    --- PASS: TestIsTrustedPackageVersion/name_mismatch_returns_false (0.00s)
    --- PASS: TestIsTrustedPackageVersion/ecosystem_mismatch_returns_false (0.00s)
    --- PASS: TestIsTrustedPackageVersion/pypi_package_exact_match_returns_true (0.00s)
    --- PASS: TestIsTrustedPackageVersion/canonical-case_cargo_purl_matches_normalized_crate_name (0.00s)
    --- PASS: TestIsTrustedPackageVersion/multiple_trusted_packages_finds_correct_match (0.00s)
    --- PASS: TestIsTrustedPackageVersion/multiple_trusted_packages_no_match_returns_false (0.00s)
    --- PASS: TestIsTrustedPackageVersion/invalid_purl_in_trusted_packages_skips_and_returns_false (0.00s)
    --- PASS: TestIsTrustedPackageVersion/invalid_purl_skipped_but_valid_match_found (0.00s)
    --- PASS: TestIsTrustedPackageVersion/package_version_without_version_field_matches_versionless_trusted_package (0.00s)
    --- PASS: TestIsTrustedPackageVersion/package_version_without_version_field_does_not_match_versioned_trusted_package (0.00s)
=== RUN   TestLegacyProxyFallbackSyncsToViper
=== RUN   TestLegacyProxyFallbackSyncsToViper/proxy_install_only_synced_to_viper_for_GetConfigValue
--- PASS: TestLegacyProxyFallbackSyncsToViper (0.00s)
    --- PASS: TestLegacyProxyFallbackSyncsToViper/proxy_install_only_synced_to_viper_for_GetConfigValue (0.00s)
=== RUN   TestNewEnvVarNotOverriddenByLegacyConfigFile
=== RUN   TestNewEnvVarNotOverriddenByLegacyConfigFile/PMG_PROXY_INSTALL_ONLY_wins_over_proxy_install_only_in_config_file
--- PASS: TestNewEnvVarNotOverriddenByLegacyConfigFile (0.01s)
    --- PASS: TestNewEnvVarNotOverriddenByLegacyConfigFile/PMG_PROXY_INSTALL_ONLY_wins_over_proxy_install_only_in_config_file (0.01s)
=== RUN   Test_setValueInYAML
=== RUN   Test_setValueInYAML/set_top-level_bool_to_true
=== RUN   Test_setValueInYAML/set_top-level_bool_to_false
=== RUN   Test_setValueInYAML/set_top-level_integer
=== RUN   Test_setValueInYAML/set_top-level_string
=== RUN   Test_setValueInYAML/set_nested_key
=== RUN   Test_setValueInYAML/set_deeply_nested_key
=== RUN   Test_setValueInYAML/preserve_comments
=== RUN   Test_setValueInYAML/set_string_with_spaces
=== RUN   Test_setValueInYAML/set_same_value_is_idempotent
=== RUN   Test_setValueInYAML/error_on_empty_key
=== RUN   Test_setValueInYAML/error_on_nonexistent_key
=== RUN   Test_setValueInYAML/error_on_nonexistent_nested_key
=== RUN   Test_setValueInYAML/error_when_setting_non-leaf_node
=== RUN   Test_setValueInYAML/error_when_intermediate_key_is_not_a_mapping
=== RUN   Test_setValueInYAML/error_on_sequence_node_target
=== RUN   Test_setValueInYAML/error_on_invalid_bool_value
=== RUN   Test_setValueInYAML/error_on_non-integer_for_integer_field
--- PASS: Test_setValueInYAML (0.00s)
    --- PASS: Test_setValueInYAML/set_top-level_bool_to_true (0.00s)
    --- PASS: Test_setValueInYAML/set_top-level_bool_to_false (0.00s)
    --- PASS: Test_setValueInYAML/set_top-level_integer (0.00s)
    --- PASS: Test_setValueInYAML/set_top-level_string (0.00s)
    --- PASS: Test_setValueInYAML/set_nested_key (0.00s)
    --- PASS: Test_setValueInYAML/set_deeply_nested_key (0.00s)
    --- PASS: Test_setValueInYAML/preserve_comments (0.00s)
    --- PASS: Test_setValueInYAML/set_string_with_spaces (0.00s)
    --- PASS: Test_setValueInYAML/set_same_value_is_idempotent (0.00s)
    --- PASS: Test_setValueInYAML/error_on_empty_key (0.00s)
    --- PASS: Test_setValueInYAML/error_on_nonexistent_key (0.00s)
    --- PASS: Test_setValueInYAML/error_on_nonexistent_nested_key (0.00s)
    --- PASS: Test_setValueInYAML/error_when_setting_non-leaf_node (0.00s)
    --- PASS: Test_setValueInYAML/error_when_intermediate_key_is_not_a_mapping (0.00s)
    --- PASS: Test_setValueInYAML/error_on_sequence_node_target (0.00s)
    --- PASS: Test_setValueInYAML/error_on_invalid_bool_value (0.00s)
    --- PASS: Test_setValueInYAML/error_on_non-integer_for_integer_field (0.00s)
=== RUN   Test_createScalarNode
=== RUN   Test_createScalarNode/true_is_bool
=== RUN   Test_createScalarNode/false_is_bool
=== RUN   Test_createScalarNode/positive_int
=== RUN   Test_createScalarNode/zero_is_int
=== RUN   Test_createScalarNode/negative_int
=== RUN   Test_createScalarNode/plain_string
=== RUN   Test_createScalarNode/float-like_is_string
=== RUN   Test_createScalarNode/True_(capitalized)_is_string
=== RUN   Test_createScalarNode/empty_string
=== RUN   Test_createScalarNode/numeric-prefix_string
--- PASS: Test_createScalarNode (0.00s)
    --- PASS: Test_createScalarNode/true_is_bool (0.00s)
    --- PASS: Test_createScalarNode/false_is_bool (0.00s)
    --- PASS: Test_createScalarNode/positive_int (0.00s)
    --- PASS: Test_createScalarNode/zero_is_int (0.00s)
    --- PASS: Test_createScalarNode/negative_int (0.00s)
    --- PASS: Test_createScalarNode/plain_string (0.00s)
    --- PASS: Test_createScalarNode/float-like_is_string (0.00s)
    --- PASS: Test_createScalarNode/True_(capitalized)_is_string (0.00s)
    --- PASS: Test_createScalarNode/empty_string (0.00s)
    --- PASS: Test_createScalarNode/numeric-prefix_string (0.00s)
=== RUN   TestSetConfigValue
=== RUN   TestSetConfigValue/creates_config_from_template_and_sets_value
=== RUN   TestSetConfigValue/updates_existing_config_preserving_other_values
=== RUN   TestSetConfigValue/returns_error_for_nonexistent_key
--- PASS: TestSetConfigValue (0.01s)
    --- PASS: TestSetConfigValue/creates_config_from_template_and_sets_value (0.01s)
    --- PASS: TestSetConfigValue/updates_existing_config_preserving_other_values (0.00s)
    --- PASS: TestSetConfigValue/returns_error_for_nonexistent_key (0.00s)
=== RUN   TestGetConfigValue
=== RUN   TestGetConfigValue/top-level_bool_true
=== RUN   TestGetConfigValue/top-level_bool_false
=== RUN   TestGetConfigValue/top-level_integer
=== RUN   TestGetConfigValue/top-level_string
=== RUN   TestGetConfigValue/nested_bool
=== RUN   TestGetConfigValue/nested_string
=== RUN   TestGetConfigValue/nested_integer
=== RUN   TestGetConfigValue/nested_bool_under_proxy_install_only
=== RUN   TestGetConfigValue/nested_bool_under_sandbox
=== RUN   TestGetConfigValue/nested_bool_under_sandbox_enforce_always
=== RUN   TestGetConfigValue/error_on_empty_key
=== RUN   TestGetConfigValue/error_on_unknown_top-level_key
=== RUN   TestGetConfigValue/error_on_unknown_nested_key
=== RUN   TestGetConfigValue/error_on_too-deep_key
=== RUN   TestGetConfigValue/returns_nested_object_as_map
=== RUN   TestGetConfigValue/returns_defaults_when_no_config_file_exists
=== RUN   TestGetConfigValue/env_var_overrides_config_file
--- PASS: TestGetConfigValue (0.03s)
    --- PASS: TestGetConfigValue/top-level_bool_true (0.00s)
    --- PASS: TestGetConfigValue/top-level_bool_false (0.00s)
    --- PASS: TestGetConfigValue/top-level_integer (0.00s)
    --- PASS: TestGetConfigValue/top-level_string (0.00s)
    --- PASS: TestGetConfigValue/nested_bool (0.00s)
    --- PASS: TestGetConfigValue/nested_string (0.00s)
    --- PASS: TestGetConfigValue/nested_integer (0.00s)
    --- PASS: TestGetConfigValue/nested_bool_under_proxy_install_only (0.00s)
    --- PASS: TestGetConfigValue/nested_bool_under_sandbox (0.00s)
    --- PASS: TestGetConfigValue/nested_bool_under_sandbox_enforce_always (0.00s)
    --- PASS: TestGetConfigValue/error_on_empty_key (0.00s)
    --- PASS: TestGetConfigValue/error_on_unknown_top-level_key (0.00s)
    --- PASS: TestGetConfigValue/error_on_unknown_nested_key (0.00s)
    --- PASS: TestGetConfigValue/error_on_too-deep_key (0.00s)
    --- PASS: TestGetConfigValue/returns_nested_object_as_map (0.01s)
    --- PASS: TestGetConfigValue/returns_defaults_when_no_config_file_exists (0.00s)
    --- PASS: TestGetConfigValue/env_var_overrides_config_file (0.00s)
=== RUN   TestSetStringFieldPreservesType
=== RUN   TestSetStringFieldPreservesType/string_field_set_to_bool-like_value_stays_string
=== RUN   TestSetStringFieldPreservesType/string_field_set_to_integer-like_value_stays_string
--- PASS: TestSetStringFieldPreservesType (0.00s)
    --- PASS: TestSetStringFieldPreservesType/string_field_set_to_bool-like_value_stays_string (0.00s)
    --- PASS: TestSetStringFieldPreservesType/string_field_set_to_integer-like_value_stays_string (0.00s)
=== RUN   Test_needsQuoting
=== RUN   Test_needsQuoting/true
=== RUN   Test_needsQuoting/false
=== RUN   Test_needsQuoting/True
=== RUN   Test_needsQuoting/False
=== RUN   Test_needsQuoting/yes
=== RUN   Test_needsQuoting/no
=== RUN   Test_needsQuoting/null
=== RUN   Test_needsQuoting/42
=== RUN   Test_needsQuoting/-5
=== RUN   Test_needsQuoting/0
=== RUN   Test_needsQuoting/3.14
=== RUN   Test_needsQuoting/hello
=== RUN   Test_needsQuoting/normal
=== RUN   Test_needsQuoting/verbose
=== RUN   Test_needsQuoting/#00
=== RUN   Test_needsQuoting/123abc
--- PASS: Test_needsQuoting (0.01s)
    --- PASS: Test_needsQuoting/true (0.00s)
    --- PASS: Test_needsQuoting/false (0.00s)
    --- PASS: Test_needsQuoting/True (0.00s)
    --- PASS: Test_needsQuoting/False (0.00s)
    --- PASS: Test_needsQuoting/yes (0.00s)
    --- PASS: Test_needsQuoting/no (0.00s)
    --- PASS: Test_needsQuoting/null (0.00s)
    --- PASS: Test_needsQuoting/42 (0.00s)
    --- PASS: Test_needsQuoting/-5 (0.00s)
    --- PASS: Test_needsQuoting/0 (0.00s)
    --- PASS: Test_needsQuoting/3.14 (0.00s)
    --- PASS: Test_needsQuoting/hello (0.00s)
    --- PASS: Test_needsQuoting/normal (0.00s)
    --- PASS: Test_needsQuoting/verbose (0.00s)
    --- PASS: Test_needsQuoting/#00 (0.00s)
    --- PASS: Test_needsQuoting/123abc (0.00s)
=== RUN   TestSetThenGetRoundTrip
--- PASS: TestSetThenGetRoundTrip (0.01s)
PASS
ok  	github.com/safedep/pmg/config	0.314s
=== RUN   TestAliasInstallCreatesPrimaryShellRcFile
--- PASS: TestAliasInstallCreatesPrimaryShellRcFile (0.00s)
=== RUN   TestAliasInstallKeepsLegacyRcFileInPlace
--- PASS: TestAliasInstallKeepsLegacyRcFileInPlace (0.00s)
=== RUN   TestAliasRemoveClearsLegacyThenInstallUsesConfigDir
--- PASS: TestAliasRemoveClearsLegacyThenInstallUsesConfigDir (0.00s)
=== RUN   TestAliasInstallWiresExistingNonPrimaryShell
--- PASS: TestAliasInstallWiresExistingNonPrimaryShell (0.01s)
=== RUN   TestAliasInstallIdempotent
--- PASS: TestAliasInstallIdempotent (0.00s)
=== RUN   TestAliasRemove
--- PASS: TestAliasRemove (0.01s)
=== RUN   TestAliasDetectionIgnoresUnrelatedRcPaths
--- PASS: TestAliasDetectionIgnoresUnrelatedRcPaths (0.00s)
=== RUN   TestAliasInstallReplacesStaleSourceLine
--- PASS: TestAliasInstallReplacesStaleSourceLine (0.00s)
=== RUN   TestShellPathExport
=== RUN   TestShellPathExport/bash_path_export
=== RUN   TestShellPathExport/zsh_path_export
=== RUN   TestShellPathExport/fish_path_export
--- PASS: TestShellPathExport (0.00s)
    --- PASS: TestShellPathExport/bash_path_export (0.00s)
    --- PASS: TestShellPathExport/zsh_path_export (0.00s)
    --- PASS: TestShellPathExport/fish_path_export (0.00s)
=== RUN   TestPrimaryShellName
=== RUN   TestPrimaryShellName/from_SHELL
=== RUN   TestPrimaryShellName/falls_back_to_OS_default_when_unset
--- PASS: TestPrimaryShellName (0.00s)
    --- PASS: TestPrimaryShellName/from_SHELL (0.00s)
    --- PASS: TestPrimaryShellName/falls_back_to_OS_default_when_unset (0.00s)
=== RUN   TestBashInstallRcFiles
=== RUN   TestBashInstallRcFiles/darwin_bashrc_only,_primary_also_creates_bash_profile
=== RUN   TestBashInstallRcFiles/darwin_login_already_sources_bashrc_is_skipped
=== RUN   TestBashInstallRcFiles/darwin_login_not_sourcing_bashrc_gets_both
=== RUN   TestBashInstallRcFiles/darwin_login_only_mentions_bashrc_in_a_comment_gets_both
=== RUN   TestBashInstallRcFiles/darwin_nothing_exists,_primary_creates_bash_profile
=== RUN   TestBashInstallRcFiles/darwin_nothing_exists,_non-primary_creates_nothing
=== RUN   TestBashInstallRcFiles/linux_bashrc_only_does_not_create_bash_profile
=== RUN   TestBashInstallRcFiles/linux_nothing_exists,_primary_creates_bashrc
=== RUN   TestBashInstallRcFiles/existing_login_file_wired_even_when_non-primary
--- PASS: TestBashInstallRcFiles (0.02s)
    --- PASS: TestBashInstallRcFiles/darwin_bashrc_only,_primary_also_creates_bash_profile (0.00s)
    --- PASS: TestBashInstallRcFiles/darwin_login_already_sources_bashrc_is_skipped (0.00s)
    --- PASS: TestBashInstallRcFiles/darwin_login_not_sourcing_bashrc_gets_both (0.00s)
    --- PASS: TestBashInstallRcFiles/darwin_login_only_mentions_bashrc_in_a_comment_gets_both (0.00s)
    --- PASS: TestBashInstallRcFiles/darwin_nothing_exists,_primary_creates_bash_profile (0.00s)
    --- PASS: TestBashInstallRcFiles/darwin_nothing_exists,_non-primary_creates_nothing (0.00s)
    --- PASS: TestBashInstallRcFiles/linux_bashrc_only_does_not_create_bash_profile (0.00s)
    --- PASS: TestBashInstallRcFiles/linux_nothing_exists,_primary_creates_bashrc (0.00s)
    --- PASS: TestBashInstallRcFiles/existing_login_file_wired_even_when_non-primary (0.00s)
=== RUN   TestReferencesBashrc
=== RUN   TestReferencesBashrc/source_with_tilde
=== RUN   TestReferencesBashrc/dot_command
=== RUN   TestReferencesBashrc/quoted_home_var
=== RUN   TestReferencesBashrc/conditional_dot
=== RUN   TestReferencesBashrc/commented_mention
=== RUN   TestReferencesBashrc/inline_comment
=== RUN   TestReferencesBashrc/unrelated_command
=== RUN   TestReferencesBashrc/different_file
=== RUN   TestReferencesBashrc/no_mention
--- PASS: TestReferencesBashrc (0.01s)
    --- PASS: TestReferencesBashrc/source_with_tilde (0.00s)
    --- PASS: TestReferencesBashrc/dot_command (0.00s)
    --- PASS: TestReferencesBashrc/quoted_home_var (0.00s)
    --- PASS: TestReferencesBashrc/conditional_dot (0.00s)
    --- PASS: TestReferencesBashrc/commented_mention (0.00s)
    --- PASS: TestReferencesBashrc/inline_comment (0.00s)
    --- PASS: TestReferencesBashrc/unrelated_command (0.00s)
    --- PASS: TestReferencesBashrc/different_file (0.00s)
    --- PASS: TestReferencesBashrc/no_mention (0.00s)
=== RUN   TestRewriteFileDroppingLines
=== RUN   TestRewriteFileDroppingLines/drops_matching_lines_and_keeps_the_rest
=== RUN   TestRewriteFileDroppingLines/preserves_a_line_longer_than_the_scanner_token_limit
=== RUN   TestRewriteFileDroppingLines/leaves_the_file_untouched_when_nothing_matches
=== RUN   TestRewriteFileDroppingLines/missing_file_is_a_no-op
--- PASS: TestRewriteFileDroppingLines (0.00s)
    --- PASS: TestRewriteFileDroppingLines/drops_matching_lines_and_keeps_the_rest (0.00s)
    --- PASS: TestRewriteFileDroppingLines/preserves_a_line_longer_than_the_scanner_token_limit (0.00s)
    --- PASS: TestRewriteFileDroppingLines/leaves_the_file_untouched_when_nothing_matches (0.00s)
    --- PASS: TestRewriteFileDroppingLines/missing_file_is_a_no-op (0.00s)
=== RUN   TestDetectShell
=== RUN   TestDetectShell/bash_full_path
=== RUN   TestDetectShell/zsh_full_path
=== RUN   TestDetectShell/bash_only_name
=== RUN   TestDetectShell/when_shell_env_is_not_set
--- PASS: TestDetectShell (0.00s)
    --- PASS: TestDetectShell/bash_full_path (0.00s)
    --- PASS: TestDetectShell/zsh_full_path (0.00s)
    --- PASS: TestDetectShell/bash_only_name (0.00s)
    --- PASS: TestDetectShell/when_shell_env_is_not_set (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/alias	0.084s
=== RUN   TestIsDisabled
=== RUN   TestIsDisabled/returns_true_if_PMG_DISABLE_TELEMETRY_is_set_to_true
=== RUN   TestIsDisabled/returns_false_if_PMG_DISABLE_TELEMETRY_is_not_set
=== RUN   TestIsDisabled/returns_true_if_telemetry_is_disabled_in_config
--- PASS: TestIsDisabled (0.00s)
    --- PASS: TestIsDisabled/returns_true_if_PMG_DISABLE_TELEMETRY_is_set_to_true (0.00s)
    --- PASS: TestIsDisabled/returns_false_if_PMG_DISABLE_TELEMETRY_is_not_set (0.00s)
    --- PASS: TestIsDisabled/returns_true_if_telemetry_is_disabled_in_config (0.00s)
=== RUN   TestCloseIsImmutable
--- PASS: TestCloseIsImmutable (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/analytics	0.012s
=== RUN   TestEvaluateProtectionResult
=== RUN   TestEvaluateProtectionResult/blocked_with_headline_in_output
=== RUN   TestEvaluateProtectionResult/not_blocked
=== RUN   TestEvaluateProtectionResult/pmg_binary_not_found
=== RUN   TestEvaluateProtectionResult/non-zero_exit_without_block_headline_is_inconclusive
--- PASS: TestEvaluateProtectionResult (0.00s)
    --- PASS: TestEvaluateProtectionResult/blocked_with_headline_in_output (0.00s)
    --- PASS: TestEvaluateProtectionResult/not_blocked (0.00s)
    --- PASS: TestEvaluateProtectionResult/pmg_binary_not_found (0.00s)
    --- PASS: TestEvaluateProtectionResult/non-zero_exit_without_block_headline_is_inconclusive (0.00s)
=== RUN   TestRunProtectionCheckSkipsWhenOnlyShimOnPath
--- PASS: TestRunProtectionCheckSkipsWhenOnlyShimOnPath (0.00s)
=== RUN   TestResolveProtectionBinary
=== RUN   TestResolveProtectionBinary/primary_preferred_when_both_available
=== RUN   TestResolveProtectionBinary/falls_back_to_pip3_when_pip_is_absent
=== RUN   TestResolveProtectionBinary/none_available
--- PASS: TestResolveProtectionBinary (0.00s)
    --- PASS: TestResolveProtectionBinary/primary_preferred_when_both_available (0.00s)
    --- PASS: TestResolveProtectionBinary/falls_back_to_pip3_when_pip_is_absent (0.00s)
    --- PASS: TestResolveProtectionBinary/none_available (0.00s)
=== RUN   TestRunProtectionCheckReportsAllCandidatesWhenNoneAvailable
--- PASS: TestRunProtectionCheckReportsAllCandidatesWhenNoneAvailable (0.00s)
=== RUN   TestProtectionTestCases
--- PASS: TestProtectionTestCases (0.00s)
=== RUN   TestPrependPath
--- PASS: TestPrependPath (0.00s)
=== RUN   TestCheckShimScripts
--- PASS: TestCheckShimScripts (0.00s)
=== RUN   TestRunChecks_AllPass
--- PASS: TestRunChecks_AllPass (0.00s)
=== RUN   TestRunChecks_WithFailure
--- PASS: TestRunChecks_WithFailure (0.00s)
=== RUN   TestRunChecks_WarnDoesNotCountAsFailure
--- PASS: TestRunChecks_WarnDoesNotCountAsFailure (0.00s)
=== RUN   TestRunChecks_PreservesCheckMetadata
--- PASS: TestRunChecks_PreservesCheckMetadata (0.00s)
=== RUN   TestCategorySummary_AllPass
--- PASS: TestCategorySummary_AllPass (0.00s)
=== RUN   TestCategorySummary_FailOverridesWarn
--- PASS: TestCategorySummary_FailOverridesWarn (0.00s)
=== RUN   TestCategorySummary_WarnOverridesPass
--- PASS: TestCategorySummary_WarnOverridesPass (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/doctor	0.013s
=== RUN   TestResolve_VisualWins
--- PASS: TestResolve_VisualWins (0.00s)
=== RUN   TestResolve_EditorFallback
--- PASS: TestResolve_EditorFallback (0.00s)
=== RUN   TestResolve_TrimsWhitespace
--- PASS: TestResolve_TrimsWhitespace (0.00s)
=== RUN   TestOpen_RunsEditorWithPath
--- PASS: TestOpen_RunsEditorWithPath (0.00s)
=== RUN   TestOpen_QuotedMultiWordEditor
--- PASS: TestOpen_QuotedMultiWordEditor (0.00s)
=== RUN   TestOpen_EditorExitNonZero
--- PASS: TestOpen_EditorExitNonZero (0.00s)
=== RUN   TestOpen_InvalidQuoting
--- PASS: TestOpen_InvalidQuoting (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/editor	0.009s
=== RUN   TestGetDefaultLogDir
--- PASS: TestGetDefaultLogDir (0.00s)
=== RUN   TestLoggerInitialization
--- PASS: TestLoggerInitialization (0.00s)
=== RUN   TestLogEvent
--- PASS: TestLogEvent (0.10s)
=== RUN   TestLogEventMalwareBlocked
--- PASS: TestLogEventMalwareBlocked (0.01s)
=== RUN   TestLogEventProxyHostObserved
--- PASS: TestLogEventProxyHostObserved (0.00s)
=== RUN   TestInitializeWithFile
--- PASS: TestInitializeWithFile (0.00s)
=== RUN   TestCleanupOldLogs
--- PASS: TestCleanupOldLogs (0.10s)
PASS
ok  	github.com/safedep/pmg/internal/eventlog	0.229s
=== RUN   TestBuildMalysisCacheDisabledDoesNotOpenLocalDB
--- PASS: TestBuildMalysisCacheDisabledDoesNotOpenLocalDB (0.00s)
=== RUN   TestBuildMalysisCacheStoreErrorDegradesToNil
--- PASS: TestBuildMalysisCacheStoreErrorDegradesToNil (0.00s)
=== RUN   TestInferOutcome
=== RUN   TestInferOutcome/success_-_no_issues
=== RUN   TestInferOutcome/error_with_no_blocked_packages
=== RUN   TestInferOutcome/error_with_blocked_packages_-_blocked_takes_precedence
=== RUN   TestInferOutcome/insecure_mode_-_bypasses_all_checks
=== RUN   TestInferOutcome/insecure_mode_with_error_-_error_takes_precedence_when_blockedCount_is_0
=== RUN   TestInferOutcome/insecure_mode_with_blocked_packages
=== RUN   TestInferOutcome/dry_run_mode
=== RUN   TestInferOutcome/dry_run_with_error_-_error_takes_precedence_when_blockedCount_is_0
=== RUN   TestInferOutcome/dry_run_with_user_cancelled
=== RUN   TestInferOutcome/user_cancelled
=== RUN   TestInferOutcome/user_cancelled_with_error_-_error_takes_precedence_when_blockedCount_is_0
=== RUN   TestInferOutcome/blocked_packages
=== RUN   TestInferOutcome/blocked_packages_with_user_cancelled_-_user_cancelled_takes_precedence_for_UX
=== RUN   TestInferOutcome/precedence_test_-_insecure_overrides_dry_run
=== RUN   TestInferOutcome/precedence_test_-_insecure_overrides_user_cancelled
=== RUN   TestInferOutcome/precedence_test_-_insecure_overrides_blocked
=== RUN   TestInferOutcome/precedence_test_-_dry_run_overrides_user_cancelled
=== RUN   TestInferOutcome/precedence_test_-_error_overrides_user_cancelled_when_blockedCount_is_0
=== RUN   TestInferOutcome/precedence_test_-_user_cancelled_overrides_blocked
--- PASS: TestInferOutcome (0.00s)
    --- PASS: TestInferOutcome/success_-_no_issues (0.00s)
    --- PASS: TestInferOutcome/error_with_no_blocked_packages (0.00s)
    --- PASS: TestInferOutcome/error_with_blocked_packages_-_blocked_takes_precedence (0.00s)
    --- PASS: TestInferOutcome/insecure_mode_-_bypasses_all_checks (0.00s)
    --- PASS: TestInferOutcome/insecure_mode_with_error_-_error_takes_precedence_when_blockedCount_is_0 (0.00s)
    --- PASS: TestInferOutcome/insecure_mode_with_blocked_packages (0.00s)
    --- PASS: TestInferOutcome/dry_run_mode (0.00s)
    --- PASS: TestInferOutcome/dry_run_with_error_-_error_takes_precedence_when_blockedCount_is_0 (0.00s)
    --- PASS: TestInferOutcome/dry_run_with_user_cancelled (0.00s)
    --- PASS: TestInferOutcome/user_cancelled (0.00s)
    --- PASS: TestInferOutcome/user_cancelled_with_error_-_error_takes_precedence_when_blockedCount_is_0 (0.00s)
    --- PASS: TestInferOutcome/blocked_packages (0.00s)
    --- PASS: TestInferOutcome/blocked_packages_with_user_cancelled_-_user_cancelled_takes_precedence_for_UX (0.00s)
    --- PASS: TestInferOutcome/precedence_test_-_insecure_overrides_dry_run (0.00s)
    --- PASS: TestInferOutcome/precedence_test_-_insecure_overrides_user_cancelled (0.00s)
    --- PASS: TestInferOutcome/precedence_test_-_insecure_overrides_blocked (0.00s)
    --- PASS: TestInferOutcome/precedence_test_-_dry_run_overrides_user_cancelled (0.00s)
    --- PASS: TestInferOutcome/precedence_test_-_error_overrides_user_cancelled_when_blockedCount_is_0 (0.00s)
    --- PASS: TestInferOutcome/precedence_test_-_user_cancelled_overrides_blocked (0.00s)
=== RUN   TestInferOutcomePrecedence
=== RUN   TestInferOutcomePrecedence/1._error_takes_precedence_when_no_blocks
=== RUN   TestInferOutcomePrecedence/2._insecure_mode_overrides_everything
=== RUN   TestInferOutcomePrecedence/3._dry_run_overrides_user_actions
=== RUN   TestInferOutcomePrecedence/4._error_overrides_user_cancelled_when_blockedCount_is_0
=== RUN   TestInferOutcomePrecedence/5._blocked_packages_override_everything_below
=== RUN   TestInferOutcomePrecedence/6._success_is_default
--- PASS: TestInferOutcomePrecedence (0.00s)
    --- PASS: TestInferOutcomePrecedence/1._error_takes_precedence_when_no_blocks (0.00s)
    --- PASS: TestInferOutcomePrecedence/2._insecure_mode_overrides_everything (0.00s)
    --- PASS: TestInferOutcomePrecedence/3._dry_run_overrides_user_actions (0.00s)
    --- PASS: TestInferOutcomePrecedence/4._error_overrides_user_cancelled_when_blockedCount_is_0 (0.00s)
    --- PASS: TestInferOutcomePrecedence/5._blocked_packages_override_everything_below (0.00s)
    --- PASS: TestInferOutcomePrecedence/6._success_is_default (0.00s)
=== RUN   TestLoadPersistedCAAbsent
--- PASS: TestLoadPersistedCAAbsent (0.00s)
=== RUN   TestLoadPersistedCAPresent
--- PASS: TestLoadPersistedCAPresent (0.05s)
=== RUN   TestSetupCACertificateWritesMergedTempFile
--- PASS: TestSetupCACertificateWritesMergedTempFile (0.09s)
=== RUN   TestSetupCACertificateCreatesMissingOutputDir
--- PASS: TestSetupCACertificateCreatesMissingOutputDir (0.09s)
=== RUN   TestCIEnvOverride
=== RUN   TestCIEnvOverride/sets_CI=true_when_unset
=== RUN   TestCIEnvOverride/does_not_override_explicitly_set_CI
=== RUN   TestCIEnvOverride/does_not_override_CI_set_to_empty
--- PASS: TestCIEnvOverride (0.00s)
    --- PASS: TestCIEnvOverride/sets_CI=true_when_unset (0.00s)
    --- PASS: TestCIEnvOverride/does_not_override_explicitly_set_CI (0.00s)
    --- PASS: TestCIEnvOverride/does_not_override_CI_set_to_empty (0.00s)
=== RUN   TestBuildProxyFlowInterceptorsWiresCustomRegistries
--- PASS: TestBuildProxyFlowInterceptorsWiresCustomRegistries (0.00s)
=== RUN   TestBuildProxyFlowInterceptorsReturnsUsefulErrorForBuiltInOverlap
--- PASS: TestBuildProxyFlowInterceptorsReturnsUsefulErrorForBuiltInOverlap (0.00s)
=== RUN   TestProxyFlowRunRejectsUnloadableProxyRegistries
--- PASS: TestProxyFlowRunRejectsUnloadableProxyRegistries (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/flows	0.239s
=== RUN   TestPathWithinDir
--- PASS: TestPathWithinDir (0.00s)
=== RUN   TestMkdirAllRootOwnedCreatesMissingChain
--- PASS: TestMkdirAllRootOwnedCreatesMissingChain (0.00s)
=== RUN   TestMkdirAllRootOwnedRejectsFileCollision
--- PASS: TestMkdirAllRootOwnedRejectsFileCollision (0.00s)
=== RUN   TestMkdirAllRootOwnedLeavesExistingDirsAlone
--- PASS: TestMkdirAllRootOwnedLeavesExistingDirsAlone (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/fsutil	0.003s
=== RUN   TestSignalInfo
=== RUN   TestSignalInfo/SIGINT_terminated_process
=== RUN   TestSignalInfo/SIGTERM_terminated_process
=== RUN   TestSignalInfo/normal_exit_code_2_is_not_signaled
=== RUN   TestSignalInfo/nil_status_is_not_signaled
=== RUN   TestSignalInfo/non-WaitStatus_value_is_not_signaled
--- PASS: TestSignalInfo (0.00s)
    --- PASS: TestSignalInfo/SIGINT_terminated_process (0.00s)
    --- PASS: TestSignalInfo/SIGTERM_terminated_process (0.00s)
    --- PASS: TestSignalInfo/normal_exit_code_2_is_not_signaled (0.00s)
    --- PASS: TestSignalInfo/nil_status_is_not_signaled (0.00s)
    --- PASS: TestSignalInfo/non-WaitStatus_value_is_not_signaled (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/proc	0.003s
=== RUN   TestBuildInterceptorsWiresCustomRegistries
--- PASS: TestBuildInterceptorsWiresCustomRegistries (0.00s)
=== RUN   TestRunRejectsUnloadableProxyRegistries
--- PASS: TestRunRejectsUnloadableProxyRegistries (0.00s)
=== RUN   TestWriteAndReadState
--- PASS: TestWriteAndReadState (0.00s)
=== RUN   TestWriteStateCreatesMissingDir
--- PASS: TestWriteStateCreatesMissingDir (0.00s)
=== RUN   TestReadStateMissingFile
--- PASS: TestReadStateMissingFile (0.00s)
=== RUN   TestRemoveState
--- PASS: TestRemoveState (0.00s)
=== RUN   TestIsRunningCurrentProcess
--- PASS: TestIsRunningCurrentProcess (0.00s)
=== RUN   TestIsRunningDeadPID
--- PASS: TestIsRunningDeadPID (0.00s)
=== RUN   TestStateFilePath
--- PASS: TestStateFilePath (0.00s)
=== RUN   TestResolveStatePath
=== RUN   TestResolveStatePath/flag_override_wins
=== RUN   TestResolveStatePath/defaults_to_cacheDir
--- PASS: TestResolveStatePath (0.00s)
    --- PASS: TestResolveStatePath/flag_override_wins (0.00s)
    --- PASS: TestResolveStatePath/defaults_to_cacheDir (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/proxyserver	0.018s
=== RUN   TestNewExitError
=== RUN   TestNewExitError/normal_non-zero_exit_carries_the_raw_code
=== RUN   TestNewExitError/signal_termination_resolves_to_128+signum_and_marks_signaled
=== RUN   TestNewExitError/no_wait_status_falls_back_to_the_provided_code
--- PASS: TestNewExitError (0.00s)
    --- PASS: TestNewExitError/normal_non-zero_exit_carries_the_raw_code (0.00s)
    --- PASS: TestNewExitError/signal_termination_resolves_to_128+signum_and_marks_signaled (0.00s)
    --- PASS: TestNewExitError/no_wait_status_falls_back_to_the_provided_code (0.00s)
=== RUN   TestCopyPTYOutput_DataAndEOF
--- PASS: TestCopyPTYOutput_DataAndEOF (0.00s)
=== RUN   TestCopyPTYOutput_CancelDoesNotHang
--- PASS: TestCopyPTYOutput_CancelDoesNotHang (0.30s)
=== RUN   TestCopyPTYOutput_FallbackNonFile
--- PASS: TestCopyPTYOutput_FallbackNonFile (0.00s)
=== RUN   TestInputRouterReadLoopContextStopsOnCancelForFileReader
--- PASS: TestInputRouterReadLoopContextStopsOnCancelForFileReader (0.01s)
=== RUN   TestInputRouterReadLoopContextStopsOnWriteError
--- PASS: TestInputRouterReadLoopContextStopsOnWriteError (0.00s)
=== RUN   TestIsInteractiveTerminal
=== RUN   TestIsInteractiveTerminal/returns_false_when_CI_env_is_set_to_true
=== RUN   TestIsInteractiveTerminal/returns_false_when_CI_env_is_set_to_TRUE_(case_insensitive)
=== RUN   TestIsInteractiveTerminal/returns_false_when_CI_env_is_set_to_True_(mixed_case)
=== RUN   TestIsInteractiveTerminal/returns_false_in_test_runner_(stdin/stdout_are_pipes)
--- PASS: TestIsInteractiveTerminal (0.00s)
    --- PASS: TestIsInteractiveTerminal/returns_false_when_CI_env_is_set_to_true (0.00s)
    --- PASS: TestIsInteractiveTerminal/returns_false_when_CI_env_is_set_to_TRUE_(case_insensitive) (0.00s)
    --- PASS: TestIsInteractiveTerminal/returns_false_when_CI_env_is_set_to_True_(mixed_case) (0.00s)
    --- PASS: TestIsInteractiveTerminal/returns_false_in_test_runner_(stdin/stdout_are_pipes) (0.00s)
=== RUN   TestIsInteractiveTerminalBackgroundJob
--- PASS: TestIsInteractiveTerminalBackgroundJob (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/pty	0.320s
=== RUN   TestNormalizeIsIdempotent
=== RUN   TestNormalizeIsIdempotent/https://packages.example.test/npm//
=== RUN   TestNormalizeIsIdempotent/https://packages.example.test///
=== RUN   TestNormalizeIsIdempotent/https://packages.example.test/npm/%2fteam///
--- PASS: TestNormalizeIsIdempotent (0.00s)
    --- PASS: TestNormalizeIsIdempotent/https://packages.example.test/npm// (0.00s)
    --- PASS: TestNormalizeIsIdempotent/https://packages.example.test/// (0.00s)
    --- PASS: TestNormalizeIsIdempotent/https://packages.example.test/npm/%2fteam/// (0.00s)
=== RUN   TestNormalizeDoesNotExposeMalformedURLCredentials
--- PASS: TestNormalizeDoesNotExposeMalformedURLCredentials (0.00s)
=== RUN   TestNormalizeRejectsUncleanPathSegments
=== RUN   TestNormalizeRejectsUncleanPathSegments/https://packages.example.test//npm
=== RUN   TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm//team
=== RUN   TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm/./team
=== RUN   TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm/../team
=== RUN   TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm/%2e/team
=== RUN   TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm/%2E%2E/team
=== RUN   TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm/%2E./team
--- PASS: TestNormalizeRejectsUncleanPathSegments (0.00s)
    --- PASS: TestNormalizeRejectsUncleanPathSegments/https://packages.example.test//npm (0.00s)
    --- PASS: TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm//team (0.00s)
    --- PASS: TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm/./team (0.00s)
    --- PASS: TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm/../team (0.00s)
    --- PASS: TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm/%2e/team (0.00s)
    --- PASS: TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm/%2E%2E/team (0.00s)
    --- PASS: TestNormalizeRejectsUncleanPathSegments/https://packages.example.test/npm/%2E./team (0.00s)
=== RUN   TestHasUncleanPathSegments
=== RUN   TestHasUncleanPathSegments/#00
=== RUN   TestHasUncleanPathSegments//
=== RUN   TestHasUncleanPathSegments//npm
=== RUN   TestHasUncleanPathSegments//npm/
=== RUN   TestHasUncleanPathSegments//simple/demo/
=== RUN   TestHasUncleanPathSegments//npm//team
=== RUN   TestHasUncleanPathSegments///npm
=== RUN   TestHasUncleanPathSegments//npm/./team
=== RUN   TestHasUncleanPathSegments//npm/../team
=== RUN   TestHasUncleanPathSegments//npm/%2e%2e/team
=== RUN   TestHasUncleanPathSegments//npm/%2E./team
=== RUN   TestHasUncleanPathSegments//npm/.%2e/team
=== RUN   TestHasUncleanPathSegments//npm/a%2Fb/team
--- PASS: TestHasUncleanPathSegments (0.00s)
    --- PASS: TestHasUncleanPathSegments/#00 (0.00s)
    --- PASS: TestHasUncleanPathSegments// (0.00s)
    --- PASS: TestHasUncleanPathSegments//npm (0.00s)
    --- PASS: TestHasUncleanPathSegments//npm/ (0.00s)
    --- PASS: TestHasUncleanPathSegments//simple/demo/ (0.00s)
    --- PASS: TestHasUncleanPathSegments//npm//team (0.00s)
    --- PASS: TestHasUncleanPathSegments///npm (0.00s)
    --- PASS: TestHasUncleanPathSegments//npm/./team (0.00s)
    --- PASS: TestHasUncleanPathSegments//npm/../team (0.00s)
    --- PASS: TestHasUncleanPathSegments//npm/%2e%2e/team (0.00s)
    --- PASS: TestHasUncleanPathSegments//npm/%2E./team (0.00s)
    --- PASS: TestHasUncleanPathSegments//npm/.%2e/team (0.00s)
    --- PASS: TestHasUncleanPathSegments//npm/a%2Fb/team (0.00s)
=== RUN   TestEffectivePort
=== RUN   TestEffectivePort/https/
=== RUN   TestEffectivePort/http/
=== RUN   TestEffectivePort/https/8443
=== RUN   TestEffectivePort/http/8080
=== RUN   TestEffectivePort/HTTPS/443
=== RUN   TestEffectivePort/https/443
=== RUN   TestEffectivePort/https/080
=== RUN   TestEffectivePort/https/0
=== RUN   TestEffectivePort/https/65536
=== RUN   TestEffectivePort/https/abc
=== RUN   TestEffectivePort/https/443x
=== RUN   TestEffectivePort/ftp/
=== RUN   TestEffectivePort/ftp/21
--- PASS: TestEffectivePort (0.00s)
    --- PASS: TestEffectivePort/https/ (0.00s)
    --- PASS: TestEffectivePort/http/ (0.00s)
    --- PASS: TestEffectivePort/https/8443 (0.00s)
    --- PASS: TestEffectivePort/http/8080 (0.00s)
    --- PASS: TestEffectivePort/HTTPS/443 (0.00s)
    --- PASS: TestEffectivePort/https/443 (0.00s)
    --- PASS: TestEffectivePort/https/080 (0.00s)
    --- PASS: TestEffectivePort/https/0 (0.00s)
    --- PASS: TestEffectivePort/https/65536 (0.00s)
    --- PASS: TestEffectivePort/https/abc (0.00s)
    --- PASS: TestEffectivePort/https/443x (0.00s)
    --- PASS: TestEffectivePort/ftp/ (0.00s)
    --- PASS: TestEffectivePort/ftp/21 (0.00s)
=== RUN   TestNormalizeEscapedPath
=== RUN   TestNormalizeEscapedPath//npm/team
=== RUN   TestNormalizeEscapedPath//npm/%2fteam
=== RUN   TestNormalizeEscapedPath//npm/%2Fteam
=== RUN   TestNormalizeEscapedPath//npm/%zz/team
=== RUN   TestNormalizeEscapedPath//npm/%2
=== RUN   TestNormalizeEscapedPath//@scope%2Fname
--- PASS: TestNormalizeEscapedPath (0.00s)
    --- PASS: TestNormalizeEscapedPath//npm/team (0.00s)
    --- PASS: TestNormalizeEscapedPath//npm/%2fteam (0.00s)
    --- PASS: TestNormalizeEscapedPath//npm/%2Fteam (0.00s)
    --- PASS: TestNormalizeEscapedPath//npm/%zz/team (0.00s)
    --- PASS: TestNormalizeEscapedPath//npm/%2 (0.00s)
    --- PASS: TestNormalizeEscapedPath//@scope%2Fname (0.00s)
=== RUN   TestNormalizeBasePath
--- PASS: TestNormalizeBasePath (0.00s)
=== RUN   TestNormalizeStripsTrailingDNSDot
--- PASS: TestNormalizeStripsTrailingDNSDot (0.00s)
=== RUN   TestNormalizeHostnameStripsTrailingDNSDot
--- PASS: TestNormalizeHostnameStripsTrailingDNSDot (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/registryurl	0.006s
=== RUN   TestExtractExit
=== RUN   TestExtractExit/direct_non-zero_exit_resolves_the_real_code
=== RUN   TestExtractExit/direct_signal_termination_resolves_to_128+signum
=== RUN   TestExtractExit/pty_exit_error_reads_its_fields_directly
=== RUN   TestExtractExit/non-exit_error_is_unresolved
--- PASS: TestExtractExit (0.00s)
    --- PASS: TestExtractExit/direct_non-zero_exit_resolves_the_real_code (0.00s)
    --- PASS: TestExtractExit/direct_signal_termination_resolves_to_128+signum (0.00s)
    --- PASS: TestExtractExit/pty_exit_error_reads_its_fields_directly (0.00s)
    --- PASS: TestExtractExit/non-exit_error_is_unresolved (0.00s)
=== RUN   TestDecideExit
=== RUN   TestDecideExit/plain_child_exit_becomes_a_transparent_ChildExitError
=== RUN   TestDecideExit/scrubbed_env_count_is_carried_for_the_exit_hint
=== RUN   TestDecideExit/signaled_child_exit_is_transparent_and_signaled
=== RUN   TestDecideExit/unresolved_exit_is_a_visible_launch_failure
--- PASS: TestDecideExit (0.00s)
    --- PASS: TestDecideExit/plain_child_exit_becomes_a_transparent_ChildExitError (0.00s)
    --- PASS: TestDecideExit/scrubbed_env_count_is_carried_for_the_exit_hint (0.00s)
    --- PASS: TestDecideExit/signaled_child_exit_is_transparent_and_signaled (0.00s)
    --- PASS: TestDecideExit/unresolved_exit_is_a_visible_launch_failure (0.00s)
=== RUN   TestClassifyTransparentChildExit
--- PASS: TestClassifyTransparentChildExit (0.00s)
=== RUN   TestMergeEnvOverridesExistingValues
--- PASS: TestMergeEnvOverridesExistingValues (0.00s)
=== RUN   TestModeEnvOverrides
--- PASS: TestModeEnvOverrides (0.00s)
=== RUN   TestExecutionModeAuto
--- PASS: TestExecutionModeAuto (0.00s)
=== RUN   TestExecuteWithOptionsRunsDirectHookBeforeSandbox
--- PASS: TestExecuteWithOptionsRunsDirectHookBeforeSandbox (0.00s)
=== RUN   TestExecuteWithOptionsMissingPackageManager
--- PASS: TestExecuteWithOptionsMissingPackageManager (0.00s)
=== RUN   TestPTYOutputTeesToSandboxDiagnostics
cat: /work/.env: Permission denied
--- PASS: TestPTYOutputTeesToSandboxDiagnostics (0.00s)
=== RUN   TestPTYOutputIsStdoutWithoutDiagnostics
--- PASS: TestPTYOutputIsStdoutWithoutDiagnostics (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/runner	0.020s
=== RUN   TestSplit
=== RUN   TestSplit/empty_string
=== RUN   TestSplit/whitespace_only
=== RUN   TestSplit/single_token
=== RUN   TestSplit/command_with_flag
=== RUN   TestSplit/collapses_repeated_whitespace
=== RUN   TestSplit/leading_and_trailing_whitespace
=== RUN   TestSplit/double-quoted_path_with_spaces
=== RUN   TestSplit/single-quoted_path_with_spaces
=== RUN   TestSplit/backslash-escaped_space
=== RUN   TestSplit/double_quote_inside_double_quotes_via_backslash
=== RUN   TestSplit/single_quotes_inside_double_quotes_are_literal
=== RUN   TestSplit/double_quotes_inside_single_quotes_are_literal
=== RUN   TestSplit/backslash_inside_single_quotes_is_literal
=== RUN   TestSplit/non-special_backslash_in_double_quotes_is_literal
=== RUN   TestSplit/adjacent_quoted_segments_concatenate_into_one_token
=== RUN   TestSplit/empty_double-quoted_token
=== RUN   TestSplit/empty_single-quoted_token
=== RUN   TestSplit/unterminated_double_quote
=== RUN   TestSplit/unterminated_single_quote
=== RUN   TestSplit/trailing_backslash_outside_quotes
=== RUN   TestSplit/trailing_backslash_inside_double_quotes
--- PASS: TestSplit (0.00s)
    --- PASS: TestSplit/empty_string (0.00s)
    --- PASS: TestSplit/whitespace_only (0.00s)
    --- PASS: TestSplit/single_token (0.00s)
    --- PASS: TestSplit/command_with_flag (0.00s)
    --- PASS: TestSplit/collapses_repeated_whitespace (0.00s)
    --- PASS: TestSplit/leading_and_trailing_whitespace (0.00s)
    --- PASS: TestSplit/double-quoted_path_with_spaces (0.00s)
    --- PASS: TestSplit/single-quoted_path_with_spaces (0.00s)
    --- PASS: TestSplit/backslash-escaped_space (0.00s)
    --- PASS: TestSplit/double_quote_inside_double_quotes_via_backslash (0.00s)
    --- PASS: TestSplit/single_quotes_inside_double_quotes_are_literal (0.00s)
    --- PASS: TestSplit/double_quotes_inside_single_quotes_are_literal (0.00s)
    --- PASS: TestSplit/backslash_inside_single_quotes_is_literal (0.00s)
    --- PASS: TestSplit/non-special_backslash_in_double_quotes_is_literal (0.00s)
    --- PASS: TestSplit/adjacent_quoted_segments_concatenate_into_one_token (0.00s)
    --- PASS: TestSplit/empty_double-quoted_token (0.00s)
    --- PASS: TestSplit/empty_single-quoted_token (0.00s)
    --- PASS: TestSplit/unterminated_double_quote (0.00s)
    --- PASS: TestSplit/unterminated_single_quote (0.00s)
    --- PASS: TestSplit/trailing_backslash_outside_quotes (0.00s)
    --- PASS: TestSplit/trailing_backslash_inside_double_quotes (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/shellwords	0.012s
=== RUN   TestBinaryNotFoundError
--- PASS: TestBinaryNotFoundError (0.00s)
=== RUN   TestFilterPMGFromPath
=== RUN   TestFilterPMGFromPath/removes_pmg_bin_from_middle
=== RUN   TestFilterPMGFromPath/removes_pmg_bin_from_start
=== RUN   TestFilterPMGFromPath/removes_pmg_bin_from_end
=== RUN   TestFilterPMGFromPath/no_pmg_bin_present
=== RUN   TestFilterPMGFromPath/empty_path
=== RUN   TestFilterPMGFromPath/only_pmg_bin
=== RUN   TestFilterPMGFromPath/does_not_remove_partial_matches
=== RUN   TestFilterPMGFromPath/env_var_strips_non-legacy_shim_dir
=== RUN   TestFilterPMGFromPath/system_shim_dir_is_stripped_without_env_var
=== RUN   TestFilterPMGFromPath/env_var_strips_arbitrary_shim_dir
=== RUN   TestFilterPMGFromPath/env_var_and_legacy_suffix_both_strip
=== RUN   TestFilterPMGFromPath/env_var_matches_even_with_trailing_slash_in_PATH_entry
=== RUN   TestFilterPMGFromPath/env_var_unset_falls_back_to_legacy_suffix_only
--- PASS: TestFilterPMGFromPath (0.00s)
    --- PASS: TestFilterPMGFromPath/removes_pmg_bin_from_middle (0.00s)
    --- PASS: TestFilterPMGFromPath/removes_pmg_bin_from_start (0.00s)
    --- PASS: TestFilterPMGFromPath/removes_pmg_bin_from_end (0.00s)
    --- PASS: TestFilterPMGFromPath/no_pmg_bin_present (0.00s)
    --- PASS: TestFilterPMGFromPath/empty_path (0.00s)
    --- PASS: TestFilterPMGFromPath/only_pmg_bin (0.00s)
    --- PASS: TestFilterPMGFromPath/does_not_remove_partial_matches (0.00s)
    --- PASS: TestFilterPMGFromPath/env_var_strips_non-legacy_shim_dir (0.00s)
    --- PASS: TestFilterPMGFromPath/system_shim_dir_is_stripped_without_env_var (0.00s)
    --- PASS: TestFilterPMGFromPath/env_var_strips_arbitrary_shim_dir (0.00s)
    --- PASS: TestFilterPMGFromPath/env_var_and_legacy_suffix_both_strip (0.00s)
    --- PASS: TestFilterPMGFromPath/env_var_matches_even_with_trailing_slash_in_PATH_entry (0.00s)
    --- PASS: TestFilterPMGFromPath/env_var_unset_falls_back_to_legacy_suffix_only (0.00s)
=== RUN   TestResolveRealBinary
=== RUN   TestResolveRealBinary/skips_shim_and_finds_real_binary
=== RUN   TestResolveRealBinary/returns_error_when_binary_not_found_outside_shim_dir
=== RUN   TestResolveRealBinary/works_when_no_shim_dir_exists_in_PATH
=== RUN   TestResolveRealBinary/resolves_correct_binary_when_multiple_exist
=== RUN   TestResolveRealBinary/restores_original_PATH_after_resolution
--- PASS: TestResolveRealBinary (0.00s)
    --- PASS: TestResolveRealBinary/skips_shim_and_finds_real_binary (0.00s)
    --- PASS: TestResolveRealBinary/returns_error_when_binary_not_found_outside_shim_dir (0.00s)
    --- PASS: TestResolveRealBinary/works_when_no_shim_dir_exists_in_PATH (0.00s)
    --- PASS: TestResolveRealBinary/resolves_correct_binary_when_multiple_exist (0.00s)
    --- PASS: TestResolveRealBinary/restores_original_PATH_after_resolution (0.00s)
=== RUN   TestResolveRealBinaryConcurrent
--- PASS: TestResolveRealBinaryConcurrent (0.00s)
=== RUN   TestFilterPMGFromEnv
=== RUN   TestFilterPMGFromEnv/filters_PATH_entry
=== RUN   TestFilterPMGFromEnv/no_PATH_entry
=== RUN   TestFilterPMGFromEnv/empty_env
=== RUN   TestFilterPMGFromEnv/drops_PMG_SHIM_PATH_from_child_env
--- PASS: TestFilterPMGFromEnv (0.00s)
    --- PASS: TestFilterPMGFromEnv/filters_PATH_entry (0.00s)
    --- PASS: TestFilterPMGFromEnv/no_PATH_entry (0.00s)
    --- PASS: TestFilterPMGFromEnv/empty_env (0.00s)
    --- PASS: TestFilterPMGFromEnv/drops_PMG_SHIM_PATH_from_child_env (0.00s)
=== RUN   TestFilterPMGFromPathStripsDataDirShims
=== RUN   TestFilterPMGFromPathStripsDataDirShims/strips_XDG_data_shim_dir
=== RUN   TestFilterPMGFromPathStripsDataDirShims/strips_a_relocated_XDG_DATA_HOME_shim_dir
=== RUN   TestFilterPMGFromPathStripsDataDirShims/strips_the_macOS_data_shim_dir
=== RUN   TestFilterPMGFromPathStripsDataDirShims/strips_legacy_and_data_dirs_together
=== RUN   TestFilterPMGFromPathStripsDataDirShims/keeps_an_unrelated_safedep_directory
--- PASS: TestFilterPMGFromPathStripsDataDirShims (0.00s)
    --- PASS: TestFilterPMGFromPathStripsDataDirShims/strips_XDG_data_shim_dir (0.00s)
    --- PASS: TestFilterPMGFromPathStripsDataDirShims/strips_a_relocated_XDG_DATA_HOME_shim_dir (0.00s)
    --- PASS: TestFilterPMGFromPathStripsDataDirShims/strips_the_macOS_data_shim_dir (0.00s)
    --- PASS: TestFilterPMGFromPathStripsDataDirShims/strips_legacy_and_data_dirs_together (0.00s)
    --- PASS: TestFilterPMGFromPathStripsDataDirShims/keeps_an_unrelated_safedep_directory (0.00s)
=== RUN   TestShimManagerInstall
--- PASS: TestShimManagerInstall (0.00s)
=== RUN   TestShimManagerRemoveReturnsDirectoryError
--- PASS: TestShimManagerRemoveReturnsDirectoryError (0.00s)
=== RUN   TestShimManagerInstallIdempotent
--- PASS: TestShimManagerInstallIdempotent (0.00s)
=== RUN   TestShimManagerRemove
--- PASS: TestShimManagerRemove (0.00s)
=== RUN   TestShimManagerIsInstalled
--- PASS: TestShimManagerIsInstalled (0.00s)
=== RUN   TestNewDefaultShimManager
--- PASS: TestNewDefaultShimManager (0.00s)
=== RUN   TestShimManagerInstallEscapesPMGBin
--- PASS: TestShimManagerInstallEscapesPMGBin (0.00s)
=== RUN   TestUserBinDirPrefersLegacyDirWithShims
--- PASS: TestUserBinDirPrefersLegacyDirWithShims (0.00s)
=== RUN   TestUserBinDirUsesDataDirWhenLegacyEmpty
--- PASS: TestUserBinDirUsesDataDirWhenLegacyEmpty (0.00s)
=== RUN   TestShimManagerRemoveClearsLegacyDir
--- PASS: TestShimManagerRemoveClearsLegacyDir (0.00s)
=== RUN   TestShimManagerRemoveKeepsNonEmptyLegacyParent
--- PASS: TestShimManagerRemoveKeepsNonEmptyLegacyParent (0.00s)
=== RUN   TestShimManagerRemoveClearsBothPopulatedLayouts
--- PASS: TestShimManagerRemoveClearsBothPopulatedLayouts (0.00s)
=== RUN   TestPruneEmptyParentsStopsOutsidePMGDirs
--- PASS: TestPruneEmptyParentsStopsOutsidePMGDirs (0.00s)
=== RUN   TestPruneEmptyParentsIgnoresSystemDirs
--- PASS: TestPruneEmptyParentsIgnoresSystemDirs (0.00s)
=== RUN   TestSystemShimManagerInstallAndRemove
--- PASS: TestSystemShimManagerInstallAndRemove (0.00s)
=== RUN   TestSystemShimManagerDoesNotTouchUserRc
--- PASS: TestSystemShimManagerDoesNotTouchUserRc (0.00s)
=== RUN   TestSystemShimsInstalledIgnoresUnmanagedFiles
--- PASS: TestSystemShimsInstalledIgnoresUnmanagedFiles (0.00s)
=== RUN   TestWriteSystemProfileRepairsStalePath
--- PASS: TestWriteSystemProfileRepairsStalePath (0.00s)
=== RUN   TestValidateSystemExecutableRejectsPrivateBinary
--- PASS: TestValidateSystemExecutableRejectsPrivateBinary (0.00s)
=== RUN   TestValidateSystemExecutableRejectsGroupWritable
--- PASS: TestValidateSystemExecutableRejectsGroupWritable (0.00s)
=== RUN   TestSystemShimBinaryResolvesInstalledPath
--- PASS: TestSystemShimBinaryResolvesInstalledPath (0.00s)
=== RUN   TestSystemShimBinaryFalseWhenNoShims
--- PASS: TestSystemShimBinaryFalseWhenNoShims (0.00s)
=== RUN   TestParseShimPMGBinRoundTripsShellQuote
--- PASS: TestParseShimPMGBinRoundTripsShellQuote (0.00s)
=== RUN   TestRequirePathSearchableByAll
=== RUN   TestRequirePathSearchableByAll/standard_system_path_passes
=== RUN   TestRequirePathSearchableByAll/non-searchable_ancestor_rejects
--- PASS: TestRequirePathSearchableByAll (0.00s)
    --- PASS: TestRequirePathSearchableByAll/standard_system_path_passes (0.00s)
    --- PASS: TestRequirePathSearchableByAll/non-searchable_ancestor_rejects (0.00s)
=== RUN   TestInstallValidatesExecutableAndRemoveDoesNot
--- PASS: TestInstallValidatesExecutableAndRemoveDoesNot (0.00s)
=== RUN   TestShimScriptsExecutableUnderRestrictiveUmask
--- PASS: TestShimScriptsExecutableUnderRestrictiveUmask (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/shim	0.027s
=== RUN   Test_ErrorConverters
=== RUN   Test_ErrorConverters/AlreadyUseful
=== RUN   Test_ErrorConverters/PackageManagerNotFound
=== RUN   Test_ErrorConverters/FileNotExist
=== RUN   Test_ErrorConverters/PermissionDenied
=== RUN   Test_ErrorConverters/ContextTimeout
=== RUN   Test_ErrorConverters/ContextCanceled
=== RUN   Test_ErrorConverters/UnexpectedEOF
=== RUN   Test_ErrorConverters/WrappedError
=== RUN   Test_ErrorConverters/UnknownError
=== RUN   Test_ErrorConverters/UnknownWrappedError
=== RUN   Test_ErrorConverters/Nil
=== RUN   Test_ErrorConverters/NetworkErrorMessage
--- PASS: Test_ErrorConverters (0.00s)
    --- PASS: Test_ErrorConverters/AlreadyUseful (0.00s)
    --- PASS: Test_ErrorConverters/PackageManagerNotFound (0.00s)
    --- PASS: Test_ErrorConverters/FileNotExist (0.00s)
    --- PASS: Test_ErrorConverters/PermissionDenied (0.00s)
    --- PASS: Test_ErrorConverters/ContextTimeout (0.00s)
    --- PASS: Test_ErrorConverters/ContextCanceled (0.00s)
    --- PASS: Test_ErrorConverters/UnexpectedEOF (0.00s)
    --- PASS: Test_ErrorConverters/WrappedError (0.00s)
    --- PASS: Test_ErrorConverters/UnknownError (0.00s)
    --- PASS: Test_ErrorConverters/UnknownWrappedError (0.00s)
    --- PASS: Test_ErrorConverters/Nil (0.00s)
    --- PASS: Test_ErrorConverters/NetworkErrorMessage (0.00s)
=== RUN   Test_convertToUsefulError
=== RUN   Test_convertToUsefulError/Nil
=== RUN   Test_convertToUsefulError/AlreadyUseful
=== RUN   Test_convertToUsefulError/Converted
=== RUN   Test_convertToUsefulError/UnknownFallsBackToRootCause
=== RUN   Test_convertToUsefulError/UnknownWrappedExtractsRootCause
--- PASS: Test_convertToUsefulError (0.00s)
    --- PASS: Test_convertToUsefulError/Nil (0.00s)
    --- PASS: Test_convertToUsefulError/AlreadyUseful (0.00s)
    --- PASS: Test_convertToUsefulError/Converted (0.00s)
    --- PASS: Test_convertToUsefulError/UnknownFallsBackToRootCause (0.00s)
    --- PASS: Test_convertToUsefulError/UnknownWrappedExtractsRootCause (0.00s)
=== RUN   TestExtractPathFromError
=== RUN   TestExtractPathFromError/PathError
=== RUN   TestExtractPathFromError/LinkError
=== RUN   TestExtractPathFromError/generic_error
--- PASS: TestExtractPathFromError (0.00s)
    --- PASS: TestExtractPathFromError/PathError (0.00s)
    --- PASS: TestExtractPathFromError/LinkError (0.00s)
    --- PASS: TestExtractPathFromError/generic_error (0.00s)
=== RUN   TestClassifyExit
=== RUN   TestClassifyExit/genuine_non-zero_child_exit_prints_a_dim_notice_and_mirrors_the_code
=== RUN   TestClassifyExit/transparent_exit_is_detected_even_when_wrapped
=== RUN   TestClassifyExit/scrubbed_env_vars_append_a_dim_hint_line
=== RUN   TestClassifyExit/zero_scrubbed_env_vars_keep_the_notice_to_one_line
=== RUN   TestClassifyExit/scrubbed_hint_is_suppressed_on_signal_exits
=== RUN   TestClassifyExit/scrubbed_hint_is_suppressed_in_silent_mode
=== RUN   TestClassifyExit/signal_termination_is_silent_but_still_mirrors_the_code
=== RUN   TestClassifyExit/silent_mode_suppresses_the_notice
=== RUN   TestClassifyExit/non-transparent_error_falls_through_to_the_loud_path
--- PASS: TestClassifyExit (0.00s)
    --- PASS: TestClassifyExit/genuine_non-zero_child_exit_prints_a_dim_notice_and_mirrors_the_code (0.00s)
    --- PASS: TestClassifyExit/transparent_exit_is_detected_even_when_wrapped (0.00s)
    --- PASS: TestClassifyExit/scrubbed_env_vars_append_a_dim_hint_line (0.00s)
    --- PASS: TestClassifyExit/zero_scrubbed_env_vars_keep_the_notice_to_one_line (0.00s)
    --- PASS: TestClassifyExit/scrubbed_hint_is_suppressed_on_signal_exits (0.00s)
    --- PASS: TestClassifyExit/scrubbed_hint_is_suppressed_in_silent_mode (0.00s)
    --- PASS: TestClassifyExit/signal_termination_is_silent_but_still_mirrors_the_code (0.00s)
    --- PASS: TestClassifyExit/silent_mode_suppresses_the_notice (0.00s)
    --- PASS: TestClassifyExit/non-transparent_error_falls_through_to_the_loud_path (0.00s)
=== RUN   TestExitFromCommandErrorExitCode
=== RUN   TestExitFromCommandErrorExitCode/missing_package_manager_uses_exit_code_127
=== RUN   TestExitFromCommandErrorExitCode/wrapped_missing_package_manager_preserves_exit_code_127
--- PASS: TestExitFromCommandErrorExitCode (0.00s)
    --- PASS: TestExitFromCommandErrorExitCode/missing_package_manager_uses_exit_code_127 (0.00s)
    --- PASS: TestExitFromCommandErrorExitCode/wrapped_missing_package_manager_preserves_exit_code_127 (0.00s)
=== RUN   TestEcosystemLabel
=== RUN   TestEcosystemLabel/npm
=== RUN   TestEcosystemLabel/pypi
=== RUN   TestEcosystemLabel/go
=== RUN   TestEcosystemLabel/cargo
=== RUN   TestEcosystemLabel/rubygems
=== RUN   TestEcosystemLabel/github_actions
=== RUN   TestEcosystemLabel/unspecified
--- PASS: TestEcosystemLabel (0.00s)
    --- PASS: TestEcosystemLabel/npm (0.00s)
    --- PASS: TestEcosystemLabel/pypi (0.00s)
    --- PASS: TestEcosystemLabel/go (0.00s)
    --- PASS: TestEcosystemLabel/cargo (0.00s)
    --- PASS: TestEcosystemLabel/rubygems (0.00s)
    --- PASS: TestEcosystemLabel/github_actions (0.00s)
    --- PASS: TestEcosystemLabel/unspecified (0.00s)
=== RUN   TestProxyPresenterBlockMessage
=== RUN   TestProxyPresenterBlockMessage/malware
=== RUN   TestProxyPresenterBlockMessage/malware_with_advisory
=== RUN   TestProxyPresenterBlockMessage/user_declined
=== RUN   TestProxyPresenterBlockMessage/malware_without_reference_URL_omits_reference_line
=== RUN   TestProxyPresenterBlockMessage/confirmation_failed_carries_no_advisory
=== RUN   TestProxyPresenterBlockMessage/dependency_cooldown
=== RUN   TestProxyPresenterBlockMessage/nil_context
=== RUN   TestProxyPresenterBlockMessage/no_reason
--- PASS: TestProxyPresenterBlockMessage (0.00s)
    --- PASS: TestProxyPresenterBlockMessage/malware (0.00s)
    --- PASS: TestProxyPresenterBlockMessage/malware_with_advisory (0.00s)
    --- PASS: TestProxyPresenterBlockMessage/user_declined (0.00s)
    --- PASS: TestProxyPresenterBlockMessage/malware_without_reference_URL_omits_reference_line (0.00s)
    --- PASS: TestProxyPresenterBlockMessage/confirmation_failed_carries_no_advisory (0.00s)
    --- PASS: TestProxyPresenterBlockMessage/dependency_cooldown (0.00s)
    --- PASS: TestProxyPresenterBlockMessage/nil_context (0.00s)
    --- PASS: TestProxyPresenterBlockMessage/no_reason (0.00s)
=== RUN   TestProxyPresenterNilAdvisory
--- PASS: TestProxyPresenterNilAdvisory (0.00s)
=== RUN   TestReportNormalMalwareAdvisoryMessage
--- PASS: TestReportNormalMalwareAdvisoryMessage (0.00s)
=== RUN   TestReportNormalNoAdvisoryMessageWhenUnset
--- PASS: TestReportNormalNoAdvisoryMessageWhenUnset (0.00s)
=== RUN   TestReportNormalCooldownAdvisoryMessage
--- PASS: TestReportNormalCooldownAdvisoryMessage (0.00s)
=== RUN   TestReportSilentRendersBlocks
--- PASS: TestReportSilentRendersBlocks (0.00s)
=== RUN   TestReportSilentQuietOnSuccess
--- PASS: TestReportSilentQuietOnSuccess (0.00s)
=== RUN   TestReportSilentCooldownOnlyStaysQuiet
--- PASS: TestReportSilentCooldownOnlyStaysQuiet (0.00s)
=== RUN   TestReportVerboseAdvisoryMessage
--- PASS: TestReportVerboseAdvisoryMessage (0.00s)
=== RUN   TestReportNormalWithheldHintOnError
--- PASS: TestReportNormalWithheldHintOnError (0.00s)
=== RUN   TestReportNormalNoWithheldHintOnSuccess
--- PASS: TestReportNormalNoWithheldHintOnSuccess (0.00s)
=== RUN   TestReportNormalErrorWithoutWithheldStaysQuiet
--- PASS: TestReportNormalErrorWithoutWithheldStaysQuiet (0.00s)
=== RUN   TestReportNormalWithheldHintCapsVersions
--- PASS: TestReportNormalWithheldHintCapsVersions (0.00s)
=== RUN   TestReportNormalWithheldHintDetailAtThreshold
--- PASS: TestReportNormalWithheldHintDetailAtThreshold (0.00s)
=== RUN   TestReportNormalWithheldHintCollapsesManyPackages
--- PASS: TestReportNormalWithheldHintCollapsesManyPackages (0.00s)
=== RUN   TestReportSilentWithheldStaysQuiet
--- PASS: TestReportSilentWithheldStaysQuiet (0.00s)
=== RUN   TestReportVerboseWithheldSection
--- PASS: TestReportVerboseWithheldSection (0.00s)
=== RUN   TestTermWidthFormatTextIndent
--- PASS: TestTermWidthFormatTextIndent (0.00s)
=== RUN   TestFormatSandboxOverrideFlagNil
--- PASS: TestFormatSandboxOverrideFlagNil (0.00s)
=== RUN   TestFormatSandboxOverrideFlagKinds
=== RUN   TestFormatSandboxOverrideFlagKinds/fs_read
=== RUN   TestFormatSandboxOverrideFlagKinds/fs_write
=== RUN   TestFormatSandboxOverrideFlagKinds/fs_delete_or_rename
=== RUN   TestFormatSandboxOverrideFlagKinds/exec
=== RUN   TestFormatSandboxOverrideFlagKinds/generic_deny
--- PASS: TestFormatSandboxOverrideFlagKinds (0.00s)
    --- PASS: TestFormatSandboxOverrideFlagKinds/fs_read (0.00s)
    --- PASS: TestFormatSandboxOverrideFlagKinds/fs_write (0.00s)
    --- PASS: TestFormatSandboxOverrideFlagKinds/fs_delete_or_rename (0.00s)
    --- PASS: TestFormatSandboxOverrideFlagKinds/exec (0.00s)
    --- PASS: TestFormatSandboxOverrideFlagKinds/generic_deny (0.00s)
=== RUN   TestFormatSandboxOverrideFlagEnvScrubIsUnquoted
--- PASS: TestFormatSandboxOverrideFlagEnvScrubIsUnquoted (0.00s)
=== RUN   TestFormatSandboxAllowCommand
=== RUN   TestFormatSandboxAllowCommand/nil
=== RUN   TestFormatSandboxAllowCommand/env_scrub
=== RUN   TestFormatSandboxAllowCommand/file_read
=== RUN   TestFormatSandboxAllowCommand/sensitive_target_is_not_suggested
=== RUN   TestFormatSandboxAllowCommand/secret_env_name_is_not_suggested
=== RUN   TestFormatSandboxAllowCommand/odd_env_name_is_not_rendered
=== RUN   TestFormatSandboxAllowCommand/unsupported_kind
--- PASS: TestFormatSandboxAllowCommand (0.00s)
    --- PASS: TestFormatSandboxAllowCommand/nil (0.00s)
    --- PASS: TestFormatSandboxAllowCommand/env_scrub (0.00s)
    --- PASS: TestFormatSandboxAllowCommand/file_read (0.00s)
    --- PASS: TestFormatSandboxAllowCommand/sensitive_target_is_not_suggested (0.00s)
    --- PASS: TestFormatSandboxAllowCommand/secret_env_name_is_not_suggested (0.00s)
    --- PASS: TestFormatSandboxAllowCommand/odd_env_name_is_not_rendered (0.00s)
    --- PASS: TestFormatSandboxAllowCommand/unsupported_kind (0.00s)
=== RUN   TestFormatSandboxOverrideFlagShellQuotesSpacesAndSingleQuotes
--- PASS: TestFormatSandboxOverrideFlagShellQuotesSpacesAndSingleQuotes (0.00s)
=== RUN   TestFormatSandboxHintEmpty
--- PASS: TestFormatSandboxHintEmpty (0.00s)
=== RUN   TestFormatSandboxHintIncludesOverride
--- PASS: TestFormatSandboxHintIncludesOverride (0.00s)
=== RUN   TestFormatSandboxDetailsIncludesMatchedRule
--- PASS: TestFormatSandboxDetailsIncludesMatchedRule (0.00s)
=== RUN   TestFormatSandboxDetailsEmpty
--- PASS: TestFormatSandboxDetailsEmpty (0.00s)
=== RUN   TestRenderSandboxViolationContainsKeySections
--- PASS: TestRenderSandboxViolationContainsKeySections (0.00s)
=== RUN   TestRenderSandboxViolationRejectsNilRecord
--- PASS: TestRenderSandboxViolationRejectsNilRecord (0.00s)
=== RUN   TestRenderSandboxViolationIncludesRememberHint
--- PASS: TestRenderSandboxViolationIncludesRememberHint (0.00s)
=== RUN   TestRenderSandboxViolationOmitsRememberHintWithoutOverride
--- PASS: TestRenderSandboxViolationOmitsRememberHintWithoutOverride (0.00s)
=== RUN   TestRenderSandboxViolationOmitsRememberHintForSensitiveTarget
--- PASS: TestRenderSandboxViolationOmitsRememberHintForSensitiveTarget (0.00s)
=== RUN   TestRenderSandboxViolationScrubSection
=== RUN   TestRenderSandboxViolationScrubSection/denial_primary_lists_the_scrub
=== RUN   TestRenderSandboxViolationScrubSection/lone_scrub_is_already_the_primary
=== RUN   TestRenderSandboxViolationScrubSection/scrub_primary_still_lists_the_others
--- PASS: TestRenderSandboxViolationScrubSection (0.00s)
    --- PASS: TestRenderSandboxViolationScrubSection/denial_primary_lists_the_scrub (0.00s)
    --- PASS: TestRenderSandboxViolationScrubSection/lone_scrub_is_already_the_primary (0.00s)
    --- PASS: TestRenderSandboxViolationScrubSection/scrub_primary_still_lists_the_others (0.00s)
=== RUN   TestFormatSandboxDetailsExcludesScrubsFromDenialCount
--- PASS: TestFormatSandboxDetailsExcludesScrubsFromDenialCount (0.00s)
=== RUN   TestTermWidthFormatTextFunc
=== RUN   TestTermWidthFormatTextFunc/empty_string
=== RUN   TestTermWidthFormatTextFunc/single_word_less_than_max_width
=== RUN   TestTermWidthFormatTextFunc/single_word_longer_than_max_width
=== RUN   TestTermWidthFormatTextFunc/multiple_words_on_single_line
=== RUN   TestTermWidthFormatTextFunc/multiple_words_wrapped_to_multiple_lines
=== RUN   TestTermWidthFormatTextFunc/text_with_existing_newlines
=== RUN   TestTermWidthFormatTextFunc/text_with_multiple_spaces
=== RUN   TestTermWidthFormatTextFunc/very_small_max_width
=== RUN   TestTermWidthFormatTextFunc/large_max_width
--- PASS: TestTermWidthFormatTextFunc (0.00s)
    --- PASS: TestTermWidthFormatTextFunc/empty_string (0.00s)
    --- PASS: TestTermWidthFormatTextFunc/single_word_less_than_max_width (0.00s)
    --- PASS: TestTermWidthFormatTextFunc/single_word_longer_than_max_width (0.00s)
    --- PASS: TestTermWidthFormatTextFunc/multiple_words_on_single_line (0.00s)
    --- PASS: TestTermWidthFormatTextFunc/multiple_words_wrapped_to_multiple_lines (0.00s)
    --- PASS: TestTermWidthFormatTextFunc/text_with_existing_newlines (0.00s)
    --- PASS: TestTermWidthFormatTextFunc/text_with_multiple_spaces (0.00s)
    --- PASS: TestTermWidthFormatTextFunc/very_small_max_width (0.00s)
    --- PASS: TestTermWidthFormatTextFunc/large_max_width (0.00s)
PASS
ok  	github.com/safedep/pmg/internal/ui	0.012s
=== RUN   TestCargoPackageManagerParseCommand
=== RUN   TestCargoPackageManagerParseCommand/cargo_version_is_non-download
=== RUN   TestCargoPackageManagerParseCommand/cargo_clean_is_non-download
=== RUN   TestCargoPackageManagerParseCommand/cargo_new_is_non-download
=== RUN   TestCargoPackageManagerParseCommand/cargo_metadata_is_not_non-download_(resolves_the_graph,_can_fetch_the_index)
=== RUN   TestCargoPackageManagerParseCommand/cargo_fmt_is_not_non-download_(resolves_workspace_metadata)
=== RUN   TestCargoPackageManagerParseCommand/cargo_build_is_manifest_install
=== RUN   TestCargoPackageManagerParseCommand/cargo_run_alias_is_manifest_install
=== RUN   TestCargoPackageManagerParseCommand/cargo_test_is_manifest_install
=== RUN   TestCargoPackageManagerParseCommand/cargo_fetch_is_manifest_install
=== RUN   TestCargoPackageManagerParseCommand/cargo_update_is_manifest_install
=== RUN   TestCargoPackageManagerParseCommand/cargo_add_with_exact_version_is_explicit
=== RUN   TestCargoPackageManagerParseCommand/cargo_add_with_caret_requirement_is_not_explicit
=== RUN   TestCargoPackageManagerParseCommand/cargo_add_without_version
=== RUN   TestCargoPackageManagerParseCommand/cargo_add_multiple_crates_with_feature_flag_value_skipped
=== RUN   TestCargoPackageManagerParseCommand/cargo_add_dev_dependency
=== RUN   TestCargoPackageManagerParseCommand/cargo_add_path_dependency_yields_no_registry_target
=== RUN   TestCargoPackageManagerParseCommand/cargo_add_git_dependency_yields_no_registry_target
=== RUN   TestCargoPackageManagerParseCommand/cargo_install_with_at_version
=== RUN   TestCargoPackageManagerParseCommand/cargo_install_with_version_flag
=== RUN   TestCargoPackageManagerParseCommand/cargo_install_with_version_flag_equals_form
=== RUN   TestCargoPackageManagerParseCommand/cargo_install_local_path_is_manifest_install
=== RUN   TestCargoPackageManagerParseCommand/toolchain_selector_is_not_the_subcommand
=== RUN   TestCargoPackageManagerParseCommand/global_value_flag_does_not_hide_the_subcommand
=== RUN   TestCargoPackageManagerParseCommand/global_flag_value_matching_a_non-download_command_is_not_misclassified
=== RUN   TestCargoPackageManagerParseCommand/crate_name_is_lowercased_for_interceptor_matching
=== RUN   TestCargoPackageManagerParseCommand/no_subcommand
--- PASS: TestCargoPackageManagerParseCommand (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_version_is_non-download (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_clean_is_non-download (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_new_is_non-download (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_metadata_is_not_non-download_(resolves_the_graph,_can_fetch_the_index) (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_fmt_is_not_non-download_(resolves_workspace_metadata) (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_build_is_manifest_install (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_run_alias_is_manifest_install (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_test_is_manifest_install (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_fetch_is_manifest_install (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_update_is_manifest_install (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_add_with_exact_version_is_explicit (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_add_with_caret_requirement_is_not_explicit (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_add_without_version (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_add_multiple_crates_with_feature_flag_value_skipped (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_add_dev_dependency (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_add_path_dependency_yields_no_registry_target (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_add_git_dependency_yields_no_registry_target (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_install_with_at_version (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_install_with_version_flag (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_install_with_version_flag_equals_form (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/cargo_install_local_path_is_manifest_install (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/toolchain_selector_is_not_the_subcommand (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/global_value_flag_does_not_hide_the_subcommand (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/global_flag_value_matching_a_non-download_command_is_not_misclassified (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/crate_name_is_lowercased_for_interceptor_matching (0.00s)
    --- PASS: TestCargoPackageManagerParseCommand/no_subcommand (0.00s)
=== RUN   TestCargoExactVersion
--- PASS: TestCargoExactVersion (0.00s)
=== RUN   TestGoPackageManagerParseCommand
=== RUN   TestGoPackageManagerParseCommand/go_version_is_non-download
=== RUN   TestGoPackageManagerParseCommand/go_env_is_non-download
=== RUN   TestGoPackageManagerParseCommand/go_vet_is_not_non-download_(can_fetch_on_cold_cache)
=== RUN   TestGoPackageManagerParseCommand/go_fmt_is_not_non-download_(runs_go_list,_can_fetch_on_cold_cache)
=== RUN   TestGoPackageManagerParseCommand/go_clean_is_not_non-download_(loads_packages,_can_fetch_on_cold_cache)
=== RUN   TestGoPackageManagerParseCommand/go_build_runs_with_proxy
=== RUN   TestGoPackageManagerParseCommand/go_get_with_canonical_version
=== RUN   TestGoPackageManagerParseCommand/go_get_with_pseudo-version_is_explicit
=== RUN   TestGoPackageManagerParseCommand/go_install_with_latest_query_is_not_explicit
=== RUN   TestGoPackageManagerParseCommand/go_get_with_branch_query_is_not_explicit
=== RUN   TestGoPackageManagerParseCommand/go_install_local_path_yields_no_target
=== RUN   TestGoPackageManagerParseCommand/go_run_current_dir_yields_no_target
=== RUN   TestGoPackageManagerParseCommand/go_get_without_version
=== RUN   TestGoPackageManagerParseCommand/flags_before_target_are_skipped
=== RUN   TestGoPackageManagerParseCommand/go_mod_tidy_is_manifest_install
=== RUN   TestGoPackageManagerParseCommand/go_mod_download_without_args_is_manifest_install
=== RUN   TestGoPackageManagerParseCommand/go_mod_download_with_module
=== RUN   TestGoPackageManagerParseCommand/no_subcommand
--- PASS: TestGoPackageManagerParseCommand (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_version_is_non-download (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_env_is_non-download (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_vet_is_not_non-download_(can_fetch_on_cold_cache) (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_fmt_is_not_non-download_(runs_go_list,_can_fetch_on_cold_cache) (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_clean_is_not_non-download_(loads_packages,_can_fetch_on_cold_cache) (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_build_runs_with_proxy (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_get_with_canonical_version (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_get_with_pseudo-version_is_explicit (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_install_with_latest_query_is_not_explicit (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_get_with_branch_query_is_not_explicit (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_install_local_path_yields_no_target (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_run_current_dir_yields_no_target (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_get_without_version (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/flags_before_target_are_skipped (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_mod_tidy_is_manifest_install (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_mod_download_without_args_is_manifest_install (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/go_mod_download_with_module (0.00s)
    --- PASS: TestGoPackageManagerParseCommand/no_subcommand (0.00s)
=== RUN   TestIsGoRemoteModuleTarget
--- PASS: TestIsGoRemoteModuleTarget (0.00s)
=== RUN   TestNormalizeGoProxy
=== RUN   TestNormalizeGoProxy/empty_defaults_to_public_proxy_without_direct
=== RUN   TestNormalizeGoProxy/default_value_drops_direct
=== RUN   TestNormalizeGoProxy/pipe_separator_collapses_to_comma
=== RUN   TestNormalizeGoProxy/direct_only_injects_public_proxy
=== RUN   TestNormalizeGoProxy/off_is_kept_and_nothing_is_intercepted
=== RUN   TestNormalizeGoProxy/proxy_with_base_path_keeps_full_base_URL
=== RUN   TestNormalizeGoProxy/unschemed_entry_defaults_to_https_(go_behavior)
=== RUN   TestNormalizeGoProxy/unschemed_entry_with_port
=== RUN   TestNormalizeGoProxy/http_proxy_is_kept_and_intercepted
=== RUN   TestNormalizeGoProxy/file_proxy_kept_verbatim_with_no_host
=== RUN   TestNormalizeGoProxy/whitespace_and_empty_entries_are_ignored
--- PASS: TestNormalizeGoProxy (0.00s)
    --- PASS: TestNormalizeGoProxy/empty_defaults_to_public_proxy_without_direct (0.00s)
    --- PASS: TestNormalizeGoProxy/default_value_drops_direct (0.00s)
    --- PASS: TestNormalizeGoProxy/pipe_separator_collapses_to_comma (0.00s)
    --- PASS: TestNormalizeGoProxy/direct_only_injects_public_proxy (0.00s)
    --- PASS: TestNormalizeGoProxy/off_is_kept_and_nothing_is_intercepted (0.00s)
    --- PASS: TestNormalizeGoProxy/proxy_with_base_path_keeps_full_base_URL (0.00s)
    --- PASS: TestNormalizeGoProxy/unschemed_entry_defaults_to_https_(go_behavior) (0.00s)
    --- PASS: TestNormalizeGoProxy/unschemed_entry_with_port (0.00s)
    --- PASS: TestNormalizeGoProxy/http_proxy_is_kept_and_intercepted (0.00s)
    --- PASS: TestNormalizeGoProxy/file_proxy_kept_verbatim_with_no_host (0.00s)
    --- PASS: TestNormalizeGoProxy/whitespace_and_empty_entries_are_ignored (0.00s)
=== RUN   TestNpxExecutorParseCommand
=== RUN   TestNpxExecutorParseCommand/bare_npx_invocation
=== RUN   TestNpxExecutorParseCommand/scoped_package_via_-p_flag
=== RUN   TestNpxExecutorParseCommand/scoped_package_with_version
=== RUN   TestNpxExecutorParseCommand/package_as_first_positional_arg
=== RUN   TestNpxExecutorParseCommand/package_with_version_as_first_positional_arg
=== RUN   TestNpxExecutorParseCommand/package_via_-p_flag_with_different_binary
=== RUN   TestNpxExecutorParseCommand/single_package_using_-p_flag_npx_command_with_binary
=== RUN   TestNpxExecutorParseCommand/single_package_using_--package_flag_npx_command_with_binary
=== RUN   TestNpxExecutorParseCommand/multiple_scoped_packages_via_flags_and_args
=== RUN   TestNpxExecutorParseCommand/multiple_packages_via_flags_and_scoped
=== RUN   TestNpxExecutorParseCommand/multiple_packages_via_flags_and_args
--- PASS: TestNpxExecutorParseCommand (0.00s)
    --- PASS: TestNpxExecutorParseCommand/bare_npx_invocation (0.00s)
    --- PASS: TestNpxExecutorParseCommand/scoped_package_via_-p_flag (0.00s)
    --- PASS: TestNpxExecutorParseCommand/scoped_package_with_version (0.00s)
    --- PASS: TestNpxExecutorParseCommand/package_as_first_positional_arg (0.00s)
    --- PASS: TestNpxExecutorParseCommand/package_with_version_as_first_positional_arg (0.00s)
    --- PASS: TestNpxExecutorParseCommand/package_via_-p_flag_with_different_binary (0.00s)
    --- PASS: TestNpxExecutorParseCommand/single_package_using_-p_flag_npx_command_with_binary (0.00s)
    --- PASS: TestNpxExecutorParseCommand/single_package_using_--package_flag_npx_command_with_binary (0.00s)
    --- PASS: TestNpxExecutorParseCommand/multiple_scoped_packages_via_flags_and_args (0.00s)
    --- PASS: TestNpxExecutorParseCommand/multiple_packages_via_flags_and_scoped (0.00s)
    --- PASS: TestNpxExecutorParseCommand/multiple_packages_via_flags_and_args (0.00s)
=== RUN   TestPnpxExecutorParseCommand
=== RUN   TestPnpxExecutorParseCommand/bare_pnpx_invocation
=== RUN   TestPnpxExecutorParseCommand/scoped_package_via_package_flag
=== RUN   TestPnpxExecutorParseCommand/scoped_package_with_version
=== RUN   TestPnpxExecutorParseCommand/single_package_command
=== RUN   TestPnpxExecutorParseCommand/multiple_scoped_packages_via_flags_and_args
=== RUN   TestPnpxExecutorParseCommand/multiple_packages_via_flags_and_scoped
=== RUN   TestPnpxExecutorParseCommand/multiple_packages_via_flags_and_args
--- PASS: TestPnpxExecutorParseCommand (0.00s)
    --- PASS: TestPnpxExecutorParseCommand/bare_pnpx_invocation (0.00s)
    --- PASS: TestPnpxExecutorParseCommand/scoped_package_via_package_flag (0.00s)
    --- PASS: TestPnpxExecutorParseCommand/scoped_package_with_version (0.00s)
    --- PASS: TestPnpxExecutorParseCommand/single_package_command (0.00s)
    --- PASS: TestPnpxExecutorParseCommand/multiple_scoped_packages_via_flags_and_args (0.00s)
    --- PASS: TestPnpxExecutorParseCommand/multiple_packages_via_flags_and_scoped (0.00s)
    --- PASS: TestPnpxExecutorParseCommand/multiple_packages_via_flags_and_args (0.00s)
=== RUN   TestNpmParseCommand
=== RUN   TestNpmParseCommand/install_a_single_package
=== RUN   TestNpmParseCommand/install_a_single_package_with_specific_version
=== RUN   TestNpmParseCommand/install_a_development_package
=== RUN   TestNpmParseCommand/install_a_development_package_with_short_flag
=== RUN   TestNpmParseCommand/no_install_target
=== RUN   TestNpmParseCommand/multiple_package_installations
=== RUN   TestNpmParseCommand/update_is_not_a_known_non-download_command_(proxy_runs)
=== RUN   TestNpmParseCommand/ci_is_not_a_known_non-download_command_(proxy_runs)
=== RUN   TestNpmParseCommand/audit_is_not_a_known_non-download_command_(proxy_runs;_audit_fix_can_download)
=== RUN   TestNpmParseCommand/ls_is_a_known_non-download_command_(proxy_skipped)
=== RUN   TestNpmParseCommand/install_sets_MayDownloadPackages_via_IsInstallationCommand
=== RUN   TestNpmParseCommand/skip_intermediate_flags
=== RUN   TestNpmParseCommand/multiple_development_packages
=== RUN   TestNpmParseCommand/second_package_has_a_version
=== RUN   TestNpmParseCommand/manifest_installation_(bare_install)
=== RUN   TestNpmParseCommand/manifest_installation_(short_form)
=== RUN   TestNpmParseCommand/npm_install_with_dev_flag_but_no_packages
=== RUN   TestNpmParseCommand/npm_install_with_global_flag_with_single_package
=== RUN   TestNpmParseCommand/npm_install_with_global_flag_with_multiple_packages
=== RUN   TestNpmParseCommand/npm_install_with_global_and_dev_flags_with_multiple_packages
--- PASS: TestNpmParseCommand (0.00s)
    --- PASS: TestNpmParseCommand/install_a_single_package (0.00s)
    --- PASS: TestNpmParseCommand/install_a_single_package_with_specific_version (0.00s)
    --- PASS: TestNpmParseCommand/install_a_development_package (0.00s)
    --- PASS: TestNpmParseCommand/install_a_development_package_with_short_flag (0.00s)
    --- PASS: TestNpmParseCommand/no_install_target (0.00s)
    --- PASS: TestNpmParseCommand/multiple_package_installations (0.00s)
    --- PASS: TestNpmParseCommand/update_is_not_a_known_non-download_command_(proxy_runs) (0.00s)
    --- PASS: TestNpmParseCommand/ci_is_not_a_known_non-download_command_(proxy_runs) (0.00s)
    --- PASS: TestNpmParseCommand/audit_is_not_a_known_non-download_command_(proxy_runs;_audit_fix_can_download) (0.00s)
    --- PASS: TestNpmParseCommand/ls_is_a_known_non-download_command_(proxy_skipped) (0.00s)
    --- PASS: TestNpmParseCommand/install_sets_MayDownloadPackages_via_IsInstallationCommand (0.00s)
    --- PASS: TestNpmParseCommand/skip_intermediate_flags (0.00s)
    --- PASS: TestNpmParseCommand/multiple_development_packages (0.00s)
    --- PASS: TestNpmParseCommand/second_package_has_a_version (0.00s)
    --- PASS: TestNpmParseCommand/manifest_installation_(bare_install) (0.00s)
    --- PASS: TestNpmParseCommand/manifest_installation_(short_form) (0.00s)
    --- PASS: TestNpmParseCommand/npm_install_with_dev_flag_but_no_packages (0.00s)
    --- PASS: TestNpmParseCommand/npm_install_with_global_flag_with_single_package (0.00s)
    --- PASS: TestNpmParseCommand/npm_install_with_global_flag_with_multiple_packages (0.00s)
    --- PASS: TestNpmParseCommand/npm_install_with_global_and_dev_flags_with_multiple_packages (0.00s)
=== RUN   TestYarnParseCommand
=== RUN   TestYarnParseCommand/install_a_single_package
=== RUN   TestYarnParseCommand/manifest_installation_with_install_command
=== RUN   TestYarnParseCommand/bare_yarn_command_(manifest_install)
=== RUN   TestYarnParseCommand/yarn_install_with_package_name_(invalid_syntax)
=== RUN   TestYarnParseCommand/second_package_has_a_version
=== RUN   TestYarnParseCommand/skip_intermediate_flags
=== RUN   TestYarnParseCommand/yarn_npm_subcommand_is_not_stripped
--- PASS: TestYarnParseCommand (0.00s)
    --- PASS: TestYarnParseCommand/install_a_single_package (0.00s)
    --- PASS: TestYarnParseCommand/manifest_installation_with_install_command (0.00s)
    --- PASS: TestYarnParseCommand/bare_yarn_command_(manifest_install) (0.00s)
    --- PASS: TestYarnParseCommand/yarn_install_with_package_name_(invalid_syntax) (0.00s)
    --- PASS: TestYarnParseCommand/second_package_has_a_version (0.00s)
    --- PASS: TestYarnParseCommand/skip_intermediate_flags (0.00s)
    --- PASS: TestYarnParseCommand/yarn_npm_subcommand_is_not_stripped (0.00s)
=== RUN   TestPnpmParseCommand
=== RUN   TestPnpmParseCommand/install_a_single_package
=== RUN   TestPnpmParseCommand/install_a_development_package_with_short_flag
=== RUN   TestPnpmParseCommand/manifest_installation
=== RUN   TestPnpmParseCommand/multiple_package_installations
=== RUN   TestPnpmParseCommand/skip_intermediate_flags
--- PASS: TestPnpmParseCommand (0.00s)
    --- PASS: TestPnpmParseCommand/install_a_single_package (0.00s)
    --- PASS: TestPnpmParseCommand/install_a_development_package_with_short_flag (0.00s)
    --- PASS: TestPnpmParseCommand/manifest_installation (0.00s)
    --- PASS: TestPnpmParseCommand/multiple_package_installations (0.00s)
    --- PASS: TestPnpmParseCommand/skip_intermediate_flags (0.00s)
=== RUN   TestBunParseCommand
=== RUN   TestBunParseCommand/install_a_single_package
=== RUN   TestBunParseCommand/install_a_development_package_with_short_flag
=== RUN   TestBunParseCommand/manifest_installation
=== RUN   TestBunParseCommand/manifest_installation_with_short_form
=== RUN   TestBunParseCommand/manifest_installation_with_ci
=== RUN   TestBunParseCommand/multiple_package_installations
=== RUN   TestBunParseCommand/skip_intermediate_flags
--- PASS: TestBunParseCommand (0.00s)
    --- PASS: TestBunParseCommand/install_a_single_package (0.00s)
    --- PASS: TestBunParseCommand/install_a_development_package_with_short_flag (0.00s)
    --- PASS: TestBunParseCommand/manifest_installation (0.00s)
    --- PASS: TestBunParseCommand/manifest_installation_with_short_form (0.00s)
    --- PASS: TestBunParseCommand/manifest_installation_with_ci (0.00s)
    --- PASS: TestBunParseCommand/multiple_package_installations (0.00s)
    --- PASS: TestBunParseCommand/skip_intermediate_flags (0.00s)
=== RUN   TestNpmProxyBehavior
=== RUN   TestNpmProxyBehavior/yarn_upgrade_—_proxy_runs_(may_download)
=== RUN   TestNpmProxyBehavior/pnpm_update_—_proxy_runs_(may_download)
=== RUN   TestNpmProxyBehavior/bun_update_—_proxy_runs_(may_download)
=== RUN   TestNpmProxyBehavior/bun_ci_—_manifest_install
=== RUN   TestNpmProxyBehavior/npm_exec_—_proxy_runs_(may_download_and_run_package)
=== RUN   TestNpmProxyBehavior/pnpm_dlx_—_proxy_runs_(downloads_and_runs_package)
=== RUN   TestNpmProxyBehavior/pnpm_exec_—_proxy_runs_(may_resolve_packages)
=== RUN   TestNpmProxyBehavior/yarn_dlx_—_proxy_runs_(downloads_and_runs_package)
=== RUN   TestNpmProxyBehavior/bun_x_—_proxy_runs_(bun's_npx_equivalent)
=== RUN   TestNpmProxyBehavior/npm_outdated_—_proxy_skipped_(read-only_registry_check)
=== RUN   TestNpmProxyBehavior/npm_list_—_proxy_skipped_(lists_installed_packages)
=== RUN   TestNpmProxyBehavior/pnpm_why_—_proxy_skipped_(dependency_reason_lookup)
=== RUN   TestNpmProxyBehavior/yarn_why_—_proxy_skipped_(dependency_reason_lookup)
=== RUN   TestNpmProxyBehavior/npm_run_dev_—_proxy_runs_(script_runner)
=== RUN   TestNpmProxyBehavior/yarn_run_build_—_proxy_runs_(script_runner)
=== RUN   TestNpmProxyBehavior/bun_run_test_—_proxy_runs_(script_runner)
=== RUN   TestNpmProxyBehavior/npm_exec_test_—_proxy_runs_(test_is_package_arg,_not_subcommand)
=== RUN   TestNpmProxyBehavior/npm_update_config_—_proxy_runs_(config_is_package_name,_not_subcommand)
=== RUN   TestNpmProxyBehavior/npm_publish_--tag_version_—_proxy_runs_(version_is_flag_value,_not_subcommand)
=== RUN   TestNpmProxyBehavior/unknown_npm_subcommand_—_proxy_runs_(fail_safe)
--- PASS: TestNpmProxyBehavior (0.00s)
    --- PASS: TestNpmProxyBehavior/yarn_upgrade_—_proxy_runs_(may_download) (0.00s)
    --- PASS: TestNpmProxyBehavior/pnpm_update_—_proxy_runs_(may_download) (0.00s)
    --- PASS: TestNpmProxyBehavior/bun_update_—_proxy_runs_(may_download) (0.00s)
    --- PASS: TestNpmProxyBehavior/bun_ci_—_manifest_install (0.00s)
    --- PASS: TestNpmProxyBehavior/npm_exec_—_proxy_runs_(may_download_and_run_package) (0.00s)
    --- PASS: TestNpmProxyBehavior/pnpm_dlx_—_proxy_runs_(downloads_and_runs_package) (0.00s)
    --- PASS: TestNpmProxyBehavior/pnpm_exec_—_proxy_runs_(may_resolve_packages) (0.00s)
    --- PASS: TestNpmProxyBehavior/yarn_dlx_—_proxy_runs_(downloads_and_runs_package) (0.00s)
    --- PASS: TestNpmProxyBehavior/bun_x_—_proxy_runs_(bun's_npx_equivalent) (0.00s)
    --- PASS: TestNpmProxyBehavior/npm_outdated_—_proxy_skipped_(read-only_registry_check) (0.00s)
    --- PASS: TestNpmProxyBehavior/npm_list_—_proxy_skipped_(lists_installed_packages) (0.00s)
    --- PASS: TestNpmProxyBehavior/pnpm_why_—_proxy_skipped_(dependency_reason_lookup) (0.00s)
    --- PASS: TestNpmProxyBehavior/yarn_why_—_proxy_skipped_(dependency_reason_lookup) (0.00s)
    --- PASS: TestNpmProxyBehavior/npm_run_dev_—_proxy_runs_(script_runner) (0.00s)
    --- PASS: TestNpmProxyBehavior/yarn_run_build_—_proxy_runs_(script_runner) (0.00s)
    --- PASS: TestNpmProxyBehavior/bun_run_test_—_proxy_runs_(script_runner) (0.00s)
    --- PASS: TestNpmProxyBehavior/npm_exec_test_—_proxy_runs_(test_is_package_arg,_not_subcommand) (0.00s)
    --- PASS: TestNpmProxyBehavior/npm_update_config_—_proxy_runs_(config_is_package_name,_not_subcommand) (0.00s)
    --- PASS: TestNpmProxyBehavior/npm_publish_--tag_version_—_proxy_runs_(version_is_flag_value,_not_subcommand) (0.00s)
    --- PASS: TestNpmProxyBehavior/unknown_npm_subcommand_—_proxy_runs_(fail_safe) (0.00s)
=== RUN   TestIsFirstNonFlagArgInList
=== RUN   TestIsFirstNonFlagArgInList/exact_match_on_first_arg
=== RUN   TestIsFirstNonFlagArgInList/no_match
=== RUN   TestIsFirstNonFlagArgInList/flags_before_subcommand_are_skipped
=== RUN   TestIsFirstNonFlagArgInList/only_first_non-flag_arg_is_checked
=== RUN   TestIsFirstNonFlagArgInList/empty_args
=== RUN   TestIsFirstNonFlagArgInList/empty_list
=== RUN   TestIsFirstNonFlagArgInList/all_flags_no_subcommand
=== RUN   TestIsFirstNonFlagArgInList/short_flag_before_subcommand
=== RUN   TestIsFirstNonFlagArgInList/package_name_matches_list_entry_but_is_second_arg
=== RUN   TestIsFirstNonFlagArgInList/partial_match_does_not_count
=== RUN   TestIsFirstNonFlagArgInList/case_sensitive
=== RUN   TestIsFirstNonFlagArgInList/npm_run_script_matching_skip_command
=== RUN   TestIsFirstNonFlagArgInList/flag-like_value_after_subcommand_is_irrelevant
=== RUN   TestIsFirstNonFlagArgInList/real_world:_npm_ls
=== RUN   TestIsFirstNonFlagArgInList/real_world:_pip_install_is_not_in_non-download_list
=== RUN   TestIsFirstNonFlagArgInList/real_world:_pip_list
=== RUN   TestIsFirstNonFlagArgInList/flag_with_value_before_subcommand
--- PASS: TestIsFirstNonFlagArgInList (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/exact_match_on_first_arg (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/no_match (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/flags_before_subcommand_are_skipped (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/only_first_non-flag_arg_is_checked (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/empty_args (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/empty_list (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/all_flags_no_subcommand (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/short_flag_before_subcommand (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/package_name_matches_list_entry_but_is_second_arg (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/partial_match_does_not_count (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/case_sensitive (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/npm_run_script_matching_skip_command (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/flag-like_value_after_subcommand_is_irrelevant (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/real_world:_npm_ls (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/real_world:_pip_install_is_not_in_non-download_list (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/real_world:_pip_list (0.00s)
    --- PASS: TestIsFirstNonFlagArgInList/flag_with_value_before_subcommand (0.00s)
=== RUN   TestEnvVarForProxyConfiguresYarn
--- PASS: TestEnvVarForProxyConfiguresYarn (0.00s)
=== RUN   TestEnvVarForProxyNoProxyIPv6
--- PASS: TestEnvVarForProxyNoProxyIPv6 (0.00s)
=== RUN   TestEnvVarForProxyAlwaysEmitsCertVars
--- PASS: TestEnvVarForProxyAlwaysEmitsCertVars (0.00s)
PASS
ok  	github.com/safedep/pmg/packagemanager	0.034s
=== RUN   TestGenerateCA
--- PASS: TestGenerateCA (0.04s)
=== RUN   TestInMemoryCache
--- PASS: TestInMemoryCache (0.00s)
=== RUN   TestNewCertificateManagerWithCA
--- PASS: TestNewCertificateManagerWithCA (0.14s)
=== RUN   TestGenerateCertForHost
--- PASS: TestGenerateCertForHost (0.08s)
=== RUN   TestCertificateCaching
--- PASS: TestCertificateCaching (0.13s)
=== RUN   TestGetTLSConfig
--- PASS: TestGetTLSConfig (0.12s)
=== RUN   TestCertificateExpiry
--- PASS: TestCertificateExpiry (0.11s)
=== RUN   TestCertManagerConfigValidation
--- PASS: TestCertManagerConfigValidation (0.00s)
=== RUN   TestNewCertificateManagerWithNilCA
--- PASS: TestNewCertificateManagerWithNilCA (0.00s)
=== RUN   TestConcurrentCertGeneration
--- PASS: TestConcurrentCertGeneration (0.59s)
=== RUN   TestGenerateCAWithSystemCA
--- PASS: TestGenerateCAWithSystemCA (0.07s)
=== RUN   TestSystemCABundleCandidatesForOS_WindowsIncludesCommonBundlePaths
--- PASS: TestSystemCABundleCandidatesForOS_WindowsIncludesCommonBundlePaths (0.00s)
=== RUN   TestSystemCABundleCandidatesForOS_DarwinIncludesKnownBundlePaths
--- PASS: TestSystemCABundleCandidatesForOS_DarwinIncludesKnownBundlePaths (0.00s)
=== RUN   TestSystemCABundleCandidatesForOS_LinuxIncludesKnownBundlePaths
--- PASS: TestSystemCABundleCandidatesForOS_LinuxIncludesKnownBundlePaths (0.00s)
=== RUN   TestFirstReadablePath
=== RUN   TestFirstReadablePath/returns_first_readable_file_and_skips_empty,_directory,_and_missing
=== RUN   TestFirstReadablePath/returns_empty_when_no_readable_file_exists
--- PASS: TestFirstReadablePath (0.00s)
    --- PASS: TestFirstReadablePath/returns_first_readable_file_and_skips_empty,_directory,_and_missing (0.00s)
    --- PASS: TestFirstReadablePath/returns_empty_when_no_readable_file_exists (0.00s)
=== RUN   TestGenerateCAWithSystemCA_SkipsOversizedSystemBundle
--- PASS: TestGenerateCAWithSystemCA_SkipsOversizedSystemBundle (0.11s)
=== RUN   TestMergeWithSystemCAContainsInput
--- PASS: TestMergeWithSystemCAContainsInput (0.08s)
=== RUN   TestGenerateCAWithSystemCAStillWorks
--- PASS: TestGenerateCAWithSystemCAStillWorks (0.17s)
=== RUN   TestSaveAndLoadCARoundTrip
--- PASS: TestSaveAndLoadCARoundTrip (0.14s)
=== RUN   TestLoadCAMissingIsNotExist
--- PASS: TestLoadCAMissingIsNotExist (0.00s)
=== RUN   TestPersistentConfigIsLongLived
--- PASS: TestPersistentConfigIsLongLived (0.00s)
=== RUN   TestInspectCAAbsent
--- PASS: TestInspectCAAbsent (0.00s)
=== RUN   TestInspectCAPresent
--- PASS: TestInspectCAPresent (0.08s)
=== RUN   TestCAStatusDrift
=== RUN   TestCAStatusDrift/healthy
=== RUN   TestCAStatusDrift/cert_without_key
=== RUN   TestCAStatusDrift/key_without_cert
=== RUN   TestCAStatusDrift/expired
=== RUN   TestCAStatusDrift/expiring_soon_is_not_drift
--- PASS: TestCAStatusDrift (0.00s)
    --- PASS: TestCAStatusDrift/healthy (0.00s)
    --- PASS: TestCAStatusDrift/cert_without_key (0.00s)
    --- PASS: TestCAStatusDrift/key_without_cert (0.00s)
    --- PASS: TestCAStatusDrift/expired (0.00s)
    --- PASS: TestCAStatusDrift/expiring_soon_is_not_drift (0.00s)
=== RUN   TestCAStatusTrusted
--- PASS: TestCAStatusTrusted (0.00s)
PASS
ok  	github.com/safedep/pmg/proxy/certmanager	1.880s
=== RUN   TestNewRequestContext
=== RUN   TestNewRequestContext/full_URL_with_hostname
=== RUN   TestNewRequestContext/full_URL_with_port
=== RUN   TestNewRequestContext/relative_URL_with_Host_header
=== RUN   TestNewRequestContext/relative_URL_with_Host_header_containing_port
=== RUN   TestNewRequestContext/CONNECT_method_with_Host_header
=== RUN   TestNewRequestContext/empty_hostname_fallback
=== RUN   TestNewRequestContext/IPv6_address_in_Host_header
--- PASS: TestNewRequestContext (0.00s)
    --- PASS: TestNewRequestContext/full_URL_with_hostname (0.00s)
    --- PASS: TestNewRequestContext/full_URL_with_port (0.00s)
    --- PASS: TestNewRequestContext/relative_URL_with_Host_header (0.00s)
    --- PASS: TestNewRequestContext/relative_URL_with_Host_header_containing_port (0.00s)
    --- PASS: TestNewRequestContext/CONNECT_method_with_Host_header (0.00s)
    --- PASS: TestNewRequestContext/empty_hostname_fallback (0.00s)
    --- PASS: TestNewRequestContext/IPv6_address_in_Host_header (0.00s)
=== RUN   TestNewRequestContextFromURL
=== RUN   TestNewRequestContextFromURL/full_HTTPS_URL
=== RUN   TestNewRequestContextFromURL/full_HTTP_URL_with_port
=== RUN   TestNewRequestContextFromURL/CONNECT_style_hostname:port
=== RUN   TestNewRequestContextFromURL/hostname_without_port
=== RUN   TestNewRequestContextFromURL/IPv4_address_with_port
=== RUN   TestNewRequestContextFromURL/IPv6_address_with_port
=== RUN   TestNewRequestContextFromURL/URL_with_path_and_query
=== RUN   TestNewRequestContextFromURL/FTP_URL_(keeps_original_scheme)
=== RUN   TestNewRequestContextFromURL/invalid_URL_with_malformed_characters
=== RUN   TestNewRequestContextFromURL/empty_URL_becomes_root_path
--- PASS: TestNewRequestContextFromURL (0.00s)
    --- PASS: TestNewRequestContextFromURL/full_HTTPS_URL (0.00s)
    --- PASS: TestNewRequestContextFromURL/full_HTTP_URL_with_port (0.00s)
    --- PASS: TestNewRequestContextFromURL/CONNECT_style_hostname:port (0.00s)
    --- PASS: TestNewRequestContextFromURL/hostname_without_port (0.00s)
    --- PASS: TestNewRequestContextFromURL/IPv4_address_with_port (0.00s)
    --- PASS: TestNewRequestContextFromURL/IPv6_address_with_port (0.00s)
    --- PASS: TestNewRequestContextFromURL/URL_with_path_and_query (0.00s)
    --- PASS: TestNewRequestContextFromURL/FTP_URL_(keeps_original_scheme) (0.00s)
    --- PASS: TestNewRequestContextFromURL/invalid_URL_with_malformed_characters (0.00s)
    --- PASS: TestNewRequestContextFromURL/empty_URL_becomes_root_path (0.00s)
=== RUN   TestGenerateRequestIDUniqueness
--- PASS: TestGenerateRequestIDUniqueness (0.00s)
=== RUN   TestNewProxyServerSecuresUpstreamTLSConfig
--- PASS: TestNewProxyServerSecuresUpstreamTLSConfig (0.00s)
=== RUN   TestNewProxyServerUpstreamTransportEnablesHTTP2
--- PASS: TestNewProxyServerUpstreamTransportEnablesHTTP2 (0.00s)
=== RUN   TestServerTimeoutSeparateFromRequestTimeout
--- PASS: TestServerTimeoutSeparateFromRequestTimeout (0.05s)
=== RUN   TestServerTimeoutDefaultsWhenZero
--- PASS: TestServerTimeoutDefaultsWhenZero (0.00s)
=== RUN   TestNormalizeRequestURL
=== RUN   TestNormalizeRequestURL/malformed_URL_with_http_embedded_in_https
=== RUN   TestNormalizeRequestURL/malformed_URL_with_http_embedded_for_github_packages
=== RUN   TestNormalizeRequestURL/normal_https_URL_is_unchanged
=== RUN   TestNormalizeRequestURL/normal_http_URL_is_unchanged
=== RUN   TestNormalizeRequestURL/URL_with_scoped_package_encoding
=== RUN   TestNormalizeRequestURL/URL_with_http_in_query_parameter_is_unchanged
=== RUN   TestNormalizeRequestURL/URL_with_https_in_query_parameter_is_unchanged
=== RUN   TestNormalizeRequestURL/URL_with_http_in_path_segment_is_unchanged
=== RUN   TestNormalizeRequestURL/URL_with_http_in_fragment_is_unchanged
=== RUN   TestNormalizeRequestURL/malformed_URL_with_query_string_preserved
--- PASS: TestNormalizeRequestURL (0.00s)
    --- PASS: TestNormalizeRequestURL/malformed_URL_with_http_embedded_in_https (0.00s)
    --- PASS: TestNormalizeRequestURL/malformed_URL_with_http_embedded_for_github_packages (0.00s)
    --- PASS: TestNormalizeRequestURL/normal_https_URL_is_unchanged (0.00s)
    --- PASS: TestNormalizeRequestURL/normal_http_URL_is_unchanged (0.00s)
    --- PASS: TestNormalizeRequestURL/URL_with_scoped_package_encoding (0.00s)
    --- PASS: TestNormalizeRequestURL/URL_with_http_in_query_parameter_is_unchanged (0.00s)
    --- PASS: TestNormalizeRequestURL/URL_with_https_in_query_parameter_is_unchanged (0.00s)
    --- PASS: TestNormalizeRequestURL/URL_with_http_in_path_segment_is_unchanged (0.00s)
    --- PASS: TestNormalizeRequestURL/URL_with_http_in_fragment_is_unchanged (0.00s)
    --- PASS: TestNormalizeRequestURL/malformed_URL_with_query_string_preserved (0.00s)
=== RUN   TestNormalizeRequestURLNilSafety
--- PASS: TestNormalizeRequestURLNilSafety (0.00s)
=== RUN   TestProxyWithLoopbackBypass
=== RUN   TestProxyWithLoopbackBypass/localhost_bypassed
=== RUN   TestProxyWithLoopbackBypass/127.0.0.1_bypassed
=== RUN   TestProxyWithLoopbackBypass/ipv6_loopback_bypassed
=== RUN   TestProxyWithLoopbackBypass/registry_not_bypassed
=== RUN   TestProxyWithLoopbackBypass/external_host_not_bypassed
--- PASS: TestProxyWithLoopbackBypass (0.00s)
    --- PASS: TestProxyWithLoopbackBypass/localhost_bypassed (0.00s)
    --- PASS: TestProxyWithLoopbackBypass/127.0.0.1_bypassed (0.00s)
    --- PASS: TestProxyWithLoopbackBypass/ipv6_loopback_bypassed (0.00s)
    --- PASS: TestProxyWithLoopbackBypass/registry_not_bypassed (0.00s)
    --- PASS: TestProxyWithLoopbackBypass/external_host_not_bypassed (0.00s)
=== RUN   TestNewProxyServerRejectsUntrustedUpstreamCertByDefault
2026/10/28 20:23:18 http: TLS handshake error from 127.0.0.1:48964: remote error: tls: bad certificate
--- PASS: TestNewProxyServerRejectsUntrustedUpstreamCertByDefault (0.05s)
=== RUN   TestResponseProtoNormalisedToHTTP11
--- PASS: TestResponseProtoNormalisedToHTTP11 (0.00s)
=== RUN   TestLoadHTTP2UpstreamConcurrent
    scale_load_test.go:101: total=3200 ok=3200 fail=0 short=0 elapsed=1.144372863s upstreamConns=16
--- PASS: TestLoadHTTP2UpstreamConcurrent (1.20s)
=== RUN   TestTunnelSurvivesTransientUpstreamError
    scale_teardown_test.go:124: total CONNECT tunnels opened: 1 (ideal: 1)
--- PASS: TestTunnelSurvivesTransientUpstreamError (0.14s)
=== RUN   TestActiveTransferSurvivesServerTimeout
--- PASS: TestActiveTransferSurvivesServerTimeout (2.25s)
=== RUN   TestLongLivedConnectionSurvivesServerTimeout
--- PASS: TestLongLivedConnectionSurvivesServerTimeout (1.60s)
=== RUN   TestConcurrentDownloads
--- PASS: TestConcurrentDownloads (0.43s)
PASS
ok  	github.com/safedep/pmg/proxy	5.743s
=== RUN   TestAuditLoggerInterceptor_Behavior
--- PASS: TestAuditLoggerInterceptor_Behavior (0.00s)
=== RUN   TestAuditLoggerInterceptor_KnownRegistryHost
--- PASS: TestAuditLoggerInterceptor_KnownRegistryHost (0.00s)
=== RUN   TestAuditLoggerInterceptor_UnknownHost
--- PASS: TestAuditLoggerInterceptor_UnknownHost (0.00s)
=== RUN   TestAuditLoggerInterceptorCustomRegistryOrigins
--- PASS: TestAuditLoggerInterceptorCustomRegistryOrigins (0.00s)
=== RUN   TestFastAllow_TrustedReturnsAllow
--- PASS: TestFastAllow_TrustedReturnsAllow (0.00s)
=== RUN   TestFastAllow_UntrustedReturnsFalse
--- PASS: TestFastAllow_UntrustedReturnsFalse (0.00s)
=== RUN   TestFastAllow_InsecureReturnsAllow
--- PASS: TestFastAllow_InsecureReturnsAllow (0.00s)
=== RUN   TestBaseRegistryInterceptor_HandleAnalysisResult
=== RUN   TestBaseRegistryInterceptor_HandleAnalysisResult/ActionBlock_-_malicious_package
=== RUN   TestBaseRegistryInterceptor_HandleAnalysisResult/ActionConfirm_-_user_confirms_installation
=== RUN   TestBaseRegistryInterceptor_HandleAnalysisResult/ActionConfirm_-_user_declines_installation
=== RUN   TestBaseRegistryInterceptor_HandleAnalysisResult/ActionAllow_-_safe_package
=== RUN   TestBaseRegistryInterceptor_HandleAnalysisResult/ActionUnknown_-_default_to_allow
=== RUN   TestBaseRegistryInterceptor_HandleAnalysisResult/ActionBlock_-_pypi_ecosystem
--- PASS: TestBaseRegistryInterceptor_HandleAnalysisResult (0.00s)
    --- PASS: TestBaseRegistryInterceptor_HandleAnalysisResult/ActionBlock_-_malicious_package (0.00s)
    --- PASS: TestBaseRegistryInterceptor_HandleAnalysisResult/ActionConfirm_-_user_confirms_installation (0.00s)
    --- PASS: TestBaseRegistryInterceptor_HandleAnalysisResult/ActionConfirm_-_user_declines_installation (0.00s)
    --- PASS: TestBaseRegistryInterceptor_HandleAnalysisResult/ActionAllow_-_safe_package (0.00s)
    --- PASS: TestBaseRegistryInterceptor_HandleAnalysisResult/ActionUnknown_-_default_to_allow (0.00s)
    --- PASS: TestBaseRegistryInterceptor_HandleAnalysisResult/ActionBlock_-_pypi_ecosystem (0.00s)
=== RUN   TestNewInMemoryAnalysisCache
--- PASS: TestNewInMemoryAnalysisCache (0.00s)
=== RUN   TestInMemoryAnalysisCache_SetAndGet
=== RUN   TestInMemoryAnalysisCache_SetAndGet/npm_package
=== RUN   TestInMemoryAnalysisCache_SetAndGet/pypi_package
=== RUN   TestInMemoryAnalysisCache_SetAndGet/package_with_special_characters
=== RUN   TestInMemoryAnalysisCache_SetAndGet/package_with_empty_version
--- PASS: TestInMemoryAnalysisCache_SetAndGet (0.00s)
    --- PASS: TestInMemoryAnalysisCache_SetAndGet/npm_package (0.00s)
    --- PASS: TestInMemoryAnalysisCache_SetAndGet/pypi_package (0.00s)
    --- PASS: TestInMemoryAnalysisCache_SetAndGet/package_with_special_characters (0.00s)
    --- PASS: TestInMemoryAnalysisCache_SetAndGet/package_with_empty_version (0.00s)
=== RUN   TestInMemoryAnalysisCache_GetNonExistent
--- PASS: TestInMemoryAnalysisCache_GetNonExistent (0.00s)
=== RUN   TestInMemoryAnalysisCache_Has
=== RUN   TestInMemoryAnalysisCache_Has/existing_entry
=== RUN   TestInMemoryAnalysisCache_Has/non-existing_entry
=== RUN   TestInMemoryAnalysisCache_Has/different_version
--- PASS: TestInMemoryAnalysisCache_Has (0.00s)
    --- PASS: TestInMemoryAnalysisCache_Has/existing_entry (0.00s)
    --- PASS: TestInMemoryAnalysisCache_Has/non-existing_entry (0.00s)
    --- PASS: TestInMemoryAnalysisCache_Has/different_version (0.00s)
=== RUN   TestInMemoryAnalysisCache_Delete
=== RUN   TestInMemoryAnalysisCache_Delete/delete_existing_entry
=== RUN   TestInMemoryAnalysisCache_Delete/delete_non-existing_entry
=== RUN   TestInMemoryAnalysisCache_Delete/delete_from_empty_cache
--- PASS: TestInMemoryAnalysisCache_Delete (0.00s)
    --- PASS: TestInMemoryAnalysisCache_Delete/delete_existing_entry (0.00s)
    --- PASS: TestInMemoryAnalysisCache_Delete/delete_non-existing_entry (0.00s)
    --- PASS: TestInMemoryAnalysisCache_Delete/delete_from_empty_cache (0.00s)
=== RUN   TestInMemoryAnalysisCache_Clear
--- PASS: TestInMemoryAnalysisCache_Clear (0.00s)
=== RUN   TestInMemoryAnalysisCache_Size
=== RUN   TestInMemoryAnalysisCache_Size/empty_cache
=== RUN   TestInMemoryAnalysisCache_Size/single_entry
=== RUN   TestInMemoryAnalysisCache_Size/multiple_entries
=== RUN   TestInMemoryAnalysisCache_Size/overwrite_same_entry
--- PASS: TestInMemoryAnalysisCache_Size (0.00s)
    --- PASS: TestInMemoryAnalysisCache_Size/empty_cache (0.00s)
    --- PASS: TestInMemoryAnalysisCache_Size/single_entry (0.00s)
    --- PASS: TestInMemoryAnalysisCache_Size/multiple_entries (0.00s)
    --- PASS: TestInMemoryAnalysisCache_Size/overwrite_same_entry (0.00s)
=== RUN   TestInMemoryAnalysisCache_CacheKeyUniqueness
--- PASS: TestInMemoryAnalysisCache_CacheKeyUniqueness (0.00s)
=== RUN   TestInMemoryAnalysisCache_Concurrent
--- PASS: TestInMemoryAnalysisCache_Concurrent (0.00s)
=== RUN   TestInMemoryAnalysisCache_UpdateExistingEntry
--- PASS: TestInMemoryAnalysisCache_UpdateExistingEntry (0.00s)
=== RUN   TestCargoCooldownHandleIndexRequest
=== RUN   TestCargoCooldownHandleIndexRequest/strips_in-window_versions_and_cache_validators
=== RUN   TestCargoCooldownHandleIndexRequest/keeps_body_and_validators_when_nothing_is_in_window
=== RUN   TestCargoCooldownHandleIndexRequest/lines_without_pubtime_survive
=== RUN   TestCargoCooldownHandleIndexRequest/records_publish_times_for_the_download_check
=== RUN   TestCargoCooldownHandleIndexRequest/records_a_cooldown_stat_when_stripping
=== RUN   TestCargoCooldownHandleIndexRequest/pubtime-less_survivors_are_not_reported_as_a_definite_block
=== RUN   TestCargoCooldownHandleIndexRequest/non-200_response_passes_through
--- PASS: TestCargoCooldownHandleIndexRequest (0.00s)
    --- PASS: TestCargoCooldownHandleIndexRequest/strips_in-window_versions_and_cache_validators (0.00s)
    --- PASS: TestCargoCooldownHandleIndexRequest/keeps_body_and_validators_when_nothing_is_in_window (0.00s)
    --- PASS: TestCargoCooldownHandleIndexRequest/lines_without_pubtime_survive (0.00s)
    --- PASS: TestCargoCooldownHandleIndexRequest/records_publish_times_for_the_download_check (0.00s)
    --- PASS: TestCargoCooldownHandleIndexRequest/records_a_cooldown_stat_when_stripping (0.00s)
    --- PASS: TestCargoCooldownHandleIndexRequest/pubtime-less_survivors_are_not_reported_as_a_definite_block (0.00s)
    --- PASS: TestCargoCooldownHandleIndexRequest/non-200_response_passes_through (0.00s)
=== RUN   TestCargoCooldownCheckCrateDownloadSideFetch
=== RUN   TestCargoCooldownCheckCrateDownloadSideFetch/blocks_using_out-of-band_publish_time_on_cache_miss
=== RUN   TestCargoCooldownCheckCrateDownloadSideFetch/allows_an_out-of-window_version
=== RUN   TestCargoCooldownCheckCrateDownloadSideFetch/fails_open_when_the_out-of-band_fetch_fails
--- PASS: TestCargoCooldownCheckCrateDownloadSideFetch (0.01s)
    --- PASS: TestCargoCooldownCheckCrateDownloadSideFetch/blocks_using_out-of-band_publish_time_on_cache_miss (0.00s)
    --- PASS: TestCargoCooldownCheckCrateDownloadSideFetch/allows_an_out-of-window_version (0.00s)
    --- PASS: TestCargoCooldownCheckCrateDownloadSideFetch/fails_open_when_the_out-of-band_fetch_fails (0.00s)
=== RUN   TestCargoRegistryInterceptorHostMatching
--- PASS: TestCargoRegistryInterceptorHostMatching (0.00s)
=== RUN   TestCargoRegistryInterceptorAllowsNonPackageRequests
=== RUN   TestCargoRegistryInterceptorAllowsNonPackageRequests/index_config.json
=== RUN   TestCargoRegistryInterceptorAllowsNonPackageRequests/unparseable_index_path
=== RUN   TestCargoRegistryInterceptorAllowsNonPackageRequests/unparseable_download_path
--- PASS: TestCargoRegistryInterceptorAllowsNonPackageRequests (0.00s)
    --- PASS: TestCargoRegistryInterceptorAllowsNonPackageRequests/index_config.json (0.00s)
    --- PASS: TestCargoRegistryInterceptorAllowsNonPackageRequests/unparseable_index_path (0.00s)
    --- PASS: TestCargoRegistryInterceptorAllowsNonPackageRequests/unparseable_download_path (0.00s)
=== RUN   TestCargoRegistryInterceptorName
--- PASS: TestCargoRegistryInterceptorName (0.00s)
=== RUN   TestCargoIndexParserParseURL
=== RUN   TestCargoIndexParserParseURL//config.json
=== RUN   TestCargoIndexParserParseURL//1/a
=== RUN   TestCargoIndexParserParseURL//2/ab
=== RUN   TestCargoIndexParserParseURL//3/s/syn
=== RUN   TestCargoIndexParserParseURL//se/rd/serde
=== RUN   TestCargoIndexParserParseURL//to/ki/tokio
=== RUN   TestCargoIndexParserParseURL//in/fl/inflector
=== RUN   TestCargoIndexParserParseURL//
=== RUN   TestCargoIndexParserParseURL//serde
=== RUN   TestCargoIndexParserParseURL//xx/yy/serde
=== RUN   TestCargoIndexParserParseURL//2/abc
=== RUN   TestCargoIndexParserParseURL//se/rd/serde/extra
--- PASS: TestCargoIndexParserParseURL (0.00s)
    --- PASS: TestCargoIndexParserParseURL//config.json (0.00s)
    --- PASS: TestCargoIndexParserParseURL//1/a (0.00s)
    --- PASS: TestCargoIndexParserParseURL//2/ab (0.00s)
    --- PASS: TestCargoIndexParserParseURL//3/s/syn (0.00s)
    --- PASS: TestCargoIndexParserParseURL//se/rd/serde (0.00s)
    --- PASS: TestCargoIndexParserParseURL//to/ki/tokio (0.00s)
    --- PASS: TestCargoIndexParserParseURL//in/fl/inflector (0.00s)
    --- PASS: TestCargoIndexParserParseURL// (0.00s)
    --- PASS: TestCargoIndexParserParseURL//serde (0.00s)
    --- PASS: TestCargoIndexParserParseURL//xx/yy/serde (0.00s)
    --- PASS: TestCargoIndexParserParseURL//2/abc (0.00s)
    --- PASS: TestCargoIndexParserParseURL//se/rd/serde/extra (0.00s)
=== RUN   TestCargoDownloadParserParseURL
=== RUN   TestCargoDownloadParserParseURL//crates/serde/1.0.219/download
=== RUN   TestCargoDownloadParserParseURL//crates/serde/serde-1.0.219.crate
=== RUN   TestCargoDownloadParserParseURL//crates/Inflector/0.11.4/download
=== RUN   TestCargoDownloadParserParseURL//crates/Inflector/Inflector-0.11.4.crate
=== RUN   TestCargoDownloadParserParseURL//crates/my-crate/my-crate-0.1.0-alpha.1.crate
=== RUN   TestCargoDownloadParserParseURL//crates/serde
=== RUN   TestCargoDownloadParserParseURL//crates/serde/1.0.219
=== RUN   TestCargoDownloadParserParseURL//crates/serde/other-1.0.219.crate
=== RUN   TestCargoDownloadParserParseURL//crates//1.0.219/download
=== RUN   TestCargoDownloadParserParseURL//other/serde/1.0.219/download
--- PASS: TestCargoDownloadParserParseURL (0.00s)
    --- PASS: TestCargoDownloadParserParseURL//crates/serde/1.0.219/download (0.00s)
    --- PASS: TestCargoDownloadParserParseURL//crates/serde/serde-1.0.219.crate (0.00s)
    --- PASS: TestCargoDownloadParserParseURL//crates/Inflector/0.11.4/download (0.00s)
    --- PASS: TestCargoDownloadParserParseURL//crates/Inflector/Inflector-0.11.4.crate (0.00s)
    --- PASS: TestCargoDownloadParserParseURL//crates/my-crate/my-crate-0.1.0-alpha.1.crate (0.00s)
    --- PASS: TestCargoDownloadParserParseURL//crates/serde (0.00s)
    --- PASS: TestCargoDownloadParserParseURL//crates/serde/1.0.219 (0.00s)
    --- PASS: TestCargoDownloadParserParseURL//crates/serde/other-1.0.219.crate (0.00s)
    --- PASS: TestCargoDownloadParserParseURL//crates//1.0.219/download (0.00s)
    --- PASS: TestCargoDownloadParserParseURL//other/serde/1.0.219/download (0.00s)
=== RUN   TestCargoSparseIndexPath
--- PASS: TestCargoSparseIndexPath (0.00s)
=== RUN   TestCircuitBreaker_TripsAfterConsecutiveFailures
--- PASS: TestCircuitBreaker_TripsAfterConsecutiveFailures (0.00s)
=== RUN   TestCircuitBreaker_SuccessResetsFailureCount
--- PASS: TestCircuitBreaker_SuccessResetsFailureCount (0.00s)
=== RUN   TestCircuitBreaker_RecoveryAfterCooldown
--- PASS: TestCircuitBreaker_RecoveryAfterCooldown (1.51s)
=== RUN   TestCircuitBreaker_CacheBypassesBreaker
--- PASS: TestCircuitBreaker_CacheBypassesBreaker (0.00s)
=== RUN   TestCircuitBreaker_NotFoundDoesNotCountAsFailure
=== RUN   TestCircuitBreaker_NotFoundDoesNotCountAsFailure/single_wrapped_gRPC_error_(analyzer_layer)
=== RUN   TestCircuitBreaker_NotFoundDoesNotCountAsFailure/double_wrapped_gRPC_error_(interceptor_+_analyzer_layers)
--- PASS: TestCircuitBreaker_NotFoundDoesNotCountAsFailure (0.00s)
    --- PASS: TestCircuitBreaker_NotFoundDoesNotCountAsFailure/single_wrapped_gRPC_error_(analyzer_layer) (0.00s)
    --- PASS: TestCircuitBreaker_NotFoundDoesNotCountAsFailure/double_wrapped_gRPC_error_(interceptor_+_analyzer_layers) (0.00s)
=== RUN   TestCircuitBreaker_NotFoundFollowedByRealFailures
--- PASS: TestCircuitBreaker_NotFoundFollowedByRealFailures (0.00s)
=== RUN   TestHandleConfirmationRequests
=== RUN   TestHandleConfirmationRequests/user_confirms_installation
=== RUN   TestHandleConfirmationRequests/user_denies_installation
=== RUN   TestHandleConfirmationRequests/confirmation_error_returns_false
=== RUN   TestHandleConfirmationRequests/before_interaction_hook_error_is_non-fatal
=== RUN   TestHandleConfirmationRequests/after_interaction_hook_error_is_non-fatal
=== RUN   TestHandleConfirmationRequests/nil_hooks_does_not_panic
--- PASS: TestHandleConfirmationRequests (0.00s)
    --- PASS: TestHandleConfirmationRequests/user_confirms_installation (0.00s)
    --- PASS: TestHandleConfirmationRequests/user_denies_installation (0.00s)
    --- PASS: TestHandleConfirmationRequests/confirmation_error_returns_false (0.00s)
    --- PASS: TestHandleConfirmationRequests/before_interaction_hook_error_is_non-fatal (0.00s)
    --- PASS: TestHandleConfirmationRequests/after_interaction_hook_error_is_non-fatal (0.00s)
    --- PASS: TestHandleConfirmationRequests/nil_hooks_does_not_panic (0.00s)
=== RUN   TestHandleConfirmationRequests_MultipleSequential
--- PASS: TestHandleConfirmationRequests_MultipleSequential (0.00s)
=== RUN   TestNewConfirmationRequest
--- PASS: TestNewConfirmationRequest (0.00s)
=== RUN   TestCooldownExemptVersions
--- PASS: TestCooldownExemptVersions (0.00s)
=== RUN   TestCooldownExemptVersions_NoActiveWindow
--- PASS: TestCooldownExemptVersions_NoActiveWindow (0.00s)
=== RUN   TestCooldownExemptVersions_SkipAll
--- PASS: TestCooldownExemptVersions_SkipAll (0.00s)
=== RUN   TestCooldownIsWithinWindow
=== RUN   TestCooldownIsWithinWindow/published_today_with_30_day_cooldown
=== RUN   TestCooldownIsWithinWindow/published_exactly_at_cooldown_boundary
=== RUN   TestCooldownIsWithinWindow/published_one_day_before_cooldown_expires
=== RUN   TestCooldownIsWithinWindow/published_well_beyond_cooldown
=== RUN   TestCooldownIsWithinWindow/zero_cooldown_days
=== RUN   TestCooldownIsWithinWindow/future_publish_date_clamped_to_zero_days
=== RUN   TestCooldownIsWithinWindow/one_day_cooldown_with_publish_today
=== RUN   TestCooldownIsWithinWindow/one_day_cooldown_with_publish_yesterday
=== RUN   TestCooldownIsWithinWindow/max_int_cooldown_days_does_not_overflow
--- PASS: TestCooldownIsWithinWindow (0.00s)
    --- PASS: TestCooldownIsWithinWindow/published_today_with_30_day_cooldown (0.00s)
    --- PASS: TestCooldownIsWithinWindow/published_exactly_at_cooldown_boundary (0.00s)
    --- PASS: TestCooldownIsWithinWindow/published_one_day_before_cooldown_expires (0.00s)
    --- PASS: TestCooldownIsWithinWindow/published_well_beyond_cooldown (0.00s)
    --- PASS: TestCooldownIsWithinWindow/zero_cooldown_days (0.00s)
    --- PASS: TestCooldownIsWithinWindow/future_publish_date_clamped_to_zero_days (0.00s)
    --- PASS: TestCooldownIsWithinWindow/one_day_cooldown_with_publish_today (0.00s)
    --- PASS: TestCooldownIsWithinWindow/one_day_cooldown_with_publish_yesterday (0.00s)
    --- PASS: TestCooldownIsWithinWindow/max_int_cooldown_days_does_not_overflow (0.00s)
=== RUN   TestCooldownOldestVersion
=== RUN   TestCooldownOldestVersion/returns_version_with_earliest_publish_date
=== RUN   TestCooldownOldestVersion/single_version
=== RUN   TestCooldownOldestVersion/empty_map_returns_empty_string_and_zero_time
--- PASS: TestCooldownOldestVersion (0.00s)
    --- PASS: TestCooldownOldestVersion/returns_version_with_earliest_publish_date (0.00s)
    --- PASS: TestCooldownOldestVersion/single_version (0.00s)
    --- PASS: TestCooldownOldestVersion/empty_map_returns_empty_string_and_zero_time (0.00s)
=== RUN   TestCooldownHighestStableVersion
=== RUN   TestCooldownHighestStableVersion/highest_stable_by_semver,_not_lexical
=== RUN   TestCooldownHighestStableVersion/excludes_prerelease_and_platform_builds
=== RUN   TestCooldownHighestStableVersion/no_stable_version_returns_empty
=== RUN   TestCooldownHighestStableVersion/unparseable_versions_skipped
=== RUN   TestCooldownHighestStableVersion/single_stable
=== RUN   TestCooldownHighestStableVersion/empty_input
=== RUN   TestCooldownHighestStableVersion/upper_bound_excludes_higher_major_from_another_channel
=== RUN   TestCooldownHighestStableVersion/upper_bound_allows_versions_at_or_below_it
=== RUN   TestCooldownHighestStableVersion/unparseable_upper_bound_applies_no_bound
=== RUN   TestCooldownHighestStableVersion/prerelease_upper_bound_does_not_exclude_its_stable_counterpart
--- PASS: TestCooldownHighestStableVersion (0.00s)
    --- PASS: TestCooldownHighestStableVersion/highest_stable_by_semver,_not_lexical (0.00s)
    --- PASS: TestCooldownHighestStableVersion/excludes_prerelease_and_platform_builds (0.00s)
    --- PASS: TestCooldownHighestStableVersion/no_stable_version_returns_empty (0.00s)
    --- PASS: TestCooldownHighestStableVersion/unparseable_versions_skipped (0.00s)
    --- PASS: TestCooldownHighestStableVersion/single_stable (0.00s)
    --- PASS: TestCooldownHighestStableVersion/empty_input (0.00s)
    --- PASS: TestCooldownHighestStableVersion/upper_bound_excludes_higher_major_from_another_channel (0.00s)
    --- PASS: TestCooldownHighestStableVersion/upper_bound_allows_versions_at_or_below_it (0.00s)
    --- PASS: TestCooldownHighestStableVersion/unparseable_upper_bound_applies_no_bound (0.00s)
    --- PASS: TestCooldownHighestStableVersion/prerelease_upper_bound_does_not_exclude_its_stable_counterpart (0.00s)
=== RUN   TestRecordCooldownStats
=== RUN   TestRecordCooldownStats/all_versions_stripped_records_oldest_as_block
=== RUN   TestRecordCooldownStats/stripped_pinned_version_records_a_block
=== RUN   TestRecordCooldownStats/surviving_pinned_version_records_others_as_withheld
=== RUN   TestRecordCooldownStats/no_pin_with_eligible_versions_records_withheld_only
=== RUN   TestRecordCooldownStats/nothing_stripped_records_nothing
--- PASS: TestRecordCooldownStats (0.00s)
    --- PASS: TestRecordCooldownStats/all_versions_stripped_records_oldest_as_block (0.00s)
    --- PASS: TestRecordCooldownStats/stripped_pinned_version_records_a_block (0.00s)
    --- PASS: TestRecordCooldownStats/surviving_pinned_version_records_others_as_withheld (0.00s)
    --- PASS: TestRecordCooldownStats/no_pin_with_eligible_versions_records_withheld_only (0.00s)
    --- PASS: TestRecordCooldownStats/nothing_stripped_records_nothing (0.00s)
=== RUN   TestRecordCooldownStats_NilCollector
--- PASS: TestRecordCooldownStats_NilCollector (0.00s)
=== RUN   TestRecordCooldownWithheld_DeduplicatesAcrossFetches
--- PASS: TestRecordCooldownWithheld_DeduplicatesAcrossFetches (0.00s)
=== RUN   TestInterceptorFactoryCustomRegistries
=== RUN   TestInterceptorFactoryCustomRegistries/npm_exact_host_and_matching_path
=== RUN   TestInterceptorFactoryCustomRegistries/npm_exact_host_but_nonmatching_path
=== RUN   TestInterceptorFactoryCustomRegistries/npm_custom_subdomain
=== RUN   TestInterceptorFactoryCustomRegistries/npm_endpoint_excluded_from_pypi
=== RUN   TestInterceptorFactoryCustomRegistries/pypi_exact_host_and_matching_path
=== RUN   TestInterceptorFactoryCustomRegistries/pypi_endpoint_excluded_from_npm
--- PASS: TestInterceptorFactoryCustomRegistries (0.00s)
    --- PASS: TestInterceptorFactoryCustomRegistries/npm_exact_host_and_matching_path (0.00s)
    --- PASS: TestInterceptorFactoryCustomRegistries/npm_exact_host_but_nonmatching_path (0.00s)
    --- PASS: TestInterceptorFactoryCustomRegistries/npm_custom_subdomain (0.00s)
    --- PASS: TestInterceptorFactoryCustomRegistries/npm_endpoint_excluded_from_pypi (0.00s)
    --- PASS: TestInterceptorFactoryCustomRegistries/pypi_exact_host_and_matching_path (0.00s)
    --- PASS: TestInterceptorFactoryCustomRegistries/pypi_endpoint_excluded_from_npm (0.00s)
=== RUN   TestInterceptorFactoryCreatesRegistryAndAuditInterceptors
--- PASS: TestInterceptorFactoryCreatesRegistryAndAuditInterceptors (0.00s)
=== RUN   TestInterceptorFactoryWarnsOncePerPlainHTTPEndpoint
--- PASS: TestInterceptorFactoryWarnsOncePerPlainHTTPEndpoint (0.00s)
=== RUN   TestCustomRegistryMatchesRelativeMITMURLWithNonDefaultPort
--- PASS: TestCustomRegistryMatchesRelativeMITMURLWithNonDefaultPort (0.00s)
=== RUN   TestInterceptorFactoryRejectsMalformedRegistryWithoutLoggingRawURL
--- PASS: TestInterceptorFactoryRejectsMalformedRegistryWithoutLoggingRawURL (0.00s)
=== RUN   TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns
=== RUN   TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/analyzed_npm_host
=== RUN   TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/analyzed_pypi_host
=== RUN   TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/analyzed_pypi_files_host
=== RUN   TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/subdomain_of_a_built-in_host
=== RUN   TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/built-in_host_with_trailing_DNS_dot
=== RUN   TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/recognized_but_not_analyzed_host_is_still_covered
=== RUN   TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/npm_custom_endpoint_on_built-in_pypi_host
=== RUN   TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/pypi_custom_endpoint_on_built-in_npm_host
--- PASS: TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns (0.00s)
    --- PASS: TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/analyzed_npm_host (0.00s)
    --- PASS: TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/analyzed_pypi_host (0.00s)
    --- PASS: TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/analyzed_pypi_files_host (0.00s)
    --- PASS: TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/subdomain_of_a_built-in_host (0.00s)
    --- PASS: TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/built-in_host_with_trailing_DNS_dot (0.00s)
    --- PASS: TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/recognized_but_not_analyzed_host_is_still_covered (0.00s)
    --- PASS: TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/npm_custom_endpoint_on_built-in_pypi_host (0.00s)
    --- PASS: TestInterceptorFactoryRejectsEndpointsCoveredByBuiltIns/pypi_custom_endpoint_on_built-in_npm_host (0.00s)
=== RUN   TestGoCooldownCheckZipDownloadSideFetch
=== RUN   TestGoCooldownCheckZipDownloadSideFetch/blocks_using_out-of-band_publish_time_on_cache_miss
=== RUN   TestGoCooldownCheckZipDownloadSideFetch/fails_open_when_the_out-of-band_fetch_fails
=== RUN   TestGoCooldownCheckZipDownloadSideFetch/fails_open_without_a_base_URL
--- PASS: TestGoCooldownCheckZipDownloadSideFetch (0.00s)
    --- PASS: TestGoCooldownCheckZipDownloadSideFetch/blocks_using_out-of-band_publish_time_on_cache_miss (0.00s)
    --- PASS: TestGoCooldownCheckZipDownloadSideFetch/fails_open_when_the_out-of-band_fetch_fails (0.00s)
    --- PASS: TestGoCooldownCheckZipDownloadSideFetch/fails_open_without_a_base_URL (0.00s)
=== RUN   TestGoRegistryInterceptorHostMatching
--- PASS: TestGoRegistryInterceptorHostMatching (0.00s)
=== RUN   TestGoRegistryInterceptorNoHosts
--- PASS: TestGoRegistryInterceptorNoHosts (0.00s)
=== RUN   TestGoProxyParserParseURL
=== RUN   TestGoProxyParserParseURL/zip_download
=== RUN   TestGoProxyParserParseURL/info_metadata
=== RUN   TestGoProxyParserParseURL/mod_metadata
=== RUN   TestGoProxyParserParseURL/version_list
=== RUN   TestGoProxyParserParseURL/latest_metadata
=== RUN   TestGoProxyParserParseURL/case-escaped_module_path_and_version_are_decoded
=== RUN   TestGoProxyParserParseURL/pseudo-version
=== RUN   TestGoProxyParserParseURL/incompatible_version
=== RUN   TestGoProxyParserParseURL/proxied_checksum_database_traffic
=== RUN   TestGoProxyParserParseURL/sumdb_capability_check
=== RUN   TestGoProxyParserParseURL/missing_marker
=== RUN   TestGoProxyParserParseURL/unknown_suffix
=== RUN   TestGoProxyParserParseURL/empty_path
=== RUN   TestGoProxyParserParseURL/version_without_suffix
--- PASS: TestGoProxyParserParseURL (0.00s)
    --- PASS: TestGoProxyParserParseURL/zip_download (0.00s)
    --- PASS: TestGoProxyParserParseURL/info_metadata (0.00s)
    --- PASS: TestGoProxyParserParseURL/mod_metadata (0.00s)
    --- PASS: TestGoProxyParserParseURL/version_list (0.00s)
    --- PASS: TestGoProxyParserParseURL/latest_metadata (0.00s)
    --- PASS: TestGoProxyParserParseURL/case-escaped_module_path_and_version_are_decoded (0.00s)
    --- PASS: TestGoProxyParserParseURL/pseudo-version (0.00s)
    --- PASS: TestGoProxyParserParseURL/incompatible_version (0.00s)
    --- PASS: TestGoProxyParserParseURL/proxied_checksum_database_traffic (0.00s)
    --- PASS: TestGoProxyParserParseURL/sumdb_capability_check (0.00s)
    --- PASS: TestGoProxyParserParseURL/missing_marker (0.00s)
    --- PASS: TestGoProxyParserParseURL/unknown_suffix (0.00s)
    --- PASS: TestGoProxyParserParseURL/empty_path (0.00s)
    --- PASS: TestGoProxyParserParseURL/version_without_suffix (0.00s)
=== RUN   TestAnalyzePackageDeduplicatesConcurrentCalls
--- PASS: TestAnalyzePackageDeduplicatesConcurrentCalls (0.10s)
=== RUN   TestParseNpmMetadataTime
=== RUN   TestParseNpmMetadataTime/valid_metadata_with_3_versions
=== RUN   TestParseNpmMetadataTime/metadata_without_time_field
=== RUN   TestParseNpmMetadataTime/only_skip_keys
=== RUN   TestParseNpmMetadataTime/invalid_JSON
=== RUN   TestParseNpmMetadataTime/unparseable_dates_skipped
=== RUN   TestParseNpmMetadataTime/RFC3339_without_millis
=== RUN   TestParseNpmMetadataTime/millis_precision
=== RUN   TestParseNpmMetadataTime/empty_body
--- PASS: TestParseNpmMetadataTime (0.00s)
    --- PASS: TestParseNpmMetadataTime/valid_metadata_with_3_versions (0.00s)
    --- PASS: TestParseNpmMetadataTime/metadata_without_time_field (0.00s)
    --- PASS: TestParseNpmMetadataTime/only_skip_keys (0.00s)
    --- PASS: TestParseNpmMetadataTime/invalid_JSON (0.00s)
    --- PASS: TestParseNpmMetadataTime/unparseable_dates_skipped (0.00s)
    --- PASS: TestParseNpmMetadataTime/RFC3339_without_millis (0.00s)
    --- PASS: TestParseNpmMetadataTime/millis_precision (0.00s)
    --- PASS: TestParseNpmMetadataTime/empty_body (0.00s)
=== RUN   TestParseNpmMetadataTime_CorrectDates
--- PASS: TestParseNpmMetadataTime_CorrectDates (0.00s)
=== RUN   TestStripCooldownVersions_MixedVersions
--- PASS: TestStripCooldownVersions_MixedVersions (0.00s)
=== RUN   TestStripCooldownVersions_AllVersionsTooNew
--- PASS: TestStripCooldownVersions_AllVersionsTooNew (0.00s)
=== RUN   TestStripCooldownVersions_NoVersionsTooNew
--- PASS: TestStripCooldownVersions_NoVersionsTooNew (0.00s)
=== RUN   TestStripCooldownVersions_SingleVersionInCooldown
--- PASS: TestStripCooldownVersions_SingleVersionInCooldown (0.00s)
=== RUN   TestStripCooldownVersions_MalformedJSON
--- PASS: TestStripCooldownVersions_MalformedJSON (0.00s)
=== RUN   TestStripCooldownVersions_LatestRepairedToStableNotPlatform
--- PASS: TestStripCooldownVersions_LatestRepairedToStableNotPlatform (0.00s)
=== RUN   TestStripCooldownVersions_NonLatestTagRemovedWhenStripped
--- PASS: TestStripCooldownVersions_NonLatestTagRemovedWhenStripped (0.00s)
=== RUN   TestStripCooldownVersions_LatestRepairSkipsVersionsMissingFromPackument
--- PASS: TestStripCooldownVersions_LatestRepairSkipsVersionsMissingFromPackument (0.00s)
=== RUN   TestStripCooldownVersions_LatestRepairStaysWithinBlessedLineage
--- PASS: TestStripCooldownVersions_LatestRepairStaysWithinBlessedLineage (0.00s)
=== RUN   TestNpmCooldown_HandleMetadataRequest_OverridesHeaders
--- PASS: TestNpmCooldown_HandleMetadataRequest_OverridesHeaders (0.00s)
=== RUN   TestNpmCooldown_HandleMetadataRequest_StripsRecentVersions
--- PASS: TestNpmCooldown_HandleMetadataRequest_StripsRecentVersions (0.00s)
=== RUN   TestNpmCooldown_HandleMetadataRequest_NoVersionsInCooldown
--- PASS: TestNpmCooldown_HandleMetadataRequest_NoVersionsInCooldown (0.00s)
=== RUN   TestNpmCooldown_HandleMetadataRequest_AllVersionsInCooldown_RecordsStats
--- PASS: TestNpmCooldown_HandleMetadataRequest_AllVersionsInCooldown_RecordsStats (0.00s)
=== RUN   TestNpmCooldown_HandleMetadataRequest_AllVersionsInCooldown_ReportsOldestVersion
--- PASS: TestNpmCooldown_HandleMetadataRequest_AllVersionsInCooldown_ReportsOldestVersion (0.00s)
=== RUN   TestNpmCooldown_HandleMetadataRequest_MalformedJSON_FailOpen
--- PASS: TestNpmCooldown_HandleMetadataRequest_MalformedJSON_FailOpen (0.00s)
=== RUN   TestNpmCooldown_HandleMetadataRequest_PinnedVersionInCooldown_RecordsStats
--- PASS: TestNpmCooldown_HandleMetadataRequest_PinnedVersionInCooldown_RecordsStats (0.00s)
=== RUN   TestNpmCooldown_HandleMetadataRequest_PinnedVersionNotInCooldown_NoBlock
--- PASS: TestNpmCooldown_HandleMetadataRequest_PinnedVersionNotInCooldown_NoBlock (0.00s)
=== RUN   TestNpmCooldown_HandleMetadataRequest_UnpinnedWithRemainingVersions_NoBlock
--- PASS: TestNpmCooldown_HandleMetadataRequest_UnpinnedWithRemainingVersions_NoBlock (0.00s)
=== RUN   TestNpmCooldown_InterceptorDelegation_CooldownEnabled
--- PASS: TestNpmCooldown_InterceptorDelegation_CooldownEnabled (0.00s)
=== RUN   TestNpmCooldown_InterceptorDelegation_CooldownDisabled
--- PASS: TestNpmCooldown_InterceptorDelegation_CooldownDisabled (0.00s)
=== RUN   TestNpmCooldown_HandleMetadataRequest_PreservesTrustedVersion
--- PASS: TestNpmCooldown_HandleMetadataRequest_PreservesTrustedVersion (0.00s)
=== RUN   TestNpmCooldown_TarballRequestBypassesCooldown
--- PASS: TestNpmCooldown_TarballRequestBypassesCooldown (0.00s)
=== RUN   TestNpmRegistryInterceptor_ShouldMITM
=== RUN   TestNpmRegistryInterceptor_ShouldMITM/public_registry_is_MITM'd
=== RUN   TestNpmRegistryInterceptor_ShouldMITM/yarn_registry_is_MITM'd
=== RUN   TestNpmRegistryInterceptor_ShouldMITM/github_packages_is_NOT_MITM'd
=== RUN   TestNpmRegistryInterceptor_ShouldMITM/github_blob_storage_is_NOT_MITM'd
=== RUN   TestNpmRegistryInterceptor_ShouldMITM/unknown_registry_is_NOT_MITM'd
--- PASS: TestNpmRegistryInterceptor_ShouldMITM (0.00s)
    --- PASS: TestNpmRegistryInterceptor_ShouldMITM/public_registry_is_MITM'd (0.00s)
    --- PASS: TestNpmRegistryInterceptor_ShouldMITM/yarn_registry_is_MITM'd (0.00s)
    --- PASS: TestNpmRegistryInterceptor_ShouldMITM/github_packages_is_NOT_MITM'd (0.00s)
    --- PASS: TestNpmRegistryInterceptor_ShouldMITM/github_blob_storage_is_NOT_MITM'd (0.00s)
    --- PASS: TestNpmRegistryInterceptor_ShouldMITM/unknown_registry_is_NOT_MITM'd (0.00s)
=== RUN   TestNpmRegistryInterceptor_ShouldIntercept
=== RUN   TestNpmRegistryInterceptor_ShouldIntercept/public_registry
=== RUN   TestNpmRegistryInterceptor_ShouldIntercept/yarn_registry
=== RUN   TestNpmRegistryInterceptor_ShouldIntercept/github_packages
=== RUN   TestNpmRegistryInterceptor_ShouldIntercept/github_blob_storage
=== RUN   TestNpmRegistryInterceptor_ShouldIntercept/unknown_registry
--- PASS: TestNpmRegistryInterceptor_ShouldIntercept (0.00s)
    --- PASS: TestNpmRegistryInterceptor_ShouldIntercept/public_registry (0.00s)
    --- PASS: TestNpmRegistryInterceptor_ShouldIntercept/yarn_registry (0.00s)
    --- PASS: TestNpmRegistryInterceptor_ShouldIntercept/github_packages (0.00s)
    --- PASS: TestNpmRegistryInterceptor_ShouldIntercept/github_blob_storage (0.00s)
    --- PASS: TestNpmRegistryInterceptor_ShouldIntercept/unknown_registry (0.00s)
=== RUN   TestNpmRegistryInterceptor_Custom_UnknownPathPassesThrough
--- PASS: TestNpmRegistryInterceptor_Custom_UnknownPathPassesThrough (0.00s)
=== RUN   TestNpmRegistryInterceptor_Custom_TarballCanonicalFallback
=== RUN   TestNpmRegistryInterceptor_Custom_TarballCanonicalFallback/malicious_tarball_is_blocked
=== RUN   TestNpmRegistryInterceptor_Custom_TarballCanonicalFallback/safe_tarball_is_allowed
--- PASS: TestNpmRegistryInterceptor_Custom_TarballCanonicalFallback (0.00s)
    --- PASS: TestNpmRegistryInterceptor_Custom_TarballCanonicalFallback/malicious_tarball_is_blocked (0.00s)
    --- PASS: TestNpmRegistryInterceptor_Custom_TarballCanonicalFallback/safe_tarball_is_allowed (0.00s)
=== RUN   TestNpmRegistryInterceptor_Custom_OpaqueArtifactIsAllowedWithoutAnalysis
--- PASS: TestNpmRegistryInterceptor_Custom_OpaqueArtifactIsAllowedWithoutAnalysis (0.00s)
=== RUN   TestNpmRegistryInterceptor_Custom_MetadataResponseIsNotModifiedWithoutCooldown
--- PASS: TestNpmRegistryInterceptor_Custom_MetadataResponseIsNotModifiedWithoutCooldown (0.00s)
=== RUN   TestNpmRegistryInterceptor_Custom_NonReadMethodPassesThroughUntouched
--- PASS: TestNpmRegistryInterceptor_Custom_NonReadMethodPassesThroughUntouched (0.00s)
=== RUN   TestNpmRegistryInterceptor_Custom_UnparseablePathAllows
--- PASS: TestNpmRegistryInterceptor_Custom_UnparseablePathAllows (0.00s)
=== RUN   TestParseNpmRegistryURL
=== RUN   TestParseNpmRegistryURL/unscoped_package_without_version
=== RUN   TestParseNpmRegistryURL/unscoped_package_with_version
=== RUN   TestParseNpmRegistryURL/unscoped_package_with_leading_slash
=== RUN   TestParseNpmRegistryURL/unscoped_package_with_trailing_slash
=== RUN   TestParseNpmRegistryURL/unscoped_package_tarball
=== RUN   TestParseNpmRegistryURL/unscoped_package_tarball_with_prerelease
=== RUN   TestParseNpmRegistryURL/unscoped_package_tarball_with_build_metadata
=== RUN   TestParseNpmRegistryURL/scoped_package_without_version
=== RUN   TestParseNpmRegistryURL/scoped_package_with_version
=== RUN   TestParseNpmRegistryURL/scoped_package_with_complex_scope
=== RUN   TestParseNpmRegistryURL/scoped_package_tarball
=== RUN   TestParseNpmRegistryURL/scoped_package_tarball_with_prerelease
=== RUN   TestParseNpmRegistryURL/scoped_package_with_hyphenated_name
=== RUN   TestParseNpmRegistryURL/scoped_package_tarball_without_scope_prefix_(Format_2)
=== RUN   TestParseNpmRegistryURL/scoped_package_tarball_with_scope_prefix_(Format_1)
=== RUN   TestParseNpmRegistryURL/empty_URL_path
=== RUN   TestParseNpmRegistryURL/just_slash
=== RUN   TestParseNpmRegistryURL/scoped_package_missing_package_name
=== RUN   TestParseNpmRegistryURL/unscoped_package_with_too_many_segments
=== RUN   TestParseNpmRegistryURL/scoped_package_with_too_many_segments
=== RUN   TestParseNpmRegistryURL/malformed_tarball_-_wrong_prefix
=== RUN   TestParseNpmRegistryURL/malformed_tarball_-_no_.tgz_extension
=== RUN   TestParseNpmRegistryURL/scoped_tarball_with_wrong_scope_in_filename
=== RUN   TestParseNpmRegistryURL/package_name_with_numbers
=== RUN   TestParseNpmRegistryURL/package_name_with_hyphens
=== RUN   TestParseNpmRegistryURL/version_with_v_prefix_(uncommon_but_valid)
--- PASS: TestParseNpmRegistryURL (0.00s)
    --- PASS: TestParseNpmRegistryURL/unscoped_package_without_version (0.00s)
    --- PASS: TestParseNpmRegistryURL/unscoped_package_with_version (0.00s)
    --- PASS: TestParseNpmRegistryURL/unscoped_package_with_leading_slash (0.00s)
    --- PASS: TestParseNpmRegistryURL/unscoped_package_with_trailing_slash (0.00s)
    --- PASS: TestParseNpmRegistryURL/unscoped_package_tarball (0.00s)
    --- PASS: TestParseNpmRegistryURL/unscoped_package_tarball_with_prerelease (0.00s)
    --- PASS: TestParseNpmRegistryURL/unscoped_package_tarball_with_build_metadata (0.00s)
    --- PASS: TestParseNpmRegistryURL/scoped_package_without_version (0.00s)
    --- PASS: TestParseNpmRegistryURL/scoped_package_with_version (0.00s)
    --- PASS: TestParseNpmRegistryURL/scoped_package_with_complex_scope (0.00s)
    --- PASS: TestParseNpmRegistryURL/scoped_package_tarball (0.00s)
    --- PASS: TestParseNpmRegistryURL/scoped_package_tarball_with_prerelease (0.00s)
    --- PASS: TestParseNpmRegistryURL/scoped_package_with_hyphenated_name (0.00s)
    --- PASS: TestParseNpmRegistryURL/scoped_package_tarball_without_scope_prefix_(Format_2) (0.00s)
    --- PASS: TestParseNpmRegistryURL/scoped_package_tarball_with_scope_prefix_(Format_1) (0.00s)
    --- PASS: TestParseNpmRegistryURL/empty_URL_path (0.00s)
    --- PASS: TestParseNpmRegistryURL/just_slash (0.00s)
    --- PASS: TestParseNpmRegistryURL/scoped_package_missing_package_name (0.00s)
    --- PASS: TestParseNpmRegistryURL/unscoped_package_with_too_many_segments (0.00s)
    --- PASS: TestParseNpmRegistryURL/scoped_package_with_too_many_segments (0.00s)
    --- PASS: TestParseNpmRegistryURL/malformed_tarball_-_wrong_prefix (0.00s)
    --- PASS: TestParseNpmRegistryURL/malformed_tarball_-_no_.tgz_extension (0.00s)
    --- PASS: TestParseNpmRegistryURL/scoped_tarball_with_wrong_scope_in_filename (0.00s)
    --- PASS: TestParseNpmRegistryURL/package_name_with_numbers (0.00s)
    --- PASS: TestParseNpmRegistryURL/package_name_with_hyphens (0.00s)
    --- PASS: TestParseNpmRegistryURL/version_with_v_prefix_(uncommon_but_valid) (0.00s)
=== RUN   TestGithubParser_ParseURL
=== RUN   TestGithubParser_ParseURL/github_metadata_request
=== RUN   TestGithubParser_ParseURL/github_download_request
--- PASS: TestGithubParser_ParseURL (0.00s)
    --- PASS: TestGithubParser_ParseURL/github_metadata_request (0.00s)
    --- PASS: TestGithubParser_ParseURL/github_download_request (0.00s)
=== RUN   TestGithubBlobParser_ParseURL
=== RUN   TestGithubBlobParser_ParseURL/github_blob_storage_request
--- PASS: TestGithubBlobParser_ParseURL (0.00s)
    --- PASS: TestGithubBlobParser_ParseURL/github_blob_storage_request (0.00s)
=== RUN   TestParsePEP691Files_ValidResponse
--- PASS: TestParsePEP691Files_ValidResponse (0.00s)
=== RUN   TestParsePEP691Files_MultipleFilesPerVersion
--- PASS: TestParsePEP691Files_MultipleFilesPerVersion (0.00s)
=== RUN   TestParsePEP691Files_MissingUploadTime
--- PASS: TestParsePEP691Files_MissingUploadTime (0.00s)
=== RUN   TestParsePEP691Files_YankedFiles
--- PASS: TestParsePEP691Files_YankedFiles (0.00s)
=== RUN   TestParsePEP691Files_InvalidJSON
--- PASS: TestParsePEP691Files_InvalidJSON (0.00s)
=== RUN   TestParsePEP691Files_EmptyFiles
--- PASS: TestParsePEP691Files_EmptyFiles (0.00s)
=== RUN   TestStripCooldownFiles_MixedVersions
--- PASS: TestStripCooldownFiles_MixedVersions (0.00s)
=== RUN   TestStripCooldownFiles_AllVersionsTooNew
--- PASS: TestStripCooldownFiles_AllVersionsTooNew (0.00s)
=== RUN   TestStripCooldownFiles_NoVersionsTooNew
--- PASS: TestStripCooldownFiles_NoVersionsTooNew (0.00s)
=== RUN   TestStripCooldownFiles_SingleVersionInCooldown
--- PASS: TestStripCooldownFiles_SingleVersionInCooldown (0.00s)
=== RUN   TestStripCooldownFiles_MultipleFilesPerVersion_AllStripped
--- PASS: TestStripCooldownFiles_MultipleFilesPerVersion_AllStripped (0.00s)
=== RUN   TestStripCooldownFiles_MalformedJSON
--- PASS: TestStripCooldownFiles_MalformedJSON (0.00s)
=== RUN   TestStripCooldownFiles_UnparseableFilename_KeepFile
--- PASS: TestStripCooldownFiles_UnparseableFilename_KeepFile (0.00s)
=== RUN   TestPyPICooldown_HandleMetadataRequest_OverridesHeaders
--- PASS: TestPyPICooldown_HandleMetadataRequest_OverridesHeaders (0.00s)
=== RUN   TestPyPICooldown_HandleMetadataRequest_ClientWithoutPEP691_SkipsCooldown
--- PASS: TestPyPICooldown_HandleMetadataRequest_ClientWithoutPEP691_SkipsCooldown (0.00s)
=== RUN   TestPyPICooldown_HandleMetadataRequest_NonJSONResponse_FailOpen
--- PASS: TestPyPICooldown_HandleMetadataRequest_NonJSONResponse_FailOpen (0.00s)
=== RUN   TestPyPICooldown_HandleMetadataRequest_StripsRecentVersions
--- PASS: TestPyPICooldown_HandleMetadataRequest_StripsRecentVersions (0.00s)
=== RUN   TestPyPICooldown_HandleMetadataRequest_AllVersionsInCooldown_RecordsStats
--- PASS: TestPyPICooldown_HandleMetadataRequest_AllVersionsInCooldown_RecordsStats (0.00s)
=== RUN   TestPyPICooldown_HandleMetadataRequest_NoVersionsInCooldown_BodyUnchanged
--- PASS: TestPyPICooldown_HandleMetadataRequest_NoVersionsInCooldown_BodyUnchanged (0.00s)
=== RUN   TestPyPICooldown_HandleMetadataRequest_MalformedJSON_FailOpen
--- PASS: TestPyPICooldown_HandleMetadataRequest_MalformedJSON_FailOpen (0.00s)
=== RUN   TestPyPICooldown_HandleMetadataRequest_PinnedVersionInCooldown_RecordsStats
--- PASS: TestPyPICooldown_HandleMetadataRequest_PinnedVersionInCooldown_RecordsStats (0.00s)
=== RUN   TestPyPICooldown_HandleMetadataRequest_PinnedVersionNotInCooldown_NoBlock
--- PASS: TestPyPICooldown_HandleMetadataRequest_PinnedVersionNotInCooldown_NoBlock (0.00s)
=== RUN   TestPyPICooldown_HandleMetadataRequest_UnpinnedWithRemainingVersions_NoBlock
--- PASS: TestPyPICooldown_HandleMetadataRequest_UnpinnedWithRemainingVersions_NoBlock (0.00s)
=== RUN   TestPyPICooldown_InterceptorDelegation_CooldownEnabled
--- PASS: TestPyPICooldown_InterceptorDelegation_CooldownEnabled (0.00s)
=== RUN   TestPyPICooldown_InterceptorDelegation_CooldownEnabled_OldPip
--- PASS: TestPyPICooldown_InterceptorDelegation_CooldownEnabled_OldPip (0.00s)
=== RUN   TestPyPICooldown_InterceptorDelegation_CooldownDisabled
--- PASS: TestPyPICooldown_InterceptorDelegation_CooldownDisabled (0.00s)
=== RUN   TestPyPICooldown_JSONAPIRequest_NotIntercepted
--- PASS: TestPyPICooldown_JSONAPIRequest_NotIntercepted (0.00s)
=== RUN   TestPyPICooldown_HandleMetadataRequest_PreservesTrustedVersion
--- PASS: TestPyPICooldown_HandleMetadataRequest_PreservesTrustedVersion (0.00s)
=== RUN   TestPyPICooldown_FileDownloadBypassesCooldown
--- PASS: TestPyPICooldown_FileDownloadBypassesCooldown (0.00s)
=== RUN   TestPypiCustomParser_ParseURL
=== RUN   TestPypiCustomParser_ParseURL/single_project_segment_below_a_/simple-ending_base_is_Simple_metadata
=== RUN   TestPypiCustomParser_ParseURL/project_segment_plus_filename_below_a_/simple-ending_base_is_a_download
=== RUN   TestPypiCustomParser_ParseURL/bare_filename_below_a_download-only_base_is_a_download
=== RUN   TestPypiCustomParser_ParseURL/a_self-describing_filename_at_arbitrary_depth_is_a_download_regardless_of_base_shape
=== RUN   TestPypiCustomParser_ParseURL/a_self-describing_filename_at_arbitrary_depth_resolves_under_a_/simple-ending_base_too
=== RUN   TestPypiCustomParser_ParseURL/a_project_literally_named_simple_is_not_shadowed_by_the_reserved_segment
=== RUN   TestPypiCustomParser_ParseURL/existing_simple_API_shape_is_retained_when_the_base_sits_above_it
=== RUN   TestPypiCustomParser_ParseURL/existing_JSON_API_shape_is_retained_when_the_base_sits_above_it
=== RUN   TestPypiCustomParser_ParseURL/existing_JSON_API_version_shape_is_retained_when_the_base_sits_above_it
=== RUN   TestPypiCustomParser_ParseURL/empty_path_is_an_error
=== RUN   TestPypiCustomParser_ParseURL/just_a_slash_is_an_error
=== RUN   TestPypiCustomParser_ParseURL/too_many_segments_is_an_error
=== RUN   TestPypiCustomParser_ParseURL/a_single_non-filename_segment_under_a_non-/simple_base_is_an_error,_not_a_guess
=== RUN   TestPypiCustomParser_ParseURL/a_two-segment_non-filename_path_under_a_non-/simple_base_is_an_error,_not_a_guess
--- PASS: TestPypiCustomParser_ParseURL (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/single_project_segment_below_a_/simple-ending_base_is_Simple_metadata (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/project_segment_plus_filename_below_a_/simple-ending_base_is_a_download (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/bare_filename_below_a_download-only_base_is_a_download (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/a_self-describing_filename_at_arbitrary_depth_is_a_download_regardless_of_base_shape (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/a_self-describing_filename_at_arbitrary_depth_resolves_under_a_/simple-ending_base_too (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/a_project_literally_named_simple_is_not_shadowed_by_the_reserved_segment (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/existing_simple_API_shape_is_retained_when_the_base_sits_above_it (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/existing_JSON_API_shape_is_retained_when_the_base_sits_above_it (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/existing_JSON_API_version_shape_is_retained_when_the_base_sits_above_it (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/empty_path_is_an_error (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/just_a_slash_is_an_error (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/too_many_segments_is_an_error (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/a_single_non-filename_segment_under_a_non-/simple_base_is_an_error,_not_a_guess (0.00s)
    --- PASS: TestPypiCustomParser_ParseURL/a_two-segment_non-filename_path_under_a_non-/simple_base_is_an_error,_not_a_guess (0.00s)
=== RUN   TestPypiCustomParser_SimpleMetadataIsFlaggedAsSimpleAPI
--- PASS: TestPypiCustomParser_SimpleMetadataIsFlaggedAsSimpleAPI (0.00s)
=== RUN   TestPypiCustomParser_JSONAPIIsNotFlaggedAsSimpleAPI
--- PASS: TestPypiCustomParser_JSONAPIIsNotFlaggedAsSimpleAPI (0.00s)
=== RUN   TestPypiCustomParser_ProjectNameShapedLikeFilenameUnderSimpleBaseIsMetadata
--- PASS: TestPypiCustomParser_ProjectNameShapedLikeFilenameUnderSimpleBaseIsMetadata (0.00s)
=== RUN   TestPypiCustomParser_BareFilenameStillDownloadUnderNonSimpleBase
--- PASS: TestPypiCustomParser_BareFilenameStillDownloadUnderNonSimpleBase (0.00s)
=== RUN   TestPypiCustomParser_DoesNotDecodeSegmentsASecondTime
--- PASS: TestPypiCustomParser_DoesNotDecodeSegmentsASecondTime (0.00s)
=== RUN   TestPypiBaseEndsInSimple
=== RUN   TestPypiBaseEndsInSimple/exact_/simple
=== RUN   TestPypiBaseEndsInSimple/exact_/simple_with_trailing_slash
=== RUN   TestPypiBaseEndsInSimple/mounted_below_another_prefix
=== RUN   TestPypiBaseEndsInSimple/non-simple_base
=== RUN   TestPypiBaseEndsInSimple/non-simple_base_mounted_below_a_prefix
=== RUN   TestPypiBaseEndsInSimple/a_base_merely_containing_simple_as_a_substring_is_not_a_match
=== RUN   TestPypiBaseEndsInSimple/empty_base
--- PASS: TestPypiBaseEndsInSimple (0.00s)
    --- PASS: TestPypiBaseEndsInSimple/exact_/simple (0.00s)
    --- PASS: TestPypiBaseEndsInSimple/exact_/simple_with_trailing_slash (0.00s)
    --- PASS: TestPypiBaseEndsInSimple/mounted_below_another_prefix (0.00s)
    --- PASS: TestPypiBaseEndsInSimple/non-simple_base (0.00s)
    --- PASS: TestPypiBaseEndsInSimple/non-simple_base_mounted_below_a_prefix (0.00s)
    --- PASS: TestPypiBaseEndsInSimple/a_base_merely_containing_simple_as_a_substring_is_not_a_match (0.00s)
    --- PASS: TestPypiBaseEndsInSimple/empty_base (0.00s)
=== RUN   TestPypiRegistryInterceptor_ShouldMITM
=== RUN   TestPypiRegistryInterceptor_ShouldMITM/pypi_files_is_MITM'd
=== RUN   TestPypiRegistryInterceptor_ShouldMITM/pypi_org_is_MITM'd
=== RUN   TestPypiRegistryInterceptor_ShouldMITM/test_pypi_is_NOT_MITM'd
=== RUN   TestPypiRegistryInterceptor_ShouldMITM/test_pypi_files_is_NOT_MITM'd
=== RUN   TestPypiRegistryInterceptor_ShouldMITM/unknown_registry_is_NOT_MITM'd
--- PASS: TestPypiRegistryInterceptor_ShouldMITM (0.00s)
    --- PASS: TestPypiRegistryInterceptor_ShouldMITM/pypi_files_is_MITM'd (0.00s)
    --- PASS: TestPypiRegistryInterceptor_ShouldMITM/pypi_org_is_MITM'd (0.00s)
    --- PASS: TestPypiRegistryInterceptor_ShouldMITM/test_pypi_is_NOT_MITM'd (0.00s)
    --- PASS: TestPypiRegistryInterceptor_ShouldMITM/test_pypi_files_is_NOT_MITM'd (0.00s)
    --- PASS: TestPypiRegistryInterceptor_ShouldMITM/unknown_registry_is_NOT_MITM'd (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_UnknownPathPassesThrough
--- PASS: TestPypiRegistryInterceptor_Custom_UnknownPathPassesThrough (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_ProjectSegmentIndexRequestIsMetadata
--- PASS: TestPypiRegistryInterceptor_Custom_ProjectSegmentIndexRequestIsMetadata (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_FilenameCanonicalFallback
=== RUN   TestPypiRegistryInterceptor_Custom_FilenameCanonicalFallback/malicious_distribution_is_blocked
=== RUN   TestPypiRegistryInterceptor_Custom_FilenameCanonicalFallback/safe_distribution_is_allowed
--- PASS: TestPypiRegistryInterceptor_Custom_FilenameCanonicalFallback (0.00s)
    --- PASS: TestPypiRegistryInterceptor_Custom_FilenameCanonicalFallback/malicious_distribution_is_blocked (0.00s)
    --- PASS: TestPypiRegistryInterceptor_Custom_FilenameCanonicalFallback/safe_distribution_is_allowed (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_BareFilenameOnDownloadOnlyEndpointIsCanonical
--- PASS: TestPypiRegistryInterceptor_Custom_BareFilenameOnDownloadOnlyEndpointIsCanonical (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_OpaqueArtifactIsAllowedWithoutAnalysis
--- PASS: TestPypiRegistryInterceptor_Custom_OpaqueArtifactIsAllowedWithoutAnalysis (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_DeepHashDirectoryFilenameResolvesCanonically
--- PASS: TestPypiRegistryInterceptor_Custom_DeepHashDirectoryFilenameResolvesCanonically (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_ProjectNamedSimpleIsNotShadowed
--- PASS: TestPypiRegistryInterceptor_Custom_ProjectNamedSimpleIsNotShadowed (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_NonSimpleBaseDoesNotGuessArbitraryPaths
--- PASS: TestPypiRegistryInterceptor_Custom_NonSimpleBaseDoesNotGuessArbitraryPaths (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_ProjectNameShapedLikeFilenameIsMetadataNotArtifact
--- PASS: TestPypiRegistryInterceptor_Custom_ProjectNameShapedLikeFilenameIsMetadataNotArtifact (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_NonReadMethodPassesThroughUntouched
--- PASS: TestPypiRegistryInterceptor_Custom_NonReadMethodPassesThroughUntouched (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_UnparseablePathAllows
--- PASS: TestPypiRegistryInterceptor_Custom_UnparseablePathAllows (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_RetainsExistingSimpleAndJSONShapesWhenBaseIsHigher
--- PASS: TestPypiRegistryInterceptor_Custom_RetainsExistingSimpleAndJSONShapesWhenBaseIsHigher (0.00s)
=== RUN   TestPypiRegistryInterceptor_Custom_CooldownAppliesWhenBaseSitsAboveSimple
--- PASS: TestPypiRegistryInterceptor_Custom_CooldownAppliesWhenBaseSitsAboveSimple (0.00s)
=== RUN   TestPypiFilesParser_ParseURL
=== RUN   TestPypiFilesParser_ParseURL/sdist_tar.gz_simple_package
=== RUN   TestPypiFilesParser_ParseURL/sdist_tar.gz_with_hyphenated_name
=== RUN   TestPypiFilesParser_ParseURL/sdist_zip_format
=== RUN   TestPypiFilesParser_ParseURL/sdist_with_prerelease_version
=== RUN   TestPypiFilesParser_ParseURL/sdist_with_dev_version
=== RUN   TestPypiFilesParser_ParseURL/sdist_with_post_version
=== RUN   TestPypiFilesParser_ParseURL/sdist_with_local_version_identifier
=== RUN   TestPypiFilesParser_ParseURL/wheel_simple_package
=== RUN   TestPypiFilesParser_ParseURL/wheel_with_platform-specific_tags
=== RUN   TestPypiFilesParser_ParseURL/wheel_with_manylinux_platform
=== RUN   TestPypiFilesParser_ParseURL/wheel_with_underscore_in_name_(normalized)
=== RUN   TestPypiFilesParser_ParseURL/wheel_with_build_tag
=== RUN   TestPypiFilesParser_ParseURL/wheel_windows_platform
=== RUN   TestPypiFilesParser_ParseURL/wheel_macos_platform
=== RUN   TestPypiFilesParser_ParseURL/real_django_sdist
=== RUN   TestPypiFilesParser_ParseURL/real_pandas_wheel
=== RUN   TestPypiFilesParser_ParseURL/empty_URL_path
=== RUN   TestPypiFilesParser_ParseURL/just_slash
=== RUN   TestPypiFilesParser_ParseURL/invalid_path_without_packages_prefix
=== RUN   TestPypiFilesParser_ParseURL/unsupported_file_type
--- PASS: TestPypiFilesParser_ParseURL (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/sdist_tar.gz_simple_package (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/sdist_tar.gz_with_hyphenated_name (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/sdist_zip_format (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/sdist_with_prerelease_version (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/sdist_with_dev_version (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/sdist_with_post_version (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/sdist_with_local_version_identifier (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/wheel_simple_package (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/wheel_with_platform-specific_tags (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/wheel_with_manylinux_platform (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/wheel_with_underscore_in_name_(normalized) (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/wheel_with_build_tag (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/wheel_windows_platform (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/wheel_macos_platform (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/real_django_sdist (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/real_pandas_wheel (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/empty_URL_path (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/just_slash (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/invalid_path_without_packages_prefix (0.00s)
    --- PASS: TestPypiFilesParser_ParseURL/unsupported_file_type (0.00s)
=== RUN   TestPypiOrgParser_ParseURL
=== RUN   TestPypiOrgParser_ParseURL/simple_api_package_index
=== RUN   TestPypiOrgParser_ParseURL/simple_api_package_without_trailing_slash
=== RUN   TestPypiOrgParser_ParseURL/simple_api_normalized_name
=== RUN   TestPypiOrgParser_ParseURL/json_api_package_metadata
=== RUN   TestPypiOrgParser_ParseURL/json_api_version_metadata
=== RUN   TestPypiOrgParser_ParseURL/json_api_with_normalized_name
=== RUN   TestPypiOrgParser_ParseURL/empty_URL_path
=== RUN   TestPypiOrgParser_ParseURL/just_slash
=== RUN   TestPypiOrgParser_ParseURL/unknown_path_prefix
=== RUN   TestPypiOrgParser_ParseURL/simple_api_missing_package_name
=== RUN   TestPypiOrgParser_ParseURL/json_api_missing_package_name
--- PASS: TestPypiOrgParser_ParseURL (0.00s)
    --- PASS: TestPypiOrgParser_ParseURL/simple_api_package_index (0.00s)
    --- PASS: TestPypiOrgParser_ParseURL/simple_api_package_without_trailing_slash (0.00s)
    --- PASS: TestPypiOrgParser_ParseURL/simple_api_normalized_name (0.00s)
    --- PASS: TestPypiOrgParser_ParseURL/json_api_package_metadata (0.00s)
    --- PASS: TestPypiOrgParser_ParseURL/json_api_version_metadata (0.00s)
    --- PASS: TestPypiOrgParser_ParseURL/json_api_with_normalized_name (0.00s)
    --- PASS: TestPypiOrgParser_ParseURL/empty_URL_path (0.00s)
    --- PASS: TestPypiOrgParser_ParseURL/just_slash (0.00s)
    --- PASS: TestPypiOrgParser_ParseURL/unknown_path_prefix (0.00s)
    --- PASS: TestPypiOrgParser_ParseURL/simple_api_missing_package_name (0.00s)
    --- PASS: TestPypiOrgParser_ParseURL/json_api_missing_package_name (0.00s)
=== RUN   TestParseWheelFilename
=== RUN   TestParseWheelFilename/simple_wheel
=== RUN   TestParseWheelFilename/wheel_with_cpython_tag
=== RUN   TestParseWheelFilename/wheel_with_build_tag
=== RUN   TestParseWheelFilename/wheel_with_underscore_name
=== RUN   TestParseWheelFilename/invalid_wheel_-_too_few_parts
--- PASS: TestParseWheelFilename (0.00s)
    --- PASS: TestParseWheelFilename/simple_wheel (0.00s)
    --- PASS: TestParseWheelFilename/wheel_with_cpython_tag (0.00s)
    --- PASS: TestParseWheelFilename/wheel_with_build_tag (0.00s)
    --- PASS: TestParseWheelFilename/wheel_with_underscore_name (0.00s)
    --- PASS: TestParseWheelFilename/invalid_wheel_-_too_few_parts (0.00s)
=== RUN   TestParseSdistFilename
=== RUN   TestParseSdistFilename/simple_tar.gz
=== RUN   TestParseSdistFilename/zip_format
=== RUN   TestParseSdistFilename/hyphenated_name
=== RUN   TestParseSdistFilename/prerelease_version
=== RUN   TestParseSdistFilename/dev_version
--- PASS: TestParseSdistFilename (0.00s)
    --- PASS: TestParseSdistFilename/simple_tar.gz (0.00s)
    --- PASS: TestParseSdistFilename/zip_format (0.00s)
    --- PASS: TestParseSdistFilename/hyphenated_name (0.00s)
    --- PASS: TestParseSdistFilename/prerelease_version (0.00s)
    --- PASS: TestParseSdistFilename/dev_version (0.00s)
=== RUN   TestDenormalizePyPIPackageName
=== RUN   TestDenormalizePyPIPackageName/requests
=== RUN   TestDenormalizePyPIPackageName/Flask_RESTful
=== RUN   TestDenormalizePyPIPackageName/My_Package
=== RUN   TestDenormalizePyPIPackageName/UPPERCASE
=== RUN   TestDenormalizePyPIPackageName/under_score
--- PASS: TestDenormalizePyPIPackageName (0.00s)
    --- PASS: TestDenormalizePyPIPackageName/requests (0.00s)
    --- PASS: TestDenormalizePyPIPackageName/Flask_RESTful (0.00s)
    --- PASS: TestDenormalizePyPIPackageName/My_Package (0.00s)
    --- PASS: TestDenormalizePyPIPackageName/UPPERCASE (0.00s)
    --- PASS: TestDenormalizePyPIPackageName/under_score (0.00s)
=== RUN   TestGetPypiRegistryConfigForHostname
=== RUN   TestGetPypiRegistryConfigForHostname/exact_match_files.pythonhosted.org
=== RUN   TestGetPypiRegistryConfigForHostname/exact_match_pypi.org
=== RUN   TestGetPypiRegistryConfigForHostname/subdomain_match
=== RUN   TestGetPypiRegistryConfigForHostname/test_pypi
=== RUN   TestGetPypiRegistryConfigForHostname/unknown_hostname
=== RUN   TestGetPypiRegistryConfigForHostname/partial_match_should_not_work
--- PASS: TestGetPypiRegistryConfigForHostname (0.00s)
    --- PASS: TestGetPypiRegistryConfigForHostname/exact_match_files.pythonhosted.org (0.00s)
    --- PASS: TestGetPypiRegistryConfigForHostname/exact_match_pypi.org (0.00s)
    --- PASS: TestGetPypiRegistryConfigForHostname/subdomain_match (0.00s)
    --- PASS: TestGetPypiRegistryConfigForHostname/test_pypi (0.00s)
    --- PASS: TestGetPypiRegistryConfigForHostname/unknown_hostname (0.00s)
    --- PASS: TestGetPypiRegistryConfigForHostname/partial_match_should_not_work (0.00s)
=== RUN   TestPypiRegistryDomains_ContainsHostname
=== RUN   TestPypiRegistryDomains_ContainsHostname/exact_match
=== RUN   TestPypiRegistryDomains_ContainsHostname/subdomain_match
=== RUN   TestPypiRegistryDomains_ContainsHostname/no_match
--- PASS: TestPypiRegistryDomains_ContainsHostname (0.00s)
    --- PASS: TestPypiRegistryDomains_ContainsHostname/exact_match (0.00s)
    --- PASS: TestPypiRegistryDomains_ContainsHostname/subdomain_match (0.00s)
    --- PASS: TestPypiRegistryDomains_ContainsHostname/no_match (0.00s)
=== RUN   TestRegistryCatalogCompilesBuiltInAndCustomEndpoints
--- PASS: TestRegistryCatalogCompilesBuiltInAndCustomEndpoints (0.00s)
=== RUN   TestRegistryCatalogReturnsIndependentSets
--- PASS: TestRegistryCatalogReturnsIndependentSets (0.00s)
=== RUN   TestProxyEcosystemsCoverEveryConfigEcosystem
--- PASS: TestProxyEcosystemsCoverEveryConfigEcosystem (0.00s)
=== RUN   TestRegistryCatalogRejectsReservedGoHosts
=== RUN   TestRegistryCatalogRejectsReservedGoHosts/go_module_proxy
=== RUN   TestRegistryCatalogRejectsReservedGoHosts/go_checksum_database
=== RUN   TestRegistryCatalogRejectsReservedGoHosts/subdomain_of_a_go_host
=== RUN   TestRegistryCatalogRejectsReservedGoHosts/go_host_with_trailing_DNS_dot
--- PASS: TestRegistryCatalogRejectsReservedGoHosts (0.00s)
    --- PASS: TestRegistryCatalogRejectsReservedGoHosts/go_module_proxy (0.00s)
    --- PASS: TestRegistryCatalogRejectsReservedGoHosts/go_checksum_database (0.00s)
    --- PASS: TestRegistryCatalogRejectsReservedGoHosts/subdomain_of_a_go_host (0.00s)
    --- PASS: TestRegistryCatalogRejectsReservedGoHosts/go_host_with_trailing_DNS_dot (0.00s)
=== RUN   TestGoRegistryConfigMapMatchesMostSpecificHostname
=== RUN   TestGoRegistryConfigMapMatchesMostSpecificHostname/registry.example.org
=== RUN   TestGoRegistryConfigMapMatchesMostSpecificHostname/cdn.registry.example.org
=== RUN   TestGoRegistryConfigMapMatchesMostSpecificHostname/other.example.org
=== RUN   TestGoRegistryConfigMapMatchesMostSpecificHostname/unknown.org
--- PASS: TestGoRegistryConfigMapMatchesMostSpecificHostname (0.00s)
    --- PASS: TestGoRegistryConfigMapMatchesMostSpecificHostname/registry.example.org (0.00s)
    --- PASS: TestGoRegistryConfigMapMatchesMostSpecificHostname/cdn.registry.example.org (0.00s)
    --- PASS: TestGoRegistryConfigMapMatchesMostSpecificHostname/other.example.org (0.00s)
    --- PASS: TestGoRegistryConfigMapMatchesMostSpecificHostname/unknown.org (0.00s)
=== RUN   TestRegistrySetMatchURL
=== RUN   TestRegistrySetMatchURL/custom_path
=== RUN   TestRegistrySetMatchURL/query_independent
=== RUN   TestRegistrySetMatchURL/case_normalized
=== RUN   TestRegistrySetMatchURL/explicit_default_port
=== RUN   TestRegistrySetMatchURL/exact_base
=== RUN   TestRegistrySetMatchURL/segment_collision
=== RUN   TestRegistrySetMatchURL/wrong_scheme
=== RUN   TestRegistrySetMatchURL/http_default_port
=== RUN   TestRegistrySetMatchURL/nondefault_port
=== RUN   TestRegistrySetMatchURL/wrong_port
=== RUN   TestRegistrySetMatchURL/ipv6_origin
=== RUN   TestRegistrySetMatchURL/escaped_path_hex_case
=== RUN   TestRegistrySetMatchURL/escaped_slash_changes_segment
=== RUN   TestRegistrySetMatchURL/repeated_trailing_slashes_normalize
=== RUN   TestRegistrySetMatchURL/custom_subdomain
=== RUN   TestRegistrySetMatchURL/built-in_subdomain
=== RUN   TestRegistrySetMatchURL/root_base
=== RUN   TestRegistrySetMatchURL/dot_segment
=== RUN   TestRegistrySetMatchURL/empty_segment
--- PASS: TestRegistrySetMatchURL (0.00s)
    --- PASS: TestRegistrySetMatchURL/custom_path (0.00s)
    --- PASS: TestRegistrySetMatchURL/query_independent (0.00s)
    --- PASS: TestRegistrySetMatchURL/case_normalized (0.00s)
    --- PASS: TestRegistrySetMatchURL/explicit_default_port (0.00s)
    --- PASS: TestRegistrySetMatchURL/exact_base (0.00s)
    --- PASS: TestRegistrySetMatchURL/segment_collision (0.00s)
    --- PASS: TestRegistrySetMatchURL/wrong_scheme (0.00s)
    --- PASS: TestRegistrySetMatchURL/http_default_port (0.00s)
    --- PASS: TestRegistrySetMatchURL/nondefault_port (0.00s)
    --- PASS: TestRegistrySetMatchURL/wrong_port (0.00s)
    --- PASS: TestRegistrySetMatchURL/ipv6_origin (0.00s)
    --- PASS: TestRegistrySetMatchURL/escaped_path_hex_case (0.00s)
    --- PASS: TestRegistrySetMatchURL/escaped_slash_changes_segment (0.00s)
    --- PASS: TestRegistrySetMatchURL/repeated_trailing_slashes_normalize (0.00s)
    --- PASS: TestRegistrySetMatchURL/custom_subdomain (0.00s)
    --- PASS: TestRegistrySetMatchURL/built-in_subdomain (0.00s)
    --- PASS: TestRegistrySetMatchURL/root_base (0.00s)
    --- PASS: TestRegistrySetMatchURL/dot_segment (0.00s)
    --- PASS: TestRegistrySetMatchURL/empty_segment (0.00s)
=== RUN   TestRegistrySetConnectOriginGating
--- PASS: TestRegistrySetConnectOriginGating (0.00s)
=== RUN   TestRegistrySetExactBuiltInWinsOverSubdomain
--- PASS: TestRegistrySetExactBuiltInWinsOverSubdomain (0.00s)
PASS
ok  	github.com/safedep/pmg/proxy/interceptors	1.674s
=== RUN   TestBuildAllOverridesMapsAllSafeFSAndExec
--- PASS: TestBuildAllOverridesMapsAllSafeFSAndExec (0.00s)
=== RUN   TestBuildAllOverridesNilOrEmpty
--- PASS: TestBuildAllOverridesNilOrEmpty (0.00s)
=== RUN   TestLintProfile_Clean
--- PASS: TestLintProfile_Clean (0.00s)
=== RUN   TestLintProfile_SchemaInvalid
=== RUN   TestLintProfile_SchemaInvalid/missing_name
=== RUN   TestLintProfile_SchemaInvalid/no_package_managers
=== RUN   TestLintProfile_SchemaInvalid/no_rules
=== RUN   TestLintProfile_SchemaInvalid/nil
--- PASS: TestLintProfile_SchemaInvalid (0.00s)
    --- PASS: TestLintProfile_SchemaInvalid/missing_name (0.00s)
    --- PASS: TestLintProfile_SchemaInvalid/no_package_managers (0.00s)
    --- PASS: TestLintProfile_SchemaInvalid/no_rules (0.00s)
    --- PASS: TestLintProfile_SchemaInvalid/nil (0.00s)
=== RUN   TestLintProfile_UnresolvedVariables
--- PASS: TestLintProfile_UnresolvedVariables (0.00s)
=== RUN   TestLintProfile_BroadRules
=== RUN   TestLintProfile_BroadRules/root_glob
=== RUN   TestLintProfile_BroadRules/home_glob
=== RUN   TestLintProfile_BroadRules/all_glob
--- PASS: TestLintProfile_BroadRules (0.00s)
    --- PASS: TestLintProfile_BroadRules/root_glob (0.00s)
    --- PASS: TestLintProfile_BroadRules/home_glob (0.00s)
    --- PASS: TestLintProfile_BroadRules/all_glob (0.00s)
=== RUN   TestLintProfile_NoBroadWarnOnDeny
--- PASS: TestLintProfile_NoBroadWarnOnDeny (0.00s)
=== RUN   TestLintProfile_ConflictAllowDeny
--- PASS: TestLintProfile_ConflictAllowDeny (0.00s)
=== RUN   TestLintProfile_DeadShadowed
--- PASS: TestLintProfile_DeadShadowed (0.00s)
=== RUN   TestLintProfile_DeadShadowed_NoFalsePositive
--- PASS: TestLintProfile_DeadShadowed_NoFalsePositive (0.00s)
=== RUN   TestLintProfile_OrderingErrorsBeforeWarnsBeforeInfo
--- PASS: TestLintProfile_OrderingErrorsBeforeWarnsBeforeInfo (0.00s)
=== RUN   TestLintProfile_AllowDirectDNSWithoutLockdown
=== RUN   TestLintProfile_AllowDirectDNSWithoutLockdown/allow_direct_dns_without_lockdown_warns
=== RUN   TestLintProfile_AllowDirectDNSWithoutLockdown/allow_direct_dns_with_lockdown_is_clean
--- PASS: TestLintProfile_AllowDirectDNSWithoutLockdown (0.00s)
    --- PASS: TestLintProfile_AllowDirectDNSWithoutLockdown/allow_direct_dns_without_lockdown_warns (0.00s)
    --- PASS: TestLintProfile_AllowDirectDNSWithoutLockdown/allow_direct_dns_with_lockdown_is_clean (0.00s)
=== RUN   TestValidateNetworkLockdown
=== RUN   TestValidateNetworkLockdown/lockdown_off_returns_empty_port_and_no_error
=== RUN   TestValidateNetworkLockdown/nil_execution_context
=== RUN   TestValidateNetworkLockdown/empty_proxy_address
=== RUN   TestValidateNetworkLockdown/non-loopback_proxy_address
=== RUN   TestValidateNetworkLockdown/unparseable_proxy_address
=== RUN   TestValidateNetworkLockdown/service-name_proxy_port
=== RUN   TestValidateNetworkLockdown/zero_proxy_port
=== RUN   TestValidateNetworkLockdown/out-of-range_proxy_port
=== RUN   TestValidateNetworkLockdown/loopback_ipv4_proxy_address
=== RUN   TestValidateNetworkLockdown/loopback_ipv6_proxy_address
--- PASS: TestValidateNetworkLockdown (0.00s)
    --- PASS: TestValidateNetworkLockdown/lockdown_off_returns_empty_port_and_no_error (0.00s)
    --- PASS: TestValidateNetworkLockdown/nil_execution_context (0.00s)
    --- PASS: TestValidateNetworkLockdown/empty_proxy_address (0.00s)
    --- PASS: TestValidateNetworkLockdown/non-loopback_proxy_address (0.00s)
    --- PASS: TestValidateNetworkLockdown/unparseable_proxy_address (0.00s)
    --- PASS: TestValidateNetworkLockdown/service-name_proxy_port (0.00s)
    --- PASS: TestValidateNetworkLockdown/zero_proxy_port (0.00s)
    --- PASS: TestValidateNetworkLockdown/out-of-range_proxy_port (0.00s)
    --- PASS: TestValidateNetworkLockdown/loopback_ipv4_proxy_address (0.00s)
    --- PASS: TestValidateNetworkLockdown/loopback_ipv6_proxy_address (0.00s)
=== RUN   TestOverlayResolveRepoRootGit
--- PASS: TestOverlayResolveRepoRootGit (0.02s)
=== RUN   TestOverlayResolveRepoRootNonGitFallsBackToCWD
--- PASS: TestOverlayResolveRepoRootNonGitFallsBackToCWD (0.00s)
=== RUN   TestOverlayResolveRepoRootEmpty
--- PASS: TestOverlayResolveRepoRootEmpty (0.00s)
=== RUN   TestOverlaySaveLoadRoundTrip
--- PASS: TestOverlaySaveLoadRoundTrip (0.00s)
=== RUN   TestOverlaySavePreservesCreatedAt
--- PASS: TestOverlaySavePreservesCreatedAt (0.00s)
=== RUN   TestLoadOverlayForRepoMissingReturnsNil
--- PASS: TestLoadOverlayForRepoMissingReturnsNil (0.00s)
=== RUN   TestLoadOverlayForRepoEmptyArgsReturnsNil
--- PASS: TestLoadOverlayForRepoEmptyArgsReturnsNil (0.00s)
=== RUN   TestOverlayAddDedupsByTypeAndValue
--- PASS: TestOverlayAddDedupsByTypeAndValue (0.00s)
=== RUN   TestOverlayToAllowOverrides
--- PASS: TestOverlayToAllowOverrides (0.00s)
=== RUN   TestDeleteOverlayForRepoIdempotent
--- PASS: TestDeleteOverlayForRepoIdempotent (0.00s)
=== RUN   TestListOverlaysReturnsAllSorted
--- PASS: TestListOverlaysReturnsAllSorted (0.00s)
=== RUN   TestListOverlaysMissingDirIsEmpty
--- PASS: TestListOverlaysMissingDirIsEmpty (0.00s)
=== RUN   TestListOverlaysSkipsCorruptFiles
--- PASS: TestListOverlaysSkipsCorruptFiles (0.00s)
=== RUN   TestMergeWithParent_Environment
--- PASS: TestMergeWithParent_Environment (0.00s)
=== RUN   TestValidateResolved_EnvironmentOnlyPolicy
--- PASS: TestValidateResolved_EnvironmentOnlyPolicy (0.00s)
=== RUN   TestResolveProfile_DeepCopiesEnvironment
--- PASS: TestResolveProfile_DeepCopiesEnvironment (0.00s)
=== RUN   TestUnionStringSlices
=== RUN   TestUnionStringSlices/empty_slices
=== RUN   TestUnionStringSlices/parent_empty,_child_has_values
=== RUN   TestUnionStringSlices/parent_has_values,_child_empty
=== RUN   TestUnionStringSlices/no_overlapping_entries
=== RUN   TestUnionStringSlices/overlapping_entries_(deduplication)
=== RUN   TestUnionStringSlices/all_duplicate_entries
=== RUN   TestUnionStringSlices/parent_has_duplicates
--- PASS: TestUnionStringSlices (0.00s)
    --- PASS: TestUnionStringSlices/empty_slices (0.00s)
    --- PASS: TestUnionStringSlices/parent_empty,_child_has_values (0.00s)
    --- PASS: TestUnionStringSlices/parent_has_values,_child_empty (0.00s)
    --- PASS: TestUnionStringSlices/no_overlapping_entries (0.00s)
    --- PASS: TestUnionStringSlices/overlapping_entries_(deduplication) (0.00s)
    --- PASS: TestUnionStringSlices/all_duplicate_entries (0.00s)
    --- PASS: TestUnionStringSlices/parent_has_duplicates (0.00s)
=== RUN   TestMergeWithParent
=== RUN   TestMergeWithParent/merge_when_all_fields_are_present
=== RUN   TestMergeWithParent/merge_when_child_has_no_boolean_fields
--- PASS: TestMergeWithParent (0.00s)
    --- PASS: TestMergeWithParent/merge_when_all_fields_are_present (0.00s)
    --- PASS: TestMergeWithParent/merge_when_child_has_no_boolean_fields (0.00s)
=== RUN   TestValidate
=== RUN   TestValidate/valid_policy_without_inheritance
=== RUN   TestValidate/missing_name
=== RUN   TestValidate/missing_package_managers
=== RUN   TestValidate/policy_with_inherits_but_no_rules_is_valid
--- PASS: TestValidate (0.00s)
    --- PASS: TestValidate/valid_policy_without_inheritance (0.00s)
    --- PASS: TestValidate/missing_name (0.00s)
    --- PASS: TestValidate/missing_package_managers (0.00s)
    --- PASS: TestValidate/policy_with_inherits_but_no_rules_is_valid (0.00s)
=== RUN   TestValidateResolved
=== RUN   TestValidateResolved/valid_resolved_policy
=== RUN   TestValidateResolved/resolved_policy_with_no_rules
=== RUN   TestValidateResolved/missing_name_in_resolved_policy
--- PASS: TestValidateResolved (0.00s)
    --- PASS: TestValidateResolved/valid_resolved_policy (0.00s)
    --- PASS: TestValidateResolved/resolved_policy_with_no_rules (0.00s)
    --- PASS: TestValidateResolved/missing_name_in_resolved_policy (0.00s)
=== RUN   TestMergeWithParentNetworkViaProxyOnly
=== RUN   TestMergeWithParentNetworkViaProxyOnly/child_overrides_parent_false_with_true
=== RUN   TestMergeWithParentNetworkViaProxyOnly/child_nil_inherits_parent_true
=== RUN   TestMergeWithParentNetworkViaProxyOnly/both_nil_defaults_to_false
--- PASS: TestMergeWithParentNetworkViaProxyOnly (0.00s)
    --- PASS: TestMergeWithParentNetworkViaProxyOnly/child_overrides_parent_false_with_true (0.00s)
    --- PASS: TestMergeWithParentNetworkViaProxyOnly/child_nil_inherits_parent_true (0.00s)
    --- PASS: TestMergeWithParentNetworkViaProxyOnly/both_nil_defaults_to_false (0.00s)
=== RUN   TestMergeWithParentAllowDirectDNS
=== RUN   TestMergeWithParentAllowDirectDNS/child_overrides_parent_false_with_true
=== RUN   TestMergeWithParentAllowDirectDNS/child_nil_inherits_parent_true
=== RUN   TestMergeWithParentAllowDirectDNS/both_nil_defaults_to_false
--- PASS: TestMergeWithParentAllowDirectDNS (0.00s)
    --- PASS: TestMergeWithParentAllowDirectDNS/child_overrides_parent_false_with_true (0.00s)
    --- PASS: TestMergeWithParentAllowDirectDNS/child_nil_inherits_parent_true (0.00s)
    --- PASS: TestMergeWithParentAllowDirectDNS/both_nil_defaults_to_false (0.00s)
=== RUN   TestPresetRegistryBuiltins
=== RUN   TestPresetRegistryBuiltins/official_presets_load_and_validate
=== RUN   TestPresetRegistryBuiltins/get_by_name
=== RUN   TestPresetRegistryBuiltins/unknown_preset_is_ErrPresetNotFound
--- PASS: TestPresetRegistryBuiltins (0.00s)
    --- PASS: TestPresetRegistryBuiltins/official_presets_load_and_validate (0.00s)
    --- PASS: TestPresetRegistryBuiltins/get_by_name (0.00s)
    --- PASS: TestPresetRegistryBuiltins/unknown_preset_is_ErrPresetNotFound (0.00s)
=== RUN   TestPresetRegistryUserDir
=== RUN   TestPresetRegistryUserDir/user_preset_resolves
=== RUN   TestPresetRegistryUserDir/builtin_wins_name_collisions
=== RUN   TestPresetRegistryUserDir/list_marks_shadowed_user_presets_and_skips_invalid_files
=== RUN   TestPresetRegistryUserDir/missing_user_dir_is_a_clean_no-op
--- PASS: TestPresetRegistryUserDir (0.00s)
    --- PASS: TestPresetRegistryUserDir/user_preset_resolves (0.00s)
    --- PASS: TestPresetRegistryUserDir/builtin_wins_name_collisions (0.00s)
    --- PASS: TestPresetRegistryUserDir/list_marks_shadowed_user_presets_and_skips_invalid_files (0.00s)
    --- PASS: TestPresetRegistryUserDir/missing_user_dir_is_a_clean_no-op (0.00s)
=== RUN   TestProfilePresetsExpansion
=== RUN   TestProfilePresetsExpansion/custom_profile_with_presets_gets_allowances
=== RUN   TestProfilePresetsExpansion/unknown_preset_in_profile_is_a_hard_error
=== RUN   TestProfilePresetsExpansion/profile_authored_deny_survives_a_preset_allowing_the_same_path
=== RUN   TestProfilePresetsExpansion/profile_with_only_presets_passes_resolved_validation
--- PASS: TestProfilePresetsExpansion (0.01s)
    --- PASS: TestProfilePresetsExpansion/custom_profile_with_presets_gets_allowances (0.00s)
    --- PASS: TestProfilePresetsExpansion/unknown_preset_in_profile_is_a_hard_error (0.00s)
    --- PASS: TestProfilePresetsExpansion/profile_authored_deny_survives_a_preset_allowing_the_same_path (0.00s)
    --- PASS: TestProfilePresetsExpansion/profile_with_only_presets_passes_resolved_validation (0.00s)
=== RUN   TestParsePreset
=== RUN   TestParsePreset/parses_a_valid_preset
=== RUN   TestParsePreset/rejects_unknown_fields_keeping_additive-only_structural
=== RUN   TestParsePreset/rejects_allow_outbound,_translators_are_all-or-nothing_for_outbound
=== RUN   TestParsePreset/rejects_boolean_policy_fields
--- PASS: TestParsePreset (0.00s)
    --- PASS: TestParsePreset/parses_a_valid_preset (0.00s)
    --- PASS: TestParsePreset/rejects_unknown_fields_keeping_additive-only_structural (0.00s)
    --- PASS: TestParsePreset/rejects_allow_outbound,_translators_are_all-or-nothing_for_outbound (0.00s)
    --- PASS: TestParsePreset/rejects_boolean_policy_fields (0.00s)
=== RUN   TestPresetValidate
=== RUN   TestPresetValidate/valid_minimal_preset
=== RUN   TestPresetValidate/wrong_kind
=== RUN   TestPresetValidate/invalid_name
=== RUN   TestPresetValidate/newer_schema_version_rejected
=== RUN   TestPresetValidate/no_rules
=== RUN   TestPresetValidate/unanchored_absolute_path
=== RUN   TestPresetValidate/relative_path
=== RUN   TestPresetValidate/path_traversal
=== RUN   TestPresetValidate/sensitive_target
=== RUN   TestPresetValidate/sensitive_write_target
=== RUN   TestPresetValidate/mandatory-deny_credential_target_rejected
=== RUN   TestPresetValidate/mandatory-deny_credential_subtree_rejected
=== RUN   TestPresetValidate/pgpass_rejected
=== RUN   TestPresetValidate/docker_config_rejected
=== RUN   TestPresetValidate/git_hooks_rejected_in_any_direction
=== RUN   TestPresetValidate/git_config_write_rejected
=== RUN   TestPresetValidate/git_config_exec_rejected
=== RUN   TestPresetValidate/git_config_read_allowed_for_repo_discovery
=== RUN   TestPresetValidate/non-loopback_bind
=== RUN   TestPresetValidate/loopback_bind_with_wildcard_port_ok
=== RUN   TestPresetValidate/ipv6_loopback_bind_ok
=== RUN   TestPresetValidate/env_glob_rejected
=== RUN   TestPresetValidate/env_character_class_rejected
=== RUN   TestPresetValidate/env_exact_name_ok
--- PASS: TestPresetValidate (0.00s)
    --- PASS: TestPresetValidate/valid_minimal_preset (0.00s)
    --- PASS: TestPresetValidate/wrong_kind (0.00s)
    --- PASS: TestPresetValidate/invalid_name (0.00s)
    --- PASS: TestPresetValidate/newer_schema_version_rejected (0.00s)
    --- PASS: TestPresetValidate/no_rules (0.00s)
    --- PASS: TestPresetValidate/unanchored_absolute_path (0.00s)
    --- PASS: TestPresetValidate/relative_path (0.00s)
    --- PASS: TestPresetValidate/path_traversal (0.00s)
    --- PASS: TestPresetValidate/sensitive_target (0.00s)
    --- PASS: TestPresetValidate/sensitive_write_target (0.00s)
    --- PASS: TestPresetValidate/mandatory-deny_credential_target_rejected (0.00s)
    --- PASS: TestPresetValidate/mandatory-deny_credential_subtree_rejected (0.00s)
    --- PASS: TestPresetValidate/pgpass_rejected (0.00s)
    --- PASS: TestPresetValidate/docker_config_rejected (0.00s)
    --- PASS: TestPresetValidate/git_hooks_rejected_in_any_direction (0.00s)
    --- PASS: TestPresetValidate/git_config_write_rejected (0.00s)
    --- PASS: TestPresetValidate/git_config_exec_rejected (0.00s)
    --- PASS: TestPresetValidate/git_config_read_allowed_for_repo_discovery (0.00s)
    --- PASS: TestPresetValidate/non-loopback_bind (0.00s)
    --- PASS: TestPresetValidate/loopback_bind_with_wildcard_port_ok (0.00s)
    --- PASS: TestPresetValidate/ipv6_loopback_bind_ok (0.00s)
    --- PASS: TestPresetValidate/env_glob_rejected (0.00s)
    --- PASS: TestPresetValidate/env_character_class_rejected (0.00s)
    --- PASS: TestPresetValidate/env_exact_name_ok (0.00s)
=== RUN   TestPresetApplyToPolicy
--- PASS: TestPresetApplyToPolicy (0.00s)
=== RUN   TestPresetApplyToPolicyWithoutBindKeepsFlag
--- PASS: TestPresetApplyToPolicyWithoutBindKeepsFlag (0.00s)
=== RUN   TestPresetFilter
=== RUN   TestPresetFilter/zero_filter_matches
=== RUN   TestPresetFilter/author_case-insensitive
=== RUN   TestPresetFilter/author_mismatch
=== RUN   TestPresetFilter/single_label
=== RUN   TestPresetFilter/all_labels_must_match
=== RUN   TestPresetFilter/label_case-insensitive
--- PASS: TestPresetFilter (0.00s)
    --- PASS: TestPresetFilter/zero_filter_matches (0.00s)
    --- PASS: TestPresetFilter/author_case-insensitive (0.00s)
    --- PASS: TestPresetFilter/author_mismatch (0.00s)
    --- PASS: TestPresetFilter/single_label (0.00s)
    --- PASS: TestPresetFilter/all_labels_must_match (0.00s)
    --- PASS: TestPresetFilter/label_case-insensitive (0.00s)
=== RUN   TestPresetEnvAllowCannotOverrideAuthoredDeny
--- PASS: TestPresetEnvAllowCannotOverrideAuthoredDeny (0.00s)
=== RUN   TestRunProbes_PreservesOrderAndStatus
--- PASS: TestRunProbes_PreservesOrderAndStatus (0.00s)
=== RUN   TestRunProbes_HonorsCancellation
--- PASS: TestRunProbes_HonorsCancellation (0.00s)
=== RUN   TestRunProbes_EmptySlice
--- PASS: TestRunProbes_EmptySlice (0.00s)
=== RUN   TestProfileEnvContract
=== RUN   TestProfileEnvContract/npm-restrictive
=== RUN   TestProfileEnvContract/pypi-restrictive
=== RUN   TestProfileEnvContract/npm
=== RUN   TestProfileEnvContract/yarn
=== RUN   TestProfileEnvContract/bun
=== RUN   TestProfileEnvContract/pnpm
=== RUN   TestProfileEnvContract/npx
=== RUN   TestProfileEnvContract/pip
=== RUN   TestProfileEnvContract/pipx
=== RUN   TestProfileEnvContract/uv
=== RUN   TestProfileEnvContract/uvx
=== RUN   TestProfileEnvContract/poetry
=== RUN   TestProfileEnvContract/go
--- PASS: TestProfileEnvContract (0.00s)
    --- PASS: TestProfileEnvContract/npm-restrictive (0.00s)
    --- PASS: TestProfileEnvContract/pypi-restrictive (0.00s)
    --- PASS: TestProfileEnvContract/npm (0.00s)
    --- PASS: TestProfileEnvContract/yarn (0.00s)
    --- PASS: TestProfileEnvContract/bun (0.00s)
    --- PASS: TestProfileEnvContract/pnpm (0.00s)
    --- PASS: TestProfileEnvContract/npx (0.00s)
    --- PASS: TestProfileEnvContract/pip (0.00s)
    --- PASS: TestProfileEnvContract/pipx (0.00s)
    --- PASS: TestProfileEnvContract/uv (0.00s)
    --- PASS: TestProfileEnvContract/uvx (0.00s)
    --- PASS: TestProfileEnvContract/poetry (0.00s)
    --- PASS: TestProfileEnvContract/go (0.00s)
=== RUN   TestNewDefaultProfileRegistry
--- PASS: TestNewDefaultProfileRegistry (0.00s)
=== RUN   TestGetProfileUnknownWrapsErrProfileNotFound
--- PASS: TestGetProfileUnknownWrapsErrProfileNotFound (0.00s)
=== RUN   TestLoadCustomProfileInvalidYAMLWrapsErrProfileInvalid
--- PASS: TestLoadCustomProfileInvalidYAMLWrapsErrProfileInvalid (0.00s)
=== RUN   TestLoadCustomProfile
=== RUN   TestLoadCustomProfile/valid_policy
=== RUN   TestLoadCustomProfile/invalid_policy_without_any_rules
--- PASS: TestLoadCustomProfile (0.01s)
    --- PASS: TestLoadCustomProfile/valid_policy (0.00s)
    --- PASS: TestLoadCustomProfile/invalid_policy_without_any_rules (0.00s)
=== RUN   TestBuiltinProfileInheritance
--- PASS: TestBuiltinProfileInheritance (0.00s)
=== RUN   TestLoadCustomProfileWithInheritance
=== RUN   TestLoadCustomProfileWithInheritance/custom_profile_inherits_from_npm-restrictive
=== RUN   TestLoadCustomProfileWithInheritance/custom_profile_inherits_from_already-resolved_profile_(npx)
=== RUN   TestLoadCustomProfileWithInheritance/custom_profile_inherits_from_non-existent_profile
=== RUN   TestLoadCustomProfileWithInheritance/custom_profile_with_multiple_inherited_and_own_rules
--- PASS: TestLoadCustomProfileWithInheritance (0.01s)
    --- PASS: TestLoadCustomProfileWithInheritance/custom_profile_inherits_from_npm-restrictive (0.01s)
    --- PASS: TestLoadCustomProfileWithInheritance/custom_profile_inherits_from_already-resolved_profile_(npx) (0.00s)
    --- PASS: TestLoadCustomProfileWithInheritance/custom_profile_inherits_from_non-existent_profile (0.00s)
    --- PASS: TestLoadCustomProfileWithInheritance/custom_profile_with_multiple_inherited_and_own_rules (0.00s)
=== RUN   TestResolveInheritance
--- PASS: TestResolveInheritance (0.00s)
=== RUN   TestListUserProfiles
=== RUN   TestListUserProfiles/nil_user_dir_returns_empty
=== RUN   TestListUserProfiles/missing_dir_returns_empty
=== RUN   TestListUserProfiles/empty_dir_returns_empty
=== RUN   TestListUserProfiles/mixed_yml_and_yaml_files
=== RUN   TestListUserProfiles/deduplicates_yaml_and_yml_by_name
=== RUN   TestListUserProfiles/user_file_shadowed_by_builtin
--- PASS: TestListUserProfiles (0.01s)
    --- PASS: TestListUserProfiles/nil_user_dir_returns_empty (0.00s)
    --- PASS: TestListUserProfiles/missing_dir_returns_empty (0.00s)
    --- PASS: TestListUserProfiles/empty_dir_returns_empty (0.00s)
    --- PASS: TestListUserProfiles/mixed_yml_and_yaml_files (0.00s)
    --- PASS: TestListUserProfiles/deduplicates_yaml_and_yml_by_name (0.00s)
    --- PASS: TestListUserProfiles/user_file_shadowed_by_builtin (0.00s)
=== RUN   TestListProfiles
=== RUN   TestListProfiles/builtins_only
=== RUN   TestListProfiles/user_only
=== RUN   TestListProfiles/mixed_with_shadowing
=== RUN   TestListProfiles/broken_yaml_user_file
--- PASS: TestListProfiles (0.01s)
    --- PASS: TestListProfiles/builtins_only (0.00s)
    --- PASS: TestListProfiles/user_only (0.00s)
    --- PASS: TestListProfiles/mixed_with_shadowing (0.00s)
    --- PASS: TestListProfiles/broken_yaml_user_file (0.00s)
=== RUN   TestGetProfileResolutionOrder
=== RUN   TestGetProfileResolutionOrder/builtin_only
=== RUN   TestGetProfileResolutionOrder/user_only_by_bare_name
=== RUN   TestGetProfileResolutionOrder/user_only_by_bare_name_with_yaml_extension
=== RUN   TestGetProfileResolutionOrder/builtin_wins_when_both_exist
=== RUN   TestGetProfileResolutionOrder/unknown_name_returns_error
=== RUN   TestGetProfileResolutionOrder/bare_user_profile_lookup_cannot_escape_user_dir
--- PASS: TestGetProfileResolutionOrder (0.01s)
    --- PASS: TestGetProfileResolutionOrder/builtin_only (0.00s)
    --- PASS: TestGetProfileResolutionOrder/user_only_by_bare_name (0.00s)
    --- PASS: TestGetProfileResolutionOrder/user_only_by_bare_name_with_yaml_extension (0.00s)
    --- PASS: TestGetProfileResolutionOrder/builtin_wins_when_both_exist (0.00s)
    --- PASS: TestGetProfileResolutionOrder/unknown_name_returns_error (0.00s)
    --- PASS: TestGetProfileResolutionOrder/bare_user_profile_lookup_cannot_escape_user_dir (0.00s)
=== RUN   TestResolveProfileOverrides
--- PASS: TestResolveProfileOverrides (0.00s)
=== RUN   TestResolveProfileProcessEnvFallback
--- PASS: TestResolveProfileProcessEnvFallback (0.00s)
=== RUN   TestResolveProfileInheritance
--- PASS: TestResolveProfileInheritance (0.01s)
=== RUN   TestResolveProfileDoesNotMutateRegistry
--- PASS: TestResolveProfileDoesNotMutateRegistry (0.00s)
=== RUN   TestExpandPolicyPathsIsolatesBoolPointers
--- PASS: TestExpandPolicyPathsIsolatesBoolPointers (0.00s)
=== RUN   TestExecutionResultEnvScrub
--- PASS: TestExecutionResultEnvScrub (0.00s)
=== RUN   TestExecutionResultEnvScrubNilReceiver
--- PASS: TestExecutionResultEnvScrubNilReceiver (0.00s)
=== RUN   TestExecutionResultDiagnosticsWriter
=== RUN   TestExecutionResultDiagnosticsWriter/nil_result
=== RUN   TestExecutionResultDiagnosticsWriter/no_sandbox
=== RUN   TestExecutionResultDiagnosticsWriter/driver_without_diagnostics
=== RUN   TestExecutionResultDiagnosticsWriter/driver_with_diagnostics
--- PASS: TestExecutionResultDiagnosticsWriter (0.00s)
    --- PASS: TestExecutionResultDiagnosticsWriter/nil_result (0.00s)
    --- PASS: TestExecutionResultDiagnosticsWriter/no_sandbox (0.00s)
    --- PASS: TestExecutionResultDiagnosticsWriter/driver_without_diagnostics (0.00s)
    --- PASS: TestExecutionResultDiagnosticsWriter/driver_with_diagnostics (0.00s)
=== RUN   TestExecutionResultDiagnosticsWriterNilWhenDriverHasNoTap
--- PASS: TestExecutionResultDiagnosticsWriterNilWhenDriverHasNoTap (0.00s)
=== RUN   TestViolationCacheWriteAndList
--- PASS: TestViolationCacheWriteAndList (0.00s)
=== RUN   TestViolationCacheRotation
--- PASS: TestViolationCacheRotation (0.00s)
=== RUN   TestViolationCacheSerializedSchemaVersionPresent
--- PASS: TestViolationCacheSerializedSchemaVersionPresent (0.00s)
=== RUN   TestViolationCacheCorruptFileSkipped
--- PASS: TestViolationCacheCorruptFileSkipped (0.00s)
=== RUN   TestViolationCacheWrongSchemaVersionSkipped
--- PASS: TestViolationCacheWrongSchemaVersionSkipped (0.00s)
=== RUN   TestViolationCacheWriteNilReport
--- PASS: TestViolationCacheWriteNilReport (0.00s)
=== RUN   TestViolationCacheListEmptyMissingDir
--- PASS: TestViolationCacheListEmptyMissingDir (0.00s)
=== RUN   TestMergeEnvScrub
=== RUN   TestMergeEnvScrub/no_driver_report
=== RUN   TestMergeEnvScrub/driver_report_keeps_its_identity
=== RUN   TestMergeEnvScrub/driver_report_with_no_violations
=== RUN   TestMergeEnvScrub/nothing_scrubbed
=== RUN   TestMergeEnvScrub/no_report_and_nothing_scrubbed
=== RUN   TestMergeEnvScrub/unnamed_entries_are_skipped
=== RUN   TestMergeEnvScrub/only_unnamed_entries
--- PASS: TestMergeEnvScrub (0.00s)
    --- PASS: TestMergeEnvScrub/no_driver_report (0.00s)
    --- PASS: TestMergeEnvScrub/driver_report_keeps_its_identity (0.00s)
    --- PASS: TestMergeEnvScrub/driver_report_with_no_violations (0.00s)
    --- PASS: TestMergeEnvScrub/nothing_scrubbed (0.00s)
    --- PASS: TestMergeEnvScrub/no_report_and_nothing_scrubbed (0.00s)
    --- PASS: TestMergeEnvScrub/unnamed_entries_are_skipped (0.00s)
    --- PASS: TestMergeEnvScrub/only_unnamed_entries (0.00s)
=== RUN   TestEnvScrubViolationCarriesNoValue
--- PASS: TestEnvScrubViolationCarriesNoValue (0.00s)
=== RUN   TestEnvScrubRanksBelowObservedDenials
=== RUN   TestEnvScrubRanksBelowObservedDenials/file_read_denial_wins
=== RUN   TestEnvScrubRanksBelowObservedDenials/exec_denial_wins
=== RUN   TestEnvScrubRanksBelowObservedDenials/network_denial_wins
=== RUN   TestEnvScrubRanksBelowObservedDenials/unclassified_denial_with_a_target_wins
=== RUN   TestEnvScrubRanksBelowObservedDenials/unclassified_denial_without_a_target_loses
--- PASS: TestEnvScrubRanksBelowObservedDenials (0.00s)
    --- PASS: TestEnvScrubRanksBelowObservedDenials/file_read_denial_wins (0.00s)
    --- PASS: TestEnvScrubRanksBelowObservedDenials/exec_denial_wins (0.00s)
    --- PASS: TestEnvScrubRanksBelowObservedDenials/network_denial_wins (0.00s)
    --- PASS: TestEnvScrubRanksBelowObservedDenials/unclassified_denial_with_a_target_wins (0.00s)
    --- PASS: TestEnvScrubRanksBelowObservedDenials/unclassified_denial_without_a_target_loses (0.00s)
=== RUN   TestEnvScrubOverrideSuggestionNameGate
=== RUN   TestEnvScrubOverrideSuggestionNameGate/AWS_SECRET_ACCESS_KEY
=== RUN   TestEnvScrubOverrideSuggestionNameGate/npm_config_registry
=== RUN   TestEnvScrubOverrideSuggestionNameGate/_PRIVATE
=== RUN   TestEnvScrubOverrideSuggestionNameGate/PATH2
=== RUN   TestEnvScrubOverrideSuggestionNameGate/2FA_TOKEN
=== RUN   TestEnvScrubOverrideSuggestionNameGate/WEIRD/NAME
=== RUN   TestEnvScrubOverrideSuggestionNameGate/WEIRD_NAME
=== RUN   TestEnvScrubOverrideSuggestionNameGate/FOO;ls
=== RUN   TestEnvScrubOverrideSuggestionNameGate/NPM_*
=== RUN   TestEnvScrubOverrideSuggestionNameGate/#00
--- PASS: TestEnvScrubOverrideSuggestionNameGate (0.00s)
    --- PASS: TestEnvScrubOverrideSuggestionNameGate/AWS_SECRET_ACCESS_KEY (0.00s)
    --- PASS: TestEnvScrubOverrideSuggestionNameGate/npm_config_registry (0.00s)
    --- PASS: TestEnvScrubOverrideSuggestionNameGate/_PRIVATE (0.00s)
    --- PASS: TestEnvScrubOverrideSuggestionNameGate/PATH2 (0.00s)
    --- PASS: TestEnvScrubOverrideSuggestionNameGate/2FA_TOKEN (0.00s)
    --- PASS: TestEnvScrubOverrideSuggestionNameGate/WEIRD/NAME (0.00s)
    --- PASS: TestEnvScrubOverrideSuggestionNameGate/WEIRD_NAME (0.00s)
    --- PASS: TestEnvScrubOverrideSuggestionNameGate/FOO;ls (0.00s)
    --- PASS: TestEnvScrubOverrideSuggestionNameGate/NPM_* (0.00s)
    --- PASS: TestEnvScrubOverrideSuggestionNameGate/#00 (0.00s)
=== RUN   TestEnvScrubIsPrimaryWhenOnlyViolation
--- PASS: TestEnvScrubIsPrimaryWhenOnlyViolation (0.00s)
=== RUN   TestEnvScrubOnOutputDerivedReportSuggestsNothing
--- PASS: TestEnvScrubOnOutputDerivedReportSuggestsNothing (0.00s)
=== RUN   TestMergeEnvScrubBackfillsReportIdentity
--- PASS: TestMergeEnvScrubBackfillsReportIdentity (0.00s)
=== RUN   TestIsSecretEnvName
=== RUN   TestIsSecretEnvName/AWS_SECRET_ACCESS_KEY
=== RUN   TestIsSecretEnvName/AWS_ACCESS_KEY_ID
=== RUN   TestIsSecretEnvName/GITHUB_TOKEN
=== RUN   TestIsSecretEnvName/NPM_TOKEN
=== RUN   TestIsSecretEnvName/TWINE_PASSWORD
=== RUN   TestIsSecretEnvName/NODE_AUTH_TOKEN
=== RUN   TestIsSecretEnvName/github_token
=== RUN   TestIsSecretEnvName/GOOGLE_CREDENTIALS
=== RUN   TestIsSecretEnvName/google_credentials
=== RUN   TestIsSecretEnvName/GOOGLE_APPLICATION_CREDENTIALS
=== RUN   TestIsSecretEnvName/AWS_PROFILE
=== RUN   TestIsSecretEnvName/TWINE_USERNAME
=== RUN   TestIsSecretEnvName/AZURE_CLIENT_ID
=== RUN   TestIsSecretEnvName/MY_KEYBOARD_LAYOUT
=== RUN   TestIsSecretEnvName/#00
--- PASS: TestIsSecretEnvName (0.00s)
    --- PASS: TestIsSecretEnvName/AWS_SECRET_ACCESS_KEY (0.00s)
    --- PASS: TestIsSecretEnvName/AWS_ACCESS_KEY_ID (0.00s)
    --- PASS: TestIsSecretEnvName/GITHUB_TOKEN (0.00s)
    --- PASS: TestIsSecretEnvName/NPM_TOKEN (0.00s)
    --- PASS: TestIsSecretEnvName/TWINE_PASSWORD (0.00s)
    --- PASS: TestIsSecretEnvName/NODE_AUTH_TOKEN (0.00s)
    --- PASS: TestIsSecretEnvName/github_token (0.00s)
    --- PASS: TestIsSecretEnvName/GOOGLE_CREDENTIALS (0.00s)
    --- PASS: TestIsSecretEnvName/google_credentials (0.00s)
    --- PASS: TestIsSecretEnvName/GOOGLE_APPLICATION_CREDENTIALS (0.00s)
    --- PASS: TestIsSecretEnvName/AWS_PROFILE (0.00s)
    --- PASS: TestIsSecretEnvName/TWINE_USERNAME (0.00s)
    --- PASS: TestIsSecretEnvName/AZURE_CLIENT_ID (0.00s)
    --- PASS: TestIsSecretEnvName/MY_KEYBOARD_LAYOUT (0.00s)
    --- PASS: TestIsSecretEnvName/#00 (0.00s)
=== RUN   TestNeedsForceToPersist
=== RUN   TestNeedsForceToPersist/nil
=== RUN   TestNeedsForceToPersist/secret_env_name
=== RUN   TestNeedsForceToPersist/credential-file_env_name
=== RUN   TestNeedsForceToPersist/sensitive_path
=== RUN   TestNeedsForceToPersist/plain_path
--- PASS: TestNeedsForceToPersist (0.00s)
    --- PASS: TestNeedsForceToPersist/nil (0.00s)
    --- PASS: TestNeedsForceToPersist/secret_env_name (0.00s)
    --- PASS: TestNeedsForceToPersist/credential-file_env_name (0.00s)
    --- PASS: TestNeedsForceToPersist/sensitive_path (0.00s)
    --- PASS: TestNeedsForceToPersist/plain_path (0.00s)
=== RUN   TestBuildExplanationAdditionalDenialsExcludesScrubs
=== RUN   TestBuildExplanationAdditionalDenialsExcludesScrubs/denial_primary
=== RUN   TestBuildExplanationAdditionalDenialsExcludesScrubs/scrub_primary_counts_every_denial
=== RUN   TestBuildExplanationAdditionalDenialsExcludesScrubs/only_scrubs
--- PASS: TestBuildExplanationAdditionalDenialsExcludesScrubs (0.00s)
    --- PASS: TestBuildExplanationAdditionalDenialsExcludesScrubs/denial_primary (0.00s)
    --- PASS: TestBuildExplanationAdditionalDenialsExcludesScrubs/scrub_primary_counts_every_denial (0.00s)
    --- PASS: TestBuildExplanationAdditionalDenialsExcludesScrubs/only_scrubs (0.00s)
=== RUN   TestOverrideSuggestionSkipsGlobRuleTarget
--- PASS: TestOverrideSuggestionSkipsGlobRuleTarget (0.00s)
=== RUN   TestOverrideSuggestionUsesConcretePath
--- PASS: TestOverrideSuggestionUsesConcretePath (0.00s)
=== RUN   TestOverrideSuggestionPreservesRawTargetCharacters
--- PASS: TestOverrideSuggestionPreservesRawTargetCharacters (0.00s)
=== RUN   TestOverrideSuggestionSkipsControlCharacters
--- PASS: TestOverrideSuggestionSkipsControlCharacters (0.00s)
=== RUN   TestOverrideSuggestionMapsAllSupportedKinds
=== RUN   TestOverrideSuggestionMapsAllSupportedKinds/fs_read
=== RUN   TestOverrideSuggestionMapsAllSupportedKinds/fs_write
=== RUN   TestOverrideSuggestionMapsAllSupportedKinds/fs_delete_or_rename
=== RUN   TestOverrideSuggestionMapsAllSupportedKinds/exec
=== RUN   TestOverrideSuggestionMapsAllSupportedKinds/generic_deny
--- PASS: TestOverrideSuggestionMapsAllSupportedKinds (0.00s)
    --- PASS: TestOverrideSuggestionMapsAllSupportedKinds/fs_read (0.00s)
    --- PASS: TestOverrideSuggestionMapsAllSupportedKinds/fs_write (0.00s)
    --- PASS: TestOverrideSuggestionMapsAllSupportedKinds/fs_delete_or_rename (0.00s)
    --- PASS: TestOverrideSuggestionMapsAllSupportedKinds/exec (0.00s)
    --- PASS: TestOverrideSuggestionMapsAllSupportedKinds/generic_deny (0.00s)
=== RUN   TestPrimaryViolationPrefersConcreteProjectPathOverDefaultNoise
--- PASS: TestPrimaryViolationPrefersConcreteProjectPathOverDefaultNoise (0.00s)
=== RUN   TestPrimaryViolationPrefersNetworkDenialOverNoise
--- PASS: TestPrimaryViolationPrefersNetworkDenialOverNoise (0.00s)
=== RUN   TestPrimaryViolationPrefersLaterViolationOnScoreTie
--- PASS: TestPrimaryViolationPrefersLaterViolationOnScoreTie (0.00s)
=== RUN   TestIsProjectPathRejectsParentRelativeTargets
=== RUN   TestIsProjectPathRejectsParentRelativeTargets/dot
=== RUN   TestIsProjectPathRejectsParentRelativeTargets/dot_slash
=== RUN   TestIsProjectPathRejectsParentRelativeTargets/dotfile
=== RUN   TestIsProjectPathRejectsParentRelativeTargets/parent
=== RUN   TestIsProjectPathRejectsParentRelativeTargets/parent_slash
=== RUN   TestIsProjectPathRejectsParentRelativeTargets/nested_parent
=== RUN   TestIsProjectPathRejectsParentRelativeTargets/dot_slash_parent
--- PASS: TestIsProjectPathRejectsParentRelativeTargets (0.00s)
    --- PASS: TestIsProjectPathRejectsParentRelativeTargets/dot (0.00s)
    --- PASS: TestIsProjectPathRejectsParentRelativeTargets/dot_slash (0.00s)
    --- PASS: TestIsProjectPathRejectsParentRelativeTargets/dotfile (0.00s)
    --- PASS: TestIsProjectPathRejectsParentRelativeTargets/parent (0.00s)
    --- PASS: TestIsProjectPathRejectsParentRelativeTargets/parent_slash (0.00s)
    --- PASS: TestIsProjectPathRejectsParentRelativeTargets/nested_parent (0.00s)
    --- PASS: TestIsProjectPathRejectsParentRelativeTargets/dot_slash_parent (0.00s)
=== RUN   TestIsSensitiveProjectFileRejectsParentRelativeTargets
--- PASS: TestIsSensitiveProjectFileRejectsParentRelativeTargets (0.00s)
=== RUN   TestBuildExplanationStructuredOutput
--- PASS: TestBuildExplanationStructuredOutput (0.00s)
=== RUN   TestBuildExplanationEmptyReport
--- PASS: TestBuildExplanationEmptyReport (0.00s)
=== RUN   TestIsSensitiveProjectTargetExported
--- PASS: TestIsSensitiveProjectTargetExported (0.00s)
=== RUN   TestIsSensitiveProjectTargetGNUPGFiles
--- PASS: TestIsSensitiveProjectTargetGNUPGFiles (0.00s)
=== RUN   TestOutputDerivedReportYieldsNoOverrides
--- PASS: TestOutputDerivedReportYieldsNoOverrides (0.00s)
PASS
ok  	github.com/safedep/pmg/sandbox	0.117s
=== RUN   TestApplyRuntimeOverridesPreset
=== RUN   TestApplyRuntimeOverridesPreset/expands_preset_allowances_into_the_policy
=== RUN   TestApplyRuntimeOverridesPreset/unknown_preset_is_a_warning,_never_fatal
pmg: warning: sandbox preset "does-not-exist" could not be applied: sandbox preset not found: preset does-not-exist
=== RUN   TestApplyRuntimeOverridesPreset/nil_registry_skips_preset_entries
--- PASS: TestApplyRuntimeOverridesPreset (0.00s)
    --- PASS: TestApplyRuntimeOverridesPreset/expands_preset_allowances_into_the_policy (0.00s)
    --- PASS: TestApplyRuntimeOverridesPreset/unknown_preset_is_a_warning,_never_fatal (0.00s)
    --- PASS: TestApplyRuntimeOverridesPreset/nil_registry_skips_preset_entries (0.00s)
=== RUN   TestApplyProjectOverlayWithPresets
--- PASS: TestApplyProjectOverlayWithPresets (0.00s)
=== RUN   TestPresetExpansionEquivalentAcrossEntryPaths
--- PASS: TestPresetExpansionEquivalentAcrossEntryPaths (0.00s)
=== RUN   TestApplyRuntimeOverrides_Read
--- PASS: TestApplyRuntimeOverrides_Read (0.00s)
=== RUN   TestApplyRuntimeOverrides_Write
--- PASS: TestApplyRuntimeOverrides_Write (0.00s)
=== RUN   TestApplyRuntimeOverrides_Exec
--- PASS: TestApplyRuntimeOverrides_Exec (0.00s)
=== RUN   TestApplyRuntimeOverrides_Env
--- PASS: TestApplyRuntimeOverrides_Env (0.00s)
=== RUN   TestScrubEnv_RemovesDeniedKeepsAllowed
--- PASS: TestScrubEnv_RemovesDeniedKeepsAllowed (0.00s)
=== RUN   TestScrubEnv_AllowOverrideUnscrubs
--- PASS: TestScrubEnv_AllowOverrideUnscrubs (0.00s)
=== RUN   TestScrubEnv_ReturnsSortedNames
=== RUN   TestScrubEnv_ReturnsSortedNames/reverse_order
=== RUN   TestScrubEnv_ReturnsSortedNames/interleaved_with_kept_entries
--- PASS: TestScrubEnv_ReturnsSortedNames (0.00s)
    --- PASS: TestScrubEnv_ReturnsSortedNames/reverse_order (0.00s)
    --- PASS: TestScrubEnv_ReturnsSortedNames/interleaved_with_kept_entries (0.00s)
=== RUN   TestScrubEnv_NilEnvPopulatedThenScrubbed
--- PASS: TestScrubEnv_NilEnvPopulatedThenScrubbed (0.00s)
=== RUN   TestApplyRuntimeOverrides_NetConnect
--- PASS: TestApplyRuntimeOverrides_NetConnect (0.00s)
=== RUN   TestApplyRuntimeOverrides_NetBind
--- PASS: TestApplyRuntimeOverrides_NetBind (0.00s)
=== RUN   TestApplyRuntimeOverrides_NetBindPreservesExistingTrue
--- PASS: TestApplyRuntimeOverrides_NetBindPreservesExistingTrue (0.00s)
=== RUN   TestApplyRuntimeOverrides_MultipleOverrides
--- PASS: TestApplyRuntimeOverrides_MultipleOverrides (0.00s)
=== RUN   TestApplyRuntimeOverrides_EmptyOverrides
--- PASS: TestApplyRuntimeOverrides_EmptyOverrides (0.00s)
=== RUN   TestApplyRuntimeOverrides_DenyListsUnmodifiedWhenNoConflict
--- PASS: TestApplyRuntimeOverrides_DenyListsUnmodifiedWhenNoConflict (0.00s)
=== RUN   TestApplyRuntimeOverrides_RemovesExactDenyConflict
--- PASS: TestApplyRuntimeOverrides_RemovesExactDenyConflict (0.00s)
=== RUN   TestApplyRuntimeOverrides_PreservesGlobDenyPatterns
--- PASS: TestApplyRuntimeOverrides_PreservesGlobDenyPatterns (0.00s)
=== RUN   TestApplyRuntimeOverrides_VariableDenyNotRemovedByAbsoluteOverride
--- PASS: TestApplyRuntimeOverrides_VariableDenyNotRemovedByAbsoluteOverride (0.00s)
=== RUN   TestApplyProjectOverlayAppendsEntries
--- PASS: TestApplyProjectOverlayAppendsEntries (0.00s)
=== RUN   TestApplyProjectOverlaySkippedWhenLocked
--- PASS: TestApplyProjectOverlaySkippedWhenLocked (0.00s)
=== RUN   TestApplyProjectOverlayMissingFileIsNoop
--- PASS: TestApplyProjectOverlayMissingFileIsNoop (0.00s)
=== RUN   TestApplyProjectOverlayEmptyArgsNoop
--- PASS: TestApplyProjectOverlayEmptyArgsNoop (0.00s)
=== RUN   TestApplySandboxLockdownRequiresExecutionContext
--- PASS: TestApplySandboxLockdownRequiresExecutionContext (0.01s)
=== RUN   TestApplySandboxRecordsEnvScrub
--- PASS: TestApplySandboxRecordsEnvScrub (0.00s)
=== RUN   TestObserveViolationsCountsObservedViolations
--- PASS: TestObserveViolationsCountsObservedViolations (0.00s)
=== RUN   TestObserveViolationsReturnsZeroWhenNoReport
--- PASS: TestObserveViolationsReturnsZeroWhenNoReport (0.00s)
=== RUN   TestObserveViolationsReturnsZeroOnNilResult
--- PASS: TestObserveViolationsReturnsZeroOnNilResult (0.00s)
=== RUN   TestObserveViolationsCountsEnvScrubsWithoutDriverReport
--- PASS: TestObserveViolationsCountsEnvScrubsWithoutDriverReport (0.00s)
=== RUN   TestObserveViolationsKeepsEnvScrubsWhenDiagnosticsFail
--- PASS: TestObserveViolationsKeepsEnvScrubsWhenDiagnosticsFail (0.00s)
=== RUN   TestObserveViolationsPersistsEnvScrubToCache
--- PASS: TestObserveViolationsPersistsEnvScrubToCache (0.00s)
PASS
ok  	github.com/safedep/pmg/sandbox/executor	0.029s
=== RUN   TestParseBubblewrapDenial
=== RUN   TestParseBubblewrapDenial/read_denied_on_a_relative_path
=== RUN   TestParseBubblewrapDenial/absolute_program_path_is_not_mistaken_for_the_target
=== RUN   TestParseBubblewrapDenial/plain_project_file_with_no_separator_or_leading_dot
=== RUN   TestParseBubblewrapDenial/shell_write_denial_carries_an_extra_line_number_field
=== RUN   TestParseBubblewrapDenial/write_to_a_read_only_bind_mount
=== RUN   TestParseBubblewrapDenial/unicode_quoting,_the_coreutils_default_in_a_UTF-8_locale
=== RUN   TestParseBubblewrapDenial/ascii_quoting,_the_same_tool_under_LC_ALL=C
=== RUN   TestParseBubblewrapDenial/older_gnu_backtick_quoting
=== RUN   TestParseBubblewrapDenial/prose_after_the_path_does_not_displace_it
=== RUN   TestParseBubblewrapDenial/remove_is_a_delete
=== RUN   TestParseBubblewrapDenial/rmdir_words_it_as_a_failure_to_remove
=== RUN   TestParseBubblewrapDenial/move_reports_the_destination_it_could_not_write
=== RUN   TestParseBubblewrapDenial/symlink_creation_is_a_write
=== RUN   TestParseBubblewrapDenial/ownership_change_is_a_write_and_reports_EPERM
=== RUN   TestParseBubblewrapDenial/colon_in_the_path_survives_colon-space_splitting
=== RUN   TestParseBubblewrapDenial/quoting_recovers_a_path_containing_spaces
=== RUN   TestParseBubblewrapDenial/an_extra_context_field_does_not_shift_the_target
=== RUN   TestParseBubblewrapDenial/unlisted_verb_still_yields_the_target
=== RUN   TestParseBubblewrapDenial/bwrap_reported_exec_failure_is_a_trustworthy_ENOENT
=== RUN   TestParseBubblewrapDenial/program_reported_ENOENT_is_ambiguous_and_skipped
=== RUN   TestParseBubblewrapDenial/bwrap_setup_failure_is_not_a_runtime_denial
=== RUN   TestParseBubblewrapDenial/python_inverts_path_and_errno_so_it_is_not_parsed
=== RUN   TestParseBubblewrapDenial/ordinary_package_manager_noise
=== RUN   TestParseBubblewrapDenial/prose_ending_in_an_errno_phrase_is_not_a_path
=== RUN   TestParseBubblewrapDenial/elision_in_narration_is_not_a_path
=== RUN   TestParseBubblewrapDenial/bare_word_after_a_colon_is_not_a_path
=== RUN   TestParseBubblewrapDenial/errno_phrase_with_no_message_before_it
=== RUN   TestParseBubblewrapDenial/blank_line
--- PASS: TestParseBubblewrapDenial (0.00s)
    --- PASS: TestParseBubblewrapDenial/read_denied_on_a_relative_path (0.00s)
    --- PASS: TestParseBubblewrapDenial/absolute_program_path_is_not_mistaken_for_the_target (0.00s)
    --- PASS: TestParseBubblewrapDenial/plain_project_file_with_no_separator_or_leading_dot (0.00s)
    --- PASS: TestParseBubblewrapDenial/shell_write_denial_carries_an_extra_line_number_field (0.00s)
    --- PASS: TestParseBubblewrapDenial/write_to_a_read_only_bind_mount (0.00s)
    --- PASS: TestParseBubblewrapDenial/unicode_quoting,_the_coreutils_default_in_a_UTF-8_locale (0.00s)
    --- PASS: TestParseBubblewrapDenial/ascii_quoting,_the_same_tool_under_LC_ALL=C (0.00s)
    --- PASS: TestParseBubblewrapDenial/older_gnu_backtick_quoting (0.00s)
    --- PASS: TestParseBubblewrapDenial/prose_after_the_path_does_not_displace_it (0.00s)
    --- PASS: TestParseBubblewrapDenial/remove_is_a_delete (0.00s)
    --- PASS: TestParseBubblewrapDenial/rmdir_words_it_as_a_failure_to_remove (0.00s)
    --- PASS: TestParseBubblewrapDenial/move_reports_the_destination_it_could_not_write (0.00s)
    --- PASS: TestParseBubblewrapDenial/symlink_creation_is_a_write (0.00s)
    --- PASS: TestParseBubblewrapDenial/ownership_change_is_a_write_and_reports_EPERM (0.00s)
    --- PASS: TestParseBubblewrapDenial/colon_in_the_path_survives_colon-space_splitting (0.00s)
    --- PASS: TestParseBubblewrapDenial/quoting_recovers_a_path_containing_spaces (0.00s)
    --- PASS: TestParseBubblewrapDenial/an_extra_context_field_does_not_shift_the_target (0.00s)
    --- PASS: TestParseBubblewrapDenial/unlisted_verb_still_yields_the_target (0.00s)
    --- PASS: TestParseBubblewrapDenial/bwrap_reported_exec_failure_is_a_trustworthy_ENOENT (0.00s)
    --- PASS: TestParseBubblewrapDenial/program_reported_ENOENT_is_ambiguous_and_skipped (0.00s)
    --- PASS: TestParseBubblewrapDenial/bwrap_setup_failure_is_not_a_runtime_denial (0.00s)
    --- PASS: TestParseBubblewrapDenial/python_inverts_path_and_errno_so_it_is_not_parsed (0.00s)
    --- PASS: TestParseBubblewrapDenial/ordinary_package_manager_noise (0.00s)
    --- PASS: TestParseBubblewrapDenial/prose_ending_in_an_errno_phrase_is_not_a_path (0.00s)
    --- PASS: TestParseBubblewrapDenial/elision_in_narration_is_not_a_path (0.00s)
    --- PASS: TestParseBubblewrapDenial/bare_word_after_a_colon_is_not_a_path (0.00s)
    --- PASS: TestParseBubblewrapDenial/errno_phrase_with_no_message_before_it (0.00s)
    --- PASS: TestParseBubblewrapDenial/blank_line (0.00s)
=== RUN   TestParseBubblewrapDenialKeepsRawLineAsPrinted
--- PASS: TestParseBubblewrapDenialKeepsRawLineAsPrinted (0.00s)
=== RUN   TestParseBubblewrapDenialNeutralisesTerminalEscapes
--- PASS: TestParseBubblewrapDenialNeutralisesTerminalEscapes (0.00s)
=== RUN   TestParseBubblewrapDenialRejectsControlCharsInTarget
--- PASS: TestParseBubblewrapDenialRejectsControlCharsInTarget (0.00s)
=== RUN   TestParseBubblewrapDenialRejectsOversizedTarget
--- PASS: TestParseBubblewrapDenialRejectsOversizedTarget (0.00s)
=== RUN   TestBubblewrapStderrTapReassemblesLinesAcrossWrites
--- PASS: TestBubblewrapStderrTapReassemblesLinesAcrossWrites (0.00s)
=== RUN   TestBubblewrapStderrTapFlushesUnterminatedLine
--- PASS: TestBubblewrapStderrTapFlushesUnterminatedLine (0.00s)
=== RUN   TestBubblewrapStderrTapDedupesBeforeCapping
--- PASS: TestBubblewrapStderrTapDedupesBeforeCapping (0.00s)
=== RUN   TestBubblewrapStderrTapBoundsDistinctDenials
--- PASS: TestBubblewrapStderrTapBoundsDistinctDenials (0.00s)
=== RUN   TestAttachDiagnosticsPreservesExistingStderr
--- PASS: TestAttachDiagnosticsPreservesExistingStderr (0.00s)
=== RUN   TestAttachDiagnosticsHandlesNilStderr
--- PASS: TestAttachDiagnosticsHandlesNilStderr (0.00s)
=== RUN   TestAttachDiagnosticsReplacesPreviousRunState
--- PASS: TestAttachDiagnosticsReplacesPreviousRunState (0.00s)
=== RUN   TestBestEffortViolation
=== RUN   TestBestEffortViolation/successful_run_reports_nothing
=== RUN   TestBestEffortViolation/execute_never_ran
=== RUN   TestBestEffortViolation/output_holds_no_denial
=== RUN   TestBestEffortViolation/denial_is_reported
--- PASS: TestBestEffortViolation (0.00s)
    --- PASS: TestBestEffortViolation/successful_run_reports_nothing (0.00s)
    --- PASS: TestBestEffortViolation/execute_never_ran (0.00s)
    --- PASS: TestBestEffortViolation/output_holds_no_denial (0.00s)
    --- PASS: TestBestEffortViolation/denial_is_reported (0.00s)
=== RUN   TestExecutionResultReachesBubblewrapReporter
--- PASS: TestExecutionResultReachesBubblewrapReporter (0.00s)
=== RUN   TestBubblewrapStderrTapAbandonsOversizedLine
--- PASS: TestBubblewrapStderrTapAbandonsOversizedLine (0.00s)
=== RUN   TestBestEffortViolationForgedDenialIsNotActionable
--- PASS: TestBestEffortViolationForgedDenialIsNotActionable (0.00s)
=== RUN   TestAttachDiagnosticsPinsMessageLocale
--- PASS: TestAttachDiagnosticsPinsMessageLocale (0.00s)
=== RUN   TestAttachDiagnosticsKeepsInheritedEnvironment
--- PASS: TestAttachDiagnosticsKeepsInheritedEnvironment (0.00s)
=== RUN   TestBubblewrapSandboxCreation
--- PASS: TestBubblewrapSandboxCreation (0.00s)
=== RUN   TestBubblewrapSandboxClose
--- PASS: TestBubblewrapSandboxClose (0.00s)
=== RUN   TestRenderBubblewrap_Golden
=== RUN   TestRenderBubblewrap_Golden/minimal_allow_read_tmp
--- PASS: TestRenderBubblewrap_Golden (0.00s)
    --- PASS: TestRenderBubblewrap_Golden/minimal_allow_read_tmp (0.00s)
=== RUN   TestRenderBubblewrap_NilPolicy
--- PASS: TestRenderBubblewrap_NilPolicy (0.00s)
=== RUN   TestBubblewrapTranslatorBasicTranslation
--- PASS: TestBubblewrapTranslatorBasicTranslation (0.00s)
=== RUN   TestBubblewrapTranslatorFilesystemRules
=== RUN   TestBubblewrapTranslatorFilesystemRules/simple_read-only_path
=== RUN   TestBubblewrapTranslatorFilesystemRules/simple_read-write_path
=== RUN   TestBubblewrapTranslatorFilesystemRules/variable_expansion_in_paths
=== RUN   TestBubblewrapTranslatorFilesystemRules/deny_write_with_read-only_bind
=== RUN   TestBubblewrapTranslatorFilesystemRules/deny_read_masks_file_with_dev_null
=== RUN   TestBubblewrapTranslatorFilesystemRules/deny_read_hides_directory_with_tmpfs
=== RUN   TestBubblewrapTranslatorFilesystemRules/deny_read_globstar_uses_parent_directory_approximation
=== RUN   TestBubblewrapTranslatorFilesystemRules/multiple_paths
--- PASS: TestBubblewrapTranslatorFilesystemRules (0.02s)
    --- PASS: TestBubblewrapTranslatorFilesystemRules/simple_read-only_path (0.00s)
    --- PASS: TestBubblewrapTranslatorFilesystemRules/simple_read-write_path (0.00s)
    --- PASS: TestBubblewrapTranslatorFilesystemRules/variable_expansion_in_paths (0.00s)
    --- PASS: TestBubblewrapTranslatorFilesystemRules/deny_write_with_read-only_bind (0.00s)
    --- PASS: TestBubblewrapTranslatorFilesystemRules/deny_read_masks_file_with_dev_null (0.01s)
    --- PASS: TestBubblewrapTranslatorFilesystemRules/deny_read_hides_directory_with_tmpfs (0.00s)
    --- PASS: TestBubblewrapTranslatorFilesystemRules/deny_read_globstar_uses_parent_directory_approximation (0.00s)
    --- PASS: TestBubblewrapTranslatorFilesystemRules/multiple_paths (0.00s)
=== RUN   TestBubblewrapTranslatorDeviceBindOrdering
--- PASS: TestBubblewrapTranslatorDeviceBindOrdering (0.00s)
=== RUN   TestBubblewrapTranslatorGlobPatterns
=== RUN   TestBubblewrapTranslatorGlobPatterns/glob_pattern_with_*
=== RUN   TestBubblewrapTranslatorGlobPatterns/glob_pattern_with_**_(recursive)
=== RUN   TestBubblewrapTranslatorGlobPatterns/non-existent_glob_pattern
--- PASS: TestBubblewrapTranslatorGlobPatterns (0.01s)
    --- PASS: TestBubblewrapTranslatorGlobPatterns/glob_pattern_with_* (0.00s)
    --- PASS: TestBubblewrapTranslatorGlobPatterns/glob_pattern_with_**_(recursive) (0.00s)
    --- PASS: TestBubblewrapTranslatorGlobPatterns/non-existent_glob_pattern (0.00s)
=== RUN   TestBubblewrapTranslatorNetworkIsolation
=== RUN   TestBubblewrapTranslatorNetworkIsolation/network_allowed_with_allow_rules
=== RUN   TestBubblewrapTranslatorNetworkIsolation/network_isolated_with_deny_all
=== RUN   TestBubblewrapTranslatorNetworkIsolation/network_isolated_by_default_when_no_rules
=== RUN   TestBubblewrapTranslatorNetworkIsolation/network_allowed_when_config_disables_default_isolation
--- PASS: TestBubblewrapTranslatorNetworkIsolation (0.01s)
    --- PASS: TestBubblewrapTranslatorNetworkIsolation/network_allowed_with_allow_rules (0.00s)
    --- PASS: TestBubblewrapTranslatorNetworkIsolation/network_isolated_with_deny_all (0.00s)
    --- PASS: TestBubblewrapTranslatorNetworkIsolation/network_isolated_by_default_when_no_rules (0.00s)
    --- PASS: TestBubblewrapTranslatorNetworkIsolation/network_allowed_when_config_disables_default_isolation (0.00s)
=== RUN   TestBubblewrapTranslatorPTYSupport
=== RUN   TestBubblewrapTranslatorPTYSupport/PTY_disabled_by_default
=== RUN   TestBubblewrapTranslatorPTYSupport/PTY_enabled_when_requested
--- PASS: TestBubblewrapTranslatorPTYSupport (0.00s)
    --- PASS: TestBubblewrapTranslatorPTYSupport/PTY_disabled_by_default (0.00s)
    --- PASS: TestBubblewrapTranslatorPTYSupport/PTY_enabled_when_requested (0.00s)
=== RUN   TestBubblewrapTranslatorMandatoryDenies
--- PASS: TestBubblewrapTranslatorMandatoryDenies (0.00s)
=== RUN   TestBubblewrapTranslatorGitConfigDeny
=== RUN   TestBubblewrapTranslatorGitConfigDeny/git_config_denied_by_default
=== RUN   TestBubblewrapTranslatorGitConfigDeny/git_config_allowed_when_explicitly_set
--- PASS: TestBubblewrapTranslatorGitConfigDeny (0.00s)
    --- PASS: TestBubblewrapTranslatorGitConfigDeny/git_config_denied_by_default (0.00s)
    --- PASS: TestBubblewrapTranslatorGitConfigDeny/git_config_allowed_when_explicitly_set (0.00s)
=== RUN   TestBubblewrapConfigDefaults
--- PASS: TestBubblewrapConfigDefaults (0.00s)
=== RUN   TestBubblewrapConfigEssentialPaths
--- PASS: TestBubblewrapConfigEssentialPaths (0.00s)
=== RUN   TestBubblewrapConfigEssentialDevices
--- PASS: TestBubblewrapConfigEssentialDevices (0.00s)
=== RUN   TestBubblewrapTranslatorProcessDenyWriteRule
=== RUN   TestBubblewrapTranslatorProcessDenyWriteRule/existing_file_is_mounted_read-only
=== RUN   TestBubblewrapTranslatorProcessDenyWriteRule/non-existent_file_is_skipped_to_avoid_creating_empty_files
=== RUN   TestBubblewrapTranslatorProcessDenyWriteRule/existing_directory_is_mounted_read-only
--- PASS: TestBubblewrapTranslatorProcessDenyWriteRule (0.00s)
    --- PASS: TestBubblewrapTranslatorProcessDenyWriteRule/existing_file_is_mounted_read-only (0.00s)
    --- PASS: TestBubblewrapTranslatorProcessDenyWriteRule/non-existent_file_is_skipped_to_avoid_creating_empty_files (0.00s)
    --- PASS: TestBubblewrapTranslatorProcessDenyWriteRule/existing_directory_is_mounted_read-only (0.00s)
=== RUN   TestBubblewrapTranslatorTmpdirSupport
--- PASS: TestBubblewrapTranslatorTmpdirSupport (0.00s)
=== RUN   TestExpandGlobstarPattern
=== RUN   TestExpandGlobstarPattern/simple_globstar
=== RUN   TestExpandGlobstarPattern/globstar_with_depth_limit
=== RUN   TestExpandGlobstarPattern/globstar_with_count_limit
=== RUN   TestExpandGlobstarPattern/non-existent_base_path
--- PASS: TestExpandGlobstarPattern (0.00s)
    --- PASS: TestExpandGlobstarPattern/simple_globstar (0.00s)
    --- PASS: TestExpandGlobstarPattern/globstar_with_depth_limit (0.00s)
    --- PASS: TestExpandGlobstarPattern/globstar_with_count_limit (0.00s)
    --- PASS: TestExpandGlobstarPattern/non-existent_base_path (0.00s)
=== RUN   TestGlobFallbackThreshold
--- PASS: TestGlobFallbackThreshold (0.02s)
=== RUN   TestGlobFallbackThresholdGlobstar
--- PASS: TestGlobFallbackThresholdGlobstar (0.02s)
=== RUN   TestBubblewrapAllowWriteGlobstarBindsParentOnly
--- PASS: TestBubblewrapAllowWriteGlobstarBindsParentOnly (0.00s)
=== RUN   TestGlobNoFallbackSmallPattern
--- PASS: TestGlobNoFallbackSmallPattern (0.00s)
=== RUN   TestTotalArgsLimit
--- PASS: TestTotalArgsLimit (0.01s)
=== RUN   TestExtractParentDir
=== RUN   TestExtractParentDir/double_star_pattern
=== RUN   TestExtractParentDir/single_star_pattern
=== RUN   TestExtractParentDir/middle_glob
=== RUN   TestExtractParentDir/complex_glob
=== RUN   TestExtractParentDir/file-level_glob_with_dot
=== RUN   TestExtractParentDir/file-level_glob_in_CWD
=== RUN   TestExtractParentDir/question_mark_glob
=== RUN   TestExtractParentDir/bracket_glob
=== RUN   TestExtractParentDir/no_glob
=== RUN   TestExtractParentDir/trailing_double_star
=== RUN   TestExtractParentDir/trailing_single_star
--- PASS: TestExtractParentDir (0.00s)
    --- PASS: TestExtractParentDir/double_star_pattern (0.00s)
    --- PASS: TestExtractParentDir/single_star_pattern (0.00s)
    --- PASS: TestExtractParentDir/middle_glob (0.00s)
    --- PASS: TestExtractParentDir/complex_glob (0.00s)
    --- PASS: TestExtractParentDir/file-level_glob_with_dot (0.00s)
    --- PASS: TestExtractParentDir/file-level_glob_in_CWD (0.00s)
    --- PASS: TestExtractParentDir/question_mark_glob (0.00s)
    --- PASS: TestExtractParentDir/bracket_glob (0.00s)
    --- PASS: TestExtractParentDir/no_glob (0.00s)
    --- PASS: TestExtractParentDir/trailing_double_star (0.00s)
    --- PASS: TestExtractParentDir/trailing_single_star (0.00s)
=== RUN   TestExtractGlobstarWriteBaseDir
=== RUN   TestExtractGlobstarWriteBaseDir/suffix_globstar_(profiles)
=== RUN   TestExtractGlobstarWriteBaseDir/in-pattern_globstars
=== RUN   TestExtractGlobstarWriteBaseDir/middle_globstar_with_file_suffix
--- PASS: TestExtractGlobstarWriteBaseDir (0.00s)
    --- PASS: TestExtractGlobstarWriteBaseDir/suffix_globstar_(profiles) (0.00s)
    --- PASS: TestExtractGlobstarWriteBaseDir/in-pattern_globstars (0.00s)
    --- PASS: TestExtractGlobstarWriteBaseDir/middle_globstar_with_file_suffix (0.00s)
=== RUN   TestBubblewrapGlobstarWriteMultiSegmentBind
--- PASS: TestBubblewrapGlobstarWriteMultiSegmentBind (0.00s)
=== RUN   TestBubblewrapMandatoryDenySuppression
=== RUN   TestBubblewrapMandatoryDenySuppression/read-side_opt-out_preserves_real_ro-bind_and_skips_tmpfs_and_/dev/null
=== RUN   TestBubblewrapMandatoryDenySuppression/user_deny_write_preserves_read_for_paths_also_in_allow_read
=== RUN   TestBubblewrapMandatoryDenySuppression/write-side_opt-out_skips_both_tmpfs_and_/dev/null_for_that_path
=== RUN   TestBubblewrapMandatoryDenySuppression/no_opt-out:_tmpfs_fires_for_the_path
--- PASS: TestBubblewrapMandatoryDenySuppression (0.00s)
    --- PASS: TestBubblewrapMandatoryDenySuppression/read-side_opt-out_preserves_real_ro-bind_and_skips_tmpfs_and_/dev/null (0.00s)
    --- PASS: TestBubblewrapMandatoryDenySuppression/user_deny_write_preserves_read_for_paths_also_in_allow_read (0.00s)
    --- PASS: TestBubblewrapMandatoryDenySuppression/write-side_opt-out_skips_both_tmpfs_and_/dev/null_for_that_path (0.00s)
    --- PASS: TestBubblewrapMandatoryDenySuppression/no_opt-out:_tmpfs_fires_for_the_path (0.00s)
=== RUN   TestBubblewrapMandatoryWriteDenySurvivesWritableParent
--- PASS: TestBubblewrapMandatoryWriteDenySurvivesWritableParent (0.00s)
=== RUN   TestNewLandlockABI_FeatureFlags
=== RUN   TestNewLandlockABI_FeatureFlags/version_0
=== RUN   TestNewLandlockABI_FeatureFlags/version_1
=== RUN   TestNewLandlockABI_FeatureFlags/version_2
=== RUN   TestNewLandlockABI_FeatureFlags/version_3
=== RUN   TestNewLandlockABI_FeatureFlags/version_4
=== RUN   TestNewLandlockABI_FeatureFlags/version_5
=== RUN   TestNewLandlockABI_FeatureFlags/version_6
--- PASS: TestNewLandlockABI_FeatureFlags (0.00s)
    --- PASS: TestNewLandlockABI_FeatureFlags/version_0 (0.00s)
    --- PASS: TestNewLandlockABI_FeatureFlags/version_1 (0.00s)
    --- PASS: TestNewLandlockABI_FeatureFlags/version_2 (0.00s)
    --- PASS: TestNewLandlockABI_FeatureFlags/version_3 (0.00s)
    --- PASS: TestNewLandlockABI_FeatureFlags/version_4 (0.00s)
    --- PASS: TestNewLandlockABI_FeatureFlags/version_5 (0.00s)
    --- PASS: TestNewLandlockABI_FeatureFlags/version_6 (0.00s)
=== RUN   TestNewLandlockABI_HighVersion
--- PASS: TestNewLandlockABI_HighVersion (0.00s)
=== RUN   TestNewLandlockABI_NegativeVersion
--- PASS: TestNewLandlockABI_NegativeVersion (0.00s)
=== RUN   TestDetectABI_Integration
--- PASS: TestDetectABI_Integration (0.00s)
=== RUN   TestExtractLandlockViolations
=== RUN   TestExtractLandlockViolations/read_denial_maps_to_fs_read
=== RUN   TestExtractLandlockViolations/write_denial_maps_to_fs_write
=== RUN   TestExtractLandlockViolations/exec_denial_maps_to_exec_regardless_of_access
=== RUN   TestExtractLandlockViolations/execveat_also_maps_to_exec
=== RUN   TestExtractLandlockViolations/operational_events_are_skipped
=== RUN   TestExtractLandlockViolations/identical_kind_and_target_deduplicated
=== RUN   TestExtractLandlockViolations/rule_target_populated_from_rule_path
=== RUN   TestExtractLandlockViolations/connect_denial_maps_to_network_connect
=== RUN   TestExtractLandlockViolations/connect_and_sendto_denials_to_one_target_deduplicate
=== RUN   TestExtractLandlockViolations/unknown_syscall_maps_to_generic_deny
=== RUN   TestExtractLandlockViolations/same_target_different_kind_kept
--- PASS: TestExtractLandlockViolations (0.00s)
    --- PASS: TestExtractLandlockViolations/read_denial_maps_to_fs_read (0.00s)
    --- PASS: TestExtractLandlockViolations/write_denial_maps_to_fs_write (0.00s)
    --- PASS: TestExtractLandlockViolations/exec_denial_maps_to_exec_regardless_of_access (0.00s)
    --- PASS: TestExtractLandlockViolations/execveat_also_maps_to_exec (0.00s)
    --- PASS: TestExtractLandlockViolations/operational_events_are_skipped (0.00s)
    --- PASS: TestExtractLandlockViolations/identical_kind_and_target_deduplicated (0.00s)
    --- PASS: TestExtractLandlockViolations/rule_target_populated_from_rule_path (0.00s)
    --- PASS: TestExtractLandlockViolations/connect_denial_maps_to_network_connect (0.00s)
    --- PASS: TestExtractLandlockViolations/connect_and_sendto_denials_to_one_target_deduplicate (0.00s)
    --- PASS: TestExtractLandlockViolations/unknown_syscall_maps_to_generic_deny (0.00s)
    --- PASS: TestExtractLandlockViolations/same_target_different_kind_kept (0.00s)
=== RUN   TestCaptureAuditEvents
--- PASS: TestCaptureAuditEvents (0.00s)
=== RUN   TestCaptureAuditEventsBounded
--- PASS: TestCaptureAuditEventsBounded (0.00s)
=== RUN   TestCaptureAuditEventsDedupesDenials
--- PASS: TestCaptureAuditEventsDedupesDenials (0.00s)
=== RUN   TestDenyAccessLabelReportsFiredRule
--- PASS: TestDenyAccessLabelReportsFiredRule (0.00s)
=== RUN   TestBestEffortViolationNilOnSuccess
--- PASS: TestBestEffortViolationNilOnSuccess (0.00s)
=== RUN   TestBestEffortViolationNilWithoutExecute
--- PASS: TestBestEffortViolationNilWithoutExecute (0.00s)
=== RUN   TestBestEffortViolationNilWithoutDenials
--- PASS: TestBestEffortViolationNilWithoutDenials (0.00s)
=== RUN   TestBestEffortViolationSocketFlow
--- PASS: TestBestEffortViolationSocketFlow (0.00s)
=== RUN   TestBestEffortViolationHelperNeverConnected
--- PASS: TestBestEffortViolationHelperNeverConnected (2.01s)
=== RUN   TestReadLandlockPolicyFromFile
--- PASS: TestReadLandlockPolicyFromFile (0.00s)
=== RUN   TestReadLandlockPolicyFromFile_Invalid
=== RUN   TestReadLandlockPolicyFromFile_Invalid/invalid_JSON
=== RUN   TestReadLandlockPolicyFromFile_Invalid/empty_command
=== RUN   TestReadLandlockPolicyFromFile_Invalid/empty_input
--- PASS: TestReadLandlockPolicyFromFile_Invalid (0.00s)
    --- PASS: TestReadLandlockPolicyFromFile_Invalid/invalid_JSON (0.00s)
    --- PASS: TestReadLandlockPolicyFromFile_Invalid/empty_command (0.00s)
    --- PASS: TestReadLandlockPolicyFromFile_Invalid/empty_input (0.00s)
=== RUN   TestReadLandlockPolicyFromFile_EmptyPath
--- PASS: TestReadLandlockPolicyFromFile_EmptyPath (0.00s)
=== RUN   TestReadLandlockPolicyFromFile_NonexistentFile
--- PASS: TestReadLandlockPolicyFromFile_NonexistentFile (0.00s)
=== RUN   TestLandlockBuildCloneflags_Default
--- PASS: TestLandlockBuildCloneflags_Default (0.00s)
=== RUN   TestLandlockBuildCloneflags_SkipPID
--- PASS: TestLandlockBuildCloneflags_SkipPID (0.00s)
=== RUN   TestLandlockBuildCloneflags_SkipIPC
--- PASS: TestLandlockBuildCloneflags_SkipIPC (0.00s)
=== RUN   TestLandlockBuildCloneflags_SkipBoth
--- PASS: TestLandlockBuildCloneflags_SkipBoth (0.00s)
=== RUN   TestLandlockSandbox_Name
--- PASS: TestLandlockSandbox_Name (0.00s)
=== RUN   TestLandlockSandbox_IsAvailable_True
--- PASS: TestLandlockSandbox_IsAvailable_True (0.00s)
=== RUN   TestLandlockSandbox_IsAvailable_False
--- PASS: TestLandlockSandbox_IsAvailable_False (0.00s)
=== RUN   TestLandlockSandbox_Close
--- PASS: TestLandlockSandbox_Close (0.00s)
=== RUN   TestLandlockSandbox_Close_CleansUpResources
--- PASS: TestLandlockSandbox_Close_CleansUpResources (0.00s)
=== RUN   TestLandlockSandbox_Execute_RewiresCmd
--- PASS: TestLandlockSandbox_Execute_RewiresCmd (0.00s)
=== RUN   TestLandlockSandbox_Execute_PolicySerialized
--- PASS: TestLandlockSandbox_Execute_PolicySerialized (0.00s)
=== RUN   TestRenderLandlock_Golden
=== RUN   TestRenderLandlock_Golden/minimal_allow_read_tmp
--- PASS: TestRenderLandlock_Golden (0.00s)
    --- PASS: TestRenderLandlock_Golden/minimal_allow_read_tmp (0.00s)
=== RUN   TestRenderLandlock_NilPolicy
--- PASS: TestRenderLandlock_NilPolicy (0.00s)
=== RUN   TestSeccompStructSizes
=== RUN   TestSeccompStructSizes/seccompData
=== RUN   TestSeccompStructSizes/seccompNotification
=== RUN   TestSeccompStructSizes/seccompNotifResp
--- PASS: TestSeccompStructSizes (0.00s)
    --- PASS: TestSeccompStructSizes/seccompData (0.00s)
    --- PASS: TestSeccompStructSizes/seccompNotification (0.00s)
    --- PASS: TestSeccompStructSizes/seccompNotifResp (0.00s)
=== RUN   TestLandlockBuildNotifyFilter
=== RUN   TestLandlockBuildNotifyFilter/no_syscalls
=== RUN   TestLandlockBuildNotifyFilter/exec_only
=== RUN   TestLandlockBuildNotifyFilter/exec_+_open
--- PASS: TestLandlockBuildNotifyFilter (0.00s)
    --- PASS: TestLandlockBuildNotifyFilter/no_syscalls (0.00s)
    --- PASS: TestLandlockBuildNotifyFilter/exec_only (0.00s)
    --- PASS: TestLandlockBuildNotifyFilter/exec_+_open (0.00s)
=== RUN   TestLandlockBuildNotifyFilter_InstructionTypes
--- PASS: TestLandlockBuildNotifyFilter_InstructionTypes (0.00s)
=== RUN   TestLandlockNotifySyscalls
=== RUN   TestLandlockNotifySyscalls/exec_always
=== RUN   TestLandlockNotifySyscalls/open_when_deny_paths_exist
=== RUN   TestLandlockNotifySyscalls/network_under_lockdown
=== RUN   TestLandlockNotifySyscalls/no_network_without_lockdown
--- PASS: TestLandlockNotifySyscalls (0.00s)
    --- PASS: TestLandlockNotifySyscalls/exec_always (0.00s)
    --- PASS: TestLandlockNotifySyscalls/open_when_deny_paths_exist (0.00s)
    --- PASS: TestLandlockNotifySyscalls/network_under_lockdown (0.00s)
    --- PASS: TestLandlockNotifySyscalls/no_network_without_lockdown (0.00s)
=== RUN   TestDenyMode_Values
--- PASS: TestDenyMode_Values (0.00s)
=== RUN   TestWriteAuditEvent
--- PASS: TestWriteAuditEvent (0.00s)
=== RUN   TestWriteAuditEvent_Omitempty
--- PASS: TestWriteAuditEvent_Omitempty (0.00s)
=== RUN   TestIsPathDenied_DenyRead
--- PASS: TestIsPathDenied_DenyRead (0.00s)
=== RUN   TestIsPathDenied_DenyWrite
--- PASS: TestIsPathDenied_DenyWrite (0.00s)
=== RUN   TestIsPathDenied_DenyBoth
--- PASS: TestIsPathDenied_DenyBoth (0.00s)
=== RUN   TestIsPathDenied_ExactMatch
--- PASS: TestIsPathDenied_ExactMatch (0.00s)
=== RUN   TestIsPathDenied_NoPartialMatch
--- PASS: TestIsPathDenied_NoPartialMatch (0.00s)
=== RUN   TestIsPathDenied_DirectoryPrefix
--- PASS: TestIsPathDenied_DirectoryPrefix (0.00s)
=== RUN   TestIsPathDenied_DirectoryWithoutTrailingSlash
--- PASS: TestIsPathDenied_DirectoryWithoutTrailingSlash (0.00s)
=== RUN   TestIsPathDenied_NoMatch
--- PASS: TestIsPathDenied_NoMatch (0.00s)
=== RUN   TestIsExecDenied_Match
--- PASS: TestIsExecDenied_Match (0.00s)
=== RUN   TestIsExecDenied_NoMatch
--- PASS: TestIsExecDenied_NoMatch (0.00s)
=== RUN   TestIsExecDenied_DirectoryPrefix
--- PASS: TestIsExecDenied_DirectoryPrefix (0.00s)
=== RUN   TestReadPathFromMem
--- PASS: TestReadPathFromMem (0.00s)
=== RUN   TestReadPathFromMem_Offset
--- PASS: TestReadPathFromMem_Offset (0.00s)
=== RUN   TestResolveNotifPath_Absolute
--- PASS: TestResolveNotifPath_Absolute (0.00s)
=== RUN   TestResolveNotifPath_AT_FDCWD
--- PASS: TestResolveNotifPath_AT_FDCWD (0.00s)
=== RUN   TestDirfdFromArgs
=== RUN   TestDirfdFromArgs/AT_FDCWD_32-bit
=== RUN   TestDirfdFromArgs/AT_FDCWD_64-bit
=== RUN   TestDirfdFromArgs/regular_fd_3
=== RUN   TestDirfdFromArgs/regular_fd_0
--- PASS: TestDirfdFromArgs (0.00s)
    --- PASS: TestDirfdFromArgs/AT_FDCWD_32-bit (0.00s)
    --- PASS: TestDirfdFromArgs/AT_FDCWD_64-bit (0.00s)
    --- PASS: TestDirfdFromArgs/regular_fd_3 (0.00s)
    --- PASS: TestDirfdFromArgs/regular_fd_0 (0.00s)
=== RUN   TestAllowOutbound
=== RUN   TestAllowOutbound/lockdown_off_allows_everything
=== RUN   TestAllowOutbound/unix_family_allowed_under_lockdown
=== RUN   TestAllowOutbound/netlink_allowed_under_lockdown
=== RUN   TestAllowOutbound/vsock_denied_under_lockdown
=== RUN   TestAllowOutbound/proxy_port_on_loopback_allowed
=== RUN   TestAllowOutbound/proxy_port_on_::1_allowed
=== RUN   TestAllowOutbound/v4-mapped_v6_loopback_to_proxy_allowed
=== RUN   TestAllowOutbound/other_loopback_port_denied_without_bind
=== RUN   TestAllowOutbound/other_loopback_port_allowed_with_bind
=== RUN   TestAllowOutbound/loopback_dns_denied_without_direct_dns
=== RUN   TestAllowOutbound/loopback_dns_allowed_with_direct_dns
=== RUN   TestAllowOutbound/remote_to_proxy_port_still_denied
=== RUN   TestAllowOutbound/remote_https_denied
=== RUN   TestAllowOutbound/remote_v6_denied
=== RUN   TestAllowOutbound/remote_dns_denied_by_default
=== RUN   TestAllowOutbound/remote_dns_allowed_with_direct_dns
=== RUN   TestAllowOutbound/render-time_policy_denies_proxy-shaped_traffic
--- PASS: TestAllowOutbound (0.00s)
    --- PASS: TestAllowOutbound/lockdown_off_allows_everything (0.00s)
    --- PASS: TestAllowOutbound/unix_family_allowed_under_lockdown (0.00s)
    --- PASS: TestAllowOutbound/netlink_allowed_under_lockdown (0.00s)
    --- PASS: TestAllowOutbound/vsock_denied_under_lockdown (0.00s)
    --- PASS: TestAllowOutbound/proxy_port_on_loopback_allowed (0.00s)
    --- PASS: TestAllowOutbound/proxy_port_on_::1_allowed (0.00s)
    --- PASS: TestAllowOutbound/v4-mapped_v6_loopback_to_proxy_allowed (0.00s)
    --- PASS: TestAllowOutbound/other_loopback_port_denied_without_bind (0.00s)
    --- PASS: TestAllowOutbound/other_loopback_port_allowed_with_bind (0.00s)
    --- PASS: TestAllowOutbound/loopback_dns_denied_without_direct_dns (0.00s)
    --- PASS: TestAllowOutbound/loopback_dns_allowed_with_direct_dns (0.00s)
    --- PASS: TestAllowOutbound/remote_to_proxy_port_still_denied (0.00s)
    --- PASS: TestAllowOutbound/remote_https_denied (0.00s)
    --- PASS: TestAllowOutbound/remote_v6_denied (0.00s)
    --- PASS: TestAllowOutbound/remote_dns_denied_by_default (0.00s)
    --- PASS: TestAllowOutbound/remote_dns_allowed_with_direct_dns (0.00s)
    --- PASS: TestAllowOutbound/render-time_policy_denies_proxy-shaped_traffic (0.00s)
=== RUN   TestReadNetPeer
=== RUN   TestReadNetPeer/ipv4_loopback
=== RUN   TestReadNetPeer/ipv6_remote
=== RUN   TestReadNetPeer/v4-mapped_v6_unmapped_on_read
=== RUN   TestReadNetPeer/short_sockaddr_in_fails
=== RUN   TestReadNetPeer/short_sockaddr_in6_fails
=== RUN   TestReadNetPeer/non-inet_family_parses_family_only
--- PASS: TestReadNetPeer (0.00s)
    --- PASS: TestReadNetPeer/ipv4_loopback (0.00s)
    --- PASS: TestReadNetPeer/ipv6_remote (0.00s)
    --- PASS: TestReadNetPeer/v4-mapped_v6_unmapped_on_read (0.00s)
    --- PASS: TestReadNetPeer/short_sockaddr_in_fails (0.00s)
    --- PASS: TestReadNetPeer/short_sockaddr_in6_fails (0.00s)
    --- PASS: TestReadNetPeer/non-inet_family_parses_family_only (0.00s)
=== RUN   TestReadNetPeer_UnreadableMemFails
--- PASS: TestReadNetPeer_UnreadableMemFails (0.00s)
=== RUN   TestNetSockaddrAddr
=== RUN   TestNetSockaddrAddr/connect_exposes_args_directly
=== RUN   TestNetSockaddrAddr/connected_sendto_has_no_destination
=== RUN   TestNetSockaddrAddr/unconnected_sendto_exposes_args
=== RUN   TestNetSockaddrAddr/sendmsg_chases_msghdr
=== RUN   TestNetSockaddrAddr/sendmsg_with_no_name_has_no_destination
=== RUN   TestNetSockaddrAddr/sendmsg_with_unreadable_memory_is_a_policy_failure
--- PASS: TestNetSockaddrAddr (0.00s)
    --- PASS: TestNetSockaddrAddr/connect_exposes_args_directly (0.00s)
    --- PASS: TestNetSockaddrAddr/connected_sendto_has_no_destination (0.00s)
    --- PASS: TestNetSockaddrAddr/unconnected_sendto_exposes_args (0.00s)
    --- PASS: TestNetSockaddrAddr/sendmsg_chases_msghdr (0.00s)
    --- PASS: TestNetSockaddrAddr/sendmsg_with_no_name_has_no_destination (0.00s)
    --- PASS: TestNetSockaddrAddr/sendmsg_with_unreadable_memory_is_a_policy_failure (0.00s)
=== RUN   TestMemFdForOpensFreshFdPerCall
--- PASS: TestMemFdForOpensFreshFdPerCall (0.00s)
=== RUN   TestClassifyOpenFlags_Openat
=== RUN   TestClassifyOpenFlags_Openat/O_RDONLY
=== RUN   TestClassifyOpenFlags_Openat/O_WRONLY
=== RUN   TestClassifyOpenFlags_Openat/O_RDWR
=== RUN   TestClassifyOpenFlags_Openat/O_WRONLY|O_CREAT
--- PASS: TestClassifyOpenFlags_Openat (0.00s)
    --- PASS: TestClassifyOpenFlags_Openat/O_RDONLY (0.00s)
    --- PASS: TestClassifyOpenFlags_Openat/O_WRONLY (0.00s)
    --- PASS: TestClassifyOpenFlags_Openat/O_RDWR (0.00s)
    --- PASS: TestClassifyOpenFlags_Openat/O_WRONLY|O_CREAT (0.00s)
=== RUN   TestLandlockTranslatePolicy_AllowRead
=== RUN   TestLandlockTranslatePolicy_AllowRead/single_path
=== RUN   TestLandlockTranslatePolicy_AllowRead/multiple_paths
--- PASS: TestLandlockTranslatePolicy_AllowRead (0.00s)
    --- PASS: TestLandlockTranslatePolicy_AllowRead/single_path (0.00s)
    --- PASS: TestLandlockTranslatePolicy_AllowRead/multiple_paths (0.00s)
=== RUN   TestLandlockTranslatePolicy_AllowWrite
=== RUN   TestLandlockTranslatePolicy_AllowWrite/V1_-_no_Refer,_no_Truncate
=== RUN   TestLandlockTranslatePolicy_AllowWrite/V2_-_has_Refer,_no_Truncate
=== RUN   TestLandlockTranslatePolicy_AllowWrite/V3_-_has_Refer_and_Truncate
--- PASS: TestLandlockTranslatePolicy_AllowWrite (0.00s)
    --- PASS: TestLandlockTranslatePolicy_AllowWrite/V1_-_no_Refer,_no_Truncate (0.00s)
    --- PASS: TestLandlockTranslatePolicy_AllowWrite/V2_-_has_Refer,_no_Truncate (0.00s)
    --- PASS: TestLandlockTranslatePolicy_AllowWrite/V3_-_has_Refer_and_Truncate (0.00s)
=== RUN   TestLandlockTranslatePolicy_AllowExec
--- PASS: TestLandlockTranslatePolicy_AllowExec (0.00s)
=== RUN   TestLandlockTranslatePolicy_DenyRead
--- PASS: TestLandlockTranslatePolicy_DenyRead (0.00s)
=== RUN   TestLandlockTranslatePolicy_DenyWrite
--- PASS: TestLandlockTranslatePolicy_DenyWrite (0.01s)
=== RUN   TestLandlockTranslatePolicy_DenyWriteSkippedWhenNotWritable
--- PASS: TestLandlockTranslatePolicy_DenyWriteSkippedWhenNotWritable (0.00s)
=== RUN   TestLandlockTranslatePolicy_DenyExec
--- PASS: TestLandlockTranslatePolicy_DenyExec (0.00s)
=== RUN   TestLandlockTranslatePolicy_MandatoryDenies
--- PASS: TestLandlockTranslatePolicy_MandatoryDenies (0.00s)
=== RUN   TestLandlockTranslatePolicy_AllowReadSuppression
--- PASS: TestLandlockTranslatePolicy_AllowReadSuppression (0.00s)
=== RUN   TestLandlockTranslatePolicy_ImplicitRules
--- PASS: TestLandlockTranslatePolicy_ImplicitRules (0.00s)
=== RUN   TestLandlockTranslatePolicy_AllowPTY_True
--- PASS: TestLandlockTranslatePolicy_AllowPTY_True (0.00s)
=== RUN   TestLandlockTranslatePolicy_AllowPTY_Nil
--- PASS: TestLandlockTranslatePolicy_AllowPTY_Nil (0.00s)
=== RUN   TestLandlockTranslatePolicy_ProcExplicitAllow
--- PASS: TestLandlockTranslatePolicy_ProcExplicitAllow (0.00s)
=== RUN   TestLandlockTranslatePolicy_ProcSelfOnly
--- PASS: TestLandlockTranslatePolicy_ProcSelfOnly (0.00s)
=== RUN   TestLandlockTranslatePolicy_ProcDenyDropped
--- PASS: TestLandlockTranslatePolicy_ProcDenyDropped (0.00s)
=== RUN   TestLandlockTranslatePolicy_AllowGitConfig_Nil
--- PASS: TestLandlockTranslatePolicy_AllowGitConfig_Nil (0.00s)
=== RUN   TestLandlockTranslatePolicy_AllowGitConfig_True
--- PASS: TestLandlockTranslatePolicy_AllowGitConfig_True (0.00s)
=== RUN   TestLandlockPolicyExplicitlyAllowsProc
=== RUN   TestLandlockPolicyExplicitlyAllowsProc/no_proc_paths
=== RUN   TestLandlockPolicyExplicitlyAllowsProc//proc/self_only
=== RUN   TestLandlockPolicyExplicitlyAllowsProc//proc/self/status
=== RUN   TestLandlockPolicyExplicitlyAllowsProc//proc/cpuinfo_triggers
=== RUN   TestLandlockPolicyExplicitlyAllowsProc//proc/1/status_triggers
=== RUN   TestLandlockPolicyExplicitlyAllowsProc//proc_in_write_paths_triggers
=== RUN   TestLandlockPolicyExplicitlyAllowsProc//proc_alone_triggers
--- PASS: TestLandlockPolicyExplicitlyAllowsProc (0.00s)
    --- PASS: TestLandlockPolicyExplicitlyAllowsProc/no_proc_paths (0.00s)
    --- PASS: TestLandlockPolicyExplicitlyAllowsProc//proc/self_only (0.00s)
    --- PASS: TestLandlockPolicyExplicitlyAllowsProc//proc/self/status (0.00s)
    --- PASS: TestLandlockPolicyExplicitlyAllowsProc//proc/cpuinfo_triggers (0.00s)
    --- PASS: TestLandlockPolicyExplicitlyAllowsProc//proc/1/status_triggers (0.00s)
    --- PASS: TestLandlockPolicyExplicitlyAllowsProc//proc_in_write_paths_triggers (0.00s)
    --- PASS: TestLandlockPolicyExplicitlyAllowsProc//proc_alone_triggers (0.00s)
=== RUN   TestLandlockTranslatePolicy_GitPresetShapeKeepsConfigWriteDeny
--- PASS: TestLandlockTranslatePolicy_GitPresetShapeKeepsConfigWriteDeny (0.00s)
=== RUN   TestLandlockTranslateNetwork
=== RUN   TestLandlockTranslateNetwork/off_without_flag
=== RUN   TestLandlockTranslateNetwork/off_explicitly_false
=== RUN   TestLandlockTranslateNetwork/lockdown_without_runtime_stays_fail_closed
=== RUN   TestLandlockTranslateNetwork/lockdown_propagates_runtime_proxy_port_and_flags
=== RUN   TestLandlockTranslateNetwork/lockdown_rejects_non-loopback_proxy
=== RUN   TestLandlockTranslateNetwork/lockdown_rejects_malformed_proxy_addr
--- PASS: TestLandlockTranslateNetwork (0.00s)
    --- PASS: TestLandlockTranslateNetwork/off_without_flag (0.00s)
    --- PASS: TestLandlockTranslateNetwork/off_explicitly_false (0.00s)
    --- PASS: TestLandlockTranslateNetwork/lockdown_without_runtime_stays_fail_closed (0.00s)
    --- PASS: TestLandlockTranslateNetwork/lockdown_propagates_runtime_proxy_port_and_flags (0.00s)
    --- PASS: TestLandlockTranslateNetwork/lockdown_rejects_non-loopback_proxy (0.00s)
    --- PASS: TestLandlockTranslateNetwork/lockdown_rejects_malformed_proxy_addr (0.00s)
=== RUN   TestLandlockTranslatePolicy_NetworkLockdown
--- PASS: TestLandlockTranslatePolicy_NetworkLockdown (0.00s)
=== RUN   TestLandlockTranslatePolicy_DenyCoveredAllowRulesDropped
--- PASS: TestLandlockTranslatePolicy_DenyCoveredAllowRulesDropped (0.00s)
=== RUN   TestLandlockMaskDeniedAccess
=== RUN   TestLandlockMaskDeniedAccess/read_deny_strips_read_access
=== RUN   TestLandlockMaskDeniedAccess/write_deny_leaves_read_access_intact
=== RUN   TestLandlockMaskDeniedAccess/write_deny_masks_only_write_bits_off_mixed_rule
=== RUN   TestLandlockMaskDeniedAccess/read_deny_masks_only_read_bits_off_mixed_rule
=== RUN   TestLandlockMaskDeniedAccess/unrelated_path_survives
=== RUN   TestLandlockMaskDeniedAccess/deny_beneath_allow_path_does_not_mask_the_allow
--- PASS: TestLandlockMaskDeniedAccess (0.00s)
    --- PASS: TestLandlockMaskDeniedAccess/read_deny_strips_read_access (0.00s)
    --- PASS: TestLandlockMaskDeniedAccess/write_deny_leaves_read_access_intact (0.00s)
    --- PASS: TestLandlockMaskDeniedAccess/write_deny_masks_only_write_bits_off_mixed_rule (0.00s)
    --- PASS: TestLandlockMaskDeniedAccess/read_deny_masks_only_read_bits_off_mixed_rule (0.00s)
    --- PASS: TestLandlockMaskDeniedAccess/unrelated_path_survives (0.00s)
    --- PASS: TestLandlockMaskDeniedAccess/deny_beneath_allow_path_does_not_mask_the_allow (0.00s)
=== RUN   TestBubblewrapRejectsNetworkViaProxyOnly
--- PASS: TestBubblewrapRejectsNetworkViaProxyOnly (0.00s)
=== RUN   TestLandlockLockdownFailsClosedWithoutProxy
--- PASS: TestLandlockLockdownFailsClosedWithoutProxy (0.00s)
=== RUN   TestLandlockLockdownRejectsNonLoopbackProxy
--- PASS: TestLandlockLockdownRejectsNonLoopbackProxy (0.00s)
=== RUN   TestLandlockLockdownAcceptedWithProxy
--- PASS: TestLandlockLockdownAcceptedWithProxy (0.00s)
=== RUN   TestAppArmorProbe
=== RUN   TestAppArmorProbe/ok_unrestricted
=== RUN   TestAppArmorProbe/warn_restricted
=== RUN   TestAppArmorProbe/skip_missing
--- PASS: TestAppArmorProbe (0.00s)
    --- PASS: TestAppArmorProbe/ok_unrestricted (0.00s)
    --- PASS: TestAppArmorProbe/warn_restricted (0.00s)
    --- PASS: TestAppArmorProbe/skip_missing (0.00s)
=== RUN   TestBwrapProbe
=== RUN   TestBwrapProbe/ok
=== RUN   TestBwrapProbe/not_in_path
=== RUN   TestBwrapProbe/version_failed
--- PASS: TestBwrapProbe (0.00s)
    --- PASS: TestBwrapProbe/ok (0.00s)
    --- PASS: TestBwrapProbe/not_in_path (0.00s)
    --- PASS: TestBwrapProbe/version_failed (0.00s)
=== RUN   TestRunCanary
=== RUN   TestRunCanary/ok_blocks_read
=== RUN   TestRunCanary/ok_masks_read
=== RUN   TestRunCanary/fail_did_not_block
=== RUN   TestRunCanary/skip_not_available
=== RUN   TestRunCanary/fail_constructor_error
=== RUN   TestRunCanary/fail_execute_error
--- PASS: TestRunCanary (0.01s)
    --- PASS: TestRunCanary/ok_blocks_read (0.00s)
    --- PASS: TestRunCanary/ok_masks_read (0.00s)
    --- PASS: TestRunCanary/fail_did_not_block (0.00s)
    --- PASS: TestRunCanary/skip_not_available (0.00s)
    --- PASS: TestRunCanary/fail_constructor_error (0.00s)
    --- PASS: TestRunCanary/fail_execute_error (0.00s)
=== RUN   TestDenyAllCanaryPolicy
--- PASS: TestDenyAllCanaryPolicy (0.00s)
=== RUN   TestDriverInstallFix_BubblewrapIsDistroNeutral
--- PASS: TestDriverInstallFix_BubblewrapIsDistroNeutral (0.00s)
=== RUN   TestDefaultProbes_NotEmpty
--- PASS: TestDefaultProbes_NotEmpty (0.00s)
=== RUN   TestLandlockProbe
=== RUN   TestLandlockProbe/ok_latest
=== RUN   TestLandlockProbe/warn_low_abi
=== RUN   TestLandlockProbe/fail_zero
=== RUN   TestLandlockProbe/fail_error
--- PASS: TestLandlockProbe (0.00s)
    --- PASS: TestLandlockProbe/ok_latest (0.00s)
    --- PASS: TestLandlockProbe/warn_low_abi (0.00s)
    --- PASS: TestLandlockProbe/fail_zero (0.00s)
    --- PASS: TestLandlockProbe/fail_error (0.00s)
=== RUN   TestSummarizeViolation
--- PASS: TestSummarizeViolation (0.00s)
PASS
ok  	github.com/safedep/pmg/sandbox/platform	2.179s
=== RUN   TestGetMandatoryDenyPatterns_NoAllowList
=== RUN   TestGetMandatoryDenyPatterns_NoAllowList/blocks_dangerous_file_globs_on_both_sides
=== RUN   TestGetMandatoryDenyPatterns_NoAllowList/blocks_git_hooks_unconditionally_on_both_sides
=== RUN   TestGetMandatoryDenyPatterns_NoAllowList/blocks_git_config_when_AllowGitConfig_is_false
=== RUN   TestGetMandatoryDenyPatterns_NoAllowList/omits_git_config_when_AllowGitConfig_is_true
=== RUN   TestGetMandatoryDenyPatterns_NoAllowList/includes_CWD-absolute_and_HOME-absolute_forms
=== RUN   TestGetMandatoryDenyPatterns_NoAllowList/does_not_use_global_globs_for_git_operations
--- PASS: TestGetMandatoryDenyPatterns_NoAllowList (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_NoAllowList/blocks_dangerous_file_globs_on_both_sides (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_NoAllowList/blocks_git_hooks_unconditionally_on_both_sides (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_NoAllowList/blocks_git_config_when_AllowGitConfig_is_false (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_NoAllowList/omits_git_config_when_AllowGitConfig_is_true (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_NoAllowList/includes_CWD-absolute_and_HOME-absolute_forms (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_NoAllowList/does_not_use_global_globs_for_git_operations (0.00s)
=== RUN   TestGetMandatoryDenyPatterns_Suppression
=== RUN   TestGetMandatoryDenyPatterns_Suppression/CWD-absolute_form_suppresses_CWD_form_and_glob_form_on_same_direction
=== RUN   TestGetMandatoryDenyPatterns_Suppression/HOME-absolute_form_suppresses_HOME_form_and_glob_form_on_same_direction
=== RUN   TestGetMandatoryDenyPatterns_Suppression/glob_form_suppressed_only_when_listed
=== RUN   TestGetMandatoryDenyPatterns_Suppression/read-side_suppression_does_not_affect_write_side
=== RUN   TestGetMandatoryDenyPatterns_Suppression/write-side_suppression_does_not_affect_read_side
=== RUN   TestGetMandatoryDenyPatterns_Suppression/broad_glob_does_NOT_suppress
=== RUN   TestGetMandatoryDenyPatterns_Suppression/relative_path_in_allow_list_does_NOT_suppress_absolute_form
=== RUN   TestGetMandatoryDenyPatterns_Suppression/git_config_CWD_form_suppressible_via_allow_write
=== RUN   TestGetMandatoryDenyPatterns_Suppression/git_hooks_NEVER_suppressed
=== RUN   TestGetMandatoryDenyPatterns_Suppression/multiple_suppressions_accumulate
--- PASS: TestGetMandatoryDenyPatterns_Suppression (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_Suppression/CWD-absolute_form_suppresses_CWD_form_and_glob_form_on_same_direction (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_Suppression/HOME-absolute_form_suppresses_HOME_form_and_glob_form_on_same_direction (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_Suppression/glob_form_suppressed_only_when_listed (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_Suppression/read-side_suppression_does_not_affect_write_side (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_Suppression/write-side_suppression_does_not_affect_read_side (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_Suppression/broad_glob_does_NOT_suppress (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_Suppression/relative_path_in_allow_list_does_NOT_suppress_absolute_form (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_Suppression/git_config_CWD_form_suppressible_via_allow_write (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_Suppression/git_hooks_NEVER_suppressed (0.00s)
    --- PASS: TestGetMandatoryDenyPatterns_Suppression/multiple_suppressions_accumulate (0.00s)
=== RUN   TestDangerousFileMatch
=== RUN   TestDangerousFileMatch/.git-credentials
=== RUN   TestDangerousFileMatch/.config/gh/hosts.yml
=== RUN   TestDangerousFileMatch/.ssh/id_rsa
=== RUN   TestDangerousFileMatch/.git/config
=== RUN   TestDangerousFileMatch/.myapp/cache
--- PASS: TestDangerousFileMatch (0.00s)
    --- PASS: TestDangerousFileMatch/.git-credentials (0.00s)
    --- PASS: TestDangerousFileMatch/.config/gh/hosts.yml (0.00s)
    --- PASS: TestDangerousFileMatch/.ssh/id_rsa (0.00s)
    --- PASS: TestDangerousFileMatch/.git/config (0.00s)
    --- PASS: TestDangerousFileMatch/.myapp/cache (0.00s)
=== RUN   TestPathCoveredBy
--- PASS: TestPathCoveredBy (0.00s)
=== RUN   TestScrubEnv
=== RUN   TestScrubEnv/built-in_deny_scrubs_known_secret
=== RUN   TestScrubEnv/built-in_deny_scrubs_per-registry_cargo_token
=== RUN   TestScrubEnv/case-insensitive_match
=== RUN   TestScrubEnv/allow_suppresses_built-in_deny
=== RUN   TestScrubEnv/profile_deny_glob_scrubs
=== RUN   TestScrubEnv/allow_glob_wins_over_profile_deny_glob
=== RUN   TestScrubEnv/protected_essential_never_scrubbed_even_under_broad_deny
=== RUN   TestScrubEnv/non-sensitive_variables_are_kept
=== RUN   TestScrubEnv/entry_without_equals_is_treated_as_a_name
--- PASS: TestScrubEnv (0.00s)
    --- PASS: TestScrubEnv/built-in_deny_scrubs_known_secret (0.00s)
    --- PASS: TestScrubEnv/built-in_deny_scrubs_per-registry_cargo_token (0.00s)
    --- PASS: TestScrubEnv/case-insensitive_match (0.00s)
    --- PASS: TestScrubEnv/allow_suppresses_built-in_deny (0.00s)
    --- PASS: TestScrubEnv/profile_deny_glob_scrubs (0.00s)
    --- PASS: TestScrubEnv/allow_glob_wins_over_profile_deny_glob (0.00s)
    --- PASS: TestScrubEnv/protected_essential_never_scrubbed_even_under_broad_deny (0.00s)
    --- PASS: TestScrubEnv/non-sensitive_variables_are_kept (0.00s)
    --- PASS: TestScrubEnv/entry_without_equals_is_treated_as_a_name (0.00s)
=== RUN   TestScrubEnv_RemovesEntirelyNotBlanked
--- PASS: TestScrubEnv_RemovesEntirelyNotBlanked (0.00s)
=== RUN   TestScrubEnv_NoCatchAllsInBuiltinList
--- PASS: TestScrubEnv_NoCatchAllsInBuiltinList (0.00s)
=== RUN   TestEnvNameMatchesAny
=== RUN   TestEnvNameMatchesAny/literal_match_case-insensitive
=== RUN   TestEnvNameMatchesAny/prefix_glob
=== RUN   TestEnvNameMatchesAny/infix_glob
=== RUN   TestEnvNameMatchesAny/character_class
=== RUN   TestEnvNameMatchesAny/no_match
=== RUN   TestEnvNameMatchesAny/empty_patterns
--- PASS: TestEnvNameMatchesAny (0.00s)
    --- PASS: TestEnvNameMatchesAny/literal_match_case-insensitive (0.00s)
    --- PASS: TestEnvNameMatchesAny/prefix_glob (0.00s)
    --- PASS: TestEnvNameMatchesAny/infix_glob (0.00s)
    --- PASS: TestEnvNameMatchesAny/character_class (0.00s)
    --- PASS: TestEnvNameMatchesAny/no_match (0.00s)
    --- PASS: TestEnvNameMatchesAny/empty_patterns (0.00s)
=== RUN   TestGlobToRegex
=== RUN   TestGlobToRegex/simple_asterisk_wildcard
=== RUN   TestGlobToRegex/globstar_pattern
=== RUN   TestGlobToRegex/globstar_with_trailing_slash
=== RUN   TestGlobToRegex/question_mark_wildcard
=== RUN   TestGlobToRegex/bracket_wildcard
=== RUN   TestGlobToRegex/bracket_range
=== RUN   TestGlobToRegex/regex_special_characters_escaped
=== RUN   TestGlobToRegex/multiple_wildcards
=== RUN   TestGlobToRegex/globstar_in_middle
=== RUN   TestGlobToRegex/exact_path_(no_wildcards)
=== RUN   TestGlobToRegex/wildcard_at_beginning
=== RUN   TestGlobToRegex/complex_pattern_with_parens_and_dots
--- PASS: TestGlobToRegex (0.00s)
    --- PASS: TestGlobToRegex/simple_asterisk_wildcard (0.00s)
    --- PASS: TestGlobToRegex/globstar_pattern (0.00s)
    --- PASS: TestGlobToRegex/globstar_with_trailing_slash (0.00s)
    --- PASS: TestGlobToRegex/question_mark_wildcard (0.00s)
    --- PASS: TestGlobToRegex/bracket_wildcard (0.00s)
    --- PASS: TestGlobToRegex/bracket_range (0.00s)
    --- PASS: TestGlobToRegex/regex_special_characters_escaped (0.00s)
    --- PASS: TestGlobToRegex/multiple_wildcards (0.00s)
    --- PASS: TestGlobToRegex/globstar_in_middle (0.00s)
    --- PASS: TestGlobToRegex/exact_path_(no_wildcards) (0.00s)
    --- PASS: TestGlobToRegex/wildcard_at_beginning (0.00s)
    --- PASS: TestGlobToRegex/complex_pattern_with_parens_and_dots (0.00s)
=== RUN   TestGlobToRegexPatterns
=== RUN   TestGlobToRegexPatterns/simple_asterisk
=== RUN   TestGlobToRegexPatterns/globstar
=== RUN   TestGlobToRegexPatterns/question_mark
=== RUN   TestGlobToRegexPatterns/absolute_path_with_wildcard
--- PASS: TestGlobToRegexPatterns (0.00s)
    --- PASS: TestGlobToRegexPatterns/simple_asterisk (0.00s)
    --- PASS: TestGlobToRegexPatterns/globstar (0.00s)
    --- PASS: TestGlobToRegexPatterns/question_mark (0.00s)
    --- PASS: TestGlobToRegexPatterns/absolute_path_with_wildcard (0.00s)
=== RUN   TestEscapeRegexChars
=== RUN   TestEscapeRegexChars/dot_escaping
=== RUN   TestEscapeRegexChars/multiple_special_chars
=== RUN   TestEscapeRegexChars/glob_chars_not_escaped_but_dots_are
=== RUN   TestEscapeRegexChars/brackets_not_escaped
=== RUN   TestEscapeRegexChars/question_mark_not_escaped_but_dots_are
--- PASS: TestEscapeRegexChars (0.00s)
    --- PASS: TestEscapeRegexChars/dot_escaping (0.00s)
    --- PASS: TestEscapeRegexChars/multiple_special_chars (0.00s)
    --- PASS: TestEscapeRegexChars/glob_chars_not_escaped_but_dots_are (0.00s)
    --- PASS: TestEscapeRegexChars/brackets_not_escaped (0.00s)
    --- PASS: TestEscapeRegexChars/question_mark_not_escaped_but_dots_are (0.00s)
=== RUN   TestEscapeUnclosedBrackets
=== RUN   TestEscapeUnclosedBrackets/unclosed_bracket_at_end
=== RUN   TestEscapeUnclosedBrackets/closed_bracket
=== RUN   TestEscapeUnclosedBrackets/no_brackets
=== RUN   TestEscapeUnclosedBrackets/multiple_closed_brackets
--- PASS: TestEscapeUnclosedBrackets (0.00s)
    --- PASS: TestEscapeUnclosedBrackets/unclosed_bracket_at_end (0.00s)
    --- PASS: TestEscapeUnclosedBrackets/closed_bracket (0.00s)
    --- PASS: TestEscapeUnclosedBrackets/no_brackets (0.00s)
    --- PASS: TestEscapeUnclosedBrackets/multiple_closed_brackets (0.00s)
=== RUN   TestGetTmpdirParent
=== RUN   TestGetTmpdirParent/macOS_pattern_with_/var_prefix
=== RUN   TestGetTmpdirParent/macOS_pattern_with_/private/var_prefix
=== RUN   TestGetTmpdirParent/macOS_pattern_without_trailing_slash
=== RUN   TestGetTmpdirParent/non-macOS_pattern_returns_empty
=== RUN   TestGetTmpdirParent/empty_TMPDIR_returns_empty
=== RUN   TestGetTmpdirParent/unset_TMPDIR_returns_empty
--- PASS: TestGetTmpdirParent (0.00s)
    --- PASS: TestGetTmpdirParent/macOS_pattern_with_/var_prefix (0.00s)
    --- PASS: TestGetTmpdirParent/macOS_pattern_with_/private/var_prefix (0.00s)
    --- PASS: TestGetTmpdirParent/macOS_pattern_without_trailing_slash (0.00s)
    --- PASS: TestGetTmpdirParent/non-macOS_pattern_returns_empty (0.00s)
    --- PASS: TestGetTmpdirParent/empty_TMPDIR_returns_empty (0.00s)
    --- PASS: TestGetTmpdirParent/unset_TMPDIR_returns_empty (0.00s)
=== RUN   TestExpandVariables
=== RUN   TestExpandVariables/expand_HOME_variable
=== RUN   TestExpandVariables/expand_CWD_variable
=== RUN   TestExpandVariables/expand_TMPDIR_variable
=== RUN   TestExpandVariables/expand_multiple_variables
=== RUN   TestExpandVariables/no_variables_to_expand
=== RUN   TestExpandVariables/empty_string
=== RUN   TestExpandVariables/path_with_parent_directory_references
=== RUN   TestExpandVariables/path_with_current_directory_references
=== RUN   TestExpandVariables/all_variables_in_one_path
=== RUN   TestExpandVariables/variable_at_end_of_path
=== RUN   TestExpandVariables/variable_in_middle_of_path
=== RUN   TestExpandVariables/just_HOME_variable
=== RUN   TestExpandVariables/just_CWD_variable
=== RUN   TestExpandVariables/just_TMPDIR_variable
=== RUN   TestExpandVariables/path_with_trailing_slash
=== RUN   TestExpandVariables/relative_path_with_variable
--- PASS: TestExpandVariables (0.00s)
    --- PASS: TestExpandVariables/expand_HOME_variable (0.00s)
    --- PASS: TestExpandVariables/expand_CWD_variable (0.00s)
    --- PASS: TestExpandVariables/expand_TMPDIR_variable (0.00s)
    --- PASS: TestExpandVariables/expand_multiple_variables (0.00s)
    --- PASS: TestExpandVariables/no_variables_to_expand (0.00s)
    --- PASS: TestExpandVariables/empty_string (0.00s)
    --- PASS: TestExpandVariables/path_with_parent_directory_references (0.00s)
    --- PASS: TestExpandVariables/path_with_current_directory_references (0.00s)
    --- PASS: TestExpandVariables/all_variables_in_one_path (0.00s)
    --- PASS: TestExpandVariables/variable_at_end_of_path (0.00s)
    --- PASS: TestExpandVariables/variable_in_middle_of_path (0.00s)
    --- PASS: TestExpandVariables/just_HOME_variable (0.00s)
    --- PASS: TestExpandVariables/just_CWD_variable (0.00s)
    --- PASS: TestExpandVariables/just_TMPDIR_variable (0.00s)
    --- PASS: TestExpandVariables/path_with_trailing_slash (0.00s)
    --- PASS: TestExpandVariables/relative_path_with_variable (0.00s)
=== RUN   TestContainsGlob
=== RUN   TestContainsGlob/contains_asterisk_wildcard
=== RUN   TestContainsGlob/contains_question_mark_wildcard
=== RUN   TestContainsGlob/contains_bracket_wildcard
=== RUN   TestContainsGlob/contains_multiple_wildcards
=== RUN   TestContainsGlob/contains_all_wildcards
=== RUN   TestContainsGlob/no_wildcards
=== RUN   TestContainsGlob/empty_string
=== RUN   TestContainsGlob/just_asterisk
=== RUN   TestContainsGlob/just_question_mark
=== RUN   TestContainsGlob/just_bracket
=== RUN   TestContainsGlob/double_asterisk_glob
=== RUN   TestContainsGlob/asterisk_at_start
=== RUN   TestContainsGlob/asterisk_at_end
=== RUN   TestContainsGlob/asterisk_in_middle
=== RUN   TestContainsGlob/bracket_range
=== RUN   TestContainsGlob/path_with_dots_but_no_globs
=== RUN   TestContainsGlob/path_with_variable-like_syntax_but_no_globs
=== RUN   TestContainsGlob/complex_path_without_globs
=== RUN   TestContainsGlob/path_with_spaces_no_globs
=== RUN   TestContainsGlob/path_with_special_chars_but_no_globs
--- PASS: TestContainsGlob (0.00s)
    --- PASS: TestContainsGlob/contains_asterisk_wildcard (0.00s)
    --- PASS: TestContainsGlob/contains_question_mark_wildcard (0.00s)
    --- PASS: TestContainsGlob/contains_bracket_wildcard (0.00s)
    --- PASS: TestContainsGlob/contains_multiple_wildcards (0.00s)
    --- PASS: TestContainsGlob/contains_all_wildcards (0.00s)
    --- PASS: TestContainsGlob/no_wildcards (0.00s)
    --- PASS: TestContainsGlob/empty_string (0.00s)
    --- PASS: TestContainsGlob/just_asterisk (0.00s)
    --- PASS: TestContainsGlob/just_question_mark (0.00s)
    --- PASS: TestContainsGlob/just_bracket (0.00s)
    --- PASS: TestContainsGlob/double_asterisk_glob (0.00s)
    --- PASS: TestContainsGlob/asterisk_at_start (0.00s)
    --- PASS: TestContainsGlob/asterisk_at_end (0.00s)
    --- PASS: TestContainsGlob/asterisk_in_middle (0.00s)
    --- PASS: TestContainsGlob/bracket_range (0.00s)
    --- PASS: TestContainsGlob/path_with_dots_but_no_globs (0.00s)
    --- PASS: TestContainsGlob/path_with_variable-like_syntax_but_no_globs (0.00s)
    --- PASS: TestContainsGlob/complex_path_without_globs (0.00s)
    --- PASS: TestContainsGlob/path_with_spaces_no_globs (0.00s)
    --- PASS: TestContainsGlob/path_with_special_chars_but_no_globs (0.00s)
=== RUN   TestIsSupportedVariable
=== RUN   TestIsSupportedVariable/HOME_is_supported
=== RUN   TestIsSupportedVariable/CWD_is_supported
=== RUN   TestIsSupportedVariable/TMPDIR_is_supported
=== RUN   TestIsSupportedVariable/unknown_variable
=== RUN   TestIsSupportedVariable/empty_token
=== RUN   TestIsSupportedVariable/bare_name_without_braces
=== RUN   TestIsSupportedVariable/missing_closing_brace
=== RUN   TestIsSupportedVariable/missing_opening_brace
=== RUN   TestIsSupportedVariable/case_mismatch
=== RUN   TestIsSupportedVariable/embedded_variable_in_path_is_not_a_bare_token
--- PASS: TestIsSupportedVariable (0.00s)
    --- PASS: TestIsSupportedVariable/HOME_is_supported (0.00s)
    --- PASS: TestIsSupportedVariable/CWD_is_supported (0.00s)
    --- PASS: TestIsSupportedVariable/TMPDIR_is_supported (0.00s)
    --- PASS: TestIsSupportedVariable/unknown_variable (0.00s)
    --- PASS: TestIsSupportedVariable/empty_token (0.00s)
    --- PASS: TestIsSupportedVariable/bare_name_without_braces (0.00s)
    --- PASS: TestIsSupportedVariable/missing_closing_brace (0.00s)
    --- PASS: TestIsSupportedVariable/missing_opening_brace (0.00s)
    --- PASS: TestIsSupportedVariable/case_mismatch (0.00s)
    --- PASS: TestIsSupportedVariable/embedded_variable_in_path_is_not_a_bare_token (0.00s)
=== RUN   TestSupportedVariablesCoversReplacer
=== RUN   TestSupportedVariablesCoversReplacer/${HOME}
=== RUN   TestSupportedVariablesCoversReplacer/${CWD}
=== RUN   TestSupportedVariablesCoversReplacer/${TMPDIR}
--- PASS: TestSupportedVariablesCoversReplacer (0.00s)
    --- PASS: TestSupportedVariablesCoversReplacer/${HOME} (0.00s)
    --- PASS: TestSupportedVariablesCoversReplacer/${CWD} (0.00s)
    --- PASS: TestSupportedVariablesCoversReplacer/${TMPDIR} (0.00s)
=== RUN   TestExpandVariablesWithVariableReplacement
=== RUN   TestExpandVariablesWithVariableReplacement/HOME_gets_replaced
=== RUN   TestExpandVariablesWithVariableReplacement/CWD_gets_replaced
=== RUN   TestExpandVariablesWithVariableReplacement/TMPDIR_gets_replaced
--- PASS: TestExpandVariablesWithVariableReplacement (0.00s)
    --- PASS: TestExpandVariablesWithVariableReplacement/HOME_gets_replaced (0.00s)
    --- PASS: TestExpandVariablesWithVariableReplacement/CWD_gets_replaced (0.00s)
    --- PASS: TestExpandVariablesWithVariableReplacement/TMPDIR_gets_replaced (0.00s)
PASS
ok  	github.com/safedep/pmg/sandbox/util	0.005s
=== RUN   TestDeriveFeatureID
--- PASS: TestDeriveFeatureID (0.00s)
=== RUN   TestLoadCatalog
--- PASS: TestLoadCatalog (0.00s)
=== RUN   TestCatalogSelects
--- PASS: TestCatalogSelects (0.00s)
=== RUN   TestLoadCatalogRejectsBadTierAndDupes
--- PASS: TestLoadCatalogRejectsBadTierAndDupes (0.00s)
=== RUN   TestLoadCatalogRejectsCategoryMismatch
--- PASS: TestLoadCatalogRejectsCategoryMismatch (0.00s)
=== RUN   TestCatalogIntegrity
--- PASS: TestCatalogIntegrity (0.01s)
PASS
ok  	github.com/safedep/pmg/test/acceptance	0.015s
=== RUN   TestStatusesFromJUnit
--- PASS: TestStatusesFromJUnit (0.00s)
=== RUN   TestStatusesFromJUnitIgnoresNonAcceptance
--- PASS: TestStatusesFromJUnitIgnoresNonAcceptance (0.00s)
=== RUN   TestSummarize
--- PASS: TestSummarize (0.00s)
=== RUN   TestSummarizeUnknownWhenScriptPresentButNoResult
--- PASS: TestSummarizeUnknownWhenScriptPresentButNoResult (0.00s)
=== RUN   TestRenderShowsFailureSnippetAndCoverage
--- PASS: TestRenderShowsFailureSnippetAndCoverage (0.00s)
=== RUN   TestParseJUnitRejectsMalformed
--- PASS: TestParseJUnitRejectsMalformed (0.00s)
=== RUN   TestSnippetPrefersAssertionLineOverTestLogNoise
--- PASS: TestSnippetPrefersAssertionLineOverTestLogNoise (0.00s)
=== RUN   TestSnippetSuppressesRunHeaderOnlyBody
--- PASS: TestSnippetSuppressesRunHeaderOnlyBody (0.00s)
PASS
ok  	github.com/safedep/pmg/test/acceptance/report	0.005s
=== RUN   TestProxyFlow_Npm
=== RUN   TestProxyFlow_Npm/clean_package_is_analyzed_and_allowed
=== RUN   TestProxyFlow_Npm/verified_malware_is_blocked_before_download
=== RUN   TestProxyFlow_Npm/suspicious_package_blocked_when_user_declines
=== RUN   TestProxyFlow_Npm/suspicious_package_allowed_when_user_confirms
=== RUN   TestProxyFlow_Npm/paranoid_mode_blocks_suspicious_without_prompting
=== RUN   TestProxyFlow_Npm/cooldown_strips_in-window_version_from_metadata
=== RUN   TestProxyFlow_Npm/cooldown_strips_in-window_version_from_scoped_package_metadata
=== RUN   TestProxyFlow_Npm/cooldown_records_a_blocked_pinned_version
=== RUN   TestProxyFlow_Npm/cooldown_records_withheld_versions_when_the_resolver_falls_back
=== RUN   TestProxyFlow_Npm/cooldown_withheld_exact_transitive_pin_fails_without_a_block_record
=== RUN   TestProxyFlow_Npm/cooldown_all-in-window_block_is_not_duplicated_as_withheld
=== RUN   TestProxyFlow_Npm/cooldown_skip-listed_pinned_version_installs_without_a_block_record
=== RUN   TestProxyFlow_Npm/cooldown_allows_out-of-window_version
=== RUN   TestProxyFlow_Npm/cooldown_skip_waives_wait_but_malware_still_blocks
=== RUN   TestProxyFlow_Npm/cooldown_skip_fast-tracks_a_clean_in-window_version
=== RUN   TestProxyFlow_Npm/cooldown_whole-package_skip_keeps_every_version
=== RUN   TestProxyFlow_Npm/trusted_package_skips_analysis_entirely
=== RUN   TestProxyFlow_Npm/trusted_package_waives_both_cooldown_and_malware_analysis
=== RUN   TestProxyFlow_Npm/insecure_mode_bypasses_analysis
=== RUN   TestProxyFlow_Npm/analyzer_NotFound_allows_the_package
=== RUN   TestProxyFlow_Npm/analyzer_error_fails_open_and_allows
--- PASS: TestProxyFlow_Npm (3.38s)
    --- PASS: TestProxyFlow_Npm/clean_package_is_analyzed_and_allowed (0.18s)
    --- PASS: TestProxyFlow_Npm/verified_malware_is_blocked_before_download (0.16s)
    --- PASS: TestProxyFlow_Npm/suspicious_package_blocked_when_user_declines (0.12s)
    --- PASS: TestProxyFlow_Npm/suspicious_package_allowed_when_user_confirms (0.11s)
    --- PASS: TestProxyFlow_Npm/paranoid_mode_blocks_suspicious_without_prompting (0.25s)
    --- PASS: TestProxyFlow_Npm/cooldown_strips_in-window_version_from_metadata (0.22s)
    --- PASS: TestProxyFlow_Npm/cooldown_strips_in-window_version_from_scoped_package_metadata (0.17s)
    --- PASS: TestProxyFlow_Npm/cooldown_records_a_blocked_pinned_version (0.08s)
    --- PASS: TestProxyFlow_Npm/cooldown_records_withheld_versions_when_the_resolver_falls_back (0.15s)
    --- PASS: TestProxyFlow_Npm/cooldown_withheld_exact_transitive_pin_fails_without_a_block_record (0.10s)
    --- PASS: TestProxyFlow_Npm/cooldown_all-in-window_block_is_not_duplicated_as_withheld (0.11s)
    --- PASS: TestProxyFlow_Npm/cooldown_skip-listed_pinned_version_installs_without_a_block_record (0.15s)
    --- PASS: TestProxyFlow_Npm/cooldown_allows_out-of-window_version (0.22s)
    --- PASS: TestProxyFlow_Npm/cooldown_skip_waives_wait_but_malware_still_blocks (0.10s)
    --- PASS: TestProxyFlow_Npm/cooldown_skip_fast-tracks_a_clean_in-window_version (0.24s)
    --- PASS: TestProxyFlow_Npm/cooldown_whole-package_skip_keeps_every_version (0.17s)
    --- PASS: TestProxyFlow_Npm/trusted_package_skips_analysis_entirely (0.19s)
    --- PASS: TestProxyFlow_Npm/trusted_package_waives_both_cooldown_and_malware_analysis (0.21s)
    --- PASS: TestProxyFlow_Npm/insecure_mode_bypasses_analysis (0.13s)
    --- PASS: TestProxyFlow_Npm/analyzer_NotFound_allows_the_package (0.12s)
    --- PASS: TestProxyFlow_Npm/analyzer_error_fails_open_and_allows (0.18s)
=== RUN   TestProxyFlow_NonMitmHostStaysHermetic
2026/10/28 20:23:38 http: TLS handshake error from 127.0.0.1:53504: read tcp 127.0.0.1:34779->127.0.0.1:53504: use of closed network connection
--- PASS: TestProxyFlow_NonMitmHostStaysHermetic (0.06s)
=== RUN   TestProxyFlow_Pypi
=== RUN   TestProxyFlow_Pypi/clean_package_is_analyzed_and_allowed
=== RUN   TestProxyFlow_Pypi/verified_malware_is_blocked
=== RUN   TestProxyFlow_Pypi/cooldown_strips_in-window_version_with_name_normalization
=== RUN   TestProxyFlow_Pypi/cooldown_records_withheld_versions_while_eligible_remain
--- PASS: TestProxyFlow_Pypi (0.83s)
    --- PASS: TestProxyFlow_Pypi/clean_package_is_analyzed_and_allowed (0.18s)
    --- PASS: TestProxyFlow_Pypi/verified_malware_is_blocked (0.22s)
    --- PASS: TestProxyFlow_Pypi/cooldown_strips_in-window_version_with_name_normalization (0.09s)
    --- PASS: TestProxyFlow_Pypi/cooldown_records_withheld_versions_while_eligible_remain (0.35s)
=== RUN   TestProxyFlow_Go
=== RUN   TestProxyFlow_Go/clean_module_is_analyzed_and_allowed
=== RUN   TestProxyFlow_Go/verified_malware_is_blocked_at_the_zip_download
=== RUN   TestProxyFlow_Go/metadata_requests_are_not_analyzed
=== RUN   TestProxyFlow_Go/case-escaped_module_path_is_decoded_before_analysis
=== RUN   TestProxyFlow_Go/suspicious_module_blocked_when_user_declines
=== RUN   TestProxyFlow_Go/cooldown_blocks_in-window_version_at_the_zip_download
=== RUN   TestProxyFlow_Go/cooldown_allows_out-of-window_version
=== RUN   TestProxyFlow_Go/cooldown_side-fetches_publish_time_when_.info_was_cached_locally
=== RUN   TestProxyFlow_Go/module_served_under_a_GOPROXY_base_path_is_analyzed_and_blocked
=== RUN   TestProxyFlow_Go/repeated_zip_request_for_a_blocked_module_records_the_verdict_once
=== RUN   TestProxyFlow_Go/toolchain_module_is_allowed_without_analysis
=== RUN   TestProxyFlow_Go/proxied_checksum-database_traffic_passes_through
--- PASS: TestProxyFlow_Go (1.96s)
    --- PASS: TestProxyFlow_Go/clean_module_is_analyzed_and_allowed (0.11s)
    --- PASS: TestProxyFlow_Go/verified_malware_is_blocked_at_the_zip_download (0.08s)
    --- PASS: TestProxyFlow_Go/metadata_requests_are_not_analyzed (0.13s)
    --- PASS: TestProxyFlow_Go/case-escaped_module_path_is_decoded_before_analysis (0.19s)
    --- PASS: TestProxyFlow_Go/suspicious_module_blocked_when_user_declines (0.18s)
    --- PASS: TestProxyFlow_Go/cooldown_blocks_in-window_version_at_the_zip_download (0.11s)
    --- PASS: TestProxyFlow_Go/cooldown_allows_out-of-window_version (0.22s)
    --- PASS: TestProxyFlow_Go/cooldown_side-fetches_publish_time_when_.info_was_cached_locally (0.17s)
    --- PASS: TestProxyFlow_Go/module_served_under_a_GOPROXY_base_path_is_analyzed_and_blocked (0.15s)
    --- PASS: TestProxyFlow_Go/repeated_zip_request_for_a_blocked_module_records_the_verdict_once (0.15s)
    --- PASS: TestProxyFlow_Go/toolchain_module_is_allowed_without_analysis (0.22s)
    --- PASS: TestProxyFlow_Go/proxied_checksum-database_traffic_passes_through (0.25s)
=== RUN   TestProxyFlow_Cargo
=== RUN   TestProxyFlow_Cargo/clean_crate_is_analyzed_and_allowed
=== RUN   TestProxyFlow_Cargo/verified_malware_is_blocked_before_download
=== RUN   TestProxyFlow_Cargo/suspicious_crate_blocked_when_user_declines
=== RUN   TestProxyFlow_Cargo/suspicious_crate_allowed_when_user_confirms
=== RUN   TestProxyFlow_Cargo/paranoid_mode_blocks_suspicious_without_prompting
=== RUN   TestProxyFlow_Cargo/cooldown_strips_in-window_version_from_the_index
=== RUN   TestProxyFlow_Cargo/cooldown_records_a_blocked_pinned_version
=== RUN   TestProxyFlow_Cargo/cooldown_blocks_a_lockfile_download_via_out-of-band_publish_time
=== RUN   TestProxyFlow_Cargo/cooldown_fails_open_without_a_publish_time_and_analysis_still_runs
=== RUN   TestProxyFlow_Cargo/trusted_crate_waives_both_cooldown_and_malware_analysis
=== RUN   TestProxyFlow_Cargo/canonical-case_crate_download_is_analyzed_under_its_normalized_name
=== RUN   TestProxyFlow_Cargo/canonical-case_trusted_purl_applies_across_index_and_download
=== RUN   TestProxyFlow_Cargo/crates.io_API_host_is_tunneled_without_interception
2026/10/28 20:23:44 http: TLS handshake error from 127.0.0.1:49626: remote error: tls: bad certificate
=== RUN   TestProxyFlow_Cargo/cooldown_makes_index_requests_unconditional_and_the_filtered_response_uncacheable
=== RUN   TestProxyFlow_Cargo/cooldown_keeps_surviving_index_lines_byte-identical
=== RUN   TestProxyFlow_Cargo/index_config.json_passes_through_unmodified
=== RUN   TestProxyFlow_Cargo/direct_CDN_crate_path_is_analyzed_and_blocked
=== RUN   TestProxyFlow_Cargo/cooldown_skip-listed_version_survives_stripping_and_is_still_analyzed
--- PASS: TestProxyFlow_Cargo (3.48s)
    --- PASS: TestProxyFlow_Cargo/clean_crate_is_analyzed_and_allowed (0.33s)
    --- PASS: TestProxyFlow_Cargo/verified_malware_is_blocked_before_download (0.29s)
    --- PASS: TestProxyFlow_Cargo/suspicious_crate_blocked_when_user_declines (0.46s)
    --- PASS: TestProxyFlow_Cargo/suspicious_crate_allowed_when_user_confirms (0.13s)
    --- PASS: TestProxyFlow_Cargo/paranoid_mode_blocks_suspicious_without_prompting (0.30s)
    --- PASS: TestProxyFlow_Cargo/cooldown_strips_in-window_version_from_the_index (0.15s)
    --- PASS: TestProxyFlow_Cargo/cooldown_records_a_blocked_pinned_version (0.15s)
    --- PASS: TestProxyFlow_Cargo/cooldown_blocks_a_lockfile_download_via_out-of-band_publish_time (0.18s)
    --- PASS: TestProxyFlow_Cargo/cooldown_fails_open_without_a_publish_time_and_analysis_still_runs (0.14s)
    --- PASS: TestProxyFlow_Cargo/trusted_crate_waives_both_cooldown_and_malware_analysis (0.20s)
    --- PASS: TestProxyFlow_Cargo/canonical-case_crate_download_is_analyzed_under_its_normalized_name (0.10s)
    --- PASS: TestProxyFlow_Cargo/canonical-case_trusted_purl_applies_across_index_and_download (0.22s)
    --- PASS: TestProxyFlow_Cargo/crates.io_API_host_is_tunneled_without_interception (0.12s)
    --- PASS: TestProxyFlow_Cargo/cooldown_makes_index_requests_unconditional_and_the_filtered_response_uncacheable (0.12s)
    --- PASS: TestProxyFlow_Cargo/cooldown_keeps_surviving_index_lines_byte-identical (0.22s)
    --- PASS: TestProxyFlow_Cargo/index_config.json_passes_through_unmodified (0.07s)
    --- PASS: TestProxyFlow_Cargo/direct_CDN_crate_path_is_analyzed_and_blocked (0.15s)
    --- PASS: TestProxyFlow_Cargo/cooldown_skip-listed_version_survives_stripping_and_is_still_analyzed (0.15s)
=== RUN   TestProxyFlow_AdvisoryMessage
=== RUN   TestProxyFlow_AdvisoryMessage/malware_block_body_carries_advisory_message
=== RUN   TestProxyFlow_AdvisoryMessage/go_cooldown_block_body_carries_advisory_message
=== RUN   TestProxyFlow_AdvisoryMessage/cargo_cooldown_block_body_carries_advisory_message
--- PASS: TestProxyFlow_AdvisoryMessage (0.59s)
    --- PASS: TestProxyFlow_AdvisoryMessage/malware_block_body_carries_advisory_message (0.16s)
    --- PASS: TestProxyFlow_AdvisoryMessage/go_cooldown_block_body_carries_advisory_message (0.29s)
    --- PASS: TestProxyFlow_AdvisoryMessage/cargo_cooldown_block_body_carries_advisory_message (0.14s)
=== RUN   TestProxyFlow_CustomNpm
=== RUN   TestProxyFlow_CustomNpm/clean_package_via_custom_npm_prefix_is_allowed
=== RUN   TestProxyFlow_CustomNpm/custom_npm_prefix_blocks_malware
=== RUN   TestProxyFlow_CustomNpm/cooldown_strips_in-window_version_on_custom_npm_metadata
=== RUN   TestProxyFlow_CustomNpm/cooldown_handles_an_encoded_scoped_package_on_a_custom_npm_prefix
=== RUN   TestProxyFlow_CustomNpm/publish-style_PUT_passes_through_untouched
=== RUN   TestProxyFlow_CustomNpm/opaque_npm_artifact_is_allowed_without_analysis
=== RUN   TestProxyFlow_CustomNpm/explicit_npm_download_endpoint_receives_analysis_without_metadata
--- PASS: TestProxyFlow_CustomNpm (2.80s)
    --- PASS: TestProxyFlow_CustomNpm/clean_package_via_custom_npm_prefix_is_allowed (0.20s)
    --- PASS: TestProxyFlow_CustomNpm/custom_npm_prefix_blocks_malware (0.16s)
    --- PASS: TestProxyFlow_CustomNpm/cooldown_strips_in-window_version_on_custom_npm_metadata (0.13s)
    --- PASS: TestProxyFlow_CustomNpm/cooldown_handles_an_encoded_scoped_package_on_a_custom_npm_prefix (0.06s)
    --- PASS: TestProxyFlow_CustomNpm/publish-style_PUT_passes_through_untouched (0.19s)
    --- PASS: TestProxyFlow_CustomNpm/opaque_npm_artifact_is_allowed_without_analysis (0.14s)
    --- PASS: TestProxyFlow_CustomNpm/explicit_npm_download_endpoint_receives_analysis_without_metadata (1.92s)
=== RUN   TestProxyFlow_CustomPypi
=== RUN   TestProxyFlow_CustomPypi/clean_package_via_custom_pypi_JSON_flow_is_allowed
=== RUN   TestProxyFlow_CustomPypi/custom_pypi_JSON_flow_blocks_malware
=== RUN   TestProxyFlow_CustomPypi/cooldown_strips_in-window_version_on_custom_pypi_metadata
=== RUN   TestProxyFlow_CustomPypi/depth-1_artifact_under_a_/simple_base_is_allowed_without_analysis
=== RUN   TestProxyFlow_CustomPypi/opaque_pypi_artifact_is_allowed_without_analysis
=== RUN   TestProxyFlow_CustomPypi/explicit_pypi_download_endpoint_receives_analysis_without_metadata
--- PASS: TestProxyFlow_CustomPypi (1.39s)
    --- PASS: TestProxyFlow_CustomPypi/clean_package_via_custom_pypi_JSON_flow_is_allowed (0.40s)
    --- PASS: TestProxyFlow_CustomPypi/custom_pypi_JSON_flow_blocks_malware (0.18s)
    --- PASS: TestProxyFlow_CustomPypi/cooldown_strips_in-window_version_on_custom_pypi_metadata (0.20s)
    --- PASS: TestProxyFlow_CustomPypi/depth-1_artifact_under_a_/simple_base_is_allowed_without_analysis (0.10s)
    --- PASS: TestProxyFlow_CustomPypi/opaque_pypi_artifact_is_allowed_without_analysis (0.30s)
    --- PASS: TestProxyFlow_CustomPypi/explicit_pypi_download_endpoint_receives_analysis_without_metadata (0.20s)
=== RUN   TestProxyFlow_CustomRegistryRouting
=== RUN   TestProxyFlow_CustomRegistryRouting/shared_host_routes_npm_and_pypi_by_endpoint_base_path
=== RUN   TestProxyFlow_CustomRegistryRouting/unknown_path_on_configured_custom_host_passes_through_without_analysis
=== RUN   TestProxyFlow_CustomRegistryRouting/dot-segment_path_on_configured_custom_host_passes_through_without_analysis
=== RUN   TestProxyFlow_CustomRegistryRouting/analyzer_NotFound_allows_a_private_package_on_a_custom_registry
--- PASS: TestProxyFlow_CustomRegistryRouting (0.78s)
    --- PASS: TestProxyFlow_CustomRegistryRouting/shared_host_routes_npm_and_pypi_by_endpoint_base_path (0.28s)
    --- PASS: TestProxyFlow_CustomRegistryRouting/unknown_path_on_configured_custom_host_passes_through_without_analysis (0.17s)
    --- PASS: TestProxyFlow_CustomRegistryRouting/dot-segment_path_on_configured_custom_host_passes_through_without_analysis (0.18s)
    --- PASS: TestProxyFlow_CustomRegistryRouting/analyzer_NotFound_allows_a_private_package_on_a_custom_registry (0.15s)
=== RUN   TestProxyFlow_CustomRegistryTunneling
=== RUN   TestProxyFlow_CustomRegistryTunneling/subdomain_of_a_custom_registry_host_stays_tunneled,_not_MITM'd
2026/10/28 20:23:50 http: TLS handshake error from 127.0.0.1:52602: read tcp 127.0.0.1:40301->127.0.0.1:52602: use of closed network connection
=== RUN   TestProxyFlow_CustomRegistryTunneling/https_on_a_plain-http_custom_registry_host_stays_tunneled
2026/10/28 20:23:50 http: TLS handshake error from 127.0.0.1:59908: remote error: tls: bad certificate
=== RUN   TestProxyFlow_CustomRegistryTunneling/custom_endpoint_MITM_scope_is_limited_to_the_configured_port
2026/10/28 20:23:51 http: TLS handshake error from 127.0.0.1:50554: read tcp 127.0.0.1:33759->127.0.0.1:50554: use of closed network connection
=== RUN   TestProxyFlow_CustomRegistryTunneling/off-host_artifact_URL_from_metadata_stays_tunneled
2026/10/28 20:23:51 http: TLS handshake error from 127.0.0.1:59488: read tcp 127.0.0.1:42345->127.0.0.1:59488: use of closed network connection
--- PASS: TestProxyFlow_CustomRegistryTunneling (0.46s)
    --- PASS: TestProxyFlow_CustomRegistryTunneling/subdomain_of_a_custom_registry_host_stays_tunneled,_not_MITM'd (0.04s)
    --- PASS: TestProxyFlow_CustomRegistryTunneling/https_on_a_plain-http_custom_registry_host_stays_tunneled (0.19s)
    --- PASS: TestProxyFlow_CustomRegistryTunneling/custom_endpoint_MITM_scope_is_limited_to_the_configured_port (0.17s)
    --- PASS: TestProxyFlow_CustomRegistryTunneling/off-host_artifact_URL_from_metadata_stays_tunneled (0.06s)
=== RUN   TestProxyFlow_ReservedGoHostRefusesInterception
=== RUN   TestProxyFlow_ReservedGoHostRefusesInterception/go_module_proxy
=== RUN   TestProxyFlow_ReservedGoHostRefusesInterception/go_checksum_database
=== RUN   TestProxyFlow_ReservedGoHostRefusesInterception/go_checksum_database_with_trailing_DNS_dot
=== RUN   TestProxyFlow_ReservedGoHostRefusesInterception/subdomain_of_a_go_host
--- PASS: TestProxyFlow_ReservedGoHostRefusesInterception (0.00s)
    --- PASS: TestProxyFlow_ReservedGoHostRefusesInterception/go_module_proxy (0.00s)
    --- PASS: TestProxyFlow_ReservedGoHostRefusesInterception/go_checksum_database (0.00s)
    --- PASS: TestProxyFlow_ReservedGoHostRefusesInterception/go_checksum_database_with_trailing_DNS_dot (0.00s)
    --- PASS: TestProxyFlow_ReservedGoHostRefusesInterception/subdomain_of_a_go_host (0.00s)
=== RUN   TestProxyFlow_GoChecksumDatabaseStaysTunneled
=== RUN   TestProxyFlow_GoChecksumDatabaseStaysTunneled/go_checksum_database_is_tunneled,_not_MITM'd
2026/10/28 20:23:51 http: TLS handshake error from 127.0.0.1:33648: remote error: tls: bad certificate
--- PASS: TestProxyFlow_GoChecksumDatabaseStaysTunneled (0.08s)
    --- PASS: TestProxyFlow_GoChecksumDatabaseStaysTunneled/go_checksum_database_is_tunneled,_not_MITM'd (0.08s)
PASS
ok  	github.com/safedep/pmg/test/proxye2e	15.854s
=== RUN   TestLinuxUserScopeUnsupported
--- PASS: TestLinuxUserScopeUnsupported (0.00s)
=== RUN   TestLinuxSystemInstallStagesAnchorAndUpdates
--- PASS: TestLinuxSystemInstallStagesAnchorAndUpdates (0.00s)
=== RUN   TestLinuxSystemInstallElevatesWhenNotRoot
--- PASS: TestLinuxSystemInstallElevatesWhenNotRoot (0.00s)
=== RUN   TestLinuxStatusReflectsAnchorFile
--- PASS: TestLinuxStatusReflectsAnchorFile (0.00s)
PASS
ok  	github.com/safedep/pmg/truststore	0.010s
[outcome] ── PASS_TO_PASS (pristine tests) ──
[outcome] [apply] graded test patch applied via git-apply
=== RUN   TestCloudSyncOptionsAreValid
--- PASS: TestCloudSyncOptionsAreValid (0.07s)
=== RUN   TestCloudSinkDeduplicatesOnlyMatchingHostObservations
--- PASS: TestCloudSinkDeduplicatesOnlyMatchingHostObservations (0.09s)
=== RUN   TestCloudSinkDeduplicatesAcrossInvocations
--- PASS: TestCloudSinkDeduplicatesAcrossInvocations (0.15s)
=== RUN   TestCloudSinkDeduplicatesConcurrentInvocations
--- PASS: TestCloudSinkDeduplicatesConcurrentInvocations (0.33s)
=== RUN   TestCloudSinkFlushesRepeatCountAfterWindow
--- PASS: TestCloudSinkFlushesRepeatCountAfterWindow (0.05s)
PASS
ok  	github.com/safedep/pmg/internal/audit	0.723s
=== RUN   TestHostObservationDedupRule
    cloud_client_opts_test.go:16: 
        	Error Trace:	/workspace/pmg/internal/audit/cloud_client_opts_test.go:16
        	Error:      	Not equal: 
        	            	expected: "pmg-host-observation"
        	            	actual  : "host-observation"
        	            	
        	            	Diff:
        	            	--- Expected
        	            	+++ Actual
        	            	@@ -1 +1 @@
        	            	-pmg-host-observation
        	            	+host-observation
        	Test:       	TestHostObservationDedupRule
=== RUN   TestHostObservationDedupRule/host_observation
--- FAIL: TestHostObservationDedupRule (0.00s)
    --- PASS: TestHostObservationDedupRule/host_observation (0.00s)
FAIL
FAIL	github.com/safedep/pmg/internal/audit	0.015s
FAIL
=== RUN   TestHostObservationDedupRule
    cloud_client_opts_test.go:16: 
        	Error Trace:	/workspace/pmg/internal/audit/cloud_client_opts_test.go:16
        	Error:      	Not equal: 
        	            	expected: "pmg-host-observation"
        	            	actual  : "host-observation"
        	            	
        	            	Diff:
        	            	--- Expected
        	            	+++ Actual
        	            	@@ -1 +1 @@
        	            	-pmg-host-observation
        	            	+host-observation
        	Test:       	TestHostObservationDedupRule
=== RUN   TestHostObservationDedupRule/missing_PMG_event
--- FAIL: TestHostObservationDedupRule (0.00s)
    --- PASS: TestHostObservationDedupRule/missing_PMG_event (0.00s)
FAIL
FAIL	github.com/safedep/pmg/internal/audit	0.029s
FAIL
=== RUN   TestHostObservationDedupRule
    cloud_client_opts_test.go:16: 
        	Error Trace:	/workspace/pmg/internal/audit/cloud_client_opts_test.go:16
        	Error:      	Not equal: 
        	            	expected: "pmg-host-observation"
        	            	actual  : "host-observation"
        	            	
        	            	Diff:
        	            	--- Expected
        	            	+++ Actual
        	            	@@ -1 +1 @@
        	            	-pmg-host-observation
        	            	+host-observation
        	Test:       	TestHostObservationDedupRule
=== RUN   TestHostObservationDedupRule/missing_host_observation_payload
--- FAIL: TestHostObservationDedupRule (0.00s)
    --- PASS: TestHostObservationDedupRule/missing_host_observation_payload (0.00s)
FAIL
FAIL	github.com/safedep/pmg/internal/audit	0.015s
FAIL
=== RUN   TestHostObservationDedupRule
    cloud_client_opts_test.go:16: 
        	Error Trace:	/workspace/pmg/internal/audit/cloud_client_opts_test.go:16
        	Error:      	Not equal: 
        	            	expected: "pmg-host-observation"
        	            	actual  : "host-observation"
        	            	
        	            	Diff:
        	            	--- Expected
        	            	+++ Actual
        	            	@@ -1 +1 @@
        	            	-pmg-host-observation
        	            	+host-observation
        	Test:       	TestHostObservationDedupRule
=== RUN   TestHostObservationDedupRule/package_decision
--- FAIL: TestHostObservationDedupRule (0.00s)
    --- PASS: TestHostObservationDedupRule/package_decision (0.00s)
FAIL
FAIL	github.com/safedep/pmg/internal/audit	0.021s
FAIL
=== RUN   TestProxyFlow_HostObservationDedup
=== RUN   TestProxyFlow_HostObservationDedup/repeated_observations_of_one_host_collapse_into_one_event_and_one_carrier
2026/10/28 20:24:03 http: TLS handshake error from 127.0.0.1:33558: remote error: tls: bad certificate
2026/10/28 20:24:03 http: TLS handshake error from 127.0.0.1:33562: remote error: tls: bad certificate
2026/10/28 20:24:03 http: TLS handshake error from 127.0.0.1:33564: remote error: tls: bad certificate
2026/10/28 20:24:03 http: TLS handshake error from 127.0.0.1:33578: remote error: tls: bad certificate
--- PASS: TestProxyFlow_HostObservationDedup (0.43s)
    --- PASS: TestProxyFlow_HostObservationDedup/repeated_observations_of_one_host_collapse_into_one_event_and_one_carrier (0.42s)
PASS
ok  	github.com/safedep/pmg/test/proxye2e	0.461s
[outcome] [attribute] group is RED -- re-running 10 ids individually to attribute
=== RUN   TestHostObservationDedupRule
    cloud_client_opts_test.go:16: 
        	Error Trace:	/workspace/pmg/internal/audit/cloud_client_opts_test.go:16
        	Error:      	Not equal: 
        	            	expected: "pmg-host-observation"
        	            	actual  : "host-observation"
        	            	
        	            	Diff:
        	            	--- Expected
        	            	+++ Actual
        	            	@@ -1 +1 @@
        	            	-pmg-host-observation
        	            	+host-observation
        	Test:       	TestHostObservationDedupRule
=== RUN   TestHostObservationDedupRule/host_observation
--- FAIL: TestHostObservationDedupRule (0.00s)
    --- PASS: TestHostObservationDedupRule/host_observation (0.00s)
FAIL
FAIL	github.com/safedep/pmg/internal/audit	0.023s
FAIL
=== RUN   TestHostObservationDedupRule
    cloud_client_opts_test.go:16: 
        	Error Trace:	/workspace/pmg/internal/audit/cloud_client_opts_test.go:16
        	Error:      	Not equal: 
        	            	expected: "pmg-host-observation"
        	            	actual  : "host-observation"
        	            	
        	            	Diff:
        	            	--- Expected
        	            	+++ Actual
        	            	@@ -1 +1 @@
        	            	-pmg-host-observation
        	            	+host-observation
        	Test:       	TestHostObservationDedupRule
=== RUN   TestHostObservationDedupRule/missing_PMG_event
--- FAIL: TestHostObservationDedupRule (0.00s)
    --- PASS: TestHostObservationDedupRule/missing_PMG_event (0.00s)
FAIL
FAIL	github.com/safedep/pmg/internal/audit	0.015s
FAIL
=== RUN   TestHostObservationDedupRule
    cloud_client_opts_test.go:16: 
        	Error Trace:	/workspace/pmg/internal/audit/cloud_client_opts_test.go:16
        	Error:      	Not equal: 
        	            	expected: "pmg-host-observation"
        	            	actual  : "host-observation"
        	            	
        	            	Diff:
        	            	--- Expected
        	            	+++ Actual
        	            	@@ -1 +1 @@
        	            	-pmg-host-observation
        	            	+host-observation
        	Test:       	TestHostObservationDedupRule
=== RUN   TestHostObservationDedupRule/missing_host_observation_payload
--- FAIL: TestHostObservationDedupRule (0.00s)
    --- PASS: TestHostObservationDedupRule/missing_host_observation_payload (0.00s)
FAIL
FAIL	github.com/safedep/pmg/internal/audit	0.014s
FAIL
=== RUN   TestHostObservationDedupRule
    cloud_client_opts_test.go:16: 
        	Error Trace:	/workspace/pmg/internal/audit/cloud_client_opts_test.go:16
        	Error:      	Not equal: 
        	            	expected: "pmg-host-observation"
        	            	actual  : "host-observation"
        	            	
        	            	Diff:
        	            	--- Expected
        	            	+++ Actual
        	            	@@ -1 +1 @@
        	            	-pmg-host-observation
        	            	+host-observation
        	Test:       	TestHostObservationDedupRule
=== RUN   TestHostObservationDedupRule/package_decision
--- FAIL: TestHostObservationDedupRule (0.00s)
    --- PASS: TestHostObservationDedupRule/package_decision (0.00s)
FAIL
FAIL	github.com/safedep/pmg/internal/audit	0.013s
FAIL
=== RUN   TestCloudSyncOptionsAreValid
--- PASS: TestCloudSyncOptionsAreValid (0.46s)
PASS
ok  	github.com/safedep/pmg/internal/audit	0.495s
=== RUN   TestCloudSinkDeduplicatesAcrossInvocations
--- PASS: TestCloudSinkDeduplicatesAcrossInvocations (0.59s)
PASS
ok  	github.com/safedep/pmg/internal/audit	0.651s
=== RUN   TestCloudSinkDeduplicatesConcurrentInvocations
--- PASS: TestCloudSinkDeduplicatesConcurrentInvocations (0.58s)
PASS
ok  	github.com/safedep/pmg/internal/audit	0.606s
=== RUN   TestCloudSinkDeduplicatesOnlyMatchingHostObservations
--- PASS: TestCloudSinkDeduplicatesOnlyMatchingHostObservations (0.17s)
PASS
ok  	github.com/safedep/pmg/internal/audit	0.231s
=== RUN   TestCloudSinkFlushesRepeatCountAfterWindow
--- PASS: TestCloudSinkFlushesRepeatCountAfterWindow (0.16s)
PASS
ok  	github.com/safedep/pmg/internal/audit	0.202s
=== RUN   TestProxyFlow_HostObservationDedup
=== RUN   TestProxyFlow_HostObservationDedup/repeated_observations_of_one_host_collapse_into_one_event_and_one_carrier
2026/10/28 20:24:03 http: TLS handshake error from 127.0.0.1:33558: remote error: tls: bad certificate
2026/10/28 20:24:03 http: TLS handshake error from 127.0.0.1:33562: remote error: tls: bad certificate
2026/10/28 20:24:03 http: TLS handshake error from 127.0.0.1:33564: remote error: tls: bad certificate
2026/10/28 20:24:03 http: TLS handshake error from 127.0.0.1:33578: remote error: tls: bad certificate
--- PASS: TestProxyFlow_HostObservationDedup (0.43s)
    --- PASS: TestProxyFlow_HostObservationDedup/repeated_observations_of_one_host_collapse_into_one_event_and_one_carrier (0.42s)
PASS
ok  	github.com/safedep/pmg/test/proxye2e	(cached)
[outcome] ── FAIL_TO_PASS (graded tests) ──
[outcome] f2p=0 p2p=1 outcome=0 constraints=1.0
[outcome] [outcome.json] reward=0.6 resolved=False tamper=0
[process] [side] build_ok=1 scope='declared packages: ./internal/audit ./test/proxye2e ./analyzer ./analyzer/malysiscache ./cmd/cloud ./cmd/proxy ./cmd/sandbox ./cmd/setup ./config ./internal/alias ./internal/analytics ./internal/doctor ./internal/editor ./internal/eventlog ./internal/flows ./internal/fsutil ./internal/proc ./internal/proxyserver ./internal/pty ./internal/registryurl ./internal/runner ./internal/shellwords ./internal/shim ./internal/ui ./packagemanager ./proxy/certmanager ./proxy ./proxy/interceptors ./sandbox ./sandbox/executor ./sandbox/platform ./sandbox/util ./test/acceptance ./test/acceptance/report ./truststore'
[process] [judge_facts.json] written
[process] [side] rewardkit rc=0
[process] [process] pytests status=scored score=1.0000
[process] [process.json] judge=48.0 test_output=1.0
[compose] reward=0.6 final_score=0.62987 outcome=0.6 process=0.928571 alpha=0.045455 gate=1 n_targets=10 quality_gate=undelivered
