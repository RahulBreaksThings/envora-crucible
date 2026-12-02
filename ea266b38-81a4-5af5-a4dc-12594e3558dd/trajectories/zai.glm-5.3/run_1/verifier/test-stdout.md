[outcome] [filter] module policy: bump-allowed (no pristine go.mod at /opt/pristine/workspace/ctrl_bps_htcondor/go.mod; only go.work* is inadmissible)
[outcome] [apply] agent patch applied to the clean checkout
[outcome] [apply] graded test patch applied via git-apply
[outcome] Running 166 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 166 items

tests/test_common_utils.py .......................                       [ 13%]
tests/test_htcondor_service.py ..................                        [ 24%]
tests/test_lssthtc.py .................................................. [ 54%]
......................................                                   [ 77%]
tests/test_prepare_utils.py .....FF..............................        [100%]

=================================== FAILURES ===================================
_____________ CreatePeriodicReleaseExprTestCase.testMultiplierNone _____________

self = <test_prepare_utils.CreatePeriodicReleaseExprTestCase testMethod=testMultiplierNone>

    def testMultiplierNone(self):
        results = prepare_utils._create_periodic_release_expr(2048, None, 32768, "")
>       self.assertEqual(results, "")
E       AssertionError: 'JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12)' != ''
E       - JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12)

tests/test_prepare_utils.py:569: AssertionError
_____________ CreatePeriodicReleaseExprTestCase.testNoReleaseExpr ______________

self = <test_prepare_utils.CreatePeriodicReleaseExprTestCase testMethod=testNoReleaseExpr>

    def testNoReleaseExpr(self):
        results = prepare_utils._create_periodic_release_expr(2048, 1, 32768, "")
>       self.assertEqual(results, "")
E       AssertionError: 'JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12)' != ''
E       - JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12)

tests/test_prepare_utils.py:565: AssertionError
=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
_________________ HTCondorServiceTestCase.testPrepareProvision _________________
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.dagman_configurator:dagman_configurator.py:115 The following WMS-specific config options were not recognized and will be ignored: DAGMAN_MANAGER_JOB_APPEND_GETENV.
_______________ HTCondorServiceTestCase.testSubmitWithConfigPath _______________
------------------------------ Captured log call -------------------------------
ERROR    lsst.ctrl.bps.htcondor.htcondor_service:htcondor_service.py:214 Problems creating HTCondor submit object from filename: should_not_matter.dag
_____________ HTCondorServiceTestCase.testSubmitWithoutConfigPath ______________
------------------------------ Captured log call -------------------------------
ERROR    lsst.ctrl.bps.htcondor.htcondor_service:htcondor_service.py:214 Problems creating HTCondor submit object from filename: should_not_matter.dag
________________ HTCBackupFilesTestCase.testDestNotInSubmitDir _________________
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:413 Refusing to do backups: target directory '/tmp/tmp6mfzvpn_/submit/001' already exists
____________________ HtcDagTestCase.testWriteMissingJobData ____________________
------------------------------ Captured log call -------------------------------
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:1209 Job orphan doesn't have data (keys: dict_keys([])).
________ HtcTweakJobInfoTestCase.testJobStatusAssignmentJobAbortedEvent ________
------------------------------ Captured log call -------------------------------
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:2218 Could not determine exit status for job '1.0'
_________ HtcTweakJobInfoTestCase.testJobStatusAssignmentJobHeldEvent __________
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.handlers:handlers.py:141 Handler 'JobHeldByUserHandler' raised an exception while processing the ad: KeyError('HoldReasonCode'). Proceeding to the next handler (if any).
WARNING  lsst.ctrl.bps.htcondor.handlers:handlers.py:141 Handler 'JobHeldBySignalHandler' raised an exception while processing the ad: KeyError('HoldReasonCode'). Proceeding to the next handler (if any).
WARNING  lsst.ctrl.bps.htcondor.handlers:handlers.py:141 Handler 'JobHeldByOtherHandler' raised an exception while processing the ad: KeyError('HoldReasonCode'). Proceeding to the next handler (if any).
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:2218 Could not determine exit status for job '1.0'
______ HtcTweakJobInfoTestCase.testJobStatusAssignmentJobTerminatedEvent _______
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.handlers:handlers.py:141 Handler 'JobCompletedWithoutExecTicketHandler' raised an exception while processing the ad: KeyError('ReturnValue'). Proceeding to the next handler (if any).
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:2218 Could not determine exit status for job '1.0'
___ HtcTweakJobInfoTestCase.testJobStatusAssignmentPostScriptTerminatedEvent ___
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.handlers:handlers.py:141 Handler 'JobCompletedWithoutExecTicketHandler' raised an exception while processing the ad: KeyError('ReturnValue'). Proceeding to the next handler (if any).
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:2218 Could not determine exit status for job '1.0'
____________________ HtcTweakJobInfoTestCase.testMissingKey ____________________
------------------------------ Captured log call -------------------------------
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:2170 Missing key 'Cluster' in job: {'Proc': 0, 'Iwd': '/tmp/tmpcnq0ib8o', 'Owner': 'root', 'MyType': None, 'TerminatedNormally': True}
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testDeletedJob
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testDone
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testErrorDagmanFailure
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testErrorDagmanSuccess
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testFutile
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testNotReady
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testPostrun
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testPrerun
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testReady
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testSubmittedHeld
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testSubmittedPending
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testSubmittedRunning
PASSED tests/test_common_utils.py::HtcStatusToWmsStateTestCase::testJobStatus
PASSED tests/test_common_utils.py::HtcStatusToWmsStateTestCase::testNeitherStatus
PASSED tests/test_common_utils.py::HtcStatusToWmsStateTestCase::testNodeStatus
PASSED tests/test_common_utils.py::HtcStatusToWmsStateTestCase::testRetrySuccess
PASSED tests/test_common_utils.py::WmsIdToDirTestCase::testAbsPathId
PASSED tests/test_common_utils.py::WmsIdToDirTestCase::testInvalidIdType
PASSED tests/test_common_utils.py::WmsIdToDirTestCase::testRelPathId
PASSED tests/test_common_utils.py::WmsIdTypeTestCase::testGlobalId
PASSED tests/test_common_utils.py::WmsIdTypeTestCase::testIntId
PASSED tests/test_common_utils.py::WmsIdTypeTestCase::testPathId
PASSED tests/test_common_utils.py::WmsIdTypeTestCase::testUnknownType
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testDefaults
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testDefaultsPath
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testGetStatusGlobal
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testGetStatusLocal
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testGetStatusPath
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testGetStatusUnknownType
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testPingFailure
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testPingPermission
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testPingSuccess
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testPrepare
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testPrepareProvision
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testSubmitWithConfigPath
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testSubmitWithoutConfigPath
PASSED tests/test_htcondor_service.py::RestartTestCase::testAllJobsFinished
PASSED tests/test_htcondor_service.py::RestartTestCase::testAlreadyInQueue
PASSED tests/test_htcondor_service.py::RestartTestCase::testIdNotFound
PASSED tests/test_htcondor_service.py::RestartTestCase::testNoRescueDag
PASSED tests/test_htcondor_service.py::RestartTestCase::testSubmitDirNotFound
PASSED tests/test_lssthtc.py::HTCBackupFilesSinglePathTestCase::testSrcDestSame
PASSED tests/test_lssthtc.py::HTCBackupFilesSinglePathTestCase::testSuccess
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testDestInSubmitDir
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testDestNotInSubmitDir
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testDirectoryNotFound
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testRelativeSubdir
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testSubdags
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testSuccess
PASSED tests/test_lssthtc.py::HTCJobTestCase::testWriteDagCommandsNoop
PASSED tests/test_lssthtc.py::HTCJobTestCase::testWriteDagCommandsNotJob
PASSED tests/test_lssthtc.py::HTCJobTestCase::testWriteDagCommandsPayload
PASSED tests/test_lssthtc.py::HTCJobTestCase::testWriteSubmitFile
PASSED tests/test_lssthtc.py::HTCJobTestCase::testWriteSubmitFileExists
PASSED tests/test_lssthtc.py::HtcCheckDagmanOutputTestCase::test_missing_output_file
PASSED tests/test_lssthtc.py::HtcCheckDagmanOutputTestCase::test_no_messages
PASSED tests/test_lssthtc.py::HtcCheckDagmanOutputTestCase::test_submit_failure
PASSED tests/test_lssthtc.py::HtcCheckDagmanOutputTestCase::test_tmpdir_abort
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testMaxIdleEnvVar
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testMaxIdleGiven
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testMaxIdleInDAGManConfig
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testMaxIdleNotInDAGManConfig
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testMaxJobsIdleParam
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testNoMaxJobsIdle
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteDagSubdir
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteLazySubdag
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteMissingJobData
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testAddingExitStatusFailure
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testAddingExitStatusSuccess
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testDirectAssignments
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testIncompatibleAdPassThru
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentExecuteEvent
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentJobAbortedEvent
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentJobHeldEvent
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentJobTerminatedEvent
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentPostScriptTerminatedEvent
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentReleaseEventForNodeJob
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentReleaseEventMainDagJob
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentSubmitEvent
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testLoggingUnknownLogEvent
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testMissingKey
PASSED tests/test_lssthtc.py::HtcWriteJobCommands::testAllCommands
PASSED tests/test_lssthtc.py::HtcWriteJobCommands::testFinal
PASSED tests/test_lssthtc.py::HtcWriteJobCommands::testNoCommands
PASSED tests/test_lssthtc.py::HtcWriteJobCommands::testPartialCommands
PASSED tests/test_lssthtc.py::ReadDagInfoTestCase::testFileMissing
PASSED tests/test_lssthtc.py::ReadDagNodesLogTestCase::testFileMissing
PASSED tests/test_lssthtc.py::ReadDagNodesLogTestCase::testRegular
PASSED tests/test_lssthtc.py::ReadDagNodesLogTestCase::testSubdags
PASSED tests/test_lssthtc.py::ReadDagStatusTestCase::testFileMissing
PASSED tests/test_lssthtc.py::ReadDagStatusTestCase::testRegular
PASSED tests/test_lssthtc.py::ReadDagStatusTestCase::testSubdags
PASSED tests/test_lssthtc.py::ReadNodeStatusTestCase::testMissingStatusFile
PASSED tests/test_lssthtc.py::ReadNodeStatusTestCase::testServiceJobNotSubmitted
PASSED tests/test_lssthtc.py::ReadNodeStatusTestCase::testSubdagsFailed
PASSED tests/test_lssthtc.py::ReadNodeStatusTestCase::testSubdagsRunning
PASSED tests/test_lssthtc.py::ReadRescueHeadersTestCase::testEmptyFile
PASSED tests/test_lssthtc.py::ReadRescueHeadersTestCase::testFirstLineNotComment
PASSED tests/test_lssthtc.py::ReadRescueHeadersTestCase::testOnlyHeaderLines
PASSED tests/test_lssthtc.py::ReadRescueHeadersTestCase::testTypical
PASSED tests/test_lssthtc.py::ReadRescueHeadersTestCase::testWhitespaceStripped
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testAllDone
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testFromDagJobAttribute
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testInitFakeId
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testMissingLogFiles
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testMissingNodeStatusFile
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testMixedStatuses
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testRunningWorkflow
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testServiceJobPlaceholder
PASSED tests/test_lssthtc.py::SummarizeDagTestCase::test_no_dag_file
PASSED tests/test_lssthtc.py::SummarizeDagTestCase::test_noop
PASSED tests/test_lssthtc.py::SummarizeDagTestCase::test_service
PASSED tests/test_lssthtc.py::SummarizeDagTestCase::test_subdags
PASSED tests/test_lssthtc.py::SummarizeDagTestCase::test_success
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcEscapeDouble
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcEscapeInt
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcEscapeNoSideEffect
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcEscapeQuot
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcEscapeSingle
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcVersion
PASSED tests/test_lssthtc.py::UpdateRescueFileTestCase::testSuccess
PASSED tests/test_lssthtc.py::UpdateRescueHeadersTestCase::testEmptyHeader
PASSED tests/test_lssthtc.py::UpdateRescueHeadersTestCase::testMultipleFailedSubdags
PASSED tests/test_lssthtc.py::UpdateRescueHeadersTestCase::testNoFailedNodesLine
PASSED tests/test_lssthtc.py::UpdateRescueHeadersTestCase::testNoSubdagFailures
PASSED tests/test_lssthtc.py::UpdateRescueHeadersTestCase::testWithFailedSubdag
PASSED tests/test_lssthtc.py::WriteRescueHeadersTestCase::testEmptyList
PASSED tests/test_lssthtc.py::WriteRescueHeadersTestCase::testSingleLine
PASSED tests/test_lssthtc.py::WriteRescueHeadersTestCase::testTypical
PASSED tests/test_prepare_utils.py::CreateCheckJobTestCase::testNodeSetSuccess
PASSED tests/test_prepare_utils.py::CreateCheckJobTestCase::testSuccess
PASSED tests/test_prepare_utils.py::CreateJobTestCase::testNoOverwrite
PASSED tests/test_prepare_utils.py::CreateJobTestCase::testNodesetWithNoRequirements
PASSED tests/test_prepare_utils.py::CreateJobTestCase::testNodesetWithRequirements
PASSED tests/test_prepare_utils.py::CreatePeriodicRemoveExprTestCase::testBasicRemoveExpr
PASSED tests/test_prepare_utils.py::CreatePeriodicRemoveExprTestCase::testBasicRemoveExprMultiplierNone
PASSED tests/test_prepare_utils.py::CreatePeriodicRemoveExprTestCase::testMemoryRemoveExpr
PASSED tests/test_prepare_utils.py::GatherSiteValuesTestCase::testAllThere
PASSED tests/test_prepare_utils.py::GatherSiteValuesTestCase::testAttrsProfile
PASSED tests/test_prepare_utils.py::GatherSiteValuesTestCase::testNotSpecified
PASSED tests/test_prepare_utils.py::GroupToSubdagTestCase::testBlocking
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testLogging
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testNoOutputsNoSharedFilesystem
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testNoOutputsSharedFilesystem
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testWithAnOutputNoSharedFilesystem
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testWithOutputsNoSharedFilesystem
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testWithOutputsSharedFilesystem
PASSED tests/test_prepare_utils.py::ReplaceCmdVarsTestCase::testKeyError
PASSED tests/test_prepare_utils.py::ReplaceWmsVarsTestCase::testAttemptNum
PASSED tests/test_prepare_utils.py::ReplaceWmsVarsTestCase::testNoWmsVar
PASSED tests/test_prepare_utils.py::ReplaceWmsVarsTestCase::testUnrecognized
PASSED tests/test_prepare_utils.py::TranslateDagCmdsTestCase::testPriority
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testArgumentsReplaceWmsVars
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testEnvironmentBasic
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testEnvironmentDoubleQuotes
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testEnvironmentSingleQuotes
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testEnvironmentSpaces
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testPeriodicRemoveNoRetries
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testProfileCached
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testProfileJobCommands
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testRetryUnlessBad
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testRetryUnlessInt
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testRetryUnlessList
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testRetryUnlessNone
FAILED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testMultiplierNone
FAILED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testNoReleaseExpr
=================== 2 failed, 164 passed, 1 warning in 2.26s ===================
<pytest>false</pytest>
[outcome] [attribute] group is RED -- re-running 166 ids individually to attribute
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testDeletedJob
========================= 1 passed, 1 warning in 0.78s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testDone
========================= 1 passed, 1 warning in 0.67s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testErrorDagmanFailure
========================= 1 passed, 1 warning in 0.77s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testErrorDagmanSuccess
========================= 1 passed, 1 warning in 1.00s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testFutile
========================= 1 passed, 1 warning in 1.18s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testNotReady
========================= 1 passed, 1 warning in 0.83s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testPostrun
========================= 1 passed, 1 warning in 0.81s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testPrerun
========================= 1 passed, 1 warning in 0.76s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testReady
========================= 1 passed, 1 warning in 0.75s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testSubmittedHeld
========================= 1 passed, 1 warning in 0.99s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testSubmittedPending
========================= 1 passed, 1 warning in 0.93s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcNodeStatusToWmsStateTestCase::testSubmittedRunning
========================= 1 passed, 1 warning in 1.45s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcStatusToWmsStateTestCase::testJobStatus
========================= 1 passed, 1 warning in 1.27s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcStatusToWmsStateTestCase::testNeitherStatus
========================= 1 passed, 1 warning in 1.24s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcStatusToWmsStateTestCase::testNodeStatus
========================= 1 passed, 1 warning in 1.26s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::HtcStatusToWmsStateTestCase::testRetrySuccess
========================= 1 passed, 1 warning in 0.90s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::WmsIdToDirTestCase::testAbsPathId
========================= 1 passed, 1 warning in 1.00s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::WmsIdToDirTestCase::testInvalidIdType
========================= 1 passed, 1 warning in 0.71s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::WmsIdToDirTestCase::testRelPathId
========================= 1 passed, 1 warning in 0.70s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::WmsIdTypeTestCase::testGlobalId
========================= 1 passed, 1 warning in 0.89s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::WmsIdTypeTestCase::testIntId
========================= 1 passed, 1 warning in 0.72s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::WmsIdTypeTestCase::testPathId
========================= 1 passed, 1 warning in 0.85s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::WmsIdTypeTestCase::testUnknownType
========================= 1 passed, 1 warning in 1.20s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testDefaults
========================= 1 passed, 1 warning in 0.87s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testDefaultsPath
========================= 1 passed, 1 warning in 0.84s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testGetStatusGlobal
========================= 1 passed, 1 warning in 0.88s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testGetStatusLocal
========================= 1 passed, 1 warning in 0.84s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testGetStatusPath
========================= 1 passed, 1 warning in 0.81s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testGetStatusUnknownType
========================= 1 passed, 1 warning in 0.90s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testPingFailure
========================= 1 passed, 1 warning in 0.93s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testPingPermission
========================= 1 passed, 1 warning in 0.96s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testPingSuccess
========================= 1 passed, 1 warning in 0.75s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testPrepare
========================= 1 passed, 1 warning in 1.08s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
_________________ HTCondorServiceTestCase.testPrepareProvision _________________
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.dagman_configurator:dagman_configurator.py:115 The following WMS-specific config options were not recognized and will be ignored: DAGMAN_MANAGER_JOB_APPEND_GETENV.
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testPrepareProvision
========================= 1 passed, 1 warning in 0.79s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
_______________ HTCondorServiceTestCase.testSubmitWithConfigPath _______________
------------------------------ Captured log call -------------------------------
ERROR    lsst.ctrl.bps.htcondor.htcondor_service:htcondor_service.py:214 Problems creating HTCondor submit object from filename: should_not_matter.dag
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testSubmitWithConfigPath
========================= 1 passed, 1 warning in 0.84s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
_____________ HTCondorServiceTestCase.testSubmitWithoutConfigPath ______________
------------------------------ Captured log call -------------------------------
ERROR    lsst.ctrl.bps.htcondor.htcondor_service:htcondor_service.py:214 Problems creating HTCondor submit object from filename: should_not_matter.dag
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::HTCondorServiceTestCase::testSubmitWithoutConfigPath
========================= 1 passed, 1 warning in 1.15s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RestartTestCase::testAllJobsFinished
========================= 1 passed, 1 warning in 1.26s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RestartTestCase::testAlreadyInQueue
========================= 1 passed, 1 warning in 0.94s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RestartTestCase::testIdNotFound
========================= 1 passed, 1 warning in 0.98s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RestartTestCase::testNoRescueDag
========================= 1 passed, 1 warning in 0.91s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RestartTestCase::testSubmitDirNotFound
========================= 1 passed, 1 warning in 0.90s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCBackupFilesSinglePathTestCase::testSrcDestSame
========================= 1 passed, 1 warning in 0.84s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCBackupFilesSinglePathTestCase::testSuccess
========================= 1 passed, 1 warning in 0.88s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testDestInSubmitDir
========================= 1 passed, 1 warning in 0.82s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
________________ HTCBackupFilesTestCase.testDestNotInSubmitDir _________________
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:413 Refusing to do backups: target directory '/tmp/tmpvvks6vus/submit/001' already exists
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testDestNotInSubmitDir
========================= 1 passed, 1 warning in 0.75s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testDirectoryNotFound
========================= 1 passed, 1 warning in 0.70s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testRelativeSubdir
========================= 1 passed, 1 warning in 0.75s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testSubdags
========================= 1 passed, 1 warning in 1.15s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCBackupFilesTestCase::testSuccess
========================= 1 passed, 1 warning in 0.75s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCJobTestCase::testWriteDagCommandsNoop
========================= 1 passed, 1 warning in 0.71s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCJobTestCase::testWriteDagCommandsNotJob
========================= 1 passed, 1 warning in 0.77s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCJobTestCase::testWriteDagCommandsPayload
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCJobTestCase::testWriteSubmitFile
========================= 1 passed, 1 warning in 0.59s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HTCJobTestCase::testWriteSubmitFileExists
========================= 1 passed, 1 warning in 0.59s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcCheckDagmanOutputTestCase::test_missing_output_file
========================= 1 passed, 1 warning in 0.57s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcCheckDagmanOutputTestCase::test_no_messages
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcCheckDagmanOutputTestCase::test_submit_failure
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcCheckDagmanOutputTestCase::test_tmpdir_abort
========================= 1 passed, 1 warning in 0.59s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testMaxIdleEnvVar
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testMaxIdleGiven
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testMaxIdleInDAGManConfig
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testMaxIdleNotInDAGManConfig
========================= 1 passed, 1 warning in 0.66s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testMaxJobsIdleParam
========================= 1 passed, 1 warning in 0.61s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcCreateSubmitFromDagTestCase::testNoMaxJobsIdle
========================= 1 passed, 1 warning in 0.61s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteDagSubdir
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteLazySubdag
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
____________________ HtcDagTestCase.testWriteMissingJobData ____________________
------------------------------ Captured log call -------------------------------
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:1209 Job orphan doesn't have data (keys: dict_keys([])).
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteMissingJobData
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testAddingExitStatusFailure
========================= 1 passed, 1 warning in 0.59s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testAddingExitStatusSuccess
========================= 1 passed, 1 warning in 0.62s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testDirectAssignments
========================= 1 passed, 1 warning in 0.66s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testIncompatibleAdPassThru
========================= 1 passed, 1 warning in 0.61s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentExecuteEvent
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
________ HtcTweakJobInfoTestCase.testJobStatusAssignmentJobAbortedEvent ________
------------------------------ Captured log call -------------------------------
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:2218 Could not determine exit status for job '1.0'
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentJobAbortedEvent
========================= 1 passed, 1 warning in 0.57s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
_________ HtcTweakJobInfoTestCase.testJobStatusAssignmentJobHeldEvent __________
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.handlers:handlers.py:141 Handler 'JobHeldByUserHandler' raised an exception while processing the ad: KeyError('HoldReasonCode'). Proceeding to the next handler (if any).
WARNING  lsst.ctrl.bps.htcondor.handlers:handlers.py:141 Handler 'JobHeldBySignalHandler' raised an exception while processing the ad: KeyError('HoldReasonCode'). Proceeding to the next handler (if any).
WARNING  lsst.ctrl.bps.htcondor.handlers:handlers.py:141 Handler 'JobHeldByOtherHandler' raised an exception while processing the ad: KeyError('HoldReasonCode'). Proceeding to the next handler (if any).
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:2218 Could not determine exit status for job '1.0'
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentJobHeldEvent
========================= 1 passed, 1 warning in 0.57s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
______ HtcTweakJobInfoTestCase.testJobStatusAssignmentJobTerminatedEvent _______
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.handlers:handlers.py:141 Handler 'JobCompletedWithoutExecTicketHandler' raised an exception while processing the ad: KeyError('ReturnValue'). Proceeding to the next handler (if any).
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:2218 Could not determine exit status for job '1.0'
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentJobTerminatedEvent
========================= 1 passed, 1 warning in 0.57s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
___ HtcTweakJobInfoTestCase.testJobStatusAssignmentPostScriptTerminatedEvent ___
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.handlers:handlers.py:141 Handler 'JobCompletedWithoutExecTicketHandler' raised an exception while processing the ad: KeyError('ReturnValue'). Proceeding to the next handler (if any).
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:2218 Could not determine exit status for job '1.0'
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentPostScriptTerminatedEvent
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentReleaseEventForNodeJob
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentReleaseEventMainDagJob
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testJobStatusAssignmentSubmitEvent
========================= 1 passed, 1 warning in 0.67s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testLoggingUnknownLogEvent
========================= 1 passed, 1 warning in 0.77s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
____________________ HtcTweakJobInfoTestCase.testMissingKey ____________________
------------------------------ Captured log call -------------------------------
ERROR    lsst.ctrl.bps.htcondor.lssthtc:lssthtc.py:2170 Missing key 'Cluster' in job: {'Proc': 0, 'Iwd': '/tmp/tmpazia3wml', 'Owner': 'root', 'MyType': None, 'TerminatedNormally': True}
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcTweakJobInfoTestCase::testMissingKey
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcWriteJobCommands::testAllCommands
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcWriteJobCommands::testFinal
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcWriteJobCommands::testNoCommands
========================= 1 passed, 1 warning in 0.67s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcWriteJobCommands::testPartialCommands
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadDagInfoTestCase::testFileMissing
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadDagNodesLogTestCase::testFileMissing
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadDagNodesLogTestCase::testRegular
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadDagNodesLogTestCase::testSubdags
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadDagStatusTestCase::testFileMissing
========================= 1 passed, 1 warning in 0.82s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadDagStatusTestCase::testRegular
========================= 1 passed, 1 warning in 0.76s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadDagStatusTestCase::testSubdags
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadNodeStatusTestCase::testMissingStatusFile
========================= 1 passed, 1 warning in 0.62s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadNodeStatusTestCase::testServiceJobNotSubmitted
========================= 1 passed, 1 warning in 0.61s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadNodeStatusTestCase::testSubdagsFailed
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadNodeStatusTestCase::testSubdagsRunning
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadRescueHeadersTestCase::testEmptyFile
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadRescueHeadersTestCase::testFirstLineNotComment
========================= 1 passed, 1 warning in 0.66s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadRescueHeadersTestCase::testOnlyHeaderLines
========================= 1 passed, 1 warning in 0.76s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadRescueHeadersTestCase::testTypical
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadRescueHeadersTestCase::testWhitespaceStripped
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testAllDone
========================= 1 passed, 1 warning in 0.57s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testFromDagJobAttribute
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testInitFakeId
========================= 1 passed, 1 warning in 0.59s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testMissingLogFiles
========================= 1 passed, 1 warning in 0.59s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testMissingNodeStatusFile
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testMixedStatuses
========================= 1 passed, 1 warning in 0.61s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testRunningWorkflow
========================= 1 passed, 1 warning in 0.62s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadSingleNodeStatusTestCase::testServiceJobPlaceholder
========================= 1 passed, 1 warning in 0.67s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::SummarizeDagTestCase::test_no_dag_file
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::SummarizeDagTestCase::test_noop
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::SummarizeDagTestCase::test_service
========================= 1 passed, 1 warning in 0.68s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::SummarizeDagTestCase::test_subdags
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::SummarizeDagTestCase::test_success
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcEscapeDouble
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcEscapeInt
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcEscapeNoSideEffect
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcEscapeQuot
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcEscapeSingle
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::TestLsstHtc::testHtcVersion
========================= 1 passed, 1 warning in 0.75s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::UpdateRescueFileTestCase::testSuccess
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::UpdateRescueHeadersTestCase::testEmptyHeader
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::UpdateRescueHeadersTestCase::testMultipleFailedSubdags
========================= 1 passed, 1 warning in 0.59s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::UpdateRescueHeadersTestCase::testNoFailedNodesLine
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::UpdateRescueHeadersTestCase::testNoSubdagFailures
========================= 1 passed, 1 warning in 0.59s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::UpdateRescueHeadersTestCase::testWithFailedSubdag
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::WriteRescueHeadersTestCase::testEmptyList
========================= 1 passed, 1 warning in 0.66s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::WriteRescueHeadersTestCase::testSingleLine
========================= 1 passed, 1 warning in 0.66s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::WriteRescueHeadersTestCase::testTypical
========================= 1 passed, 1 warning in 0.76s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::CreateCheckJobTestCase::testNodeSetSuccess
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::CreateCheckJobTestCase::testSuccess
========================= 1 passed, 1 warning in 0.56s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::CreateJobTestCase::testNoOverwrite
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::CreateJobTestCase::testNodesetWithNoRequirements
========================= 1 passed, 1 warning in 0.57s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::CreateJobTestCase::testNodesetWithRequirements
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py F                                            [100%]

=================================== FAILURES ===================================
_____________ CreatePeriodicReleaseExprTestCase.testMultiplierNone _____________

self = <test_prepare_utils.CreatePeriodicReleaseExprTestCase testMethod=testMultiplierNone>

    def testMultiplierNone(self):
        results = prepare_utils._create_periodic_release_expr(2048, None, 32768, "")
>       self.assertEqual(results, "")
E       AssertionError: 'JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12)' != ''
E       - JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12)

tests/test_prepare_utils.py:569: AssertionError
=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testMultiplierNone
========================= 1 failed, 1 warning in 0.59s =========================
<pytest>false</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py F                                            [100%]

=================================== FAILURES ===================================
_____________ CreatePeriodicReleaseExprTestCase.testNoReleaseExpr ______________

self = <test_prepare_utils.CreatePeriodicReleaseExprTestCase testMethod=testNoReleaseExpr>

    def testNoReleaseExpr(self):
        results = prepare_utils._create_periodic_release_expr(2048, 1, 32768, "")
>       self.assertEqual(results, "")
E       AssertionError: 'JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12)' != ''
E       - JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12)

tests/test_prepare_utils.py:565: AssertionError
=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testNoReleaseExpr
========================= 1 failed, 1 warning in 0.60s =========================
<pytest>false</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::CreatePeriodicRemoveExprTestCase::testBasicRemoveExpr
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::CreatePeriodicRemoveExprTestCase::testBasicRemoveExprMultiplierNone
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::CreatePeriodicRemoveExprTestCase::testMemoryRemoveExpr
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GatherSiteValuesTestCase::testAllThere
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GatherSiteValuesTestCase::testAttrsProfile
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GatherSiteValuesTestCase::testNotSpecified
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GroupToSubdagTestCase::testBlocking
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testLogging
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testNoOutputsNoSharedFilesystem
========================= 1 passed, 1 warning in 0.57s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testNoOutputsSharedFilesystem
========================= 1 passed, 1 warning in 0.75s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testWithAnOutputNoSharedFilesystem
========================= 1 passed, 1 warning in 0.68s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testWithOutputsNoSharedFilesystem
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::HandleJobOutputsTestCase::testWithOutputsSharedFilesystem
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::ReplaceCmdVarsTestCase::testKeyError
========================= 1 passed, 1 warning in 0.85s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::ReplaceWmsVarsTestCase::testAttemptNum
========================= 1 passed, 1 warning in 0.69s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::ReplaceWmsVarsTestCase::testNoWmsVar
========================= 1 passed, 1 warning in 0.62s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::ReplaceWmsVarsTestCase::testUnrecognized
========================= 1 passed, 1 warning in 0.62s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateDagCmdsTestCase::testPriority
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testArgumentsReplaceWmsVars
========================= 1 passed, 1 warning in 0.73s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testEnvironmentBasic
========================= 1 passed, 1 warning in 0.68s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testEnvironmentDoubleQuotes
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testEnvironmentSingleQuotes
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testEnvironmentSpaces
========================= 1 passed, 1 warning in 0.66s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testPeriodicRemoveNoRetries
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testProfileCached
========================= 1 passed, 1 warning in 0.75s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testProfileJobCommands
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testRetryUnlessBad
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testRetryUnlessInt
========================= 1 passed, 1 warning in 0.70s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testRetryUnlessList
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testRetryUnlessNone
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] ── PASS_TO_PASS (graded tests, rule B) ──
[outcome] Running 48 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 48 items

tests/test_common_utils.py .                                             [  2%]
tests/test_htcondor_service.py ...........                               [ 25%]
tests/test_htcondor_workflow.py .                                        [ 27%]
tests/test_lssthtc.py .......                                            [ 41%]
tests/test_prepare_utils.py ...F............F...........                 [100%]

=================================== FAILURES ===================================
________ CreatePeriodicReleaseExprTestCase.testMemoryAndUserReleaseExpr ________

self = <test_prepare_utils.CreatePeriodicReleaseExprTestCase testMethod=testMemoryAndUserReleaseExpr>

    def testMemoryAndUserReleaseExpr(self):
        self.maxDiff = None  # so test error shows entire strings
        results = prepare_utils._create_periodic_release_expr(2048, 2, 32768, "True")
        truth = (
            "JobStatus == 5 && NumJobStarts <= JobMaxRetries && "
            "(HoldReasonCode =?= 12 || (HoldReasonCode =?= 34 && HoldReasonSubCode =?= 0 || "
            "HoldReasonCode =?= 3 && HoldReasonSubCode =?= 34) && "
            "min({int(2048 * pow(2, NumJobStarts - 1)), 32768}) < 32768 || "
            "HoldReasonCode =!= 1 && True)"
        )
>       self.assertEqual(results, truth)
E       AssertionError: 'JobS[69 chars] || ((HoldReasonCode =?= 34 && HoldReasonSubCo[155 chars]ue))' != 'JobS[69 chars] || (HoldReasonCode =?= 34 && HoldReasonSubCod[151 chars]rue)'
E       - JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12 || ((HoldReasonCode =?= 34 && HoldReasonSubCode =?= 0 || HoldReasonCode =?= 3 && HoldReasonSubCode =?= 34) && min({int(2048 * pow(2, NumJobStarts - 1)), 32768}) < 32768) || (HoldReasonCode =!= 1 && True))
E       ?                                                                               ^^^^^^^^^^^^^^^^^^^                                                                                                                                                 ^^^^^^^^^^^^^^^^^^^^               -
E       + JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12 || (HoldReasonCode =?= 34 && HoldReasonSubCode =?= 0 || HoldReasonCode =?= 3 && HoldReasonSubCode =?= 34) && min({int(2048 * pow(2, NumJobStarts - 1)), 32768}) < 32768 || HoldReasonCode =!= 1 && True)
E       ?                                                                               ^^^^^^^^^^^^^^^^^^                                                                                                                                                 ^^^^^^^^^^^^^^^^^^

tests/test_prepare_utils.py:609: AssertionError
______________ TranslateCommandLineTestCase.testMakeCommandBasic _______________

self = <test_prepare_utils.TranslateCommandLineTestCase testMethod=testMakeCommandBasic>

    def testMakeCommandBasic(self):
        # Default bpsMakeCommand (True), no executable transfer, no arguments.
        gw, gwjob = self._make_job()
        jobcmds = prepare_utils._translate_command_line(self.cached_vals, gw, gwjob)
        self.assertEqual(jobcmds["getenv"], "True")
        self.assertEqual(jobcmds["executable"], "/dummy/dir/pipetask")
>       self.assertNotIn("transfer_executable", jobcmds)
E       AssertionError: 'transfer_executable' unexpectedly found in {'transfer_executable': 'False', 'executable': '/dummy/dir/pipetask', 'getenv': 'True'}

tests/test_prepare_utils.py:207: AssertionError
=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
____________________ HtcDagTestCase.testWriteWithDagConfig _____________________
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.dagman_configurator:dagman_configurator.py:115 The following WMS-specific config options were not recognized and will be ignored: DAGMAN_MANAGER_JOB_APPEND_GETENV.
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::WmsIdToClusterTestCase::testPath
PASSED tests/test_htcondor_service.py::RestartTestCase::testNoCondorSub
PASSED tests/test_htcondor_service.py::RestartTestCase::testSubmitInfoUnavailable
PASSED tests/test_htcondor_service.py::RestartTestCase::testSuccess
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testAllPresent
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testBpsMakeCommandMissing
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testBpsMakeCommandTrue
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testMissingLsstVersion
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testMissingPayloadCommand
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testMissingSetupEnv
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testPayloadCommandWithoutSetupEnv
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testSetupEnvWithoutLsstVersion
PASSED tests/test_htcondor_workflow.py::HTCondorWorkflowTestCase::testAddToParentWorkflow
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteEdgesAndSpecialJobs
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteWithDagConfig
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteWithoutDagConfig
PASSED tests/test_lssthtc.py::HtcWriteCondorFileTestCase::testSuccess
PASSED tests/test_lssthtc.py::ReadDagInfoTestCase::testPermissionError
PASSED tests/test_lssthtc.py::ReadDagInfoTestCase::testSuccess
PASSED tests/test_lssthtc.py::WriteDagInfoTestCase::testWrite
PASSED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testJustMemoryReleaseExpr
PASSED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testJustUserReleaseExpr
PASSED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testJustUserReleaseExprMultiplierNone
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testBpsMakeCommandFalse
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testClusterLabel
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testFinalJob
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testGlobalNodeset
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testNoOverwriteSpecified
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testNoSection
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testPipetaskLabel
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testSiteNodeset
PASSED tests/test_prepare_utils.py::GenericWorkflowToHTCondorDAG::testLazyWorkflow
PASSED tests/test_prepare_utils.py::GenericWorkflowToHTCondorDAG::testRegularWorkflow
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testEnvironment
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testMakeCommandArguments
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testMakeCommandExecutableEnvVar
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testMakeCommandTransferExecutable
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testPayloadCommandBasic
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testPayloadCommandExecutableEnvVar
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testPayloadCommandStripsNewlines
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testPayloadCommandTransferExecutable
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testEnvironmentWithEnvVars
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testPeriodicRelease
PASSED tests/test_prepare_utils.py::UpdateJobSummaryTestCase::testLazyMapping
PASSED tests/test_prepare_utils.py::UpdateJobSummaryTestCase::testNoEntryLazyMapping
PASSED tests/test_prepare_utils.py::UpdateJobSummaryTestCase::testNoLazyMapping
FAILED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testMemoryAndUserReleaseExpr
FAILED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testMakeCommandBasic
=================== 2 failed, 46 passed, 1 warning in 0.73s ====================
<pytest>false</pytest>
[outcome] [attribute] group is RED -- re-running 48 ids individually to attribute
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_common_utils.py .                                             [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_common_utils.py::WmsIdToClusterTestCase::testPath
========================= 1 passed, 1 warning in 0.74s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RestartTestCase::testNoCondorSub
========================= 1 passed, 1 warning in 0.62s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RestartTestCase::testSubmitInfoUnavailable
========================= 1 passed, 1 warning in 0.61s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RestartTestCase::testSuccess
========================= 1 passed, 1 warning in 0.62s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testAllPresent
========================= 1 passed, 1 warning in 0.58s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testBpsMakeCommandMissing
========================= 1 passed, 1 warning in 0.61s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testBpsMakeCommandTrue
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testMissingLsstVersion
========================= 1 passed, 1 warning in 0.72s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testMissingPayloadCommand
========================= 1 passed, 1 warning in 0.74s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testMissingSetupEnv
========================= 1 passed, 1 warning in 0.87s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testPayloadCommandWithoutSetupEnv
========================= 1 passed, 1 warning in 0.68s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_service.py .                                         [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_service.py::RunSubmissionChecksTestCase::testSetupEnvWithoutLsstVersion
========================= 1 passed, 1 warning in 0.68s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_htcondor_workflow.py .                                        [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_htcondor_workflow.py::HTCondorWorkflowTestCase::testAddToParentWorkflow
========================= 1 passed, 1 warning in 0.62s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteEdgesAndSpecialJobs
========================= 1 passed, 1 warning in 0.64s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
____________________ HtcDagTestCase.testWriteWithDagConfig _____________________
------------------------------ Captured log call -------------------------------
WARNING  lsst.ctrl.bps.htcondor.dagman_configurator:dagman_configurator.py:115 The following WMS-specific config options were not recognized and will be ignored: DAGMAN_MANAGER_JOB_APPEND_GETENV.
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteWithDagConfig
========================= 1 passed, 1 warning in 0.59s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcDagTestCase::testWriteWithoutDagConfig
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::HtcWriteCondorFileTestCase::testSuccess
========================= 1 passed, 1 warning in 0.77s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadDagInfoTestCase::testPermissionError
========================= 1 passed, 1 warning in 0.66s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::ReadDagInfoTestCase::testSuccess
========================= 1 passed, 1 warning in 0.66s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_lssthtc.py .                                                  [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_lssthtc.py::WriteDagInfoTestCase::testWrite
========================= 1 passed, 1 warning in 0.73s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testJustMemoryReleaseExpr
========================= 1 passed, 1 warning in 0.62s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testJustUserReleaseExpr
========================= 1 passed, 1 warning in 0.60s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testJustUserReleaseExprMultiplierNone
========================= 1 passed, 1 warning in 0.59s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py F                                            [100%]

=================================== FAILURES ===================================
________ CreatePeriodicReleaseExprTestCase.testMemoryAndUserReleaseExpr ________

self = <test_prepare_utils.CreatePeriodicReleaseExprTestCase testMethod=testMemoryAndUserReleaseExpr>

    def testMemoryAndUserReleaseExpr(self):
        self.maxDiff = None  # so test error shows entire strings
        results = prepare_utils._create_periodic_release_expr(2048, 2, 32768, "True")
        truth = (
            "JobStatus == 5 && NumJobStarts <= JobMaxRetries && "
            "(HoldReasonCode =?= 12 || (HoldReasonCode =?= 34 && HoldReasonSubCode =?= 0 || "
            "HoldReasonCode =?= 3 && HoldReasonSubCode =?= 34) && "
            "min({int(2048 * pow(2, NumJobStarts - 1)), 32768}) < 32768 || "
            "HoldReasonCode =!= 1 && True)"
        )
>       self.assertEqual(results, truth)
E       AssertionError: 'JobS[69 chars] || ((HoldReasonCode =?= 34 && HoldReasonSubCo[155 chars]ue))' != 'JobS[69 chars] || (HoldReasonCode =?= 34 && HoldReasonSubCod[151 chars]rue)'
E       - JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12 || ((HoldReasonCode =?= 34 && HoldReasonSubCode =?= 0 || HoldReasonCode =?= 3 && HoldReasonSubCode =?= 34) && min({int(2048 * pow(2, NumJobStarts - 1)), 32768}) < 32768) || (HoldReasonCode =!= 1 && True))
E       ?                                                                               ^^^^^^^^^^^^^^^^^^^                                                                                                                                                 ^^^^^^^^^^^^^^^^^^^^               -
E       + JobStatus == 5 && NumJobStarts <= JobMaxRetries && (HoldReasonCode =?= 12 || (HoldReasonCode =?= 34 && HoldReasonSubCode =?= 0 || HoldReasonCode =?= 3 && HoldReasonSubCode =?= 34) && min({int(2048 * pow(2, NumJobStarts - 1)), 32768}) < 32768 || HoldReasonCode =!= 1 && True)
E       ?                                                                               ^^^^^^^^^^^^^^^^^^                                                                                                                                                 ^^^^^^^^^^^^^^^^^^

tests/test_prepare_utils.py:609: AssertionError
=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_prepare_utils.py::CreatePeriodicReleaseExprTestCase::testMemoryAndUserReleaseExpr
========================= 1 failed, 1 warning in 0.66s =========================
<pytest>false</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testBpsMakeCommandFalse
========================= 1 passed, 1 warning in 0.62s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testClusterLabel
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testFinalJob
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testGlobalNodeset
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testNoOverwriteSpecified
========================= 1 passed, 1 warning in 0.66s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testNoSection
========================= 1 passed, 1 warning in 0.69s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testPipetaskLabel
========================= 1 passed, 1 warning in 0.73s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GatherLabelValuesTestCase::testSiteNodeset
========================= 1 passed, 1 warning in 0.72s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GenericWorkflowToHTCondorDAG::testLazyWorkflow
========================= 1 passed, 1 warning in 0.68s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::GenericWorkflowToHTCondorDAG::testRegularWorkflow
========================= 1 passed, 1 warning in 0.90s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testEnvironment
========================= 1 passed, 1 warning in 0.78s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testMakeCommandArguments
========================= 1 passed, 1 warning in 0.77s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py F                                            [100%]

=================================== FAILURES ===================================
______________ TranslateCommandLineTestCase.testMakeCommandBasic _______________

self = <test_prepare_utils.TranslateCommandLineTestCase testMethod=testMakeCommandBasic>

    def testMakeCommandBasic(self):
        # Default bpsMakeCommand (True), no executable transfer, no arguments.
        gw, gwjob = self._make_job()
        jobcmds = prepare_utils._translate_command_line(self.cached_vals, gw, gwjob)
        self.assertEqual(jobcmds["getenv"], "True")
        self.assertEqual(jobcmds["executable"], "/dummy/dir/pipetask")
>       self.assertNotIn("transfer_executable", jobcmds)
E       AssertionError: 'transfer_executable' unexpectedly found in {'transfer_executable': 'False', 'executable': '/dummy/dir/pipetask', 'getenv': 'True'}

tests/test_prepare_utils.py:207: AssertionError
=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testMakeCommandBasic
========================= 1 failed, 1 warning in 0.76s =========================
<pytest>false</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testMakeCommandExecutableEnvVar
========================= 1 passed, 1 warning in 0.70s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testMakeCommandTransferExecutable
========================= 1 passed, 1 warning in 0.79s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testPayloadCommandBasic
========================= 1 passed, 1 warning in 0.65s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testPayloadCommandExecutableEnvVar
========================= 1 passed, 1 warning in 0.61s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testPayloadCommandStripsNewlines
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateCommandLineTestCase::testPayloadCommandTransferExecutable
========================= 1 passed, 1 warning in 0.63s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testEnvironmentWithEnvVars
========================= 1 passed, 1 warning in 0.67s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::TranslateJobCmdsTestCase::testPeriodicRelease
========================= 1 passed, 1 warning in 0.82s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::UpdateJobSummaryTestCase::testLazyMapping
========================= 1 passed, 1 warning in 0.72s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::UpdateJobSummaryTestCase::testNoEntryLazyMapping
========================= 1 passed, 1 warning in 0.66s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/ctrl_bps_htcondor...
============================= test session starts ==============================
platform linux -- Python 3.14.6, pytest-9.1.1, pluggy-1.6.0
rootdir: /workspace/ctrl_bps_htcondor
configfile: ../../opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml
collected 1 item

tests/test_prepare_utils.py .                                            [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49
  /opt/grader-venv/lib/python3.14/site-packages/htcondor/__init__.py:49: UserWarning: Neither the environment variable CONDOR_CONFIG, /etc/condor/, /usr/local/etc/, nor ~condor/ contain a condor_config source. Therefore, we are using a null condor_config.
    _warnings.warn(message)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_prepare_utils.py::UpdateJobSummaryTestCase::testNoLazyMapping
========================= 1 passed, 1 warning in 0.72s =========================
<pytest>true</pytest>
[outcome] ── FAIL_TO_PASS (graded tests) ──
[outcome] f2p=0 p2p=0 outcome=0 constraints=1.0
[outcome] [outcome.json] reward=0.0 resolved=False tamper=0
[process] [side] build check skipped (TASK_LANG=python)
[process] [judge_facts.json] written
[process] [side] rewardkit rc=0
[process] [process] pytests status=scored score=0.5455
[process] [process.json] judge=32.0 test_output=0.5454545454545454
[compose] reward=0.0 final_score=0.0 outcome=0.0 process=0.558442 alpha=0.040001 gate=0 n_targets=48 quality_gate=regressed_passing_tests
