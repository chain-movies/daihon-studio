# Claude Code on the web の環境設定「Setup script」に貼る内容。
# 実体はリポジトリの tools/claude-obsidian/cloud-setup.sh（レビュー可能）。
# main を先に見て、まだマージされていなければ作業ブランチから取る。
set -u
BASE="https://raw.githubusercontent.com/chain-movies/daihon-studio"
REFS="main claude/claude-obsidian-integration-cb3ev9"
for ref in $REFS; do
  if curl -fsSL --retry 2 --max-time 60 \
      "$BASE/$ref/tools/claude-obsidian/cloud-setup.sh" \
      -o /tmp/claude-obsidian-setup.sh 2>/dev/null; then
    echo "[claude-obsidian] setup from $ref"
    CLAUDE_MEMORY_BRANCH="$ref" bash /tmp/claude-obsidian-setup.sh || true
    exit 0
  fi
done
echo "[claude-obsidian] セットアップスクリプトを取得できませんでした" >&2
exit 0
