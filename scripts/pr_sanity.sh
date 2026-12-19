#!/bin/sh
# Refuse a PR whose branch deletes more files than it should before it is merged.
# Usage: scripts/pr_sanity.sh <branch> [max-deletions=20]
# Exits non-zero if the branch deletes more than the limit relative to origin/main.
set -e
BRANCH="$1"; MAX="${2:-20}"
[ -n "$BRANCH" ] || { echo "usage: $0 <branch> [max-deletions]" >&2; exit 2; }
git fetch -q origin
DELETED=$(git diff --diff-filter=D --name-only "origin/main...origin/$BRANCH" | wc -l | tr -d ' ')
echo "branch=$BRANCH files_deleted_vs_main=$DELETED limit=$MAX"
if [ "$DELETED" -gt "$MAX" ]; then
    echo "REFUSED: branch deletes $DELETED files (limit $MAX). Inspect with: git diff --diff-filter=D --name-only origin/main...origin/$BRANCH" >&2
    exit 1
fi
