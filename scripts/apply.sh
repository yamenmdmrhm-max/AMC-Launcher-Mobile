#!/usr/bin/env bash
# Usage: scripts/apply.sh <upstream-checkout-dir>
# Applies the AMC Launcher Mobile changes onto a Zalith Launcher 2 checkout.
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
DST="$(cd "${1:?usage: apply.sh <upstream-checkout-dir>}" && pwd)"

# 1) source patches (branding, package id, signing, default theme, unofficial-mod title)
for p in "$HERE"/patches/*.patch; do
  echo ">> applying $(basename "$p")"
  git -C "$DST" apply --whitespace=nowarn "$p"
done

# 2) the vector launcher icons are replaced by PNGs with the same resource names
rm -f "$DST/ZalithLauncher/src/main/res/drawable/ic_launcher_foreground.xml" \
      "$DST/ZalithLauncher/src/main/res/drawable/ic_launcher_monochrome.xml"

# 3) binary/resource overlay (icons)
cp -a "$HERE/overlay/." "$DST/"

# 4) license + attribution notice shipped inside the repo that gets built
cp "$HERE/NOTICE.md" "$DST/AMC_NOTICE.md"
echo ">> AMC overlay applied to $DST"
