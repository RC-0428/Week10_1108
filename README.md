# 色彩的秘密｜LLM Wiki

色彩理論與視覺設計初學者知識庫。依 Karpathy 的 Raw / Wiki / Schema 模式建立。

開啟 wiki/index.md（VS Code 或 Obsidian），或 wiki/index.html（瀏覽器）。執行 `python workflow/lint.py` 可重做結構檢查。

本階段以網頁工具可讀取的來源片段為依據，raw 保存不可變的轉述證據紀錄及網址，並非完整原文快照；S05 僅摘要。尚未部署，也未製作教學簡報。

## 完整版使用方式
開啟根目錄 index.html，或在 Windows VS Code 終端執行 `python -m http.server 8000`，瀏覽 http://localhost:8000/ 。GitHub Pages 選 main / root；尚未部署。
重跑：`python workflow/lint.py`、`python workflow/pipeline.py v2`、`node workflow/static_test.js`。瀏覽器測試需 `pip install playwright`、`python -m playwright install chromium`，再執行 `python workflow/browser_test.py v2`。目前環境阻擋瀏覽器導航，尚未驗收 UI。Python 流程為索引查詢與資料編譯，不會自動呼叫 LLM。
