#!/usr/bin/env bash
set -euo pipefail

echo "Verificando segredos em arquivos versionados..."

grep -RIn --exclude-dir=.git -E "\b(password|passwd|secret|token|apikey|api_key|private_key|credential|aws|azure|gcp|jwt|secret_key|senha)\b" . || true

echo "Concluído. Se encontrou strings sensíveis, remova ou mova para .secrets*.toml e garanta .gitignore."