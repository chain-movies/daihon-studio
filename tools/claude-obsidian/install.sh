#!/usr/bin/env bash
# install.py への薄いラッパー（macOS / Linux 用。中身は Python なので Windows でも同じものが動く）
#   ./install.sh                    # 対話式
#   ./install.sh --help             # 引数一覧
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="$(command -v python3 || command -v python || true)"
if [ -z "$PY" ]; then
  echo "エラー: python3 が見つかりません。macOS なら 'xcode-select --install' で入ります。" >&2
  exit 1
fi
exec "$PY" "$DIR/install.py" "$@"
