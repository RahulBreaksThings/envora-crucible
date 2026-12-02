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

FROM build AS gates
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG BASE_COMMIT_MBSERVER=a196e033ec3996ca04c10701dfbfc3013d25b4b2
WORKDIR /workspace/evcc
RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
go vet ./util/cache
grep -n 'github.com/andig/mbserver v0.0.0-20230310211055-1d29cbb5820e$' go.mod
if grep -nE '(^replace|^)[[:space:]]*github\.com/andig/mbserver([[:space:]]+v[^[:space:]]+)?[[:space:]]*=>' go.mod; then echo "the base module must not replace the mbserver module" >&2; exit 1; fi
probe() {
  printf 'package modbus\n\nimport "github.com/andig/mbserver"\n\nvar (\n\t_ mbserver.RawRequestHandler = nil\n\t_ *mbserver.RawRequest     = nil\n)\n' > "$1"/server/modbus/zz_gate_probe.go
  (cd "$1" && go vet ./server/modbus) > /tmp/gate.out 2>&1
  local rc=$?
  rm -f "$1"/server/modbus/zz_gate_probe.go
  return $rc
}
if probe /workspace/evcc; then echo "the raw-request handler unexpectedly compiles at the base pin" >&2; exit 1; fi
grep -F 'undefined: mbserver.RawRequestHandler' /tmp/gate.out
diff -r server/modbus /opt/pristine/workspace/evcc/server/modbus
mkdir -p /tmp/pm
cp -a /workspace/evcc /tmp/pm/target
chown -R 1000:1000 /tmp/pm
setpriv --reuid=1000 --regid=1000 --clear-groups env HOME=/tmp/pm GOCACHE=/tmp/pm/gocache GOPROXY="file://${GOMODCACHE}/cache/download" bash -euo pipefail -c '
  cd /tmp/pm/target
  go get "github.com/andig/mbserver@${0:0:12}"
  grep -n "github.com/andig/mbserver v0.0.0-20261012132218-a196e033ec39$" go.mod
  go mod tidy
  sha256sum -c - <<SUMS
23c471b3dec006151f09eea35fdaa00df7425b940db1828d87b98b682f1d8588  go.mod
0315bb3c82c0fd4e77502e5c043e5fabc8882aa06efc1b2629ef517bbb36acd1  go.sum
SUMS
  go build ./server/... ./util/...
' "${BASE_COMMIT_MBSERVER}"
probe /tmp/pm/target
cd / && rm -rf /tmp/pm /tmp/gate.out
cd /workspace/evcc
if grep -nE 'SendRaw|HandleRaw|RawRequest' server/modbus/*.go util/modbus/*.go; then exit 1; fi
grep -n 'func (h \*handler) HandleHoldingRegisters(req \*mbserver.HoldingRegistersRequest)' server/modbus/handler.go
test -z "$(find /workspace -name 'zz_gate_probe.go')"
echo ok > /gates.ok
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
LABEL org.opencontainers.image.authors="https://www.ethara.ai"
WORKDIR /workspace/evcc

RUN apt-get update \
 && apt-get install -y --no-install-recommends curl bash nodejs npm procps ca-certificates git tmux build-essential \
 && rm -rf /var/lib/apt/lists/*
RUN curl -LsSf https://astral.sh/uv/0.13.6/install.sh -o /tmp/uv-install.sh \
 && sh /tmp/uv-install.sh \
 && rm -f /tmp/uv-install.sh
ENV PATH="/root/.local/bin:${PATH}"
RUN uv --version | grep -q "0.13.6" \
 || (echo "uv resolved to an unpinned version; expected 0.13.6" >&2 && exit 1)
RUN uv python install 3.12 \
 && uv venv /opt/openhands-sdk-venv --python 3.12 \
 && uv pip install --python /opt/openhands-sdk-venv/bin/python --no-cache-dir \
      "openhands-sdk==1.58.2" "openhands-tools==1.58.2" fastapi
RUN /opt/openhands-sdk-venv/bin/python -c "import openhands.sdk; print(openhands.sdk.__version__)"
RUN chmod -R a+rX /opt/openhands-sdk-venv /root/.local/share/uv /root/.local/bin || true
ENV UV_VENV_CLEAR=1
