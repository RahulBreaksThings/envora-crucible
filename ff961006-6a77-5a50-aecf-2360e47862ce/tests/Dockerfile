# syntax=docker/dockerfile:1.12@sha256:93bfd3b68c109427185cd78b4779fc82b484b0b7618e36d0f104d4d801e66d25

FROM golang:1.26.10-bookworm@sha256:632dff7351799a5a9954a48dc06670ade72ee44e8c351cdc0e5a57af2fea21af AS build
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG REPO_URL_TRPC_AGENT_GO=https://github.com/trpc-group/trpc-agent-go.git
ARG BASE_COMMIT_TRPC_AGENT_GO=45f287cf7eaf3542db00ff4ba0087ca7d3df45b5
ARG REPO_URL_TRPC_A2A_GO=https://github.com/trpc-group/trpc-a2a-go.git
ARG BASE_COMMIT_TRPC_A2A_GO=aed2c1f02f9cb43e8d7eb9bd62f51585fbd2030a
ARG SIBLING_PSEUDO_VERSION=v2.0.0-alpha.3.0.20260813112030-aed2c1f02f9c
ARG SOURCE_DATE_EPOCH=1787571195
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
fetch "${REPO_URL_TRPC_AGENT_GO}" "${BASE_COMMIT_TRPC_AGENT_GO}" /workspace/trpc-agent-go trpc-agent-go
fetch "${REPO_URL_TRPC_A2A_GO}" "${BASE_COMMIT_TRPC_A2A_GO}" /workspace/trpc-a2a-go trpc-a2a-go
printf '{"repos":[{"name":"trpc-a2a-go","url":"%s","commit":"%s","path":"/workspace/trpc-a2a-go","editable":false},{"name":"trpc-agent-go","url":"%s","commit":"%s","path":"/workspace/trpc-agent-go","editable":true}]}\n' \
  "${REPO_URL_TRPC_A2A_GO}" "${BASE_COMMIT_TRPC_A2A_GO}" "${REPO_URL_TRPC_AGENT_GO}" "${BASE_COMMIT_TRPC_AGENT_GO}" > /opt/commit_manifest.json
EOS

WORKDIR /workspace/trpc-agent-go

RUN <<'EOS'
set -euo pipefail
refs=$(grep -rIn -E 'trpc-agent-go/pull/2472|trpc-agent-go#2472' /workspace/trpc-agent-go /workspace/trpc-a2a-go || true)
if [ -n "$refs" ]; then
  echo "$refs" | cut -d: -f1 | sort -u | while read -r f; do sed -i -E '/^[[:space:]]*(\/\/|#|\*)/ s#(trpc-agent-go/pull/2472|trpc-agent-go\#2472)#[redacted]#g' "$f"; done
fi
left=$(grep -rIn -E 'trpc-agent-go/pull/2472|trpc-agent-go#2472' /workspace/trpc-agent-go /workspace/trpc-a2a-go || true)
test -z "$left"
answers=$(grep -rIl -E 'normalizeJSONRPCEndpoint|isCompatibleProtocolVersion|firstSupportedInterface|firstCompatibleVersionInterface|resolveClientConfig|signed agent card requires normalization|no interface compatible with A2A protocol' /workspace/trpc-agent-go /workspace/trpc-a2a-go || true)
test -z "$answers"
EOS

RUN <<'EOS'
set -euo pipefail
for mod in . test examples; do
  (
    cd "$mod"
    go mod edit -require="trpc.group/trpc-go/trpc-a2a-go/v2@${SIBLING_PSEUDO_VERSION}" \
      -replace=trpc.group/trpc-go/trpc-a2a-go/v2=/workspace/trpc-a2a-go
    if [ "$mod" = examples ]; then
      GOFLAGS=-mod=mod go build ./a2aagent/v1/...
    else
      GOFLAGS=-mod=mod go mod tidy
    fi
    grep -n 'trpc.group/trpc-go/trpc-a2a-go/v2 => /workspace/trpc-a2a-go' go.mod
  )
done
EOS

RUN <<'EOS'
set -euo pipefail
go mod download all
(cd test && go mod download all)
(cd examples && go list -deps -test ./a2aagent/v1/... > /dev/null)
find "${GOMODCACHE}/cache/download" \( -name '*.zip' -o -name '*.lock' \) -delete
EOS

RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
go build ./...
go test -count=1 -run '^$' ./agent/a2aagent/v1 ./server/a2a/v1
(cd test && go test -count=1 -run '^$' .)
(cd examples && go build ./a2aagent/v1/...)
mkdir -p /opt/pristine/workspace/trpc-agent-go /opt/pristine/workspace/trpc-a2a-go
tar -C /workspace/trpc-agent-go -cf - . | tar -C /opt/pristine/workspace/trpc-agent-go -xf -
tar -C /workspace/trpc-a2a-go -cf - . | tar -C /opt/pristine/workspace/trpc-a2a-go -xf -
rm -f "${GOCACHE}/trim.txt" "${GOCACHE}/testexpand"*
chmod -R a-w /workspace/trpc-a2a-go /opt/pristine /opt/repo-meta /opt/commit_manifest.json
EOS

FROM golang:1.26.10-bookworm@sha256:632dff7351799a5a9954a48dc06670ade72ee44e8c351cdc0e5a57af2fea21af AS runtime
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG SOURCE_DATE_EPOCH=1787571195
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

COPY --from=build --chown=1000:1000 /workspace/trpc-agent-go /workspace/trpc-agent-go
COPY --from=build /workspace/trpc-a2a-go /workspace/trpc-a2a-go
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
    UV_CACHE_DIR=/tmp/uv-cache \
    LITELLM_LOCAL_MODEL_COST_MAP=True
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
/opt/grader-venv/bin/python -c 'import sys, pytest; assert sys.version_info[:3] == (3, 14, 6), sys.version; print(sys.version, pytest.__version__)'
uv tool install --exclude-newer 2026-10-15T00:00:00Z --python 3.14.6 --with litellm==1.102.0 'harbor-rewardkit==0.2.3'
chmod -R a+rX /opt/uv-tools /opt/uv-python /opt/grader-venv
rewardkit --help > /dev/null
rm -rf /tmp/uv-cache
EOS

LABEL org.opencontainers.image.title="envora-a2a-v1-interface-alignment-verifier" \
      org.opencontainers.image.source="https://github.com/trpc-group/trpc-agent-go" \
      org.opencontainers.image.revision="45f287cf7eaf3542db00ff4ba0087ca7d3df45b5" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.authors="https://www.ethara.ai"
WORKDIR /workspace/trpc-agent-go
COPY . /tests
