# syntax=docker/dockerfile:1.12@sha256:93bfd3b68c109427185cd78b4779fc82b484b0b7618e36d0f104d4d801e66d25

FROM maven:3.9-eclipse-temurin-21@sha256:99e61abcff91a9b1333463bd8451fb18495d6eba9250ac66a338b518f8278320 AS build
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG REPO_URL_VERTX_GRPC=https://github.com/eclipse-vertx/vertx-grpc.git
ARG BASE_COMMIT_VERTX_GRPC=43bd068a30f9de4ac766127100c659c1ede0eef9
ARG REPO_URL_VERTX=https://github.com/eclipse-vertx/vert.x.git
ARG BASE_COMMIT_VERTX=d3c32fde9e7f65308bcede1feb5b0d84e7173ba2
ARG REPO_URL_VERTX_DEPENDENCIES=https://github.com/vert-x3/vertx-dependencies.git
ARG BASE_COMMIT_VERTX_DEPENDENCIES=1b3991053d0cb880fa3c539ba77759b749843f04
ARG REPO_URL_VERTX_CODEGEN=https://github.com/vert-x3/vertx-codegen.git
ARG BASE_COMMIT_VERTX_CODEGEN=20521d72ed9cdcb01b03945e7eb01767a4822e2f
ARG SOURCE_DATE_EPOCH=1786998731
ARG APT_SNAPSHOT=20261001T000000Z
ENV MAVEN_LOCAL_REPO=/opt/m2 \
    MAVEN_ARGS=-Dmaven.repo.local=/opt/m2 \
    MAVEN_OPTS="-Xmx2g -XX:MaxMetaspaceSize=512m"
RUN case "${TARGETARCH}" in amd64|arm64) echo "target arch ${TARGETARCH}" ;; *) echo "unsupported TARGETARCH=${TARGETARCH}" >&2; exit 1 ;; esac
RUN <<'EOS'
set -euo pipefail
rm -f /etc/apt/sources.list.d/ubuntu.sources /etc/apt/sources.list
{
  echo "deb [check-valid-until=no signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu/${APT_SNAPSHOT} noble main universe"
  echo "deb [check-valid-until=no signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu/${APT_SNAPSHOT} noble-updates main universe"
  echo "deb [check-valid-until=no signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu/${APT_SNAPSHOT} noble-security main universe"
} > /etc/apt/sources.list.d/snapshot.list
apt-get -o Acquire::Check-Valid-Until=false update
apt-get install -y --no-install-recommends patch=2.7.6-7build3 unzip=6.0-28ubuntu4.1
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS

RUN <<'EOS'
set -euo pipefail
mkdir -p /opt/m2 /home/agent/.m2 /root/.m2
for d in /home/agent/.m2 /root/.m2; do
  cat > "$d/settings.xml" <<'XML'
<settings xmlns="http://maven.apache.org/SETTINGS/1.0.0">
  <localRepository>/opt/m2</localRepository>
</settings>
XML
done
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
fetch "${REPO_URL_VERTX_DEPENDENCIES}" "${BASE_COMMIT_VERTX_DEPENDENCIES}" /opt/buildsrc/vertx-dependencies vertx-dependencies
fetch "${REPO_URL_VERTX_CODEGEN}" "${BASE_COMMIT_VERTX_CODEGEN}" /opt/buildsrc/vertx-codegen vertx-codegen
fetch "${REPO_URL_VERTX}" "${BASE_COMMIT_VERTX}" /workspace/vert.x vert.x
fetch "${REPO_URL_VERTX_GRPC}" "${BASE_COMMIT_VERTX_GRPC}" /workspace/vertx-grpc vertx-grpc
printf '{"repos":[{"name":"vert.x","url":"%s","commit":"%s","path":"/workspace/vert.x","editable":false},{"name":"vertx-grpc","url":"%s","commit":"%s","path":"/workspace/vertx-grpc","editable":true},{"name":"vertx-dependencies","url":"%s","commit":"%s","path":"/opt/buildsrc/vertx-dependencies","editable":false,"role":"build-input"},{"name":"vertx-codegen","url":"%s","commit":"%s","path":"/opt/buildsrc/vertx-codegen","editable":false,"role":"build-input"}]}\n' \
  "${REPO_URL_VERTX}" "${BASE_COMMIT_VERTX}" "${REPO_URL_VERTX_GRPC}" "${BASE_COMMIT_VERTX_GRPC}" \
  "${REPO_URL_VERTX_DEPENDENCIES}" "${BASE_COMMIT_VERTX_DEPENDENCIES}" "${REPO_URL_VERTX_CODEGEN}" "${BASE_COMMIT_VERTX_CODEGEN}" \
  > /opt/commit_manifest.json
EOS

WORKDIR /workspace/vertx-grpc

RUN <<'EOS'
set -euo pipefail
refs=$(grep -rIn -E 'vertx-grpc/pull/299|vertx-grpc#299' . || true)
if [ -n "$refs" ]; then
  echo "$refs" | cut -d: -f1 | sort -u | while read -r f; do sed -i -E '/^[[:space:]]*(\/\/|#|\*)/ s#(vertx-grpc/pull/299|vertx-grpc\#299)#[redacted]#g' "$f"; done
fi
left=$(grep -rIn -E 'vertx-grpc/pull/299|vertx-grpc#299' . || true)
test -z "$left"
answers=$(grep -rIl -E 'EventBusInternal|io\.vertx\.core\.internal\.eventbus|localEndpoint' . || true)
test -z "$answers"
EOS

RUN <<'EOS'
set -euo pipefail
echo "CROSSREPO-LINK vert.x@${BASE_COMMIT_VERTX} -> io.vertx:vertx-core:5.2.0-SNAPSHOT in /opt/m2"
grep -n '<version>5.2.0-SNAPSHOT</version>' /workspace/vertx-grpc/pom.xml
grep -n '<version>5.2.0-SNAPSHOT</version>' /workspace/vert.x/pom.xml
MVN="mvn -B -ntp -Dmaven.javadoc.skip=true -Dmaven.source.skip=true"
$MVN -f /opt/buildsrc/vertx-dependencies/pom.xml install -N
$MVN -f /opt/buildsrc/vertx-codegen/pom.xml install -DskipTests
$MVN -f /workspace/vert.x/pom.xml install -DskipTests
CORE=/opt/m2/io/vertx/vertx-core/5.2.0-SNAPSHOT/vertx-core-5.2.0-SNAPSHOT.jar
test -f "$CORE"
test "$(jar tf "$CORE" | grep -c '^io/vertx/core/internal/eventbus/EventBusInternal\.class$')" = "1"
test "$(jar tf "$CORE" | grep -c '^io/vertx/core/eventbus/impl/EventBusInternal\.class$')" = "0"
EOS

RUN <<'EOS'
set -euo pipefail
cd /workspace/vertx-grpc
mvn -B -ntp -Dmaven.javadoc.skip=true -Dmaven.source.skip=true \
    -pl vertx-grpc-common,vertx-grpc-client,vertx-grpc-server,vertx-grpc-eventbus -am \
    install -DskipTests
mvn -B -ntp -pl vertx-grpc-common,vertx-grpc-client,vertx-grpc-server,vertx-grpc-eventbus -am \
    test-compile
mvn -B -ntp -pl vertx-grpc-common,vertx-grpc-client,vertx-grpc-server,vertx-grpc-eventbus -am \
    -Dsurefire.failIfNoSpecifiedTests=false -Dtest=ServiceNameTest test
EOS

RUN --network=none <<'EOS'
set -euo pipefail
cd /workspace/vertx-grpc
mvn -B -ntp -o -pl vertx-grpc-common,vertx-grpc-client,vertx-grpc-server,vertx-grpc-eventbus -am \
    -Dsurefire.failIfNoSpecifiedTests=false -Dtest=ServiceNameTest test
find /workspace/vertx-grpc /workspace/vert.x -type d -name target -prune -exec rm -rf {} +
test -z "$(find /workspace -type d -name target)"
mkdir -p /opt/pristine/workspace/vertx-grpc /opt/pristine/workspace/vert.x
tar -C /workspace/vertx-grpc -cf - . | tar -C /opt/pristine/workspace/vertx-grpc -xf -
tar -C /workspace/vert.x -cf - . | tar -C /opt/pristine/workspace/vert.x -xf -
chown -R 1000:1000 /opt/m2
chmod -R a-w /workspace/vert.x /opt/pristine /opt/repo-meta /opt/buildsrc /opt/commit_manifest.json
EOS

FROM build AS gates
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
WORKDIR /workspace/vertx-grpc
RUN --network=none <<'EOS'
set -euo pipefail
CORE=/opt/m2/io/vertx/vertx-core/5.2.0-SNAPSHOT/vertx-core-5.2.0-SNAPSHOT.jar
EBI=/workspace/vert.x/vertx-core/src/main/java/io/vertx/core/internal/eventbus/EventBusInternal.java
mkdir -p /tmp/gate && cd /tmp/gate
grep -F 'MessageConsumer<T> consumer(Context context, MessageConsumerOptions options)' "$EBI"
grep -F 'Future<Message<T>> request(Context context, String address, Object message, DeliveryOptions options)' "$EBI"
cat > ZzGateProbeA.java <<'JAVA'
import io.vertx.core.Context;
import io.vertx.core.eventbus.DeliveryOptions;
import io.vertx.core.eventbus.MessageConsumerOptions;
import io.vertx.core.internal.eventbus.EventBusInternal;

class ZzGateProbeA {
  static void probe(EventBusInternal bus, Context ctx) {
    bus.consumer(ctx, new MessageConsumerOptions().setAddress("a"));
    bus.request(ctx, "a", "b", new DeliveryOptions());
  }
}
JAVA
javac -nowarn -cp "$CORE" -d /tmp/gate/outA ZzGateProbeA.java
cat > ZzGateProbeB.java <<'JAVA'
import io.vertx.core.Context;
import io.vertx.core.eventbus.DeliveryOptions;
import io.vertx.core.eventbus.EventBus;
import io.vertx.core.eventbus.MessageConsumerOptions;

class ZzGateProbeB {
  static void probe(EventBus bus, Context ctx) {
    bus.consumer(ctx, new MessageConsumerOptions().setAddress("a"));
    bus.request(ctx, "a", "b", new DeliveryOptions());
  }
}
JAVA
if out=$(javac -nowarn -cp "$CORE" -d /tmp/gate/outB ZzGateProbeB.java 2>&1); then
  echo "gate unexpectedly compiled against the public event bus facade" >&2; exit 1
fi
echo "$out" | grep -F 'no suitable method found for consumer(Context,MessageConsumerOptions)'
test -z "$(grep -rIl -E 'EventBusInternal|io\.vertx\.core\.internal\.eventbus' /workspace/vertx-grpc || true)"
cd /workspace/vertx-grpc
mvn -B -ntp -o -pl vertx-grpc-common,vertx-grpc-client,vertx-grpc-server,vertx-grpc-eventbus -am test-compile
find /workspace/vertx-grpc -type d -name target -prune -exec rm -rf {} +
rm -rf /tmp/gate
test -z "$(find / -xdev -name 'ZzGateProbe*' 2>/dev/null)"
echo ok > /gates.ok
EOS

FROM maven:3.9-eclipse-temurin-21@sha256:99e61abcff91a9b1333463bd8451fb18495d6eba9250ac66a338b518f8278320 AS runtime
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG SOURCE_DATE_EPOCH=1786998731
ARG APT_SNAPSHOT=20261001T000000Z
RUN case "${TARGETARCH}" in amd64|arm64) echo "target arch ${TARGETARCH}" ;; *) echo "unsupported TARGETARCH=${TARGETARCH}" >&2; exit 1 ;; esac
RUN <<'EOS'
set -euo pipefail
rm -f /etc/apt/sources.list.d/ubuntu.sources /etc/apt/sources.list
{
  echo "deb [check-valid-until=no signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu/${APT_SNAPSHOT} noble main universe"
  echo "deb [check-valid-until=no signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu/${APT_SNAPSHOT} noble-updates main universe"
  echo "deb [check-valid-until=no signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] https://snapshot.ubuntu.com/ubuntu/${APT_SNAPSHOT} noble-security main universe"
} > /etc/apt/sources.list.d/snapshot.list
apt-get -o Acquire::Check-Valid-Until=false update
apt-get install -y --no-install-recommends patch=2.7.6-7build3 unzip=6.0-28ubuntu4.1
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS

COPY --from=build --chown=1000:1000 /workspace/vertx-grpc /workspace/vertx-grpc
COPY --from=build /workspace/vert.x /workspace/vert.x
COPY --from=build /opt /opt
COPY --from=build --chown=1000:1000 /home/agent /home/agent
COPY --from=build /root/.m2/settings.xml /root/.m2/settings.xml
ENV MAVEN_LOCAL_REPO=/opt/m2 \
    MAVEN_ARGS=-Dmaven.repo.local=/opt/m2 \
    MAVEN_OPTS="-Xmx2g -XX:MaxMetaspaceSize=512m"
RUN <<'EOS'
set -euo pipefail
if id -u ubuntu >/dev/null 2>&1; then userdel -r ubuntu; fi
if getent group ubuntu >/dev/null 2>&1; then groupdel ubuntu; fi
groupadd -g 1000 agent
useradd -u 1000 -g 1000 -d /home/agent -s /bin/bash -M agent
test "$(id -u agent)" = "1000"
test "$(id -g agent)" = "1000"
chmod 0711 /root
find / -xdev -perm /6000 -type f -exec chmod ug-s {} +
test -z "$(find / -xdev -perm /6000 -type f 2>/dev/null)"
rm -f /var/log/lastlog /var/log/faillog
EOS

ENV UV_PYTHON_INSTALL_DIR=/opt/uv-python \
    UV_CACHE_DIR=/tmp/uv-cache
RUN <<'EOS'
set -euo pipefail
apt-get -o Acquire::Check-Valid-Until=false update
apt-get install -y --no-install-recommends tmux=3.4-1ubuntu0.1 build-essential=12.10ubuntu1
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
case "${TARGETARCH}" in
  arm64) uv_arch=aarch64; uv_sha=bc28063fe57e76a2d632d804cae9c602f8aded1d99f41025d7fefeb66b10befd ;;
  amd64) uv_arch=x86_64; uv_sha=b80bd6952ee11b920b5ab2a35dbccddc364f579e5f2e028d115848cdaa72963e ;;
  *) echo "unsupported TARGETARCH=${TARGETARCH}" >&2; exit 1 ;;
esac
curl -fsSL -o /tmp/uv.tgz "https://github.com/astral-sh/uv/releases/download/0.11.22/uv-${uv_arch}-unknown-linux-musl.tar.gz"
echo "${uv_sha}  /tmp/uv.tgz" | sha256sum -c -
tar -xzf /tmp/uv.tgz -C /usr/local/bin --strip-components=1 "uv-${uv_arch}-unknown-linux-musl/uv"
rm -f /tmp/uv.tgz
uv python install 3.12.13
uv venv --python 3.12.13 /opt/openhands-sdk-venv
uv pip install --python /opt/openhands-sdk-venv/bin/python --no-cache --exclude-newer 2026-10-27T00:00:00Z \
  openhands-sdk==1.58.2 openhands-tools==1.58.2 fastapi==0.162.0
/opt/openhands-sdk-venv/bin/python -c 'import openhands.sdk as s; assert s.__version__ == "1.58.2", s.__version__; print("openhands-sdk", s.__version__)'
test -z "$(command -v claude codex openhands || true)"
test ! -e /opt/openhands-venv
test -z "$(uv pip list --python /opt/openhands-sdk-venv/bin/python | grep -iE '^openhands-ai ' || true)"
chmod -R a+rX /opt/openhands-sdk-venv /opt/uv-python
rm -rf /tmp/uv-cache
EOS

COPY --from=gates /gates.ok /opt/gates.ok
ENV LLM_MAX_OUTPUT_TOKENS=32000
LABEL org.opencontainers.image.title="envora-vertx-grpc-eventbus-flow-control-agent" \
      org.opencontainers.image.description="eclipse-vertx/vertx-grpc at 43bd068a30f9 linked to eclipse-vertx/vert.x at d3c32fde9e7f (read-only)" \
      org.opencontainers.image.source="https://github.com/eclipse-vertx/vertx-grpc" \
      org.opencontainers.image.revision="43bd068a30f9de4ac766127100c659c1ede0eef9" \
      org.opencontainers.image.licenses="EPL-2.0 OR Apache-2.0" \
      org.opencontainers.image.url="https://www.ethara.ai"
WORKDIR /workspace/vertx-grpc
ENTRYPOINT []
CMD ["bash"]
