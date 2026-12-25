#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Claude Code <-> Obsidian 記憶ブリッジ インストーラ（Windows / macOS / Linux 共通）

  python install.py                      # 対話式
  python install.py --vault "D:\\Obsidian\\MyVault" \
      --repo-dir "C:\\Users\\me\\claude-memory" --github-repo chain-movies/claude-memory
  python install.py --no-git             # このPCの中だけで完結（クラウド同期なし）
  python install.py --scope project      # このリポジトリだけに導入
  python install.py --uninstall          # フック設定を外す（ノートは残る）

PowerShell を使わないので、Windows でも PowerShell の実行ポリシーに左右されません。
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

IS_WINDOWS = os.name == "nt"
SRC = Path(__file__).resolve().parent
MARKER = "obsidian_memory.py"


def claude_dir(scope):
    return (Path.cwd() / ".claude") if scope == "project" else (Path.home() / ".claude")


def ask(prompt, default=""):
    suffix = " [%s]" % default if default else ""
    try:
        got = input("%s%s: " % (prompt, suffix)).strip().strip('"')
    except EOFError:
        got = ""
    return got or default


def expand(p):
    return str(Path(os.path.expanduser(str(p))).resolve()) if p else ""


# ---------------------------------------------------------------- settings
HOOK_SPEC = [
    ("SessionStart", None, "session-start", False, 60),
    ("UserPromptSubmit", None, "prompt", False, 20),
    ("PostToolUse", "Edit|Write|MultiEdit|NotebookEdit|Bash", "tool", True, 20),
    ("Stop", None, "stop", True, 60),
    ("SessionEnd", None, "session-end", False, 120),
]


def load_json(path):
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        raise SystemExit("既存の %s が JSON として読めません。中断します。" % path)


def save_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def strip_our_hooks(hooks):
    """このブリッジのフックだけ取り除く。他のフックには触らない。"""
    for event in list(hooks):
        groups = []
        for g in hooks[event]:
            g["hooks"] = [h for h in g.get("hooks", [])
                          if MARKER not in (str(h.get("command", "")) + " " + " ".join(
                              str(a) for a in (h.get("args") or [])))]
            if g["hooks"]:
                groups.append(g)
        if groups:
            hooks[event] = groups
        else:
            del hooks[event]
    return hooks


def install_hooks(settings_path, python_bin, script):
    data = load_json(settings_path)
    if settings_path.exists():
        shutil.copy2(settings_path, str(settings_path) + ".bak")
    hooks = strip_our_hooks(data.get("hooks", {}))
    for event, matcher, sub, is_async, timeout in HOOK_SPEC:
        entry = {"type": "command", "command": python_bin,
                 "args": [script, "hook", sub], "timeout": timeout}
        if is_async:
            entry["async"] = True
        group = {"hooks": [entry]}
        if matcher:
            group["matcher"] = matcher
        hooks.setdefault(event, []).append(group)
    data["hooks"] = hooks
    save_json(settings_path, data)
    print("フックを設定しました: %s" % settings_path)


# ---------------------------------------------------------------- git/link
def run(cmd, cwd=None):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, errors="replace")
        return r.returncode, ((r.stdout or "") + (r.stderr or "")).strip()
    except FileNotFoundError:
        return 127, "コマンドが見つかりません: %s" % cmd[0]


def ensure_clone(repo_dir, github_repo):
    repo_dir = Path(repo_dir)
    if (repo_dir / ".git").exists():
        print("記憶リポジトリは既にあります: %s" % repo_dir)
        return True
    if repo_dir.exists() and any(repo_dir.iterdir()):
        print("警告: %s が空でないのにリポジトリではありません。手動で確認してください。" % repo_dir)
        return False
    url = "https://github.com/%s.git" % github_repo
    print("クローンします: %s -> %s" % (url, repo_dir))
    repo_dir.parent.mkdir(parents=True, exist_ok=True)
    rc, out = run(["git", "clone", url, str(repo_dir)])
    if rc != 0:
        print("クローンに失敗しました。あとで手動で実行してください:\n  git clone %s \"%s\"\n%s"
              % (url, repo_dir, out[:500]))
        return False
    sub = repo_dir / "ClaudeCode"
    if not sub.exists():
        sub.mkdir(parents=True, exist_ok=True)
        (sub / ".gitkeep").write_text("", encoding="utf-8")
    return True


def link_into_vault(vault, repo_dir):
    """<Vault>/ClaudeCode を記憶リポジトリの ClaudeCode に向ける。

    Windows は管理者権限の要らないジャンクション(mklink /J)を使う。
    """
    target = Path(repo_dir) / "ClaudeCode"
    link = Path(vault) / "ClaudeCode"
    target.mkdir(parents=True, exist_ok=True)
    target_real = os.path.realpath(str(target))
    if link.exists() or link.is_symlink():
        if os.path.realpath(str(link)) == target_real:
            print("リンク済み: %s -> %s" % (link, target))
            return True
        print("警告: %s が既に存在します（記憶リポジトリを指していません）。" % link)
        print("      中身を %s に移してから、このフォルダを消して再実行してください。" % target)
        return False
    link.parent.mkdir(parents=True, exist_ok=True)
    if IS_WINDOWS:
        rc, out = run(["cmd", "/c", "mklink", "/J", str(link), str(target)])
        if rc != 0:
            print("ジャンクション作成に失敗: %s" % out[:300])
            return False
    else:
        try:
            link.symlink_to(target, target_is_directory=True)
        except Exception as e:
            print("シンボリックリンク作成に失敗: %r" % e)
            return False
    print("リンクしました: %s -> %s" % (link, target))
    return True


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("--vault", default="")
    ap.add_argument("--repo-dir", default="")
    ap.add_argument("--github-repo", default="")
    ap.add_argument("--scope", choices=["user", "project"], default="user")
    ap.add_argument("--no-git", action="store_true", help="クラウド同期なし（このPCだけで完結）")
    ap.add_argument("--uninstall", action="store_true")
    ap.add_argument("--non-interactive", action="store_true")
    args = ap.parse_args()

    target = claude_dir(args.scope)
    settings_path = target / "settings.json"

    if args.uninstall:
        if not settings_path.exists():
            print("設定ファイルがありません: %s" % settings_path)
            return
        data = load_json(settings_path)
        shutil.copy2(settings_path, str(settings_path) + ".bak")
        hooks = strip_our_hooks(data.get("hooks", {}))
        if hooks:
            data["hooks"] = hooks
        else:
            data.pop("hooks", None)
        save_json(settings_path, data)
        print("フック設定を削除しました: %s" % settings_path)
        print("（ノートと %s は残しています）" % (Path.home() / ".claude" / "obsidian-memory"))
        return

    vault = expand(args.vault) or (expand(ask("Obsidian Vault のフォルダパス")) if not args.non_interactive else "")
    if not vault or not Path(vault).is_dir():
        raise SystemExit("Vault フォルダが見つかりません: %s" % (vault or "(未指定)"))
    if not (Path(vault) / ".obsidian").is_dir():
        print("警告: %s に .obsidian がありません。Vault のルートか確認してください。" % vault)

    use_git = not args.no_git
    github_repo = args.github_repo
    repo_dir = expand(args.repo_dir)
    if use_git and not args.non_interactive:
        if not github_repo:
            github_repo = ask("記憶リポジトリ (owner/name、空ならクラウド同期なし)")
        if github_repo and not repo_dir:
            repo_dir = expand(ask("クローン先フォルダ", str(Path.home() / "claude-memory")))
    if not github_repo:
        use_git = False
    if use_git and not repo_dir:
        repo_dir = expand(Path.home() / "claude-memory")

    mem_home = Path.home() / ".claude" / "obsidian-memory"
    (mem_home / "state").mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC / "obsidian_memory.py", mem_home / "obsidian_memory.py")

    skills_dst = target / "skills" / "obsidian-memory"
    if skills_dst.exists():
        shutil.rmtree(skills_dst)
    shutil.copytree(SRC / "skills" / "obsidian-memory", skills_dst)
    (target / "commands").mkdir(parents=True, exist_ok=True)
    for md in (SRC / "commands").glob("*.md"):
        shutil.copy2(md, target / "commands" / md.name)
    print("本体とスキルを配置しました: %s" % mem_home)

    cfg_path = mem_home / "config.json"
    cfg = load_json(cfg_path) or json.loads((SRC / "config.example.json").read_text(encoding="utf-8"))
    cfg["vault"] = vault
    cfg["mode"] = "local"
    git_cfg = dict(cfg.get("git") or {})
    git_cfg.update({"enabled": bool(use_git), "repo_dir": repo_dir if use_git else "",
                    "github_repo": github_repo if use_git else "",
                    "remote": git_cfg.get("remote", "origin"),
                    "branch": git_cfg.get("branch", "main"),
                    "subdir": "ClaudeCode",
                    "pull_on_session_start": True, "push_on_session_end": True,
                    "push_on_stop": False,
                    "user_name": git_cfg.get("user_name", "Claude Code"),
                    "user_email": git_cfg.get("user_email", "noreply@anthropic.com"),
                    "timeout": git_cfg.get("timeout", 120)})
    cfg["git"] = git_cfg
    save_json(cfg_path, cfg)
    print("設定を書きました: %s" % cfg_path)

    if use_git:
        if ensure_clone(repo_dir, github_repo):
            link_into_vault(vault, repo_dir)
        else:
            print("クローンできていないため、Vault へのリンクは保留しました。")

    install_hooks(settings_path, sys.executable, str(mem_home / "obsidian_memory.py"))

    print("\n--- 動作確認 ---")
    rc, out = run([sys.executable, str(mem_home / "obsidian_memory.py"), "doctor"])
    print(out)
    print("\nセットアップ完了。Claude Code を起動し直すと記録が始まります。")


if __name__ == "__main__":
    main()
