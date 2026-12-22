# Claude Code ⇄ Obsidian 記憶ブリッジ

Claude Code でやった作業を **自動で Obsidian に記録**し、次に指示を出すときに
**Obsidian から過去の記憶をたどって**作業させるための仕組み。
ローカルの Claude Code と、クラウド（Claude Code on the web）の両方を同じ記憶につなぐ。

- 書く側: フックがセッションのたびに Markdown を書き出す
- 読む側: セッション開始時と、指示を出すたびに、関連する過去ノートを自動で読み込む
- 明示操作: `/recall`（思い出す）、`/remember`（覚えさせる）

Python 3.8+ の標準ライブラリと `git` だけで動く。Windows / macOS / Linux 共通。

---

## 1. 全体像

```
┌─ ローカル PC ──────────────┐        ┌─ クラウドのコンテナ ───────┐
│  Claude Code               │        │  Claude Code               │
│    ↓ フック                │        │    ↓ フック                │
│  Obsidian Vault            │        │  記憶リポジトリのクローン  │
│    └ ClaudeCode ─(リンク)─┐│        │    ↑↓ pull / push          │
│         ↓                 ││        └──────────┬─────────────────┘
│  記憶リポジトリのクローン ←┘│                   │
│         ↑↓ pull / push      │                   │
└─────────┬───────────────────┘                   │
          └──────→ GitHub の private リポジトリ ←─┘
```

ポイントは、Vault の `ClaudeCode` フォルダ自体を記憶リポジトリのクローンへのリンクにすること。
Obsidian から見れば普通のフォルダ、Git から見れば普通のリポジトリになる。
デイリーノートなど Vault の他のフォルダは GitHub には一切出ない。

## 2. できること

| タイミング | 起きること |
|---|---|
| セッション開始 | 記憶リポジトリを pull → プロジェクトノートと直近3セッションを自動で読み込む |
| 指示を出すたび | 指示文で Vault を全文検索し、関連ノート最大3件を自動で読み込む |
| ファイル編集 / コマンド実行 | 変更ファイルと実行コマンドを記録（APIキー等は伏字） |
| 応答の終わり | 最後の回答を「まとめ」として保存。クラウドでは都度 push |
| セッション終了 | プロジェクトノート・デイリーノートを更新し、記憶リポジトリへ push |
| `/recall 〜` | Obsidian を検索して該当ノートを読み込ませる |
| `/remember 〜` | 決定事項をプロジェクトノートに永続化（次回以降ずっと効く） |

## 3. Vault / リポジトリの構造

記憶リポジトリ（GitHub・private）:

```
claude-memory/
└── ClaudeCode/
    ├── Projects/daihon-studio.md   … 記憶の入口。前提・決定事項 + セッション履歴
    └── Sessions/2026-12/2026-12-22 1039 daihon-studio a1b2c3.md
```

Vault 側:

```
<Vault>/
├── ClaudeCode/   → 記憶リポジトリの ClaudeCode へのリンク（Windows はジャンクション）
└── Daily/2026-12-22.md   … ローカルのみ。GitHub には出ない
```

セッションノートには frontmatter（`type: claude-session`、`project`、`cwd`、`date`）が入る。
`<!-- claude-memory:auto-end ... -->` **より下に書いたものは自動更新で消えない**。
手書きのメモはそこに書く。

## 4. 導入

### 4-1. 記憶リポジトリを作る（最初に一度だけ）

GitHub で **private** リポジトリを作る。名前は何でもよいが以下では `claude-memory` とする。

1. https://github.com/new で `claude-memory` を **Private** で作成（README を付けて初期化）
2. クラウドからも使うなら、Claude の GitHub 連携にこのリポジトリへのアクセスを許可する
   （claude.ai → Settings → Connectors → GitHub の対象リポジトリに追加）

> 作業記録には案件名や判断理由が入る。**public リポジトリは絶対に使わないこと。**

### 4-2. ローカル（Windows / macOS）

```
git clone https://github.com/chain-movies/daihon-studio.git
cd daihon-studio/tools/claude-obsidian
python install.py
```

Vault のパス、記憶リポジトリ（`owner/name`）、クローン先を聞かれる。
非対話でやるなら:

```
python install.py --vault "D:\Obsidian\MyVault" --repo-dir "C:\Users\me\claude-memory" --github-repo chain-movies/claude-memory --non-interactive
```

やること:
1. `~/.claude/obsidian-memory/` に本体と設定を置く
2. 記憶リポジトリをクローンし、`<Vault>/ClaudeCode` をそこへリンクする
3. `~/.claude/settings.json` にフックを追記（既存設定は保持、`.bak` を作る）
4. スキルと `/recall` `/remember` を配置

インストール後、**Claude Code を起動し直す**と記録が始まる。確認:

```
python %USERPROFILE%\.claude\obsidian-memory\obsidian_memory.py doctor
```

クラウド同期を使わず、この PC の中だけで完結させたい場合は `--no-git` を付ける。

### 4-3. クラウド（Claude Code on the web）

クラウドのコンテナは毎回作り直されるので、環境の **Setup script** で毎回入れ直す。

1. このリポジトリの変更を `main` にマージする（Setup script が `main` の raw を取りに行くため）
2. claude.ai → Claude Code の環境設定 → Setup script に `cloud-bootstrap.sh` の中身を貼る
3. 以降のクラウドセッションでは、開始時に「記憶リポジトリを `add_repo` で取得せよ」という
   指示が Claude に渡る。Claude がそれに従ってクローンし、`sync pull` で過去の記憶を読む

リポジトリを取得する前に書かれた記録は退避先に溜まり、取得後の `sync push` で合流する。
取りこぼしはしない。

## 5. 使い方

普通に Claude Code を使うだけ。セッションを開くと前回までの文脈が入り、
指示を出すと関連ノートが自動で参照される。明示的にやるなら:

```
/recall 台本スタジオのPWAキャッシュ問題
/remember Premiere 連携は MCP Bridge 経由で確定。ffmpeg 直叩きはしない。
```

手動の同期:

```
python ~/.claude/obsidian-memory/obsidian_memory.py sync pull   # 取り込む
python ~/.claude/obsidian-memory/obsidian_memory.py sync push   # 押し出す
python ~/.claude/obsidian-memory/obsidian_memory.py sync both
```

## 6. 設定

`~/.claude/obsidian-memory/config.json`

| キー | 意味 |
|---|---|
| `vault` | ローカルでは Obsidian Vault のパス。クラウドでは記憶リポジトリのパス |
| `mode` | `local` / `cloud` |
| `log.*` | 何を記録するか。指示文やコマンドを残したくなければ `false` |
| `daily_note.*` | 既存のデイリーノート運用に合わせる（クラウドでは無効） |
| `recall.session_start` | セッション開始時の自動読み込み |
| `recall.per_prompt` | 指示のたびの自動検索。うるさければ `false` |
| `recall.max_notes` / `min_score` | 自動読み込みの件数としきい値 |
| `search_dirs` / `exclude` | 検索対象の限定・除外（`Private` など） |
| `redact` | APIキー等を伏字にする（既定 `true`） |
| `git.enabled` | クラウド同期の有無 |
| `git.repo_dir` / `github_repo` / `branch` | 記憶リポジトリのクローン先とリモート |
| `git.pull_on_session_start` / `push_on_session_end` / `push_on_stop` | 自動同期のタイミング |

変更したら Claude Code を起動し直す。

## 7. 競合と衝突

- セッションノートは「日時 + プロジェクト + セッションID」で一意なので衝突しない
- プロジェクトノートの「セッション履歴」など追記部分は、衝突しても相手側を採用し直してから
  自分の行を当て直す（両方の行が残る）。コンフリクトマーカーはノートに残さない
- どうしても自動解決できない場合は push を中止してログに残す。記録は失われない

## 8. プライバシーと注意

- ローカルだけで使う場合（`--no-git`）、記録は PC の外に一切出ない
- クラウド同期を有効にすると、**作業ログ（指示文・変更ファイル・判断理由）が
  GitHub の private リポジトリに保存される**。public リポジトリは使わないこと
- Vault の他のフォルダ（デイリーノート、個人のノート）は同期対象外
- APIキー・トークンらしき文字列は自動で伏字にするが完全ではない。
  秘密情報を Vault に入れない運用のほうが安全

## 9. 困ったとき

| 症状 | 対処 |
|---|---|
| ノートができない | `obsidian_memory.py doctor` で Vault パスとモードを確認 |
| 何も起きない | Claude Code を再起動したか / `claude --debug` でフックの実行ログを見る |
| 検索が古い | `obsidian_memory.py reindex` |
| クラウドで同期されない | `doctor` の「クローン」が未取得でないか。退避件数が出ていれば `sync push` |
| push が失敗する | 記憶リポジトリへの書き込み権限（クラウドなら `add_repo` の `access=push`）を確認 |
| 読み込みが多すぎる | `recall.max_notes` を減らす、`recall.per_prompt` を `false` に |
| エラーを調べたい | `~/.claude/obsidian-memory/obsidian-memory.log` |

フックは何が起きても終了コード 0 を返す設計なので、
このブリッジが壊れても Claude Code の動作は止まらない。

## 10. 外す

```
python install.py --uninstall      # フック設定だけ削除。ノートはそのまま残る
```
