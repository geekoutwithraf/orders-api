#!/bin/bash
# Fails when the review finds a high risk.
set -euo pipefail

claude -p "Review infra/ for security problems." \
  --tools "Read,Grep,Glob" \
  --output-format json \
  --json-schema "$(cat review-schema.json)" < /dev/null > review.json

jq -r '.structured_output.findings[] | "\(.risk)\t\(.file):\(.line)\t\(.problem[:60])"' review.json
jq -e '[.structured_output.findings[] | select(.risk == "high")] | length == 0' review.json > /dev/null
