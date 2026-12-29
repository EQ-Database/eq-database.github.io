# EuphorbiaQuest の英語記事

[EuphorbiaQuest](https://euphorbiaquest.com/en/) の英語記事の置き場です。サイトのプラグイン「EuphorbiaQuest English」が、管理画面を開いたときにここを読みます。

- `index.json`：記事の一覧。日本語版の記事番号、題名、説明、本文のハッシュ値（SHA-256）
- `articles/`：記事の本文。ファイル名にハッシュ値の先頭12文字が入ります

ここに置いただけでは公開されません。サイトの管理画面でボタンを押したときに公開されます。
`main` ブランチ（EQ Database のアプリ）とは無関係です。

## ターミナルから使う

`skill/` は Claude Code の手引き、`tools/` は道具、`sources/` は英訳の元、`TODO.md` は残っている作業です。
