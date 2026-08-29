#!/usr/bin/env bash
set -euo pipefail

ROOT="${HOME}/.aircontrol"
PROVISION_DIR="$ROOT/Provision"
mkdir -p "$ROOT"

echo "AirControl Linux provisioning bootstrap"
echo "This does not bypass Apple's 7-day Personal Team limit."
echo "Apple credentials must be entered locally; never paste them into chat."

for cmd in git curl openssl; do
  command -v "$cmd" >/dev/null || { echo "Missing dependency: $cmd"; exit 1; }
done

if [ ! -d "$PROVISION_DIR/.git" ]; then
  git clone https://github.com/Dadoum/Provision.git "$PROVISION_DIR"
else
  git -C "$PROVISION_DIR" pull --ff-only
fi

echo
printf 'Provision source prepared at: %s\n' "$PROVISION_DIR"
echo "Next: run ./scripts/provision-doctor.sh and send only its non-secret output."
