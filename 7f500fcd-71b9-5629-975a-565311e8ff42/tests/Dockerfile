# syntax=docker/dockerfile:1.12@sha256:93bfd3b68c109427185cd78b4779fc82b484b0b7618e36d0f104d4d801e66d25

FROM golang:1.27-bookworm@sha256:21ade014faf952365b9ecbd8dbdb87176fbacb82fac9fb132d9f2a7b8cc3f132 AS build
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG REPO_URL_DOCTL=https://github.com/digitalocean/doctl.git
ARG BASE_COMMIT_DOCTL=048b0c571dc51905f88b3ae3122172bfdbf66b71
ARG REPO_URL_GODO=https://github.com/digitalocean/godo.git
ARG BASE_COMMIT_GODO=187a35d4a8036a4f097af30d3addca6311b8a406
ARG SOURCE_DATE_EPOCH=1790841600
ARG APT_SNAPSHOT=20261001T000000Z
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOFLAGS=-mod=mod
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
fetch "${REPO_URL_DOCTL}" "${BASE_COMMIT_DOCTL}" /workspace/doctl doctl
fetch "${REPO_URL_GODO}" "${BASE_COMMIT_GODO}" /workspace/godo godo
printf '{"repos":[{"name":"godo","url":"%s","commit":"%s","path":"/workspace/godo","editable":false},{"name":"doctl","url":"%s","commit":"%s","path":"/workspace/doctl","editable":true}]}\n' \
  "${REPO_URL_GODO}" "${BASE_COMMIT_GODO}" "${REPO_URL_DOCTL}" "${BASE_COMMIT_DOCTL}" > /opt/commit_manifest.json
EOS

WORKDIR /workspace/doctl

RUN <<'EOS'
set -euo pipefail
refs=$(grep -rIn -E 'doctl/pull/1995|doctl#1995|godo/pull/1129|godo#1129' . || true)
if [ -n "$refs" ]; then
  echo "$refs" | cut -d: -f1 | sort -u | while read -r f; do sed -i -E '/^[[:space:]]*(\/\/|#|\*)/ s#(doctl/pull/1995|doctl\#1995|godo/pull/1129|godo\#1129)#[redacted]#g' "$f"; done
fi
left=$(grep -rIn -E 'doctl/pull/1995|doctl#1995|godo/pull/1129|godo#1129' . || true)
test -z "$left"
answers=$(grep -rIl -E 'RunAgentTriggersCancelExecution|agentsTriggersCancelExecutionHelpMD|cancel-execution' . || true)
test -z "$answers"
EOS

RUN <<'EOS'
set -euo pipefail
rm -rf vendor
go mod edit -replace github.com/digitalocean/godo=/workspace/godo
grep -n 'github.com/digitalocean/godo => /workspace/godo' go.mod
test ! -d vendor
EOS

RUN <<'EOS'
set -euo pipefail
go mod download
GOFLAGS= GOBIN=/opt/gobin go install go.uber.org/mock/mockgen@v0.6.0
/opt/gobin/mockgen --version
find "${GOMODCACHE}/cache/download" \( -name '*.zip' -o -name '*.lock' \) -delete
EOS

RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
go test -count=1 -run '^$' ./commands ./do
go build ./commands/... ./do/...
probe=do/zz_sibling_probe.go
printf 'package do\n\nimport "github.com/digitalocean/godo"\n\nvar _ = godo.HostedAgentTriggerCancelExecutionOptions{}\n' > "$probe"
go build ./do
rm -f "$probe"
test -z "$(find /workspace -name 'zz_sibling_probe.go')"
mkdir -p /opt/pristine/workspace/doctl /opt/pristine/workspace/godo
tar -C /workspace/doctl -cf - . | tar -C /opt/pristine/workspace/doctl -xf -
tar -C /workspace/godo -cf - . | tar -C /opt/pristine/workspace/godo -xf -
rm -f "${GOCACHE}/trim.txt" "${GOCACHE}/testexpand"*
chmod -R a-w /workspace/godo /opt/pristine /opt/repo-meta /opt/commit_manifest.json
EOS

FROM golang:1.27-bookworm@sha256:21ade014faf952365b9ecbd8dbdb87176fbacb82fac9fb132d9f2a7b8cc3f132 AS runtime
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG SOURCE_DATE_EPOCH=1790841600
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

COPY --from=build /workspace/doctl /workspace/doctl
COPY --from=build /workspace/godo /workspace/godo
COPY --from=build /opt /opt
COPY --from=build /home/agent /home/agent
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOPROXY=off \
    GOFLAGS=-mod=mod \
    PATH=/opt/gobin:/usr/local/go/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin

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
/opt/grader-venv/bin/python -m ensurepip --upgrade
/opt/grader-venv/bin/python -m pip install --no-cache-dir pytest==9.1.1
/opt/grader-venv/bin/python -V
/opt/grader-venv/bin/python -m pytest --version
uv tool install --exclude-newer 2026-10-15T00:00:00Z --python 3.14.6 --with litellm==1.102.0 'harbor-rewardkit==0.2.3'
chmod -R a+rX /opt/uv-tools /opt/uv-python /opt/grader-venv
rewardkit --help > /dev/null
rm -rf /tmp/uv-cache
EOS

LABEL org.opencontainers.image.title="envora-doctl-trigger-cancel-execution-verifier" \
      org.opencontainers.image.source="https://github.com/digitalocean/doctl" \
      org.opencontainers.image.revision="048b0c571dc51905f88b3ae3122172bfdbf66b71" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.url="https://www.ethara.ai"
WORKDIR /workspace/doctl
COPY . /tests
