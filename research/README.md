# 研究資料庫｜L0 入口

- ID：RES-INDEX
- 狀態：研究庫 v1 候選（經 PR 核准合併後方成為受治理參考庫，非 canon）
- 負責角色：主控／研究
- 依賴：[研究治理](../governance/research.md)、[機器索引](index.json)

## Agent 讀取順序
1. 先讀任務 Issue、正式設定與相關規範；有研究需求再讀本頁。
2. 依下表挑最小所需 L1（可用卡）；查證、衝突、數字或稽核時再讀相對應 L2（證據）。可用卡不是正式設定。
3. 不確定、未命中或待研究：回傳缺口，交由主控按需分派研究；不要自行補正史。檢索不取代必要原文。

| 任務 | L1（選擇，不全讀） | L2 |
|---|---|---|
| 大五人格與人格發展 | [RES-PSY-001](cards/personality.md) | [來源](evidence/personality.md) |
| CAPS 情境反應 | [RES-PSY-002](cards/caps.md) | [來源](evidence/caps.md) |
| 價值排序與動機 | [RES-PSY-003](cards/values-motivation.md) | [來源](evidence/values-motivation.md) |
| 關係中的信任、依附與求援 | [RES-REL-001](cards/attachment.md) | [來源](evidence/attachment.md) |
| 情緒調節與表情內外差異 | [RES-EXP-001](cards/emotion-regulation.md) | [來源](evidence/emotion-regulation.md) |
| FACS / AU 面部動作與非語言線索 | [RES-EXP-002](cards/facs-au.md) | [來源](evidence/facs-au.md) |
| 幼年認知、自我調節與喪親變化 | [RES-DEV-001](cards/child-development.md) | [來源](evidence/child-development.md) |
| 敘事聚焦與多視角知識邊界 | [RES-NAR-001](cards/focalization.md) | [來源](evidence/focalization.md) |
| 角色語言區分：個人語型、語用與情境變化 | [RES-NAR-002](cards/dialogue-voice.md) | [來源](evidence/dialogue-voice.md) |

| 日本 ACG 屬性定義與辨識 | [RES-ACG-001](cards/acg-attributes.md) | [來源](evidence/acg-attributes.md) |
| 日本 ACG 屬性融合、情境及群像 | [RES-ACG-002](cards/acg-fusion.md) | [來源](evidence/acg-fusion.md) |

## 待研究
以下在 index.json 標 pending，不提供未查證的應用規則。

| ID | 領域 | 狀態 |
|---|---|---|
| RES-BACKLOG-HISTORY | 歷史、社會制度與繼承 | pending |
| RES-BACKLOG-COMBAT | 劍術與戰鬥 | pending |
| RES-BACKLOG-WORLD | 世界建構與文化 | pending |
| RES-BACKLOG-NARRATIVE | 節奏、伏筆、對話與群像結構深化 | pending |

## 選配本地檢索
`python3 scripts/research.py route 人格` 或 `python3 scripts/research.py route AU 幼年`（Python 3.9+，在 repo 根目錄執行，詞項為精確標籤或完整 ID，不是語意搜尋）。無 Python 直接用上表；資料庫不依賴付費 API 或外部服務。

`python3 scripts/research.py check` 檢查索引及來源回連並執行固定路由案例；通過只代表結構/檢索基礎，非研究真偽、獨立審查或小說品質保證。
