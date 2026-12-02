# Gym telemetry breaks with the newer nemo-lens and when another library set up Lens first

## Description

nemo-lens made several breaking API changes after the commit Gym's telemetry was written
against, and NeMo-RL already uses the newer Lens. That breaks Gym's telemetry when Gym runs
inside a NeMo-RL job, in two ways:

1. **Gym's telemetry does not work with the newer Lens.** Lens replaced the span-group base
   class that Gym's `GymSpanGroup` subclasses with a registry that libraries declare their
   groups into, and it dropped the option Gym uses to hand its span-group class to Lens's
   configuration. Lens also removed rank-based export filtering together with the
   rank/world-size arguments of its telemetry setup.
2. **Gym's telemetry setup fails when NeMo-RL initialised Lens first.** Lens allows one
   telemetry setup per process, and NeMo-RL reaches it before Gym does.

## Expected Behavior

- Gym's telemetry works against the Lens commit this workspace resolves `nemo.lens` to.
- Importing `nemo_gym.telemetry.span_groups` declares Gym's span groups and presets to
  Lens's registry under Gym's own namespace, following the same pattern as NeMo-RL's span
  groups. `GymSpanGroup` no longer subclasses a Lens class: it becomes a plain class of
  string constants that keeps its group set, presets and `resolve()` (now answered by the
  registry), so call sites are unchanged. Gym declares only the groups it emits itself:
  `job`, `server`, `http_client`, `rollout`, `verify`, `agent`, `model_call` and `sandbox`;
  the training-oriented groups it used to inherit from Lens are no longer Gym's.
- An unknown span-group name is now ignored with a warning instead of raising, which is
  Lens's new behaviour.
- `init_telemetry` reuses a Lens setup that another library already created in the
  process: it wraps the existing providers in a handle instead of setting Lens up again.
  Lens offers no public signal for an existing setup; its private initialisation flag is the
  only one. When Gym reuses such a setup, the owner's span-group setting, service name and
  exporter apply and Gym's `telemetry:` block is ignored in that process; presets combine
  across libraries, so Gym's groups are still enabled.
- `shutdown_telemetry` does not shut down providers that Gym does not own.
- `export_strategy` and `export_rank` are removed from `TelemetryConfig`, because Lens
  removed rank-based export filtering. Configs that still set them keep loading (the config
  allows extra keys) and the fields have no effect. Each Gym server reports itself as rank 0
  of a world of size 1 through Lens's resource attributes.

## Required interface

- `nemo_gym.telemetry.span_groups.NAMESPACE`: a module-level string constant, the Lens
  registry namespace Gym owns.
- `nemo_gym.telemetry.span_groups.register_span_groups() -> None`: declares Gym's span
  groups and presets to Lens; the module calls it when it is imported.

Gym resolves against the read-only reference repository `NVIDIA-NeMo/Lens` at its pinned,
unreleased commit (the newer Lens commit, which this workspace already resolves `nemo.lens`
to); read its span-group registry, telemetry setup and resource-attribute API before you
change Gym, and build against the exact definitions it exposes.

Do not create, modify or delete test files, test data or fixtures; verify your
change with the existing tests, and run the tests of the code you change before
you finish.

The repository is at `Gym`, checked out at commit
`ab9d65ae42b4049cc8032af80ec069f0aab6ae60`.

---

## Workspace

The following repositories are pre-installed in your workspace and available for import:

| Repository | Path |
|---|---|
| `NVIDIA-NeMo/Gym` | `Gym` |
| `NVIDIA-NeMo/Lens` | `Lens` |

Consult `Lens` to determine the exact definitions the target expects. Do not modify anything under that checkout, and do not edit tests or fixtures.
