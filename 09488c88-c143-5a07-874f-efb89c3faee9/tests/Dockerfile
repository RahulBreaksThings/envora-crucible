# syntax=docker/dockerfile:1.12@sha256:93bfd3b68c109427185cd78b4779fc82b484b0b7618e36d0f104d4d801e66d25

FROM golang:1.26.5-bookworm@sha256:53eeac89074db483fdf0ab3be1df32bf6e47562263d2d0d6baa7f26acb4957dd AS build
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG REPO_URL_PMG=https://github.com/safedep/pmg.git
ARG BASE_COMMIT_PMG=c3769e0ad4e83826d2f6970b62c26d65a4135f06
ARG REPO_URL_DRY=https://github.com/safedep/dry.git
ARG BASE_COMMIT_DRY=5c323129f964136fbd1e556faf06ac2225d85be9
ARG SOURCE_DATE_EPOCH=1788186317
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
apt-get install -y --no-install-recommends patch=2.7.6-7 unzip=6.0-28
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS

RUN <<'EOS'
set -euo pipefail
printf 'd5f7c1a29b3e45d8ab0c6e174f23b9ac\n' > /etc/machine-id
test -s /etc/machine-id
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
fetch "${REPO_URL_DRY}" "${BASE_COMMIT_DRY}" /workspace/dry dry
fetch "${REPO_URL_PMG}" "${BASE_COMMIT_PMG}" /workspace/pmg pmg
printf '{"repos":[{"name":"dry","url":"%s","commit":"%s","path":"/workspace/dry","editable":false},{"name":"pmg","url":"%s","commit":"%s","path":"/workspace/pmg","editable":true}]}\n' \
  "${REPO_URL_DRY}" "${BASE_COMMIT_DRY}" "${REPO_URL_PMG}" "${BASE_COMMIT_PMG}" > /opt/commit_manifest.json
EOS

WORKDIR /workspace/pmg

RUN <<'EOS'
set -euo pipefail
refs=$(grep -rIn -E 'safedep/pmg/pull/439|pmg#439' . || true)
if [ -n "$refs" ]; then
  echo "$refs" | cut -d: -f1 | sort -u | while read -r f; do sed -i -E '/^[[:space:]]*(\/\/|#|\*)/ s#(safedep/pmg/pull/439|pmg\#439)#[redacted]#g' "$f"; done
fi
left=$(grep -rIn -E 'safedep/pmg/pull/439|pmg#439' . || true)
test -z "$left"
answers=$(grep -rIl -E 'DedupRule|WithDedupRules|hostObservationDedupRule|hostObservationDedupWindow|cloudSyncOptions|pmg-host-observation' . || true)
test -z "$answers"
EOS

RUN go mod edit -replace github.com/safedep/dry=/workspace/dry \
 && grep -n 'github.com/safedep/dry => /workspace/dry' go.mod \
 && test "$(grep -c 'github.com/safedep/dry =>' go.mod)" = "1"

RUN <<'EOS'
set -euo pipefail
go mod download all
(cd scripts && go mod download all)
find "${GOMODCACHE}/cache/download" \( -name '*.zip' -o -name '*.lock' \) -delete
EOS

RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
test "$(go list -m -f '{{.Dir}}' github.com/safedep/dry)" = "/workspace/dry"
go build ./...
go test -count=1 -run '^$' ./...
mkdir -p /opt/pristine/workspace/pmg /opt/pristine/workspace/dry
tar -C /workspace/pmg -cf - . | tar -C /opt/pristine/workspace/pmg -xf -
tar -C /workspace/dry -cf - . | tar -C /opt/pristine/workspace/dry -xf -
rm -f "${GOCACHE}/trim.txt" "${GOCACHE}/testexpand"*
chmod -R a-w /workspace/dry /opt/pristine /opt/repo-meta /opt/commit_manifest.json
EOS

FROM golang:1.26.5-bookworm@sha256:53eeac89074db483fdf0ab3be1df32bf6e47562263d2d0d6baa7f26acb4957dd AS runtime
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG SOURCE_DATE_EPOCH=1788186317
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
apt-get install -y --no-install-recommends patch=2.7.6-7 unzip=6.0-28
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS
RUN <<'EOS'
set -euo pipefail
printf 'd5f7c1a29b3e45d8ab0c6e174f23b9ac\n' > /etc/machine-id
test -s /etc/machine-id
EOS

COPY --from=build --chown=1000:1000 /workspace/pmg /workspace/pmg
COPY --from=build /workspace/dry /workspace/dry
COPY --from=build /opt /opt
COPY --from=build --chown=1000:1000 /home/agent /home/agent
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOPROXY=off

ENV UV_TOOL_DIR=/opt/uv-tools \
    UV_TOOL_BIN_DIR=/usr/local/bin \
    UV_PYTHON_INSTALL_DIR=/opt/uv-python \
    UV_CACHE_DIR=/tmp/uv-cache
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
uv pip install --python /opt/grader-venv/bin/python pytest==9.1.1
uv tool install --exclude-newer 2026-10-15T00:00:00Z --python 3.14.6 --with litellm==1.102.0 'harbor-rewardkit==0.2.3'
chmod -R a+rX /opt/uv-tools /opt/uv-python /opt/grader-venv
/opt/grader-venv/bin/python -c 'import sys, pytest; assert sys.version_info[:3] == (3, 14, 6), sys.version; assert pytest.__version__ == "9.1.1", pytest.__version__'
rewardkit --help > /dev/null
rm -rf /tmp/uv-cache
EOS

LABEL org.opencontainers.image.title="envora-safedep-pmg-cloud-host-dedup-verifier" \
      org.opencontainers.image.source="https://github.com/safedep/pmg" \
      org.opencontainers.image.revision="c3769e0ad4e83826d2f6970b62c26d65a4135f06" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.url="https://www.ethara.ai"
WORKDIR /workspace/pmg
COPY . /tests
