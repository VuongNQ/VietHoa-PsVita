#!/usr/bin/env bash
# Cài môi trường làm Việt hóa trên macOS (cũng chạy được trên Linux nếu đã có python3).
set -euo pipefail
cd "$(dirname "$0")/.."

if [[ "$(uname)" == "Darwin" ]]; then
  if ! command -v brew >/dev/null 2>&1; then
    echo "Chưa có Homebrew. Cài tại https://brew.sh rồi chạy lại script." >&2
    exit 1
  fi
  brew list python@3 >/dev/null 2>&1 || brew install python
  command -v xdelta3 >/dev/null 2>&1 || brew install xdelta
fi

python3 -c 'import sys; assert sys.version_info >= (3, 10), "Cần Python 3.10+"'
[[ -d .venv ]] || python3 -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate
pip install -q --upgrade pip
pip install -q -r requirements.txt
mkdir -p work dist
python -m pytest -q

cat <<MSG

Xong. Lần sau chỉ cần: source .venv/bin/activate
Việc thủ công còn lại:
  - Cài Vita3K bản macOS: https://vita3k.org (để giải mã .pkg)
  - Chép game đã giải mã vào work/<TITLEID>/original/ (xem docs/quy-trinh.md)
MSG
