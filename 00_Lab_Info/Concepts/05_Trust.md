# 信頼の構造 (Trust Architecture)

**Status**: Defined
**Last Updated**: 2025-11-24

## 1. 問い (The Question)

AIと人間が協働して挑戦を支えるために、どのように信頼を構築・維持し、行動変容を促すか?

## 2. 理論的統合モデル (Theoretical Integrated Model)

### 核心仮説: 信頼の三層構造

行動変容を起こすための信頼は、Mayerの信頼モデル(能力・善意・誠実性)をベースに、AI特有の要素(Lee & Seeモデル)とナラティブの力を統合した**三層構造**によって構築される。

```
        信頼 (Trust)
           /|\
          / | \
         /  |  \
   関係性 ―― 論理 ―― ストーリー
(Benevolence) (Ability) (Integrity)
```

### 要素1: 関係性 (Relationship) ≒ Benevolence (善意)

**定義**: 「相手(AI/人間)が自分の利益を優先してくれる」という認識。
**学術的背景**:
- **Mayer's Benevolence**: 利己的動機ではなく、委任者の利益のために行動する意思。
- **SDT (Relatedness)**: 自分が受容され、ケアされているという感覚。

**構成要素**:
1. **コミットメント構造 (Structure)**:
   - ❌ **強制力 (Coercion)**: 外的調整(External Regulation)は持続性が低い。
   - ✅ **足場かけ (Scaffolding)**: 自律性を尊重しつつ、明確な枠組みとリズムを提供する(SDTにおける「構造」)。
   - **実装**: 定期的なレビュー、パブリックコミットメント、習慣化のサポート。

2. **感情的絆 (Emotional Bond)**:
   - 共感、受容、「見ていてくれる」感覚。
   - **AIの役割**: 一貫した応答、記憶に基づくパーソナライズ(擬似的な絆)。
   - **人間の役割**: 真の共感、責任あるケア。

---

### 要素2: 論理 (Logic) ≒ Ability (能力)

**定義**: 「相手(AI)がタスクを遂行する能力と知識を持っている」という認識。
**学術的背景**:
- **Mayer's Ability**: 特定の領域におけるスキル、能力、専門知識。
- **Lee & See (Performance & Process)**: AIが期待通りに動作するか(Performance)、その仕組みが理解できるか(Process)。

**構成要素**:
1. **パフォーマンス (Performance)**:
   - Safety/Meaning診断の精度、提案の有用性。
   - **実装**: 診断ロジックの継続的改善、実績の可視化。

2. **透明性と説明責任 (Transparency & Accountability)**:
   - **Process**: 「なぜその診断になったか」のロジック開示(XAI)。
   - **AIの限界**: AIができること・できないことの明示(期待値調整)。

---

### 要素3: ストーリー (Story) ≒ Integrity (誠実性)

**定義**: 「相手が一貫した原理原則(価値観)に従っている」という認識、および自己の物語との整合性。
**学術的背景**:
- **Mayer's Integrity**: 過去の言動と現在の一貫性、価値観の共有。
- **Lee & See (Purpose)**: システムが作られた意図(Purpose)への共感。
- **Narrative Paradigm**: 人は論理よりも「物語の整合性」で納得する。

**構成要素**:
1. **価値観の共有 (Shared Values)**:
   - AI(および開発者)がどのような哲学で設計されているか(Purpose)。
   - ユーザーの価値観(Meaning Layer 2)との共鳴。

2. **多層的ナラティブ**:
   - **個人の物語**: ユーザー自身の文脈(Context)。
   - **他者の物語**: ロールモデルやコミュニティの経験談(Social Proof)。
   - **対話の物語**: AI/メンターとの相互作用で生まれる新しい意味。

---

## 3. AIと人間の役割分担 (Role Allocation)

Lee & Seeの信頼モデルに基づき、AIの「能力(Performance)」と人間の「目的(Purpose)・責任」を最適に配分する。

| 信頼要素 | AIの役割 (Automation) | 人間の役割 (Human Agency) | 統合の形 |
|:---|:---|:---|:---|
| **関係性**<br>(Benevolence) | **一貫性と記憶**<br>・24時間365日の応答<br>・過去ログの完全な記憶<br>・感情の波がない安定性 | **真の共感と責任**<br>・「痛み」の理解<br>・最終的な責任の引き受け<br>・倫理的判断 | AIが「土台(Structure)」を作り<br>人間が「魂(Empathy)」を吹き込む |
| **論理**<br>(Ability) | **処理能力と透明性**<br>・膨大なデータの分析<br>・バイアスのない診断<br>・ロジックの即時提示 | **文脈判断と意味づけ**<br>・データに現れない文脈の考慮<br>・「腹落ち」の確認<br>・例外の許容 | AIが「選択肢(Options)」を出し<br>人間が「決定(Decision)」する |
| **ストーリー**<br>(Integrity) | **一貫性の提示**<br>・過去の発言との整合性チェック<br>・成功パターンの抽出<br>・ナラティブの可視化 | **経験の重み**<br>・「私がやった」という事実<br>・生き様による説得力<br>・価値観の体現 | AIが「素材(Materials)」を揃え<br>人間が「物語(Story)」を紡ぐ |

---

## 4. 行動変容プロセス設計 (Process Design)

Fogg行動モデル(B=MAP)と精緻化見込みモデル(ELM)を応用した、信頼に基づく行動変容フロー。

### Phase 1: 動機づけ (Motivation) - Story & Relationship
- **ELM周辺ルート**: 論理よりも「共感」「ストーリー」で感情を動かす。
- **Fogg**: Anticipation (希望/不安) と Belonging (社会的受容) を刺激。
- **AI**: 過去の成功パターンの提示、価値観への共鳴。
- **人間**: メンターからの励まし、コミュニティの熱量。

### Phase 2: 能力向上 (Ability) - Logic
- **Fogg**: 行動のハードルを下げる(Simplicity)。
- **AI**: スモールステップの提案(Meaning Layer 3)、具体的なHow-toの提示。
- **人間**: 詰まった時の具体的なアドバイス。

### Phase 3: きっかけ (Prompt) - Relationship (Structure)
- **Fogg**: 適切なタイミングでのトリガー。
- **AI**: 習慣化されたリマインド、文脈を読んだ通知。
- **人間**: 約束(コミットメント)、定例ミーティング。

### Phase 4: 咀嚼と納得 (Internalization) - All
- **SDT**: 外的調整から統合的調整への移行(腹落ち)。
- **プロセス**: 情報提供(AI) → 対話(人間/AI) → 内省(自分) → 納得。

---

## 5. 強制力と自律性のバランス (Structure vs Autonomy)

### 「強制力」のパラドクス解消
ユーザーの洞察「強制力がある関係は信頼を作りやすい」は、SDTにおける**「構造(Structure)」**の重要性を示唆している。しかし、単なる「管理(Control)」は自律性を損なう。

**解決策: Autonomy-Supportive Structure (自律支援的な構造)**

1. **Rationale (理由の説明)**:
   - なぜこのタスクが必要なのか、論理的(Logic)かつ価値観(Story)に沿って説明する。
2. **Choice (選択の提供)**:
   - 「やりなさい」ではなく「AとB、どちらから始めますか？」と自己決定を促す。
3. **Empathy (共感)**:
   - 「大変ですよね」と抵抗感を受け止める(Relationship)。

**実装**:
- **コミットメント契約**: ユーザー自身が自分でルール(罰則含む)を設定する(Pre-commitment)。
- **オプトアウト型**: デフォルトでスケジュールを組むが、変更の自由を残す。

---

## 6. 検証方法 (Validation)

### 信頼度の測定指標 (Trust Metrics)

| 次元 | 指標例 | 測定方法 |
|:---|:---|:---|
| **Ability** (論理) | 予測精度、提案の有用性 | ユーザー評価(1-5)、採用率 |
| **Benevolence** (関係性) | 利益優先度、ケアの感覚 | NPS、定性インタビュー |
| **Integrity** (ストーリー) | 価値観の一貫性、誠実さ | 継続利用率、ブランド信頼度 |
| **Transparency** (透明性) | ロジックの理解度 | 「なぜこの提案か」の説明理解度 |

---

## 7. 参考文献 (References)

1. **Mayer, R. C., Davis, J. H., & Schoorman, F. D. (1995)**. An integrative model of organizational trust. *Academy of Management Review*. (Ability, Benevolence, Integrity)
2. **Lee, J. D., & See, K. A. (2004)**. Trust in automation: Designing for appropriate reliance. *Human Factors*. (Performance, Process, Purpose)
3. **Fogg, B. J. (2009)**. A behavior model for persuasive design. *Persuasive '09*. (B=MAP)
4. **Ryan, R. M., & Deci, E. L. (2000)**. Self-determination theory and the facilitation of intrinsic motivation. *American Psychologist*. (Autonomy, Competence, Relatedness)
5. **Petty, R. E., & Cacioppo, J. T. (1986)**. The Elaboration Likelihood Model of persuasion. (Central vs Peripheral routes)
