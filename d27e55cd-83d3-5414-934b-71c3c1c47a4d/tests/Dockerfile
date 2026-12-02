# syntax=docker/dockerfile:1.12@sha256:93bfd3b68c109427185cd78b4779fc82b484b0b7618e36d0f104d4d801e66d25

FROM golang:1.27.1-bookworm@sha256:8d48e12ec56735e9358640898b9d9b9fcca110612ed8a5567438c0a1baa24e66 AS build
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG REPO_URL_PARQUET_GO=https://github.com/parquet-go/parquet-go.git
ARG BASE_COMMIT_PARQUET_GO=3564a3f3f6acda6cb3e2298cf50c802bf4d2aa92
ARG REPO_URL_PARQUET_FORMAT=https://github.com/apache/parquet-format.git
ARG BASE_COMMIT_PARQUET_FORMAT=8a5e04bdecf100e8e981daacfa117e8b5aadacb9
ARG SOURCE_DATE_EPOCH=1783445141
ARG APT_SNAPSHOT=20261001T000000Z
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOFLAGS=-mod=readonly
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
apt-get install -y --no-install-recommends patch=2.7.6-7
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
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
fetch "${REPO_URL_PARQUET_GO}" "${BASE_COMMIT_PARQUET_GO}" /workspace/parquet-go parquet-go
fetch "${REPO_URL_PARQUET_FORMAT}" "${BASE_COMMIT_PARQUET_FORMAT}" /workspace/parquet-format parquet-format
printf '{"repos":[{"name":"parquet-format","url":"%s","commit":"%s","path":"/workspace/parquet-format","editable":false},{"name":"parquet-go","url":"%s","commit":"%s","path":"/workspace/parquet-go","editable":true}]}\n' \
  "${REPO_URL_PARQUET_FORMAT}" "${BASE_COMMIT_PARQUET_FORMAT}" "${REPO_URL_PARQUET_GO}" "${BASE_COMMIT_PARQUET_GO}" > /opt/commit_manifest.json
EOS

WORKDIR /workspace/parquet-go

RUN <<'EOS'
set -euo pipefail
pr='parquet-go/pull/551|parquet-go#551'
for tree in /workspace/parquet-go /workspace/parquet-format; do
  if grep -rIq -E "$pr" "$tree"; then
    grep -rIl -E "$pr" "$tree" | while read -r f; do sed -i -E '/^[[:space:]]*(\/\/|#|\*)/ s#(parquet-go/pull/551|parquet-go\#551)#[redacted]#g' "$f"; done
  fi
  if grep -rIn -E "$pr" "$tree"; then echo "PR reference left in $tree" >&2; exit 1; fi
done
if grep -rIl -E 'func TimestampNanos|func TimestampNTZNanos|PrimitiveTimestampNanos|PrimitiveTimestampNTZNanos' /workspace/parquet-go/variant; then
  echo "answer string present in the base tree" >&2; exit 1
fi
EOS

RUN <<'EOS'
set -euo pipefail
test -f /workspace/parquet-format/VariantEncoding.md
grep -n 'TIMESTAMP(isAdjustedToUTC=true, NANOS)' /workspace/parquet-format/VariantEncoding.md
test -z "$(grep -n 'parquet-format' /workspace/parquet-go/go.mod)"
EOS

RUN <<'EOS'
set -euo pipefail
test ! -e vendor
go mod download all
find "${GOMODCACHE}/cache/download" \( -name '*.zip' -o -name '*.lock' \) -delete
EOS

RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
go build ./...
go test -count=1 -run '^$' . ./variant ./bloom
mkdir -p /opt/pristine/workspace/parquet-go /opt/pristine/workspace/parquet-format
tar -C /workspace/parquet-go -cf - . | tar -C /opt/pristine/workspace/parquet-go -xf -
tar -C /workspace/parquet-format -cf - . | tar -C /opt/pristine/workspace/parquet-format -xf -
rm -f "${GOCACHE}/trim.txt" "${GOCACHE}/testexpand"*
chmod -R a-w /workspace/parquet-format /opt/pristine /opt/repo-meta /opt/commit_manifest.json
EOS

FROM golang:1.27.1-bookworm@sha256:8d48e12ec56735e9358640898b9d9b9fcca110612ed8a5567438c0a1baa24e66 AS runtime
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG SOURCE_DATE_EPOCH=1783445141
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
apt-get install -y --no-install-recommends patch=2.7.6-7
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS

COPY --from=build --chown=1000:1000 /workspace/parquet-go /workspace/parquet-go
COPY --from=build /workspace/parquet-format /workspace/parquet-format
COPY --from=build /opt /opt
COPY --from=build --chown=1000:1000 /home/agent /home/agent
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOPROXY=off \
    GOFLAGS=-mod=readonly
ENV UV_TOOL_DIR=/opt/uv-tools \
    UV_TOOL_BIN_DIR=/usr/local/bin \
    UV_PYTHON_INSTALL_DIR=/opt/uv-python \
    UV_CACHE_DIR=/tmp/uv-cache \
    PATH=/opt/grader-venv/bin:/usr/local/go/bin:/go/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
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
uv python install 3.14.6
uv venv --python 3.14.6 /opt/grader-venv
uv pip install --python /opt/grader-venv/bin/python --exclude-newer 2026-10-15T00:00:00Z pytest==9.1.1
uv tool install --exclude-newer 2026-10-15T00:00:00Z --python 3.14.6 --with litellm==1.102.0 'harbor-rewardkit==0.2.3'
chmod -R a+rX /opt/uv-tools /opt/uv-python /opt/grader-venv
rm -rf /tmp/uv-cache
EOS
RUN <<'EOS'
set -euo pipefail
test "$(command -v python3)" = /opt/grader-venv/bin/python3
python3 -c 'import sys; assert sys.version_info >= (3,14), sys.version; print(sys.version)'
python3 -c 'import pytest, sys; print("pytest", pytest.__version__, "on", sys.version.split()[0])'
python3 -c 'import tomllib; print("tomllib ok")'
if python3 -c 'import anthropic' 2>/dev/null; then echo "anthropic SDK must not be importable by the grader" >&2; exit 1; fi
rewardkit --help > /dev/null
EOS

LABEL org.opencontainers.image.title="envora-parquet-go-variant-spec-verifier" \
      org.opencontainers.image.description="parquet-go/parquet-go at 3564a3f3f6ac next to apache/parquet-format at 8a5e04bdecf1 (read-only), with the grader" \
      org.opencontainers.image.source="https://github.com/parquet-go/parquet-go" \
      org.opencontainers.image.revision="3564a3f3f6acda6cb3e2298cf50c802bf4d2aa92" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.url="https://www.ethara.ai"
WORKDIR /workspace/parquet-go
COPY . /tests
