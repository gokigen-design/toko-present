# おうち英語ギフトボックス（toko-present）

公開URL：https://toko-present.pages.dev/

## 直し方
- 文章・見た目の元は `build.py`（コラボLIVEの中身は `collab_data.py`）。
- `dist/` の HTML は `build.py` が作るので、直接直さない（次の公開で上書きされます）。
- 画像・音声・PDF は `dist/assets/` などに置く。
- 手元で確かめるとき：`python3 build.py` を実行して `dist/index.html` を開く。

## 公開
- `main` に送る（push）と、GitHub Actions が `build.py` を走らせて Cloudflare に自動で公開します。
- 進み具合はリポジトリの「アクション」タブで見られます。
