# 残っている作業

## ブラウンシーの日本語版に、標本写真の出典を入れる
持ち主から依頼ずみ。投稿 48（公開中）の最初の画像ブロック（画像 56）だけを変える。本文に「K000253296」がすでにあれば、何もしない。

`<img …/>` の直後、`</figure>` の前に入れる：

```html
<figcaption class="wp-element-caption">キュー植物園のタイプ標本（K000253296）<br>© <a href="http://specimens.kew.org/Herbarium/K000253296" target="_blank" rel="noopener">Royal Botanic Gardens, Kew</a> / <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a></figcaption>
```

根拠：GBIF の記録 912228368（権利者 Royal Botanic Gardens, Kew、画像は CC BY 4.0）。
