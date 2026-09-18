# Fable 5.1 × CRM — 100 種風格

同一個 CRM 模板（儀表板 / 客戶 / 商機管道），套用 100 種視覺風格。
純靜態網頁，沒有建置步驟、沒有外部相依。

**線上預覽：** https://zhankai3121.github.io/fable-crm-100-styles/

- 首頁 `index.html`：100 張預覽圖，點擊開啟該風格。
- `crm/crm.html?s=NNN#dashboard`：CRM 頁面，右上角下拉選單可切換風格與畫面（`#dashboard` / `#customers` / `#pipeline`）。

## 出處與致謝

100 種風格的靈感與設計語言來自 **miaai-lab** 的
[Fable 5.1 · 100 HTML Files](https://miaai-lab.github.io/Fable-5.1-100-HTML-Files/)。
該站每個作品附有原始設計提示詞；本專案將每一篇提示詞中的配色、字體、質感與動態，重新詮釋到同一個 CRM 介面上。

原站的作品檔案、縮圖與原始提示詞**不包含**在本 repo 中，請至原站瀏覽。
`crm/prompts/` 內的 100 篇「CRM 版提示詞」為本專案依原風格改寫的衍生內容。

## 結構

```
index.html            預覽圖首頁
crm/
  crm.html            共用 CRM 模板（三個畫面，內容繁中）
  base.css            結構與 design token，勿為單一風格修改
  styles/NNN.css      每種風格一份樣式（CSS Zen Garden 做法）
  prompts/NNN.md      每種風格的 CRM 版提示詞（英文）
  thumbs/NNN.jpg      各風格儀表板截圖
  titles.js           風格名稱（由 build_crm.py 產生）
  STYLE-GUIDE.md      撰寫新風格的契約：可用 hook、硬規則、驗證步驟
data/titles_zh.json   風格中文名（SSoT）
build_crm.py          檢查樣式與提示詞、產生 crm/titles.js
shots.py              以 headless Edge/Chrome 重拍縮圖
```

## 本地修改

```
python build_crm.py --check 012   # 檢查單一風格
python shots.py 012               # 重拍該風格縮圖
python build_crm.py               # 全量檢查 + 重建 crm/titles.js
```
