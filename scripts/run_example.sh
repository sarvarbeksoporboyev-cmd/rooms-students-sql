#!/usr/bin/env bash
set -euo pipefail

python -m app.cli \
  --rooms data/rooms.json \
  --students data/students.json \
  --format json \
  --output output.json
