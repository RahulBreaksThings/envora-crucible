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

FROM build AS gates
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
WORKDIR /workspace/pmg
RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
go build ./...
link=internal/audit/zz_gentest_gate_link_test.go
printf 'package audit\n\nimport (\n\t"testing"\n\n\t"github.com/safedep/dry/cloud/endpointsync"\n)\n\nfunc TestZZGateLink(t *testing.T) {\n\t_ = endpointsync.DedupRule{}\n\t_ = endpointsync.WithDedupRules\n}\n' > "$link"
go vet ./internal/audit/
rm -f "$link"
gate=internal/audit/zz_gentest_gate_missing_test.go
printf 'package audit\n\nimport "testing"\n\nfunc TestZZGateMissing(t *testing.T) {\n\t_ = cloudSyncOptions("")\n}\n' > "$gate"
if out=$(go vet ./internal/audit/ 2>&1); then echo "gate unexpectedly compiled" >&2; rm -f "$gate"; exit 1; fi
rm -f "$gate"
echo "$out" | grep -F 'undefined: cloudSyncOptions'
test -z "$(find /workspace -name 'zz_gentest_gate_*_test.go')"
echo ok > /gates.ok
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
LABEL org.opencontainers.image.title="envora-safedep-pmg-cloud-host-dedup-agent" \
      org.opencontainers.image.description="safedep/pmg at c3769e0ad4e8 linked to safedep/dry at 5c323129f964 (read-only)" \
      org.opencontainers.image.source="https://github.com/safedep/pmg" \
      org.opencontainers.image.revision="c3769e0ad4e83826d2f6970b62c26d65a4135f06" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.url="https://www.ethara.ai"
WORKDIR /workspace/pmg
