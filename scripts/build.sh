#!/usr/bin/env bash
set -euo pipefail
cd backend
docker build -t ecommerce-api:local .
