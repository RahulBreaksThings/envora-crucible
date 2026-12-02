# syntax=docker/dockerfile:1.12@sha256:93bfd3b68c109427185cd78b4779fc82b484b0b7618e36d0f104d4d801e66d25

FROM golang:1.26.10-bookworm@sha256:23ce71337b726608afb1bc00986e630a05034a87a87ea1fc2cd1ae5cf33387eb AS build
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG REPO_URL_DOLTGRESQL=https://github.com/dolthub/doltgresql.git
ARG BASE_COMMIT_DOLTGRESQL=7886f0f87010c73da7115fcf9dc275ca25ff1cf7
ARG REPO_URL_GO_MYSQL_SERVER=https://github.com/dolthub/go-mysql-server.git
ARG BASE_COMMIT_GO_MYSQL_SERVER=b405ea03e3b0e4c6896dd96ad0a5f8f36d29e44e
ARG SOURCE_DATE_EPOCH=1784136002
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
for i in 1 2 3 4 5; do apt-get -o Acquire::Check-Valid-Until=false -o Acquire::Retries=3 update && break; [ "$i" = 5 ] && exit 1; sleep 15; done
apt-get install -y --no-install-recommends patch=2.7.6-7 unzip=6.0-28 libicu-dev=72.1-3+deb12u1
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
fetch "${REPO_URL_DOLTGRESQL}" "${BASE_COMMIT_DOLTGRESQL}" /workspace/doltgresql doltgresql
fetch "${REPO_URL_GO_MYSQL_SERVER}" "${BASE_COMMIT_GO_MYSQL_SERVER}" /workspace/go-mysql-server go-mysql-server
printf '{"repos":[{"name":"go-mysql-server","url":"%s","commit":"%s","path":"/workspace/go-mysql-server","editable":false},{"name":"doltgresql","url":"%s","commit":"%s","path":"/workspace/doltgresql","editable":true}]}\n' \
  "${REPO_URL_GO_MYSQL_SERVER}" "${BASE_COMMIT_GO_MYSQL_SERVER}" "${REPO_URL_DOLTGRESQL}" "${BASE_COMMIT_DOLTGRESQL}" > /opt/commit_manifest.json
EOS

WORKDIR /workspace/doltgresql

RUN <<'EOS'
set -euo pipefail
for tree in /workspace/doltgresql /workspace/go-mysql-server; do
  refs=$(grep -rIn -E 'dolthub/doltgresql/pull/2913|doltgresql#2913' "$tree" || true)
  if [ -n "$refs" ]; then
    echo "$refs" | cut -d: -f1 | sort -u | while read -r f; do sed -i -E '/^[[:space:]]*(\/\/|#|\*)/ s#(dolthub/doltgresql/pull/2913|doltgresql\#2913)#[redacted]#g' "$f"; done
  fi
  left=$(grep -rIn -E 'dolthub/doltgresql/pull/2913|doltgresql#2913' "$tree" || true)
  test -z "$left"
done
answers=$(grep -rIl -E 'CompiledWindowFunction|NewWindowFunctionFn|rankWindowFunction|rowNumberWindowFunction|intAvgWindowFunction|intSumWindowFunction|initNumericAggs|initAvgAggs|initRanking|postgresOnlyAggregateFuncNames' /workspace/doltgresql || true)
test -z "$answers"
EOS

RUN <<'EOS'
set -euo pipefail
go mod edit -require=github.com/dolthub/dolt/go@v0.40.5-0.20260714195410-8afd506a45ea \
  -require=github.com/dolthub/go-mysql-server@v0.20.1-0.20260715000734-b405ea03e3b0
awk '
  { print }
  $0 == "github.com/dolthub/dolt/go v0.40.5-0.20260710173237-7bdcf6ee8148/go.mod h1:CC2jq2JeK/HcZbghCusll5As0a7vpsLWPP1Ui/2gTxE=" {
    print "github.com/dolthub/dolt/go v0.40.5-0.20260714195410-8afd506a45ea h1:33mIUrpBBTddN/cSsyPT88yCqg1zmCPcEQdkPoUYv5U="
    print "github.com/dolthub/dolt/go v0.40.5-0.20260714195410-8afd506a45ea/go.mod h1:DXkKITEIpR85Ta86AyjAXYeTULr/tRylidxxy95eraI="
  }
  $0 == "github.com/dolthub/go-mysql-server v0.20.1-0.20260709233935-b8ef331dca43/go.mod h1:mj5/QX3V8i92REbA1w6CzyknJAFdKtdE7l931405C/E=" {
    print "github.com/dolthub/go-mysql-server v0.20.1-0.20260715000734-b405ea03e3b0 h1:BE4i2S69GNUPqAydsqb/6Un0o4huBB0y8SGnTTkza90="
    print "github.com/dolthub/go-mysql-server v0.20.1-0.20260715000734-b405ea03e3b0/go.mod h1:AnD2jKQZCf09sM2JhV/cTEtsoEhPNg6pVWjRCBox4Zw="
  }' go.sum > /tmp/go.sum.new
mv /tmp/go.sum.new go.sum
echo "26adfee929fdb2fcbbce321c6828b8e98da05558fa56edfaf5c3de6ee842a273  go.mod" | sha256sum -c -
echo "62d00b31f85b964681ff730f758851ca56371dffc2fdd0c7858c814176866671  go.sum" | sha256sum -c -
cp go.mod /tmp/go.mod.orig; cp go.sum /tmp/go.sum.orig
go mod edit -replace github.com/dolthub/go-mysql-server=/workspace/go-mysql-server
grep -n 'github.com/dolthub/go-mysql-server => /workspace/go-mysql-server' go.mod
GOFLAGS=-mod=mod go list -deps -test ./... > /dev/null
changed=$(diff /tmp/go.mod.orig go.mod | grep -E '^[<>]' | grep -v -E 'replace github.com/dolthub/go-mysql-server => /workspace/go-mysql-server|^> $' || true)
test -z "$changed"
cmp /tmp/go.sum.orig go.sum
rm -f /tmp/go.mod.orig /tmp/go.sum.orig
go list -deps -test ./... > /dev/null
bash postgres/parser/build.sh
find "${GOMODCACHE}/cache/download" \( -name '*.zip' -o -name '*.lock' \) -delete
EOS

RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
bash postgres/parser/build.sh
test -s postgres/parser/parser/sql.go
test -s postgres/parser/lex/keywords.go
go build ./...
go test -count=1 -run '^$' ./testing/go ./testing/go/enginetest ./server/functions/... ./server/analyzer
mkdir -p /opt/pristine/workspace/doltgresql /opt/pristine/workspace/go-mysql-server
tar -C /workspace/doltgresql -cf - . | tar -C /opt/pristine/workspace/doltgresql -xf -
tar -C /workspace/go-mysql-server -cf - . | tar -C /opt/pristine/workspace/go-mysql-server -xf -
rm -f "${GOCACHE}/trim.txt" "${GOCACHE}/testexpand"*
chmod -R a-w /workspace/go-mysql-server /opt/pristine /opt/repo-meta /opt/commit_manifest.json
EOS

FROM build AS gates
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
WORKDIR /workspace/doltgresql
RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
go build ./server/... ./testing/go
go test -count=1 -run '^$' ./testing/go/enginetest > /dev/null
probe=server/analyzer/zz_gentest_gate_test.go
printf 'package analyzer\n\nimport "github.com/dolthub/go-mysql-server/sql/planbuilder"\n\nvar _ = planbuilder.IsWindowFunc\nvar _ = planbuilder.IsMySQLWindowFuncName\n' > "$probe"
go vet ./server/analyzer
rm -f "$probe"
test -z "$(find /workspace -name 'zz_gentest_gate_test.go')"
echo ok > /gates.ok
EOS

FROM golang:1.26.10-bookworm@sha256:23ce71337b726608afb1bc00986e630a05034a87a87ea1fc2cd1ae5cf33387eb AS runtime
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG SOURCE_DATE_EPOCH=1784136002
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
for i in 1 2 3 4 5; do apt-get -o Acquire::Check-Valid-Until=false -o Acquire::Retries=3 update && break; [ "$i" = 5 ] && exit 1; sleep 15; done
apt-get install -y --no-install-recommends patch=2.7.6-7 unzip=6.0-28 libicu-dev=72.1-3+deb12u1
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS

RUN <<'EOS'
set -euo pipefail
apt-get -o Acquire::Check-Valid-Until=false -o Acquire::Retries=5 update
apt-get -o Acquire::Retries=5 install -y --no-install-recommends tmux=3.3a-3 build-essential=12.9
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
command -v curl git ps tmux make > /dev/null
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
/opt/uv/bin/uv --version | grep -q '^uv 0\.11\.22'
export UV_PYTHON_INSTALL_DIR=/opt/uv-python UV_CACHE_DIR=/tmp/uv-cache UV_NO_PROGRESS=1
/opt/uv/bin/uv python install 3.12
/opt/uv/bin/uv venv /opt/openhands-sdk-venv --python 3.12
/opt/uv/bin/uv pip install --python /opt/openhands-sdk-venv/bin/python --no-cache-dir \
  "openhands-sdk==1.58.2" "openhands-tools==1.58.2" fastapi
/opt/openhands-sdk-venv/bin/python -c "import openhands.sdk; print(openhands.sdk.__version__)"
test "$(/opt/openhands-sdk-venv/bin/python -c 'import importlib.metadata as m; print(m.version("openhands-sdk"), m.version("openhands-tools"))')" = "1.58.2 1.58.2"
test ! -e /opt/openhands-venv
chmod -R a+rX /opt/openhands-sdk-venv /opt/uv-python /opt/uv
rm -rf /tmp/uv-cache
EOS

COPY --from=build --chown=1000:1000 /workspace/doltgresql /workspace/doltgresql
COPY --from=build /workspace/go-mysql-server /workspace/go-mysql-server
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

RUN <<'EOS'
set -euo pipefail
cd /workspace/doltgresql
dirre='(^|/)(test|tests|__tests__|spec|specs|testdata|e2e|__snapshots__)/'
basere='(^|/)(test_[^/]*\.py|[^/]*_test\.py|[^/]*_test\.go|[^/]*\.(test|spec)\.[jt]sx?|[^/]*Tests?\.java|[^/]*_test\.rs|[^/]*\.uts|conftest\.py|pytest\.ini|tox\.ini|noxfile\.py|setup\.cfg|\.coveragerc|(jest|vitest)\.(config|setup)\.[^/]*|karma\.conf\.[^/]*|\.mocharc[^/]*|setupTests\.[^/]*|phpunit\.xml[^/]*|[^/]*\.snap)$'
find . \( -type f -o -type l \) -print | sed 's#^\./##' | LC_ALL=C sort > /tmp/all-files.txt
grep -E "${dirre}|${basere}" /tmp/all-files.txt > /tmp/ro-tests.txt
test "$(wc -l < /tmp/ro-tests.txt)" -eq 621
grep -E '^testing/.*\.go$' /tmp/all-files.txt | grep -v -x -F -f /tmp/ro-tests.txt > /tmp/ro-harness.txt
test "$(wc -l < /tmp/ro-harness.txt)" -eq 51
grep -qx 'testing/go/framework.go' /tmp/ro-harness.txt
LC_ALL=C sort -u /tmp/ro-tests.txt /tmp/ro-harness.txt > /tmp/ro-files.txt
n=$(wc -l < /tmp/ro-files.txt)
echo "read-only files: ${n}"
test "${n}" -eq 672
tr '\n' '\0' < /tmp/ro-files.txt | xargs -0 chown -h root:root
while IFS= read -r f; do if [ ! -L "$f" ]; then chmod a-w "$f"; fi; done < /tmp/ro-files.txt
while IFS= read -r f; do d=$(dirname "$f"); while [ "$d" != "." ]; do echo "$d"; d=$(dirname "$d"); done; done < /tmp/ro-files.txt | LC_ALL=C sort -u > /tmp/ro-dirs.txt
tr '\n' '\0' < /tmp/ro-dirs.txt | xargs -0 -r chown root:root
tr '\n' '\0' < /tmp/ro-dirs.txt | xargs -0 -r chmod 1777
chown root:root /workspace/doltgresql /workspace
chmod 1777 /workspace/doltgresql /workspace
echo "sticky dirs: $(( $(wc -l < /tmp/ro-dirs.txt) + 2 ))"
runuser -u agent -- test ! -w testing/go/smoke_test.go
runuser -u agent -- test ! -w testing/go/enginetest/doltgres_engine_test.go
runuser -u agent -- test ! -w testing/go/framework.go
runuser -u agent -- test -w server/analyzer/init.go
runuser -u agent -- test -w server/functions/framework/compiled_aggregate_function.go
runuser -u agent -- test -w postgres/parser/parser/sql.y
runuser -u agent -- test -w postgres/parser/parser/sql.go
runuser -u agent -- /opt/openhands-sdk-venv/bin/python -c "import openhands.sdk, openhands.tools"
rm -f /tmp/all-files.txt /tmp/ro-tests.txt /tmp/ro-harness.txt /tmp/ro-files.txt /tmp/ro-dirs.txt
EOS

COPY --from=gates /gates.ok /opt/gates.ok
ENV LLM_MAX_OUTPUT_TOKENS=32000
LABEL org.opencontainers.image.title="envora-doltgresql-window-functions-agent" \
      org.opencontainers.image.description="dolthub/doltgresql at 7886f0f87010 linked to dolthub/go-mysql-server at b405ea03e3b0 (read-only)" \
      org.opencontainers.image.source="https://github.com/dolthub/doltgresql" \
      org.opencontainers.image.revision="7886f0f87010c73da7115fcf9dc275ca25ff1cf7" \
      org.opencontainers.image.licenses="Apache-2.0" \
      org.opencontainers.image.url="https://www.ethara.ai" \
      org.opencontainers.image.authors="yug.patidar@ethara.ai" \
      org.opencontainers.image.vendor="Ethara.AI"
WORKDIR /workspace/doltgresql
