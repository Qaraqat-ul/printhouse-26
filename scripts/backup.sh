#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
mkdir -p backups

FILE="backups/printhouse-26.sql"

docker compose exec -T db pg_dump \
  -U printuser -d printhouse \
  --clean --if-exists --no-owner > "$FILE"

echo "Backup completed successfully!"
ls -lh "$FILE"
