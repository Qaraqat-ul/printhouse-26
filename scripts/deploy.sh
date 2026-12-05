#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

echo "Deploying PrintHouse-26..."
docker compose up -d --build --wait
docker compose ps
echo "Deployment completed successfully!"
