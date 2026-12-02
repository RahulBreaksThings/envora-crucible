/tests/outcome/outcome.py:15: SyntaxWarning: invalid escape sequence '\s'
  * the FORCED-PASS regex uses \s instead of the POSIX [[:space:]] class;
/tests/outcome/outcome.py:317: DeprecationWarning: Python 3.14 will, by default, filter extracted tar archives and reject files or modify their metadata. Use the filter argument to control this behavior.
  tf.extractall(staging)
[outcome] [workspace] derived the agent patch from /tmp/agent_workspace.tgz
[outcome] [filter] module policy: bump-allowed (no pristine go.mod at /opt/pristine/workspace/Gym/go.mod; only go.work* is inadmissible)
[outcome] [apply] agent patch applied to the clean checkout
[outcome] [apply] graded test patch applied via git-apply
[outcome] Running 53 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 63 items

tests/unit_tests/telemetry/test_config.py::test_a_disabled_run_writes_no_telemetry_env_at_all PASSED [  1%]
tests/unit_tests/telemetry/test_config.py::test_a_single_run_id_is_minted_for_the_whole_fleet PASSED [  3%]
tests/unit_tests/telemetry/test_config.py::test_booleans_are_translated_as_1_and_0 PASSED [  4%]
tests/unit_tests/telemetry/test_config.py::test_config_is_translated_into_env_for_spawned_servers PASSED [  6%]
tests/unit_tests/telemetry/test_config.py::test_config_reads_the_telemetry_block_from_a_gym_config PASSED [  7%]
tests/unit_tests/telemetry/test_config.py::test_configure_with_no_block_is_a_no_op PASSED [  9%]
tests/unit_tests/telemetry/test_config.py::test_defaults_are_off_and_gym_shaped PASSED [ 11%]
tests/unit_tests/telemetry/test_config.py::test_disabled_config_produces_no_run_id PASSED [ 12%]
tests/unit_tests/telemetry/test_config.py::test_effective_metrics_switch_follows_env_precedence PASSED [ 14%]
tests/unit_tests/telemetry/test_config.py::test_enabling_via_lens_env_still_carries_yaml_settings_to_servers PASSED [ 15%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[1-True] PASSED [ 17%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[true-True] PASSED [ 19%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[TRUE-True] PASSED [ 20%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[yes-True] PASSED [ 22%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[on-True] PASSED [ 23%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[0-False] PASSED [ 25%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[false-False] PASSED [ 26%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[no-False] PASSED [ 28%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[off-False] PASSED [ 30%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[-False] PASSED [ 31%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[garbage-False] PASSED [ 33%]
tests/unit_tests/telemetry/test_config.py::test_env_wins_over_yaml PASSED [ 34%]
tests/unit_tests/telemetry/test_config.py::test_explicit_env_off_beats_an_enabled_config_block PASSED [ 36%]
tests/unit_tests/telemetry/test_config.py::test_explicit_run_id_is_respected PASSED [ 38%]
tests/unit_tests/telemetry/test_config.py::test_gym_prefix_takes_precedence_over_the_lens_fallback PASSED [ 39%]
tests/unit_tests/telemetry/test_config.py::test_head_server_deps_carry_telemetry_into_server_venvs PASSED [ 41%]
tests/unit_tests/telemetry/test_config.py::test_lens_env_var_alone_enables_telemetry PASSED [ 42%]
tests/unit_tests/telemetry/test_config.py::test_memory_profiling_can_be_enabled_entirely_from_env PASSED [ 44%]
tests/unit_tests/telemetry/test_config.py::test_memory_profiling_config_is_nested_under_telemetry PASSED [ 46%]
tests/unit_tests/telemetry/test_config.py::test_memory_profiling_env_overrides_yaml PASSED [ 47%]
tests/unit_tests/telemetry/test_config.py::test_memory_profiling_env_rejects_invalid_interval PASSED [ 49%]
tests/unit_tests/telemetry/test_config.py::test_memory_profiling_interval_must_be_positive PASSED [ 50%]
tests/unit_tests/telemetry/test_config.py::test_missing_lens_yields_no_requirements_rather_than_an_unpinned_one 
-------------------------------- live log call ---------------------------------
WARNING  nemo_gym.telemetry.setup:setup.py:333 telemetry is enabled but nemo-lens is not installed in this process, so the server venvs will not get it either. Install it with: uv sync --extra telemetry
PASSED                                                                   [ 52%]
tests/unit_tests/telemetry/test_config.py::test_missing_telemetry_block_yields_a_disabled_config PASSED [ 53%]
tests/unit_tests/telemetry/test_config.py::test_nemo_lens_prefix_is_honoured_as_a_fallback PASSED [ 55%]
tests/unit_tests/telemetry/test_config.py::test_no_server_requirements_when_telemetry_is_off PASSED [ 57%]
tests/unit_tests/telemetry/test_config.py::test_none_global_config_yields_a_disabled_config PASSED [ 58%]
tests/unit_tests/telemetry/test_config.py::test_otlp_destination_env_wins_over_yaml PASSED [ 60%]
tests/unit_tests/telemetry/test_config.py::test_otlp_destination_is_translated_into_the_standard_sdk_env_vars PASSED [ 61%]
tests/unit_tests/telemetry/test_config.py::test_server_requirements_include_the_instrumentation_packages PASSED [ 63%]
tests/unit_tests/telemetry/test_config.py::test_server_requirements_pin_the_same_lens_this_process_runs PASSED [ 65%]
tests/unit_tests/telemetry/test_config.py::test_slurm_job_id_becomes_the_run_id PASSED [ 66%]
tests/unit_tests/telemetry/test_config.py::test_telemetry_is_a_reserved_top_level_key PASSED [ 68%]
tests/unit_tests/telemetry/test_config.py::test_unknown_keys_are_preserved_not_rejected PASSED [ 69%]
tests/unit_tests/telemetry/test_config.py::test_unset_otlp_fields_write_nothing PASSED [ 71%]
tests/unit_tests/telemetry/test_fallbacks.py::test_comparison_detects_drift PASSED [ 73%]
tests/unit_tests/telemetry/test_fallbacks.py::test_managed_span_propagates_exceptions PASSED [ 74%]
tests/unit_tests/telemetry/test_fallbacks.py::test_no_op_primitives_are_inert PASSED [ 76%]
tests/unit_tests/telemetry/test_fallbacks.py::test_real_lens_is_used_when_installed PASSED [ 77%]
tests/unit_tests/telemetry/test_fallbacks.py::test_shim_covers_every_lens_fallback PASSED [ 79%]
tests/unit_tests/telemetry/test_fallbacks.py::test_shim_provides_every_expected_name PASSED [ 80%]
tests/unit_tests/telemetry/test_fallbacks.py::test_shim_signatures_match_lens PASSED [ 82%]
tests/unit_tests/telemetry/test_fallbacks.py::test_telemetry_package_imports_without_lens PASSED [ 84%]
tests/unit_tests/telemetry/test_setup.py::test_a_config_object_without_get_yields_a_disabled_config PASSED [ 85%]
tests/unit_tests/telemetry/test_setup.py::test_env_enabled_but_config_disabled_returns_none PASSED [ 87%]
tests/unit_tests/telemetry/test_setup.py::test_init_does_not_import_lens_when_disabled PASSED [ 88%]
tests/unit_tests/telemetry/test_setup.py::test_init_is_idempotent_even_when_disabled PASSED [ 90%]
tests/unit_tests/telemetry/test_setup.py::test_init_returns_none_when_disabled PASSED [ 92%]
tests/unit_tests/telemetry/test_setup.py::test_init_returns_none_when_lens_is_absent PASSED [ 93%]
tests/unit_tests/telemetry/test_setup.py::test_is_telemetry_env_enabled_does_not_require_lens PASSED [ 95%]
tests/unit_tests/telemetry/test_setup.py::test_shutdown_without_init_is_a_no_op PASSED [ 96%]
tests/unit_tests/telemetry/test_span_groups.py::test_gym_groups_are_usable_without_lens 
-------------------------------- live log call ---------------------------------
WARNING  nemo_gym.telemetry.span_groups:span_groups.py:176 nemo-lens: could not register Gym's span groups; no Gym span will be emitted
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/span_groups.py", line 169, in register_span_groups
    SpanRegistry.register(
    ~~~~~~~~~~~~~~~~~~~~~^
        NAMESPACE,
        ^^^^^^^^^^
    ...<2 lines>...
        allow_override=True,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 213, in register
    cls._warn_if_late(namespace)
    ~~~~~~~~~~~~~~~~~^^^^^^^^^^^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 386, in _warn_if_late
    from nemo.lens import handle
  File "/workspace/Gym/tests/unit_tests/telemetry/conftest.py", line 67, in find_spec
    raise ImportError(f"nemo-lens is blocked for this test: {fullname}")
ImportError: nemo-lens is blocked for this test: nemo.lens
PASSED                                                                   [ 98%]
tests/unit_tests/telemetry/test_span_groups.py::test_resolving_a_preset_without_lens_fails_loudly FAILED [100%]

=================================== FAILURES ===================================
______________ test_resolving_a_preset_without_lens_fails_loudly _______________

    def test_resolving_a_preset_without_lens_fails_loudly():
        """Without lens there is nothing to enable, so resolution must raise rather than
        return an empty set — a silent empty result is indistinguishable from a working
        config that happens to trace nothing."""
        with no_lens():
>           with pytest.raises(RuntimeError, match="requires nemo-lens"):
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           Failed: DID NOT RAISE <class 'RuntimeError'>

tests/unit_tests/telemetry/test_span_groups.py:186: Failed
=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
_____ test_missing_lens_yields_no_requirements_rather_than_an_unpinned_one _____
----------------------------- Captured stderr call -----------------------------
WARNING:nemo_gym.telemetry.setup:telemetry is enabled but nemo-lens is not installed in this process, so the server venvs will not get it either. Install it with: uv sync --extra telemetry
------------------------------ Captured log call -------------------------------
WARNING  nemo_gym.telemetry.setup:setup.py:333 telemetry is enabled but nemo-lens is not installed in this process, so the server venvs will not get it either. Install it with: uv sync --extra telemetry
___________________ test_gym_groups_are_usable_without_lens ____________________
----------------------------- Captured stderr call -----------------------------
WARNING:nemo_gym.telemetry.span_groups:nemo-lens: could not register Gym's span groups; no Gym span will be emitted
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/span_groups.py", line 169, in register_span_groups
    SpanRegistry.register(
    ~~~~~~~~~~~~~~~~~~~~~^
        NAMESPACE,
        ^^^^^^^^^^
    ...<2 lines>...
        allow_override=True,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 213, in register
    cls._warn_if_late(namespace)
    ~~~~~~~~~~~~~~~~~^^^^^^^^^^^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 386, in _warn_if_late
    from nemo.lens import handle
  File "/workspace/Gym/tests/unit_tests/telemetry/conftest.py", line 67, in find_spec
    raise ImportError(f"nemo-lens is blocked for this test: {fullname}")
ImportError: nemo-lens is blocked for this test: nemo.lens
------------------------------ Captured log call -------------------------------
WARNING  nemo_gym.telemetry.span_groups:span_groups.py:176 nemo-lens: could not register Gym's span groups; no Gym span will be emitted
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/span_groups.py", line 169, in register_span_groups
    SpanRegistry.register(
    ~~~~~~~~~~~~~~~~~~~~~^
        NAMESPACE,
        ^^^^^^^^^^
    ...<2 lines>...
        allow_override=True,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 213, in register
    cls._warn_if_late(namespace)
    ~~~~~~~~~~~~~~~~~^^^^^^^^^^^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 386, in _warn_if_late
    from nemo.lens import handle
  File "/workspace/Gym/tests/unit_tests/telemetry/conftest.py", line 67, in find_spec
    raise ImportError(f"nemo-lens is blocked for this test: {fullname}")
ImportError: nemo-lens is blocked for this test: nemo.lens
------- generated xml file: /tmp/verifier_work/junit-ao7pkrb4/pytest.xml -------
============================== slowest durations ===============================
0.71s call     tests/unit_tests/telemetry/test_config.py::test_telemetry_is_a_reserved_top_level_key

(188 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_a_disabled_run_writes_no_telemetry_env_at_all
PASSED tests/unit_tests/telemetry/test_config.py::test_a_single_run_id_is_minted_for_the_whole_fleet
PASSED tests/unit_tests/telemetry/test_config.py::test_booleans_are_translated_as_1_and_0
PASSED tests/unit_tests/telemetry/test_config.py::test_config_is_translated_into_env_for_spawned_servers
PASSED tests/unit_tests/telemetry/test_config.py::test_config_reads_the_telemetry_block_from_a_gym_config
PASSED tests/unit_tests/telemetry/test_config.py::test_configure_with_no_block_is_a_no_op
PASSED tests/unit_tests/telemetry/test_config.py::test_defaults_are_off_and_gym_shaped
PASSED tests/unit_tests/telemetry/test_config.py::test_disabled_config_produces_no_run_id
PASSED tests/unit_tests/telemetry/test_config.py::test_effective_metrics_switch_follows_env_precedence
PASSED tests/unit_tests/telemetry/test_config.py::test_enabling_via_lens_env_still_carries_yaml_settings_to_servers
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[1-True]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[true-True]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[TRUE-True]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[yes-True]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[on-True]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[0-False]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[false-False]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[no-False]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[off-False]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[-False]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[garbage-False]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_wins_over_yaml
PASSED tests/unit_tests/telemetry/test_config.py::test_explicit_env_off_beats_an_enabled_config_block
PASSED tests/unit_tests/telemetry/test_config.py::test_explicit_run_id_is_respected
PASSED tests/unit_tests/telemetry/test_config.py::test_gym_prefix_takes_precedence_over_the_lens_fallback
PASSED tests/unit_tests/telemetry/test_config.py::test_head_server_deps_carry_telemetry_into_server_venvs
PASSED tests/unit_tests/telemetry/test_config.py::test_lens_env_var_alone_enables_telemetry
PASSED tests/unit_tests/telemetry/test_config.py::test_memory_profiling_can_be_enabled_entirely_from_env
PASSED tests/unit_tests/telemetry/test_config.py::test_memory_profiling_config_is_nested_under_telemetry
PASSED tests/unit_tests/telemetry/test_config.py::test_memory_profiling_env_overrides_yaml
PASSED tests/unit_tests/telemetry/test_config.py::test_memory_profiling_env_rejects_invalid_interval
PASSED tests/unit_tests/telemetry/test_config.py::test_memory_profiling_interval_must_be_positive
PASSED tests/unit_tests/telemetry/test_config.py::test_missing_lens_yields_no_requirements_rather_than_an_unpinned_one
PASSED tests/unit_tests/telemetry/test_config.py::test_missing_telemetry_block_yields_a_disabled_config
PASSED tests/unit_tests/telemetry/test_config.py::test_nemo_lens_prefix_is_honoured_as_a_fallback
PASSED tests/unit_tests/telemetry/test_config.py::test_no_server_requirements_when_telemetry_is_off
PASSED tests/unit_tests/telemetry/test_config.py::test_none_global_config_yields_a_disabled_config
PASSED tests/unit_tests/telemetry/test_config.py::test_otlp_destination_env_wins_over_yaml
PASSED tests/unit_tests/telemetry/test_config.py::test_otlp_destination_is_translated_into_the_standard_sdk_env_vars
PASSED tests/unit_tests/telemetry/test_config.py::test_server_requirements_include_the_instrumentation_packages
PASSED tests/unit_tests/telemetry/test_config.py::test_server_requirements_pin_the_same_lens_this_process_runs
PASSED tests/unit_tests/telemetry/test_config.py::test_slurm_job_id_becomes_the_run_id
PASSED tests/unit_tests/telemetry/test_config.py::test_telemetry_is_a_reserved_top_level_key
PASSED tests/unit_tests/telemetry/test_config.py::test_unknown_keys_are_preserved_not_rejected
PASSED tests/unit_tests/telemetry/test_config.py::test_unset_otlp_fields_write_nothing
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_comparison_detects_drift
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_managed_span_propagates_exceptions
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_no_op_primitives_are_inert
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_real_lens_is_used_when_installed
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_shim_covers_every_lens_fallback
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_shim_provides_every_expected_name
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_shim_signatures_match_lens
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_telemetry_package_imports_without_lens
PASSED tests/unit_tests/telemetry/test_setup.py::test_a_config_object_without_get_yields_a_disabled_config
PASSED tests/unit_tests/telemetry/test_setup.py::test_env_enabled_but_config_disabled_returns_none
PASSED tests/unit_tests/telemetry/test_setup.py::test_init_does_not_import_lens_when_disabled
PASSED tests/unit_tests/telemetry/test_setup.py::test_init_is_idempotent_even_when_disabled
PASSED tests/unit_tests/telemetry/test_setup.py::test_init_returns_none_when_disabled
PASSED tests/unit_tests/telemetry/test_setup.py::test_init_returns_none_when_lens_is_absent
PASSED tests/unit_tests/telemetry/test_setup.py::test_is_telemetry_env_enabled_does_not_require_lens
PASSED tests/unit_tests/telemetry/test_setup.py::test_shutdown_without_init_is_a_no_op
PASSED tests/unit_tests/telemetry/test_span_groups.py::test_gym_groups_are_usable_without_lens
FAILED tests/unit_tests/telemetry/test_span_groups.py::test_resolving_a_preset_without_lens_fails_loudly
=================== 1 failed, 62 passed, 1 warning in 0.92s ====================
<pytest>false</pytest>
[outcome] [attribute] group is RED -- re-running 53 ids individually to attribute
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_a_disabled_run_writes_no_telemetry_env_at_all PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-3hpigubb/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_a_disabled_run_writes_no_telemetry_env_at_all
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_a_single_run_id_is_minted_for_the_whole_fleet PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-5oosdza7/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_a_single_run_id_is_minted_for_the_whole_fleet
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_booleans_are_translated_as_1_and_0 PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-9fr_szs2/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_booleans_are_translated_as_1_and_0
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_config_is_translated_into_env_for_spawned_servers PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-9a5ramfx/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_config_is_translated_into_env_for_spawned_servers
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_config_reads_the_telemetry_block_from_a_gym_config PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-o2birdia/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_config_reads_the_telemetry_block_from_a_gym_config
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_configure_with_no_block_is_a_no_op PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-r5ljzz0u/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_configure_with_no_block_is_a_no_op
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_defaults_are_off_and_gym_shaped PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-b071eq26/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_defaults_are_off_and_gym_shaped
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_disabled_config_produces_no_run_id PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-jhtnbqor/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_disabled_config_produces_no_run_id
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_effective_metrics_switch_follows_env_precedence PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-f_6u0zgu/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_effective_metrics_switch_follows_env_precedence
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_enabling_via_lens_env_still_carries_yaml_settings_to_servers PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-_soepjt9/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_enabling_via_lens_env_still_carries_yaml_settings_to_servers
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 11 items

tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[1-True] PASSED [  9%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[true-True] PASSED [ 18%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[TRUE-True] PASSED [ 27%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[yes-True] PASSED [ 36%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[on-True] PASSED [ 45%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[0-False] PASSED [ 54%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[false-False] PASSED [ 63%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[no-False] PASSED [ 72%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[off-False] PASSED [ 81%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[-False] PASSED [ 90%]
tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[garbage-False] PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-dh27wvy5/pytest.xml -------
============================== slowest durations ===============================

(33 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[1-True]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[true-True]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[TRUE-True]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[yes-True]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[on-True]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[0-False]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[false-False]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[no-False]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[off-False]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[-False]
PASSED tests/unit_tests/telemetry/test_config.py::test_env_enabled_parsing[garbage-False]
======================== 11 passed, 1 warning in 0.07s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_env_wins_over_yaml PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-cux2_c2f/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_env_wins_over_yaml
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_explicit_env_off_beats_an_enabled_config_block PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-h9s61cxa/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_explicit_env_off_beats_an_enabled_config_block
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_explicit_run_id_is_respected PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-7306vzda/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_explicit_run_id_is_respected
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_gym_prefix_takes_precedence_over_the_lens_fallback PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-9m6cupbd/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_gym_prefix_takes_precedence_over_the_lens_fallback
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_head_server_deps_carry_telemetry_into_server_venvs PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-th05ii0f/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_head_server_deps_carry_telemetry_into_server_venvs
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_lens_env_var_alone_enables_telemetry PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-nbpyqxls/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_lens_env_var_alone_enables_telemetry
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_memory_profiling_can_be_enabled_entirely_from_env PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-wgl40zv0/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_memory_profiling_can_be_enabled_entirely_from_env
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_memory_profiling_config_is_nested_under_telemetry PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-imik3bw0/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_memory_profiling_config_is_nested_under_telemetry
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_memory_profiling_env_overrides_yaml PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-5b526qjv/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_memory_profiling_env_overrides_yaml
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_memory_profiling_env_rejects_invalid_interval PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-uqmu1qnv/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_memory_profiling_env_rejects_invalid_interval
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_memory_profiling_interval_must_be_positive PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-kmeum2q8/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_memory_profiling_interval_must_be_positive
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_missing_lens_yields_no_requirements_rather_than_an_unpinned_one 
-------------------------------- live log call ---------------------------------
WARNING  nemo_gym.telemetry.setup:setup.py:333 telemetry is enabled but nemo-lens is not installed in this process, so the server venvs will not get it either. Install it with: uv sync --extra telemetry
PASSED                                                                   [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
_____ test_missing_lens_yields_no_requirements_rather_than_an_unpinned_one _____
----------------------------- Captured stderr call -----------------------------
WARNING:nemo_gym.telemetry.setup:telemetry is enabled but nemo-lens is not installed in this process, so the server venvs will not get it either. Install it with: uv sync --extra telemetry
------------------------------ Captured log call -------------------------------
WARNING  nemo_gym.telemetry.setup:setup.py:333 telemetry is enabled but nemo-lens is not installed in this process, so the server venvs will not get it either. Install it with: uv sync --extra telemetry
------- generated xml file: /tmp/verifier_work/junit-3qtmvih2/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_missing_lens_yields_no_requirements_rather_than_an_unpinned_one
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_missing_telemetry_block_yields_a_disabled_config PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-ip3ligx8/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_missing_telemetry_block_yields_a_disabled_config
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_nemo_lens_prefix_is_honoured_as_a_fallback PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-yhkp049t/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_nemo_lens_prefix_is_honoured_as_a_fallback
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_no_server_requirements_when_telemetry_is_off PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-_d3y8qm6/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_no_server_requirements_when_telemetry_is_off
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_none_global_config_yields_a_disabled_config PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-wwcv7got/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_none_global_config_yields_a_disabled_config
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_otlp_destination_env_wins_over_yaml PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-ey4x1k17/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_otlp_destination_env_wins_over_yaml
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_otlp_destination_is_translated_into_the_standard_sdk_env_vars PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-bb9ns29l/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_otlp_destination_is_translated_into_the_standard_sdk_env_vars
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_server_requirements_include_the_instrumentation_packages PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-k7_ralr7/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_server_requirements_include_the_instrumentation_packages
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_server_requirements_pin_the_same_lens_this_process_runs PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-fxxn8ryw/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_server_requirements_pin_the_same_lens_this_process_runs
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_slurm_job_id_becomes_the_run_id PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-svnoymq6/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_slurm_job_id_becomes_the_run_id
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_telemetry_is_a_reserved_top_level_key PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-ea_qw4rl/pytest.xml -------
============================== slowest durations ===============================
0.68s call     tests/unit_tests/telemetry/test_config.py::test_telemetry_is_a_reserved_top_level_key

(2 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_telemetry_is_a_reserved_top_level_key
========================= 1 passed, 1 warning in 0.74s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_unknown_keys_are_preserved_not_rejected PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-a59hx2ed/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_unknown_keys_are_preserved_not_rejected
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_config.py::test_unset_otlp_fields_write_nothing PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-4082zhgs/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_config.py::test_unset_otlp_fields_write_nothing
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_fallbacks.py::test_comparison_detects_drift PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-_e_iwekz/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_comparison_detects_drift
========================= 1 passed, 1 warning in 0.04s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_fallbacks.py::test_managed_span_propagates_exceptions PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-qryn2uum/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_managed_span_propagates_exceptions
========================= 1 passed, 1 warning in 0.04s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_fallbacks.py::test_no_op_primitives_are_inert PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-9ixgaxih/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_no_op_primitives_are_inert
========================= 1 passed, 1 warning in 0.04s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_fallbacks.py::test_real_lens_is_used_when_installed PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-7fuk_3vz/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_real_lens_is_used_when_installed
========================= 1 passed, 1 warning in 0.03s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_fallbacks.py::test_shim_covers_every_lens_fallback PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-mx6ff9q_/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_shim_covers_every_lens_fallback
========================= 1 passed, 1 warning in 0.04s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_fallbacks.py::test_shim_provides_every_expected_name PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-ah_4m6e0/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_shim_provides_every_expected_name
========================= 1 passed, 1 warning in 0.04s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_fallbacks.py::test_shim_signatures_match_lens PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-7ij73126/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_shim_signatures_match_lens
========================= 1 passed, 1 warning in 0.04s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_fallbacks.py::test_telemetry_package_imports_without_lens PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-5z8r0ff8/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_fallbacks.py::test_telemetry_package_imports_without_lens
========================= 1 passed, 1 warning in 0.04s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_setup.py::test_a_config_object_without_get_yields_a_disabled_config PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-1kzjfkdp/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_setup.py::test_a_config_object_without_get_yields_a_disabled_config
========================= 1 passed, 1 warning in 0.05s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_setup.py::test_env_enabled_but_config_disabled_returns_none PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-37z68_lg/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_setup.py::test_env_enabled_but_config_disabled_returns_none
========================= 1 passed, 1 warning in 0.05s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_setup.py::test_init_does_not_import_lens_when_disabled PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-tj3u3pw8/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_setup.py::test_init_does_not_import_lens_when_disabled
========================= 1 passed, 1 warning in 0.05s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_setup.py::test_init_is_idempotent_even_when_disabled PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-025xn0tx/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_setup.py::test_init_is_idempotent_even_when_disabled
========================= 1 passed, 1 warning in 0.05s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_setup.py::test_init_returns_none_when_disabled PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-yci9moga/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_setup.py::test_init_returns_none_when_disabled
========================= 1 passed, 1 warning in 0.05s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_setup.py::test_init_returns_none_when_lens_is_absent PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-opkid_29/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_setup.py::test_init_returns_none_when_lens_is_absent
========================= 1 passed, 1 warning in 0.05s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_setup.py::test_is_telemetry_env_enabled_does_not_require_lens PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-jkfn5w9k/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_setup.py::test_is_telemetry_env_enabled_does_not_require_lens
========================= 1 passed, 1 warning in 0.06s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_setup.py::test_shutdown_without_init_is_a_no_op PASSED [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
------- generated xml file: /tmp/verifier_work/junit-fzhh899u/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_setup.py::test_shutdown_without_init_is_a_no_op
========================= 1 passed, 1 warning in 0.05s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_span_groups.py::test_gym_groups_are_usable_without_lens 
-------------------------------- live log call ---------------------------------
WARNING  nemo_gym.telemetry.span_groups:span_groups.py:176 nemo-lens: could not register Gym's span groups; no Gym span will be emitted
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/span_groups.py", line 169, in register_span_groups
    SpanRegistry.register(
    ~~~~~~~~~~~~~~~~~~~~~^
        NAMESPACE,
        ^^^^^^^^^^
    ...<2 lines>...
        allow_override=True,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 213, in register
    cls._warn_if_late(namespace)
    ~~~~~~~~~~~~~~~~~^^^^^^^^^^^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 386, in _warn_if_late
    from nemo.lens import handle
  File "/workspace/Gym/tests/unit_tests/telemetry/conftest.py", line 67, in find_spec
    raise ImportError(f"nemo-lens is blocked for this test: {fullname}")
ImportError: nemo-lens is blocked for this test: nemo.lens
PASSED                                                                   [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
___________________ test_gym_groups_are_usable_without_lens ____________________
----------------------------- Captured stderr call -----------------------------
WARNING:nemo_gym.telemetry.span_groups:nemo-lens: could not register Gym's span groups; no Gym span will be emitted
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/span_groups.py", line 169, in register_span_groups
    SpanRegistry.register(
    ~~~~~~~~~~~~~~~~~~~~~^
        NAMESPACE,
        ^^^^^^^^^^
    ...<2 lines>...
        allow_override=True,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 213, in register
    cls._warn_if_late(namespace)
    ~~~~~~~~~~~~~~~~~^^^^^^^^^^^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 386, in _warn_if_late
    from nemo.lens import handle
  File "/workspace/Gym/tests/unit_tests/telemetry/conftest.py", line 67, in find_spec
    raise ImportError(f"nemo-lens is blocked for this test: {fullname}")
ImportError: nemo-lens is blocked for this test: nemo.lens
------------------------------ Captured log call -------------------------------
WARNING  nemo_gym.telemetry.span_groups:span_groups.py:176 nemo-lens: could not register Gym's span groups; no Gym span will be emitted
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/span_groups.py", line 169, in register_span_groups
    SpanRegistry.register(
    ~~~~~~~~~~~~~~~~~~~~~^
        NAMESPACE,
        ^^^^^^^^^^
    ...<2 lines>...
        allow_override=True,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 213, in register
    cls._warn_if_late(namespace)
    ~~~~~~~~~~~~~~~~~^^^^^^^^^^^
  File "/workspace/Lens/src/nemo/lens/groups.py", line 386, in _warn_if_late
    from nemo.lens import handle
  File "/workspace/Gym/tests/unit_tests/telemetry/conftest.py", line 67, in find_spec
    raise ImportError(f"nemo-lens is blocked for this test: {fullname}")
ImportError: nemo-lens is blocked for this test: nemo.lens
------- generated xml file: /tmp/verifier_work/junit-yk310uc9/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_span_groups.py::test_gym_groups_are_usable_without_lens
========================= 1 passed, 1 warning in 0.04s =========================
<pytest>true</pytest>
[outcome] Running 1 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 1 item

tests/unit_tests/telemetry/test_span_groups.py::test_resolving_a_preset_without_lens_fails_loudly FAILED [100%]

=================================== FAILURES ===================================
______________ test_resolving_a_preset_without_lens_fails_loudly _______________

    def test_resolving_a_preset_without_lens_fails_loudly():
        """Without lens there is nothing to enable, so resolution must raise rather than
        return an empty set — a silent empty result is indistinguishable from a working
        config that happens to trace nothing."""
        with no_lens():
>           with pytest.raises(RuntimeError, match="requires nemo-lens"):
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           Failed: DID NOT RAISE <class 'RuntimeError'>

tests/unit_tests/telemetry/test_span_groups.py:186: Failed
=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
------- generated xml file: /tmp/verifier_work/junit-oyk2yxkk/pytest.xml -------
============================== slowest durations ===============================

(3 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
FAILED tests/unit_tests/telemetry/test_span_groups.py::test_resolving_a_preset_without_lens_fails_loudly
========================= 1 failed, 1 warning in 0.06s =========================
<pytest>false</pytest>
[outcome] ── PASS_TO_PASS (graded tests, rule B) ──
[outcome] Running 12 tests in /workspace/Gym...
============================= test session starts ==============================
platform linux -- Python 3.13.14, pytest-9.0.3, pluggy-1.6.0 -- /opt/grader-venv/bin/python
rootdir: /workspace/Gym
configfile: pyproject.toml
plugins: anyio-4.15.1, hydra-core-1.3.6, asyncio-1.3.0, xdist-3.8.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 12 items

tests/unit_tests/telemetry/test_propagation.py::test_client_span_records_method_and_status 
-------------------------------- live log setup --------------------------------
WARNING  nemo.lens.providers:providers.py:502 No nv.dl.rank resource attribute was supplied, so telemetry from this process cannot be filtered by rank in the collector, and service.instance.id is not rank-derived. Pass resource_attributes={nv.dl.rank: rank, nv.dl.world_size: world_size} to setup_telemetry(), or set OTEL_RESOURCE_ATTRIBUTES=nv.dl.rank=<rank> in the process environment when you cannot reach the call site (a spawned worker, an exec'd relaunch). A genuinely single-process caller can pass rank 0, or supply its own service.instance.id, to silence this.
PASSED                                                                   [  8%]
------------------------------ live log teardown -------------------------------
ERROR    asyncio:base_events.py:1889 Unclosed client session
client_session: <aiohttp.client.ClientSession object at 0xffff8dc1c7d0>
ERROR    asyncio:base_events.py:1889 Unclosed connector
connections: ['deque([(<aiohttp.client_proto.ResponseHandler object at 0xffff8dc04fa0>, 819785.790802463)])']
connector: <aiohttp.connector.TCPConnector object at 0xffff8dc1cb90>

tests/unit_tests/telemetry/test_propagation.py::test_client_span_url_attribute_drops_the_query_string 
-------------------------------- live log setup --------------------------------
WARNING  nemo.lens.providers:providers.py:502 No nv.dl.rank resource attribute was supplied, so telemetry from this process cannot be filtered by rank in the collector, and service.instance.id is not rank-derived. Pass resource_attributes={nv.dl.rank: rank, nv.dl.world_size: world_size} to setup_telemetry(), or set OTEL_RESOURCE_ATTRIBUTES=nv.dl.rank=<rank> in the process environment when you cannot reach the call site (a spawned worker, an exec'd relaunch). A genuinely single-process caller can pass rank 0, or supply its own service.instance.id, to silence this.
PASSED                                                                   [ 16%]
------------------------------ live log teardown -------------------------------
ERROR    asyncio:base_events.py:1889 Unclosed client session
client_session: <aiohttp.client.ClientSession object at 0xffff8dc1e850>
ERROR    asyncio:base_events.py:1889 Unclosed connector
connections: ['deque([(<aiohttp.client_proto.ResponseHandler object at 0xffff8dc04b40>, 819786.379800113)])']
connector: <aiohttp.connector.TCPConnector object at 0xffff8dc1e710>

tests/unit_tests/telemetry/test_propagation.py::test_no_spans_when_the_http_client_group_is_disabled 
-------------------------------- live log setup --------------------------------
WARNING  nemo.lens.providers:providers.py:502 No nv.dl.rank resource attribute was supplied, so telemetry from this process cannot be filtered by rank in the collector, and service.instance.id is not rank-derived. Pass resource_attributes={nv.dl.rank: rank, nv.dl.world_size: world_size} to setup_telemetry(), or set OTEL_RESOURCE_ATTRIBUTES=nv.dl.rank=<rank> in the process environment when you cannot reach the call site (a spawned worker, an exec'd relaunch). A genuinely single-process caller can pass rank 0, or supply its own service.instance.id, to silence this.
PASSED                                                                   [ 25%]
------------------------------ live log teardown -------------------------------
ERROR    asyncio:base_events.py:1889 Unclosed client session
client_session: <aiohttp.client.ClientSession object at 0xffff8dc1efd0>
ERROR    asyncio:base_events.py:1889 Unclosed connector
connections: ['deque([(<aiohttp.client_proto.ResponseHandler object at 0xffff8dc04bb0>, 819786.40796198)])']
connector: <aiohttp.connector.TCPConnector object at 0xffff8dc1f250>

tests/unit_tests/telemetry/test_setup.py::test_each_server_reports_itself_as_a_single_rank_world 
-------------------------------- live log call ---------------------------------
WARNING  nemo_gym.telemetry.setup:setup.py:480 nemo-lens: telemetry setup failed; continuing without it
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/setup.py", line 478, in init_telemetry
    handle = setup_telemetry(config, resource_attributes=attrs)
  File "/workspace/Gym/tests/unit_tests/telemetry/test_setup.py", line 286, in capture
    raise RuntimeError("stop here")
RuntimeError: stop here
PASSED                                                                   [ 33%]
tests/unit_tests/telemetry/test_setup.py::test_init_reuses_lens_initialised_by_another_library 
-------------------------------- live log call ---------------------------------
INFO     nemo_gym.telemetry.setup:setup.py:447 nemo-lens telemetry was already initialised in this process by another library; Gym is joining that setup, so its own telemetry config is ignored here
PASSED                                                                   [ 41%]
tests/unit_tests/telemetry/test_setup.py::test_invalid_env_disables_rather_than_crashing_the_server 
-------------------------------- live log call ---------------------------------
WARNING  nemo_gym.telemetry.setup:setup.py:459 nemo-lens: invalid telemetry environment; telemetry disabled
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/setup.py", line 454, in init_telemetry
    config = NemoLensConfig.from_env(
        prefix=_OTEL_PREFIX,
        fallback_prefix=_OTEL_FALLBACK_PREFIX,
    )
  File "/workspace/Lens/src/nemo/lens/config.py", line 144, in from_env
    traces_enabled=_bool("TRACES_ENABLED", True),
                   ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/Lens/src/nemo/lens/config.py", line 116, in _bool
    raise ValueError(
    ...<2 lines>...
    )
ValueError: Invalid boolean for NEMO_GYM_OTEL_TRACES_ENABLED: 'not-a-bool'. Expected '1'/'0', 'true'/'false', 'yes'/'no', 'on'/'off'.
PASSED                                                                   [ 50%]
tests/unit_tests/telemetry/test_setup.py::test_reused_lens_still_enables_gym_span_groups 
-------------------------------- live log setup --------------------------------
WARNING  opentelemetry.trace:__init__.py:556 Overriding of current TracerProvider is not allowed
-------------------------------- live log call ---------------------------------
INFO     nemo_gym.telemetry.setup:setup.py:447 nemo-lens telemetry was already initialised in this process by another library; Gym is joining that setup, so its own telemetry config is ignored here
PASSED                                                                   [ 58%]
tests/unit_tests/telemetry/test_setup.py::test_shutdown_leaves_providers_gym_does_not_own 
-------------------------------- live log setup --------------------------------
WARNING  opentelemetry.trace:__init__.py:556 Overriding of current TracerProvider is not allowed
-------------------------------- live log call ---------------------------------
INFO     nemo_gym.telemetry.setup:setup.py:447 nemo-lens telemetry was already initialised in this process by another library; Gym is joining that setup, so its own telemetry config is ignored here
PASSED                                                                   [ 66%]
tests/unit_tests/telemetry/test_span_groups.py::test_default_preset_is_coarse PASSED [ 75%]
tests/unit_tests/telemetry/test_span_groups.py::test_importing_span_groups_registers_them_with_lens PASSED [ 83%]
tests/unit_tests/telemetry/test_span_groups.py::test_registration_is_idempotent PASSED [ 91%]
tests/unit_tests/telemetry/test_span_groups.py::test_unknown_group_is_reported_as_pending_not_enabled 
-------------------------------- live log call ---------------------------------
WARNING  nemo_gym.telemetry.span_groups:span_groups.py:144 span_groups 'rollouts' names ['rollouts'], which no library registered in this process provides; nothing will be emitted for those. Registered groups: ['agent', 'http_client', 'job', 'model_call', 'rollout', 'sandbox', 'server', 'verify']
PASSED                                                                   [100%]

=============================== warnings summary ===============================
../../opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434
  /opt/grader-venv/lib/python3.13/site-packages/_pytest/config/__init__.py:1434: PytestConfigWarning: Unknown config option: cache_dir
  
    self._warn_or_fail_if_strict(f"Unknown config option: {key}\n")

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
__________________ test_client_span_records_method_and_status __________________
---------------------------- Captured stderr setup -----------------------------
WARNING:nemo.lens.providers:No nv.dl.rank resource attribute was supplied, so telemetry from this process cannot be filtered by rank in the collector, and service.instance.id is not rank-derived. Pass resource_attributes={nv.dl.rank: rank, nv.dl.world_size: world_size} to setup_telemetry(), or set OTEL_RESOURCE_ATTRIBUTES=nv.dl.rank=<rank> in the process environment when you cannot reach the call site (a spawned worker, an exec'd relaunch). A genuinely single-process caller can pass rank 0, or supply its own service.instance.id, to silence this.
------------------------------ Captured log setup ------------------------------
WARNING  nemo.lens.providers:providers.py:502 No nv.dl.rank resource attribute was supplied, so telemetry from this process cannot be filtered by rank in the collector, and service.instance.id is not rank-derived. Pass resource_attributes={nv.dl.rank: rank, nv.dl.world_size: world_size} to setup_telemetry(), or set OTEL_RESOURCE_ATTRIBUTES=nv.dl.rank=<rank> in the process environment when you cannot reach the call site (a spawned worker, an exec'd relaunch). A genuinely single-process caller can pass rank 0, or supply its own service.instance.id, to silence this.
--------------------------- Captured stderr teardown ---------------------------
ERROR:asyncio:Unclosed client session
client_session: <aiohttp.client.ClientSession object at 0xffff8dc1c7d0>
ERROR:asyncio:Unclosed connector
connections: ['deque([(<aiohttp.client_proto.ResponseHandler object at 0xffff8dc04fa0>, 819785.790802463)])']
connector: <aiohttp.connector.TCPConnector object at 0xffff8dc1cb90>
---------------------------- Captured log teardown -----------------------------
ERROR    asyncio:base_events.py:1889 Unclosed client session
client_session: <aiohttp.client.ClientSession object at 0xffff8dc1c7d0>
ERROR    asyncio:base_events.py:1889 Unclosed connector
connections: ['deque([(<aiohttp.client_proto.ResponseHandler object at 0xffff8dc04fa0>, 819785.790802463)])']
connector: <aiohttp.connector.TCPConnector object at 0xffff8dc1cb90>
____________ test_client_span_url_attribute_drops_the_query_string _____________
---------------------------- Captured stderr setup -----------------------------
WARNING:nemo.lens.providers:No nv.dl.rank resource attribute was supplied, so telemetry from this process cannot be filtered by rank in the collector, and service.instance.id is not rank-derived. Pass resource_attributes={nv.dl.rank: rank, nv.dl.world_size: world_size} to setup_telemetry(), or set OTEL_RESOURCE_ATTRIBUTES=nv.dl.rank=<rank> in the process environment when you cannot reach the call site (a spawned worker, an exec'd relaunch). A genuinely single-process caller can pass rank 0, or supply its own service.instance.id, to silence this.
------------------------------ Captured log setup ------------------------------
WARNING  nemo.lens.providers:providers.py:502 No nv.dl.rank resource attribute was supplied, so telemetry from this process cannot be filtered by rank in the collector, and service.instance.id is not rank-derived. Pass resource_attributes={nv.dl.rank: rank, nv.dl.world_size: world_size} to setup_telemetry(), or set OTEL_RESOURCE_ATTRIBUTES=nv.dl.rank=<rank> in the process environment when you cannot reach the call site (a spawned worker, an exec'd relaunch). A genuinely single-process caller can pass rank 0, or supply its own service.instance.id, to silence this.
--------------------------- Captured stderr teardown ---------------------------
ERROR:asyncio:Unclosed client session
client_session: <aiohttp.client.ClientSession object at 0xffff8dc1e850>
ERROR:asyncio:Unclosed connector
connections: ['deque([(<aiohttp.client_proto.ResponseHandler object at 0xffff8dc04b40>, 819786.379800113)])']
connector: <aiohttp.connector.TCPConnector object at 0xffff8dc1e710>
---------------------------- Captured log teardown -----------------------------
ERROR    asyncio:base_events.py:1889 Unclosed client session
client_session: <aiohttp.client.ClientSession object at 0xffff8dc1e850>
ERROR    asyncio:base_events.py:1889 Unclosed connector
connections: ['deque([(<aiohttp.client_proto.ResponseHandler object at 0xffff8dc04b40>, 819786.379800113)])']
connector: <aiohttp.connector.TCPConnector object at 0xffff8dc1e710>
_____________ test_no_spans_when_the_http_client_group_is_disabled _____________
---------------------------- Captured stderr setup -----------------------------
WARNING:nemo.lens.providers:No nv.dl.rank resource attribute was supplied, so telemetry from this process cannot be filtered by rank in the collector, and service.instance.id is not rank-derived. Pass resource_attributes={nv.dl.rank: rank, nv.dl.world_size: world_size} to setup_telemetry(), or set OTEL_RESOURCE_ATTRIBUTES=nv.dl.rank=<rank> in the process environment when you cannot reach the call site (a spawned worker, an exec'd relaunch). A genuinely single-process caller can pass rank 0, or supply its own service.instance.id, to silence this.
------------------------------ Captured log setup ------------------------------
WARNING  nemo.lens.providers:providers.py:502 No nv.dl.rank resource attribute was supplied, so telemetry from this process cannot be filtered by rank in the collector, and service.instance.id is not rank-derived. Pass resource_attributes={nv.dl.rank: rank, nv.dl.world_size: world_size} to setup_telemetry(), or set OTEL_RESOURCE_ATTRIBUTES=nv.dl.rank=<rank> in the process environment when you cannot reach the call site (a spawned worker, an exec'd relaunch). A genuinely single-process caller can pass rank 0, or supply its own service.instance.id, to silence this.
--------------------------- Captured stderr teardown ---------------------------
ERROR:asyncio:Unclosed client session
client_session: <aiohttp.client.ClientSession object at 0xffff8dc1efd0>
ERROR:asyncio:Unclosed connector
connections: ['deque([(<aiohttp.client_proto.ResponseHandler object at 0xffff8dc04bb0>, 819786.40796198)])']
connector: <aiohttp.connector.TCPConnector object at 0xffff8dc1f250>
---------------------------- Captured log teardown -----------------------------
ERROR    asyncio:base_events.py:1889 Unclosed client session
client_session: <aiohttp.client.ClientSession object at 0xffff8dc1efd0>
ERROR    asyncio:base_events.py:1889 Unclosed connector
connections: ['deque([(<aiohttp.client_proto.ResponseHandler object at 0xffff8dc04bb0>, 819786.40796198)])']
connector: <aiohttp.connector.TCPConnector object at 0xffff8dc1f250>
____________ test_each_server_reports_itself_as_a_single_rank_world ____________
----------------------------- Captured stderr call -----------------------------
WARNING:nemo_gym.telemetry.setup:nemo-lens: telemetry setup failed; continuing without it
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/setup.py", line 478, in init_telemetry
    handle = setup_telemetry(config, resource_attributes=attrs)
  File "/workspace/Gym/tests/unit_tests/telemetry/test_setup.py", line 286, in capture
    raise RuntimeError("stop here")
RuntimeError: stop here
------------------------------ Captured log call -------------------------------
WARNING  nemo_gym.telemetry.setup:setup.py:480 nemo-lens: telemetry setup failed; continuing without it
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/setup.py", line 478, in init_telemetry
    handle = setup_telemetry(config, resource_attributes=attrs)
  File "/workspace/Gym/tests/unit_tests/telemetry/test_setup.py", line 286, in capture
    raise RuntimeError("stop here")
RuntimeError: stop here
_____________ test_init_reuses_lens_initialised_by_another_library _____________
----------------------------- Captured stderr call -----------------------------
INFO:nemo_gym.telemetry.setup:nemo-lens telemetry was already initialised in this process by another library; Gym is joining that setup, so its own telemetry config is ignored here
------------------------------ Captured log call -------------------------------
INFO     nemo_gym.telemetry.setup:setup.py:447 nemo-lens telemetry was already initialised in this process by another library; Gym is joining that setup, so its own telemetry config is ignored here
__________ test_invalid_env_disables_rather_than_crashing_the_server ___________
----------------------------- Captured stderr call -----------------------------
WARNING:nemo_gym.telemetry.setup:nemo-lens: invalid telemetry environment; telemetry disabled
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/setup.py", line 454, in init_telemetry
    config = NemoLensConfig.from_env(
        prefix=_OTEL_PREFIX,
        fallback_prefix=_OTEL_FALLBACK_PREFIX,
    )
  File "/workspace/Lens/src/nemo/lens/config.py", line 144, in from_env
    traces_enabled=_bool("TRACES_ENABLED", True),
                   ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/Lens/src/nemo/lens/config.py", line 116, in _bool
    raise ValueError(
    ...<2 lines>...
    )
ValueError: Invalid boolean for NEMO_GYM_OTEL_TRACES_ENABLED: 'not-a-bool'. Expected '1'/'0', 'true'/'false', 'yes'/'no', 'on'/'off'.
------------------------------ Captured log call -------------------------------
WARNING  nemo_gym.telemetry.setup:setup.py:459 nemo-lens: invalid telemetry environment; telemetry disabled
Traceback (most recent call last):
  File "/workspace/Gym/nemo_gym/telemetry/setup.py", line 454, in init_telemetry
    config = NemoLensConfig.from_env(
        prefix=_OTEL_PREFIX,
        fallback_prefix=_OTEL_FALLBACK_PREFIX,
    )
  File "/workspace/Lens/src/nemo/lens/config.py", line 144, in from_env
    traces_enabled=_bool("TRACES_ENABLED", True),
                   ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/Lens/src/nemo/lens/config.py", line 116, in _bool
    raise ValueError(
    ...<2 lines>...
    )
ValueError: Invalid boolean for NEMO_GYM_OTEL_TRACES_ENABLED: 'not-a-bool'. Expected '1'/'0', 'true'/'false', 'yes'/'no', 'on'/'off'.
________________ test_reused_lens_still_enables_gym_span_groups ________________
---------------------------- Captured stderr setup -----------------------------
WARNING:opentelemetry.trace:Overriding of current TracerProvider is not allowed
------------------------------ Captured log setup ------------------------------
WARNING  opentelemetry.trace:__init__.py:556 Overriding of current TracerProvider is not allowed
----------------------------- Captured stderr call -----------------------------
INFO:nemo_gym.telemetry.setup:nemo-lens telemetry was already initialised in this process by another library; Gym is joining that setup, so its own telemetry config is ignored here
------------------------------ Captured log call -------------------------------
INFO     nemo_gym.telemetry.setup:setup.py:447 nemo-lens telemetry was already initialised in this process by another library; Gym is joining that setup, so its own telemetry config is ignored here
_______________ test_shutdown_leaves_providers_gym_does_not_own ________________
---------------------------- Captured stderr setup -----------------------------
WARNING:opentelemetry.trace:Overriding of current TracerProvider is not allowed
------------------------------ Captured log setup ------------------------------
WARNING  opentelemetry.trace:__init__.py:556 Overriding of current TracerProvider is not allowed
----------------------------- Captured stderr call -----------------------------
INFO:nemo_gym.telemetry.setup:nemo-lens telemetry was already initialised in this process by another library; Gym is joining that setup, so its own telemetry config is ignored here
------------------------------ Captured log call -------------------------------
INFO     nemo_gym.telemetry.setup:setup.py:447 nemo-lens telemetry was already initialised in this process by another library; Gym is joining that setup, so its own telemetry config is ignored here
____________ test_unknown_group_is_reported_as_pending_not_enabled _____________
----------------------------- Captured stderr call -----------------------------
WARNING:nemo_gym.telemetry.span_groups:span_groups 'rollouts' names ['rollouts'], which no library registered in this process provides; nothing will be emitted for those. Registered groups: ['agent', 'http_client', 'job', 'model_call', 'rollout', 'sandbox', 'server', 'verify']
------------------------------ Captured log call -------------------------------
WARNING  nemo_gym.telemetry.span_groups:span_groups.py:144 span_groups 'rollouts' names ['rollouts'], which no library registered in this process provides; nothing will be emitted for those. Registered groups: ['agent', 'http_client', 'job', 'model_call', 'rollout', 'sandbox', 'server', 'verify']
------- generated xml file: /tmp/verifier_work/junit-gn90jbts/pytest.xml -------
============================== slowest durations ===============================
0.38s teardown tests/unit_tests/telemetry/test_propagation.py::test_client_span_records_method_and_status
0.38s teardown tests/unit_tests/telemetry/test_propagation.py::test_no_spans_when_the_http_client_group_is_disabled
0.20s call     tests/unit_tests/telemetry/test_propagation.py::test_client_span_url_attribute_drops_the_query_string
0.15s setup    tests/unit_tests/telemetry/test_propagation.py::test_client_span_records_method_and_status
0.02s setup    tests/unit_tests/telemetry/test_propagation.py::test_no_spans_when_the_http_client_group_is_disabled
0.01s call     tests/unit_tests/telemetry/test_propagation.py::test_client_span_records_method_and_status

(30 durations < 0.005s hidden.  Use -vv to show these durations.)
=========================== short test summary info ============================
PASSED tests/unit_tests/telemetry/test_propagation.py::test_client_span_records_method_and_status
PASSED tests/unit_tests/telemetry/test_propagation.py::test_client_span_url_attribute_drops_the_query_string
PASSED tests/unit_tests/telemetry/test_propagation.py::test_no_spans_when_the_http_client_group_is_disabled
PASSED tests/unit_tests/telemetry/test_setup.py::test_each_server_reports_itself_as_a_single_rank_world
PASSED tests/unit_tests/telemetry/test_setup.py::test_init_reuses_lens_initialised_by_another_library
PASSED tests/unit_tests/telemetry/test_setup.py::test_invalid_env_disables_rather_than_crashing_the_server
PASSED tests/unit_tests/telemetry/test_setup.py::test_reused_lens_still_enables_gym_span_groups
PASSED tests/unit_tests/telemetry/test_setup.py::test_shutdown_leaves_providers_gym_does_not_own
PASSED tests/unit_tests/telemetry/test_span_groups.py::test_default_preset_is_coarse
PASSED tests/unit_tests/telemetry/test_span_groups.py::test_importing_span_groups_registers_them_with_lens
PASSED tests/unit_tests/telemetry/test_span_groups.py::test_registration_is_idempotent
PASSED tests/unit_tests/telemetry/test_span_groups.py::test_unknown_group_is_reported_as_pending_not_enabled
======================== 12 passed, 1 warning in 2.44s =========================
<pytest>true</pytest>
[outcome] ── FAIL_TO_PASS (graded tests) ──
[outcome] f2p=1 p2p=0 outcome=0 constraints=1.0
[outcome] [outcome.json] reward=0.0 resolved=False tamper=0
[process] [side] build check skipped (TASK_LANG=python)
[process] [judge_facts.json] written
[process] [side] rewardkit rc=0
[process] [process] pytests status=scored score=1.0000
[process] [process.json] judge=32.0 test_output=1.0
[compose] reward=0.0 final_score=0.0 outcome=0.0 process=0.771186 alpha=0.040001 gate=0 n_targets=12 quality_gate=regressed_passing_tests
