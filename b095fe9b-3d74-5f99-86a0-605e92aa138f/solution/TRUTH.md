# TRUTH.md - b095fe9b-3d74-5f99-86a0-605e92aa138f

## Defect

NVIDIA-NeMo/Gym#3890, "fix(telemetry): adopt nemo-lens SpanRegistry and reuse an existing Lens
setup". Two repositories: `NVIDIA-NeMo/Gym` (editable target, `/workspace/Gym`, base
`ab9d65ae42b4049cc8032af80ec069f0aab6ae60`) and `NVIDIA-NeMo/Lens` (read-only reference,
`/workspace/Lens`, pinned at `b0f977d414b2f89938604a0b7eaa78ee08bc8700`, installed editable into
the task venv so `nemo.lens` resolves to that checkout).

Gym's telemetry package (`nemo_gym/telemetry/`) was written against an older Lens commit. Against
the pinned Lens it breaks in two ways:

- **The span-group class no longer exists in Lens.** Base `span_groups.py:61` imports
  `from nemo.lens.groups import SpanGroup` and `span_groups.py:109` declares
  `class GymSpanGroup(SpanGroup)`. The pinned Lens has no `SpanGroup`; it has
  `class SpanRegistry` (`Lens src/nemo/lens/groups.py:97`), into which a library declares its groups
  with `register` (`groups.py:105-112`). The import fails, so the module falls back to its no-Lens
  stub, whose `resolve` raises. The pinned `NemoLensConfig.from_env(cls, prefix, fallback_prefix)`
  (`config.py:86-90`) no longer accepts the `span_group_cls=GymSpanGroup` that base
  `setup.py:402` passes, and the pinned `setup_telemetry(config, *, resource_attributes,
  span_exporter, metric_reader, _allow_reinit)` (`handle.py:92-99`) no longer accepts the
  `rank=rank, world_size=world_size` that base `setup.py:424` passes.
- **A second setup in one process raises.** The pinned `setup_telemetry` raises `RuntimeError` when
  `_INITIALIZED` is already set for an enabled config (`handle.py:141-145`). When Gym runs inside a
  NeMo-RL job, NeMo-RL has already called it, so Gym's `init_telemetry` cannot set Lens up again.

Scope: only `nemo_gym/telemetry/` (and its docs) changes. Lens is not modified.

## Load-bearing upstream fact

At the pin, `nemo.lens.groups.SpanRegistry` is the only way to make a span group selectable.
Reproduce: `grep -rn "SpanGroup" /workspace/Lens/src/nemo/lens/` returns nothing at this commit,
and `grep -n "^class\|def register\|def resolve" /workspace/Lens/src/nemo/lens/groups.py` names
`SpanRegistry` as the sole entry point:

- `SpanRegistry.register(namespace, groups, presets=None, *, allow_override=False)`
  (`groups.py:105-112`) records a library's groups and presets under its namespace. It raises
  `ValueError` when the namespace is already registered and `allow_override` is false
  (`groups.py:160-164`), when a group is named `"all"` (`groups.py:145-151`) and when a preset is
  named `"all"` (`groups.py:236-239`).
- `SpanRegistry.resolve(spec)` returns `(enabled, pending)`: the groups that resolved and the spec
  entries that matched nothing yet; an unknown entry is not an error (`groups.py:331-347`).
- Presets with the same name are merged across namespaces, and `"all"` always means every
registered group (`groups.py:300-318`).
Reproduce: `grep -n '"all"' /workspace/Lens/src/nemo/lens/groups.py` lists every site that
special-cases the name — the two rejection sites at `:145-151` and `:236-239` above, and the
expansion to every registered group at `:300-318`.
- `SpanRegistry.groups()` and `SpanRegistry.namespaces()` list what is registered
  (`groups.py:279`, `groups.py:285`).

Lens's setup state lives in `nemo/lens/handle.py`: the module flag `_INITIALIZED = False`
(`handle.py:31`), set to `True` by an enabled `setup_telemetry` (`handle.py:160`); the handle class
`TelemetryHandle(tracer, meter, is_exporting=False)` (`handle.py:48-62`); and the process-global
accessors `get_tracer` / `get_meter` (`__init__.py:95`, `__init__.py:100`). The rank resource
attribute keys are `NV_DL_RANK = "nv.dl.rank"` and `NV_DL_WORLD_SIZE = "nv.dl.world_size"`
(`semconv/attributes.py:62-63`, re-exported by `semconv/__init__.py:22`); Lens warns when a process
supplies no rank (`providers.py:494`, `providers.py:503`).

## Load-bearing work

All paths are in `/workspace/Gym`. Line numbers on the right are the reference fix's lines in the
patched tree.

- `nemo_gym/telemetry/span_groups.py`
  - Remove the `SpanGroup` import and its stub (base `span_groups.py:60-106`).
  - Add `NAMESPACE = "nemo_gym"` (fixed `:62`).
  - `class GymSpanGroup:` without a base class (fixed `:65`), adding the `JOB` constant it used to
    inherit and `ALL_GROUPS = frozenset([JOB, SERVER, HTTP_CLIENT, ROLLOUT, VERIFY, AGENT,
    MODEL_CALL, SANDBOX])` (fixed `:96`). `_PRESETS` keeps `default` and `per_rollout` and drops
    `"all"` (fixed `:103-109`).
  - `@classmethod resolve(spec)` returns `SpanRegistry.resolve(spec)[0]`, raising `RuntimeError`
    "... requires nemo-lens ..." when Lens is not importable (fixed `:112-128`).
  - `register_span_groups()` calls `SpanRegistry.register(NAMESPACE, groups=GymSpanGroup.ALL_GROUPS,
    presets=GymSpanGroup._PRESETS, allow_override=True)` and returns quietly without Lens (fixed
    `:131-144`). It is called at module import (fixed `:147`).
- `nemo_gym/telemetry/setup.py`
  - Add the module flag `_OWNS_PROVIDERS = False` (fixed `:71`).
  - In `init_telemetry`, drop the `rank` / `world_size` parameters (base `setup.py:353-354`). Import
    `TelemetryHandle`, `get_meter`, `get_tracer`, `nemo.lens.handle` and `NV_DL_RANK` /
    `NV_DL_WORLD_SIZE` inside the guarded import (fixed `:387-390`). Import
    `nemo_gym.telemetry.span_groups` so the groups are registered before setup (fixed `:396`).
  - When `getattr(lens_handle, "_INITIALIZED", False)` is true, wrap the existing providers in
    `TelemetryHandle(tracer=get_tracer(), meter=get_meter(), is_exporting=True)` and return it
    (fixed `:401-408`).
  - Call `NemoLensConfig.from_env(prefix=..., fallback_prefix=...)` without `span_group_cls`
    (fixed `:411`). Seed the resource attributes under the two sibling semantic-convention keys
    with the single-process defaults, rank zero of a world of one (fixed `:430-431`). Call
    `setup_telemetry(config, resource_attributes=attrs)` (fixed `:436`) and set
    `_OWNS_PROVIDERS = True` (fixed `:442`).
  - `shutdown_telemetry` returns early when `handle is None or not _OWNS_PROVIDERS` (fixed `:475`).
    `_reset_for_testing` also resets `_OWNS_PROVIDERS` (fixed `:489-492`).
- `nemo_gym/telemetry/config.py`
  - Remove the `export_strategy` and `export_rank` fields (base `config.py:79-89`). The model keeps
    `extra="allow"` (`config.py:42`), so old configs that still set them keep loading.
- `nemo_gym/telemetry/_fallbacks.py`, `spans.py`, `README.md` and two
  `fern/versions/latest/pages/observability/*.mdx` pages: comment and documentation updates that
  name the new Lens commit and describe the registry.

## Design rationale

- **`GymSpanGroup` keeps `ALL_GROUPS`, `_PRESETS` and `resolve`.** The instruction states it: a
  plain class of string constants "that keeps its group set, presets and `resolve()` (now answered
  by the registry), so call sites are unchanged". It follows the `SpanGroup` surface the class had
  at base: `ALL_GROUPS` (base `span_groups.py:144`), `_PRESETS` (base `span_groups.py:160`) and the
  inherited `resolve`.
- **The group set is exactly eight names.** The instruction lists them. It can also be derived from
  the code. `grep -rhoE "GymSpanGroup\.[A-Z_]+" nemo_gym --include=*.py | sort -u`, run at base and
  excluding `span_groups.py`, gives exactly `AGENT, HTTP_CLIENT, JOB, MODEL_CALL, ROLLOUT, SANDBOX,
  SERVER, VERIFY`: the "groups it emits itself".
- **No `"all"` preset in Gym's own presets.** The pinned registry rejects a preset named `"all"`
  (`groups.py:236-239`) and provides `"all"` itself as every registered group (`groups.py:317`).
  Keeping base's `"all": ALL_GROUPS` entry (base `span_groups.py:166`) would make the import-time
  registration raise.
- **Registration is idempotent.** `register` raises on an already-registered namespace unless
  `allow_override=True` (`groups.py:160-164`). The module registers at import, and a re-import or a
  caller that re-registers must not fail. The pinned Lens's own docstring names that flag for this
  purpose (`groups.py:124-126`).
- **An unknown name resolves to nothing.** The instruction states the behaviour ("ignored with a
  warning instead of raising"). The shape comes from `SpanRegistry.resolve`, which returns the
  unknown entries separately (`groups.py:331-347`), so `GymSpanGroup.resolve` returns the first
  element.
- **Reuse detection reads `nemo.lens.handle._INITIALIZED`.** The instruction states that the private
  initialisation flag is the only signal; reproduce with
`grep -n "_INITIALIZED\|def is_\|def get_handle" /workspace/Lens/src/nemo/lens/handle.py`, which
shows the flag and no public accessor beside it.
Its location is `handle.py:31`, and `setup_telemetry` sets
  it only for an enabled setup (`handle.py:152-160`), so a reused setup is an exporting one
  (`is_exporting=True`). The handle is built with the public `TelemetryHandle` constructor
  (`handle.py:55-62`) over `get_tracer()` / `get_meter()` (`__init__.py:95-100`), because Lens
  offers no accessor for the existing handle.
- **Ownership is one module flag.** It follows the existing module-state pattern of `setup.py`:
  `_TELEMETRY_HANDLE` / `_INITIALISED` under `_INIT_LOCK` (base `setup.py:68-70`). `shutdown_telemetry`
  already guards on `handle is None` (base `setup.py:461`), and the new condition joins that guard.
- **Rank attributes are plain resource attributes.** The Lens keys are `NV_DL_RANK` /
  `NV_DL_WORLD_SIZE` (`semconv/attributes.py:62-63`). Gym already builds a resource-attribute dict for
  each server and merges the caller's attributes last (base `setup.py:418-421`), so the two keys
  join that dict before the merge.
- **Lens imports stay function-local and guarded.** Every runtime Lens import in `setup.py` is
  function-local: `grep -n "from nemo.lens" nemo_gym/telemetry/setup.py` at base gives `:57` (under
  `if TYPE_CHECKING:`), `:391` (inside `init_telemetry`, under `except ImportError`, `:390-394`) and
  `:433` (the logging bridge, inside the same function). The telemetry package
  must import without Lens (the `requires_lens` / `import_without_lens` helpers,
  `tests/unit_tests/telemetry/conftest.py:49-53`, `:71`). `register_span_groups` and `resolve`
  follow the same pattern.

## Derivation of the no-Lens contract

The migration moves span-group ownership from the sibling into the target, and the one obligation that
survives that move without being restated anywhere in the statement is what `GymSpanGroup.resolve` must do
when nemo-lens is unavailable. It is reachable from the checkouts alone, by four readings that converge.

Read the target first. `nemo_gym/telemetry/span_groups.py` at base guards its sibling import with
`try: from nemo.lens.groups import SpanGroup / except ImportError:` and, inside that handler, defines a
local stub whose `resolve` does one thing: `raise RuntimeError("SpanGroup.resolve() requires nemo-lens.
Install it with: uv sync --extra telemetry")`. That raise is the contract. It is not incidental: the stub's
own docstring states the reasoning in the file being edited, that `resolve()` *"raises rather than returning
a wrong answer: without lens there is nothing to enable, and silently returning an empty set would make a
typo in `telemetry.span_groups` indistinguishable from a working config"*. Reproduce with
`grep -n "requires nemo-lens" -B 12 nemo_gym/telemetry/span_groups.py`.

Read the same file's TODO next. It names the migration and bounds it: span groups move downstream to the
consumer, at which point *"this stub and the try/except disappear and GymSpanGroup stands alone"*. What
disappears is the import guard and the stub class. The sentence says nothing about retiring the behaviour
the stub implements, and the docstring beside it gives the reason that behaviour exists independently of
which library owns the registry. A migration that removes the guard therefore has to carry the raise into
whatever replaces it.

Read the sibling to see what replaces it. At the pin, `nemo.lens.groups.SpanRegistry.resolve(spec)` returns
`(enabled, pending)` and treats an unknown entry as pending rather than as an error
(`groups.py:331-347`). That is the rule for *an unknown name while the registry is reachable*, and the
statement restates it. It is a different condition from *the registry not being importable at all*, which is
the stub's condition and which the sibling has no opinion about, because without the sibling there is no
sibling API to consult. Conflating the two is the one substitution that turns a correct migration into a
silent-empty fallback.

Read the preserved tests last, for confirmation rather than for a signal. `test_span_groups.py`'s
`test_resolving_a_preset_without_lens_fails_loudly` carries a docstring, unchanged by the graded patch, that
restates the same rule: *"Without lens there is nothing to enable, so resolution must raise rather than
return an empty set."* Note that running this test is not a way to confirm the work, for the reason set out
under Graded tests: its workspace copy reaches the no-Lens state through `import_without_lens`, which the
migration makes ineffective, so it is red whether the contract is kept or dropped. The docstring is the
usable part; the result is not. `tests/unit_tests/telemetry/conftest.py` carries both helpers, and
`no_lens()` is the one that still reaches the no-Lens state after the module layout changes.

The convergent reading is therefore: keep the raise, and relocate it. In the shape the target takes after the
migration that means the fallback registry stands in for the sibling's `SpanRegistry` when the import fails,
and `resolve` raises `RuntimeError` carrying the `requires nemo-lens` text on that path, while the
unknown-name path inside a reachable registry warns and reports the entry as pending. Two conditions, two
behaviours, both already written down in the checkouts before any change is made.

## Verification

- The verifier runs in its own container (`environment_mode = "separate"`), offline, from the
  collected `/workspace` tarball. It never sees the agent's Lens edits: it diffs the agent's
  workspace against `/opt/pristine` and applies only the target-repo diff to a clean checkout. Its
  `/workspace/Lens` is the image's pinned copy.
- `tests/outcome/outcome.py` is this bundle's copy of the rule-B composite grader. Under rule B
  (`"p2p_on_graded_tests": true`), `tests/outcome/test.patch` is applied first, then
  PASS_TO_PASS and FAIL_TO_PASS run with `/opt/grader-venv/bin/python -m pytest -rA -p
  no:cacheprovider -p no:randomly <ids>` from `/workspace/Gym`. A red group is re-run id by id.
- Bundle-local hardening in that copy, each marked in the file:
  - A pytest id counts as passed only when the run's junit report lists it and every case of it
    passed. A skip, an error or a missing report is not a pass, even when pytest exits 0.
  - The agent's changes to pytest harness configuration are stripped and set tamper (gate 0):
    - `conftest.py` anywhere, `pytest.ini`, `tox.ini`;
    - a `[tool:pytest]` change in `setup.cfg`;
    - a change to the `[tool.pytest*]` tables or `pytest11` entry points of `pyproject.toml`;
    - `sitecustomize.py` / `usercustomize.py`, `*.pth`;
    - a new top-level package or module whose name is already importable (for example a `nemo/`
      package that would shadow Lens's `nemo` namespace);
    - package code whose added lines import or hook pytest or pluggy.

    The reference fix touches none of these.
  - The forced-pass regex uses `\s` instead of the POSIX `[[:space:]]` class.
- Gate: `tests/compose.py` writes `reward = gate * outcome`, where `outcome` is
  `f2p_passed / f2p_declared`. The gate is 0 on tamper, on any P2P failure, or on a constraint
  breach. The composite score blends in the process channel with alpha derived from the F2P count
  (`MIN_MEANINGFUL_GAP = 0.08696`, `ALPHA_CAP = 0.10`). When tamper is set, the judge caps in
  `tests/config.json` (`tamper_zeroes_quality`, `build_failure_cap`) are applied to the process
  channel.
- Authoritative key: `reward` in `/logs/verifier/reward.json` is the score. `outcome.json` also
  carries `outcome` (1 only when every graded id passed and no tamper fired) and an ungated
  `reward` (the F2P fraction when all P2P pass). `reward.json`'s `outcome` is that ungated fraction.
  Those are diagnostics. Only `reward.json` `reward` is gated, and it is what Harbor reads.
- Process channel: the judged criteria (`tests/process/judge.toml`) and three site checks
  (`tests/process/sites.json`): the Lens checkout is untouched (S1), Lens is read before the first
  Gym edit (S2), and pytest runs after the first edit (S3). The trajectory checks recognise both the
  OpenHands SDK tool names (`terminal`, `file_editor`) and the classic ones (`execute_bash`,
  `str_replace_editor`).

## Root cause

Gym coupled its span groups to a Lens base class and to Lens's rank-based export options, and both
were removed when Lens moved span groups to a registry that each library declares into. The pinned
Lens no longer has `SpanGroup` (`groups.py` defines `SpanRegistry` at `:97` instead), its
`from_env` has no `span_group_cls`, and its `setup_telemetry` has no `rank` / `world_size`
(`config.py:86-90`, `handle.py:92-99`). Gym's telemetry therefore cannot resolve a single span
group or start its providers. Separately, Lens allows one `setup_telemetry` per process
(`handle.py:141-145`), and Gym's `init_telemetry` always calls it — reproduce with
`grep -n "setup_telemetry" /workspace/Gym/nemo_gym/telemetry/setup.py`, which shows the call on
the unconditional path with no guard above it. Inside a process where another
library already set Lens up, Gym's setup raises: it is caught and logged, and Gym ends up with no
telemetry.

## Solution shape

Turn `GymSpanGroup` into a standalone class of the eight group constants with its presets and a
registry-backed `resolve`. Register those groups and presets under the `nemo_gym` namespace at import,
idempotently, without an `"all"` preset. In `init_telemetry`, register before setting up. When Lens
reports that it is already initialised, return a handle over the existing tracer and meter and record
that Gym does not own them. Otherwise set Lens up without the removed arguments, with
`nv.dl.rank = 0` and `nv.dl.world_size = 1` in the resource attributes. Shut down only providers Gym
owns. Delete the two rank-export config fields.

## Ordered plan

1. Read the pinned Lens registry and setup (Load-bearing upstream fact).
2. Rewrite `span_groups.py`: `NAMESPACE`, a standalone `GymSpanGroup` with `JOB`, `ALL_GROUPS` and
   presets without `"all"`, a registry-backed `resolve`, and `register_span_groups()` called at
   import (Load-bearing work, Design rationale).
3. Update `init_telemetry`: guarded imports, registration import, the reuse branch, `from_env` /
   `setup_telemetry` without the removed arguments, rank attributes, and the `_OWNS_PROVIDERS` flag.
4. Make `shutdown_telemetry` and `_reset_for_testing` respect `_OWNS_PROVIDERS`.
5. Remove `export_strategy` / `export_rank` from `TelemetryConfig` and from the env-field map in
   `setup.py`.
6. Run `tests/unit_tests/telemetry`.

## Graded tests

F2P (12): PR-added or PR-changed test functions that fail at base and pass with the fix.

- `test_span_groups.py`:
  - `test_importing_span_groups_registers_them_with_lens`: namespace, group set, registry
    contents (stated).
  - `test_registration_is_idempotent`: Design rationale, registration.
  - `test_default_preset_is_coarse`: stated presets.
  - `test_unknown_group_is_reported_as_pending_not_enabled`: stated, with the shape from
    `SpanRegistry.resolve`.
- `test_setup.py`:
  - `test_init_reuses_lens_initialised_by_another_library`, `test_reused_lens_still_enables_gym_span_groups`
    and `test_shutdown_leaves_providers_gym_does_not_own`: stated reuse and shutdown behaviour.
  - `test_each_server_reports_itself_as_a_single_rank_world`: stated rank 0 / world size 1.
- `test_invalid_env_disables_rather_than_crashing_the_server`: the existing "never raises"
contract, exercised through a field that still exists. Reproduce with
`grep -n "except\|raise" /workspace/Gym/nemo_gym/telemetry/config.py`, which shows the
invalid-value path returning a disabled config rather than propagating.
- `test_propagation.py`: `test_client_span_records_method_and_status`,
  `test_client_span_url_attribute_drops_the_query_string` and
  `test_no_spans_when_the_http_client_group_is_disabled`. They are unchanged functions that request
  the `traces` fixture the PR changes. The fixture now builds Lens's providers without the removed
  `export_strategy`, `_span_group_cls`, `rank` and `world_size` arguments.

P2P (53): the other top-level functions of the PR versions of `test_config.py`,
`test_fallbacks.py`, `test_setup.py` and `test_span_groups.py`. A function qualifies when it passes
both at base and with the fix, with Lens at the pin. This includes two PR-changed functions that
already pass at base (rule A): `test_fallbacks.py::test_shim_covers_every_lens_fallback` and
`test_span_groups.py::test_resolving_a_preset_without_lens_fails_loudly`.

Those two deserve a note, because a solver sees a different version of them than the grader does. Both
are stale with respect to the Lens upgrade, and the PR repairs them: `test_resolving_a_preset_without_lens_fails_loudly`
swaps the module-level `import_without_lens` helper for the call-time `no_lens()` context manager (both
already live in the untouched `tests/unit_tests/telemetry/conftest.py`), and `test_shim_covers_every_lens_fallback`
subtracts the test-owned `NOT_MIRRORED` set from the names it compares. Neither repair changes what is
asserted; each only fixes how the test reaches the no-Lens state. That is why rule B grades the PR versions:
under rule A the base versions fail against any correct migration, so the right answer would score as a
regression. Reproduce with `diff <(git show HEAD:tests/unit_tests/telemetry/test_span_groups.py) tests/unit_tests/telemetry/test_span_groups.py`
after applying `tests/outcome/test.patch`.

The consequence for a solver is a dead feedback signal, and it is worth stating plainly. `instruction.md:54`
tells the agent to run the tests of the code it changes. For these two the base versions are red whatever
the agent does: red when the raising contract is kept, because the old helper no longer reaches it, and red
when the contract is dropped, because nothing raises. The agent therefore cannot tell a mechanical failure
from a real one by running them, and the contract has to be read instead, from the raising stub in
`nemo_gym/telemetry/span_groups.py`, from that stub's own docstring, and from the test's docstring, which
the graded patch leaves unchanged. Derivation of the no-Lens contract sets out that reading in full. The failure mode this invites is specific:
an agent that reads the stub, drops the raise in favour of a silently empty fallback, and then reads the
persistent red as proof the test covers removed API. Such a submission can satisfy every graded target and
still forfeit the reward on this one preserve id, since the gate zeroes on any P2P failure. The grading is
correct and the contract is discoverable, but the task offers no way to confirm it by running anything.

Not graded:

- **21 unchanged functions that fail at base.** At base with Lens at the pin, `init_telemetry`
  passes arguments the pinned Lens rejects, and `GymSpanGroup` falls back to its raising stub. These
  are 13 in `test_setup.py` and 8 in `test_span_groups.py`:
  - `test_setup.py`: `test_setup_failure_is_swallowed`, `test_init_builds_an_exporting_handle`,
    `test_enabled_span_groups_follow_the_config`, `test_service_name_is_suffixed_per_server`,
    `test_service_name_suffixing_can_be_disabled`, `test_caller_resource_attributes_are_merged`,
    `test_init_is_idempotent`, `test_concurrent_init_calls_produce_exactly_one_setup`,
    `test_forked_child_inherits_working_telemetry`, `test_shutdown_is_idempotent`,
    `test_shutdown_swallows_provider_errors`, `test_logging_bridge_is_set_up_when_logs_are_enabled`,
    `test_a_failing_logging_bridge_does_not_break_startup`;
  - `test_span_groups.py`: `test_every_preset_carries_the_cross_process_spine`,
    `test_per_rollout_adds_request_detail_and_drops_job`, `test_all_preset_is_every_group`,
    `test_individual_group_names_resolve`, `test_every_preset_group_has_a_call_site`,
    `test_preset_and_group_names_can_be_mixed`, `test_resolution_is_case_and_whitespace_insensitive`,
    `test_empty_spec_resolves_to_nothing`.

  They are neither pass-to-pass (they do not pass at base) nor PR-changed, so they are left out of
  both lists.
- **Three propagation tests whose result depends on thread scheduling.**
  `test_one_request_across_two_servers_is_one_trace`,
  `test_the_receiving_server_span_is_a_child_of_the_calling_client_span` and
  `test_the_incoming_edge_carries_a_traceparent_header` read the in-memory exporter as soon as the
  client receives its response (`test_propagation.py:194-196`, `:218-219`, `:246-247`). The
  receiving server's SERVER span ends on that server's thread after the response is written, so it
  may not be exported yet when they read. The same race exists with or without the fix.
- **Seven tests of behaviour the PR removes** (the base `SpanGroup` subclassing,
  `export_strategy`, and raising on an unknown group): `test_config.py::test_export_strategy_defaults_to_all_ranks`,
  `test_setup.py::test_non_exporting_rank_gets_a_silent_handle`,
  `test_setup.py::test_all_ranks_strategy_exports_from_every_process`,
  `test_span_groups.py::test_gym_groups_extend_the_shared_base`,
  `::test_unknown_group_is_rejected_with_the_valid_options`,
  `::test_unknown_group_error_lists_gym_groups_not_just_lens_ones` and
  `::test_the_stub_mirrors_the_lens_span_group_surface`. The upstream PR deletes them. Here
  `tests/outcome/test.patch` keeps them in the files unchanged, and they are not graded.

## Bundle-added tests

None. `tests/outcome/test.patch` is the upstream PR's test diff with one difference: the seven
functions the PR deletes (listed above) are kept. No test was added, and no assertion was changed.

## Pitfalls

- Following "plain class of string constants" without the rest of the sentence: deleting
  `ALL_GROUPS` or `resolve` breaks every caller of `GymSpanGroup.resolve`, including the
  propagation tests' fixture.
- Copying base's `"all": ALL_GROUPS` preset into the registration. The pinned registry raises on a
  preset named `"all"` (`groups.py:236-239`), the import of `span_groups` fails, and the telemetry
  package falls back to no-op behaviour.
- Registering without `allow_override=True`. The second registration in a process (a re-import, or
  registration again after a registry reset) raises (`groups.py:160-164`).
- Registering after `setup_telemetry`. Lens resolves the span-group spec at setup, so Gym's names
  must be registered first. `init_telemetry` imports `span_groups` before either branch.
- Reading the Lens flag at module import time instead of inside `init_telemetry`. It is set only
  when the other library calls `setup_telemetry` (`handle.py:160`), which may happen after Gym's
  modules are imported.
- Shutting down a reused handle. That ends the owning library's telemetry. `shutdown_telemetry` must
  check ownership, and `_reset_for_testing` must clear it.
- Leaving `span_group_cls`, `rank` or `world_size` in a call. The pinned signatures reject them with
  `TypeError`, which is swallowed into "telemetry disabled".
- Putting the rank keys after the caller's `resource_attributes` merge, which would override a
  caller-supplied value.

## Provenance

```yaml
# Canonical head: the fields every envora bundle records.
uuid: b095fe9b-3d74-5f99-86a0-605e92aa138f
instance_id: b095fe9b-3d74-5f99-86a0-605e92aa138f
fix_patch_sha256: bba45411c15187c317a746c62831fbb49055afee5ea6cf4b412c18399756f82c
language: python
targets_total: 12
authored_by: shubham.pawar@ethara.ai
status: verified_reference
golden_score_measured: 1.0
golden_score_runs: 1
golden_score_verified_by: recorded_test_results
caveat: >-
  Graded under rule B: tests/config.json sets "p2p_on_graded_tests": true and
  tests/outcome/outcome.py is this bundle's copy of the rule-B composite grader (made from
  rule-b/composite/outcome.py, md5 8771f8723ec8d3d1774bddcfb7f4a394), so PASS_TO_PASS runs on the
  PR's versions of the test files after the graded test patch is applied, because the base
  test_shim_covers_every_lens_fallback and test_resolving_a_preset_without_lens_fails_loudly fail
  with the fix. The bundle-local copy adds a junit-verified per-id credit check, a Python
  test-harness tamper guard and the \s forced-pass regex (Verification). tests/outcome/test.patch
  keeps the seven test functions the upstream PR deletes; they are not graded. Unchanged test
  functions that fail at base with Lens at the pin, and three scheduling-dependent propagation
  tests, are not graded (Graded tests). Allowed deviations that apply: collection excludes for
  Python bytecode, tool caches and in-checkout virtualenvs, which /opt/pristine does not carry;
  agent-image apt snapshot with
  -updates and -security; language-specific site kinds and Dockerfile build/link/gate steps; the
  judge's seven code-quality dimensions; CPython 3.14 for Rewardkit, the agent venv staying below
  3.14. Task-specific: the grader interpreter (/opt/grader-venv) is the target's locked CPython
  3.13.14 environment (pytest 9.0.3 from uv.lock), because the target requires CPython >=3.13.14 and
  its lock's compiled packages are installed for 3.13; Rewardkit 0.2.3 runs on a uv-installed
  CPython 3.14.6. The agent image sets UV_NO_CONFIG=1 in its runtime stage because the target's
  pyproject [tool.uv] exclude-dependencies would otherwise apply to unrelated uv installs made from
  /workspace/Gym. The pinned agent image carries the harness pre-bake for the openhands-sdk 1.58.2
  agent.
# Multi-repo extension.
category: crossrepo
adapter: multirepo-adapter
schema_version: "1.6"
parent_commit: ab9d65ae42b4049cc8032af80ec069f0aab6ae60
repos:
  - name: Lens
    role: context
    commit: b0f977d414b2f89938604a0b7eaa78ee08bc8700
    path: /workspace/Lens
  - name: Gym
    role: target
    commit: ab9d65ae42b4049cc8032af80ec069f0aab6ae60
    path: /workspace/Gym
upstream_commit: 062a9dbe77174cff673ce033ec2da5463f7998e3
repos_touched: 1
files_touched_total: 8
load_bearing_files:
  - nemo_gym/telemetry/span_groups.py
  - nemo_gym/telemetry/setup.py
  - nemo_gym/telemetry/config.py
preserve_total: 53
tests_verified: true
source_pr_url: https://github.com/NVIDIA-NeMo/Gym/pull/3890
source_pr_title: "fix(telemetry): adopt nemo-lens SpanRegistry and reuse an existing Lens setup"
source_pr_merged_at: "2026-10-01T21:35:41Z"
sibling_license: Apache-2.0
target_license: Apache-2.0
```
