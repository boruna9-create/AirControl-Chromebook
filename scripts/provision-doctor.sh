#!/usr/bin/env bash
set -u

ROOT="${HOME}/.aircontrol"
PROVISION_DIR="$ROOT/Provision"

echo "=== AirControl provisioning doctor ==="
printf 'OS: '; uname -srm
printf 'Arch: '; uname -m

for cmd in git curl openssl python3 pymobiledevice3 resigner appium; do
  if command -v "$cmd" >/dev/null 2>&1; then
    printf '%-18s OK (%s)\n' "$cmd" "$(command -v "$cmd")"
  else
    printf '%-18s MISSING\n' "$cmd"
  fi
done

if [ -d "$PROVISION_DIR/.git" ]; then
  echo "Provision source: OK ($PROVISION_DIR)"
else
  echo "Provision source: NOT INSTALLED"
fi

echo "iPhone USB detection:"
if command -v pymobiledevice3 >/dev/null 2>&1; then
  pymobiledevice3 usbmux list 2>&1 | sed -E 's/(password|token|cookie|session)[^,}]*/REDACTED/Ig' | head -n 40
fi

echo "=== end ==="
