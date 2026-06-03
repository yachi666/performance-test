#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 3 ]]; then
  echo "Usage: $0 <api-id> <test-type> <env> [run-date] [run-no]"
  echo "Example: $0 api-adapter load staging 2026-06-03 01"
  exit 2
fi

API_ID="$1"
TEST_TYPE="$2"
ENV_NAME="$3"
RUN_DATE="${4:-$(date +%F)}"
RUN_NO="${5:-01}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
cd "${REPO_ROOT}"

JMX_FILE="${REPO_ROOT}/test-plans/jmeter/${API_ID}-${TEST_TYPE}-test.jmx"
PROPERTIES_FILE="${REPO_ROOT}/test-plans/config/${ENV_NAME}.properties"
RUN_ID="${API_ID}-${TEST_TYPE}-${RUN_DATE}-run-${RUN_NO}"
EVIDENCE_DIR="${REPO_ROOT}/evidence/jmeter-html/${API_ID}/${TEST_TYPE}/${RUN_ID}"

if [[ ! -f "${JMX_FILE}" ]]; then
  echo "JMeter plan not found: ${JMX_FILE}" >&2
  exit 1
fi

if [[ ! -f "${PROPERTIES_FILE}" ]]; then
  echo "Properties file not found: ${PROPERTIES_FILE}" >&2
  exit 1
fi

if ! command -v jmeter >/dev/null 2>&1; then
  echo "jmeter command not found in PATH" >&2
  exit 1
fi

get_property() {
  local key="$1"
  awk -F= -v key="${key}" '$1 == key { sub(/\r$/, "", $2); print substr($0, index($0, "=") + 1); exit }' "${PROPERTIES_FILE}"
}

API_HOST="$(get_property api_host)"
API_PATH="$(get_property api_path)"
API_METHOD="$(get_property api_method)"
API_PROTOCOL="$(get_property api_protocol)"

if [[ -z "${API_HOST}" || "${API_HOST}" == "TODO" ]]; then
  echo "api_host must be set in ${PROPERTIES_FILE}" >&2
  exit 1
fi

if [[ -z "${API_PATH}" || "${API_PATH}" == "/TODO" || "${API_PATH}" == "TODO" ]]; then
  echo "api_path must be set in ${PROPERTIES_FILE}" >&2
  exit 1
fi

if [[ -z "${API_METHOD}" || "${API_METHOD}" == "TODO" ]]; then
  echo "api_method must be set in ${PROPERTIES_FILE}" >&2
  exit 1
fi

if [[ -z "${API_PROTOCOL}" || "${API_PROTOCOL}" == "TODO" ]]; then
  echo "api_protocol must be set in ${PROPERTIES_FILE}" >&2
  exit 1
fi

if [[ -e "${EVIDENCE_DIR}" ]]; then
  echo "Evidence directory already exists: ${EVIDENCE_DIR}" >&2
  echo "Use a new run number or remove the directory after archiving it." >&2
  exit 1
fi

mkdir -p "${EVIDENCE_DIR}"

export JVM_ARGS="${JVM_ARGS:--Xms2g -Xmx4g -XX:+UseG1GC}"

jmeter \
  -n \
  -t "${JMX_FILE}" \
  -q "${PROPERTIES_FILE}" \
  -Japi_id="${API_ID}" \
  -Jtest_type="${TEST_TYPE}" \
  -Jrun_id="${RUN_ID}" \
  -l "${EVIDENCE_DIR}/result.jtl" \
  -j "${EVIDENCE_DIR}/jmeter.log" \
  -e \
  -o "${EVIDENCE_DIR}/html-report"
