#!/usr/bin/env bash
set -euo pipefail
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)"
target="${1:-$HOME/.agents/skills}"
mkdir -p -- "$target"
for skill in "$root"/skills/*; do
  name="${skill##*/}"
  dest="$target/$name"
  if [[ -L "$dest" && "$(readlink "$dest")" == "$skill" ]]; then continue; fi
  if [[ -e "$dest" || -L "$dest" ]]; then
    printf 'Refusing to overwrite %s\n' "$dest" >&2
    exit 1
  fi
done
for skill in "$root"/skills/*; do
  dest="$target/${skill##*/}"
  [[ -L "$dest" ]] || ln -s -- "$skill" "$dest"
done
