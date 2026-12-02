# syntax=docker/dockerfile:1.12@sha256:93bfd3b68c109427185cd78b4779fc82b484b0b7618e36d0f104d4d801e66d25

# Agent image: NVIDIA-NeMo/Gym (editable target) linked to a read-only checkout of
# NVIDIA-NeMo/Lens, fetched by SHA and warmed so the agent phase needs no network.

# The build and runtime prefixes below are byte-identical in environment/Dockerfile
# and tests/Dockerfile so both images share their layers.
FROM python:3.13.14-slim-bookworm@sha256:67a1e1f215ccda113cfc024e8639049257e88f273898f595b61476d128d387e8 AS build
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG REPO_URL_GYM=https://github.com/NVIDIA-NeMo/Gym.git
ARG BASE_COMMIT_GYM=ab9d65ae42b4049cc8032af80ec069f0aab6ae60
ARG REPO_URL_LENS=https://github.com/NVIDIA-NeMo/Lens.git
ARG BASE_COMMIT_LENS=b0f977d414b2f89938604a0b7eaa78ee08bc8700
ARG SOURCE_DATE_EPOCH=1790884019
ARG APT_SNAPSHOT=20261001T000000Z
ENV PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    UV_CACHE_DIR=/tmp/uv-cache \
    UV_PYTHON_DOWNLOADS=never \
    UV_LINK_MODE=copy \
    PYTHONDONTWRITEBYTECODE=1
RUN case "${TARGETARCH}" in amd64|arm64) echo "target arch ${TARGETARCH}" ;; *) echo "unsupported TARGETARCH=${TARGETARCH}" >&2; exit 1 ;; esac
RUN <<'EOS'
set -euo pipefail
rm -f /etc/apt/sources.list.d/debian.sources /etc/apt/sources.list
{
  echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/${APT_SNAPSHOT} bookworm main"
  echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/${APT_SNAPSHOT} bookworm-updates main"
  echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian-security/${APT_SNAPSHOT} bookworm-security main"
} > /etc/apt/sources.list.d/snapshot.list
apt-get -o Acquire::Check-Valid-Until=false update
apt-get install -y --no-install-recommends git=1:2.39.5-0+deb12u3 patch=2.7.6-7 curl
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS

# Pinned static uv (the target's own installer: uv.lock; also used by the verifier for the
# Rewardkit interpreter).
RUN <<'EOS'
set -euo pipefail
case "${TARGETARCH}" in
  arm64) uv_arch=aarch64; uv_sha=bc28063fe57e76a2d632d804cae9c602f8aded1d99f41025d7fefeb66b10befd ;;
  amd64) uv_arch=x86_64; uv_sha=b80bd6952ee11b920b5ab2a35dbccddc364f579e5f2e028d115848cdaa72963e ;;
  *) echo "unsupported TARGETARCH=${TARGETARCH}" >&2; exit 1 ;;
esac
curl -fsSL -o /tmp/uv.tgz "https://github.com/astral-sh/uv/releases/download/0.11.22/uv-${uv_arch}-unknown-linux-musl.tar.gz"
echo "${uv_sha}  /tmp/uv.tgz" | sha256sum -c -
tar -xzf /tmp/uv.tgz -C /usr/local/bin --strip-components=1 "uv-${uv_arch}-unknown-linux-musl/uv" "uv-${uv_arch}-unknown-linux-musl/uvx"
rm -f /tmp/uv.tgz
uv --version
EOS

# Fetch both repositories by SHA, assert HEAD, record metadata, scrub history.
RUN <<'EOS'
set -euo pipefail
fetch() {
  local url=$1 sha=$2 dir=$3 name=$4
  mkdir -p "$dir"
  git -C "$dir" init -q
  git -C "$dir" remote add origin "$url"
  git -C "$dir" fetch -q --depth 1 origin "$sha"
  git -C "$dir" -c advice.detachedHead=false checkout -q FETCH_HEAD
  test "$(git -C "$dir" rev-parse HEAD)" = "$sha"
  git -C "$dir" remote remove origin
  test -z "$(git -C "$dir" remote)"
  test -z "$(git -C "$dir" tag)"
  test "$(git -C "$dir" rev-list --all --count)" = "1"
  mkdir -p /opt/repo-meta
  printf '{"name":"%s","url":"%s","commit":"%s","path":"%s","commit_time":"%s"}\n' \
    "$name" "$url" "$sha" "$dir" "$(git -C "$dir" log -1 --format=%cI)" > "/opt/repo-meta/${name}.json"
  rm -rf "$dir/.git"
}
fetch "${REPO_URL_GYM}" "${BASE_COMMIT_GYM}" /workspace/Gym Gym
fetch "${REPO_URL_LENS}" "${BASE_COMMIT_LENS}" /workspace/Lens Lens
printf '{"repos":[{"name":"Lens","url":"%s","commit":"%s","path":"/workspace/Lens","editable":false},{"name":"Gym","url":"%s","commit":"%s","path":"/workspace/Gym","editable":true}]}\n' \
  "${REPO_URL_LENS}" "${BASE_COMMIT_LENS}" "${REPO_URL_GYM}" "${BASE_COMMIT_GYM}" > /opt/commit_manifest.json
# The grader applies agent diffs with patch(1), which refuses symlinks. Both trees carry
# relative in-tree symlinks (agent-skill folders, CLAUDE.md -> AGENTS.md, one prompt
# template; none under a vendor/ folder): each becomes a copy of its target.
for tree in /workspace/Gym /workspace/Lens; do
  while IFS= read -r -d '' link; do
    target=$(readlink -f "$link")
    case "$target" in "$tree"/*) ;; *) echo "symlink escapes its tree: $link -> $target" >&2; exit 1 ;; esac
    test -e "$target"
    rm "$link"
    cp -RL "$target" "$link"
  done < <(find "$tree" -type l -not -path '*/vendor/*' -print0)
done
test -z "$(find /workspace -type l)"
EOS

WORKDIR /workspace/Gym

# Leak-strip: the task's own PR may only be redacted in comment lines; the base
# trees are expected to contain no reference to it and no answer strings.
RUN <<'EOS'
set -euo pipefail
for tree in /workspace/Gym /workspace/Lens; do
  refs=$(grep -rIn -E 'NVIDIA-NeMo/Gym/pull/3890|Gym#3890' "$tree" || [ $? -eq 1 ])
  if [ -n "$refs" ]; then
    echo "$refs" | cut -d: -f1 | sort -u | while read -r f; do sed -i -E '/^[[:space:]]*(\/\/|#|\*)/ s#(NVIDIA-NeMo/Gym/pull/3890|Gym\#3890)#[redacted]#g' "$f"; done
  fi
  left=$(grep -rIn -E 'NVIDIA-NeMo/Gym/pull/3890|Gym#3890' "$tree" || [ $? -eq 1 ])
  test -z "$left"
  answers=$(grep -rIl -E 'register_span_groups|_OWNS_PROVIDERS|lens_initialised_elsewhere|NOT_MIRRORED' "$tree" || [ $? -eq 1 ])
  test -z "$answers"
done
EOS

# CROSSREPO-LINK: the target's [tool.uv.sources] pins nemo-lens (extra `telemetry`) to a
# git commit of NVIDIA-NeMo/Lens; the read-only checkout is the commit this task builds
# against. /opt/venv is a CPython 3.13.14 venv (the target's .python-version) holding
# only the uv.lock distributions the telemetry unit tests import (the dev and telemetry
# extras' pytest, pytest-asyncio, pytest-xdist and OpenTelemetry packages, and the core
# packages nemo_gym.server_utils / nemo_gym.global_config import, ray among them for its
# distribution metadata), each at its exact uv.lock version; nemo-lens is installed
# editable from /workspace/Lens and nemo-gym editable from /workspace/Gym, so both
# resolve to the checkouts. pyproject.toml and uv.lock stay untouched.
RUN <<'EOS'
set -euo pipefail
find /workspace | sort > /tmp/tree.before
cp pyproject.toml /tmp/pyproject.toml.orig
cp uv.lock /tmp/uv.lock.orig
uv export --frozen --no-hashes --no-header --no-annotate --no-emit-project \
  --extra telemetry --extra dev --format requirements.txt \
  | grep -v -E '^nemo-lens @ ' > /tmp/constraints.txt
grep -q -E '^ray==' /tmp/constraints.txt
python3.13 -m venv /opt/venv
uv pip install --python /opt/venv/bin/python --exclude-newer 2026-10-01T21:35:41Z -c /tmp/constraints.txt \
  'pytest' 'pytest-asyncio' 'pytest-xdist' \
  'opentelemetry-api' 'opentelemetry-sdk' 'opentelemetry-exporter-otlp-proto-grpc' \
  'opentelemetry-exporter-otlp-proto-http' 'opentelemetry-instrumentation-fastapi' \
  'opentelemetry-instrumentation-aiohttp-client' \
  'pydantic' 'omegaconf' 'hydra-core' 'fastapi' 'uvicorn' 'aiohttp' 'anyio' 'requests' \
  'orjson' 'itsdangerous' 'rich' 'psutil' 'openai' 'yappi' 'pydot' 'ray'
uv pip install --python /opt/venv/bin/python --exclude-newer 2026-10-01T21:35:41Z --no-deps \
  -e /workspace/Lens -e /workspace/Gym
# setuptools' editable build writes its egg-info into the checkouts; nothing reads it.
rm -rf /workspace/Lens/src/nemo_lens.egg-info /workspace/Gym/cache/nemo_gym.egg-info
# Lean on purpose: the only unmet requirements are nemo-gym's own core dependencies that
# no graded test file imports (anthropic, mlflow, datasets, wandb, ...).
check=$(uv pip check --python /opt/venv/bin/python 2>&1 || [ $? -eq 1 ])
echo "$check" | grep -E '^The package' | grep -v -E '^The package `nemo-gym` requires' > /tmp/unmet.txt || [ $? -eq 1 ]
test ! -s /tmp/unmet.txt
rm -f /tmp/unmet.txt
# the venv's own bundled pip (python3.13 -m venv) is not a uv.lock distribution
uv pip freeze --python /opt/venv/bin/python --exclude-editable | grep -v -E '^pip==' > /tmp/freeze.txt
/opt/venv/bin/python - <<'PY'
import re
norm = lambda s: re.sub(r"[-_.]+", "-", s.split(";")[0].strip().lower())
pins = {norm(l) for l in open("/tmp/constraints.txt") if l.strip() and not l.startswith("#")}
got = [norm(l) for l in open("/tmp/freeze.txt") if l.strip()]
bad = [g for g in got if g not in pins]
assert not bad, f"installed versions not in uv.lock: {bad}"
print(f"{len(got)} distributions, all at their uv.lock versions")
PY
rm -f /tmp/constraints.txt /tmp/freeze.txt
/opt/venv/bin/python - <<'PY'
import pathlib, sys, nemo.lens, nemo_gym, pytest
assert sys.version_info[:3] == (3, 13, 14), sys.version
assert pathlib.Path(nemo.lens.__file__).is_relative_to("/workspace/Lens/src"), nemo.lens.__file__
assert pathlib.Path(nemo_gym.__file__).is_relative_to("/workspace/Gym"), nemo_gym.__file__
assert pytest.__version__ == "9.0.3", pytest.__version__
PY
cmp pyproject.toml /tmp/pyproject.toml.orig
cmp uv.lock /tmp/uv.lock.orig
rm -f /tmp/pyproject.toml.orig /tmp/uv.lock.orig
rm -rf /tmp/uv-cache
# the installs wrote nothing into the checkouts
find /workspace | sort | cmp - /tmp/tree.before
rm -f /tmp/tree.before
# Keep the locked venv closed to bare `pip install`s (e.g. a later image layer that
# installs its own pytest with whichever `pip` is first on PATH): drop the venv's pip
# entry points, so `pip` is the base image's interpreter; `python -m pip` still works.
rm /opt/venv/bin/pip /opt/venv/bin/pip3 /opt/venv/bin/pip3.13
test -z "$(ls /opt/venv/bin | grep -E '^pip')"
EOS

# Offline: run the base tests of a graded file, then take the pristine copies and
# freeze the read-only trees.
RUN --network=none <<'EOS'
set -euo pipefail
find /workspace | sort > /tmp/tree.before
/opt/venv/bin/python -m pytest -p no:cacheprovider -p no:randomly -q tests/unit_tests/telemetry/test_config.py
find /workspace | sort | cmp - /tmp/tree.before
rm -f /tmp/tree.before
test -z "$(find /workspace -name __pycache__ -o -name .pytest_cache)"
test -z "$(find /workspace -type l)"
mkdir -p /opt/pristine/workspace/Gym /opt/pristine/workspace/Lens
tar -C /workspace/Gym -cf - . | tar -C /opt/pristine/workspace/Gym -xf -
tar -C /workspace/Lens -cf - . | tar -C /opt/pristine/workspace/Lens -xf -
chmod -R a-w /workspace/Lens /opt/pristine /opt/repo-meta /opt/commit_manifest.json
EOS

# Agent-image gates (offline). Only the marker file reaches the runtime image.
FROM build AS gates
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
WORKDIR /workspace/Gym
RUN --network=none <<'EOS'
set -euo pipefail
# the linked sibling carries the span registry and rank attributes the fix consumes
/opt/venv/bin/python -c 'from nemo.lens.groups import SpanRegistry; from nemo.lens.semconv import NV_DL_RANK, NV_DL_WORLD_SIZE; SpanRegistry.register; SpanRegistry.resolve; print(NV_DL_RANK, NV_DL_WORLD_SIZE)'
# the module under repair is absent at base for the recorded reason
if out=$(/opt/venv/bin/python -c 'from nemo_gym.telemetry.span_groups import register_span_groups' 2>&1); then echo "gate unexpectedly imported" >&2; exit 1; fi
echo "$out" | grep -F "cannot import name 'register_span_groups'"
test -z "$(find /workspace -name __pycache__)"
echo ok > /gates.ok
EOS

FROM python:3.13.14-slim-bookworm@sha256:67a1e1f215ccda113cfc024e8639049257e88f273898f595b61476d128d387e8 AS runtime
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG SOURCE_DATE_EPOCH=1790884019
ARG APT_SNAPSHOT=20261001T000000Z
RUN case "${TARGETARCH}" in amd64|arm64) echo "target arch ${TARGETARCH}" ;; *) echo "unsupported TARGETARCH=${TARGETARCH}" >&2; exit 1 ;; esac
RUN <<'EOS'
set -euo pipefail
rm -f /etc/apt/sources.list.d/debian.sources /etc/apt/sources.list
{
  echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/${APT_SNAPSHOT} bookworm main"
  echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/${APT_SNAPSHOT} bookworm-updates main"
  echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian-security/${APT_SNAPSHOT} bookworm-security main"
} > /etc/apt/sources.list.d/snapshot.list
apt-get -o Acquire::Check-Valid-Until=false update
apt-get install -y --no-install-recommends git=1:2.39.5-0+deb12u3 patch=2.7.6-7
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS

COPY --from=build --chown=1000:1000 /workspace/Gym /workspace/Gym
COPY --from=build /workspace/Lens /workspace/Lens
COPY --from=build /opt /opt
COPY --from=build /usr/local/bin/uv /usr/local/bin/uvx /usr/local/bin/
# pytest-xdist (uv.lock dev group) is installed; without this, `-n auto` starts one worker
# per host logical CPU, not per CPU the container may use (4, task.toml).
ENV PYTEST_XDIST_AUTO_NUM_WORKERS=4
ENV VIRTUAL_ENV=/opt/venv \
    PATH=/opt/venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONDONTWRITEBYTECODE=1
RUN <<'EOS'
set -euo pipefail
groupadd -g 1000 agent
useradd -u 1000 -g 1000 -d /home/agent -s /bin/bash -m agent
chmod 0711 /root
find / -xdev -perm /6000 -type f -exec chmod ug-s {} +
test -z "$(find / -xdev -perm /6000 -type f 2>/dev/null)"
rm -f /var/log/lastlog /var/log/faillog
EOS

COPY --from=gates /gates.ok /opt/gates.ok
# The target's pyproject [tool.uv] (exclude-dependencies drops cryptography, among others)
# would otherwise apply to every uv command run from /workspace/Gym, including installs of
# unrelated tools into their own venvs (an OpenHands SDK venv then lacks cryptography).
# The task's venv is already installed above, so uv here reads no project or user config.
ENV UV_NO_CONFIG=1
ENV LLM_MAX_OUTPUT_TOKENS=32000
LABEL org.opencontainers.image.title="envora-gym-telemetry-span-registry-agent" \
      org.opencontainers.image.description="NVIDIA-NeMo/Gym at ab9d65ae42b4 linked to NVIDIA-NeMo/Lens at b0f977d414b2 (read-only)" \
      org.opencontainers.image.source="https://github.com/NVIDIA-NeMo/Gym" \
      org.opencontainers.image.revision="ab9d65ae42b4049cc8032af80ec069f0aab6ae60" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.url="https://www.ethara.ai"
WORKDIR /workspace/Gym
