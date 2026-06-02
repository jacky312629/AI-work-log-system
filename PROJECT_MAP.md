# AI Work Log System v2

## 專案目的

建立個人 AI 工作知識管理系統。

每天輸入工作內容後，系統會透過 GPT 自動整理、分類，並建立：

- 每日工作日誌
- 原始輸入紀錄
- 問題庫
- 學習筆記
- 專案案例

目標是把每天的工作經驗轉換成可重複使用的 Know-how，未來可用於面試、作品集、專案復盤與個人成長累積。

---

## 專案結構

```text
ai_work_log_system/
├── ai_work_log.py
├── PROJECT_MAP.md
├── logs/
├── raw_logs/
├── questions/
├── learnings/
└── cases/
```

## 未來資料夾規劃

weekly_reports/
portfolio_exports/


## 系統指令

### 建立工作紀錄

```bash
python3 ai_work_log.py
```

### 搜尋知識庫

```bash
python3 ai_work_log.py search ERP
```

### 查看統計

```bash
python3 ai_work_log.py stats
```

### 面試模式

```bash
python3 ai_work_log.py interview ERP
```


## 目前版本狀態

### V1 基礎紀錄

已完成：

- 原始輸入
- 工作日誌
- GPT 分析

### V2 知識庫

已完成：

- GPT JSON 分析
- Questions 自動分類
- Learnings 自動分類
- Cases 自動建立


## V2.4 Search 功能

已完成：

```bash
python3 ai_work_log.py search ERP
```

功能：

* 搜尋 Cases
* 搜尋 Questions
* 搜尋 Learnings
* 顯示相關摘要內容
* 支援關鍵字查詢

範例：

```bash
python3 ai_work_log.py search ERP
```

---

## V2.5 Dashboard Stats

已完成：

```bash
python3 ai_work_log.py stats
```

顯示：

* 總工作日誌數
* 總案例數
* 總問題主題數
* 總學習主題數
* 最近案例

用途：

快速掌握知識庫累積狀況。

---

## V2.6 Multi Log Support

已完成：

同一天可建立多筆工作紀錄。

檔名格式：

```text
2026-06-02_001.md
2026-06-02_002.md
2026-06-02_003.md
```

對應：

```text
2026-06-02_001_raw.txt
2026-06-02_002_raw.txt
2026-06-02_003_raw.txt
```

避免同一天資料被覆蓋。

---

## V2.7 Interview Mode

已完成：

```bash
python3 ai_work_log.py interview ERP
```

流程：

知識庫搜尋

↓

Cases

Questions

Learnings

↓

GPT 整理

↓

產生面試回答

用途：

* 面試準備
* 經驗整理
* 知識整合
* 個人學習回顧

範例輸出：

* 我目前的理解
* 我研究過什麼
* 我遇到什麼問題
* 未來想研究什麼

---

## 目前系統能力

```text
工作輸入
↓
GPT分析
↓
問題庫
↓
學習筆記
↓
案例庫
↓
搜尋
↓
統計
↓
Interview Mode
```

---

## 下一階段規劃

### V3 Weekly Summary

```bash
python3 ai_work_log.py weekly
```

自動整理：

* 本週學習
* 本週問題
* 本週案例
* 本週待研究事項

---

### V4 Portfolio Mode

```bash
python3 ai_work_log.py portfolio ERP
```

自動整理：

* 背景
* 問題
* 解法
* 成果
* 學到什麼

可直接作為履歷與作品集素材。


## 版本里程碑

V1.0
- 工作日誌

V2.0
- GPT 分析

V2.1
- Questions

V2.2
- Learnings

V2.3
- Cases

V2.4
- Search

V2.5
- Stats

V2.6
- Multi Log

V2.7
- Interview Mode

目前版本：
v2.7