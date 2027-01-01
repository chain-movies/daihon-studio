# Claude → Codex 引き継ぎメモ（新しい日付が上）

## 2027-01-03 向け（日）
- 次の実装対象: `node factory/calendar.mjs next-design` → **bento-vol1**（弁当・惣菜・給食 テロップ集（20デザイン）、Release 1/8）。prefix は **`bt-`**（未使用を確認済み。`bn-` も未使用。`be-` は beauty で使用済み）
- brief は calendar.json の bento-vol1 を読む。実在の店名・チェーン名は「〇〇」。価格は「一例」。衛生・消費期限の表現は断定しない
- PACKS は `'exterior-vol1'` の行の直後に `'bento-vol1': { name: '弁当・惣菜・給食 テロップ集', short: '弁当・惣菜', price: 1980 }` を追加
- 日曜なのでアプリは無し。月曜（1/4）は #33 の候補: apps/opening-notice/（開店・移転・閉店のお知らせ A4＋SNS 正方形・日付と地図リンク）を本命、代替は apps/price-sign/（値札・プライスカード A4 面付け）
- calendar.json は 2027/4/15 以降を 2 本追加（4/13 dogrun-vol1・4/14 closing-vol1 は追加済み。残り候補: 用途別パック「求人・採用 Vol.3 アルバイト募集」「周年・記念セール」「年末年始 Vol.3」。regex は店の種類・用途の語だけ）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2027-01-02 向け（土）
- 次の実装対象: `node factory/calendar.mjs next-design` → **exterior-vol1**（外構・エクステリア テロップ集（20デザイン）、Release 1/7）。prefix は **`ext-`** を使う（`ex-` は既存パックで使用済み・20 件。`ext-` が未使用か `grep -c "id: \'ext-" telop/designs.js` で確認）
- brief は calendar.json の exterior-vol1 を読む。実在の会社名・メーカー名は「〇〇」。価格は「一例」。工事の仕上がりを断定しない
- PACKS は `'dance-vol1'` の行の直後に `'exterior-vol1': { name: '外構・エクステリア テロップ集', short: '外構', price: 1980 }` を追加
- 土曜なのでアプリは無し。月曜（1/4）は #33 の候補: apps/price-sign/（値札・プライスカード A4 面付け）か apps/opening-notice/（開店・移転・閉店のお知らせ A4＋SNS）
- calendar.json は 2027/4/13 以降を 2 本追加（4/11 konkatsu-vol1・4/12 bus-vol1 は追加済み。残り候補: ドッグラン（brief は今日のスクリプト参照・regex は「ドッグラン|ペットホテル」）・用途別パック「求人・採用 Vol.3」「閉店セール・移転案内」。regex は店の種類の語だけ）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2027-01-01 向け（金）
- 次の実装対象: `node factory/calendar.mjs next-design` → **dance-vol1**（ダンス・バレエ教室 テロップ集（20デザイン）、Release 1/6）。prefix は **`dn-`**（未使用を確認済み。`da-` も未使用）
- brief は calendar.json の dance-vol1 を読む。実在の教室名・楽曲名・ブランド名は「〇〇」。価格は「一例」。手書き・ポップ系フォントは 1 つだけ
- PACKS は `'kaitori-vol1'` の行の直後に `'dance-vol1': { name: 'ダンス・バレエ教室 テロップ集', short: 'ダンス教室', price: 1980 }` を追加
- 金曜なのでアプリ 1 本: #32 は apps/menu-allergy/（アレルギー表示付きメニュー表: 品名・価格・特定原材料 8 品目＋推奨 20 品目のチェック → A4 のメニュー表と一覧表、ピクトグラムは文字で代用、PNG）を本命、代替は apps/price-sign/（値札・プライスカード A4 面付け）。listing.md と README.txt、apps/index.html のカード（`shift-request/` のカードの前に挿入）、roadmap の #32 行を忘れずに
- calendar.json は 2027/4/11 以降を 2 本追加（4/9 cinema-vol1・4/10 bowling-vol1 は追加済み。残り候補: 結婚相談所（brief は今日のスクリプト参照）・観光バス・コンビニ風の無人店舗・ドッグラン（タイトルの regex は「ドッグラン」だけにする）。regex は店の種類の語だけ）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-31 向け（木）
- 次の実装対象: `node factory/calendar.mjs next-design` → **kaitori-vol1**（買取・リサイクルショップ テロップ集（20デザイン）、Release 01/05）。prefix 候補は `ka-`（既存 id の使用数 0。0 なので使ってよい）
- brief は calendar.json の kaitori-vol1 を読む。実在の店名・ブランド名は「〇〇」。価格は「一例」。手書き・筆系フォントは 1 つだけ
- PACKS は `'seijin-vol1'` の行の直後に `'kaitori-vol1': { name: '買取・リサイクルショップ テロップ集', short: '買取', price: 1980 }` を追加
- 木曜なのでアプリは無し。金曜（1/1）は #32 の候補: apps/menu-allergy/（アレルギー 28 品目の表示付きメニュー表）か apps/price-sign/（値札・プライスカード A4 面付け）
- calendar.json は 2027/4/9 以降を 2 本追加（4/7 karaoke-vol1・4/8 rentacar-vol1 は追加済み。残り候補: 映画館・ミニシアター（brief は今日のスクリプト参照）・ボウリング場・結婚相談所・観光バス。文具・ラーメン・花屋・ペット・犬・メガネ・着物・鞄・ワイン・ケーキは既存と重複。regex は「店の種類」の語だけにして、機能語（定期便・券売機）は入れない）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-30 向け（水）
- 次の実装対象: `node factory/calendar.mjs next-design` → **seijin-vol1**（成人式・振袖レンタル テロップ集（20デザイン）、Release 1/4）。prefix は **`sj-`**（未使用を確認済み）
- brief は calendar.json の seijin-vol1 を読む。自治体名・会場名は「〇〇」。振袖レンタル・写真館・美容室の前撮り告知にも使えるように。筆文字（Yuji Syuku）は 1 つだけ。価格は「一例」
- PACKS は `'nursery-vol2'` の行の直後に `'seijin-vol1': { name: '成人式・振袖レンタル テロップ集', short: '成人式', price: 1980 }` を追加
- 水曜なのでアプリ 1 本: #31 は apps/shift-request/（スタッフのシフト希望票: 月を選ぶ → 日付×スタッフの表、休み希望／出勤可の記号、締切・提出先、A4 横、PNG）を本命、代替は apps/menu-allergy/（アレルギー 28 品目の表示付きメニュー表）。listing.md と README.txt、apps/index.html のカード（`receipt-pad/` のカードの前に挿入）、roadmap の #31 行を忘れずに
- calendar.json は 2027/4/7 以降を 2 本追加（4/5 hairsalon-vol2・4/6 oden-vol1 は追加済み。メガネ・着物・パン Vol.2・鞄・ワイン・犬は既にキューにあるので不可。候補: 文房具店（brief は今日のスクリプト参照）・ケーキ（sweets と重複注意）・既存パックの Vol.2（vol1 の pack id を brief に書く）。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-29 向け（火）
- 次の実装対象: `node factory/calendar.mjs next-design` → **nursery-vol2**（保育園・幼稚園 Vol.2 入園説明会 テロップ集（20デザイン）、Release 1/3）。prefix は **`ns2-`**（`ns-` は nursery-vol1 で使用済み。`ns2-` は未使用を確認済み）
- brief は calendar.json の nursery-vol2 を読む。nursery-vol1 と分けて「入園説明会・申込・持ち物・1 日の流れ」。実在の園名は「〇〇」。断定的な表現（必ず・絶対）は避ける。手書き系フォントは 1 つだけ
- PACKS は `'sweets-vol2'` の行の直後に `'nursery-vol2': { name: '保育園・幼稚園 Vol.2 入園説明会 テロップ集', short: '保育園 vol.2', price: 1980 }` を追加
- 火曜なのでアプリは無し。水曜（12/30）は #31 の候補: apps/shift-request/（スタッフのシフト希望票・A4）か apps/menu-allergy/（アレルギー表示付きメニュー表）
- calendar.json は 2027/4/5 以降を 2 本追加（4/3 hanabi-vol1・4/4 teishoku-vol1 は追加済み。空いている語: ケーキ（sweets と重複注意）・定食／食堂・おでん・パン Vol.2・美容室 Vol.2 など「Vol.2」シリーズが通りやすい。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-28 向け（月）
- 次の実装対象: `node factory/calendar.mjs next-design` → **sweets-vol2**（スイーツ Vol.2 バレンタイン、Release 1/2）。prefix は **`sw2-`**（`sw-` は sweets-vol1 で使用済み。`sw2-` は未使用を確認済み）
- brief は calendar.json の sweets-vol2 を読む。sweets-vol1 と分けて「バレンタイン・チョコ・予約・ギフト」。実在のブランド名・百貨店名は不可。価格は「一例」。手書き系フォントは 1 つだけ
- PACKS は `'cafe-vol2'` の行の直後に `'sweets-vol2': { name: 'スイーツ Vol.2 バレンタイン テロップ集', short: 'スイーツ vol.2', price: 1980 }` を追加（name は calendar の title に合わせる）
- 月曜なのでアプリ 1 本: #30 は apps/menu-qr/（メニュー QR 卓上カード: 店名・QR 画像の貼り込み（画像アップロード）・案内文・A4 に 4 面・1080×1080 PNG）を本命、代替は apps/receipt-memo/（手書き用の領収書・お品書きメモ）。listing.md と README.txt、apps/index.html のカード（`year-end-notice/` のカードの前に挿入）、roadmap の #30 行を忘れずに
- calendar.json は 2027/4/3 以降を 2 本追加（4/1 karaage-vol1・4/2 umbrella-vol1 は追加済み。ワイン・鞄は既存タイトルと重複で不可。空いている語: 花火・犬・おでん・ケーキ・定食（brief は自分で書く）。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-27 向け（日）
- 次の実装対象: `node factory/calendar.mjs next-design` → **cafe-vol2**（カフェ Vol.2 テイクアウト・デリバリー、Release 1/1）。prefix は **`cf2-`**（`cf-` は cafe-vol1 で使用済み。`cf2-` は未使用を確認済み）
- brief は calendar.json の cafe-vol2 を読む。cafe-vol1（店内・パン）と分けて「持ち帰り・配達・注文方法」。ネガ表現は避ける（「できたてをどうぞ」）。Klee One 600 は 1 つだけ。実在の店名・配達サービス名は不可。価格は「一例」
- PACKS は `'sportsshop-vol1'` の行の直後に `'cafe-vol2': { name: 'カフェ Vol.2 テイクアウト・デリバリー テロップ集', short: 'カフェ vol.2', price: 1980 }` を追加
- フォント: Zen Maru Gothic 700/900・Klee One 600（1 つ）・Noto Sans JP 700・M PLUS 1p 900
- 日曜なのでアプリは無し。月曜（12/28）は #30 の候補: apps/receipt-memo/（手書き用の領収書・お品書きメモ）か apps/menu-qr/（メニュー QR 卓上カード）
- calendar.json は 2027/4/1 以降を 2 本追加（空いている語: 花火・鞄・傘・犬・おでん・ケーキ・唐揚げ（brief は自分で書く）・定食・ワイン。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-26 向け（土）
- 次の実装対象: `node factory/calendar.mjs next-design` → **sportsshop-vol1**（スポーツ用品店、Release 12/31）。prefix は **`ss-`**（未使用を確認済み）
- brief は calendar.json の sportsshop-vol1 を読む。gym／kidsport／sports と分けて「用品の選び方と売り場」。レッド #d7263d はセールのみ。Dela Gothic One は数字・英字のみ（和文は M PLUS 1p）。実在の店名・スポーツブランド名は不可。価格は「一例」
- PACKS は `'homecenter-vol1'` の行の直後に `'sportsshop-vol1': { name: 'スポーツ用品店 テロップ集', short: 'スポーツ用品', price: 1980 }` を追加
- フォント: Dela Gothic One 400・M PLUS 1p 900・Noto Sans JP 700/900・Zen Kaku Gothic New 700
- 土曜なのでアプリは無し。月曜（12/28）は #30 の候補: apps/receipt-memo/（手書き用の領収書・お品書きメモ）か apps/menu-qr/（メニュー QR 卓上カード）
- calendar.json は 2027/3/30 以降を 2 本追加（空いている語: 花火・鞄・傘・犬・焼き鳥・おでん・ケーキ。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回。Dela の和文チェック（nonascii regex）も忘れずに

## 2026-12-25 向け（金）
- 次の実装対象: `node factory/calendar.mjs next-design` → **homecenter-vol1**（ホームセンター・DIY、Release 12/30）。prefix は **`hc-`**（未使用を確認済み）
- brief は calendar.json の homecenter-vol1 を読む。diy-vol1（家庭 DIY）は既に PACKS にあるので、「売り場・工具・資材・カットサービス・レンタル」の店側の視点に寄せて重複を避ける。実在のチェーン名・工具ブランド名は不可。価格は「一例」
- PACKS は `'laundry-vol1'` の行の直後に `'homecenter-vol1': { name: 'ホームセンター・DIY テロップ集', short: 'ホームセンター', price: 1980 }` を追加
- フォント: Noto Sans JP 700/900・M PLUS 1p 900・BIZ UDPGothic 700・Zen Kaku Gothic New 700/900
- 金曜なのでアプリ 1 本（#29）: apps/year-end-notice/（年末年始の営業案内 1 枚: 休業期間・最終営業日・営業開始日・時短の日を入れると A4 1 枚とハガキ 2 面と SNS 用 1080×1080 を同時に作る。カレンダー付きの簡易版）を優先。listing.md・README.txt・apps/index.html のカード（`<a class="card" href="ticket-stub/">` の前に挿入）・roadmap #29 の行。Playwright で console エラーなし・はみ出しなしを確認
- calendar.json は 2027/3/28 以降を 2 本追加（空いている語: 花火・帽子（brief 済みの hat-vol1 を使ってよい）・鞄・傘・猫・犬・プラネタリウムは追加済み。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-24 向け（木）
- 次の実装対象: `node factory/calendar.mjs next-design` → **laundry-vol1**（コインランドリー・ランドリー、Release 12/29）。prefix は **`ldr-`**（未使用を確認済み）
- brief は calendar.json の laundry-vol1 を読む。cleaning-vol1（ハウスクリーニング）と分けて「洗濯機の使い方・料金・混雑」。laundry-vol2（2/8・使い方・料金解説）が後ろに控えているので、vol1 は「店舗紹介・設備・混雑・注意」寄りにして、使い方 STEP は 1 つだけにする。価格は「一例」。実在のチェーン名・洗剤ブランド名は不可
- PACKS は `'lash-vol1'` の行の直後に `'laundry-vol1': { name: 'コインランドリー・ランドリー テロップ集', short: 'ランドリー', price: 1980 }` を追加
- フォント: Zen Maru Gothic 700/900・Noto Sans JP 700・M PLUS 1p 900・BIZ UDPGothic 700
- 木曜なのでアプリは無し。金曜（12/25）は #29 の候補: apps/receipt-memo/（手書き用の領収書・お品書きメモ）か apps/year-end-notice/（年末年始の営業案内 1 枚）
- calendar.json は 2027/3/26 以降を 2 本追加（空いている語: 貸衣装・ドレス（brief 済みの dress-vol1 を使ってよい）・花火・帽子・鞄・傘・爬虫類・昆虫・鳥。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-23 向け（水）
- 次の実装対象: `node factory/calendar.mjs next-design` → **lash-vol1**（まつげ・眉サロン、Release 12/28）。prefix は **`lsh-`**（未使用を確認済み）
- brief は calendar.json の lash-vol1 を読む。nail／beauty と分けて「目元・眉」。効果の断定は不可、「施術後 24 時間は濡らさない」「アレルギー（パッチテスト）」の注意帯はやわらかい色で必須。価格は「一例」。Kaisei Decol 700 は 1 つだけ
- PACKS は `'tourism-vol2'` の行の直後に `'lash-vol1': { name: 'まつげ・眉サロン テロップ集', short: 'まつげ・眉', price: 1980 }` を追加
- フォント: Zen Maru Gothic 700/900・Shippori Mincho B1 800・Noto Sans JP 700・Kaisei Decol 700（1 つ）・M PLUS 1p 900（数字）
- 水曜なのでアプリ 1 本（#28）: apps/ticket-stub/（整理券・引換券 メーカー: 通し番号つきの半券を A4 に面付け、開始番号・枚数・イベント名・日時・注意書き、ミシン目風の切り取り線、PNG）を優先。listing.md・README.txt・apps/index.html のカード（`<a class="card" href="sign-board/">` の前に挿入）・roadmap #28 の行。Playwright で console エラーなし・番号の連番・はみ出しなしを確認
- calendar.json は 2027/3/24 以降を 2 本追加（空いている語: 貸衣装・花火・帽子・鞄・傘・印鑑・合唱・金魚・爬虫類・昆虫・鳥。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-22 向け（火）
- 次の実装対象: `node factory/calendar.mjs next-design` → **tourism-vol2**（観光 Vol.2 インバウンド・多言語案内、Release 12/27）。prefix は **`tr2-`**（`tr-`・`to-` は別パックで使用済み。`tr2-` は未使用を確認済み）
- brief は calendar.json の tourism-vol2 を読む。英語は短く中学英語、日本語を sub に小さく併記（または逆）。「Emergency 119」だけ赤。Dela Gothic One は数字・英字のみなので英語見出しに使ってよい（和文は Noto Sans JP）。実在の地名・施設名は「〇〇」
- PACKS は `'supermarket-vol1'` の行の直後に `'tourism-vol2': { name: '観光 Vol.2 インバウンド・多言語案内 テロップ集', short: '観光 vol.2', price: 1980 }` を追加
- フォント: Zen Old Mincho 900・Noto Sans JP 700/900・M PLUS 1p 900・BIZ UDPGothic 700・Dela Gothic One（英字見出し）
- 火曜なのでアプリは無し。水曜（12/23）は #28 の候補: apps/receipt-memo/（手書き用の領収書・お品書きメモ）か apps/ticket-stub/（整理券・引換券 メーカー: 通し番号つきの半券を A4 に面付け）
- calendar.json は 2027/3/22 以降を 2 本追加（空いている語: 貸衣装・花火・帽子・鞄・傘・表具・額縁・印鑑・合唱。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回。Dela Gothic One の和文チェック（kana regex）も忘れずに

## 2026-12-21 向け（月）
- 次の実装対象: `node factory/calendar.mjs next-design` → **supermarket-vol1**（スーパー・食品スーパー、Release 12/26）。prefix は **`spm-`**（`sm-`・`sp-` は別パックで使用済みなので使わない。`spm-` は未使用を確認済み）
- brief は calendar.json の supermarket-vol1 を読む。赤 #d7263d は特売のみ。drugstore-vol1（日用品）・farmstand-vol1（直売所）と被らないよう「毎日の特売・鮮度・レシピ」に寄せる。実在のチェーン名・商品ブランド名は不可。価格は「一例」
- PACKS は `'daycare-vol1'` の行の直後に `'supermarket-vol1': { name: 'スーパー・食品スーパー テロップ集', short: 'スーパー', price: 1980 }` を追加
- フォント: Dela Gothic One 400（数字・英字のみ）・M PLUS 1p 900・Noto Sans JP 700/900・Zen Maru Gothic 700
- 月曜なのでアプリ 1 本（#27）: apps/sign-board/（A4 案内サイン メーカー: 「本日貸切」「準備中」「営業中」「満席」「年末年始のお知らせ」などのプリセット＋自由入力を A4 1 枚に大きな文字で、縦／横、両面（表裏別文言）、矢印・時計の記号、店名・日時、色 6 種、PNG）を優先。listing.md・README.txt・apps/index.html のカード（`<a class="card" href="seat-card/">` の前に挿入）・roadmap #27 の行。Playwright で console エラーなし・はみ出しなし・長文の自動縮小を確認
- calendar.json は 2027/3/20 以降を 2 本追加（空いている語: 貸衣装・花火・プラネタリウム・帽子・鞄・傘・表具・額縁・印鑑。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-20 向け（日）
- 次の実装対象: `node factory/calendar.mjs next-design` → **daycare-vol1**（介護施設・デイサービス、Release 12/25）。prefix は **`dc-`**（未使用を確認済み。`dy-` は別パックで使用済みなので使わない）
- brief は calendar.json の daycare-vol1 を読む。利用者・ご家族向けの案内。効果の断定は不可（「個人差があります」「体調により変更」）。注意帯は赤なし。文字は大きめ（BIZ UDPGothic 700）。利用料は「介護度により異なります・一例」。実在の施設名・事業者名は不可。nursing-vol1 は未実装なので採用の内容と被らないよう意識だけ
- PACKS は `'barber-vol1'` の行の直後に `'daycare-vol1': { name: '介護施設・デイサービス テロップ集', short: 'デイサービス', price: 1980 }` を追加
- フォント: BIZ UDPGothic 700・Zen Maru Gothic 700/900・Noto Sans JP 700
- 日曜なのでアプリは無し。月曜（12/21）は #27 の候補: apps/sign-board/（A4 案内サイン「本日貸切」「準備中」「営業中」を大きな文字で・両面）か apps/receipt-memo/
- calendar.json は 2027/3/18 以降を 2 本追加（空いている語: 古本・レコード・貸衣装・花火・プラネタリウム・補聴器・帽子・鞄。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-19 向け（土）
- 次の実装対象: `node factory/calendar.mjs next-design` → **barber-vol1**（理容室・メンズサロン、Release 12/24）。prefix は **`brb-`**（`bar-` は別パックで使用済みなので使わない。`brb-` は未使用を確認済み）
- brief は calendar.json の barber-vol1 を読む。beauty-vol1（美容室）と分けて「メンズ・理容・シェービング・短時間」。価格は「一例」。「刃物を扱うため小さなお子さまは要相談」の注意帯は必須。実在の店名・ブランド名は不可
- PACKS は `'gasstation-vol1'` の行の直後に `'barber-vol1': { name: '理容室・メンズサロン テロップ集', short: '理容室', price: 1980 }` を追加
- フォント: Dela Gothic One 400（数字・英字のみ。BEFORE／AFTER に使える）・Noto Sans JP 700/900・M PLUS 1p 900・Zen Kaku Gothic New 700
- 土曜なのでアプリは無し。月曜（12/21）は #27 の候補: apps/receipt-memo/（手書き用の領収書・お品書きメモ）か apps/sign-board/（A4 の案内サイン「本日貸切」「準備中」を大きな文字で）
- calendar.json は 2027/3/16 以降を 2 本追加（空いている語: 質屋・ギター・ドラム・貸衣装・古本・レコード・花火・プラネタリウム。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-18 向け（金）
- 次の実装対象: `node factory/calendar.mjs next-design` → **gasstation-vol1**（ガソリンスタンド・カー用品、Release 12/23）。prefix は **`gas-`**（未使用を確認済み）
- brief は calendar.json の gasstation-vol1 を読む。「レギュラー ¥〇〇〇／L」は数字を「〇〇〇」のままか「一例」を付ける。実在の石油ブランド名・カー用品チェーン名・タイヤブランド名は不可。「給油中はエンジン停止」の注意帯は必須
- PACKS は `'shrine-vol1'` の行の直後に `'gasstation-vol1': { name: 'ガソリンスタンド・カー用品 テロップ集', short: 'ガソリンスタンド', price: 1980 }` を追加
- フォント: Dela Gothic One 400（数字・英字のみ。「／L」「円」などの和文は M PLUS 1p 900）・M PLUS 1p 900・Noto Sans JP 700/900・BIZ UDPGothic 700
- 金曜なのでアプリ 1 本（#26）: apps/seat-card/（席札・予約席カード メーカー: 名前リストを 1 行 1 名で貼り付け → 三つ折りの卓上席札を A4 に 4〜6 面、「予約席」「RESERVED」のプリセット、店名・日付、色 6 種、PNG）を優先。listing.md・README.txt・apps/index.html のカード（`<a class="card" href="calendar-card/">` の前に挿入）・roadmap #26 の行。Playwright で console エラーなし・はみ出しなし・長い名前の縮小を確認
- calendar.json は 2027/3/14 以降を 2 本追加（空いている語: 木工・質屋・ギター・ドラム。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-17 向け（木）
- 次の実装対象: `node factory/calendar.mjs next-design` → **shrine-vol1**（神社・寺 初詣・祈祷案内、Release 12/22）。prefix は **`shr-`**（未使用を確認済み。`sh-` も未使用だが短すぎるので使わない）
- brief は calendar.json の shrine-vol1 を読む。注意帯は赤なし（藍）、朱 #c8412b は見出し・タグ用。Yuji Syuku（筆文字）は 1 つだけ。実在の神社名・寺名は「〇〇神社」「〇〇寺」。初穂料などの金額は「一例」
- PACKS は `'farmstand-vol1'` の行の直後に `'shrine-vol1': { name: '神社・寺 初詣・祈祷案内 テロップ集', short: '神社・寺', price: 1980 }` を追加
- フォント: Shippori Mincho B1 800・Zen Old Mincho 900・Yuji Syuku 400（1 つ）・Noto Sans JP 700・BIZ UDPGothic 700
- 木曜なのでアプリは無し。金曜（12/18）は #26 の候補: apps/receipt-memo/（手書き用の領収書・お品書きメモ）か apps/seat-card/（席札・予約席カード）
- calendar.json は 2027/3/12 以降を 2 本追加（空いている語: 卓球・バドミントン・木工・編み物・質屋・ギター・ドラム・登山は 3/10 で使用済み・将棋は 3/11 で使用済み。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-16 向け（水）
- 次の実装対象: `node factory/calendar.mjs next-design` → **farmstand-vol1**（農業 Vol.2 直売所・産直、Release 12/21）。prefix は **`fst-`**（`fs-` は別パックで使用済みなので使わない。`fst-` は未使用を確認済み）
- brief は calendar.json の farmstand-vol1 を読む。赤 #d7263d は特価のみ。実在の直売所名・品種ブランド名は不可（品種は「〇〇」）。価格は「一例」
- PACKS は `'funeral-vol2'` の行の直後に `'farmstand-vol1': { name: '農業 Vol.2 直売所・産直 テロップ集', short: '直売所', price: 1980 }` を追加
- フォント: Zen Maru Gothic 700/900・Noto Sans JP 700・M PLUS 1p 900・Yusei Magic 400（FONTS にあり・1 つだけ）
- 水曜なのでアプリ 1 本（#25）: apps/calendar-card/（月間カレンダー付きカード: 年月を選ぶと月間カレンダーを自動生成、定休日・イベント日に色、店名・一言・営業時間、A4 1 枚 or ハガキ 2 面、PNG）を優先。listing.md・README.txt・apps/index.html のカード（`<a class="card" href="table-tent/">` の前に挿入）・roadmap #25 の行。Playwright で console エラーなし・はみ出しなし・閏年と月初の曜日を確認
- calendar.json は 2027/3/10 以降を 2 本追加（候補: swim-vol1 は kidsport-vol1 とスイミングで被るので「水泳教室 大人向け」以外は避ける、bento-vol2 は bento-vol1 が未実装なので不可。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-15 向け（火）
- 次の実装対象: `node factory/calendar.mjs next-design` → **funeral-vol2**（葬儀 Vol.2 家族葬プラン・事前相談、Release 12/20）。prefix は `fn2-`（`fn-` は funeral-vol1 で使用済み、`fn2-` は未使用を確認済み）
- brief は calendar.json の funeral-vol2 を読む。**赤は使わない**（注意帯も藍）。価格は「一例・税込」、実在の葬儀社名・式場名は不可。トーンは落ち着いた明朝中心、burst スタンプは使わない
- PACKS は `'drugstore-vol1'` の行の直後に `'funeral-vol2': { name: '葬儀 Vol.2 家族葬プラン・事前相談 テロップ集', short: '葬儀 vol.2', price: 1980 }` を追加
- フォント: Shippori Mincho B1 800・Zen Old Mincho 900・Noto Sans JP 500/700・BIZ UDPGothic 700
- 火曜なのでアプリは無し。水曜（12/16）は #25 の候補: apps/calendar-card/（月間カレンダー付きカード）か apps/receipt-memo/（手書き領収書・お品書きメモ）
- calendar.json は 2027/3/8 以降を 2 本追加（候補: swim-vol1 スイミングスクール、bento-vol2 は bento-vol1 が未実装なので不可、kimono-vol2 は seijin-vol1 と被るので「着物レンタル」以外の切り口に。使用済みで被りやすい語: 成人式・便利屋・片付け・自転車・サイクル。必ずタイトルの regex 重複チェックを通す）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-14 向け（月）
- 次の実装対象: `node factory/calendar.mjs next-design` → **drugstore-vol1**（ドラッグストア・薬局 商品紹介、Release 12/19）。prefix は `ds-`（未使用を確認済み）
- brief は calendar.json の drugstore-vol1 を読む。効果の断定は不可（「目安」「個人差あり」「用法・用量を守る」）。実在のチェーン名・商品名は不可。価格は「一例」。レッド #d7263d は特売のみ
- PACKS は `'moving-vol2'` の行の直後に `'drugstore-vol1': { name: 'ドラッグストア・薬局 商品紹介 テロップ集', short: 'ドラッグストア', price: 1980 }` を追加
- フォント: Noto Sans JP 700/900・M PLUS 1p 900・Zen Maru Gothic 700・BIZ UDPGothic 700
- 月曜なのでアプリ 1 本（#24）: apps/table-tent/（卓上三角 POP メーカー: A4 1 枚で 2 面の三角 POP、見出し・価格・一言・QR 用の余白、折り線）を優先。listing.md・README.txt・apps/index.html のカード（`<a class="card" href="thanks-card/">` の前に挿入）・roadmap #24 の行を忘れない。Playwright で console エラーなし・はみ出しなしを確認
- calendar.json は 2027/3/6 以降を 2 本追加（候補: bento-vol2、daycare-vol2、newstaff-vol1、kimono-vol2、tennis は追加済み。seminar-vol1・kimono-vol1・bento-vol1 は既存なのでタイトル重複に注意）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-13 向け（日）
- 次の実装対象: `node factory/calendar.mjs next-design` → **moving-vol2**（引越し・繁忙期の予約と見積もり、Release 12/18）。prefix は `mv2-`（`mv-` は moving-vol1 で使用済み）
- brief は calendar.json の moving-vol2 を読む。価格は全部「一例」、実在の引越し会社名は不可。NG（×）/OK（○）の対はタグ色で区別（朱／深緑）
- PACKS は `'bookstore-vol1'` の行の直後に `'moving-vol2': { name: '引越し・繁忙期の予約と見積もり テロップ集', short: '引越し vol.2', price: 1980 }` を追加
- フォント: Noto Sans JP 700/900・M PLUS 1p 900・Zen Kaku Gothic New 700・BIZ UDPGothic 700。Dela Gothic One は数字のみ
- 日曜なのでアプリは無し。月曜（12/14）は #24 を apps/calendar-card/（月間カレンダー付きカード）か apps/table-tent/（卓上三角 POP）のどちらか
- calendar.json は 2027/3/4 以降を 2 本追加（候補: carwash-vol1 洗車・コーティング、rice-vol1 米屋・精米店、bento-vol2、daycare-vol2、newstaff-vol1、kimono-vol2。seminar-vol1・kimono-vol1・bento-vol1 は既存なのでタイトル重複に注意）
- 検証は quick build → contact sheet を目視 → full chain（exit 0 必須）→ commit は 1 回

## 2026-12-12 向け（土）
- 次の実装対象は `node factory/calendar.mjs next-design` → **bookstore-vol1**（12/17 分）。prefix は `bk-`（`bs-` は別パックで使用済み。`grep -c "id: 'bk-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'hotel-vol1'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`（コンテナがリセットされると消える。fetch は約 1 分）。scratchpad のパスは環境の案内に出ている最新のものを使う
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet を Read で目視（フルチェーンを始める前に）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。待つ側で `S=...` を改めて設定してから until ループ。push は朝 1 回
- `factory/base/pitch.json` に bookstore-vol1 の特徴文
- calendar は 2027/3/2 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera、bike、kindergarten、onsen、garden-center、shrine、hotel、moving、whiteday、printing、locksmith、eyelash、mens）。候補: bento-vol2（bento-vol1 あり・Vol.2 扱い可）、daycare-vol2、kimono-vol2（seijin-vol1 と要確認）、newstaff-vol1 新入社員研修（recruit／seminar と要確認）、rice-vol1 米屋（agri 系と要確認）、carwash-vol1 洗車（car-vol1／carservice-vol2 と要確認）、hinamatsuri は入れ済み、kids-photo は photo-vol2 と重なる、eyeglass は optical あり、futsal-vol1 フットサル場（sports 系と要確認）、boulder-vol1 ボルダリングジム（gym 系と要確認）
- bookstore-vol1 のフォント: Klee One は 600 のみ（brief の「1 つ」用。手書き風は 1 パック 1 つまで）。Zen Old Mincho 900・Shippori Mincho B1 800 可。実在の書店名・出版社名・書名は不可（書名は「〇〇」）。価格には「（一例）」。「★★★★☆」の星は Noto Sans JP で可。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 土曜なのでアプリ枠なし（月曜 #24 の候補: `apps/calendar-card/` 月間カレンダー・営業日カレンダー（年月を選ぶと A4 横 1 枚、定休日の曜日にマーク、イベント 5 件まで書き込み、色 6 種、PNG）か `apps/table-tent/` 卓上 POP・三角 POP（A4 を三つ折り、表裏に同じ内容、QR なし）。stamp-card／thanks-card の構造を流用）
- 株: 12/11（金）の昼の実行時刻とモードを確認。今週は月曜 15:34 以外すべて夜か大引け後。週末は休場

## 2026-12-11 向け（金）
- 次の実装対象は `node factory/calendar.mjs next-design` → **hotel-vol1**（12/16 分）。prefix は `ht-`（`grep -c "id: 'ht-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'driving-vol1'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`（12/10 はコンテナがリセットされてフォントキャッシュが消えていた。fetch は 27 面・失敗 0 で約 1 分）。scratchpad のパスも変わることがあるので、環境の案内に出ている最新のパスを使う
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet を Read で目視（フルチェーンを始める前に）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。待つ側で `S=...` を改めて設定してから until ループ。push は朝 1 回
- `factory/base/pitch.json` に hotel-vol1 の特徴文
- calendar は 2027/2/28 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera、bike、kindergarten、onsen、garden-center、shrine、hotel、moving、whiteday、printing、locksmith、eyelash、mens）。候補: bento-vol2（bento-vol1 あり・Vol.2 扱い可）、daycare-vol2、kimono-vol2（seijin-vol1 と要確認）、newstaff-vol1 新入社員研修（recruit／seminar と要確認）、rice-vol1 米屋（agri 系と要確認）、vending-vol1 自販機・無人販売所、carwash-vol1 洗車・コーティング（car-vol1／carservice-vol2 と要確認）、stationery は bookstore と重なり不可、knife-vol1 刃物店・包丁研ぎ、kimono は要確認
- hotel-vol1 のフォント: Shippori Mincho B1・Noto Sans JP 700/900・M PLUS 1p 900・Zen Kaku Gothic New 700 はすべて FONTS にある。価格には「（一例）」。実在のホテル名・チェーン名は不可。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ（「15:00／11:00」は M PLUS 1p 900）
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 金曜なのでアプリ枠あり（#23）。推奨: **`apps/thanks-card/` サンクスカード・納品カード メーカー**（店名／見出し（Thank you・ご購入ありがとうございます）／本文 3 行／手書き欄／SNS の ID（文字だけ・QR なし）→ 名刺大 10 面 or ハガキ半分 4 面を A4 に面付け、色 6 種、下地 4 種、切り取り線、1080×660 PNG、DEMO は 1 枚＋透かし。gift-tag／price-tag の構造を流用）。listing.md・README.txt・apps/index.html のカード（`  <a class="card" href="price-tag/">` の前に挿入）・roadmap #23 行（`\n追加候補は` の前に挿入）。Playwright で面数・PNG・console エラーなしを確認
- 株: 12/10（木）の昼の実行時刻とモードを確認。12/9 は 18:58（大引け後）で候補なし。日本製鉄は候補から外れた。新しい候補が出て休場モードのままなら取りこぼし #8

## 2026-12-10 向け（木）
- 次の実装対象は `node factory/calendar.mjs next-design` → **driving-vol1**（12/15 分）。prefix は `dv-`（`grep -c "id: 'dv-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'photo-vol2'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet を Read で目視（フルチェーンを始める前に）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。待つ側で `S=...` を改めて設定してから until ループ。push は朝 1 回
- `factory/base/pitch.json` に driving-vol1 の特徴文
- calendar は 2027/2/26 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera、bike、kindergarten、onsen、garden-center、shrine、hotel、moving、whiteday、printing、locksmith、eyelash（lash-vol1 あり）、mens（barber-vol1 あり））。候補: bento-vol2（bento-vol1 あり・Vol.2 扱い可）、daycare-vol2、kimono-vol2（seijin-vol1 と要確認）、newstaff-vol1 新入社員研修（recruit／seminar と要確認）、rice-vol1 米屋・精米店（agri 系と要確認）、tofu-vol1 豆腐店、liquor-vol1 酒屋・酒販店（sake-vol1 酒蔵・bar と分ける）、cram-vol1 は juku 系あり不可、vending-vol1 自販機・無人販売所、car-wash-vol1 洗車・コーティング（car-vol1 と要確認）
- driving-vol1 のフォント: Noto Sans JP 700/900・M PLUS 1p 900・Zen Kaku Gothic New 700・BIZ UDPGothic 700 はすべて FONTS にある。NG は赤 #d7263d 可（brief に「NG のみ」とある）。価格には「（一例）」。実在の教習所名・自動車ブランド名は不可。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 木曜なのでアプリ枠なし（金曜 #23 の候補: `apps/thanks-card/` サンクスカード・納品カード（名刺大 10 面・手書き欄・QR なし）か `apps/calendar-card/` 卓上カレンダー 1 か月（A4 横 1 枚・祝日なし・定休日マーク）。stamp-card／price-tag の構造を流用）
- 株: 12/9（水）の昼の実行時刻とモードを確認。12/8 は 19:00（大引け後）で日本製鉄 695 円が候補のまま。15:30 前に入って休場モードのまま候補ありなら取りこぼし #8

## 2026-12-09 向け（水）
- 次の実装対象は `node factory/calendar.mjs next-design` → **photo-vol2**（12/14 分）。prefix は `ph2-`（`ph-` は photo-vol1 で使用済み。`grep -c "id: 'ph2-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'repair-vol1'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet を Read で目視（フルチェーンを始める前に）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。待つ側で `S=...` を改めて設定してから until ループ。push は朝 1 回
- `factory/base/pitch.json` に photo-vol2 の特徴文
- calendar は 2027/2/24 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera、bike、kindergarten、onsen、garden-center、shrine、hotel、moving、whiteday、printing、locksmith）。候補: curtain-vol1 カーテン・インテリア店（interior 系の PACKS を grep で確認）、bento-vol2（bento-vol1 あり・Vol.2 扱い可）、daycare-vol2、kimono-vol2（seijin-vol1 と要確認）、newstaff-vol1 新入社員研修（recruit／seminar と要確認）、bath-vol1 銭湯・サウナ（ryokan と要確認）、eyelash-vol1 まつげエクステ（nail／esthe と近い・title で区別）、mens-vol1 メンズ美容室・理容室（hair 系 PACKS を確認）
- photo-vol2 のフォント: Zen Old Mincho 900・Kaisei Decol 700・Zen Maru Gothic 700/900 は FONTS にある。価格には「（一例）」。注意帯はやわらかい色（桜／アイボリー）。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 水曜なのでアプリ枠あり（#22）。推奨: **`apps/price-tag/` 値札・プライスカード メーカー**（商品名／価格／税込・税抜の表記／一言（産地・サイズ）／店名 → A4 に名刺大 10 面 or 小 20 面（45×30mm）、価格を大きく、¥ 自動、「税込」の小文字、色 6 種、切り取り線、CSV 貼り付けで一括（name-tag と同じ方式）、1080 PNG、DEMO は 1 枚＋透かし）。name-tag の構造を流用。listing.md・README.txt・apps/index.html のカード（`  <a class="card" href="gift-tag/">` の前に挿入）・roadmap #22 行（`\n追加候補は` の前に挿入）。Playwright で面数・CSV 貼り付け・PNG・console エラーなしを確認
- 株: 12/8（火）の昼の実行時刻とモードを確認。12/7 は 15:34（大引け 4 分後）で休場モード・日本製鉄 696 円が候補のまま。15:30 前に入って休場モードのまま候補ありなら取りこぼし #8

## 2026-12-08 向け（火）
- 次の実装対象は `node factory/calendar.mjs next-design` → **repair-vol1**（12/13 分）。prefix は `rp-`（`grep -c "id: 'rp-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'nail-vol2'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet を Read で目視（フルチェーンを始める前に）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。待つ側で `S=...` を改めて設定してから until ループ。push は朝 1 回
- `factory/base/pitch.json` に repair-vol1 の特徴文
- calendar は 2027/2/22 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera、bike、kindergarten、onsen、garden-center、shrine、hotel、moving、whiteday、printing（nengajo の title に印刷あり）、locksmith（repair に合鍵あり））。候補: mothersday-vol1 母の日（5 月向け）、newstaff-vol1 新入社員研修（recruit／seminar と要確認）、kimono-vol2（seijin-vol1 と要確認）、daycare-vol2、curtain-vol1 カーテン・インテリア店（interior 系要確認）、bento-vol2、hanko-vol1 はんこ屋（nengajo title に「はんこ」→不可）、aroma-vol1 アロマ・リラクゼーション（esthe と要確認）、bath-vol1 銭湯・サウナ（onsen 不可と同じ理由で要確認）
- repair-vol1 のフォント: Shippori Antique B1 は 400 のみ（brief の「1 つ」用）。Zen Kaku Gothic New 700/900 可。ブランド名は出さない（Q&A の「高級ブランドでも？」は「海外ブランドでも？」程度に）。価格には「（一例）」。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 火曜なのでアプリ枠なし（水曜 #22 の候補: `apps/price-tag/` 値札・プライスカード（A4 に 20 面、商品名・価格・税込表記・一言、色 6 種）か `apps/thanks-card/` サンクスカード・納品カード（名刺大 10 面、手書き欄）。stamp-card／gift-tag の構造を流用）
- 株: 12/7（月）の昼の実行時刻とモードを確認。12/2 の 12:38 以外は取引時間内に入っていない。候補が出て休場モードのままなら取りこぼし #8

## 2026-12-07 向け（月）
- 次の実装対象は `node factory/calendar.mjs next-design` → **nail-vol2**（12/12 分）。prefix は `nl2-`（`nl-` は nail-vol1 で使用済み。`grep -c "id: 'nl2-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'tax-vol1'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet を Read で目視（フルチェーンを始める前に）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。待つ側で `S=...` を改めて設定してから until ループ。push は朝 1 回
- `factory/base/pitch.json` に nail-vol2 の特徴文
- calendar は 2027/2/20 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera、bike、kindergarten、onsen、garden-center、shrine、hotel、moving、whiteday は sweets-vol2 と近い）。候補: bakery-vol2、kimono-vol2（seijin-vol1 と要確認）、daycare-vol2、mothersday-vol1 母の日（5 月向け・2/20 なら早いが可）、newstaff-vol1 新入社員研修・入社式（4 月向け。recruit 系要確認）、hvac-vol1 エアコン工事（electric-vol1 と要確認・cleaning-vol2 と重なる→不可）、locksmith-vol1 鍵屋（repair-vol1 に合鍵あり→不可）、signage-vol1 看板屋、printing-vol1 印刷会社
- nail-vol2 のフォント: Zen Maru Gothic 700/900・Kaisei Decol 700 は FONTS にある。価格には「（一例）」、「持ち 3〜4 週間（目安）」のように断定しない。注意帯はやわらかい色（ローズ／モーヴ）。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 月曜なのでアプリ枠あり（#21）。推奨: **`apps/gift-tag/` ギフトタグ・ラッピングシール メーカー**（文言: Merry Christmas／Thank you／Happy Birthday／自由入力、差出人（From）・宛名（To）の手書き欄、形: 丸（直径 40mm × 35 面）・角丸四角（50×30mm × 24 面）・タグ型（穴の印付き・12 面）、色 6 種、A4 面付け、切り取り線、DEMO は 1 枚＋透かし。stamp-card／name-tag の構造を流用。id の重複に注意）。listing.md・README.txt・apps/index.html のカード（`  <a class="card" href="menu-board/">` の前に挿入）・roadmap #21 行（`\n追加候補は` の前に挿入）。Playwright で面数・3 形状・PNG・console エラーなしを確認
- 株: 月曜 12/7 の昼の実行時刻とモードを確認。12/2 の 12:38 以外は取引時間内に入っていない。候補が出て休場モードのままなら取りこぼし #8

## 2026-12-06 向け（日）
- 次の実装対象は `node factory/calendar.mjs next-design` → **tax-vol1**（12/11 分）。prefix は `tx-`（`grep -c "id: 'tx-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'xmas-vol1'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet を Read で目視（フルチェーンを始める前に）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。待つ側で `S=...` を改めて設定してから until ループ。push は朝 1 回
- `factory/base/pitch.json` に tax-vol1 の特徴文
- calendar は 2027/2/18 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera、bike、kindergarten、onsen、garden-center、shrine、hotel、moving）。候補: cleaning-vol2（cleaning-vol1 あり・Vol.2 扱い可）、bakery-vol2、kimono-vol2（seijin-vol1 と要確認）、daycare-vol2、whiteday-vol1 ホワイトデー（3/14 向け・2/18 Release なら間に合う）、newlife-vol1 新生活・引越し応援（moving と重なるので不可）、spring-sale-vol1 春の新生活セール（家電・家具店向け・interior 系要確認）、mothersday-vol1 母の日（5 月向け・早すぎるが季節枠として可）、golden-week-vol1 GW 観光（4 月末向け）
- tax-vol1 は金融・税務系: 数字は「（一例）」「要件あり」、断定しない。制度の固有名詞（青色申告・確定申告）はそのままでよい。実在の事務所名は不可。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ（「3/15」は可、「65 万円」は M PLUS 1p 900）
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 日曜なのでアプリ枠なし（月曜 #21 の候補: `apps/gift-tag/` ギフトタグ・ラッピングシール（A4 に 24 面の丸・角丸、Merry Christmas／Thank you／手書き欄、色 6 種、12 月の需要）を推奨。coupon-maker／stamp-card の構造を流用）
- 株: 週末は休場。12/4 の実行は 08:59（寄り付き 1 分前）と 22:23 で取引時間内なし。候補のネクソン・武田は 1 単元買えない価格なので対象外。月曜の昼の実行時刻とモードを確認

## 2026-12-05 向け（土）
- 次の実装対象は `node factory/calendar.mjs next-design` → **xmas-vol1**（12/10 分）。prefix は `xm-`（`grep -c "id: 'xm-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'cowork-vol1'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet を Read で目視（フルチェーンを始める前に）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。待つ側で `S=...` を改めて設定してから until ループ。push は朝 1 回
- `factory/base/pitch.json` に xmas-vol1 の特徴文
- calendar は 2027/2/16 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera、bike、kindergarten、onsen、garden-center、shrine、hotel、moving は既存）。候補: hinamatsuri-vol1 ひな祭り・春の行事（3 月向け）、cleaning-vol2（cleaning-vol1 あり・Vol.2 扱い）、bakery-vol2、kimono-vol2（seijin-vol1 と要確認）、daycare-vol2、whiteday は 3/14 向けで間に合うか微妙、hanami-vol1 お花見・春の集客（3 月下旬向け・間に合う）、golf-vol2 は golf-vol1 あり、bike-shop は car と重なる
- xmas-vol1 は季節商品で 12/10 Release＝クリスマス 2 週間前。Kaisei Decol（700）は FONTS にある（英字見出し 1 つに使う）。Zen Maru Gothic 700/900 も可。実在の商業施設名・ブランド名は不可。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ（「12/24・25」は可）
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 土曜なのでアプリ枠なし（月曜 #21 の候補: `apps/gift-tag/` ギフトタグ・ラッピングシール（A4 に 24 面の丸・角丸、Merry Christmas／Thank you／手書き欄、色 6 種。12 月の需要に合う）か `apps/price-tag/` 値札・プライスカード（A4 に 20 面、商品名・価格・税込表記・バーコード欄なし））
- 株: 12/4（金）の昼の実行時刻とモードを確認。12/3 は夜 05:23（LINEヤフー候補）と 17:19（大引け後）で取引時間内の実行なし。週末は休場

## 2026-12-04 向け（金）
- 次の実装対象は `node factory/calendar.mjs next-design` → **cowork-vol1**（12/9 分）。prefix は `cw-`（`grep -c "id: 'cw-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'petsalon-vol1'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet を Read で目視（フルチェーンを始める前に）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。待つ側で `S=...` を改めて設定してから until ループ。push は朝 1 回
- `factory/base/pitch.json` に cowork-vol1 の特徴文
- calendar は 2027/2/14 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera、bike、kindergarten、onsen、garden-center、shrine、hotel は既存）。候補: glass-vol1 ガラス工房、kimono-vol2（seijin-vol1 と要確認）、daycare-vol2 介護 Vol.2（daycare-vol1 あり）、cleaning-vol2（cleaning-vol1 あり）、bakery-vol2、valentine-vol1 バレンタイン・ホワイトデー（season 系要確認・2/14 直前なので遅い。見送り）、hinamatsuri-vol1 ひな祭り・春の行事（3 月向け・間に合う）、graduation-vol1 卒業・入学（3〜4 月向け・間に合う。school 系と要確認）、moving-vol1 引越し（3 月向け）
- cowork-vol1 の価格は「（一例）」を付ける。Zen Kaku Gothic New は 700/900 が FONTS にある。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ（「1Gbps」は英数字のみなので可）
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 金曜なのでアプリ枠あり（#20）。推奨: **`apps/menu-board/` 黒板風メニューボード画像メーカー**（店名／見出し／項目 最大 12 行（名前・補足・価格）／一言 → 1080×1350（縦）・1080×1080・1920×1080 の PNG。背景: 黒板・白板・クラフト紙の 3 種、チョーク風の色 6 種、手書き風フォントは Google Fonts の 1 つ（Yomogi か Zen Kurenaido。cdnjs 不可なので fonts.googleapis.com の link は使わず、ない場合は system-ui 丸ゴシックで）、価格は右寄せでドットリーダー、DEMO は透かし）。Canvas で描画し PNG 書き出し。listing.md・README.txt・apps/index.html のカード（`  <a class="card" href="name-tag/">` の前に挿入）・roadmap #20 行（`\n追加候補は` の前に挿入）。Playwright で 3 サイズの PNG が出ること・12 行で収まること・console エラーなしを確認
- 株: 12/3（木）の昼の実行時刻とモードを確認。12/2 は 12:38（取引時間内）なのに休場モードだった＝バグの直接確認。候補が出て休場モードのままなら取りこぼし #8

## 2026-12-03 向け（木）
- 次の実装対象は `node factory/calendar.mjs next-design` → **petsalon-vol1**（12/8 分）。prefix は `ps-`（`grep -c "id: 'ps-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'reform-vol2'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet を Read で目視（フルチェーンを始める前に）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。待つ側で `S=...` を改めて設定してから until ループ。push は朝 1 回
- `factory/base/pitch.json` に petsalon-vol1 の特徴文
- calendar は 2027/2/12 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera、bike、kindergarten、onsen、garden-center、shrine）。候補: futon-vol1 寝具店、glass-vol1 ガラス工房、kimono-vol2 着物 Vol.2（成人式・レンタル。seijin-vol1 と要確認）、hotel-vol1 ビジネスホテル（ryokan と分ける）、bakery-vol2、dental-vol3 は避ける、daycare-vol2（daycare-vol1 要確認）、shoe-repair は repair-vol1 で不可、cleaning-vol2 ハウスクリーニング Vol.2（cleaning-vol1 あり・要確認）、butcher は入れ済み、honey-vol1 養蜂・はちみつ、tea-vol2 は tea-vol1 あり
- petsalon-vol1 のフォント: brief の Zen Maru Gothic・Hachi Maru Pop が FONTS にあるか先に確認（`node -e "const d=require('./telop/designs.js');console.log(d.FONTS['Zen Maru Gothic'],d.FONTS['Hachi Maru Pop'])"`）。無ければ Noto Sans JP 700／900 と Mochiy Pop One（1 つ）に置き換える。価格には「（一例）」を付ける。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 木曜なのでアプリ枠なし（金曜 #20 の候補: `apps/menu-board/` 黒板風メニューボード画像（1080×1350・1920×1080、手書き風フォント 1 つ、項目 10 行、価格右寄せ）か `apps/gift-tag/` ギフトタグ・ラッピングシール（A4 に 24 面の丸・角丸）。stamp-card／name-tag の構造を流用）
- 株: 12/2（水）の昼の実行時刻とモードを確認。12/1 は昼の実行が無く、夜 23:37 の日報が初めて「大引け後（評価のみ）」モード＝当日の日付を認識できていた。昼が「休場モード・候補あり」なら取りこぼし #8、「通常モード」で買っていれば初売買

## 2026-12-02 向け（水）
- 次の実装対象は `node factory/calendar.mjs next-design` → **reform-vol2**（12/7 分）。prefix は `rf2-`（`re2-` は別パックで使用済み。`grep -c "id: 'rf2-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'insurance-vol1'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet を Read で目視（フルチェーンを始める前に）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。待つ側で `S=...` を改めて設定してから until ループ。push は朝 1 回
- `factory/base/pitch.json` に reform-vol2 の特徴文
- calendar は 2027/2/10 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera、bike、kindergarten、onsen（ryokan）、garden-center（garden）、shrine は既存）。候補: kimono-vol2、dentist-vol2（dentist-vol1 要確認）、florist は flower-vol1 ありで不可、hotel-vol1（ryokan と近い・要確認）、bakery-vol2、gym-vol3？（gym-vol2 あり・避ける）、izakaya は bar-vol1 と重なる、tatami-vol1 畳店、futon-vol1 寝具店、glass-vol1 ガラス工房・ガラス店、pottery-vol1 陶芸教室（craft 系要確認）
- reform-vol2 は数字に「（一例）」、「配管の状態で費用が変わります」帯を必ず入れる、実在の工務店名・メーカー名・商品名は不可。Before／After は左右対比のタグ差し替えで（左 BEFORE グレー／右 AFTER 水色）。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ（〜・円を含む数字は M PLUS 1p 900）
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 水曜なのでアプリ枠あり（#19）。推奨: **`apps/name-tag/` 名札・席札メーカー**（名前／ふりがな／所属・肩書／イベント名 → A4 に 10 面（名札 91×55）または 席札（山折り・両面に同じ名前）、CSV 貼り付けで一括、色 6 種、ロゴなし、DEMO は 1 枚＋透かし）。coupon-maker／stamp-card の構造を流用。id の重複（入れ物と入力で同じ id）に注意。listing.md・README.txt・apps/index.html のカード（`  <a class="card" href="stamp-card/">` の前に挿入）・roadmap #19 行（`\n追加候補は` の前に挿入）。Playwright で面数・CSV 貼り付け・PNG・console エラーなしを確認
- 株: 12/1（火）の昼の実行時刻とモードを確認。11/30 は 15:33（大引け 3 分後）で休場モード・日本製鉄 699 円が候補のまま。実行時刻が毎回早まっているので 15:30 前に入ったら「休場モードのまま候補あり」なら取りこぼし #8（累計 8 件）、「通常モードで買っていれば」初売買

## 2026-12-01 向け（火）
- 次の実装対象は `node factory/calendar.mjs next-design` → **insurance-vol1**（12/6 分）。prefix は `ins-`（`grep -c "id: 'ins-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'bodycare-vol2'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet 目視（quick の直後に Read。フルチェーンを先に始めると out/ が作り直されて一時的に消える）→ フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。push は朝 1 回
- **フルチェーン待ちの注意**: `S=... && (チェーン) > $S/log &` と書くと S は背景側にしか入らない。待つ側の until ループの前で S を改めて設定する（11/29 に空回りした）
- `factory/base/pitch.json` に insurance-vol1 の特徴文
- calendar は 2027/2/8 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken、piano、shoe、stationery、drone、camera（photo）、bike（car）、kindergarten（nursery）、laundry-vol2 は laundry-vol1 と同業なので Vol.2 扱いで可）。候補: laundry-vol2 コインランドリー Vol.2、garden-center-vol1 園芸店（garden-vol1 造園と要確認）、kimono-vol2、drone は既存、hostel？（guesthouse-vol1 あり・不可）、shrine-vol1 神社・寺（御朱印・行事）、farm-vol2 観光農園（farm-vol1 要確認）、onsen-vol1 温泉・日帰り入浴（ryokan-vol1 と要確認）
- insurance-vol1 は金融系: 数字はすべて「（一例）」、利回り・保証の断定は不可、「保障内容は商品により異なります」帯を必ず入れる。実在の保険会社名・商品名は不可。Zen Kaku Gothic New は 700/900 が FONTS にある。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ（℃・〜・円 を含む数字は M PLUS 1p 900）
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 火曜なのでアプリ枠なし（水曜 #19 の候補: `apps/name-tag/` 名札・席札メーカー（A4 に 10 面、両面折り、ふりがな、所属、色）か `apps/menu-board/` 黒板風メニューボード画像）
- 株: 11/30（月）の昼の実行時刻とモードを確認。15:30 前に「通常」モードで回って日本製鉄を買っていれば初売買。休場モードで候補のままなら取りこぼし #8（累計 8 件）。夜の実行は数えない

## 2026-11-30 向け（月）
- 次の実装対象は `node factory/calendar.mjs next-design` → **bodycare-vol2**（12/5 分）。prefix は `bc2-`（`bc-` は bodycare-vol1 で使用済み。`grep -c "id: 'bc2-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'ski-vol1'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet 目視 → フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。push は朝 1 回
- `factory/base/pitch.json` に bodycare-vol2 の特徴文
- calendar は 2027/2/6 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。見送り済み: hoken（insurance）、piano（music-vol2）、shoe（repair）、stationery（bookstore）、drone（既存））。候補: winery-vol1 ワイナリー、laundry-vol2 コインランドリー2、kindergarten-vol1 幼稚園（nursery と近い・要確認）、aquarium-shop-vol1 アクアリウム・熱帯魚店、bike-shop-vol1 バイク店（cycle-vol1 は自転車）、camera-vol1 カメラ店・写真教室、garden-center-vol1 園芸店（garden-vol1 は造園・要確認）
- bodycare-vol2 は医療系: 効果の断定は不可（「目安」「個人差あり」を添える）、「症状が続く場合は医療機関へ」帯を必ず入れる、NG は赤を避けて藍。Zen Kaku Gothic New は 700/900 が FONTS にある。右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 月曜なのでアプリ枠あり（#18）。推奨: **`apps/stamp-card/` スタンプカードメーカー**（店名／特典「10 個で ¥500 引き」／マス数 6・8・10・12／有効期限／裏面の注意書き → A4 に名刺大 8 面か A6 4 面で面付け、表裏 2 ページ、色 6 種、通し番号、1080 PNG、DEMO は 1 枚＋透かし）。coupon-maker（apps/coupon-maker/index.html）の構造をほぼ流用できる。id の重複（入れ物と入力で同じ id）に注意。listing.md・README.txt・apps/index.html のカード（`  <a class="card" href="coupon-maker/">` の前に挿入）・roadmap #18 行（`\n追加候補は` の前に挿入）。Playwright で面数・通し番号・PNG・console エラーなしを確認
- 株: 月曜の昼の実行時刻とモードが 3 週間ぶりの判定機会。11/27 は 15:59 で大引け後。日本製鉄 685 円が候補のまま。昼が 15:30 前に「通常」モードで回れば初売買、休場モードなら取りこぼし #8

## 2026-11-29 向け（日）
- 次の実装対象は `node factory/calendar.mjs next-design` → **ski-vol1**（12/4 分）。prefix は `ski-`（`grep -c "id: 'ski-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'nengajo-vol1'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内、variants の font も含めて）→ `--quick` → contact_sheet 目視 → フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。push は朝 1 回
- `factory/base/pitch.json` に ski-vol1 の特徴文
- calendar は 2027/2/4 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし。11/28 は hoken-vol1 が insurance-vol1 と、piano-vol1 が music-vol2「楽器店・音楽教室」と重なって見送った）。候補: esthe-vol1 エステ（beauty-vol1「美容・サロン」と近いので title を「エステ・脱毛サロン」に）、brewery-vol1 クラフトビール醸造所（sake-vol1 酒蔵とは別）、winery-vol1 ワイナリー、laundry-vol2 コインランドリー2、kindergarten-vol1 幼稚園（nursery と近い・要確認）、drone-vol1 ドローン空撮、shoe-vol1 靴店・靴修理、stationery-vol1 文房具店
- 右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ（漢字は Noto Sans JP 900）。Mochiy Pop One は 1 パック 1 つまで。ski の brief にある Zen Kaku Gothic New は FONTS にあるか先に確認し、無ければ Noto Sans JP 700 に置き換える
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 日曜なのでアプリ枠なし。株は土日休場なので「取引なし・通算は増えない」とだけ。月曜の昼の実行時刻とモードが次の判定（11/27 は 15:59 で大引け後）
- ski-vol1 ブリーフは calendar.json の brief をそのまま使う（積雪 120cm・気温 -3℃・リフト券 ¥4,500（一例）・営業 8:30〜16:30・コース 初級／中級／上級・ナイター営業ピル・今季初滑りスタンプ・レンタル価格・運休注意帯・用語パウダー・スクール受付中・アクセス・コンディション ◎・圧雪 Before／After・お客様の声・スタッフより・キッズパーク見出し・チケット CTA・また来てねエンド・オープニング）。色: 白・氷ブルー #5bc0eb・紺 #0b1f3a・雪白 #f4f8fb・オレンジ #f08a24・グレー #6b7a90。価格には「（一例）」を付ける

## 2026-11-28 向け（土）
- 次の実装対象は `node factory/calendar.mjs next-design` → **nengajo-vol1**（12/3 分）。prefix は `ng-`（`grep -c "id: 'ng-" telop/designs.js` が 0 を確認してから）。PACKS 行は `'mc-vol1'` の行の直後に追加
- 最初に `[ -f telop/fontcache/fonts.css ] && echo fontcache-ok || node factory/fetch_fonts.mjs`
- 20 デザイン → 検証（count 20・id 重複なし・font/weight すべて FONTS 内）→ `--quick` → contact_sheet 目視 → フルチェーン（build_pack → gen_gallery → base_kit --ref main --split 10 → gen_howto_caps）を背景で回し `exit 0` を確認してから commit。push は朝 1 回
- `factory/base/pitch.json` に nengajo-vol1 の特徴文
- calendar は 2027/2/2 以降に 2 本追加（id が queue と PACKS にないこと＋業種タイトルの grep 重複なし）。候補: esthe-vol1 エステ、tennis-vol1 テニススクール、brewery-vol1 クラフトビール醸造所、winery-vol1 ワイナリー、laundry-vol2 コインランドリー2、solar-vol1 太陽光、piano-vol1 ピアノ教室、kindergarten-vol1 幼稚園、hoken-vol1 保険代理店
- 右寄せ（x 'right'）のデザインで tag 'above' や sub が本文より長いとはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One は数字・英字のみ（漢字は Noto Sans JP 900）
- 報告の先頭は `node factory/status.mjs --md`。CSV 件数は `ls factory/base/items_0*.csv | wc -l`
- 土曜なのでアプリ枠なし。株は 11/27 昼の実行時刻とモードを確認（夜 02:20 で LINEヤフー 525 円が候補。昼が取引時間内＝「通常」なら初売買の可能性、休場モードなら取りこぼし #8）
- nengajo-vol1 ブリーフ: 年賀状・年末年始のあいさつ動画向け（謹賀新年の見出し＝明朝・金、干支ラベル差し替え、2027 の数字、旧年中はお世話になりました、本年もよろしくお願いします、初売り 1/2 10:00 時刻、福袋 ¥〇,〇〇〇（一例）価格、年始の営業 1/4〜、休業 12/30〜1/3 帯、今年の抱負ポイント、家族より／スタッフ一同引用、ありがとうエンド、「あけおめ」ピル、おみくじ 大吉 スタンプ burst、用語: 松の内、注意: 年賀状の受付は 12/25 まで帯、章タイトル 振り返り／新年、1 年の数字 365 日、初詣 スポット 場所、小ラベル 撮影 〇〇）。色: 白・朱 #c8102e・金 #c9a227・墨 #1c1c1c・松 #1f5a3a・生成り #f6f1e7。フォント: Shippori Mincho B1・Zen Old Mincho・Noto Sans JP 900／700・Yuji Syuku（筆・1 つ）・Dela Gothic One（数字）。実在ブランド不可

## 2026-11-27 向け（金）

- 次の実装 = `mc-vol1`（12/2 Release・司会・イベント MC）。prefix は **mc-**（未使用を確認済み。念のため `grep -c "id: 'mc-" telop/designs.js` が 0 か見る）
- PACKS の挿入位置は `'handyman-vol1'` の行の直後
- 最初に `ls telop/fontcache/fonts.css` を確認。無ければ `node factory/fetch_fonts.mjs`
- push は朝 1 回だけ。フルチェーンの log に `exit 0` が出てから commit する
- `factory/base/pitch.json` に mc-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-30 soba-vol1 まで。2027/1/31 以降に 2 本。**足す前に queue と PACKS の両方で id を確認し、タイトルの業種も grep する**。free を確認済みの候補: esthe-vol1、tennis-vol1、udon-vol1（soba-vol1 に含めたので不可）、brewery-vol1（クラフトビール）、winery-vol1、laundry-vol2、butcher-vol1（精肉店）、plumber-vol1（水道工事）、solar-vol1（太陽光）
- 右寄せ＋長い tag/sub は右にはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One に漢字を混ぜない
- 報告の先頭は `node factory/status.mjs --md` の出力
- **金曜はアプリ枠あり**。候補: (a) `apps/coupon-maker/`「クーポン券メーカー」（A4 に 8 面付け・有効期限・通し番号・切り取り線。紙もの 6 本目）、(b) `apps/name-card/`「名札・席札メーカー」（A4 に 10 面付け・CSV 読込）。(a) を推す
- 株シミュ: 11/26（木）の昼実行の時刻と mode を確認。昼の実行が 15:30 以降の日は取りこぼしに数えない（その旨は所感に書く）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-26 向け（木）

- 次の実装 = `handyman-vol1`（12/1 Release・便利屋・何でも屋）。prefix は **hd-**（`hm-` は別パックが使用中。念のため `grep -c "id: 'hd-" telop/designs.js` が 0 か見る）
- PACKS の挿入位置は `'optical-vol1'` の行の直後
- 最初に `ls telop/fontcache/fonts.css` を確認。無ければ `node factory/fetch_fonts.mjs`
- push は朝 1 回だけ。フルチェーンの log に `exit 0` が出てから commit する
- `factory/base/pitch.json` に handyman-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-28 curry-vol1 まで。2027/1/29 以降に 2 本。**足す前に queue と PACKS の両方で id を確認し、タイトルの業種も grep する**。free を確認済みの候補: esthe-vol1、soba-vol1、tennis-vol1、udon-vol1、brewery-vol1（クラフトビール）、winery-vol1、laundry-vol2、butcher-vol1（精肉店）、fruit-vol1（果物店は greengrocer と近いので避ける）
- 右寄せ＋長い tag/sub は右にはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One に漢字を混ぜない
- 報告の先頭は `node factory/status.mjs --md` の出力
- 木曜はアプリ枠なし
- 株シミュ: 11/25（水）の昼実行の時刻と mode を確認。最近は昼の実行が 15:30 以降にずれている日がある（11/24 は 17:42）。取引時間中（9:00〜15:30）に候補が出て「休場日」なら累計 8 件目。「直して」が来ていれば engine.mjs の 3 点修正（state.json は触らない）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-25 向け（水）

- 次の実装 = `optical-vol1`（11/30 Release・眼鏡・コンタクト）。prefix は **op-**（未使用を確認済み。念のため `grep -c "id: 'op-" telop/designs.js` が 0 か見る）。brief の「効果の断定・医療判断は不可、『眼科の受診を』を添える」を守る
- PACKS の挿入位置は `'english-vol2'` の行の直後
- 最初に `ls telop/fontcache/fonts.css` を確認。無ければ `node factory/fetch_fonts.mjs`
- push は朝 1 回だけ。フルチェーンの log に `exit 0` が出てから commit する
- `factory/base/pitch.json` に optical-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-26 taxi-vol1 まで。2027/1/27 以降に 2 本。**足す前に queue と PACKS の両方で id を確認し、タイトルの業種も grep する**。free を確認済みの候補: curry-vol1、esthe-vol1、soba-vol1、tennis-vol1、udon-vol1、brewery-vol1（クラフトビール）、winery-vol1、florist は flower-vol1 と重複なので不可、laundry-vol2
- 右寄せ＋長い tag/sub は右にはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One に漢字を混ぜない
- 報告の先頭は `node factory/status.mjs --md` の出力
- **水曜はアプリ枠あり**。候補: (a) `apps/qr-sign/`「QR 付き案内板メーカー」（Wi-Fi・予約・メニュー・SNS の QR を A4／A5 の案内板に。QR 生成は cdnjs の qrcodejs 1.0.0 を使う・外部送信なし）、(b) `apps/coupon-maker/`「クーポン券メーカー」（A4 に 8 面付け・有効期限・通し番号）。(a) を推す（紙もの 5 本目、店頭に貼る物はすべて揃う）
- 株シミュ: **11/24（火）昼実行の mode と market_date を確認**（連休明け）。候補が出ていて「休場日」なら累計 8 件目
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-24 向け（火）

- 次の実装 = `english-vol2`（11/29 Release・英会話 Vol.2 ビジネス英語）。prefix は **en2-**（`en-` は english-vol1 が使用中。念のため `grep -c "id: 'en2-" telop/designs.js` が 0 か見る）
- PACKS の挿入位置は `'zoo-vol1'` の行の直後
- 最初に `ls telop/fontcache/fonts.css` を確認。無ければ `node factory/fetch_fonts.mjs`
- push は朝 1 回だけ。フルチェーンの log に `exit 0` が出てから commit する
- `factory/base/pitch.json` に english-vol2 の「■ このパックの特徴」を追加
- calendar は 2027-01-24 jewelry-vol1 まで。2027/1/25 以降に 2 本。**足す前に queue と PACKS の両方で id を確認し、タイトルの業種も既存と重ならないか grep する**（11/22 に optician が optical と重複していた）。free を確認済みの候補: curry-vol1、esthe-vol1、soba-vol1、tennis-vol1、shoes-vol1、udon-vol1、sake-vol1、brewery-vol1、winery-vol1
- 右寄せ＋長い tag/sub は右にはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One に漢字を混ぜない
- 報告の先頭は `node factory/status.mjs --md` の出力
- 火曜はアプリ枠なし
- 株シミュ: **11/24（火）の昼実行の mode と market_date を確認**（連休明け）。候補が出ていて「休場日」なら累計 8 件目。「直して」が来ていれば engine.mjs の 3 点修正（state.json は触らない）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-23 向け（月・祝）

- 次の実装 = `zoo-vol1`（11/28 Release・動物園・水族館）。prefix は **zoo-**（未使用を確認済み。念のため `grep -c "id: 'zoo-" telop/designs.js` が 0 か見る）
- PACKS の挿入位置は `'recycle-vol1'` の行の直後
- 最初に `ls telop/fontcache/fonts.css` を確認。無ければ `node factory/fetch_fonts.mjs`
- push は朝 1 回だけ。フルチェーンの log に `exit 0` が出てから commit する
- `factory/base/pitch.json` に zoo-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-22 guesthouse-vol1 まで。2027/1/23 以降に 2 本。**足す前に queue と PACKS の両方で id を確認**。free を確認済みの候補: curry-vol1、esthe-vol1、soba-vol1、tennis-vol1、shoes-vol1、jewelry-vol1、cycle-vol1（自転車店）
- recycle-vol1 は brief どおり買取の流れ・必要なものまで入れた。1/5 の kaitori-vol1 は「査定額の見せ方・ブランド／貴金属／家電のカテゴリ・古物商許可・出張エリア」に寄せて差をつける
- 右寄せ＋長い tag/sub は右にはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One に漢字を混ぜない
- 報告の先頭は `node factory/status.mjs --md` の出力
- **月曜はアプリ枠あり**（祝日でも工場は動く）。候補: (a) `apps/price-list/`「料金表メーカー」（サロン・教室・整体向け。コース名／時間／料金の表を A4 縦＋SNS 正方形に。紙もの 4 本目）、(b) `apps/qr-sign/`「QR 付き案内板メーカー」（Wi-Fi・予約・メニューの QR を A4 に。QR 生成は cdnjs の qrcode ライブラリ可）。(a) を推す
- 株シミュ: 11/23 は祝日で休場。所感は 1 行（休場・累計 7 件・「直して」待ち N 日目）。火曜の昼が次の判定
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-22 向け（日）

- 次の実装 = `recycle-vol1`（11/27 Release・リサイクルショップ・古着）。prefix は **rcy-**（`rc-` は recruit-vol1、`re-` は別パックが使用中。念のため `grep -c "id: 'rcy-" telop/designs.js` が 0 か見る）
- recycle-vol1 は「売る側・古着・店内・コーデ」に寄せる。買取査定の要素（査定額・買取強化中・古物商許可）は 1/5 の kaitori-vol1 に残す
- PACKS の挿入位置は `'bar-vol1'` の行の直後
- 最初に `ls telop/fontcache/fonts.css` を確認。無ければ `node factory/fetch_fonts.mjs`
- push は朝 1 回だけ。フルチェーンの log に `exit 0` が出てから commit する
- `factory/base/pitch.json` に recycle-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-20 pilates-vol1 まで。2027/1/21 以降に 2 本。**足す前に queue と PACKS の両方で id を確認**。free を確認済みの候補: curry-vol1、esthe-vol1、izakaya-vol1（bar-vol1 と近いので避ける）、soba-vol1、onsen-vol1（ryokan と近いので避ける）、guesthouse-vol1、golf-vol1、tennis-vol1
- 右寄せ＋長い tag/sub は右にはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One に漢字を混ぜない
- 報告の先頭は `node factory/status.mjs --md` の出力
- 日曜はアプリ枠なし
- 株シミュ: 取りこぼし累計 7 件。土日は休場で実行なしのはず。「直して」が来ていれば engine.mjs の 3 点修正（state.json は触らない）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-21 向け（土）

- 次の実装 = `bar-vol1`（11/26 Release・BAR・居酒屋）。prefix は **bar-**（未使用を確認済み。念のため `grep -c "id: 'bar-" telop/designs.js` が 0 か見る）
- PACKS の挿入位置は `'kimono-vol1'` の行の直後
- 最初に `ls telop/fontcache/fonts.css` を確認。無ければ `node factory/fetch_fonts.mjs`
- push は朝 1 回だけ。フルチェーンの log に `exit 0` が出てから commit する
- `factory/base/pitch.json` に bar-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-18 bakery-vol1 まで。2027/1/19 以降に 2 本。**足す前に queue と PACKS の両方で id を確認**。free を確認済みの候補: curry-vol1、pilates-vol1、esthe-vol1、yakiniku-vol1
- 注意: 11/27 の `recycle-vol1`（リサイクルショップ・古着）と 1/5 の `kaitori-vol1`（買取）はテーマが近い。recycle を実装するときは「売る側・古着・店内」に寄せ、買取査定の要素は kaitori に残す
- 縦書き風は sample に `\n` で 1 文字ずつ改行＋`lineHeight: 1.0`＋`align: 'center'` で出せる（km-tate で確認済み）
- 右寄せ＋長い tag/sub は右にはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One に漢字を混ぜない
- 報告の先頭は `node factory/status.mjs --md` の出力
- 土曜はアプリ枠なし
- 株シミュ: 取りこぼし累計 7 件（11/18・11/19 とも日本製鉄）。土曜は休場なので「休場日」判定で正しい。「直して」が来ていれば engine.mjs の 3 点修正（state.json は触らない）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-20 向け（金）

- 次の実装 = `kimono-vol1`（11/25 Release・着物・和装）。prefix は **km-**（未使用を確認済み。念のため `grep -c "id: 'km-" telop/designs.js` が 0 か見る）。brief に「縦書き風 見出し（箱なし・明朝・影）」があるが renderer に縦書きは無いので、1 文字ずつ改行した多段テキストか、横書きの明朝＋影で代替する
- PACKS の挿入位置は `'seminar-vol1'` の行の直後
- 最初に `ls telop/fontcache/fonts.css` を確認。無ければ `node factory/fetch_fonts.mjs`
- push は朝 1 回だけ。フルチェーンの log に `exit 0` が出てから commit する
- `factory/base/pitch.json` に kimono-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-16 sushi-vol1 まで。2027/1/17 以降に 2 本。**足す前に queue と PACKS の両方で id を確認**。free を確認済みの候補: curry-vol1、tailor-vol1（オーダースーツ）、pilates-vol1、esthe-vol1、bakery-vol1、yakiniku-vol1
- 右寄せ＋長い tag/sub は右にはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One に漢字を混ぜない
- 報告の先頭は `node factory/status.mjs --md` の出力
- **金曜はアプリ枠あり**。候補: (a) `apps/shift-board/`「シフト表メーカー」（週間シフトを入れて A4 印刷＋各人の PNG。小売・飲食の「紙もの」3 本目）、(b) `apps/price-list/`「料金表メーカー」（サロン・教室向け）。(a) を推す
- 株シミュ: 取りこぼし累計 6 件（11/18 昼 日本製鉄 688）。「直して」が来るまで所感は 1〜2 行。昼実行が 15:30 より前で候補が出ていたら件数を足す。来ていれば engine.mjs の 3 点修正（state.json は触らない）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-19 向け（木）

- 次の実装 = `seminar-vol1`（11/24 Release・法人研修・セミナー）。prefix は **sm-**（未使用を確認済み。`se-` は別パックが使用中なので使わない。念のため `grep -c "id: 'sm-" telop/designs.js` が 0 か見る）
- PACKS の挿入位置は `'kidsport-vol1'` の行の直後
- 最初に `ls telop/fontcache/fonts.css` を確認。無ければ `node factory/fetch_fonts.mjs`
- push は朝 1 回だけ。フルチェーンの log に `exit 0` が出てから commit する
- `factory/base/pitch.json` に seminar-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-14 pc-repair-vol1 まで。2027/1/15 以降に 2 本。**足す前に queue と PACKS の両方で id を確認**。free を確認済みの候補: curry-vol1、tailor-vol1（オーダースーツ）、他は `node -e` で確認してから
- 右寄せ＋長い tag/sub は右にはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One に漢字を混ぜない
- 報告の先頭は `node factory/status.mjs --md` の出力
- 木曜はアプリ枠なし
- 株シミュ: 取りこぼし累計 5 件。「直して」が来るまで所感は 1 行（日付・候補・件数）。昼実行が 15:30 より前で候補が出ていたら件数を足す。来ていれば engine.mjs の 3 点修正（state.json は触らない）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-18 向け（水）

- 次の実装 = `kidsport-vol1`（11/23 Release・スイミング・子どもスポーツクラブ）。prefix は **ks-**（未使用を確認済み。念のため `grep -c "id: 'ks-" telop/designs.js` が 0 か見る）
- PACKS の挿入位置は `'flower-vol1'` の行の直後
- 最初に `ls telop/fontcache/fonts.css` を確認。無ければ `node factory/fetch_fonts.mjs`
- push は朝 1 回だけ。フルチェーンの log に `exit 0` が出てから commit する
- `factory/base/pitch.json` に kidsport-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-12 watch-vol1 まで。2027/1/13 以降に 2 本。**足す前に queue と PACKS の両方で id を確認**。free を確認済みの候補: curry-vol1、kaigo-vol2（介護 Vol.2 施設見学）、pc-repair-vol1（パソコン修理）、tailor-vol1（オーダースーツ）
- 右寄せ＋長い tag/sub は右にはみ出す → `{ x: 'left', y: 'middle', margin: 120 }`。Dela Gothic One に漢字を混ぜない
- 報告の先頭は `node factory/status.mjs --md` の出力
- **水曜はアプリ枠あり**。候補: (a) `apps/menu-pop/`「商品 POP メーカー」（A6／A5 の値札・POP を 4 面付けで印刷。daily-menu と対で小売店向け）、(b) `apps/caption-timer/`「読み上げ原稿→字幕タイミング」は srt-splitter と重複するので不可。(a) を推す
- 株シミュ: 取りこぼしは 11/16 昼で 5 件（楽天 653・LINEヤフー 545）。「直して」が来るまで所感は 1 行に圧縮（日付・候補・件数）。来ていれば engine.mjs の 3 点修正（state.json は触らない）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-17 向け（火）

- 次の実装 = `flower-vol1`（11/22 Release・花屋・フラワーアレンジ）。prefix は **fl-**（未使用を確認済み。念のため `grep -c "id: 'fl-" telop/designs.js` が 0 か見る）
- PACKS の挿入位置は `'factory-vol1'` の行の直後
- 最初に `ls telop/fontcache/fonts.css` を確認。無ければ `node factory/fetch_fonts.mjs`（11/15 にコンテナ再起動でキャッシュが消えて gen_gallery が落ちた）
- push は朝 1 回だけ。フルチェーンの log に `exit 0` が出てから commit する（11/15 は exit 1 のまま push してしまい 2 回目の push が必要になった）
- `factory/base/pitch.json` に flower-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-10 ramen-vol1 まで。2027/1/11 以降に 2 本。**足す前に queue と PACKS の両方で id を確認**。free を確認済みの候補: tutor-vol1（家庭教師・オンライン個別）、curry-vol1、kaigo-vol2（介護 Vol.2 施設見学）、watch-vol1（時計店・修理）、pc-repair-vol1（パソコン修理）、tailor-vol1（オーダースーツ）
- Dela Gothic One は数字・英字向き。漢字を混ぜる数字デザイン（「10,000個」など）は Noto Sans JP 900 にする（11/16 fc-output で箱からはみ出た）
- 報告の先頭は `node factory/status.mjs --md` の出力
- 火曜はアプリ枠なし
- 株シミュ: **11/16（月）昼実行の mode と market_date を確認**。楽天 637 円が候補だった → 「休場日（評価のみ）」のままなら 4 回目の取りこぼし。11/13 昼の LINEヤフー 533 円の「買えていればいくら」も所感に。「直して」が来ていれば engine.mjs の 3 点修正（state.json は触らない）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-16 向け（月）

- 次の実装 = `factory-vol1`（11/21 Release）。prefix は **fc-** か **fac-**（`grep -c "id: 'fc-" telop/designs.js` が 0 なら fc-）。calendar の brief に沿って 20 デザイン
- PACKS の挿入位置は `'ryokan-vol1'` の行の直後
- push は朝 1 回だけ（bot の `calendar: built` が入る前に 2 回目を push すると bot 側が reject される）。修正 push が必要なら bot のコミットを fetch してから
- `factory/base/pitch.json` に factory-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-08 bento-vol1 まで。2027/1/9 以降に 2 本。**足す前に queue と PACKS の両方で id を確認**（free を確認済みの候補: juku-vol1 は「個別指導塾」として、seikotsu は bodycare-vol1/2 と重複するので不可、ramen-vol1・curry-vol1・izakaya-vol1（bar-vol1 と近いので「居酒屋 Vol.1」は避ける）、tutor-vol1 家庭教師・オンライン個別）
- 右寄せ（anchor x 'right'）＋ tag 'above' や sub が主文より長いデザインは右にはみ出す → `{ x: 'left', y: 'middle', margin: 120 }` に
- 報告の先頭は `node factory/status.mjs --md` の出力
- **月曜はアプリ枠あり**。roadmap は空なので候補: (a) `apps/bento-menu/`「日替わりメニュー表メーカー」（A4 印刷＋SNS 用正方形 PNG、週間 5 日分）は小さくて売れる系、(b) 売る側なら `factory/weekly_digest.mjs`（1 週間の reports を 1 枚にまとめる・月曜の報告に貼る）。(a) を推す
- 株シミュ: **11/16（月）昼実行の mode と market_date を必ず確認**。楽天 637 円が候補で持ち越し。「休場日（評価のみ）」のままなら 4 回目の取りこぼし。11/13 昼の LINEヤフー 533 円を「買えていればいくらだったか」も所感に。「直して」が来ていれば engine.mjs の 3 点修正（state.json は触らない）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-15 向け（日）

- 次の実装 = `ryokan-vol1`（11/20 Release・温泉旅館・ホテル 館内案内）。prefix は **ry-**（未使用を確認済み。念のため `grep -c "id: 'ry-" telop/designs.js` が 0 か見る）
- PACKS の挿入位置は `'fishery-vol1'` の行の直後
- push は朝 1 回だけ（bot の `calendar: built` が入る前に 2 回目を push すると bot 側が reject される）。修正 push が必要なら bot のコミットを fetch してから
- `factory/base/pitch.json` に ryokan-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-06 dance-vol1 まで。2027/1/7 以降に 2 本。**テーマを足す前に queue と PACKS の両方で id を確認**（11/14 に garden-vol1 を足そうとして既存とぶつかった。観葉植物・園芸は 10/28 に Release 済み）。候補: 外構・エクステリア（exterior-vol1）、学習塾 Vol.1（juku-vol1 は free。juku-vol2 だけ存在する変な状態なので名前は「個別指導塾」など別系統に）、鍼灸・整骨院 Vol.2
- 右寄せ（anchor x 'right'）＋ tag 'above' や sub が主文より長いデザインは右にはみ出す。11/14 も fs-howtoeat で 1 件出た → `{ x: 'left', y: 'middle', margin: 120 }` に
- 報告の先頭は `node factory/status.mjs --md` の出力
- 日曜はアプリ枠なし
- 株シミュ: 土日は休場なので「休場日」で正しい。**11/13 昼に 3 回目の取りこぼし（LINEヤフー 533 円 候補）が確定**。夜の判定で楽天 637 円が候補 → 月曜 11/16 の昼実行で買えるかどうかが次の確認点。「直して」が来ていれば engine.mjs の 3 点修正（state.json は触らない）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`

## 2026-11-14 向け（土）

- 次の実装 = `fishery-vol1`（11/19 Release）。prefix は **fs-**（未使用を確認済み。念のため `grep -c "id: 'fs-" telop/designs.js` が 0 か見る）。calendar の brief に沿って 20 デザイン
- PACKS の挿入位置は `'music-vol2'` の行の直後
- push は朝 1 回だけ（bot の `calendar: built` が入る前に 2 回目を push すると bot 側が reject される）
- `factory/base/pitch.json` に fishery-vol1 の「■ このパックの特徴」を追加
- calendar は 2027-01-04 seijin-vol1 まで埋まっている → 2027/1/5 以降に 2 本（候補: 確定申告 税理士 Vol.2 は tax-vol1 と重複注意 → 「年末調整・確定申告 期限」寄りに、ガーデニング・園芸店、バレエ・ダンス教室）。pack id の重複（queue／PACKS）を必ず確認
- 報告の先頭は `node factory/status.mjs --md` の出力
- 土曜はアプリ枠なし
- 株シミュ: 11/13（金）の昼実行の mode と market_date を確認。候補が出ていたのに「休場日（評価のみ）」なら 3 回目の取りこぼし。土曜は休場なので夜の run は「休場日」で正しい
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`
- 11/13 に作った `apps/safe-zone/` は無料ツール（導線）。listing.md はあるので BASE 登録は不要。shop/ に載せるなら gen_gallery が拾う形になっているか確認

## 2026-11-13 向け（金）

- 次の実装 = `music-vol2`（11/18 Release）。prefix は **mu2-**（`mu-` は music-vol1 が使用中。`grep -c "id: 'mu2-" telop/designs.js` が 0 なのを確認してから）。calendar の brief に沿って 20 デザイン
- PACKS の挿入位置は `'cleaning-vol1'` の行の直後
- push は朝 1 回だけ（bot の `calendar: built` が入る前に 2 回目を push すると bot 側が reject される。10/31 の件）
- `factory/base/pitch.json` に music-vol2 の「■ このパックの特徴」を追加（base_kit が商品説明に差し込む）
- calendar にテーマを足す時は pack id の重複（queue 内／PACKS 内）を必ず確認。11/12 時点で 2027-01-02 sweets-vol2 まで埋まっている → 2027/1/3 以降に 2 本（候補: 保育園 Vol.2 入園説明会、成人式・振袖レンタル、確定申告 税理士 Vol.2 は tax-vol1 と重複注意）
- 報告の先頭は `node factory/status.mjs --md` の出力
- 金曜はアプリ枠あり。roadmap は空なので売る側の道具を 1 本。候補: `factory/base/items_01.csv` の 10 商品分の「BASE 商品ページ用サムネ（1200×1200）」を一括生成するスクリプト（contact_sheet から切り出し）。すでにあれば `factory/release_private.mjs`（Release を draft 化する手順書）でも可
- 株シミュ: 11/12 の昼実行（13:5x JST）の mode と market_date を確認。候補が出ていたのに「休場日（評価のみ）」なら 3 回目の取りこぼし。「直して」が来ていれば engine.mjs の 3 点修正（state.json は触らない）
- URL が貼られていたら: 商品 URL → `node factory/links_add.mjs --csv factory/base/items_01.csv`、note URL → `node factory/note_published.mjs <No> <URL>`
- 「やること」の最後に note_publish_card.pdf と金曜の動画 1 本を入れる

## 2026-11-12 向け（翌朝の自分への引き継ぎ）
- 実装済み: builder2（11/12 Release 予定）、recruit2（11/13）、pharmacy（11/14）、carservice2（11/15）、photo（11/16）。`node factory/calendar.mjs next-design` は `cleaning-vol1`（11/17・クリーニング・家事代行）を返すはずなので、それを20デザイン実装する。brief は calendar.json の cleaning-vol1 を参照。id 接頭辞は **cln-** を使う（cl- は別パックが使用中。`grep -c "id: 'cln-"` で 0 を確認）
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- **push は朝 1 回だけ**。bot の `calendar: built` コミットを取り込むまで追加 push しない
- 新パックを実装したら factory/base/pitch.json に一言を 1 件足す。calendar にテーマを足すときは pack id の重複と PACKS との衝突を確認
- **報告の先頭は `node factory/status.mjs --md` の出力を貼る**
- **URL が貼られていたら**: BASE → `node factory/links_add.mjs --csv factory/base/items_01.csv < urls.txt`、note → `node factory/note_published.mjs <No> <URL>`。--dry で確認してから。未着なら報告の「やること」の先頭に残す（11/9 月・11/11 水とも未着なら 2 週目 0／2）
- 11/11 に factory/note_publish_card.md（＋ .pdf）を作った。報告の「やること」の note 公開には `factory/note_publish_card.pdf を印刷` を添える
- 株シミュ: 11/11 の昼の実行の mode と market_date を確認して所感の先頭に。夜に LINEヤフーが候補だったので、昼が休場判定なら「3 回目の取りこぼし」と書く。「直して」があれば stocks/engine.mjs の canTrade 判定＋ report に「データ元の日付／今日」1 行（state.json は触らない）
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告。11/12 は木曜なのでアプリ枠なし
- calendar は sportsshop-vol1（12/31）まで。2027/1/1 以降のテーマを2件追加（候補: カフェ Vol.2（テイクアウト・デリバリー）、成人式（写真館 Vol.2 と被るので不可）、確定申告は shigyo と被るので不可、スキー Vol.2 は不要、バレンタイン・チョコ（sweets Vol.2）、受験応援（juku と被るので不可）、保育園 Vol.2（入園説明会）、引越し Vol.2 は追加済み）

## 2026-11-11 向け（翌朝の自分への引き継ぎ）
- 実装済み: shigyo（11/11 Release 予定）、builder2（11/12）、recruit2（11/13）、pharmacy（11/14）、carservice2（11/15）。`node factory/calendar.mjs next-design` は `photo-vol1`（11/16・写真館・フォトスタジオ）を返すはずなので、それを20デザイン実装する。brief は calendar.json の photo-vol1 を参照。id 接頭辞は pho- を使う（pt- は別パックが使用中。`grep -c "id: 'pho-"` で 0 を確認）。12/14 の photo-vol2（七五三・成人式）と役割を分ける（vol1 は brief どおり撮影テクニック・カメラ解説寄り）
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- **push は朝 1 回だけ**。bot の `calendar: built` コミットを取り込むまで追加 push しない
- 新パックを実装したら factory/base/pitch.json に一言を 1 件足す。calendar にテーマを足すときは pack id の重複と PACKS との衝突を確認
- **報告の先頭は `node factory/status.mjs --md` の出力を貼る**
- **URL が貼られていたら**: BASE → `node factory/links_add.mjs --csv factory/base/items_01.csv < urls.txt`、note → `node factory/note_published.mjs <No> <URL>`。--dry で確認してから。未着なら報告の「やること」の先頭に残す（11/9 月も未着）
- **11/11 は水曜なのでアプリ枠あり**: plan の「水曜 = note 公開」の 2 回目（1 回目は未実施）。工場側の次の一手として **note の「公開手順カード」1 枚**: content/note/2026-09-18-srt-tool/（No.24）の guide.md を元に、「公開ボタンまでの 8 手順（Doc を開く → コピー → note 新規 → 貼る → 見出し画像 → 図解 3 枚の挿入位置 → タグ → 公開）」を factory/note_publish_card.md に。各手順に「どのファイルを開くか」のパスと Drive の Doc URL を書く。A4 1 枚相当・PDF 化（howto-record-sheet と同じ Playwright の手順）
- 株シミュ: 11/10 の昼の実行（14:2x）の mode と market_date を確認して所感の先頭に（8 週目 2 日目）。「直して」があれば stocks/engine.mjs の canTrade 判定＋ report に「データ元の日付／今日」1 行（state.json は触らない）
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告
- calendar は laundry-vol1（12/29）まで。12/30 以降のテーマを2件追加（候補: カフェ Vol.2（テイクアウト・デリバリー）、年末年始の営業案内は newyear と被るので不可、ホームセンター・DIY、アパレル・古着は recycle と被るので不可、靴屋は repair と被るので不可、楽器は不可、歯科 Vol.3 は不要、スポーツ用品店）

## 2026-11-10 向け（翌朝の自分への引き継ぎ）
- 実装済み: community（11/10 Release 予定）、shigyo（11/11）、builder2（11/12）、recruit2（11/13）、pharmacy（11/14）。`node factory/calendar.mjs next-design` は `carservice-vol2`（11/15・自動車整備 Vol.2 車検・整備解説）を返すはずなので、それを20デザイン実装する。brief は calendar.json の carservice-vol2 を参照。id 接頭辞は cs2- を確認して使う（`grep -c "id: 'cs2-"` で 0）。carservice-vol1 と役割を分ける
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- **push は朝 1 回だけ**。bot の `calendar: built` コミットを取り込むまで追加 push しない
- 新パックを実装したら factory/base/pitch.json に一言を 1 件足す。calendar にテーマを足すときは pack id の重複と PACKS との衝突を確認
- **報告の先頭は `node factory/status.mjs --md` の出力を貼る**（11/9 に作った。BASE 掲載・Release 数・CSV・先行在庫・note・動画を自動で数える）。手で数えない
- **URL が貼られていたら**: BASE → `node factory/links_add.mjs --csv factory/base/items_01.csv < urls.txt`、note → `node factory/note_published.mjs <No> <URL>`。--dry で確認してから。未着なら報告の「やること」の先頭に残す
- 株シミュ: 11/9 の昼の実行（14:2x）が「休場日（評価のみ）」だったかを `git log origin/main --since=24.hours -- stocks/data/report.md` と各コミットの 1 行目で確認して所感の先頭に。「直して」があれば stocks/engine.mjs の canTrade 判定＋ report に「データ元の日付／今日」1 行（state.json は触らない）
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告。11/10 は火曜なのでアプリ枠なし
- calendar は tourism-vol2（12/27）まで。12/28 以降のテーマを2件追加（候補: カフェ Vol.2（テイクアウト・デリバリー）、年末年始 Vol.2 は newyear と被るので不可、不動産 Vol.3 は不要、スイミング Vol.2 は kidsport と被るので不可、楽器店は music2 と被るので不可、まつげ・眉サロン、ランドリー・コインランドリー）

## 2026-11-09 向け（翌朝の自分への引き継ぎ）
- 実装済み: afterschool（11/9 Release 予定）、community（11/10）、shigyo（11/11）、builder2（11/12）、recruit2（11/13）。`node factory/calendar.mjs next-design` は `pharmacy-vol1`（11/14・薬局）を返すはずなので、それを20デザイン実装する。brief は calendar.json の pharmacy-vol1 を参照。id 接頭辞は ph- を確認して使う（`grep -c "id: 'ph-"` で 0）。医療系なので効果の断定は不可・赤は避ける。12/19 の drugstore-vol1 と役割が近いので「調剤・処方・お薬相談」に寄せる
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- **push は朝 1 回だけ**。bot の `calendar: built` コミットを取り込むまで追加 push しない
- 新パックを実装したら factory/base/pitch.json に一言を 1 件足す。calendar にテーマを足すときは pack id の重複と PACKS との衝突を `node -e` で確認（11/7 の教訓）
- **URL が貼られていたら**: BASE → `node factory/links_add.mjs --csv factory/base/items_01.csv < urls.txt`、note → `node factory/note_published.mjs <No> <URL>`。--dry で確認してから。未着なら報告の「やること」の先頭に残す（1 週目は 0／3）
- **11/9 は月曜なのでアプリ枠あり**: `factory/status.mjs` — 報告の先頭「売る側の数字」を自動で出す。BASE 掲載数（shop/links.json の base が入っている pack 数）、Release 済みパック数（calendar の built）、CSV 商品数（items.csv）、先行在庫（実装済みで未 Release の pack と日付）、note 公開数（content/note/*/ledger.json の status）、動画数（factory/howto/raw/ のファイル数・無ければ 0）、未実装テーマ数。`--md` で報告に貼れる Markdown を出す。以後の報告はこの出力を貼る
- 株シミュ: 月曜 9:00 が 8 週目初回。14:2x の昼の実行が「休場日（評価のみ）」のままかを `git log origin/main --since=24.hours -- stocks/data/report.md` で確認して所感の先頭に。「直して」があれば stocks/engine.mjs の canTrade 判定（market_date が前日でも平日 9:00〜15:30 で今日の quotes があれば取引時間中）＋ report に「データ元の日付／今日」1 行（state.json は触らない）
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告
- calendar は daycare-vol1（12/25）まで。12/26 以降のテーマを2件追加（候補: カフェ Vol.2（テイクアウト・デリバリー）、年末大掃除は cleaning と被るので不可、英会話 Vol.3 は不要、スーパー・食品スーパー、整骨院 Vol.3 は不要、観光 Vol.2（インバウンド英語表記）、ブライダル Vol.3 は不要）

## 2026-11-08 向け（翌朝の自分への引き継ぎ）
- 実装済み: gym2（11/8 Release 予定）、afterschool（11/9）、community（11/10）、shigyo（11/11）、builder2（11/12）。`node factory/calendar.mjs next-design` は `recruit-vol2`（11/13・採用 Vol.2 求人情報）を返すはずなので、それを20デザイン実装する。brief は calendar.json の recruit-vol2 を参照。id 接頭辞は rc2- を確認して使う（rc- は recruit-vol1 が使用中）。**11/7 に calendar の重複（11/13 が recruit-vol1 のままだった）を recruit-vol2 に直した**。新テーマを足すときは `node -e` で pack id の重複と PACKS との衝突を確認する
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- **push は朝 1 回だけ**。bot の `calendar: built` コミットを取り込むまで追加 push しない
- 新パックを実装したら factory/base/pitch.json に一言を 1 件足す
- **URL が貼られていたら**: BASE → `node factory/links_add.mjs --csv factory/base/items_01.csv < urls.txt`、note → `node factory/note_published.mjs <No> <URL>`。--dry で確認してから。未着なら報告の「やること」の先頭に残す
- 日曜なのでアプリ枠なし。報告に「11 月 1 週目の結果（人間の 30 分 0／3 回）と 2 週目にやる 3 つ」を plan-2026-11.md から転記（月 11/9: items_01.csv、水 11/11: note No.24、金 11/13: 動画 1 本）
- 株シミュ: 日曜は休場。所感は「7 週間のまとめ（34 営業日ゼロ・原因は昼の実行の休場日判定）＋ 直し方 3 点」を短く。「直して」があれば stocks/engine.mjs の canTrade 判定を直す（market_date が前日でも平日 9:00〜15:30 で今日の quotes があれば取引時間中）＋ report に「データ元の日付／今日」1 行（state.json は触らない）
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告
- calendar は gasstation-vol1（12/23）まで。12/24 以降のテーマを2件追加（候補: 美容室 Vol.2（メンズ）、整体 Vol.3 は不要、カフェ Vol.2（テイクアウト・デリバリー）、クリスマス後の「年末大掃除・ハウスクリーニング Vol.2」は cleaning と被るので不可、楽器店・音楽教室 Vol.2 は music2 と被るので不可、ペット Vol.3 は不要、介護施設・デイサービス）

## 2026-11-07 向け（翌朝の自分への引き継ぎ）
- 実装済み: dental2（11/7 Release 予定）、gym2（11/8）、afterschool（11/9）、community（11/10）、shigyo（11/11）。`node factory/calendar.mjs next-design` は `builder-vol2`（11/12）を返すはずなので、それを20デザイン実装する。brief は calendar.json の builder-vol2 を参照。id 接頭辞は bd2- を確認して使う（`grep -c "id: 'bd2-"` で 0）。builder-vol1 と役割を分ける
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- **push は朝 1 回だけ**。bot の `calendar: built` コミットを取り込むまで追加 push しない
- 新パックを実装したら factory/base/pitch.json に一言を 1 件足す
- **URL が貼られていたら**: BASE → `node factory/links_add.mjs --csv factory/base/items_01.csv < urls.txt`、note → `node factory/note_published.mjs <No> <URL>`。--dry で確認してから。未着なら報告の「やること」の先頭に残す（11/2・11/4・11/6 とも未着）
- **株シミュ（11/6 に原因が判明）**: 取引時間中の実行がデータ元の market_date（前日）を見て「休場日（評価のみ）」になり、候補が 4 つあっても発注しない。所感 11/6 に直し方の案 (1)〜(3)。「直して」があれば stocks/engine.mjs の canTrade 判定（market_date が前日でも平日の取引時間中で今日の quotes があれば取引時間中とみなす）＋ report に「データ元の日付／今日」の 1 行を入れる（state.json は触らない）。土曜は休場なので所感は「週のまとめ＋この原因の再掲」
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告。11/7 は土曜なのでアプリ枠なし
- 11/6 に factory/howto_srt.mjs（使い方動画の字幕 SRT）を作った。`--pack <id>` で factory/howto/<pack>/subtitles.srt。gen_howto_caps と同じタイミングで毎朝回す必要はない（動画を撮ったときに 1 回）
- calendar は farmstand-vol1（12/21）まで。12/22 以降のテーマを2件追加（候補: 神社・寺（初詣・祈祷）、ガソリンスタンド・カー用品、美容室 Vol.2（メンズ）、学習塾 Vol.3 は不要）

## 2026-11-06 向け（翌朝の自分への引き継ぎ）
- 実装済み: sweets（11/6 Release 予定）、dental2（11/7）、gym2（11/8）、afterschool（11/9）、community（11/10）。`node factory/calendar.mjs next-design` は `shigyo-vol1`（11/11）を返すはずなので、それを20デザイン実装する。brief は calendar.json の shigyo-vol1 を参照。id 接頭辞は sg- を確認して使う（`grep -c "id: 'sg-"` で 0）。士業なので断定を避け「一例」「要件あり」を添える
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- **push は朝 1 回だけ**。bot の `calendar: built` コミットを取り込むまで追加 push しない
- 新パックを実装したら factory/base/pitch.json に一言を 1 件足す
- **URL が貼られていたら**: BASE → `node factory/links_add.mjs --csv factory/base/items_01.csv < urls.txt`、note → `node factory/note_published.mjs <No> <URL>`。--dry で確認してから。未着なら報告の「やること」の先頭に残す
- **株シミュが最優先の確認**: 11/4 夜に日本製鉄が初の「✅候補」。11/5 9:00 の実行で買いが入ったかを `git show origin/main:stocks/data/report.md` の「保有」「直近の売買」で確認し、所感と報告の先頭に。買っていれば「100 株・約 66,000 円・損切り -5%・利確 +10%・トレーリング 6%・最長 30 日」を書く。買っていなければ理由（昼の系列／出来高／SMA）を report の reasons から拾う。「直して」があれば 3 点を stocks/engine.mjs に（state.json は触らない）
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告
- **11/6 は金曜なのでアプリ枠あり**: `factory/howto_srt.mjs` — factory/bundle/howto-script.md のナレーション 6 本をカット表の秒数（0–6／6–16／16–30／30–45／45–54／54–60）で SRT にする。出力は factory/bundle/howto-subtitles.srt（Premiere・CapCut に読み込める形）。`--pack <id>` でカット 6 の文言をパック名に差し替え。動画が無くても作れるので、人間が収録したらそのまま字幕に使える
- calendar は drugstore-vol1（12/19）まで。12/20 以降のテーマを2件追加（候補: 葬儀 Vol.2（家族葬プラン）、農業 Vol.2（直売所）、神社・寺（初詣・祈祷）、ガソリンスタンド・カー用品）

## 2026-11-05 向け（翌朝の自分への引き継ぎ）
- 実装済み: drone（11/5 Release 予定）、sweets（11/6）、dental2（11/7）、gym2（11/8）、afterschool（11/9）。`node factory/calendar.mjs next-design` は `community-vol1`（11/10）を返すはずなので、それを20デザイン実装する。brief は calendar.json の community-vol1 を参照。id 接頭辞は cm- を確認して使う（`grep -c "id: 'cm-"` で 0）
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- **push は朝 1 回だけ**。bot の `calendar: built` コミットを取り込むまで追加 push しない
- 新パックを実装したら factory/base/pitch.json に一言を 1 件足す
- **URL が貼られていたら**: BASE → `node factory/links_add.mjs --csv factory/base/items_01.csv < urls.txt`、note → `node factory/note_published.mjs <No> <URL>`。どちらも --dry で確認してから。貼られていなければ報告の「やること」の先頭に残す（11/2 月・11/4 水とも未着）
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告。11/5 は木曜なのでアプリ枠なし
- 金曜（11/6）のアプリ枠: plan の「金曜 = 動画 1 本」の受け皿。人間が収録した動画ファイル（factory/howto/raw/ に置く想定）から **字幕 SRT を自動生成する下準備** として、howto-script.md のナレーション 6 本を SRT（秒数はカット表の 0–6／6–16／…）に変換する `factory/howto_srt.mjs` を作る（動画が無くても SRT は作れる。Premiere に読み込める形）
- 株シミュ: 11/4 夜の値で、祝日明けの NTT・日本製鉄が案 A に戻ったかを所感の先頭に。「直して」があれば 3 点を stocks/engine.mjs に（state.json は触らない）
- calendar は bookstore-vol1（12/17）まで。12/18 以降のテーマを2件追加（候補: 引越し Vol.2（繁忙期）、ドラッグストア、クリーニング Vol.2 は不要、葬儀 Vol.2（家族葬プラン）、農業 Vol.2（直売所））

## 2026-11-04 向け（翌朝の自分への引き継ぎ）
- 実装済み: wedding2（11/4 Release 予定）、drone（11/5）、sweets（11/6）、dental2（11/7）、gym2（11/8）。`node factory/calendar.mjs next-design` は `afterschool-vol1`（11/9）を返すはずなので、それを20デザイン実装する。brief は calendar.json の afterschool-vol1 を参照。id 接頭辞は as- を確認して使う（`grep -c "id: 'as-"` で 0）。子ども向けなので手書き・丸文字は 1 つまで
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- **push は朝 1 回だけ**。bot の `calendar: built` コミットを取り込むまで追加 push しない
- 新パックを実装したら factory/base/pitch.json に一言を 1 件足す
- **URL が貼られていたら**: `node factory/links_add.mjs --csv factory/base/items_01.csv < urls.txt` → `node factory/base_kit.mjs --missing` → 報告に「BASE 掲載 N 商品」。11/2（月）は貼られなかったので、報告の「やること」の先頭に残す
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告
- **11/4 は水曜なのでアプリ枠あり**: plan-2026-11.md の「水曜 = note 公開」の初回。人間が No.24 を公開したら URL を貼ってくる前提で、**note の公開 URL を台帳と次の記事の冒頭に反映する小スクリプト** `factory/note_published.mjs`（引数: No と URL → content/note/<dir>/ledger.json の status を「公開済み」・url を追加、factory/note_ledger.md（無ければ作る）に 1 行追記、次の No の body.txt の冒頭「前回の記事」リンクを差し込む）。公開されなくても動作確認（ダミー URL・--dry）だけして報告
- 株シミュ: 11/4 の report で 11/3 が祝日休場だったことを確認。案 A の答え合わせは延べ 5 件（+0.15／-0.15／+1.2／±0）。「直して」があれば 3 点を stocks/engine.mjs に（state.json は触らない）
- calendar は driving-vol1（12/15）まで。12/16 以降のテーマを2件追加（候補: 引越し Vol.2（繁忙期）、ドラッグストア、工務店 Vol.3 は不要、ホテル・ビジネスホテル、書店・文具店）

## 2026-11-03 向け（翌朝の自分への引き継ぎ）
- 実装済み: editor2（11/3 Release 予定）、wedding2（11/4）、drone（11/5）、sweets（11/6）、dental2（11/7）。`node factory/calendar.mjs next-design` は `gym-vol2`（11/8）を返すはずなので、それを20デザイン実装する。brief は calendar.json の gym-vol2 を参照。id 接頭辞は gy2- を確認して使う（`grep -c "id: 'gy2-"` で 0）。gym-vol1 と役割を分ける
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- **push は朝 1 回だけ**。bot の `calendar: built` コミットを取り込むまで追加 push しない
- 新パックを実装したら factory/base/pitch.json に一言を 1 件足す（商品説明の冒頭に入る）
- **月曜に URL が貼られていたら**（マッキーのメッセージか、factory/base/urls_*.txt）: `node factory/links_add.mjs --csv factory/base/items_01.csv < urls.txt` で shop/links.json に反映 → `node factory/base_kit.mjs --missing` で確認 → 報告に「BASE 掲載 N 商品」。貼られていなければ報告の「やること」の先頭に残す
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告。11/3 は火曜（祝日・文化の日）なのでアプリ枠なし。株は休場
- 株シミュ: 11/3 は祝日で休場。report は 11/2 夜の値になっているはず。NTT・日本製鉄（案 A の 10/30 該当）の 11/2 の騰落を所感の先頭に。「直して」があれば 3 点を stocks/engine.mjs に（state.json は触らない）
- calendar は repair-vol1（12/13）まで。12/14 以降のテーマを2件追加（候補: 引越し Vol.2（繁忙期）、学習塾 Vol.3 は不要、ドラッグストア、パン屋 Vol.2 は cafe と被るので不可、写真館 Vol.2（七五三・成人式）、自動車学校）

## 2026-11-02 向け（翌朝の自分への引き継ぎ）
- 実装済み: newyear（11/2 Release 予定）、editor2（11/3）、wedding2（11/4）、drone（11/5）、sweets（11/6）。`node factory/calendar.mjs next-design` は `dental-vol2`（11/7）を返すはずなので、それを20デザイン実装する。brief は calendar.json の dental-vol2 を参照。id 接頭辞は dn2- を確認して使う（`grep -c "id: 'dn2-"` で 0）。医療系なので **効果の断定は不可**、赤は避ける（dental-vol1 の配色と役割を分ける）
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- **push は朝 1 回だけ**。bot の `calendar: built` コミットを取り込むまで追加 push しない（10/31 の教訓）。直したいものが出たら bot コミット後に
- factory/base/pitch.json にパック固有の一言を書くと商品説明の冒頭に入る（10/31 追加）。新パックを実装したら 1 件足す
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告
- **11/2 は月曜なのでアプリ枠あり**: plan-2026-11.md の「月曜 = BASE 登録 30 分」の初回。人間が items_01.csv を登録したら URL を貼ってくる前提で、**shop/links.json に BASE の URL を一括で流し込む小スクリプト** `factory/links_add.mjs`（標準入力に URL を 10 行貼ると、商品名→pack を items.csv から逆引きして links.json を更新し、未対応の URL を表示）を作る。貼られなかった場合も動作確認（ダミー URL で）だけして報告
- 株シミュ: 月曜 9:00 が 7 週目の初回。「直して」があれば (1) RSI ログ 1 行 (2) 案 A 候補表示 (3) 期間 14 並記 を stocks/engine.mjs に（state.json は触らない）。report の 10/30 夜の値（NTT・日本製鉄が案 A 該当）が月曜の昼にどうなるかを所感の先頭に
- calendar は tax-vol1（12/11）まで。12/12 以降のテーマを2件追加（候補: ネイル Vol.2、靴・修理・リペア、学童 Vol.2 は不要、引越し Vol.2（繁忙期）、花屋 Vol.2（年末年始）は flower と被るので不可）

## 2026-11-01 向け（翌朝の自分への引き継ぎ）
- 実装済み: juku2（11/1 Release 予定）、newyear（11/2）、editor2（11/3）、wedding2（11/4）、drone（11/5）。`node factory/calendar.mjs next-design` は `sweets-vol1`（11/6）を返すはずなので、それを20デザイン実装する。brief は calendar.json の sweets-vol1 を参照。id 接頭辞は sw- を確認して使う（`grep -c "id: 'sw-"` で 0）
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- 10/31 に FONTS の Noto Sans JP に weights 300/500 を足した（drone-vol1 の細字用。既存デザインの見た目は変わらない。テロップメーカーの Google Fonts 読み込みにも 300;500 が入る）
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告。11/1 は日曜なのでアプリ枠なし
- 日曜の報告に「11 月 1 週目にやる 3 つ」を factory/plan-2026-11.md から転記（月 11/2: items_01.csv、水 11/4: note No.24 公開、金 11/6: 動画 1 本）。10 月の月次まとめ（Release 48・CSV 47・売り場 1・note 公開 0・動画 0）を 3 行で
- 株シミュ: 日曜は休場。所感は「6 週間のまとめ＋11 月 1 週目に入れる 3 つ（RSI ログ・案 A 候補表示・期間 14 並記）」を短く。「直して」があれば stocks/engine.mjs に入れる（state.json は触らない）
- calendar は cowork-vol1（12/9）まで。12/10 以降のテーマを2件追加（候補: クリスマス・年末イベント Vol.2、税理士・会計事務所、ネイル Vol.2、靴・修理）
- **教訓（10/31）**: 朝の push の後、Actions の `calendar: built` コミットが届く前に追加 push すると bot の push が rejected になる（Release は成功、built が null のまま）。直すには designs.js か calendar.json に触れる push をもう 1 回（workflow が Release を delete→create し直して built を書く）。**朝は 1 回 push したら bot コミットを取り込むまで push しない**

## 2026-10-31 向け（翌朝の自分への引き継ぎ）
- 実装済み: handmade（10/31 Release 予定）、juku2（11/1）、newyear（11/2）、editor2（11/3）、wedding2（11/4）。`node factory/calendar.mjs next-design` は `drone-vol1`（11/5）を返すはずなので、それを20デザイン実装する。brief は calendar.json の drone-vol1 を参照。id 接頭辞は dr- を確認して使う（`grep -c "id: 'dr-"` で 0）
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告。10/31 は土曜なのでアプリ枠なし
- 10/30 に factory/plan-2026-11.md（11 月の運用提案 1 枚）を作った。土曜の所感は「週のまとめ」。日曜の報告に「11 月の 1 週目にやる 3 つ」を plan から転記（月: items_01.csv、水: note No.24 公開、金: 動画 1 本）
- 株シミュ: 案 A の 1 件目（日本製鉄・10/28 該当・659 円）の 2 日目の値動きを所感の先頭に。5 日 RSI が 1 桁〜10 台で常態化している点は毎日 1 行で再掲（期間 14 の根拠）。「直して」があれば (1) RSI ログ 1 行 (2) 案 A の候補表示 を stocks/engine.mjs に（state.json は触らない）
- calendar は insurance-vol1（12/6）まで。12/7 以降のテーマを2件追加（候補: リフォーム Vol.2（水回り）、ペットサロン・トリミング、コワーキング・レンタルスペース、クリスマス・年末イベント Vol.2）

## 2026-10-30 向け（翌朝の自分への引き継ぎ）
- 実装済み: camp（10/30 Release 予定）、handmade（10/31）、juku2（11/1）、newyear（11/2）、editor2（11/3）。`node factory/calendar.mjs next-design` は `wedding-vol2`（11/4）を返すはずなので、それを20デザイン実装する。brief は calendar.json の wedding-vol2 を参照。id 接頭辞は wd2- を確認して使う（`grep -c "id: 'wd2-"` で 0）。wedding-vol1 と役割を分ける（brief どおり）
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告
- **10/30 は金曜なのでアプリ枠あり**: 「11 月の運用提案 1 枚」を factory/plan-2026-11.md に。中身は (1) 毎朝 1 本の工場は続ける（在庫 5 本先行を維持）、(2) 週 1 回 30 分の売り場仕事を曜日固定で提案（月: CSV 1 本、水: note 公開 1 本、金: 動画 1 本）、(3) 11 月末の数字目標（BASE 掲載 20 商品・note 公開 4 本・動画 2 本）、(4) 工場側で減らせるもの（Release の非公開化が済めば報告の URL は省略可、など）。1 枚・箇条書き・数字入り。報告にもリンクを書く
- 株シミュ: 10/28 に日本製鉄が案 A（+1% かつ RSI 40〜65）に初ヒット。10/29 の report で株価がどう動いたかを所感の先頭に（案 A を入れていたら 100 株約 65,800 円の買い候補だった）。「直して」があれば (1) RSI ログ 1 行 (2) 案 A の候補表示 を stocks/engine.mjs に（state.json は触らない）
- calendar は ski-vol1（12/4）まで。12/5 以降のテーマを2件追加（候補: 整骨院 Vol.2（スポーツ外傷）、保険代理店、リフォーム Vol.2（水回り）、ペットサロン・トリミング）

## 2026-10-29 向け（翌朝の自分への引き継ぎ）
- 実装済み: bodycare（10/29 Release 予定）、camp（10/30）、handmade（10/31）、juku2（11/1）、newyear（11/2）。`node factory/calendar.mjs next-design` は `editor-vol2`（11/3・動画編集者向け汎用 Vol.2 解説・ノウハウ）を返すはずなので、それを20デザイン実装する。brief は calendar.json の editor-vol2 を参照。id 接頭辞は ed2- を確認して使う（ed- は editor-vol1 が使っている可能性あり。`grep -c "id: 'ed2-"` で 0 を確認）。variants は「ネイビー／黒／白地」の 3 つで統一。筆文字・手書きは使わない（汎用パックなので）
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom' か 'middle'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告。10/29 は木曜なのでアプリ枠なし
- 10/28 に note No.29（content/note/2026-10-28-thirty-minutes/）を Drive に 3 点投入済み（Doc 1mNA5U2BsAb528cMsviAPLouWT--EsCXvIEIXWznu0sU・prompt 1bO1RN06RsER5o3xbKIUps3pzbPm5it8f・ledger 1O9P78UD7_ZU30DSQ32yb1PUqnthJjti1）。金曜（10/30）のアプリ枠は「11 月の運用提案 1 枚」（毎朝 1 本＋週 1 本の売り場仕事、の具体案を factory/plan-2026-11.md に）
- 株シミュ: 10/28 の report を確認。LINEヤフー RSI 3・三菱自動車 19 が夜の値。「直して」があれば stocks/engine.mjs の report 出力に RSI 期間・系列の最終日付・本数を 1 行足す（state.json は触らない）
- calendar は mc-vol1（12/2）まで。12/3 以降のテーマを2件追加（候補: 年賀状・印刷、スキー場・冬レジャー、整骨院 Vol.2（スポーツ外傷）、保険代理店）

## 2026-10-28 向け（翌朝の自分への引き継ぎ）
- 実装済み: garden（10/28 Release 予定）、bodycare（10/29）、camp（10/30）、handmade（10/31）、juku2（11/1）。`node factory/calendar.mjs next-design` は `newyear-vol1`（11/2・年末年始・新年のご挨拶）を返すはずなので、それを20デザイン実装する。brief は calendar.json の newyear-vol1 を参照。id 接頭辞は ny- を確認して使う。Yuji Syuku は 1 つだけ
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告
- **10/28 は水曜なのでアプリ枠あり**: note No.29 の下書き（テーマ「売り場づくりを人間の 30 分に縮めた話 — CSV 分割・チェックリスト・収録シート」。No.28 の反省の続きとして「残った人間の仕事を 30 分単位に切った方法」。記事の型 v2、■ 3〜5、ヘッダーは factory/note_header.mjs、挿絵 1280×640 フラット 2〜3 枚、CTA は相談窓口、9/28 勉強会には触れない）。content/note/2026-10-28-thirty-minutes/ に一式、Drive 投入は 3 点（content/note/2026-10-21-zero-sales/guide.md 参照）
- 株シミュ: 10/27 の report を確認。「昼の RSI は前夜の値の使い回し」が 10/26 で確定（commentary 10/27）。「直して」があれば stocks/engine.mjs の report 出力に RSI 期間・系列の最終日付・本数を 1 行足す（state.json は触らない）
- calendar は optical-vol1（11/30）まで。12/1 以降のテーマを2件追加（候補: 便利屋・何でも屋、司会・イベント MC、年賀状・印刷、スキー場・冬レジャー）

## 2026-10-27 向け（翌朝の自分への引き継ぎ）
- 実装済み: cafe（10/27 Release 予定）、garden（10/28）、bodycare（10/29）、camp（10/30）、handmade（10/31）。`node factory/calendar.mjs next-design` は `juku-vol2`（11/1・学習塾 Vol.2 受験・合格実績）を返すはずなので、それを20デザイン実装する。brief は calendar.json の juku-vol2 を参照。id 接頭辞は jk- を確認して使う。**合格を保証する文言は不可**、実在の学校名・試験名は「〇〇高校」まで
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告。10/27 は火曜なのでアプリ枠なし
- 10/26 に factory/bundle/howto-record-sheet.md ＋ .pdf（収録シート A4 1 枚）を作った。水曜のアプリ枠は note No.29 の下書き（テーマ「売り場づくりを人間の 30 分に縮めた話 — CSV 分割・チェックリスト・収録シート」。記事の型 v2、■ 3〜5、CTA は相談窓口、9/28 勉強会には触れない）。content/note/2026-10-28-thirty-minutes/ に一式、Drive 投入は 3 点
- 株シミュ: 10/26 9:00 の再計算で RSI が昼の値に戻ったかを所感の先頭に。「直して」があれば stocks/engine.mjs の report 出力に RSI 系列の最終日付・本数を 1 行足す（state.json は触らない）
- calendar は zoo-vol1（11/28）まで。11/29 以降のテーマを2件追加（候補: 英会話 Vol.2（ビジネス）、眼鏡・コンタクト、便利屋・何でも屋、司会・イベント MC）

## 2026-10-26 向け（翌朝の自分への引き継ぎ）
- 実装済み: yoga（10/26 Release 予定）、cafe（10/27）、garden（10/28）、bodycare（10/29）、camp（10/30）。`node factory/calendar.mjs next-design` は `handmade-vol1`（10/31・ハンドメイド・雑貨づくり）を返すはずなので、それを20デザイン実装する。brief は calendar.json の handmade-vol1 を参照。id 接頭辞は hm- を確認して使う。Klee One は 1 つだけ
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告
- **10/26 は月曜なのでアプリ枠あり**: 使い方動画の収録手順を人間向けに 1 枚に束ねる → factory/bundle/howto-record-sheet.md（howto-storyboard.md の 6 カット＋howto-script.md のナレーション＋factory/howto/<pack>/ のキャプチャ 3 枚の参照＋「収録前チェック 5 項目」。机に置いて読める 1 枚、A4 1 枚相当）。あわせて PDF 化（factory/bundle/howto-record-sheet.pdf、Playwright で HTML → PDF）
- 株シミュ: 10/26 9:00 の再計算で金曜夜の低 RSI が昼の値に戻るかを確認して所感の先頭に。「直して」があれば stocks/engine.mjs の report 出力に RSI 系列の最終日付・本数を 1 行足す（state.json は触らない）
- calendar は bar-vol1（11/26）まで。11/27 以降のテーマを2件追加（候補: リサイクルショップ・古着、動物園・水族館、英会話 Vol.2（ビジネス）、眼鏡・コンタクト）

## 2026-10-25 向け（翌朝の自分への引き継ぎ）
- 実装済み: tourism（10/25 Release 予定）、yoga（10/26）、cafe（10/27）、garden（10/28）、bodycare（10/29）。`node factory/calendar.mjs next-design` は `camp-vol1`（10/30・キャンプ・アウトドア）を返すはずなので、それを20デザイン実装する。brief は calendar.json の camp-vol1 を参照。id 接頭辞は cp- を確認して使う。Yusei Magic は 1 つだけ
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告。10/25 は日曜なのでアプリ枠なし
- 株シミュ: 10/23 に「昼と夜で RSI が別物」の異常を記録済み（commentary 10/24）。日曜は休場なので所感は「週のまとめ＋異常の再掲」を短く。月曜に「直して」があれば、stocks/engine.mjs の report 出力に「RSI 計算に使った系列の最終日付・本数」を 1 行足す（state.json は触らない）
- 月曜（10/26）のアプリ枠: 使い方動画の収録手順を人間向けに 1 枚に束ねる（factory/bundle/howto-storyboard.md ＋ factory/howto/<pack>/ のキャプチャ ＋ ナレーション台本 → factory/bundle/howto-record-sheet.md。「机に置いて読める 1 枚」）
- calendar は seminar-vol1（11/24）まで。11/25 以降のテーマを2件追加（候補: 着物・和装、BAR・居酒屋、リサイクルショップ・古着、動物園・水族館）

## 2026-10-24 向け（翌朝の自分への引き継ぎ）
- 実装済み: moving（10/24 Release 予定）、tourism（10/25）、yoga（10/26）、cafe（10/27）、garden（10/28）。`node factory/calendar.mjs next-design` は `bodycare-vol1`（10/29・整体・接骨院・鍼灸）を返すはずなので、それを20デザイン実装する。brief は calendar.json の bodycare-vol1 を参照。id 接頭辞は bc- を確認して使う。**効果の断定は不可**（「〜かも」「目安」で書く）、赤は使わない
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main --split 10` → `node factory/gen_howto_caps.mjs` → 報告。10/24 は土曜なのでアプリ枠なし
- base_kit に `--split 10`（items_01.csv〜）と `--missing`（BASE 未登録一覧）を 10/23 に追加。factory/base/CHECKLIST.md が人間の手順書。報告の「やること」の CSV 登録は `items_01.csv から`と書く
- 株シミュ: 土曜は「条件見直し案 1 枚」を所感に。今週 5 営業日の上位 5 銘柄データに A（モメンタム +1%・RSI 40〜65）／B（RSI 30 以下 逆張り）／C（併用）を当てはめ、件数を数字で。実装は指示待ち
- calendar は flower-vol1（11/22）まで。11/23 以降のテーマを2件追加（候補: スイミング・子どもスポーツクラブ、法人向け研修・セミナー、着物・和装、BAR・居酒屋）

## 2026-10-23 向け（翌朝の自分への引き継ぎ）
- 実装済み: funeral（10/23 Release 予定）、moving（10/24）、tourism（10/25）、yoga（10/26）、cafe（10/27）。`node factory/calendar.mjs next-design` は `garden-vol1`（10/28・観葉植物・園芸）を返すはずなので、それを20デザイン実装する。brief は calendar.json の garden-vol1 を参照。id 接頭辞は gd- を確認して使う
- **Release は 10/21 に復旧済み**（マッキーが daily-product.yml の runs-on を ubuntu-24.04 に修正、ブランチ側）。main 側は ubuntu-latest のままなので、main にマージしたら同じ 1 行が必要（報告に一言）。朝は従来どおり Release の 200 を待ってから bot コミットを取り込む
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main` → `node factory/gen_howto_caps.mjs` → 報告
- **10/23 は金曜なのでアプリ枠あり**: 「BASE 登録を人間がやりやすくする」。(1) factory/base_kit.mjs に `--split 10` を足して items_01.csv…（10 商品ずつ）を出す、(2) factory/base/CHECKLIST.md（CSV アップロード → ZIP 添付 → 公開 → URL を shop/links.json へ、の順で 1 商品 3 分の手順）、(3) shop/links.json の `base` 未設定パックを一覧にする小スクリプト（`node factory/base_kit.mjs --missing`）
- 株シミュ: 10/22 の report を確認。金曜まで判定ゼロなら土曜に条件見直し案を 1 枚。実装は指示待ち
- calendar は ryokan-vol1（11/20）まで。11/21 以降のテーマを2件追加（候補: 歯科 Vol.3 は早い、工場・製造業の会社紹介、税理士は shigyo で入れた、スイミング・スポーツクラブ（子ども）、花屋・フラワーアレンジ）

## 2026-10-22 向け（翌朝の自分への引き継ぎ）
- **Release が止まっている（10/21〜）**: GitHub の ubuntu-latest が 26.04 になり、daily-product.yml 固定の Playwright 1.56.1 が Chromium を入れられない。再実行・dispatch は 403、ワークフロー編集は禁止。マッキーが `runs-on: ubuntu-24.04` に直すまで毎朝の Release は失敗する。朝は `curl -s -o /dev/null -w '%{http_code}' https://api.github.com/repos/chain-movies/daihon-studio/releases/tags/product-<pack>-<date>` で確認し、404 なら報告の Release 行を「未作成（修正待ち）」にして、やることの先頭に 1 行の直し方を置く。calendar の built は null のままなので `today` は nursery-vol1 を返し続ける（next-design は影響なし）。Release 待ちの Monitor は回さない
- 実装済み: nail（10/22 Release 予定）、funeral（10/23）、moving（10/24）、tourism（10/25）、yoga（10/26）。`node factory/calendar.mjs next-design` は `cafe-vol1`（10/27・カフェ・パン屋）を返すはずなので、それを20デザイン実装する。brief は calendar.json の cafe-vol1 を参照。id 接頭辞は cf- を確認して使う。Klee One は 1 つだけ
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main` → `node factory/gen_howto_caps.mjs` → 報告。10/22 は木曜なのでアプリ枠なし
- note No.28 は 10/21 に Drive 投入済み（本文 Doc・台帳・キャラ挿絵プロンプト）。公開待ちは No.24〜28 の 5 本。金曜のアプリ枠は「BASE 登録を人間がやりやすくする」方向で、factory/base/items.csv を 10 商品ずつに分割した CSV（items_01.csv …）と、登録順のチェックリスト（factory/base/CHECKLIST.md）を作る
- 株シミュ: 10/21 の report を確認。5 週目も売買ゼロなら「条件見直しの提案 1 枚」を所感に。実装は指示待ち
- calendar は photo-vol1（11/16）まで。11/17 以降のテーマを2件追加（候補: クリーニング・家事代行、楽器店・音楽教室 Vol.2、水産・漁協、温泉旅館 Vol.2（館内案内））

## 2026-10-21 向け（翌朝の自分への引き継ぎ）
- 実装済み: nursery（10/21 Release 予定）、nail（10/22）、funeral（10/23）、moving（10/24）、tourism（10/25）。`node factory/calendar.mjs next-design` は `yoga-vol1`（10/26・ヨガ・ピラティス）を返すはずなので、それを20デザイン実装する。brief は calendar.json の yoga-vol1 を参照。id 接頭辞は yg- を確認して使う。装飾は最小限・角丸・薄い影
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main` → `node factory/gen_howto_caps.mjs` → 報告
- **10/21 は水曜なのでアプリ枠あり**: note No.28 の下書き（テーマ「売上ゼロの 4 週間で分かった、『作る自動化』より先にやるべきだったこと」。率直に、作る側の自動化が先行して売り場づくりが後回しになった反省と、順番の提案。記事の型 v2、■ 見出し 3〜5、ヘッダーは factory/note_header.mjs、挿絵 1280×640 フラット 2〜3 枚、CTA は相談窓口、9/28 勉強会の話は入れない）。content/note/2026-10-21-zero-sales/ に一式、Drive 投入は No.27 と同じ 3 点（content/note/2026-10-19-factory20min/guide.md 参照）
- 株シミュ: 10/20 の report を確認。東京電力の RSI が 30 を割ったら「B なら今日入っていた」と所感に書く。実装は指示待ち
- calendar は pharmacy-vol1（11/14）まで。11/15 以降のテーマを2件追加（候補: 自動車整備 Vol.2（車検・整備解説）、写真館・フォトスタジオ、クリーニング・家事代行、楽器店・音楽教室 Vol.2）

## 2026-10-20 向け（翌朝の自分への引き継ぎ）
- 実装済み: sports2（10/20 Release 予定）、nursery（10/21）、nail（10/22）、funeral（10/23）、moving（10/24）。`node factory/calendar.mjs next-design` は `tourism-vol1`（10/25・観光協会・インバウンド）を返すはずなので、それを20デザイン実装する。brief は calendar.json の tourism-vol1 を参照。id 接頭辞は tr- が travel-vol1 と被るので `to-` を確認して使う
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main` → `node factory/gen_howto_caps.mjs` → 報告。10/20 は火曜なのでアプリ枠なし
- note No.27 は 10/19 に Drive 投入済み（本文 Doc・台帳 JSON・キャラ挿絵プロンプト）。公開は人間。報告で「公開待ち No.24/25/26/27」と一言。No.28 の候補テーマ: 「売上ゼロの 4 週間で分かった、作る自動化より先にやるべきだったこと」（水曜のアプリ枠で下書き）
- 株シミュ: 10/19 9:00 の再計算後の report を確認。三菱自動車のモメンタム符号と東京電力の RSI を所感の先頭に。案 B は「B で」の指示があるまで実装しない
- calendar は builder-vol2（11/12）まで。11/13 以降のテーマを2件追加（候補: 整骨院は bodycare で入れた、人材紹介・求人動画、ドラッグストア・薬局、自動車整備 Vol.2（車検・整備解説））

## 2026-10-19 向け（翌朝の自分への引き継ぎ）
- 実装済み: re2（10/19 Release 予定）、sports2（10/20）、nursery（10/21）、nail（10/22）、funeral（10/23）。`node factory/calendar.mjs next-design` は `moving-vol1`（10/24・不用品回収・引越し）を返すはずなので、それを20デザイン実装する。brief は calendar.json の moving-vol1 を参照。id 接頭辞は mv- を確認して使う
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' の sub は主文より短く
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main` → `node factory/gen_howto_caps.mjs` → 報告
- **10/19 は月曜なのでアプリ枠あり**: 新作アプリではなく **note No.27 の下書き**（テーマ「1 パック 20 分の工場 — 型と自動化で毎朝 1 商品」。記事の型 v2、■ 見出し 3〜5、ヘッダーは factory/note_header.mjs、挿絵は 1280×640 フラット、CTA は相談窓口、9/28 勉強会の話は入れない）。content/note/2026-10-19-factory20min/ に article.md・body.txt・header・挿絵 2〜3 枚・ledger.json。Drive 投入は本文 Doc＋台帳＋キャラ挿絵プロンプトの 3 点（No.26 と同じ手順、content/note/2026-10-08-30packs/guide.md 参照）
- 株シミュ: 10/19 9:00 の再計算後の report を確認。案 B は「B で」の指示があるまで実装しない
- calendar は community-vol1（11/10）まで。11/11 以降のテーマを2件追加（候補: 士業（税理士・社労士）、工務店 Vol.2（施工事例・完成見学会）、保険代理店は money と被るので避ける、ペット Vol.3 は早い）

## 2026-10-18 向け（翌朝の自分への引き継ぎ）
- 実装済み: pet2（10/18 Release 予定）、re2（10/19）、sports2（10/20）、nursery（10/21）、nail（10/22）。`node factory/calendar.mjs next-design` は `funeral-vol1`（10/23・葬儀・終活）を返すはずなので、それを20デザイン実装する。brief は calendar.json の funeral-vol1 を参照。id 接頭辞は fn- を確認して使う。**赤・派手色は使わない**（落ち着いた配色・明朝中心）
- 朝イチで `ls telop/fontcache/files | wc -l`（27 なら OK）。無ければ `node factory/fetch_fonts.mjs`
- factory/design_template.md の 20 枠に当てはめてから書く。anchor x 'right' のデザインに sub を付けるときは sub を主文より短くする（10/17 nail の「持ち」で右端が切れた。sub は左揃えで主文の左端から伸びるため）
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main` → `node factory/gen_howto_caps.mjs` → 報告。10/18 は日曜なのでアプリ枠なし
- 株シミュ: 10/17・18 は休場。所感は「週のまとめ＋来週の案 A／B」を簡潔に。案 B（RSI 30 以下の逆張り 1 単元）は指示があるまで実装しない
- calendar は gym-vol2（11/8）まで。11/9 以降のテーマを2件追加（候補: 学童・習い事、自治会・町内会、士業（税理士・社労士）、引越し・不用品は moving で入れた）

## 2026-10-17 向け（翌朝の自分への引き継ぎ）
- 実装済み: money（10/17 Release 予定）、pet2（10/18）、re2（10/19）、sports2（10/20）、nursery（10/21）。`node factory/calendar.mjs next-design` は `nail-vol1`（10/22・ネイル・まつげサロン）を返すはずなので、それを20デザイン実装する。brief は calendar.json の nail-vol1 を参照。id 接頭辞は nl- を確認して使う
- **朝イチで `ls telop/fontcache/files | wc -l` を確認。無ければ `node factory/fetch_fonts.mjs`**（10/16 にコンテナ再起動でキャッシュが消え、本ビルドが途中で失敗した。quick は通っても full の gen_gallery で落ちる）
- factory/design_template.md の 20 枠に当てはめてから書く（4 本連続で初回修正なし）
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認。サンプル文にサービス名・ブランド名を入れない
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main` → `node factory/gen_howto_caps.mjs`（新: 使い方キャプチャ 3 枚、factory/howto/<pack>/）→ 報告。10/17 は土曜なのでアプリ枠なし
- 株シミュ: 10/16 の report を確認。来週も売買ゼロなら条件緩和の実装を提案（指示があるまで実装しない）
- calendar は sweets-vol1（11/6）まで。11/7 以降のテーマを2件追加（候補: 歯科 Vol.2（矯正・ホワイトニング）、スポーツジム Vol.2（パーソナル）、学童・習い事、自治会・町内会）

## 2026-10-16 向け（翌朝の自分への引き継ぎ）
- 実装済み: local（10/16 Release 予定）、money（10/17）、pet2（10/18）、re2（10/19）、sports2（10/20）。`node factory/calendar.mjs next-design` は `nursery-vol1`（10/21・保育園・幼稚園）を返すはずなので、それを20デザイン実装する。brief は calendar.json の nursery-vol1 を参照。id の接頭辞は ns- を確認して使う（kids 系の既存 id と被らないこと）
- factory/design_template.md の 20 枠に当てはめてから書く（pet2・re2・sports2 の 3 本連続で初回修正なし）
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認。サンプル文にサービス名・ブランド名を入れない
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main` → 報告
- **10/16 は金曜なのでアプリ枠あり**: factory/gen_howto_caps.mjs を作る。factory/gen_gallery.mjs を手本に Playwright でテロップメーカー（telop/index.html）を開き、(1) 本文を打ち替えたプレビュー cap4、(2) 一括書き出し欄に台本 3 行を貼った状態 cap4b、(3) 9:16 に切り替えた cap5 の 3 枚を factory/howto/<pack>/ に保存。引数 `--pack <id>`（省略時は最新パック）。絵コンテは factory/bundle/howto-storyboard.md
- 株シミュ: 10/15 の report を確認。全銘柄モメンタムがマイナスの日が続くなら「現金 100% が正しい」と書く。緩和案は「モメンタム +1% 以上かつ RSI 40〜65」の方向で提案済み、実装は指示待ち
- calendar は wedding-vol2（11/4）まで。11/5 以降のテーマを2件追加（候補: ドローン空撮・風景、和菓子・洋菓子店、歯科 Vol.2（矯正・ホワイトニング）、スポーツジム Vol.2（パーソナル））

## 2026-10-15 向け（翌朝の自分への引き継ぎ）
- 実装済み: study（10/15 Release 予定）、local（10/16）、money（10/17）、pet2（10/18）、re2（10/19）。`node factory/calendar.mjs next-design` は `sports-vol2`（10/20・スポーツ Vol.2 部活・大会）を返すはずなので、それを20デザイン実装する。brief は calendar.json の sports-vol2 を参照。sports-vol1 の id 接頭辞を確認して被らないもの（sp2- など）にする
- factory/design_template.md の 20 枠に当てはめてから書く（pet2・re2 とも初回レンダリングで修正なし。型で 20 分）
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認。サンプル文にサービス名・ブランド名を入れない
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main` → 報告。10/15 は木曜なのでアプリ枠なし
- 水曜に factory/bundle/howto-storyboard.md（使い方動画の絵コンテ・6 カット・画面キャプチャ付き）を作った。金曜のアプリ枠で `factory/gen_howto_caps.mjs`（テロップメーカー画面の cap4／cap4b／cap5 を Playwright で自動キャプチャ、1 パック 3 枚）を作ると、BASE 商品画像 4 枚目と note の挿絵に流用できる
- 株シミュ: 10/14 の report を確認。桁ずれは「解消」と判断済み。RSI 上限 80 への緩和は提案のみ（指示が来るまで実装しない）
- calendar は newyear-vol1（11/2）まで。11/3 以降のテーマを2件追加（候補: 動画編集者向け汎用 Vol.2、保険・FP は money と被るので避ける、ブライダル Vol.2（前撮り・余興）、ドローン空撮・風景）

## 2026-10-14 向け（翌朝の自分への引き継ぎ）
- 実装済み: game（10/14 Release 予定）、study（10/15）、local（10/16）、money（10/17）、pet2（10/18）。`node factory/calendar.mjs next-design` は `realestate-vol2`（10/19・不動産 Vol.2 賃貸管理・リフォーム）を返すはずなので、それを20デザイン実装する。brief は calendar.json の realestate-vol2 を参照（白・ネイビー #0b1f3a・グリーン #0e8a7a・ベージュ #f3e9d2・赤 #d7263d は価格のみ・グレー #6b7a90、Noto Sans JP 700/900 / Zen Kaku Gothic New 700 / M PLUS 1p 900 / BIZ UDPGothic）。vol1（re-*）と同じ色系で「before/after・改善数字」中心。実在の管理会社名・物件名は不可。id の接頭辞は re2- にする（re- は vol1）
- factory/design_template.md の 20 枠に当てはめてから書く（10/13 の pet-vol2 はこの型で 20 分で終わった。枠 13 の対比は BEFORE／AFTER を 2 デザインに分ける）
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認。サンプル文に「LINE」などのサービス名を入れない（10/13 に 1 か所直した）
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main` → 報告。10/14 は水曜なのでアプリ枠あり。roadmap は全部 built なので、**使い方動画の収録準備**（factory/bundle/howto-script.md の 60 秒台本を、telop/index.html の実際の画面に沿った「操作手順＋画面キャプチャ 6 枚」に展開して factory/bundle/howto-storyboard.md に）
- 株シミュ: 10/13 9:00 の実行で三菱自動車に初エントリーが入ったかを `git show origin/main:stocks/data/report.md` で確認し、入った／入らない理由を所感の先頭に。祝日は休場（10/12 で見落とした）
- calendar は handmade-vol1（10/31）まで。11/1 以降のテーマを2件追加（候補: 学習塾 Vol.2（受験）、動画編集者向け汎用 Vol.2、年末年始・新年のご挨拶、保育園 Vol.2 は早い）

## 2026-10-13 向け（翌朝の自分への引き継ぎ）
- 実装済み: care（10/13 Release 予定）、game（10/14）、study（10/15）、local（10/16）、money（10/17）。`node factory/calendar.mjs next-design` は `pet-vol2`（10/18・ペット Vol.2 しつけ・動物病院）を返すはずなので、それを20デザイン実装する。brief は calendar.json の pet-vol2 を参照（白・ミント #9bd3c7・やさしいブルー #7cc4ff・ブラウン #8a5a2b・クリーム #fff3d6・赤 #d7263d は注意のみ、Zen Maru Gothic 700/900 / Kiwi Maru / BIZ UDPGothic 700 / Noto Sans JP 700）。clinic-vol1（cl-*）・care-vol1（ca-*）と被らない「丸い・やわらかい・ミント」。効果の断定、実在の病院名・薬品名は不可
- **10/12 に factory/design_template.md（20 枠の型）を作った。まずこれを開き、20 枠に pet-vol2 の語彙を当てはめてから書く**（brief 特有の場面は枠 6・9・13・17 を差し替え）
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs --ref main` → 報告。10/13 は火曜なのでアプリ枠なし
- 株シミュ: 10/12 9:00 の実行で三菱自動車に初エントリーが入ったかを `git show origin/main:stocks/data/report.md` で確認し、入った／入らない理由を所感の先頭に
- calendar は bodycare-vol1（10/29）まで。10/30 以降のテーマを2件追加（候補: キャンプ・アウトドア、学習塾 Vol.2（受験）、整体・接骨院は 10/29 に入れた、ハンドメイド・雑貨、動画編集者向け汎用 Vol.2）

## 2026-10-12 向け（翌朝の自分への引き継ぎ）
- 実装済み: english（10/12 Release 予定）、care（10/13）、game（10/14）、study（10/15）、local（10/16）。`node factory/calendar.mjs next-design` は `money-vol1`（10/17・家計・お金の解説）を返すはずなので、それを20デザイン実装する。brief は calendar.json の money-vol1 を参照（白・ネイビー #0b1f3a・グリーン #3f8f3f は「増える」・赤 #d7263d は「減る・注意」・黄 #ffcf4a・グレー #6b7a90、Noto Sans JP 700/900 / M PLUS 1p 900 / BIZ UDPGothic / Zen Kaku Gothic New 500）。consult-vol1（制度解説）と被らない「個人の家計・数字」。効果や利回りの断定、実在の金融機関名・商品名は不可
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、sub の align は 'left' か 'center' のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs` → 報告
- 10/12 は月曜なのでアプリ枠あり。roadmap は全部 built なので、**朝の所要時間を縮める仕込み**に使う: factory/design_template.md に「20 の場面の型（下部帯／数字／タグ差し替え／章タイトル／CTA／エンド…）と推奨サイズ・anchor」をまとめ、次のパックからはこの型を埋めるだけにする
- 月曜 9:00 の株シミュで初エントリーが出るかもしれない。出たら報告の先頭に
- calendar は cafe-vol1（10/27）まで。10/28 以降のテーマを2件追加（候補: 観葉植物・園芸、学習塾 Vol.2（受験）、整体・接骨院、キャンプ・アウトドア）

## 2026-10-11 向け（翌朝の自分への引き継ぎ）
- 実装済み: expo（10/11 Release 予定）、english（10/12）、care（10/13）、game（10/14）、study（10/15）。`node factory/calendar.mjs next-design` は `local-vol1`（10/16・地域イベント・お祭り）を返すはずなので、それを20デザイン実装する。brief は calendar.json の local-vol1 を参照（白・朱赤 #d7263d・藍 #0b1f3a・山吹 #ffcf4a・緑 #3f8f3f・クラフト #e8dcc5、Yuji Syuku は1つ / Zen Maru Gothic 900 / Noto Sans JP 900 / Kiwi Maru / M PLUS 1p 900）。season-autumn-vol1 と被らない「日本の地域行事」。実在の祭り名・地名は不可
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ、**sub の align は 'left' か 'center' のみ（'right' は箱がずれる。右寄せ配置は anchor x 'right' ＋ sub align 'left'）**。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs` → 報告。10/11 は日曜なのでアプリ枠なし
- calendar は tourism-vol1（10/25）まで。10/26 以降のテーマを2件追加（候補: ヨガ・ピラティス、学習塾 Vol.2（受験）、観葉植物・園芸、カフェ・パン屋）

## 2026-10-10 向け（翌朝の自分への引き継ぎ）
- 実装済み: interview（10/10 Release 予定）、expo（10/11）、english（10/12）、care（10/13）、game（10/14）。`node factory/calendar.mjs next-design` は `study-vol1`（10/15・資格・勉強法）を返すはずなので、それを20デザイン実装する。brief は calendar.json の study-vol1 を参照（白・ネイビー #0b1f3a・マーカー黄 #ffe58a・赤 #d7263d・ブルー #2b6cb0・グレー #6b7a90、Noto Sans JP 700/900 / BIZ UDPGothic / Zen Kaku Gothic New 500 / M PLUS 1p 900 / Klee One は1つだけ）。school-vol1（黒板）・english-vol1（明るい英字）と被らない「自習ノート・情報整理」。実在の試験名・教材名は不可
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ。入れた後に count=20 を確認
- 毎朝の定型: デザイン → quick → 目視 → full → `node factory/gen_gallery.mjs` → `node factory/base_kit.mjs` → 報告。10/10 は土曜なのでアプリ枠なし
- note No.26 は Drive 投入済み（本文 Doc・台帳・キャラ挿絵プロンプト）。公開は人間。土曜の報告で「公開待ち No.24/25/26」と一言
- telop/index.html のヘッダーのパック名リストは 10/9 に 1 行省略に変更（パックが増えても崩れない）。他の demo ページも同様の表示があれば同じ対処
- calendar は funeral-vol1（10/23）まで。10/24 以降のテーマを2件追加（候補: 不用品回収・引越し、観光協会・インバウンド、学習塾 Vol.2（受験）、ヨガ・ピラティス）

## 2026-10-09 向け（翌朝の自分への引き継ぎ）
- 実装済み: car（10/9 Release 予定）、interview（10/10）、expo（10/11）、english（10/12）、care（10/13）。`node factory/calendar.mjs next-design` は `game-vol1`（10/14・ゲーム攻略・解説）を返すはずなので、それを20デザイン実装する。brief は calendar.json の game-vol1 を参照（黒 #111・白・ネオングリーン #39ff14・サイバー青 #00e5ff・赤 #d7263d・黄 #ffcf4a、DotGothic16 / M PLUS 1p 900 / Noto Sans JP 900 / Dela Gothic One / Zen Kaku Gothic New 500）。stream-vol1（st-*）のネオン管・ピクセルと被らない「情報パネル・HUD 風」。実在のゲームタイトル・キャラ名は不可
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ。入れた後に count=20 を確認
- 10/9 は金曜なのでアプリ枠あり。新作ではなく「note No.26 の仕上げ」（content/note/2026-10-08-30packs/ に下書きあり。記事の型 v2 で ■ 見出し 3〜5、ヘッダーは factory/note_header.mjs、挿絵は 1280×640 フラット、CTA は相談窓口）→ Drive の投稿パックへ body.txt とガイド
- 毎朝の定型: デザイン実装 → quick → 目視 → full → `node factory/gen_gallery.mjs`（無いパックだけ）→ `node factory/base_kit.mjs` → 報告
- calendar は nursery-vol1（10/21）まで。10/22 以降のテーマを2件追加（候補: ネイル・まつげサロン、葬儀・終活、不用品回収・引越し、学習塾 Vol.2（受験）、観光協会・インバウンド）

## 2026-10-08 向け（翌朝の自分への引き継ぎ）
- 実装済み: agri（10/8 Release 予定）、car（10/9）、interview（10/10）、expo（10/11）、english（10/12）。`node factory/calendar.mjs next-design` は `care-vol1`（10/13・介護・福祉施設紹介）を返すはずなので、それを20デザイン実装する。brief は calendar.json の care-vol1 を参照（白・やさしいオレンジ #f5a623・ミント #9bd3c7・ベージュ #e8dcc5・グレー #6b7a90・ブラウン #6b4423、Zen Maru Gothic 700/900 / BIZ UDPGothic 700 / Kiwi Maru / Noto Sans JP 700）。clinic-vol1（cl-*）と被らない「丸く・温かく・大きめ文字」。効果の断定・実在の施設名は不可
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ。入れた後に count=20 を確認
- 10/8 は木曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack care-vol1 --quick` で contact_sheet を確認
- **新パックを足したら商品画像も**: `node factory/gen_gallery.mjs`で factory/gallery に無いパックだけ生成 → `node factory/base_kit.mjs` で items.csv を更新（10/7 に 8 パック分まとめて生成した。以後は毎朝 1 パック分）。--all で全パック作り直し
- calendar は realestate-vol2（10/19）まで。10/20 以降のテーマを2件追加（候補: スポーツ Vol.2（部活・大会）、ネイル・まつげサロン、保育園・幼稚園、葬儀・終活）

## 2026-10-07 向け（翌朝の自分への引き継ぎ）
- 実装済み: bousai（10/7 Release 予定）、agri（10/8）、car（10/9）、interview（10/10）、expo（10/11）。`node factory/calendar.mjs next-design` は `english-vol1`（10/12・英語学習・語学レッスン）を返すはずなので、それを20デザイン実装する。brief は calendar.json の english-vol1 を参照（白・ネイビー #0b1f3a・スカイブルー #7cc4ff・イエロー #ffcf4a・コーラル #ff6b6b は NG のみ、Dela Gothic One / Noto Sans JP 700/900 / Zen Kaku Gothic New 500 / M PLUS 1p 900）。school-vol1（黒板）と被らない「明るい・英字主体」。実在のスクール名・教材名・試験名は不可
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72、accent.side は left/top/bottom のみ。入れた後に count=20 を確認
- 10/7 は水曜なのでアプリ枠あり。roadmap は全部 built なので、新作ではなく **購入者向け FAQ（factory/bundle/faq.md、10/6 作成）を各パックの BASE 説明文の末尾に流し込む仕組み**を作る: factory/base_kit.mjs の description に FAQ の短縮版（5問）を追記するオプション `--faq`。それが済んだら「使い方動画の 60 秒台本」（factory/bundle/howto-script.md）
- calendar は money-vol1（10/17）まで。10/18 以降のテーマを2件追加（候補: 不動産 Vol.2、ネイル・美容 Vol.2、保険・金融は money と被るので避ける、スポーツ Vol.2（部活・大会）、ペット Vol.2（しつけ・病院））

## 2026-10-06 向け（翌朝の自分への引き継ぎ）
- 実装済み: consult（10/6 Release 予定）、bousai（10/7）、agri（10/8）、car（10/9）、interview（10/10）。`node factory/calendar.mjs next-design` は `expo-vol1`（10/11・展示会・イベントレポート）を返すはずなので、それを20デザイン実装する。brief は calendar.json の expo-vol1 を参照（白・黒・イベントブルー #2b6cb0・オレンジ #ff7a00・黄 #ffcf4a・グレー #6b7a90、Noto Sans JP 700/900 / Dela Gothic One / Zen Kaku Gothic New 500 / M PLUS 1p 900）。実在の展示会名・企業名は不可
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72。box.accent.side は left/top/bottom のみ（right は無い）。デザイン数は入れた後に必ず count=20 を確認（interview は 21 個書いて 1 つ削った）
- 10/6 は火曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack expo-vol1 --quick` で contact_sheet を確認
- calendar は study-vol1（10/15）まで。10/16 以降のテーマを2件追加（候補: 介護は 10/13 で入れた。残り候補: 地域イベント・祭り、不動産 Vol.2、ネイル・美容 Vol.2、英語以外の語学、保険・金融）
- 月曜に作ったアプリのセット listing（factory/bundle/app-sets.md）と shop の「ツール セット」欄は push 済み。製品版 ZIP の作り方は app-sets.md の冒頭

## 2026-10-05 向け（翌朝の自分への引き継ぎ）
- 実装済み: clinic（10/5 Release 予定）、consult（10/6）、bousai（10/7）、agri（10/8）、car（10/9）。`node factory/calendar.mjs next-design` は `interview-vol1`（10/10・インタビュー・対談）を返すはずなので、それを20デザイン実装する。brief は calendar.json の interview-vol1 を参照（黒・白・グレー #6b7a90・ゴールド #c9a227・濃紺 #0b1f3a、Shippori Mincho B1 / Zen Old Mincho / Noto Sans JP 500/700 / Zen Kaku Gothic New 500）。business（企業VP）の名前・役職と被らないよう「細い・静か・明朝」。実在の人名・企業名は不可
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40（明朝は +6 くらい大きめ）。tag 'above' は anchor y 'bottom'、bar は align 'center'、deco triangleLeft は size 56・gap 72（gap 10 だと箱の下に隠れて見えない）
- 10/5 は月曜。アプリは roadmap #1〜#10 が全部 built なので、新作ではなく **アプリのセット販売 listing** を作る: (a)「編集者の道具箱」SRT 分割＋ナレ尺計算＋単価計算 ¥1,980、(b)「中小企業の広報セット」SNS カレンダー＋ショート動画テロップ（shorts-vol1）¥2,480。factory/bundle/sets.md に A/B/C セットの書式があるので同じ形で足し、shop/links.json の sets にもキーを用意する
- calendar は care-vol1（10/13）まで。10/14 以降のテーマを2件追加（候補: ゲーム攻略・解説、不動産 Vol.2、資格・勉強法、地域イベント・祭り）

## 2026-10-04 向け（翌朝の自分への引き継ぎ。Codex は 10/2 に停止判断済み）
- 実装済み: travel（10/4 Release 予定）、clinic（10/5）、consult（10/6）、bousai（10/7）、agri（10/8）。`node factory/calendar.mjs next-design` は `car-vol1`（10/9・車・バイク紹介）を返すはずなので、それを20デザイン実装する。brief は calendar.json の car-vol1 を参照（黒・白・メタルグレー #8a8f98・レーシングレッド #d7263d・イエロー #ffcf4a・ブルー #2b6cb0、Noto Sans JP 900 / Dela Gothic One / M PLUS 1p 900 / DotGothic16 / Zen Kaku Gothic New 500）。実在メーカー名・車名は不可（「〇〇（車種名）」）
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40 で最初から書く。tag は position 'left' / 'above' のみ。tag 'above' は anchor y 'bottom'、bar は align: 'center'、deco triangleLeft は size 36 以上
- 10/4 は日曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack car-vol1 --quick` で contact_sheet を確認
- calendar は expo-vol1（10/11）まで。10/12 以降のテーマを2件追加すること（候補: 英語学習・語学、ゲーム攻略・解説、介護・福祉、不動産 Vol.2）
- 月曜（10/5）はアプリの日。roadmap は #1〜#10 まで全部 built なので、月曜の朝に「アプリ 10 本のセット販売 listing（編集者の道具箱 3 本 ¥1,980／中小企業の広報セット ¥2,480）」を作る方に時間を使う（新アプリより売り場づくり優先）

## 2026-10-03 向け
- 実装済み: diy（10/3 Release 予定）、travel（10/4）、clinic（10/5）、consult（10/6）、bousai（10/7）、apps/sns-calendar（金曜のアプリ #7）。`node factory/calendar.mjs next-design` は `agri-vol1`（10/8・農業・産直・道の駅）を返すはずなので、それを20デザイン実装する。brief は calendar.json の agri-vol1 を参照（土ブラウン #6b4423・葉グリーン #3f8f3f・クラフト紙 #e8dcc5・白・トマト赤 #d7263d は値札のみ、Zen Maru Gothic 700/900 / Kiwi Maru / Yusei Magic / Noto Sans JP 700）。gourmet（食べる側）と分けて「作る・売る側」。実在の産地ブランド名・JA 名は不可
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40 で最初から書く。tag は position 'left' / 'above' のみ。tag 'above' は anchor y 'bottom'、bar は align: 'center'
- 10/3 は土曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack agri-vol1 --quick` で contact_sheet を確認
- calendar には interview-vol1（10/10・インタビュー・対談）・expo-vol1（10/11・展示会・イベントレポート）を追加済み。未実装は agri／car／interview／expo の4件

## 2026-10-02 向け
- 実装済み: music（10/2 Release 予定）、diy（10/3）、travel（10/4）、clinic（10/5）、consult（10/6）。`node factory/calendar.mjs next-design` は `bousai-vol1`（10/7・防災・自治体広報）を返すはずなので、それを20デザイン実装する。brief は calendar.json の bousai-vol1 を参照（白・黒・防災オレンジ #ff7a00・警戒黄 #ffcf4a・危険赤 #d7263d・紫 #7a3cff・自治体ブルー #2b6cb0、BIZ UDPGothic 700 / Noto Sans JP 900 / M PLUS 1p 900）。「警戒レベル」は tag 差し替えで 3/4/5 → 黄/赤/紫。「訓練です」常時表示ラベルを忘れずに。実在の自治体名・学校名は不可
- 文字サイズは主文 66〜84・tag 44〜52・sub 36〜40 で最初から書く（consult はこのサイズで一発で通った）。tag は position 'left' / 'above' のみ。tag を 'above' にする時は anchor y を 'bottom' にする（'top' だと画面上端にかかる）。box type 'bar' は align: 'center' を付けないと左寄せになる
- 10/2 は金曜なのでアプリも1本。roadmap の未着手は #7（SNS 投稿カレンダー ¥980）。**#7 を実装**（apps/sns-calendar/、月間カレンダーに投稿予定（媒体・タイトル・素材の有無・担当）を入れて、週次一覧・媒体別の本数・CSV／ICS 出力、テンプレ（週3投稿・毎日ショート）、DEMO は当月のみ）。listing.md・README.txt・apps/index.html のカード追加を忘れずに
- 完了後 `node factory/build_pack.mjs --pack bousai-vol1 --quick` で contact_sheet を確認
- calendar は car-vol1（10/9）まで。10/10 以降のテーマを2件追加すること（候補: インタビュー・対談、展示会・イベントレポート、ゲーム攻略・解説、英語学習）

## 2026-10-01 向け
- 実装済み: pet（10/1 Release 予定）、music（10/2）、diy（10/3）、travel（10/4）、clinic（10/5）、apps/rate-calc（水曜のアプリ #6）。`node factory/calendar.mjs next-design` は `consult-vol1`（10/6・士業・コンサル解説）を返すはずなので、それを20デザイン実装する。brief は calendar.json の consult-vol1 を参照（ネイビー #0b1f3a・白・グレー #6b7a90・信頼ブルー #2b6cb0・注意赤 #d7263d・黄 #ffcf4a、Noto Sans JP 700/900 / BIZ UDPGothic / Zen Kaku Gothic New）。business-vol1（企業VP）・clinic-vol1（cl-*）と被らない「制度・数字・注意喚起」中心に。法令名は「〇〇法」でぼかす
- 文字サイズは主文 60〜84・tag 36〜44・sub 32〜38（ブロックを書いたら size を一括 1.25〜1.3 倍。clinic は 1.28 倍でちょうどよかった）。tag は position 'left' / 'above' のみ
- 10/1 は木曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack consult-vol1 --quick` で contact_sheet を確認
- calendar には agri-vol1（10/8・農業・産直）・car-vol1（10/9・車・バイク紹介）を追加済み。未実装は consult／bousai／agri／car の4件

## 2026-09-30 向け
- 実装済み: cooking（9/30 Release 予定）、pet（10/1）、music（10/2）、diy（10/3）、travel（10/4）。`node factory/calendar.mjs next-design` は `clinic-vol1`（10/5・医療・クリニック案内）を返すはずなので、それを20デザイン実装する。brief は calendar.json の clinic-vol1 を参照（白・清潔ブルー #2b6cb0・ミント #9bd3c7・グレー #6b7a90・注意のみ赤、BIZ UDPGothic 700 / Noto Sans JP 700 / Zen Kaku Gothic New）。効果を断定する文言は入れない
- 文字サイズは主文 60〜84・tag 36〜44・sub 32〜38（ブロックを書いたら size を一括 1.2 倍）。tag は position 'left' / 'above' のみ
- 9/30 は水曜なのでアプリも1本。roadmap の未着手は #6（動画編集 単価計算・時給見える化 ¥980）と #7（SNS 投稿カレンダー ¥980）。**#6 を推奨**（apps/rate-calc/、案件の見積額と実作業時間を入れると時給・月商換算・目標時給に対する適正単価を表示。案件テンプレ（YouTube 1本・企業VP・ショートドラマ・結婚式）、複数案件の一覧と月間集計、CSV、DEMO は案件3件まで）。listing.md・README.txt・apps/index.html のカード追加を忘れずに
- 完了後 `node factory/build_pack.mjs --pack clinic-vol1 --quick` で contact_sheet を確認
- calendar には consult-vol1（10/6）・bousai-vol1（10/7）を追加済み

## 2026-09-29 向け
- 実装済み: school（9/29 Release 予定）、cooking（9/30）、pet（10/1）、music（10/2）、diy（10/3）、apps/narration-timer（月曜のアプリ #9）。`node factory/calendar.mjs next-design` は `travel-vol1`（10/4・旅行・ホテル紹介）を返すはずなので、それを20デザイン実装する。brief は calendar.json の travel-vol1 を参照（白・ネイビー #0b1f3a・空色 #7cc4ff・サンド #e8dcc5・価格だけ赤 #d7263d、Noto Sans JP 700/900 / Zen Maru Gothic 700 / Shippori Mincho B1 / M PLUS 1p 900）
- gourmet-vol1（g-*）の旅要素と被らない「宿・移動・行程」中心に。文字サイズは主文 60〜84・tag 36〜44・sub 32〜38（ブロックを書いたら size を一括 1.2 倍）。tag は position 'left' / 'above' のみ
- 9/29 は火曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack travel-vol1 --quick` で contact_sheet を確認
- calendar は clinic（10/5）まで。10/6 以降のテーマを2件追加すること（候補: 士業・コンサル解説、防災・自治体広報、農業・産直、ゲーム攻略）

## 2026-09-28 向け
- 実装済み: fitness（9/28 Release 予定）、school（9/29）、cooking（9/30）、pet（10/1）、music（10/2）。`node factory/calendar.mjs next-design` は `diy-vol1`（10/3・DIY・ハンドメイド）を返すはずなので、それを20デザイン実装する。brief は calendar.json の diy-vol1 を参照（木目ブラウン #8a5a2b・クラフト紙 #d9c39a・工具オレンジ #ff7a00・ボード緑 #3f8f3f、Zen Kaku Gothic New 700 / M PLUS 1p 900 / Kiwi Maru / Yusei Magic）。cooking-vol1（ck-*）と被らない形に
- 文字サイズは主文 60〜84・tag 36〜44・sub 32〜38 を基準（16:9 で小さく見えがち。ブロックを書いたら size を一括 1.2〜1.25 倍にするのが早い）。tag は position 'left' / 'above' のみ
- 9/28 は月曜なのでアプリも1本。roadmap の未着手は #6（単価計算）・#7（SNS 投稿カレンダー）・#9（ナレーション尺計算）。**#9 を推奨**（apps/narration-timer/、原稿を貼ると文字数→秒数を読み上げ速度別（ゆっくり 250字/分・標準 300・速め 350）に計算、段落ごとの尺表、目標尺に対する過不足、SRT 分割ツールへの受け渡し（同じ分割ロジックで字幕枚数の目安）、無料デモ=1,000字まで／Pro ¥980）。listing.md・README.txt・apps/index.html のカード追加を忘れずに
- 完了後 `node factory/build_pack.mjs --pack diy-vol1 --quick` で contact_sheet を確認

## 2026-09-27 向け
- 実装済み: recruit（9/27 Release 予定）、fitness（9/28）、school（9/29）、cooking（9/30）、pet（10/1）。`node factory/calendar.mjs next-design` は `music-vol1`（10/2・音楽・ライブ映像）を返すはずなので、それを20デザイン実装する。brief は calendar.json の music-vol1 を参照（黒・白・ゴールド #c9a227・ワイン #7a1f3d・スモーキーブルー #3a506b、Zen Old Mincho 900 / Shippori Antique B1 / Zen Kaku Gothic New 500 / Train One）
- tv-vol1 の music-neon（ネオン）・stream-vol1（配信）と被らない「歌詞・曲名・クレジット」中心に。歌詞テロップは中央・細ゴシック・薄い帯。文字サイズは主文 56〜80・tag 32〜40・sub 30〜36 を基準
- 9/27 は日曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack music-vol1 --quick` で contact_sheet を確認
- calendar は diy（10/3）まで。10/4 以降のテーマを2件追加すること（候補: 旅行・ホテル紹介、医療・クリニック案内、士業・コンサル解説、防災・自治体広報）

## 2026-09-26 向け
- 実装済み: beauty（9/26 Release 予定）、recruit（9/27）、fitness（9/28）、school（9/29）、cooking（9/30）。`node factory/calendar.mjs next-design` は `pet-vol1`（10/1・ペット動画）を返すはずなので、それを20デザイン実装する。brief は calendar.json の pet-vol1 を参照（クリーム #fff3d6・ブラウン #8a5a2b・ピンク #ffb3c6・水色 #bfe3ff、Zen Maru Gothic 900 / Hachi Maru Pop / Kiwi Maru / Mochiy Pop One）
- kids-vol1（k-*）と被らない「丸くて柔らかい・縁取り薄め」の表現に。文字サイズは主文 56〜80・tag 32〜40・sub 30〜36 を基準（16:9 で小さく見えがち）。renderer の tag は position 'left' / 'above' のみ（'right' は無い。右に付けたいときは sub の position 'right' を使う）
- 9/26 は土曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack pet-vol1 --quick` で contact_sheet を確認
- calendar には music-vol1（10/2）・diy-vol1（10/3）を追加済み。さらに先のテーマが必要なら候補: 旅行・ホテル紹介、医療・クリニック案内

## 2026-09-25 向け（最終2: school-vol1 も 9/25 未明に先行実装済み）
- 実装済み: realestate（9/25 Release 済み）、beauty（9/26）、recruit（9/27）、fitness（9/28）、school（9/29）、apps/anniversary-sheet。`node factory/calendar.mjs next-design` は `cooking-vol1`（9/30・料理レシピ）を返すはずなので、それを20デザイン実装する。brief は calendar.json の cooking-vol1 を参照
- 実装のコツ: 16:9 プレビューで小さく見えがちなので、文字サイズは「主文 56〜80、tag 32〜40、sub 30〜36」を基準に（school-vol1 は一括 1.25 倍で調整した）。sub に box を付けるときは padX 18〜24
- 9/25 は金曜だがアプリは実装済みなので不要。完了後 `node factory/build_pack.mjs --pack cooking-vol1 --quick` で contact_sheet を確認

## 2026-09-25 向け（最終: 9/24 夜に fitness-vol1 も先行実装済み・旧）
- 実装済み: realestate（9/25 Release）、beauty（9/26）、recruit（9/27）、fitness（9/28）、apps/anniversary-sheet。`node factory/calendar.mjs next-design` は `school-vol1`（9/29・学校・塾・オンライン講座）を返すはずなので、それを20デザイン実装する。brief は calendar.json の school-vol1 を参照（黒板緑 #2e5a4a＋チョーク文字 Klee One、ノート罫線風、「例題」「解答」「レベル: 基礎／標準／応用」は tag 差し替え）
- kids-vol1（k-*）と被らない「中高生〜社会人向けの板書・ノート風」にする。business-vol1 の b-point／b-agenda とも別の形に
- 9/25 は金曜だがアプリは実装済みなので不要。完了後 `node factory/build_pack.mjs --pack school-vol1 --quick` で contact_sheet を確認

## 2026-09-25 向け（再更新: 9/24 夜に recruit-vol1 も先行実装済み・旧）
- 実装済み: realestate-vol1（9/25 Release）、beauty-vol1（9/26）、recruit-vol1（9/27）、apps/anniversary-sheet（金曜のアプリ）。`node factory/calendar.mjs next-design` は `fitness-vol1`（9/28）を返すはずなので、それを20デザイン実装する。brief は calendar.json の fitness-vol1 を参照
- フィットネスは「ライム #b6ff00・オレンジ #ff7a00・黒・白・ティール #0e8a7a」、Noto Sans JP 900 / M PLUS 1p 900 / Dela Gothic One / Zen Kaku Gothic New。数字（レップ数・秒・kcal・kg）を M PLUS 1p 900 で大きく。sports-vol1 の sp-time（タイム大数字）・sp-streak（連勝）と被らない形にする
- 9/25 は金曜だがアプリは実装済みなので不要。完了後 `node factory/build_pack.mjs --pack fitness-vol1 --quick` で contact_sheet を確認

## 2026-09-25 向け（更新: 9/24 午後に beauty-vol1 とアプリ #5 を先行実装済み・旧）
- `realestate-vol1`（9/25 分）は Claude が実装済み。`beauty-vol1`（9/26 分）と `apps/anniversary-sheet`（金曜のアプリ #5）も 9/24 に先行実装済み（quick/full ビルド・Playwright 確認済み）
- `node factory/calendar.mjs next-design` は `recruit-vol1`（採用・会社紹介）を返すはずなので、それを20デザイン実装する。brief は calendar.json の recruit-vol1 を参照（社員名＋部署＋入社年／「Q. 入社の決め手は？」／数字で見る会社／1日の流れ／福利厚生タグ／募集職種／エントリー CTA／社長メッセージ引用／オフィス紹介ラベル／先輩の一言 吹き出し。色: 白・ネイビー #0b1f3a・ティール #0e8a7a・イエロー #ffcf4a・コーラル #ff6b5b）
- business-vol1（b-*）の名前肩書き・数値実績、realestate-vol1（re-*）の情報ラベルと被らない「人」寄りの表現にする。renderer の `sub.padX`（余白）は sub に box を付けるときに 18〜24 を指定する
- 9/25 は金曜だがアプリは実装済みなので不要。完了後 `node factory/build_pack.mjs --pack recruit-vol1 --quick` で contact_sheet を確認

## 2026-09-25 向け（旧）
- `realestate-vol1`（9/25 分）は Claude が 9/24 に実装済み（20デザイン・quick/full ビルド確認済み）。`node factory/calendar.mjs next-design` は `beauty-vol1`（美容・サロン・ファッション）を返すはずなので、それを20デザイン実装する
- 美容は「くすみカラー・細い明朝・余白」。フォント: Shippori Mincho B1 800 / Zen Old Mincho 900 / Zen Kaku Gothic New 500・700 / Zen Maru Gothic 700 / Klee One（手書き）。色: くすみピンク #e8b4b8・ベージュ #f3e9d2・グレージュ #d8cfc4・ゴールド #c9a227・白・墨 #2b2b2b・セージ #9bb5a0。glow や太い strokes は使わない。wedding-vol1（w-*）と被らない形にする（wedding は式典、beauty は「手順・商品・Before/After」）
- renderer に `sub.padX` / `sub.padY` を足した（未指定なら従来どおり）。sub に box を付けるときは padX 18〜24 を指定し、align: 'left' のときは indent = padX - 14 にすると主文の箱と左端が揃う（realestate-vol1 の re-madori を参照）
- 種類の例: 「Before」「After」（tag text を variant で差し替え、上部角に小さく）／「本日のメニュー」章タイトル／手順「STEP 1」＋本文／使用アイテム「〇〇（商品名は伏せる）」ラベル／所要時間「約60分」／価格「¥5,500（税込）」／「初回限定 20%OFF」ピル／「予約はプロフィールから」CTA／「ポイント」ふせん／「Q. 髪質が硬くても大丈夫？」Q&A／「お客様の声」引用（明朝・鉤括弧）／「今日のコーデ」章タイトル／「カラー: ミルクティーベージュ」小ラベル／「NG」「OK」（tag 差し替え）／「セルフケアのコツ」手書き／「季節限定」リボン／「営業時間 10:00〜19:00」／「スタッフ紹介」名前＋役職（wedding のエンドロールとは別の形）／「保存して後で見る」（shorts の CTA と別の形）／「肌にやさしい」ピル
- 実在のブランド名・商品名・サロン名は不可（「〇〇サロン」「〇〇（商品名）」）
- 9/25 は金曜なのでアプリも1本。roadmap の未着手最優先は #5「周年記念動画 ヒアリングシート＆構成案ジェネレーター」（無料・営業導線。apps/anniversary-sheet/、質問に答えると構成案（章立て・尺・必要素材・撮影日数の目安）と見積レンジを A4 で印刷、JSON 保存。CTA は「相談窓口」への導線）。DEMO 不要（無料配布）だが listing.md（無料配布の説明）と README.txt は付ける
- 完了後 `node factory/build_pack.mjs --pack beauty-vol1 --quick` で contact_sheet を確認

## 2026-09-24 向け
- `stream-vol1`（9/24 分）は Claude が 9/23 に実装済み（20デザイン・quick/full ビルド確認済み）。`node factory/calendar.mjs next-design` は `realestate-vol1`（不動産・物件紹介）を返すはずなので、それを20デザイン実装する
- 不動産は「情報ラベル・清潔感・信頼」。フォント: Noto Sans JP 700/900 / Zen Kaku Gothic New 700 / BIZ UDPGothic 700 / M PLUS 1p 900（価格の数字）。色: ネイビー #0b1f3a・白・ベージュ #f3e9d2・グリーン #0e8a7a・アクセントに赤 #d7263d（価格・おすすめ）。box は rect / round の小さめラベルと、下部の情報帯（bar）。装飾は少なめ（dotsLeft / lineBottom 程度）
- 種類の例: 間取り「2LDK」大文字＋sub「専有面積 58.2㎡」／「駅徒歩5分」ピル／「築12年」／家賃「8.5万円」（tag '家賃'、数字を M PLUS 1p 900 で大きく）／販売価格「3,980万円」／「おすすめポイント」タグ＋本文／「内見予約はこちら」CTA／部屋名ラベル「リビング 12帖」「キッチン」「バルコニー」／「南向き・角部屋」ピル2連／「ペット可」「駐車場あり」設備アイコン風ラベル／「周辺環境」章タイトル／「スーパー 徒歩3分」／「リフォーム済み」帯／「管理費 8,000円」小ラベル／注意「※写真は同タイプの別室です」／物件名「〇〇マンション 302号室」下部帯（bar）／「NEW」「値下げ」スタンプ（tag text を variant で差し替え）／「担当者コメント」吹き出し／「お問い合わせ」電話番号欄（数字はダミー 000-0000-0000）
- 実在の不動産会社名・駅名・地名は不可（「〇〇駅」「〇〇市」）。business-vol1 の b-number（数値実績）と被らない形にする
- 9/24 は木曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack realestate-vol1 --quick` で contact_sheet を確認

## 2026-09-23 向け
- `wedding-vol1`（9/23 分）は Claude が 9/22 に実装済み（20デザイン・quick/full ビルド確認済み）。`node factory/calendar.mjs next-design` は `stream-vol1`（配信・ゲーム実況）を返すはずなので、それを20デザイン実装する
- 配信は「ネオン・ピクセル・サイバー」。フォント: DotGothic16 / Train One / Dela Gothic One / M PLUS 1p 900 / Noto Sans JP 900。色: シアン #00e5ff・マゼンタ #ff2d95・ライム #b6ff00・パープル #7a3cff・黒 #0b0b14。glow を主役にし、strokes は細め。tv-vol1 の `game-window` / `music-neon`、shorts-vol1 の `s-neon-outline` と被らない形にする
- 種類の例: 「LIVE」赤ドット付きピル（tag で ●）／「配信中」／「コメント募集中」／「初見さん歓迎」／「今日の目標」（sub で目標内容）／「クリア！」バースト／「GAME OVER」ピクセル／「ランク」（tag で S/A/B を variant 差し替え）／「視聴者参加型」／告知「次回配信」＋日時／「休憩中」／「BGM:」曲名欄／注意事項「ネタバレ注意」／「チャンネル登録・高評価」／「切り抜きOK」／「メンバー限定」／「おつかれさま」エンド／「質問コーナー」／「ハイライト」／「同時接続 1,234」数字強調
- 実在ゲーム名・配信サイト名・配信者名は不可（「〇〇（ゲーム名）」「〇〇さん」）
- 9/23 は水曜なのでアプリも1本。Claude の提案どおり roadmap #10「BASE 商品ギャラリー画像ジェネレーター（社内ツール）」を `apps/base-gallery/` に実装する（各パックの contact_sheet と個別プレビューから 1280×1280 の商品画像 5枚（表紙・デザイン一覧・使い方・同梱物・比較表）を Canvas で生成、PNG 一括 DL。DEMO フラグ不要・listing.md 不要・社内用と README に明記）。時間が無ければ #5「周年記念動画 ヒアリングシート」でもよい
- 完了後 `node factory/build_pack.mjs --pack stream-vol1 --quick` で contact_sheet を確認

## 2026-09-22 向け
- `season-autumn-vol1`（9/22 分）と `apps/call-sheet` は Claude が 9/21 に実装済み。`node factory/calendar.mjs next-design` は `wedding-vol1`（結婚式・イベント映像）を返すはずなので、それを20デザイン実装する
- 結婚式は「上品・余白・細め」。フォント: Shippori Mincho B1 800 / Zen Old Mincho 900 / Zen Kaku Gothic New 700（letterSpacing 0.2〜0.4 で英字を軽く）。色: 白・ゴールド #c9a227・くすみピンク #e8b4b8・ネイビー #0b1f3a・グレージュ #d8cfc4。装飾は lineTop/lineBottom の細線、sparkle 控えめ、ring は使わない
- 種類の例: 新郎新婦名＋日付「Taro & Hanako 2026.10.10」／「Thank you」／章「Prologue」「Opening」「Ending」／席次風「Table 1」／メッセージ引用（両親へ）／乾杯「Cheers!」／余興「Entertainment」／エンドロール（スタッフ名＋役職、2行）／スタッフロール見出し／周年「創立30周年」／表彰「感謝状」／「Welcome」／「ご来場ありがとうございました」／日付スタンプ／会場名タグ／「Happy Wedding」／「Congratulations」／プロフィール「1995年 名古屋生まれ」／「ここに写真」注釈（※写真はイメージ）
- 実在の式場名・人名は不可（「山田 太郎・花子」「〇〇ホテル」）。tv-vol1 の documentary / romance と被らない形にする
- 9/22 は火曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack wedding-vol1 --quick` で contact_sheet を確認

## 2026-09-21 向け
- `sports-vol1`（9/21 分）は Claude が 9/20 に先行実装済み。`node factory/calendar.mjs next-design` は `season-autumn-vol1`（季節イベント）を返すはずなので、それを20デザイン実装する
- 4シーズンを5デザインずつ: ハロウィン（紫#5b1a8a・オレンジ#ff7a00・黒、ギザギザ吹き出し burst、コウモリ風は deco で表現できないので色と形で）／紅葉・秋の味覚（暖色、筆文字 Yuji Syuku、Kaisei Decol）／クリスマス（赤#c8102e・緑#0b6b3a・金 GOLD、sparkle deco）／年末年始（和風・金赤、Shippori Mincho B1、Zen Old Mincho、「謹賀新年」「今年もお世話になりました」）
- 種類の例: 「Happy Halloween」「本日のイベント」「トリック・オア・トリート」「仮装コンテスト」／「紅葉狩り」「秋の味覚フェア」「読書の秋」／「Merry Christmas」「クリスマス限定」「イルミネーション点灯」「プレゼント企画」／「謹賀新年」「今年もありがとうございました」「年末セール」「初売り」「あけましておめでとう」「新年の抱負」
- 実在のイベント名・店舗名・キャラクター名は不可。gourmet-vol1 の `g-season`（季節限定グラデ）と被らない形にする
- 9/21 は月曜（祝日）なのでアプリも1本。roadmap の未着手最優先は #5「周年記念動画ヒアリングシート＆構成案ジェネレーター」（無料・営業導線）か #8「撮影香盤表ジェネレーター」（¥1,480・invoice-maker の印刷レイアウト流用）。#8 を推奨（apps/call-sheet/。シーン／時刻／場所／キャスト／機材／備考の行編集、A4 横印刷、CSV 書き出し、DEMO は10行まで）
- 完了後 `node factory/build_pack.mjs --pack season-autumn-vol1 --quick` で contact_sheet を確認

## 2026-09-20 向け
- `kids-vol1`（9/20 分）は Claude が 9/19 に先行実装済み。`node factory/calendar.mjs next-design` は `sports-vol1`（スポーツ中継・速報）を返すはずなので、それを20デザイン実装する
- スポーツは「スピード感・対戦・記録」。フォント: Noto Sans JP 900 / Dela Gothic One / M PLUS 1p 900 / Train One。skew（斜め帯）と font.skew（斜体）、SILVER/GOLD グラデ、赤青の対戦カラー（#e60012 vs #0050c8）。tv-vol1 の `sports`（速報）と被らない形にする
- 種類の例: スコアボード「3 - 1」（tag でチーム略称）／選手名＋背番号（tag '10'）／速報「ゴール！」バースト／ハイライト「HIGHLIGHT」英字帯／勝利「WIN」・敗北「LOSE」（tag text を variant で）／記録更新「自己ベスト更新」／タイム表示「9.98」大数字／前半・後半「前半 23分」／対戦カード「A vs B」（deco sideBars）／順位「1位」メダル風（GOLD/SILVER/BRONZE variants）／実況風ツッコミ「決まった！」／MVP／延長戦／逆転／解説コメント／会場・日時／天候「気温28℃」／連勝「5連勝中」／応援「がんばれ！」／リプレイ「REPLAY」
- 実在チーム名・大会名・選手名は不可（「〇〇FC」「山田 太郎」）
- 9/20 は日曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack sports-vol1 --quick` で contact_sheet を確認

## 2026-09-19 向け（更新: 9/18 午前に gourmet-vol1 を先行実装済み）
- `gourmet-vol1` は Claude が 9/18 に実装済み（20デザイン・quick/full ビルド確認済み）。9/19 の Release は Actions が自動で作る。`node factory/calendar.mjs next-design` は `kids-vol1`（教育・子ども向けポップ）を返すはずなので、それを20デザイン実装する
- kids は「丸ゴシック・パステル・ドット・ステッカー風」。フォント: Zen Maru Gothic 900 / Mochiy Pop One / Hachi Maru Pop / Kiwi Maru / M PLUS 1p 900 / Potta One。色: パステル（#ffd6e0 #cde7ff #fff3b0 #d4f5d0 #e9d5ff）＋濃い縁取り（#3a3a3a / #5a3e2b）。tv-vol1 の `kids-pop`（レインボー＋白黒縁）と被らない表現に
- 種類の例: クイズ「もんだい」タグ／正解○・不正解×（tag text を variant で差し替え）／ひらがな見出し（Hachi Maru Pop）／「やってみよう！」／「ポイント」ふせん風（box round＋shadow ハード）／「おぼえておこう」／数字「①②③」（s-step と違う形: 星や丸）／「なまえ」記名欄風／「きょうのテーマ」ヘッダー／「せいかい！」バースト（burst 小さめ・パステル）／「おしい！」／レベル表示「レベル1」ピル／「まめちしき」吹き出し（speech）／「おわり」／英語「Let's try!」／せんせいのコメント（手書き）／「10びょう」カウント／「まとめ」／注意「おうちのひとといっしょに」／ハートやキラキラ deco（sparkle）
- サンプル文はひらがな多め・6〜12 文字。実在の教材・番組・キャラ名は不可
- 9/19 は土曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack kids-vol1 --quick` で contact_sheet を確認

## 2026-09-19 向け
- `business-vol1` と `apps/srt-splitter` は Claude が実装済み。`node factory/calendar.mjs next-design` は `gourmet-vol1`（グルメ・旅・Vlog）を返すはずなので、それを20デザイン実装する
- グルメ・旅は「暖色・手書き・和」。フォント: Yuji Syuku（筆）／Zen Antique Soft／Kaisei Decol／Klee One／Yusei Magic／Zen Maru Gothic 900／Shippori Mincho B1。色: 朱(#c8412b)・柿(#e8894a)・抹茶(#6b8e3d)・墨(#2b2b2b)・生成り(#f3e9d2)・金
- tv-vol1 の `gourmet-brush`（筆文字・朱帯）`travel`（ゆる旅）`vlog-natural` と被らない表現にする（帯の形・フォントを変える）
- 種類の例: 店名＋ジャンル（box tagleft 生成り＋朱アクセント）／料理名＋価格（sub 'right' で ¥ 表示）／「絶品」「名物」スタンプ（round 二重枠・朱）／地名タグ（pill 抹茶）／ロケ日・天気（小・右上）／「営業時間」情報バー／筆文字大見出し（Yuji Syuku＋和紙風 box）／手書きコメント（Klee One＋白フチ）／★評価（sample '★★★★☆ 4.3'）／「ここでしか食べられない」煽り／旅の目次「1日目」（skew 柿）／移動手段アイコン風「電車で30分」（pill）／グルメの温度感「アツアツ」（Mochiy Pop One＋朱グラデ）／「おすすめ」リボン（box ribbon）／注釈「※価格は税込」／お土産「お持ち帰りOK」／季節「秋限定」（紅葉色 grad）／締め「ごちそうさまでした」（明朝）／Vlog タイムスタンプ「AM 9:00」／「行ってみた」ハッシュタグ風
- サンプル文は 6〜14 文字、実在店名・チェーン名は不可（「〇〇食堂」「サンプル亭」）
- 9/19 は土曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack gourmet-vol1 --quick` で contact_sheet を確認

## 2026-09-18 向け
- `shorts-vol1` は Claude が実装済み（Release 済み）。`node factory/calendar.mjs next-design` は `business-vol1`（企業VP・セミナー）を返すはずなので、それを20デザイン実装する
- 企業VP は「落ち着き・信頼」。配色はネイビー(#0b1f3a)・チャコール(#2b2b2b)・ゴールド(#c9a227)・ホワイト・くすんだブルー(#3d6b9e)。装飾は細いライン（lineTop/lineBottom/sideBars）とアクセントバー（box.accent）まで。派手な縁取り・集中線は使わない
- 種類の例: 章タイトル（大見出し＋英字サブ「CHAPTER 01」）／見出し＋サブ見出し／ポイント番号「POINT 1」／名前・役職（tv-vol1 の business・news-name と被らない形: 下線タイプ・角丸カード）／数値実績「創業30年」「導入社数500社」／引用（社長メッセージ）／箇条書きの1行／セクション区切りの細帯／会社名ロゴ風（Zen Old Mincho）／Q&A の Q ラベル／注釈（※）／英語サブ付きミニマル／セミナー「本日のアジェンダ」／講師紹介／「まとめ」／「お問い合わせ」CTA（控えめ）／日付・会場／スライド番号風／キーワード強調（マーカー薄色）／締めの「ありがとうございました」
- フォント: Noto Sans JP 700/900、Zen Kaku Gothic New 700、Zen Old Mincho 900、Shippori Mincho B1 800、BIZ UDPGothic 700。サンプル文は企業VPらしく（「私たちが大切にしていること」「導入までの3ステップ」）。実在企業名は不可（「株式会社サンプル」）
- 9/18 は金曜なのでアプリも1本。roadmap の未着手最優先は #4「台本→SRT 字幕分割」（無料→Pro）か #5「周年記念動画ヒアリングシート」。#4 を推奨（apps/srt-splitter/。1行N文字で分割、尺は文字数比で自動配分、SRT/CSV 出力、DEMO は3分まで）。listing.md / README.txt / apps/index.html のリンクを忘れずに
- 完了後 `node factory/build_pack.mjs --pack business-vol1 --quick` が通ることを確認

## 2026-09-17 向け
- `news-vol1` は Claude が実装済み（Release 済み）。`node factory/calendar.mjs next-design` は `shorts-vol1`（縦動画専用）を返すはずなので、それを20デザイン実装する
- 縦動画パックの必須設定: 全デザインに `portraitScale: 1` を付ける。9:16 で中央に置くものは `anchor: { x: 'center', y: 'middle' }`、上部フックは `y: 'top', margin: 220`（スマホUIに隠れない位置）、下部CTAは `y: 'bottom', margin: 260`
- 種類の例: 中央ドーン（極太・3重縁取り）／上部フック「最後まで見て」／下部CTA「続きはプロフから」「保存して後で見る」／字幕バー（1行・黒半透明、BIZ UDPGothic）／ハイライトマーカー風（box underline 太め）／番号「①」ステップ表示／「結論」「NG例」「OK例」タグ／カウントダウン風 数字／引用「」／ハッシュタグ風 pill／注意書き小／Before→After／価格表示「¥」／質問「？」吹き出し／「保存必須」スタンプ風（skew + stroke）／セリフ風 手書きフォント
- フォント: Noto Sans JP 900 / Dela Gothic One / M PLUS 1p 900 / Zen Maru Gothic 900 / Yusei Magic / Mochiy Pop One。色はビビッド（黄・ピンク・シアン・白黒）で、tv-vol1 の `vlog-natural` `kids-pop` と被らないこと
- サンプル文は短く 6〜12 文字（例:「これ知らないと損」「保存して後で見る」「結論から言うと」）。実在アプリ名（TikTok/CapCut 等）はサンプル文・デザイン名に入れない（「縦動画風」まで）
- 9/17 は木曜なのでアプリ実装は不要。完了後 `node factory/build_pack.mjs --pack shorts-vol1 --quick` が通ることを確認し、contact_sheet.jpg で 9:16 のはみ出しがないか見る（--quick は 16:9 のみなので、`window.renderOne` を 1080×1920 で数枚試すとよい）

## 2026-09-16 向け
- `variety-vol1` は Claude が実装済み（Release 済み）。`node factory/calendar.mjs next-design` は `news-vol1` を返すはずなので、それを20デザイン実装する
- ニュース系は「読みやすさ」最優先: Noto Sans JP 900 / BIZ UDPGothic 700 / Zen Kaku Gothic New 900 を軸に、帯（box.type 'bar' / 'tagleft' / 'rect'）＋タグ（tag）＋サブ（sub）で構成。ネイビー(#0b2a5b)・赤(#b7001e)・黒(#111)・白の4色運用。装飾は控えめ（deco は lineTop/lineBottom/sideBars 程度）
- 種類の例: 速報／L字風の下帯／名前＋肩書き／場所・日時／記者リポート／気象警報（黄・赤）／選挙速報（当確）／株価・為替ボード／注意喚起（黄黒）／提供・協力／取材協力／再現VTR／専門家コメント／視聴者の声／続報／独自取材／ライブ中継LIVE／字幕（2行）／緊急地震速報風は作らない（誤認リスク）
- 既存の news-flash / news-name（tv-vol1）と被らないよう色・形を変える
- アプリは月水金のみ。9/16 は火曜なのでアプリ実装は不要

## 2026-09-15 向け
- 今日の pack は `variety-vol1`（バラエティ特化 20デザイン）。`telop/designs.js` の既存 `variety-tsukkomi` / `variety-odoroki` と被らない表現を優先: 集中線風の deco、爆発吹き出し（box.type 'brush' の jitter 大きめ）、3重縁取り、版ずれ、極太フォント（Dela Gothic One / Reggae One / RocknRoll One / Mochiy Pop One / Rampart One / Potta One）
- サンプル文は短い口語（例:「ウソでしょ！？」「ザワザワ…」「まさかの展開」「本人登場」「※スタッフが美味しくいただきました」）。実在番組名は不可
- 各デザインに variants を4色。黄・赤・青・緑・ピンク・白黒のどれか
- 完了後、`node factory/build_pack.mjs --pack variety-vol1 --quick` が通ることを確認
