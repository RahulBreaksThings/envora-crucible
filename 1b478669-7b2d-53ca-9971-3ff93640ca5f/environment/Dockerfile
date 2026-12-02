# syntax=docker/dockerfile:1.12@sha256:93bfd3b68c109427185cd78b4779fc82b484b0b7618e36d0f104d4d801e66d25

FROM golang:1.26.10-bookworm@sha256:632dff7351799a5a9954a48dc06670ade72ee44e8c351cdc0e5a57af2fea21af AS build
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG REPO_URL_TERRAFORM_PROVIDER_DATADOG=https://github.com/DataDog/terraform-provider-datadog.git
ARG BASE_COMMIT_TERRAFORM_PROVIDER_DATADOG=4c312eff6aa1a23cbea5599272ee1fe6fb072757
ARG REPO_URL_DATADOG_API_CLIENT_GO=https://github.com/DataDog/datadog-api-client-go.git
ARG BASE_COMMIT_DATADOG_API_CLIENT_GO=c5d2119fede628d8b4ea288aabbe67ac6e6b812a
ARG SOURCE_DATE_EPOCH=1706195451
ARG APT_SNAPSHOT=20261001T000000Z
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOFLAGS=-mod=readonly \
    TF_ACC=1 \
    RECORD=false \
    TF_ACC_TERRAFORM_PATH=/usr/local/bin/terraform \
    CHECKPOINT_DISABLE=1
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
apt-get install -y --no-install-recommends patch=2.7.6-7 unzip=6.0-28+deb12u1
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS
RUN <<'EOS'
set -euo pipefail
case "${TARGETARCH}" in
  amd64) tf_sha=98aa516201e948306698efd9954ab4cc0d1227c2578ba56245898b5f679e590b ;;
  arm64) tf_sha=a17bde150a4d6c9e7ece063ab634c07723b8242e078f3ae9017486277d6690c4 ;;
esac
curl -fsSL -o /tmp/terraform.zip "https://releases.hashicorp.com/terraform/1.13.4/terraform_1.13.4_linux_${TARGETARCH}.zip"
echo "${tf_sha}  /tmp/terraform.zip" | sha256sum -c -
unzip -q /tmp/terraform.zip terraform -d /usr/local/bin
rm -f /tmp/terraform.zip
terraform version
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
fetch "${REPO_URL_TERRAFORM_PROVIDER_DATADOG}" "${BASE_COMMIT_TERRAFORM_PROVIDER_DATADOG}" /workspace/terraform-provider-datadog terraform-provider-datadog
fetch "${REPO_URL_DATADOG_API_CLIENT_GO}" "${BASE_COMMIT_DATADOG_API_CLIENT_GO}" /workspace/datadog-api-client-go datadog-api-client-go
printf '{"repos":[{"name":"datadog-api-client-go","url":"%s","commit":"%s","path":"/workspace/datadog-api-client-go","editable":false},{"name":"terraform-provider-datadog","url":"%s","commit":"%s","path":"/workspace/terraform-provider-datadog","editable":true}]}\n' \
  "${REPO_URL_DATADOG_API_CLIENT_GO}" "${BASE_COMMIT_DATADOG_API_CLIENT_GO}" "${REPO_URL_TERRAFORM_PROVIDER_DATADOG}" "${BASE_COMMIT_TERRAFORM_PROVIDER_DATADOG}" > /opt/commit_manifest.json
EOS

WORKDIR /workspace/terraform-provider-datadog

RUN <<'EOS'
set -euo pipefail
pat='terraform-provider-datadog/pull/2246'
for d in /workspace/terraform-provider-datadog /workspace/datadog-api-client-go; do
  refs=$(grep -rIn -E "$pat" "$d" || true)
  if [ -n "$refs" ]; then
    echo "$refs" | cut -d: -f1 | sort -u | while read -r f; do sed -i -E "/^[[:space:]]*(\/\/|#|\*)/ s#(${pat})#[redacted]#g" "$f"; done
  fi
  left=$(grep -rIn -E "$pat" "$d" || true)
  test -z "$left"
done
answers=$(grep -rIl -E 'SecurityMonitoringSuppression|datadog_security_monitoring_suppression|suppression_ids' /workspace/terraform-provider-datadog || true)
test -z "$answers"
EOS

RUN go mod edit -replace=github.com/DataDog/datadog-api-client-go/v2=/workspace/datadog-api-client-go -require=github.com/DataDog/datadog-api-client-go/v2@v2.21.1-0.20240125185137-c5d2119fede6 \
 && grep -n 'datadog-api-client-go/v2 => /workspace/datadog-api-client-go' go.mod

RUN <<'EOS'
set -euo pipefail
GOFLAGS=-mod=mod go mod download all
GOFLAGS=-mod=mod go list -deps -test ./datadog/... > /dev/null
go list -m all > /dev/null
find "${GOMODCACHE}/cache/download" \( -name '*.zip' -o -name '*.lock' \) -delete
EOS

RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
go build ./...
go test -count=1 -run '^$' ./datadog/tests
mkdir -p /opt/pristine/workspace/terraform-provider-datadog /opt/pristine/workspace/datadog-api-client-go
tar -C /workspace/terraform-provider-datadog -cf - . | tar -C /opt/pristine/workspace/terraform-provider-datadog -xf -
tar -C /workspace/datadog-api-client-go -cf - . | tar -C /opt/pristine/workspace/datadog-api-client-go -xf -
rm -f "${GOCACHE}/trim.txt" "${GOCACHE}/testexpand"*
chmod -R a-w /workspace/datadog-api-client-go /opt/pristine /opt/repo-meta /opt/commit_manifest.json
EOS

FROM build AS gates
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
WORKDIR /workspace/terraform-provider-datadog
RUN --network=none <<'EOS'
set -euo pipefail
export GOPROXY=off
go build ./datadog/fwprovider ./datadog/internal/utils
gate=datadog/fwprovider/zz_gentest_gate_test.go
chmod u+w datadog/fwprovider
printf 'package fwprovider\n\nimport "github.com/DataDog/datadog-api-client-go/v2/api/datadogV2"\n\nvar _ datadogV2.SecurityMonitoringSuppressionCreateRequest\nvar _ = (*datadogV2.SecurityMonitoringApi).CreateSecurityMonitoringSuppression\n' > "$gate"
go vet ./datadog/fwprovider
printf 'package fwprovider\n\nvar _ = NewSecurityMonitoringSuppressionResource\n' > "$gate"
if out=$(go vet ./datadog/fwprovider 2>&1); then echo "gate unexpectedly compiled" >&2; rm -f "$gate"; exit 1; fi
rm -f "$gate"
echo "$out" | grep -F 'undefined: NewSecurityMonitoringSuppressionResource'
test -z "$(find /workspace -name 'zz_gentest_gate_test.go')"
echo ok > /gates.ok
EOS

FROM golang:1.26.10-bookworm@sha256:632dff7351799a5a9954a48dc06670ade72ee44e8c351cdc0e5a57af2fea21af AS runtime
ARG TARGETARCH
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
ARG SOURCE_DATE_EPOCH=1706195451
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
apt-get install -y --no-install-recommends patch=2.7.6-7 unzip=6.0-28+deb12u1
rm -rf /var/lib/apt/lists/* /var/cache/apt/archives/*.deb /var/log/apt /var/log/dpkg.log /var/cache/ldconfig/aux-cache
EOS

RUN <<'EOS'
set -euo pipefail
case "${TARGETARCH}" in
  amd64) tf_sha=98aa516201e948306698efd9954ab4cc0d1227c2578ba56245898b5f679e590b ;;
  arm64) tf_sha=a17bde150a4d6c9e7ece063ab634c07723b8242e078f3ae9017486277d6690c4 ;;
esac
curl -fsSL -o /tmp/terraform.zip "https://releases.hashicorp.com/terraform/1.13.4/terraform_1.13.4_linux_${TARGETARCH}.zip"
echo "${tf_sha}  /tmp/terraform.zip" | sha256sum -c -
unzip -q /tmp/terraform.zip terraform -d /usr/local/bin
rm -f /tmp/terraform.zip
terraform version
EOS
COPY --from=build --chown=1000:1000 /workspace/terraform-provider-datadog /workspace/terraform-provider-datadog
COPY --from=build /workspace/datadog-api-client-go /workspace/datadog-api-client-go
COPY --from=build /opt /opt
COPY --from=build --chown=1000:1000 /home/agent /home/agent
ENV GOMODCACHE=/opt/gomodcache \
    GOCACHE=/home/agent/.cache/go-build \
    GOTOOLCHAIN=local \
    GOSUMDB=off \
    GOFLAGS=-mod=readonly \
    TF_ACC=1 \
    RECORD=false \
    TF_ACC_TERRAFORM_PATH=/usr/local/bin/terraform \
    CHECKPOINT_DISABLE=1 \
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
LABEL org.opencontainers.image.title="envora-terraform-provider-datadog-security-monitoring-suppression-agent" \
      org.opencontainers.image.description="DataDog/terraform-provider-datadog at 4c312eff6aa1 linked to DataDog/datadog-api-client-go at c5d2119fede6 (read-only)" \
      org.opencontainers.image.source="https://github.com/DataDog/terraform-provider-datadog" \
      org.opencontainers.image.revision="4c312eff6aa1a23cbea5599272ee1fe6fb072757" \
      org.opencontainers.image.licenses="MPL-2.0" \
      org.opencontainers.image.url="https://www.ethara.ai"
WORKDIR /workspace/terraform-provider-datadog
