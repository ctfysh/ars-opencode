# ARS 安裝設定

Academic Research Skills 的前置需求與選用設定。只需要 Markdown 輸出與預設 pipeline 的人，大部分內容可以略過。請見下方「最小可行設定」。

---

## 最小可行設定

1. 安裝 OpenCode（見下方）。
2. 設定 `ANTHROPIC_API_KEY`。
3. 在這個 repo（或任何把 ARS 放在 `skills/ars-*/` 下的專案）執行 `opencode`。

這樣就夠了。可得到 Markdown 輸出與 DOCX 轉換說明。以下其他內容都是選用。

---

## 安裝 OpenCode

OpenCode 是命令列的代理程式開發工具。透過 npm 安裝：

```bash
npm install -g @opencode/cli
```

或從 [GitHub releases](https://github.com/ctfysh/ars-opencode/releases) 下載預先編譯的二進位檔。

驗證安裝：

```bash
opencode --version
```

## 設定 API Key

你需要一個 Anthropic API key，請至 <https://console.anthropic.com/> 取得。

```bash
export ANTHROPIC_API_KEY=sk-ant-xxxxx
```

或寫入 shell profile（`~/.zshrc`、`~/.bashrc` 等）。

## DOCX 輸出（選用）

若要直接產出 `.docx`，需要安裝 [Pandoc](https://pandoc.org/)。若系統沒有 Pandoc，formatter 會回退為提供 Markdown 與 DOCX 轉換說明。

```bash
# macOS
brew install pandoc

# Linux (Debian/Ubuntu)
sudo apt-get install pandoc

# Windows — download from https://pandoc.org/installing.html
```

## LaTeX / PDF 輸出（選用）

PDF 輸出需要 [tectonic](https://tectonic-typesetting.github.io/) 和特定字型。**這是選用的**。Markdown 輸出與 DOCX 轉換說明不需要這些。

```bash
# macOS
brew install tectonic

# Linux (Debian/Ubuntu)
curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh

# Windows — download from https://tectonic-typesetting.github.io/en-US/install.html
```

**所需字型**（APA 7.0 中文輸出）：

- **Times New Roman**：macOS/Windows 通常已內建；Linux 安裝 `ttf-mscorefonts-installer`
- **Source Han Serif TC VF**（思源宋體）：從 [Google Fonts](https://fonts.google.com/specimen/Noto+Serif+TC) 或 [Adobe GitHub](https://github.com/adobe-fonts/source-han-serif) 下載
- **Courier New**：通常已內建

> 如果只需要 Markdown 輸出或 DOCX 轉換說明，可完全跳過此步驟。直接產出 `.docx` 需要 Pandoc，PDF 需要 `tectonic`。

---

## Material Passport `literature_corpus[]` adapters（v3.6.4+，選用）

如果你已經維護一個策展過的文獻語料（Zotero、Obsidian、PDF 資料夾等），可以先把它打包進 Material Passport，讓 Phase 1 ARS agent 在去外部資料庫搜尋之前先讀你的文獻庫。此功能採 opt-in 與 presence-based 設計。沒提供語料時，ARS 走 external-DB-only flow，行為不變。

v3.6.4 附三個 reference Python adapter，位於 `scripts/adapters/`：

```bash
# 1. Install adapter dependencies (PyYAML + jsonschema, already in requirements-dev.txt)
pip install -r requirements-dev.txt

# 2. Run a reference adapter (pick one that matches your corpus source).
#    Both --passport and --rejection-log are required.
python scripts/adapters/folder_scan.py --input /path/to/pdfs               --passport passport.yaml --rejection-log rejection_log.yaml
python scripts/adapters/zotero.py      --input my-zotero-export.json       --passport passport.yaml --rejection-log rejection_log.yaml
python scripts/adapters/obsidian.py    --input ~/Obsidian/Lit\ Notes       --passport passport.yaml --rejection-log rejection_log.yaml

# 3. Pass the resulting passport.yaml into your ARS session
#    (concrete invocation depends on which skill you're running — see scripts/adapters/README.md)
```

每個 adapter 產兩個檔案：`passport.yaml`（Schema 9，已填 `literature_corpus[]`）與 `rejection_log.yaml`（永遠輸出，無 rejection 時為空，採 categorical reason 封閉 enum）。Reference 之外的語料來源預期由使用者自行撰寫 adapter，遵循 [`skills/ars-pipeline/references/adapters/overview.md`](../skills/ars-pipeline/references/adapters/overview.md)。

v3.6.5 接上 `bibliography_agent`（deep-research, Phase 1）與 `literature_strategist_agent`（academic-paper, Phase 1）作為 consumer。兩者在 passport 帶非空 corpus 且解析成功時走 corpus-first / search-fills-gap flow。完整 consumer 協定見 [`skills/ars-pipeline/references/literature_corpus_consumers.md`](../skills/ars-pipeline/references/literature_corpus_consumers.md)。

## 選用環境變數（v3.5.1+）

ARS 暴露若干 opt-in flag，全部預設 OFF；設定後僅影響當前 session。

| Flag | 起始版本 | 作用 | 參考 |
|---|---|---|---|
| `ARS_CROSS_MODEL` | v3.0 | 啟用跨模型驗證（見下節） | [§「跨模型驗證」](#跨模型驗證選用) |
| `ARS_SOCRATIC_READING_PROBE=1` | v3.5.1 | 啟用 `socratic_mentor_agent` 的讀書檢查 probe layer。僅 goal-oriented intent；使用者引用過具體論文時最多觸發一次；婉拒不留紀錄懲罰。 | `skills/ars-deep-research/agents/socratic_mentor_agent.md` |
| `ARS_PASSPORT_RESET=1` | v3.6.3 | 把每個 FULL checkpoint 提升為 context 重置邊界。**emit** boundary entry 必須設此 flag；新 session 用 `resume_from_passport=<hash>` 續跑**不需要** flag。`systematic-review` 模式下 flag ON 時，每個 FULL checkpoint 一律強制重置。 | `skills/ars-pipeline/references/passport_as_reset_boundary.md` |
| `ARS_CROSS_MODEL_SAMPLE_INTERVAL` | v3.5.0 | 跨模型完整性抽查的取樣間隔（advisory） | `shared/cross_model_verification.md` |
| `ARS_VERIFICATION_CACHE_PATH` | v3.11 | 覆寫引用查驗 cache 的位置（見下節）。不是 on/off flag——cache 預設開啟，此變數只改位置。 | `scripts/verification_cache.py` |

---

## 引用查驗 cache（v3.11，#182）

確定性引用存在性 gate（#182）會對每筆引用比對 Semantic Scholar、OpenAlex、Crossref、arXiv。為避免跨草稿重複查同一篇論文，結果存進本機 SQLite。

- **無需設定。** Cache 首次使用時自動建在 `~/.cache/ars/verification.db`，條目 90 天後過期。arXiv resolver 不需 API key。
- **改位置**：匯出 `ARS_VERIFICATION_CACHE_PATH=/your/path.db`（例如跨專案共用一份 cache，或放在較快的磁碟）。
- **作廢單筆引用**：`/ars-cache-invalidate <citation_key>`——移除該 key 的所有 cache 列（四個 resolver、所有 query form）；若無 cache 則為冪等 no-op。

Cache 為單一 process（SQLite WAL）；多使用者共用同一 cache 檔案不在範圍內。

---

## 跨模型驗證（選用）

ARS 使用單一模型即可完整運作。想要更高信心，可選擇啟用第二 AI 模型來獨立驗證完整性檢查，並挑戰魔鬼代言人。

### 快速設定

```bash
# Step 1: Set your API key (choose one or both)
export OPENAI_API_KEY="sk-your-key-here"        # For GPT-5.4 Pro / compatible
export GOOGLE_AI_API_KEY="AIza-your-key-here"    # For Gemini 3.1 Pro

# Step 2: Choose your cross-verification model
export ARS_CROSS_MODEL="gpt-5.4-pro"            # Best reasoning
# or: export ARS_CROSS_MODEL="gemini-3.1-pro-preview"  # Strong at factual verification
```

### 啟用後的差異

| 功能 | 未啟用跨模型 | 啟用跨模型 |
|---|---|---|
| 完整性驗證 | 單模型 100% 檢查 | + 30% 樣本由第二模型獨立驗證 |
| 魔鬼代言人 | 單模型 DA | + 跨模型產生獨立 critique，新發現自動加入 |
| 同儕審查 | 5 位審稿人（同模型） | 同樣 5 位審稿人 + 跨模型 DA critique / calibration 支援 |

### 費用

完整 pipeline 會增加約 $0.60-1.10 的跨模型 API 費用（GPT-5.4 Pro 定價）。詳細拆解見 [`shared/cross_model_verification.md`](../shared/cross_model_verification.md)。

### 沒有 API key？沒問題

沒有設定 `ARS_CROSS_MODEL` 時，一切照舊運作。跨模型功能不會出現，也不會增加任何額外開銷。

---

## 安裝方式

OpenCode 會在 `<install-root>/<skill-name>/SKILL.md` 尋找 skills。這個 repo 在 `skills/ars-*/` 下包含四個 skills，每個都有自己的 `SKILL.md`：

- `skills/ars-deep-research`
- `skills/ars-academic-paper`
- `skills/ars-reviewer`
- `skills/ars-pipeline`

另有一個 `skills/ars-meta` meta-skill，提供自動路由。

### 方法零：Plugin（推薦）

複製本倉庫，OpenCode 會自動發現 skills、commands、hooks 及路由：

```bash
# 複製到 OpenCode 的 plugins 目錄
git clone https://github.com/ctfysh/ars-opencode.git ~/.opencode/plugins/ars-opencode
```

或將本倉庫作為獨立專案使用：

```bash
git clone https://github.com/ctfysh/ars-opencode.git
cd ars-opencode
opencode
```

Skills（`skills/ars-*`）和 commands（`commands/ars-*`）會自動載入。

### 方法一：作為專案 Skills

當你希望 ARS 可在既有 OpenCode 專案內使用時，請用此方式。

先將 repo clone 到穩定的本機路徑，再把每個 skill 資料夾複製到專案的 `skills/` 目錄：

```bash
git clone https://github.com/ctfysh/ars-opencode.git ~/ars-opencode

cd /path/to/your/project
mkdir -p skills
cp -R ~/ars-opencode/skills/ars-* skills/
```

預期路徑形狀：

```text
/path/to/your/project/skills/ars-deep-research/SKILL.md
/path/to/your/project/skills/ars-academic-paper/SKILL.md
/path/to/your/project/skills/ars-reviewer/SKILL.md
/path/to/your/project/skills/ars-pipeline/SKILL.md
/path/to/your/project/skills/ars-meta/SKILL.md
```

接著將 `.opencode/CLAUDE.md` 的路由規則複製到你專案的對應檔案。

> **全域安裝：** 若希望所有 OpenCode 專案都能使用這些 skills，請將五個 `ars-*` 資料夾安裝到 OpenCode 的全域 plugin 目錄：
>
> ```bash
> git clone https://github.com/ctfysh/ars-opencode.git ~/ars-opencode
> mkdir -p ~/.opencode/plugins
> cp -R ~/ars-opencode ~/.opencode/plugins/ars-opencode
> ```

### 方法二：作為獨立專案

當你想直接在 ARS repository 內工作時，請用此方式。

```bash
git clone https://github.com/ctfysh/ars-opencode.git
cd ars-opencode
opencode
```

<details>
<summary><strong>沒有安裝 Git？</strong>改下載 ZIP</summary>

1. 前往 <https://github.com/ctfysh/ars-opencode>
2. 點擊綠色 **Code** 按鈕 → **Download ZIP**
3. 解壓縮 ZIP 到你想要的位置
4. 方法一：將解壓後的五個 skill 資料夾（`ars-deep-research`、`ars-academic-paper`、`ars-reviewer`、`ars-pipeline`、`ars-meta`）複製到你專案內的 `skills/`
5. 獨立使用：在解壓後的資料夾中開啟終端機，執行 `opencode`

</details>
