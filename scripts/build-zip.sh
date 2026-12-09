#!/usr/bin/env bash
# Build the uploadable claude.ai skill zip into dist/.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VERSION="$(python3 -c "import json;print(json.load(open('$ROOT/.claude-plugin/plugin.json'))['version'])")"
mkdir -p "$ROOT/dist"
rm -f "$ROOT/dist/"*.zip
cd "$ROOT/skills"
zip -qr "$ROOT/dist/pull-prospector-v${VERSION}.zip" pull-prospector -x '*.DS_Store'
echo "built dist/pull-prospector-v${VERSION}.zip"
