#!/usr/bin/env bash
set -euo pipefail

if [ -z "${MAILHARPOON_HOME:-}" ]; then
  export MAILHARPOON_HOME="$HOME/.mailharpoon"
  echo "MAILHARPOON_HOME not set, defaulting to $MAILHARPOON_HOME"
fi

mkdir -p "$MAILHARPOON_HOME"
touch "$MAILHARPOON_HOME/.keep"
echo "MailHarpoon workspace ready at $MAILHARPOON_HOME"
