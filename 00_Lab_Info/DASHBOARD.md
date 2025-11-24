# 🧠 Challenge Design Lab Dashboard

![Challenge Design Lab Banner](../02_Assets/images/ai_lab_banner.png)

> **[🌐 Open CDL Portal](../04_Web_Portal/index.html)** - The premium gateway to our research.

---

## 🎯 Mission (ミッション)

> **「AIがあるから、人々が健全に挑戦できる状態を作る」**

単に「AIが使える」だけでなく、AIが「能力」「機会」「動機」を科学的に支援することで、人々が安心して挑戦し、その挑戦を持続可能なものにできる社会実装を目指す。

---

## 🔬 Research Strategy (研究戦略)

本研究所では、**NIH行動介入開発ステージモデル**を採用し、**行動変容理論**に基づいた科学的なアプローチでプロダクト開発を行う。

👉 **詳細**: [Research_Strategy.md](Research_Strategy.md)

### 1. 行動介入開発ステージ (NIH Stage Model)

| Stage | Phase | Goal | Status |
|:---|:---|:---|:---|
| **Stage 0** | **基礎・理論** | 「人が挑戦するメカニズム」の理論的解明 | 🔄 **Doing** |
| **Stage 1** | **コンセプト開発** | 「AI+何」で挑戦が増えるかの介入設計 | 📅 Planned |
| **Stage 2** | **初期効果検証** | 小規模実験での仮説検証(Efficacy) | 📅 Planned |
| **Stage 3** | **拡張効果検証** | 中規模・実環境に近い場での検証 | 📅 Planned |
| **Stage 4** | **実用性検証** | 日常実装・長期継続率の検証(Effectiveness) | 📅 Planned |
| **Stage 5** | **実装・展開** | サービス化・社会実装 | 📅 Planned |

### 2. 挑戦行動理論マップ (Theory Map)

「挑戦」という行動を分解し、以下の理論を統合してアプローチする。

**統合モデル**: `COM-B` × `SDT` × `Self-Efficacy` × `Fogg` × `TTM`

| レイヤー | 要素 | 対応理論 | 既存コンセプト(Stage 0)との対応 |
|:---|:---|:---|:---|
| **条件** | **Capability** (能力) | COM-B, Fogg | **Safety** (ロジック), **Trust** (論理) |
| | **Opportunity** (機会) | COM-B, SDT | **Connection**, **Trust** (関係性) |
| | **Motivation** (動機) | COM-B, Fogg | **Meaning**, **Trust** (ストーリー) |
| **心理** | **Needs** (心理欲求) | SDT | **Meaning** (価値観) |
| **信念** | **Belief** (効力感) | Self-Efficacy | **Meaning** (小さな成功) |
| **時間** | **Process** (プロセス) | TTM | **Context**, **Trust** (プロセス) |

---

## 📚 Stage 0: Initial Research (初期調査・既存コンセプト)

これまでの調査で定義したコンセプトは、**Stage 0の基礎理論の一部**として統合・活用する。

| ID | Concept | Theory Mapへの統合 | Link |
| :--- | :--- | :--- | :--- |
| 01 | **Safety (安全網)** | **Capability**: リスク管理能力の補完 | [01_Safety.md](Concepts/01_Safety.md) |
| 02 | **Meaning (意味づけ)** | **Motivation**: 内発的動機の源泉 | [02_Meaning.md](Concepts/02_Meaning.md) |
| 03 | **Context (長期的伴走)** | **Process**: TTMステージ判定の文脈 | [03_Context.md](Concepts/03_Context.md) |
| 04 | **Connection (接続)** | **Opportunity**: 社会的機会の提供 | [04_Connection.md](Concepts/04_Connection.md) |
| 05 | **Trust (信頼の構造)** | **Meta**: 介入受容の前提条件 | [05_Trust.md](Concepts/05_Trust.md) |

---

## 🗺️ Field Roadmap (検証フィールド)

理論(Stage 0-1)を検証するためのフィールド。

### Field 1: 社内 (CAMPFIRE Business Side)
- **テーマ**: 企画提案・業務改善への挑戦
- **介入**: 企画壁打ちAI (Capability支援), リスク計算 (Safety)

### Field 2: ユーザー (Project Owners)
- **テーマ**: クラウドファンディング起案への挑戦
- **介入**: 動機形成支援 (Motivation/Meaning), 伴走 (Trust)

### Field 3: 地域 (Local Business)
- **テーマ**: 新規事業・多角化への挑戦
- **介入**: リソース接続 (Opportunity/Connection)

---

## 🚀 Active Projects (プロジェクト)

- **[n8n Meeting Agent](../01_Projects/n8n_Meeting_Agent/README.md)**: 
    - 議事録自動化と「長期的文脈(Context)」のログ蓄積基盤
    - **Status**: 構想中

---

## 📂 Directory Map

- **00_Lab_Info/**: 研究戦略・理論 (Research_Strategy, Concepts)
- **01_Projects/**: 実装プロジェクト
- **02_Assets/**: 素材
- **03_Knowledge/**: 文献・論文メモ
