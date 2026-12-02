# trajectories/

| Folder | What produced it | reward | F2P | P2P |
|---|---|---|---|---|
| `opus-5/run_1` | Opus 5 via the openhands-sdk 1.58.2 agent (team harness, 2026-11-13, on the pinned images of this bundle; source run `runs/2026-11-13__04-26-43/b095fe9b-3d74-5f99-86a0-605e92aa__XJaVoZD`) | 0.0 (gate 0: 1 P2P regression) | 12/12 | 52/53 |

Images (task.toml, rebuilt 2026-11-13 from this bundle's final bytes; pushed to ECR and digest-pinned 2026-11-13: env sha256:eb70b5fc…b206, verifier sha256:aadc86cc…88b5):
agent `426628337772.dkr.ecr.ap-south-1.amazonaws.com/envora:b095fe9b-env` (image id `f590ea32a22f`: environment/Dockerfile
plus the harness pre-bake for the **openhands-sdk 1.58.2** agent, `_prebake_dockerfile(..., resolve_provider('claude',
'openhands-sdk'))`; `/opt/openhands-sdk-venv` reports openhands-sdk 1.58.2), verifier `...:b095fe9b-verifier` (image id
`18cff88f2e8a`, built from this bundle's planted tests/; /tests in the image equals tests/ by md5). 

`trajectories/` is excluded from the content-derived uuid.

## Historical: the earlier opus-5/run_1 (stale, not a measurement of this bundle)

An Opus 5 run (openhands-sdk 1.58.2 agent, team harness, 2026-11-01; source run
`runs/2026-11-01__02-34-37/gym-3890-baseline__EMW7CBW`) was recorded for an earlier version of this task: reward 0.000
(gate 0/None from a P2P regression), F2P 5/15, P2P 64/74, tamper 0. It used an earlier instruction.md and was graded on an
earlier test set (15 F2P / 74 P2P); this bundle declares 12 F2P / 53 P2P, so those numbers do not measure this bundle. The
run has been removed from the bundle and replaced by the fresh run below.

## opus-5/run_1 (current)

Fresh Opus 5 run on this bundle (openhands-sdk 1.58.2, the configured scoring judge), 2026-11-13. F2P 12/12, P2P 52/53, tamper 0,
reward 0.0. The one regressed P2P is `tests/unit_tests/telemetry/test_span_groups.py::test_resolving_a_preset_without_lens_fails_loudly`:
the agent's change made resolving a span preset without nemo-lens installed no longer raise
`RuntimeError("requires nemo-lens")` (`Failed: DID NOT RAISE`). This is a genuine behaviour regression of an existing,
discoverable test, so the gate is 0 and the task is Expert. Credential fields are masked as `****`.
