# DeID 本機去識別化工具 · Local De-identification Tool

在把學員名單、成績、作業或報告交給 AI 分析之前，先在**自己的瀏覽器裡**移除個人資料或換成代號。

- 線上版：https://lolopodcast.github.io/deid-tool/
- 離線版：在線上版首頁按「下載離線版」，存到自己電腦後雙擊即可使用（飛航模式也可以）

## 隱私設計

- 網頁的安全政策（Content-Security-Policy）禁止任何對外連線；所有程式都內嵌在單一 HTML 檔中。
- 檔案只在使用者自己的瀏覽器中讀取與處理，不會上傳到 GitHub 或任何伺服器。
- 檔案內容只存在分頁記憶體中，關閉分頁即消失。
- 代號對照表只在使用者按下匯出時產生，請留在本機。

## 支援格式（第一版）

| 格式 | 匯出為 |
|---|---|
| Excel (.xlsx)、CSV | 同格式，逐欄處理（保留、刪除、代號、只留姓、只留年份、遮蔽文字） |
| Word (.docx) | Markdown 文字（含頁首、頁尾、註腳、註解） |
| PowerPoint (.pptx) | Markdown 文字（含講者備註） |
| PDF（文字型） | Markdown 文字 |

圖片與掃描檔將在第二版支援。

---

Version 2026.12.08 · © 2026 Prof. Shihmin Lo. All Rights Reserved. · For Educational Use Only
