#!/usr/bin/env bash
# Blocks private names in the files and in new commit messages of a public repository.
# Usage: PRIVATE_NAMES="<name 1>\n<name 2>" check_private_names.sh [<git revision range>]
#   PRIVATE_NAMES comes from the repository secret PRIVATE_NAMES (one name per line or
#   comma-separated). The names are never written to the repository or to the log.
#   A name also matches as the start of a word (for example with a genitive "s").
#   .github/private-names-ignore lists paths with third-party data (one git pathspec per line).
# Run it locally before a push: PRIVATE_NAMES='...' bash .github/scripts/check_private_names.sh
set -euo pipefail

range="${1:-}"

if [ "${REPO_PRIVATE:-false}" = "true" ]; then
  echo "Private repository: content check skipped."
  exit 0
fi
if [ -z "${PRIVATE_NAMES:-}" ]; then
  # Forks and Dependabot do not get secrets. Do not fail, only warn.
  echo "::warning::Secret PRIVATE_NAMES is not set: content check skipped."
  exit 0
fi

# Build one extended regex. Escape regex characters, ignore empty entries.
pattern=""
while IFS= read -r name; do
  name="$(printf '%s' "$name" | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//')"
  [ -z "$name" ] && continue
  esc="$(printf '%s' "$name" | sed -e 's/[][\.*^$+?(){}|/\\]/\\&/g')"
  pattern="${pattern:+$pattern|}$esc"
done < <(printf '%s\n' "$PRIVATE_NAMES" | tr ',' '\n')
if [ -z "$pattern" ]; then
  echo "::warning::Secret PRIVATE_NAMES is empty: content check skipped."
  exit 0
fi
regex="(^|[^[:alnum:]_])($pattern)"

excludes=()
if [ -f .github/private-names-ignore ]; then
  while IFS= read -r line; do
    line="${line%%#*}"
    line="$(printf '%s' "$line" | sed -e 's/[[:space:]]*$//')"
    [ -n "$line" ] && excludes+=(":(exclude)$line")
  done < .github/private-names-ignore
fi

bad=0
# Only print file and line number, never the line itself.
while IFS= read -r hit; do
  file="${hit%:*}"; line="${hit##*:}"
  echo "::error file=${file},line=${line}::A private name is in this file. Use the public name magibuilds."
  bad=1
done < <(git grep -I -i -n -E -e "$regex" -- . "${excludes[@]}" | cut -d: -f1,2 || true)

if [ -n "$range" ]; then
  while IFS= read -r sha; do
    if grep -q -i -E -e "$regex" <<< "$(git log -1 --format='%B' "$sha")"; then
      echo "::error::Commit ${sha:0:12}: the commit message contains a private name."
      bad=1
    fi
  done < <(git log --format='%H' "$range")
fi

if [ "$bad" -ne 0 ]; then
  echo "Replace the private name with magibuilds. Do not rewrite old history."
  exit 1
fi
echo "No private names found."
