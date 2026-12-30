#!/usr/bin/env sh
# Copy the Blogger theme skills into an agent skills directory.
# Usage: ./scripts/install-skills.sh <target-skills-dir>
set -eu

if [ "$#" -ne 1 ]; then
  echo "usage: $0 <target-skills-dir>" >&2
  exit 2
fi

TARGET="$1"
ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"

mkdir -p "$TARGET"
for skill in blogger-theme blogger-theme-design blogger-seo-performance; do
  rm -rf "$TARGET/$skill"
  cp -R "$ROOT/skills/$skill" "$TARGET/$skill"
  echo "installed $skill -> $TARGET/$skill"
done
