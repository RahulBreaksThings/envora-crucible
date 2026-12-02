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

FROM build AS gates
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
WORKDIR /workspace/doctl
RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
go build ./commands/... ./do/...
gate=do/zz_gentest_gate.go
printf 'package do\n\nvar _ = func(s HostedAgentTriggersService) { _, _ = s.Cancel("t", "e", false) }\n' > "$gate"
if out=$(go vet ./do 2>&1); then echo "gate unexpectedly compiled" >&2; rm -f "$gate"; exit 1; fi
rm -f "$gate"
echo "$out" | grep -F 'Cancel'
test -z "$(find /workspace -name 'zz_gentest_gate.go')"
echo ok > /gates.ok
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

COPY --from=build --chown=1000:1000 /workspace/doctl /workspace/doctl
COPY --from=build /workspace/godo /workspace/godo
COPY --from=build /opt /opt
COPY --from=build --chown=1000:1000 /home/agent /home/agent
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOPROXY=off \
    GOFLAGS=-mod=mod \
    PATH=/opt/gobin:/usr/local/go/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
RUN <<'EOS'
set -euo pipefail
groupadd -g 1000 agent
useradd -u 1000 -g 1000 -d /home/agent -s /bin/bash -M agent
chmod 0711 /root
find / -xdev -perm /6000 -type f -exec chmod ug-s {} +
test -z "$(find / -xdev -perm /6000 -type f 2>/dev/null)"
rm -f /var/log/lastlog /var/log/faillog
EOS

COPY --from=gates /gates.ok /opt/gates.ok
ENV LLM_MAX_OUTPUT_TOKENS=32000

RUN apt-get update \
 && apt-get install -y --no-install-recommends \
    git=1:2.39.5-0+deb12u3 tmux=3.3a-3 build-essential=12.9 \
 && rm -rf /var/lib/apt/lists/*

RUN set -eu; \
    case "$(uname -m)" in \
      x86_64)  UV_TRIPLE=x86_64-unknown-linux-musl ;; \
      aarch64) UV_TRIPLE=aarch64-unknown-linux-musl ;; \
      *) echo "unsupported arch: $(uname -m)" >&2; exit 1 ;; \
    esac; \
    curl -LsSf "https://github.com/astral-sh/uv/releases/download/0.13.6/uv-${UV_TRIPLE}.tar.gz" -o /tmp/uv.tar.gz; \
    tar -xzf /tmp/uv.tar.gz -C /tmp; \
    mkdir -p /root/.local/bin; \
    mv "/tmp/uv-${UV_TRIPLE}/uv" "/tmp/uv-${UV_TRIPLE}/uvx" /root/.local/bin/; \
    rm -rf /tmp/uv.tar.gz "/tmp/uv-${UV_TRIPLE}"

ENV PATH="/root/.local/bin:${PATH}"

RUN uv --version | grep -q "0.13.6" \
 || (echo "uv resolved to an unpinned version; expected 0.13.6" >&2 && exit 1)

RUN uv python install 3.12 \
 && uv venv /opt/openhands-sdk-venv --python 3.12 \
 && uv pip install --python /opt/openhands-sdk-venv/bin/python --no-cache-dir \
      "openhands-sdk==1.58.2" "openhands-tools==1.58.2" fastapi

RUN /opt/openhands-sdk-venv/bin/python -c "import openhands.sdk; print(openhands.sdk.__version__)"

RUN chmod -R a+rX /opt/openhands-sdk-venv /root/.local/share/uv /root/.local/bin || true
LABEL org.opencontainers.image.title="envora-doctl-trigger-cancel-execution-agent" \
      org.opencontainers.image.description="digitalocean/doctl at 048b0c571dc5 linked to digitalocean/godo at 187a35d4a803 (read-only)" \
      org.opencontainers.image.source="https://github.com/digitalocean/doctl" \
      org.opencontainers.image.revision="048b0c571dc51905f88b3ae3122172bfdbf66b71" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.url="https://www.ethara.ai"
WORKDIR /workspace/doctl
