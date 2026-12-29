---
name: eq-english
description: EuphorbiaQuest（euphorbiaquest.com）の記事の英訳、英語記事の直し、公開の準備、サイトの記事の小さな直しをするときに使う。
---

# EuphorbiaQuest の英語記事

道具と英訳の元は `~/eq-english`（GitHub の EQ-Database/eq-database.github.io、`english-articles` ブランチ）にある。`main` ブランチは別のアプリなので触らない。

始める前に `git -C ~/eq-english pull --ff-only` で最新にする。「残っている作業」と言われたら `~/eq-english/TODO.md` を見る。終えた項目は消す。

## 持ち主とのやりとり
- 日本語で、やさしい言葉で、手順は1つずつ番号を付けて書く。
- **はっきり「公開して」と言われるまで公開しない。** 公開中の記事を変えるときは、頼まれた所だけを変える。
- 見本は HTML ではなく PDF で見せる。
- 持ち主の経験や考えを訳した文は、英語と意味を並べて確認してもらう。省いた所、変えた所も伝える。

## 新しい記事を英訳する
1. `python3 ~/eq-english/tools/eq.py fetch 名前 記事のURL`（名前は小文字の英数字）。本文を最後まで読む。
2. `~/eq-english/sources/名前.py` を書く。図鑑は `ammak.py`、大きな地図データがある図鑑は `braunsii.py`、コラムは `names.py` を手本にする。`META` の `category` は図鑑が `field-guide`、コラムが `articles`。`slug` は日本語版のスラッグに `-en` を付ける。
3. `python3 ~/eq-english/tools/eq.py build 名前`。日本語版と照合し、問題がなければ `index.json` と `articles/` に入る。
4. 見本の PDF を作って見せる。`articles/` の本文を簡単な HTML で包み、手元のブラウザで PDF にする。地図は枠だけでよい。
5. 持ち主がよいと言ったら、変えたファイルだけをコミットして `git push origin english-articles`。push できないときは、そう伝えて `gh auth login` を案内する。
6. 5分ほどで管理画面（ツール →「英語の記事」 https://euphorbiaquest.com/wp-admin/tools.php?page=eq-english-drafts ）に出る。持ち主が「公開する」を押す。日本語版との結びつけ、カテゴリー、アイキャッチ画像、説明文はプラグインが付ける。WordPress の道具で英語記事を新しく作ると、これらが付かないので使わない。
7. 公開後に、文章、写真、日英の切り替え、一覧を公開ページで確かめる。

公開した英語記事を直すときは、`sources/` を直して 3〜5 を行う。管理画面に「新しい英訳に入れ替える」が出る。サイト側で手直しされた記事は入れ替わらない。

## サイトの日本語記事を直す
WordPress の道具（`mcp__wordpress__…`）を使う。直前に最新の本文を読み、頼まれた1か所だけを置き換え、保存後に差分がそこだけか確かめる。公開状態、題名、日付は変えない。

## 訳し方
- 英国式のつづり（grey、colour）。日付は 13 December 2026。持ち主の経験は I / my plant。
- 図鑑の見出し：Description / Distribution and habitat / Climate of the habitat / Cultivation / Related articles / References。最初の段落に「Origin: …」。
- 日本語しかないページへのリンクの直後に ` (in Japanese)` を付ける。英語版が公開されると、プラグインがリンク先を替えて、この文字を消す。
- cyathium は初出で「clusters of tiny flowers that each look like a single flower」と説明する。タコものは medusoid。
- CITES 附属書II は「allows international trade with a permit from the exporting country」。
- 著者の栽培株の写真は「(cultivated plant, 日付)」。写真の出典とライセンスは必ず残す。
- 読んでいない文献を引かない。日本語版にない主張を足さない。地名や人名のつづりは標本ラベルや文献で確かめる。
- カタカナの読み方など、英語の読者に要らない説明は省いてよい。
- ページ内のスクリプトに `&&` を書かない（WordPress で壊れる）。
