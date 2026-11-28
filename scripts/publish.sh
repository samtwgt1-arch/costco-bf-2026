#!/usr/bin/env bash
# Publish site/ to the gh-pages branch (Pages source = gh-pages /). Run from repo root.
set -e
cd "$(dirname "$0")/.."
TOK=$(cat ~/.hermes/bf_token.txt 2>/dev/null || sed -n 's|.*github.com.*||p' /dev/null)
TMP=$(mktemp -d)
cp -r site/* "$TMP"/
git init -q -b gh-pages "$TMP"
cd "$TMP"
git add -A
git -c user.name=samtwgt1-arch -c user.email=samtwgt1-arch@users.noreply.github.com commit -q -m "publish $(date +%F\ %H:%M)"
git push -f https://github.com/samtwgt1-arch/costco-bf-2026.git gh-pages 2>&1 | tail -2
cd - >/dev/null
rm -rf "$TMP"
echo PUBLISHED
