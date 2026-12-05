#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

echo "=== Container status ==="
docker compose ps

echo "=== API health ==="
curl --fail -s http://localhost:8026/health
echo

echo "=== Resource usage ==="
docker stats --no-stream printhouse-web-26 printhouse-db-26
