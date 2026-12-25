#!/usr/bin/env bash
# クラウドセッション用ブートストラップ。
# Claude Code on the web の環境設定「Setup script」に貼ると、
# 新しいコンテナが立つたびに記憶ブリッジが入った状態で Claude が起動する。
#
# やること: 本体の取得 / クラウド用 config の作成 / フックの登録。
# やらないこと: 記憶リポジトリ(private)のクローン。トークンが無いので取得できない。
#   -> セッション開始時にフックが「add_repo で取得せよ」と指示を出す。
# コンテナ起動を止めないよう、失敗しても終了コード 0 で抜ける。

BRANCH="${CLAUDE_MEMORY_BRANCH:-main}"
SLUG="${CLAUDE_MEMORY_REPO:-chain-movies/claude-memory}"
SRC_REPO="${CLAUDE_MEMORY_SRC:-chain-movies/daihon-studio}"
RAW="https://raw.githubusercontent.com/${SRC_REPO}/${BRANCH}/tools/claude-obsidian/obsidian_memory.py"

HOME_DIR="${HOME:-/root}"
MEM="${HOME_DIR}/.claude/obsidian-memory"
REPO_DIR="${HOME_DIR}/claude-memory"
PY="$(command -v python3 || command -v python || true)"

if [ -z "$PY" ]; then
  echo "[claude-obsidian] python が無いためスキップしました" >&2
  exit 0
fi

mkdir -p "$MEM/state" || exit 0

if ! curl -fsSL --retry 3 --max-time 60 "$RAW" -o "$MEM/obsidian_memory.py"; then
  echo "[claude-obsidian] 本体の取得に失敗: $RAW" >&2
  exit 0
fi

"$PY" - "$MEM/config.json" "$REPO_DIR" "$SLUG" <<'PYEOF' || exit 0
import json, pathlib, sys
cfg_path, repo_dir, slug = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
cfg = {}
if cfg_path.exists():
    try:
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    except Exception:
        cfg = {}
cfg.update({
    "vault": repo_dir,          # クラウドでは記憶リポジトリ自体が Vault 相当
    "mode": "cloud",
    "root": "ClaudeCode",
    "sessions_dir": "Sessions",
    "projects_dir": "Projects",
    "redact": True,
})
cfg["daily_note"] = {"enabled": False}      # デイリーノートはローカル側だけの運用
cfg.setdefault("log", {"prompts": True, "files": True, "commands": True, "summary": True,
                       "max_prompt_chars": 1200, "max_command_chars": 300})
cfg.setdefault("recall", {"session_start": True, "per_prompt": True, "max_notes": 3,
                          "max_chars": 700, "min_score": 1.5})
cfg.setdefault("exclude", [".obsidian", ".trash", "Templates"])
cfg["git"] = {"enabled": True, "repo_dir": repo_dir, "github_repo": slug,
              "remote": "origin", "branch": "main", "subdir": "ClaudeCode",
              "pull_on_session_start": True, "push_on_session_end": True,
              "push_on_stop": True,   # コンテナが突然回収されても失わないため
              "user_name": "Claude Code", "user_email": "noreply@anthropic.com",
              "timeout": 120}
cfg_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("[claude-obsidian] config:", cfg_path)
PYEOF

"$PY" - "${HOME_DIR}/.claude/settings.json" "$PY" "$MEM/obsidian_memory.py" <<'PYEOF' || exit 0
import json, pathlib, shutil, sys
settings, py, script = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
settings.parent.mkdir(parents=True, exist_ok=True)
data = {}
if settings.exists():
    try:
        data = json.loads(settings.read_text(encoding="utf-8"))
        shutil.copy2(settings, str(settings) + ".bak")
    except Exception:
        print("[claude-obsidian] 既存 settings.json が読めないため中止", file=sys.stderr)
        raise SystemExit(0)
spec = [("SessionStart", None, "session-start", False, 60),
        ("UserPromptSubmit", None, "prompt", False, 20),
        ("PostToolUse", "Edit|Write|MultiEdit|NotebookEdit|Bash", "tool", True, 20),
        ("Stop", None, "stop", True, 60),
        ("SessionEnd", None, "session-end", False, 120)]
hooks = data.get("hooks", {})
for event, matcher, sub, is_async, timeout in spec:
    groups = hooks.get(event, [])
    for g in groups:
        g["hooks"] = [h for h in g.get("hooks", [])
                      if "obsidian_memory.py" not in " ".join(
                          [str(h.get("command", ""))] + [str(a) for a in (h.get("args") or [])])]
    groups = [g for g in groups if g.get("hooks")]
    entry = {"type": "command", "command": py, "args": [script, "hook", sub], "timeout": timeout}
    if is_async:
        entry["async"] = True
    group = {"hooks": [entry]}
    if matcher:
        group["matcher"] = matcher
    groups.append(group)
    hooks[event] = groups
data["hooks"] = hooks
settings.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("[claude-obsidian] hooks:", settings)
PYEOF

echo "[claude-obsidian] 準備完了（記憶リポジトリ ${SLUG} はセッション開始後に add_repo で取得）"
exit 0
