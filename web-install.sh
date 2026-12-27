#!/usr/bin/env bash
# Download the Lucent Omarchy suite as a single GitHub zip and run install.sh.
# Usage: curl -fsSL https://raw.githubusercontent.com/slopowsky/lucent-omarchy/main/web-install.sh | bash
#        ./web-install.sh [install.sh options]
set -euo pipefail

ARCHIVE_URL="https://github.com/slopowsky/lucent-omarchy/archive/refs/heads/main.zip"

need() {
  command -v "$1" >/dev/null 2>&1 || {
    echo "Missing required command: $1" >&2
    exit 1
  }
}

need curl
need unzip
need mktemp

TMPDIR="$(mktemp -d)"
cleanup() {
  rm -rf "$TMPDIR"
}
trap cleanup EXIT

echo "==> Downloading Lucent Omarchy..."
curl -fsSL "$ARCHIVE_URL" -o "$TMPDIR/lucent-omarchy.zip"

echo "==> Extracting..."
unzip -q "$TMPDIR/lucent-omarchy.zip" -d "$TMPDIR"

SRC="$TMPDIR/lucent-omarchy-main"
if [[ ! -f "$SRC/install.sh" ]]; then
  echo "Extracted archive is missing install.sh" >&2
  exit 1
fi

chmod +x "$SRC/install.sh"
cd "$SRC"
./install.sh "$@"
