#!/usr/bin/env bash
# One-shot bootstrap: clone or update ~/Personnel, then run install.sh.
#
# Usage:
#   bash bin/bootstrap.sh [--check|--dry-run|--uninstall]
#   curl -fsSL https://raw.githubusercontent.com/wwwnay/Personnel/main/bin/bootstrap.sh | bash

set -euo pipefail

REPO_URL="${PERSONNEL_REPO_URL:-https://github.com/wwwnay/Personnel.git}"
DEST="${PERSONNEL_HOME:-$HOME/Personnel}"

if [ -d "$DEST/.git" ]; then
  current_origin="$(git -C "$DEST" remote get-url origin 2>/dev/null || true)"
  case "$current_origin" in
    *wwwnay/Personnel*|"$REPO_URL") ;;
    *)
      echo "error: $DEST is a git repo, but its origin is not Personnel: $current_origin" >&2
      echo "       move it away or set PERSONNEL_HOME to another path." >&2
      exit 1
      ;;
  esac
  echo "==> Updating existing checkout: $DEST"
  git -C "$DEST" pull --ff-only
elif [ -e "$DEST" ]; then
  echo "error: $DEST exists but is not a git checkout; refusing to overwrite." >&2
  exit 1
else
  echo "==> Cloning $REPO_URL -> $DEST"
  git clone "$REPO_URL" "$DEST"
fi

exec bash "$DEST/bin/install.sh" "$@"

