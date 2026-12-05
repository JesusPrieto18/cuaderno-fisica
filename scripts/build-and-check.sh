#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 conocimiento/verificar.py
cd plataforma
npm run build
node qa/course.mjs
node qa/validate-content.mjs
node qa/check-links.mjs
node qa/revision-v3.mjs
npm run test:math

