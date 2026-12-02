# syntax=docker/dockerfile:1.12@sha256:93bfd3b68c109427185cd78b4779fc82b484b0b7618e36d0f104d4d801e66d25

FROM golang:1.26.1-bookworm@sha256:ab3d6955bbc813a0f3fdf220c1d817dd89c0b3f283777db8ece4a32fe7858edd AS build
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG REPO_URL_TARGET=https://github.com/MaineK00n/vuls2.git
ARG BASE_COMMIT_TARGET=aa9e76f6361160277e57cbadb0aaea1cffdcb657
ARG REPO_URL_SPEC=https://github.com/MaineK00n/vuls-data-update.git
ARG BASE_COMMIT_SPEC=36c62680c94a5bd8f70146f58b6bf4649b063ce1
ARG SPEC_NEW_PIN=v0.0.0-20260401073927-36c62680c94a
ARG SOURCE_DATE_EPOCH=1775197187
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOFLAGS=-mod=readonly \
    GOEXPERIMENT=jsonv2
RUN case "${TARGETARCH}" in amd64|arm64) echo "target arch ${TARGETARCH}" ;; *) echo "unsupported TARGETARCH=${TARGETARCH}" >&2; exit 1 ;; esac
RUN <<'EOS'
set -euo pipefail
rm -f /etc/apt/sources.list.d/debian.sources /etc/apt/sources.list
{
  echo "deb http://deb.debian.org/debian bookworm main"
  echo "deb http://deb.debian.org/debian bookworm-updates main"
  echo "deb http://deb.debian.org/debian-security bookworm-security main"
} > /etc/apt/sources.list.d/debian.list
for i in 1 2 3 4 5; do apt-get -o Acquire::Retries=3 update && break; [ "$i" = 5 ] && exit 1; sleep 15; done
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
fetch "${REPO_URL_TARGET}" "${BASE_COMMIT_TARGET}" /workspace/vuls2 vuls2
fetch "${REPO_URL_SPEC}" "${BASE_COMMIT_SPEC}" /workspace/vuls-data-update vuls-data-update
printf '{"repos":[{"name":"vuls-data-update","url":"%s","commit":"%s","path":"/workspace/vuls-data-update","editable":false},{"name":"vuls2","url":"%s","commit":"%s","path":"/workspace/vuls2","editable":true}]}\n' \
  "${REPO_URL_SPEC}" "${BASE_COMMIT_SPEC}" "${REPO_URL_TARGET}" "${BASE_COMMIT_TARGET}" > /opt/commit_manifest.json
EOS

WORKDIR /workspace/vuls2

RUN <<'EOS'
set -euo pipefail
pr='vuls2/pull/343|vuls2#343'
for tree in /workspace/vuls2 /workspace/vuls-data-update; do
  if grep -rIq -E "$pr" "$tree"; then
    grep -rIl -E "$pr" "$tree" | while read -r f; do sed -i -E '/^[[:space:]]*(\/\/|#|\*)/ s#(vuls2/pull/343|vuls2\#343)#[redacted]#g' "$f"; done
  fi
  if grep -rIn -E "$pr" "$tree"; then echo "PR reference left in $tree" >&2; exit 1; fi
done
test ! -e /workspace/vuls2/pkg/detect/ospkg/microsoft
if grep -rIl --include='*.go' -E 'microsoft_kb|MicrosoftKB|CriterionTypeKB|kbcriterion|v0.0.0-20260401073927-36c62680c94a' /workspace/vuls2; then
  echo "answer string present in the base tree" >&2; exit 1
fi
EOS

RUN <<'EOS'
set -euo pipefail
grep -n '^	github.com/MaineK00n/vuls-data-update v0.0.0-20260303093643-b8a08531c5a9$' go.mod
test -z "$(grep -n '=> /workspace/vuls-data-update' go.mod)"
grep -n '^module github.com/MaineK00n/vuls-data-update$' /workspace/vuls-data-update/go.mod
grep -n '^package kbcriterion$' /workspace/vuls-data-update/pkg/extract/types/data/detection/condition/criteria/criterion/kbcriterion/kbcriterion.go
grep -n '^package microsoftkb$' /workspace/vuls-data-update/pkg/extract/types/microsoftkb/microsoftkb.go
grep -n 'CriterionTypeKB' /workspace/vuls-data-update/pkg/extract/types/data/detection/condition/criteria/criterion/criterion.go
EOS

RUN <<'EOS'
set -euo pipefail
try() { for i in 1 2 3 4 5 6; do "$@" && return 0; echo "retry $i: $*" >&2; sleep 20; done; return 1; }
cp go.sum /tmp/go.sum.committed && try go mod download all && cp /tmp/go.sum.committed go.sum && echo "go.sum lines: $(wc -l < go.sum)"
rm -rf /tmp/pinmove && cp -a /workspace/vuls2 /tmp/pinmove
(cd /tmp/pinmove && try env GOFLAGS=-mod=mod go get "github.com/MaineK00n/vuls-data-update@${SPEC_NEW_PIN}" && try env GOFLAGS=-mod=mod go mod tidy && try env GOFLAGS=-mod=mod go mod download all)
rm -rf /tmp/pinmove
test -n "$(find "${GOMODCACHE}/cache/download/github.com/!maine!k00n/vuls-data-update/@v" -name "${SPEC_NEW_PIN}.zip")"
test -d "${GOMODCACHE}/github.com/!maine!k00n/vuls-data-update@${SPEC_NEW_PIN}"
awk '$2 !~ /\/go\.mod$/ {print $1 "@" $2}' go.sum | sed 's/[A-Z]/!\L&/g' | sort -u > /tmp/known.txt
while IFS= read -r mv; do
  mod=${mv%@*}; ver=${mv#*@}; z="${GOMODCACHE}/cache/download/${mod}/@v/${ver}.zip"
  if [ -f "$z" ] && [ -d "${GOMODCACHE}/${mod}@${ver}" ]; then rm -f "$z" "${z%.zip}.lock"; fi
done < /tmp/known.txt
rm -f /tmp/known.txt
echo "module cache: $(du -sh "${GOMODCACHE}" | cut -f1)"
EOS

RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
go test -p 2 -count=1 -run '^$' ./pkg/...
rm -rf /tmp/pinmove && cp -a /workspace/vuls2 /tmp/pinmove
(cd /tmp/pinmove && GOFLAGS=-mod=mod go get "github.com/MaineK00n/vuls-data-update@${SPEC_NEW_PIN}" && GOFLAGS=-mod=mod go mod tidy && grep -n "github.com/MaineK00n/vuls-data-update ${SPEC_NEW_PIN}" go.mod && go build -p 2 github.com/MaineK00n/vuls-data-update/pkg/extract/types/data/detection/condition/criteria/criterion/kbcriterion github.com/MaineK00n/vuls-data-update/pkg/extract/types/microsoftkb ./pkg/...)
rm -rf /tmp/pinmove
mkdir -p /opt/pristine/workspace/vuls2 /opt/pristine/workspace/vuls-data-update
tar -C /workspace/vuls2 -cf - . | tar -C /opt/pristine/workspace/vuls2 -xf -
tar -C /workspace/vuls-data-update -cf - . | tar -C /opt/pristine/workspace/vuls-data-update -xf -
rm -f "${GOCACHE}/trim.txt" "${GOCACHE}/testexpand"*
chmod -R a-w /workspace/vuls-data-update /opt/pristine /opt/repo-meta /opt/commit_manifest.json
EOS

FROM golang:1.26.1-bookworm@sha256:ab3d6955bbc813a0f3fdf220c1d817dd89c0b3f283777db8ece4a32fe7858edd AS runtime
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG SOURCE_DATE_EPOCH=1775197187
RUN case "${TARGETARCH}" in amd64|arm64) echo "target arch ${TARGETARCH}" ;; *) echo "unsupported TARGETARCH=${TARGETARCH}" >&2; exit 1 ;; esac
RUN <<'EOS'
set -euo pipefail
rm -f /etc/apt/sources.list.d/debian.sources /etc/apt/sources.list
{
  echo "deb http://deb.debian.org/debian bookworm main"
  echo "deb http://deb.debian.org/debian bookworm-updates main"
  echo "deb http://deb.debian.org/debian-security bookworm-security main"
} > /etc/apt/sources.list.d/debian.list
for i in 1 2 3 4 5; do apt-get -o Acquire::Retries=3 update && break; [ "$i" = 5 ] && exit 1; sleep 15; done
apt-get install -y --no-install-recommends patch=2.7.6-7
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS

COPY --from=build --chown=1000:1000 /workspace/vuls2 /workspace/vuls2
COPY --from=build /workspace/vuls-data-update /workspace/vuls-data-update
COPY --from=build /opt /opt
COPY --from=build --chown=1000:1000 /home/agent /home/agent
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOPROXY=off \
    GOFLAGS=-mod=readonly \
    GOEXPERIMENT=jsonv2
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

LABEL org.opencontainers.image.title="envora-vuls2-microsoft-kb-verifier" \
      org.opencontainers.image.description="MaineK00n/vuls2 at aa9e76f63611 next to MaineK00n/vuls-data-update at 36c62680c94a (read-only), with the grader" \
      org.opencontainers.image.source="https://github.com/MaineK00n/vuls2" \
      org.opencontainers.image.revision="aa9e76f6361160277e57cbadb0aaea1cffdcb657" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.authors="https://www.ethara.ai"
WORKDIR /workspace/vuls2
COPY . /tests
