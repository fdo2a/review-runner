#!/usr/bin/env bash
# Record an unfinished run before any chargeable call. A lost runner must not reset the counters.
set -euo pipefail
cd state
git config user.name github-actions
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
case "$1" in
  start)
    test ! -e in-progress || { echo "::error::Previous run did not save counters"; exit 1; }
    echo "$GITHUB_RUN_ID.$GITHUB_RUN_ATTEMPT" > in-progress
    git add in-progress
    ;;
  finish)
    test "$(cat in-progress)" = "$GITHUB_RUN_ID.$GITHUB_RUN_ATTEMPT"
    git rm -q in-progress
    git add -A -- cache
    ;;
  *) exit 1 ;;
esac
git commit -qm "ja $1 $GITHUB_RUN_ID"
git -c credential.helper= -c 'credential.helper=!gh auth git-credential' push origin HEAD:ja-state
