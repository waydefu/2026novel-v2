# RES-NAR-003-E｜fiction-prose-craft 適用性研究

- ID：RES-NAR-003-E
- 狀態：研究候選／待獨立審查；非 canon
- 負責角色：研究
- L1：[應用卡](../cards/fiction-prose-craft.md)
- 查閱日期：2026-12-12（Asia/Taipei）
- 基準：V2 `62af7c880ac3f261b384655b0d30bb3ac038e5d5`；上游 agent-skills `84277f110829ea68b646648d665a10225bb069f2`
- 任務：#27 局部研究，關聯 #28、#30、#36、#37、#49、#50、#47；不關閉整體研究任務。

## S1
- 作者／題名：waydefu/agent-skills，fiction-prose-craft 核心規範
- URL：https://github.com/waydefu/agent-skills/blob/84277f110829ea68b646648d665a10225bb069f2/skills/fiction-prose-craft/SKILL.md
- 類型：第一手工程技能文件（非學術研究）
- 查閱範圍：全文。
- 支持：預設唯讀診斷、保護事實、分離寫作診斷審查、按需讀取參考。
- 限制：規範描述預期行為，非實測效果。

## S2
- 作者／題名：waydefu/agent-skills，Editing protocol
- URL：https://github.com/waydefu/agent-skills/blob/84277f110829ea68b646648d665a10225bb069f2/skills/fiction-prose-craft/references/editing.md
- 類型：第一手編輯方法文件。
- 查閱範圍：全文。
- 支持：七面向、最小修改、保留有效句子、慢熱節奏及情節不變量。
- 限制：不是完整文學理論或自動判分標準。

## S3
- 作者／題名：waydefu/agent-skills，Author voice and drift
- URL：https://github.com/waydefu/agent-skills/blob/84277f110829ea68b646648d665a10225bb069f2/skills/fiction-prose-craft/references/voice.md
- 類型：第一手方法文件。
- 查閱範圍：全文。
- 支持：作者核准樣本、同類場景比較、描述性指標與偏移判讀。
- 限制：小樣本與混合場景不穩定；作者文風須另行批准。

## S4
- 作者／題名：waydefu/agent-skills，Fiction review
- URL：https://github.com/waydefu/agent-skills/blob/84277f110829ea68b646648d665a10225bb069f2/skills/fiction-prose-craft/references/review.md
- 類型：第一手審查方法文件。
- 查閱範圍：全文。
- 支持：知識邊界、視角、動機、因果、伏筆、節奏、原文定位及獨立冷讀。
- 限制：不取代 V2 審查權責，未實施真實獨立讀者驗證。

## S5
- 作者／題名：waydefu/agent-skills，Optional local prose analysis
- URL：https://github.com/waydefu/agent-skills/blob/84277f110829ea68b646648d665a10225bb069f2/skills/fiction-prose-craft/references/tools.md
- 類型：第一手工具使用文件。
- 查閱範圍：全文；上游目錄確認 scripts/deai.mjs、fingerprint.mjs、detection-view.mjs、zh-text.mjs、data/rules.json 及 LICENSE-Renwei 存在。
- 支持：文件記載 Node >=18、純文字模組、可信規則庫、UTF-16 位置與輸入上限；指紋最多 32 文件、總 200000 UTF-16 單位，詞彙分析單次 200000 單位。
- 限制：未逐行審核程式、規則、授權原文或執行上游測試；上述為文件聲稱，不代表 V2 已驗證。繁中別名可能漏檢或混淆，未配對引號亦有解析限制。不得稱 AI 偵測或品質認證。

## 與 V2 的權責比對

| 能力 | V2 已有 | 建議補充 |
|---|---|---|
| 角色語型及情境差異 | RES-NAR-002、人物候選、角色語言盲測規程 | 編輯按已核准人物規格檢查實際對話；不替代盲測 |
| 視角與知情 | RES-NAR-001 | 使用 review.md 作為定位及最小修訂方法；不新增人稱規則 |
| 創作、編輯、稽核分工 | governance/agents.md | 保持原流程，不匯入另一套調度 |
| 文筆逐句診斷 | 未見獨立七面向規範 | editing.md 作為候選方法 |
| 作者文風與偏移 | 未見核准樣本及量化基線 | voice.md，待 #36 或另行授權後建立 |
| 詞頻、節奏與模板候選 | 未見專用工具 | 待 #47 評估可重現工具執行、誤報與成本 |

依據：基準版本 AGENTS.md、governance/agents.md、governance/context.md、research/cards/dialogue-voice.md、research/cards/focalization.md、reviews/character-voice-blind-test.md、manuscript/README.md、canon/README.md。只查 main，未評估未合併 PR #61/#63。V2 main 尚無正文及登錄的正式設定；不得把人物候選當正史。

## 接入選項（待作者決策）

A. 只採方法：保留固定版本來源與 L1 卡；創作、編輯、稽核按任務載入所需文件。低成本，適合目前階段；無量化自動化。
B. 方法＋按需工具：另開後續實作 PR，固定上游提交、審核完整程式與授權、對合成繁中文本執行唯讀測試；只輸出候選和原始位置。
C. 自動載入／全量移植：本次不推薦，會擴大依賴與重複治理，且聊天環境不保證可自動執行。

推薦 A，待正文試寫授權後評估 B。不得將外部技能置於作者指示、核准決策及 V2 正式設定之上；如技能版本更新須重新比對，不自動更新生效規則。

## 後續驗收設計（未執行）

| 合成場景 | 預期 |
|---|---|
| 安靜場景含有意義心理描寫、停頓與長句 | 保留有效文字，不套短句公式 |
| 兩名匿名角色在不同壓力下改變語氣 | 依人物語型及情境判讀，不靠口頭禪；與既有盲測分離 |
| 限知角色尚未得知信件內容 | 查核知情越界，不補造事件 |
| 繁中詞彙、標點、合法轉折及疑似套話混合 | 工具候選逐項查原文，標記誤報、漏報及位置 |
| 缺乏作者認可樣本或兩段用途不同 | 不產生硬性文風基線；不把偏移當錯誤 |

量化工具後續先查授權、原始碼、測試及輸入限制，再記錄執行版本、輸入、結果、誤報/漏報、位置正確性；不捏造品質提升、Token 或額度節省。獨立審查需記錄實際待合併 SHA 與審查證據。

## 本次排除及未決

不寫小說正文、不擷取舊案、不建立作者文風、不執行或安裝工具、不複製上游規則或程式、不修改正式設定與既有治理、不引入 agent-router 或調度系統。本 PR 僅供研究與決策，未宣告採用。結構檢查以研究庫 CI 為準；獨立審查尚無證據，維持 HOLD。
