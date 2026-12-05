#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

docker compose exec -T db psql \
  -U printuser -d printhouse_restore \
  -v ON_ERROR_STOP=1 < backups/printhouse-26.sql

echo "Restore completed successfully!"
