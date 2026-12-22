# Claude Code on the web の「Setup script」に貼る内容（これ自体は数行）。
# 実体は下の cloud-setup.sh（リポジトリで管理・レビュー可能）。
set -u
RAW="https://raw.githubusercontent.com/chain-movies/daihon-studio/main/tools/claude-obsidian/cloud-setup.sh"
curl -fsSL --retry 3 --max-time 60 "$RAW" -o /tmp/claude-obsidian-setup.sh || exit 0
bash /tmp/claude-obsidian-setup.sh || true
exit 0
