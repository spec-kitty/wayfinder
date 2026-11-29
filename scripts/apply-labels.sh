#!/usr/bin/env bash
# Apply .github/labels.yml to a GitHub repository.
#
#   scripts/apply-labels.sh                       # dry run: print what would be applied
#   scripts/apply-labels.sh --apply               # create or update the labels
#   scripts/apply-labels.sh --apply --repo o/r    # target another repository
#
# Idempotent: a missing label is created; an existing one gets the manifest's
# colour and description (gh label create --force). No label is ever deleted or
# renamed. Needs the GitHub CLI (gh), authenticated with rights to manage labels.
set -euo pipefail

repo="spec-kitty/wayfinder"
apply=false
manifest="$(cd "$(dirname "$0")/.." && pwd)/.github/labels.yml"

while [ $# -gt 0 ]; do
  case "$1" in
    --apply) apply=true ;;
    --repo) repo="$2"; shift ;;
    --manifest) manifest="$2"; shift ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
  shift
done

[ -f "$manifest" ] || { echo "manifest not found: $manifest" >&2; exit 2; }

# Read name/color/description triples from the manifest's fixed format.
entries="$(awk '
  function val(s) { sub(/^[^:]*:[ ]*"/, "", s); sub(/"[ ]*$/, "", s); return s }
  /^- name:/        { name = val($0) }
  /^  color:/       { color = val($0) }
  /^  description:/ { print name "\t" color "\t" val($0) }
' "$manifest")"

count=0
while IFS=$'\t' read -r name color description; do
  [ -n "$name" ] || continue
  count=$((count + 1))
  if $apply; then
    gh label create "$name" --repo "$repo" --color "$color" --description "$description" --force
  else
    printf 'would apply  %-24s #%s  %s\n' "$name" "$color" "$description"
  fi
done <<< "$entries"

if $apply; then
  echo "applied $count label(s) to $repo"
else
  echo "dry run: $count label(s) for $repo; pass --apply to apply"
fi
