# syntax=docker/dockerfile:1.12@sha256:93bfd3b68c109427185cd78b4779fc82b484b0b7618e36d0f104d4d801e66d25

FROM golang:1.27-bookworm@sha256:21ade014faf952365b9ecbd8dbdb87176fbacb82fac9fb132d9f2a7b8cc3f132 AS build
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG REPO_URL_EVCC=https://github.com/evcc-io/evcc.git
ARG BASE_COMMIT_EVCC=6ba94d3e378ab401a4322a054810d148f27ce6a9
ARG REPO_URL_MBSERVER=https://github.com/andig/mbserver.git
ARG BASE_COMMIT_MBSERVER=a196e033ec3996ca04c10701dfbfc3013d25b4b2
ARG SOURCE_DATE_EPOCH=1792231663
ARG APT_SNAPSHOT=20261001T000000Z
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOWORK=off \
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
fetch "${REPO_URL_EVCC}" "${BASE_COMMIT_EVCC}" /workspace/evcc evcc
fetch "${REPO_URL_MBSERVER}" "${BASE_COMMIT_MBSERVER}" /workspace/mbserver mbserver
printf '{"repos":[{"name":"mbserver","url":"%s","commit":"%s","path":"/workspace/mbserver","editable":false},{"name":"evcc","url":"%s","commit":"%s","path":"/workspace/evcc","editable":true}]}\n' \
  "${REPO_URL_MBSERVER}" "${BASE_COMMIT_MBSERVER}" "${REPO_URL_EVCC}" "${BASE_COMMIT_EVCC}" > /opt/commit_manifest.json
EOS

WORKDIR /workspace/evcc

RUN <<'EOS'
set -euo pipefail
refs=$(grep -rIn -E 'evcc/pull/34735|evcc#34735|\(#34735\)|#34735\b' . || [ $? -eq 1 ])
if [ -n "$refs" ]; then
  echo "$refs" | cut -d: -f1 | sort -u | while read -r f; do sed -i -E '/^[[:space:]]*(\/\/|#|\*)/ s#(evcc/pull/34735|evcc\#34735|\(\#34735\)|\#34735\b)#[redacted]#g' "$f"; done
fi
left=$(grep -rIn -E 'evcc/pull/34735|evcc#34735|\(#34735\)|#34735\b' . || [ $? -eq 1 ])
test -z "$left"
answers=$(grep -rIl -E 'SendRaw|HandleRaw|maxRawDataLength|ErrRawUnsupported|RawRequestHandler' . || [ $? -eq 1 ])
test -z "$answers"
sibling=$(grep -rIl -E 'evcc/pull/34735|SendRaw|maxRawDataLength|ErrRawUnsupported' /workspace/mbserver || [ $? -eq 1 ])
test -z "$sibling"
EOS

RUN <<'EOS'
set -euo pipefail
retry() {
  for attempt in 1 2 3 4 5; do
    if "$@"; then return 0; fi
    echo "dependency pass ${attempt} failed; retrying" >&2
    sleep 10
  done
  "$@"
}
pkg_patterns() {
  find . -mindepth 2 -name '*.go' -not -path './.*' | cut -d/ -f2 | sort -u | sed 's#^#./#; s#$#/...#'
}
warm() { go list -deps -test $(pkg_patterns) golang.org/x/crypto/x509roots/fallback > /dev/null; }
before=$(sha256sum go.mod go.sum)
retry warm
old=$(go list -m -f '{{.Version}}' github.com/andig/mbserver)
test "$old" = "v0.0.0-20230310211055-1d29cbb5820e"
mkdir -p /tmp/pm && cp -a . /tmp/pm/target
(
  set -euo pipefail
  cd /tmp/pm/target
  retry go get "github.com/andig/mbserver@${BASE_COMMIT_MBSERVER}"
  retry go mod tidy
  grep -n 'github.com/andig/mbserver v0.0.0-20261012132218-a196e033ec39$' go.mod
  sha256sum -c - <<'SUMS'
23c471b3dec006151f09eea35fdaa00df7425b940db1828d87b98b682f1d8588  go.mod
0315bb3c82c0fd4e77502e5c043e5fabc8882aa06efc1b2629ef517bbb36acd1  go.sum
SUMS
  comm -13 <(grep -v '/go.mod h1:' /workspace/evcc/go.sum | sort) <(grep -v '/go.mod h1:' go.sum | sort) \
    | awk '{print $1 "/@v/" $2 ".zip"}' | sed -E 's/([A-Z])/!\L\1/g; s#^#'"${GOMODCACHE}"'/cache/download/#' > /tmp/keep-zips.txt
  test -s /tmp/keep-zips.txt
  retry warm
)
rm -rf /tmp/pm
test "$(sha256sum go.mod go.sum)" = "$before"
dl="${GOMODCACHE}/cache/download/github.com/andig/mbserver/@v"
for v in "v0.0.0-20230310211055-1d29cbb5820e" "v0.0.0-20261012132218-a196e033ec39"; do test -f "$dl/$v.info" && test -f "$dl/$v.mod" && test -f "$dl/$v.zip"; done
printf '%s\n' "v0.0.0-20230310211055-1d29cbb5820e" "v0.0.0-20261012132218-a196e033ec39" > "$dl/list"
cp "$dl/v0.0.0-20261012132218-a196e033ec39.info" "$dl/${BASE_COMMIT_MBSERVER}.info"
cp "$dl/v0.0.0-20261012132218-a196e033ec39.info" "$dl/${BASE_COMMIT_MBSERVER:0:12}.info"
while IFS= read -r z; do test -f "$z"; done < /tmp/keep-zips.txt
find "${GOMODCACHE}/cache/download" -name '*.zip' -not -path '*/github.com/andig/mbserver/@v/*' > /tmp/all-zips.txt
grep -vxF -f /tmp/keep-zips.txt /tmp/all-zips.txt > /tmp/drop-zips.txt || [ $? -eq 1 ]
xargs -r rm -f < /tmp/drop-zips.txt
rm -f /tmp/all-zips.txt /tmp/drop-zips.txt
find "${GOMODCACHE}/cache/download" -name '*.lock' -not -path '*/github.com/andig/mbserver/@v/*' -delete
echo "kept $(wc -l < /tmp/keep-zips.txt) dependency zips for the move"
rm -f /tmp/keep-zips.txt
find "$dl" -name '*.lock' -delete
find "$dl" -maxdepth 1 -type f ! -name list ! -name 'v0.0.0-20230310211055-1d29cbb5820e.*' ! -name 'v0.0.0-20261012132218-a196e033ec39.*' ! -name "${BASE_COMMIT_MBSERVER}.info" ! -name "${BASE_COMMIT_MBSERVER:0:12}.info" -print -delete
EOS

RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
go build $(find . -mindepth 2 -name '*.go' -not -path './.*' | cut -d/ -f2 | sort -u | sed 's#^#./#; s#$#/...#')
go vet ./server/modbus ./util/modbus
go test -count=1 -run '^XXX_WARM_NO_MATCH$' ./server/modbus ./util/modbus > /dev/null
mkdir -p /tmp/pm && cp -a . /tmp/pm/target
(
  set -euo pipefail
  cd /tmp/pm/target
  export GOPROXY="file://${GOMODCACHE}/cache/download"
  go get "github.com/andig/mbserver@${BASE_COMMIT_MBSERVER:0:12}"
  go build ./server/... ./util/...
  go test -count=1 -run '^XXX_WARM_NO_MATCH$' ./server/modbus ./util/modbus > /dev/null
)
rm -rf /tmp/pm
mkdir -p /opt/pristine/workspace/evcc /opt/pristine/workspace/mbserver
tar -C /workspace/evcc -cf - . | tar -C /opt/pristine/workspace/evcc -xf -
tar -C /workspace/mbserver -cf - . | tar -C /opt/pristine/workspace/mbserver -xf -
rm -f "${GOCACHE}/trim.txt" "${GOCACHE}/testexpand"*
chmod -R a-w /workspace/mbserver /opt/pristine /opt/repo-meta /opt/commit_manifest.json
EOS

FROM golang:1.27-bookworm@sha256:21ade014faf952365b9ecbd8dbdb87176fbacb82fac9fb132d9f2a7b8cc3f132 AS runtime
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG SOURCE_DATE_EPOCH=1792231663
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

COPY --from=build --chown=1000:1000 /workspace/evcc /workspace/evcc
COPY --from=build /workspace/mbserver /workspace/mbserver
COPY --from=build /opt /opt
COPY --from=build --chown=1000:1000 /home/agent /home/agent
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOWORK=off \
    GOFLAGS=-mod=mod \
    GOPROXY=file:///opt/gomodcache/cache/download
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
uv python install --no-bin 3.14.6
uv venv --python 3.14.6 /opt/grader-venv
uv pip install --python /opt/grader-venv/bin/python --exclude-newer 2026-10-15T00:00:00Z pytest==9.1.1
uv tool install --exclude-newer 2026-10-15T00:00:00Z --python 3.14.6 --with litellm==1.102.0 'harbor-rewardkit==0.2.3'
chmod -R a+rX /opt/uv-tools /opt/uv-python /opt/grader-venv
rm -rf /tmp/uv-cache
EOS
RUN <<'EOS'
set -euo pipefail
/opt/grader-venv/bin/python -c 'import sys; assert sys.version_info >= (3,14), sys.version; print(sys.version)'
/opt/grader-venv/bin/python -c 'import pytest, sys; print("pytest", pytest.__version__, "on", sys.version.split()[0])'
/opt/grader-venv/bin/python -c 'import tomllib; print("tomllib ok")'
rewardkit --help > /dev/null
if /opt/grader-venv/bin/python -c 'import anthropic' 2>/dev/null; then echo "anthropic SDK must not be importable by the grader" >&2; exit 1; fi
EOS

LABEL org.opencontainers.image.authors="https://www.ethara.ai"
WORKDIR /workspace/evcc
COPY . /tests
