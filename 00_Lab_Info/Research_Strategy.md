# Research Strategy: 行動介入開発と理論マップ

**Status**: Active
**Last Updated**: 2025-11-24

本ドキュメントは、Challenge Design Labにおける研究開発の全体方針、ロードマップ、および理論的基盤を定義する。

---

## 1. 研究ロードマップ (NIH Stage Model)

NIH（米国国立衛生研究所）の行動介入開発ステージモデル（Stage 0〜5）を採用し、基礎理論から社会実装までを体系的に進める。

### 🔹 Stage 0: 基礎・理論フェーズ (Conceptual / Basic)
**目的**: 「人が挑戦する／しない」を説明する理論的土台をつくる。

- **主要タスク**:
    - [ ] 文献レビュー (COM-B, SDT, Self-Efficacy, Fogg, TTM)
    - [ ] 「挑戦行動」の構成要素分解 (COM-B準拠)
    - [ ] 挑戦行動理論マップの精緻化
    - [ ] 自分用グロッサリー(用語集)の作成

### 🔹 Stage 1: 介入コンセプト開発 (Intervention Development)
**目的**: 「AI＋何を組み合わせたら挑戦が増えるか」の介入コンセプトを決める。

- **主要タスク**:
    - [ ] ヒアリング・質的リサーチ (COM-B/SDT/Self-Efficacy軸)
    - [ ] 介入アイデアの発散と絞り込み
    - [ ] コア介入コンセプトの決定 (1〜2個)
    - [ ] プロトタイプ仕様策定 (ワイヤー/シナリオ)

### 🔹 Stage 2: 初期効果検証 (Efficacy - Small Scale)
**目的**: 「このAI介入を入れると、本当に挑戦行動が“増えそう”か？」を小さく確かめる。

- **主要タスク**:
    - [ ] シンプルなプロトタイプ作成 (ChatGPT+Spreadsheet等)
    - [ ] 小規模実験の実施 (比較条件あり)
    - [ ] 評価指標の測定 (挑戦開始率, 継続率, 自己効力感, SDTスコア)
    - [ ] 仮説検証レポート作成

### 🔹 Stage 3: 拡張効果検証 (Efficacy - Community / Field)
**目的**: 「もう少し現実に近い環境で試しても、同じように効くか？」を見る。

- **主要タスク**:
    - [ ] 中規模試験の実施 (数十人規模, 数週間〜)
    - [ ] TTMステージ別介入の実装
    - [ ] COM-B診断による個別化
    - [ ] ターゲット別有効性マッピング

### 🔹 Stage 4: 実用性検証 (Effectiveness)
**目的**: 「日常の文脈に組み込んだとき、実際に“使われ続け”、挑戦が増えるか？」を確認。

- **主要タスク**:
    - [ ] MVPプロダクト開発 (Web/App/LINE)
    - [ ] 実際の挑戦テーマでの運用 (起業, 転職, 創作等)
    - [ ] 長期継続率と行動変容の測定
    - [ ] 事業化要件の抽出

### 🔹 Stage 5: 実装・展開 (Implementation / Dissemination)
**目的**: プロダクト／サービスとして安定稼働させ、対象者や場を広げていく。

- **主要タスク**:
    - [ ] 提供モデルの確立 (B2B/B2C)
    - [ ] オペレーション自動化
    - [ ] 継続的なデータ蓄積とロジック改善

---

## 2. 挑戦行動理論マップ (Challenge Behavior Theory Map)

**統合モデル**: COM-B × SDT × Self-Efficacy × Fogg × TTM

### 全体構造レイヤー

| レイヤー | 対応理論 | 役割 |
|:---|:---|:---|
| **条件 (Condition)** | **COM-B**, **Fogg** | 行動が起きるための物理的・心理的・環境的最低条件 |
| **心理欲求 (Needs)** | **SDT** | 「なぜやりたいと思うか」という内発的エネルギー源 |
| **信念 (Belief)** | **Self-Efficacy** | 「自分にはできる」という効力感・自信 |
| **プロセス (Process)** | **TTM** | 時間軸に沿った変容ステージ (いつ・どの段階か) |

### 詳細マッピング

#### 1. 行動が起きるための「構造」
- **COM-B**: Capability(能力) + Opportunity(機会) + Motivation(動機) → Behavior(行動)
- **Fogg**: Motivation(動機) + Ability(能力) + Prompt(きっかけ) → Behavior(行動)
- **統合視点**: 能力と機会が整い、動機があり、適切なトリガー引かれると挑戦が起きる。

#### 2. 能力・リソース (Capability / Ability)
- **COM-B (Capability)**: 身体的・心理的な実行能力。
- **Fogg (Ability)**: 行動のしやすさ(Simplicity)。
- **Self-Efficacy**: 過去の成功体験等による「できる」という確信。
- **AIの役割**: 複雑なタスクの分解、How-toの提示、成功体験の可視化。

#### 3. 機会・環境 (Opportunity)
- **COM-B (Opportunity)**: 時間、お金、物理的環境、社会的支援。
- **SDT (Relatedness)**: 心理的安全性、仲間とのつながり。
- **AIの役割**: コミュニティへの接続、リソースのマッチング(Connection)。

#### 4. 動機 (Motivation)
- **COM-B (Motivation)**: 反射的(感情)および熟慮的(計画・価値観)な動機。
- **SDT (Autonomy/Competence)**: 自律性と有能感の充足が内発的動機を高める。
- **Fogg (Motivation)**: Pleasure/Pain, Hope/Fear, Acceptance/Rejection.
- **AIの役割**: 価値観の言語化支援(Meaning)、希望の提示。

#### 5. トリガー (Prompt)
- **Fogg (Prompt)**: 行動を起こす合図(Spark, Facilitator, Signal)。
- **TTM**: ステージに応じた適切な働きかけ。
- **AIの役割**: 文脈を読んだ絶妙なタイミングでの通知・問いかけ。

#### 6. 時間軸・ステージ (Process - TTM)

| ステージ | 状態 | 必要な介入 (AI/Human) |
|:---|:---|:---|
| **無関心期** | 挑戦する気がない | 情報提供、意識喚起 (Motivation↑) |
| **関心期** | 興味はあるが動かない | メリット/デメリット整理、自己効力感醸成 |
| **準備期** | 近いうちにやるつもり | 小さな一歩の設計 (Ability↑)、宣言 (Commitment) |
| **実行期** | 行動している | 障害対処、フィードバック (Competence↑) |
| **維持期** | 6ヶ月以上続いている | 習慣化、コミュニティ化 (Relatedness↑) |

---

## 3. 既存コンセプトとの対応

| 新理論マップ要素 | 既存コンセプト (Missing Pieces) |
|:---|:---|
| **Motivation (動機)** | **Meaning (意味づけ)**, **Trust (ストーリー)** |
| **Capability (能力)** | **Safety (ロジック/安全網)**, **Trust (論理)** |
| **Opportunity (機会)** | **Connection (接続)**, **Trust (関係性)** |
| **Process (プロセス)** | **Context (長期的伴走)**, **Trust (プロセス設計)** |

この理論マップを基盤として、既存のコンセプト(`Safety`, `Meaning`, `Context`, `Connection`, `Trust`)を具体的な介入機能へと落とし込んでいく。
