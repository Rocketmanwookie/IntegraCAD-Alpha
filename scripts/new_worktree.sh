#!/bin/sh
# Create a git worktree for one parallel implementer, branched from main.
# Usage: scripts/new_worktree.sh <branch-name>
# Each parallel agent gets its own worktree so branches never collide in one checkout.
set -e
[ -n "$1" ] || { echo "usage: $0 <branch-name>" >&2; exit 2; }
ROOT="$(git rev-parse --show-toplevel)"
DIR="${ROOT}-$(echo "$1" | tr '/' '-')"
git -C "$ROOT" worktree add -b "$1" "$DIR" main
echo "$DIR"
