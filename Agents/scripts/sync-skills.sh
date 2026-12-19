#!/bin/sh
set -eu

vault_root=$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)
source_root="$vault_root/Agents/skills"

if [ ! -d "$source_root" ]; then
  printf 'Skill source directory not found: %s\n' "$source_root" >&2
  exit 1
fi

for registry in "$vault_root/.claude/skills" "$vault_root/.agents/skills"; do
  mkdir -p "$registry"
  for skill_dir in "$source_root"/*; do
    [ -d "$skill_dir" ] || continue
    skill_name=${skill_dir##*/}
    link="$registry/$skill_name"
    relative_target="../../Agents/skills/$skill_name"

    if [ -L "$link" ]; then
      current_target=$(readlink "$link")
      if [ "$current_target" = "$relative_target" ]; then
        continue
      fi
      printf 'Refusing to replace existing skill symlink: %s -> %s\n' "$link" "$current_target" >&2
      exit 1
    elif [ -e "$link" ]; then
      printf 'Refusing to replace existing skill path: %s\n' "$link" >&2
      exit 1
    fi

    ln -s "$relative_target" "$link"
    printf 'Linked %s -> %s\n' "$link" "$relative_target"
  done
done
