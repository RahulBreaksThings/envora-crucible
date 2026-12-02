# syntax=docker/dockerfile:1.12@sha256:93bfd3b68c109427185cd78b4779fc82b484b0b7618e36d0f104d4d801e66d25

FROM debian:bookworm-20260918-slim@sha256:3783cc01769c7b2b1b83a5c5ad96c815348e28ed7da68e2e3687004faa906251 AS build
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG REPO_URL_CTRL_BPS_HTCONDOR=https://github.com/lsst/ctrl_bps_htcondor.git
ARG BASE_COMMIT_CTRL_BPS_HTCONDOR=034e77108caa2161aa3c9c47daadb3b91d7f9223
ARG REPO_URL_CTRL_BPS=https://github.com/lsst/ctrl_bps.git
ARG BASE_COMMIT_CTRL_BPS=b0742c23eba591d59de6df520c145e2abef2afc1
ARG SOURCE_DATE_EPOCH=1787669591
ARG APT_SNAPSHOT=20261001T000000Z
ARG PYTHON_VERSION=3.14.6
ARG PY_EXCLUDE_NEWER=2026-08-25T14:53:11Z
ARG PYTEST_EXCLUDE_NEWER=2026-06-20T00:00:00Z
ENV UV_PYTHON_INSTALL_DIR=/opt/uv-python \
    UV_CACHE_DIR=/tmp/uv-cache \
    UV_NO_PROGRESS=1 \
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
apt-get -o Acquire::Check-Valid-Until=false -o Acquire::Retries=5 update
apt-get -o Acquire::Retries=5 install -y --no-install-recommends ca-certificates=20250419~deb12u1 curl=7.88.1-10+deb12u15 git=1:2.39.5-0+deb12u3 patch=2.7.6-7 gcc=4:12.2.0-3 libc6-dev=2.36-9+deb12u14 libffi-dev=3.4.4-1 libnss-myhostname=252.39-1~deb12u2
sed -i 's/^hosts:.*/hosts:          files myhostname dns/' /etc/nsswitch.conf
grep -qx 'hosts:          files myhostname dns' /etc/nsswitch.conf
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS

RUN <<'EOS'
set -euo pipefail
case "${TARGETARCH}" in
  arm64) uv_arch=aarch64; uv_sha=bc28063fe57e76a2d632d804cae9c602f8aded1d99f41025d7fefeb66b10befd ;;
  amd64) uv_arch=x86_64; uv_sha=b80bd6952ee11b920b5ab2a35dbccddc364f579e5f2e028d115848cdaa72963e ;;
  *) echo "unsupported TARGETARCH=${TARGETARCH}" >&2; exit 1 ;;
esac
curl -fsSL --retry 5 --retry-all-errors -o /tmp/uv.tgz "https://github.com/astral-sh/uv/releases/download/0.11.22/uv-${uv_arch}-unknown-linux-musl.tar.gz"
echo "${uv_sha}  /tmp/uv.tgz" | sha256sum -c -
mkdir -p /opt/uv/bin
tar -xzf /tmp/uv.tgz -C /opt/uv/bin --strip-components=1 "uv-${uv_arch}-unknown-linux-musl/uv" "uv-${uv_arch}-unknown-linux-musl/uvx"
rm -f /tmp/uv.tgz
/opt/uv/bin/uv --version
/opt/uv/bin/uv python install "${PYTHON_VERSION}"
/opt/uv/bin/uv venv --python "${PYTHON_VERSION}" /opt/venv
test "$(/opt/venv/bin/python -c 'import platform; print(platform.python_version())')" = "${PYTHON_VERSION}"
EOS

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
fetch "${REPO_URL_CTRL_BPS_HTCONDOR}" "${BASE_COMMIT_CTRL_BPS_HTCONDOR}" /workspace/ctrl_bps_htcondor ctrl_bps_htcondor
fetch "${REPO_URL_CTRL_BPS}" "${BASE_COMMIT_CTRL_BPS}" /workspace/ctrl_bps ctrl_bps
printf '{"repos":[{"name":"ctrl_bps","url":"%s","commit":"%s","path":"/workspace/ctrl_bps","editable":false},{"name":"ctrl_bps_htcondor","url":"%s","commit":"%s","path":"/workspace/ctrl_bps_htcondor","editable":true}]}\n' \
  "${REPO_URL_CTRL_BPS}" "${BASE_COMMIT_CTRL_BPS}" "${REPO_URL_CTRL_BPS_HTCONDOR}" "${BASE_COMMIT_CTRL_BPS_HTCONDOR}" > /opt/commit_manifest.json
EOS

WORKDIR /workspace/ctrl_bps_htcondor

RUN <<'EOS'
set -euo pipefail
pr='lsst/ctrl_bps_htcondor/pull/83([^0-9]|$)|ctrl_bps_htcondor#83([^0-9]|$)'
for tree in /workspace/ctrl_bps_htcondor /workspace/ctrl_bps; do
  if grep -rIl -E "$pr" "$tree" > /tmp/refs.txt; then
    while read -r f; do sed -i -E '/^[[:space:]]*(#|\/\/|\*)/ s#(lsst/ctrl_bps_htcondor/pull/83|ctrl_bps_htcondor\#83)([^0-9]|$)#[redacted]\2#g' "$f"; done < /tmp/refs.txt
  fi
  rm -f /tmp/refs.txt
  if grep -rIn -E "$pr" "$tree"; then echo "a reference to the task's PR is left in $tree" >&2; exit 1; fi
  if grep -rIl -E '_translate_command_line|_update_job_summary|_add_lazy_placeholder|_fix_env_var_syntax_shell|bps_lazy_mapping|bpsUseHTCEnvironment|saveHTCdot|payloadCommand|gwjobCommand|gwjobExports|HoldReasonCode =\?= 12' "$tree"; then
    echo "an answer string is present in $tree" >&2; exit 1
  fi
done
EOS

RUN <<'EOS'
set -euo pipefail
printf 'Metadata-Version: 2.1\nName: lsst-ctrl-bps-htcondor\nVersion: 30.2026.3401\n' > /workspace/ctrl_bps_htcondor/PKG-INFO
printf 'Metadata-Version: 2.1\nName: lsst-ctrl-bps\nVersion: 30.2026.3500\n' > /workspace/ctrl_bps/PKG-INFO
cat > /tmp/requirements.txt <<'REQ'
annotated-types==0.8.0
astropy==8.0.1
astropy-iers-data==0.2026.8.24.0.24.29
backoff==2.2.1
boto3==1.43.79
botocore==1.43.79
click==8.4.2
deprecated==1.3.1
frozendict==2.4.7
greenlet==3.5.5
hpgeom==1.5.4
htcondor==24.0.23
iniconfig==2.3.0
jmespath==1.1.0
lsst-ctrl-mpexec==30.2026.3400
lsst-pex-config==30.2026.3400
lsst-resources==30.2026.3400
lsst-sphgeom==30.2026.1600
networkx==3.6.1
numpy==2.5.2
packaging==26.3
pluggy==1.6.0
psutil==7.2.2
pyarrow==25.0.1
pydantic==2.13.4
pydantic-core==2.46.4
pyerfa==2.0.1.5
pygments==2.21.0
pytest==9.1.1
python-dateutil==2.9.0.post0
pyyaml==6.0.3
s3transfer==0.19.2
six==1.17.0
sqlalchemy==2.0.52
structlog==26.1.0
threadpoolctl==3.6.0
typing-extensions==4.16.0
typing-inspection==0.4.4
urllib3==2.7.0
wcwidth==0.8.2
wrapt==2.3.0
zstandard==0.23.0
ruff==0.14.5
lsst-daf-butler @ git+https://github.com/lsst/daf_butler@84564cac1b437d28c8e6136116b0f2fddf111810
lsst-pipe-base @ git+https://github.com/lsst/pipe_base@ff70e8ae05df88199243e75ba73c4fb1b5554fb1
lsst-utils @ git+https://github.com/lsst/utils@36f3e0efcb38c1da6b56e14e9f24f5ba3b471e70
REQ
ex=(--python /opt/venv/bin/python --exclude-newer "${PY_EXCLUDE_NEWER}" --exclude-newer-package "pytest=${PYTEST_EXCLUDE_NEWER}")
for attempt in 1 2 3 4 5; do
  if /opt/uv/bin/uv pip install "${ex[@]}" --no-deps -r /tmp/requirements.txt; then break; fi
  test "$attempt" -lt 5
  sleep $((attempt * 10))
done
/opt/uv/bin/uv pip install "${ex[@]}" --no-deps -e /workspace/ctrl_bps
/opt/uv/bin/uv pip install "${ex[@]}" --no-deps -e /workspace/ctrl_bps_htcondor
find /workspace -name '*.egg-info' -prune -exec rm -rf {} +
/opt/uv/bin/uv pip check --python /opt/venv/bin/python
/opt/venv/bin/python - <<'PY'
import lsst.ctrl.bps
import lsst.ctrl.bps.htcondor

assert lsst.ctrl.bps.__file__ == "/workspace/ctrl_bps/python/lsst/ctrl/bps/__init__.py", lsst.ctrl.bps.__file__
assert lsst.ctrl.bps.htcondor.__file__ == "/workspace/ctrl_bps_htcondor/python/lsst/ctrl/bps/htcondor/__init__.py", lsst.ctrl.bps.htcondor.__file__
assert (lsst.ctrl.bps.htcondor.__version__, lsst.ctrl.bps.__version__) == ("30.2026.3401", "30.2026.3500")
PY
test "$(/opt/venv/bin/python -m pytest --version 2>&1)" = "pytest 9.1.1"
test "$(/opt/venv/bin/python -c 'import importlib.metadata as m; print(m.version("ruff"))')" = "0.14.5"
/opt/uv/bin/uv pip list --python /opt/venv/bin/python
rm -rf /tmp/uv-cache /tmp/requirements.txt
EOS

RUN --network=none <<'EOS'
set -euo pipefail
rm -rf /tmp/scratch && cp -a /workspace/ctrl_bps_htcondor /tmp/scratch
(cd /tmp/scratch && /opt/venv/bin/python -m pytest -q -p no:cacheprovider tests \
  --deselect tests/test_dagman_configurator.py::DagmanConfiguratorTestCase::testPrepareConfigWriteFailure \
  --deselect tests/test_lssthtc.py::HtcCheckDagmanOutputTestCase::test_permissions_output_file \
  --deselect tests/test_provisioner.py::ProvisionerTestCase::testConfigureOsError | tail -n 1 | tee /tmp/base-suite.txt)
grep -Eq '^266 passed, 3 deselected' /tmp/base-suite.txt
rm -rf /tmp/scratch /tmp/base-suite.txt
test -z "$(find /workspace \( -name __pycache__ -o -name .pytest_cache -o -name '*.pyc' -o -name '*.egg-info' \) -print -quit)"
mkdir -p /opt/pristine/workspace/ctrl_bps_htcondor /opt/pristine/workspace/ctrl_bps
tar -C /workspace/ctrl_bps_htcondor -cf - . | tar -C /opt/pristine/workspace/ctrl_bps_htcondor -xf -
tar -C /workspace/ctrl_bps -cf - . | tar -C /opt/pristine/workspace/ctrl_bps -xf -
chmod -R a-w /workspace/ctrl_bps /opt/pristine /opt/repo-meta /opt/commit_manifest.json
EOS

FROM debian:bookworm-20260918-slim@sha256:3783cc01769c7b2b1b83a5c5ad96c815348e28ed7da68e2e3687004faa906251 AS runtime
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG SOURCE_DATE_EPOCH=1787669591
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
apt-get -o Acquire::Check-Valid-Until=false -o Acquire::Retries=5 update
apt-get -o Acquire::Retries=5 install -y --no-install-recommends ca-certificates=20250419~deb12u1 git=1:2.39.5-0+deb12u3 patch=2.7.6-7 libnss-myhostname=252.39-1~deb12u2
sed -i 's/^hosts:.*/hosts:          files myhostname dns/' /etc/nsswitch.conf
grep -qx 'hosts:          files myhostname dns' /etc/nsswitch.conf
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS

COPY --from=build --chown=1000:1000 /workspace/ctrl_bps_htcondor /workspace/ctrl_bps_htcondor
COPY --from=build /workspace/ctrl_bps /workspace/ctrl_bps
COPY --from=build /opt /opt

ENV LITELLM_LOCAL_MODEL_COST_MAP=True

ENV UV_TOOL_DIR=/opt/uv-tools \
    UV_TOOL_BIN_DIR=/usr/local/bin \
    UV_PYTHON_INSTALL_DIR=/opt/uv-python \
    UV_CACHE_DIR=/tmp/uv-cache
RUN <<'EOS'
set -euo pipefail
/opt/uv/bin/uv --version
/opt/uv/bin/uv tool install --exclude-newer 2026-10-15T00:00:00Z --python 3.14.6 --with litellm==1.102.0 'harbor-rewardkit==0.2.3'
chmod -R a+rX /opt/uv-tools /opt/uv-python
rewardkit --help > /dev/null
test "$(/opt/venv/bin/python -m pytest --version 2>&1)" = "pytest 9.1.1"
rm -rf /tmp/uv-cache
EOS

ENV PYTEST_ADDOPTS="-c /opt/pristine/workspace/ctrl_bps_htcondor/pyproject.toml --rootdir=/workspace/ctrl_bps_htcondor" \
    PYTHONSAFEPATH=1
RUN <<'EOS'
set -euo pipefail
site=$(/opt/venv/bin/python -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')
printf '"""Inert: shadows any sitecustomize.py on a later sys.path entry."""\n' > "$site/sitecustomize.py"
test "$(cd /workspace/ctrl_bps_htcondor && /opt/venv/bin/python -c 'import sitecustomize; print(sitecustomize.__file__)')" = "$site/sitecustomize.py"
EOS

RUN <<'EOS'
set -euo pipefail
ln -s /opt/venv /opt/grader-venv
test "$(/opt/grader-venv/bin/python -m pytest --version 2>&1)" = "pytest 9.1.1"
test "$(/opt/grader-venv/bin/python -c 'import lsst.ctrl.bps as b; print(b.__file__)')" = /workspace/ctrl_bps/python/lsst/ctrl/bps/__init__.py
EOS

LABEL org.opencontainers.image.title="envora-ctrl-bps-htcondor-submit-jobs-verifier" \
      org.opencontainers.image.source="https://github.com/lsst/ctrl_bps_htcondor" \
      org.opencontainers.image.revision="034e77108caa2161aa3c9c47daadb3b91d7f9223" \
      org.opencontainers.image.licenses="BSD-3-Clause OR GPL-3.0-or-later" \
      org.opencontainers.image.url="https://www.ethara.ai" \
      org.opencontainers.image.authors="yug.patidar@ethara.ai" \
      org.opencontainers.image.vendor="Ethara.AI"
WORKDIR /workspace/ctrl_bps_htcondor
COPY . /tests
