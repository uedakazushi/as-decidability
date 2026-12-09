# as-decidability の作業指示

2026-12-10 / v0.1

## 入口と対象
- 全体の入口は [research-hub](https://github.com/uedakazushi/research-hub)。本研究では `research/PLAN.md` を最初に読み、本書、必要な `research/NOTES.md` と主原稿へ進む。全文通読を再開条件にしない。
- 正本は本repoの `main`。主たる本文付き公表用原稿は `papers/as-decidability.tex`。分割本文は `papers/sections/`、研究ノートは `research/NOTES.md`。
- 複素数体上、各単純加群の最小分解が二項係数型の線型分解となるAS正則Z代数の、有効可構成性・有限認識・同型類分類を研究する。
- AS正則性は有限大域次元・AS-Gorenstein性・多項式増大の意味。noetherian性・domain・PBW・1周期性を無断で追加しない。indexed同型と通常graded同型、Zhang twist、shift同値を区別する。

## 数学と執筆
1. 現在の数学的重要性、新規性、理解、応用、正確性、実現可能性に従い目標を調整する。変更理由と未解決の核心はPLANの現在形へ統合する。
2. 証明済み、外部定理の帰結、追加仮定付き、未証明、計算的観察を区別する。原稿の存在、今回の論理点検、計算、形式証明、新規性確認を混同しない。
3. 主張ごとに仮定・依存・証明先を示す。誤りは原稿・ノート・方針・README・hubへ反映する。低次数の一致だけで全次数のKoszul性を結論しない。
4. 一次資料の定理番号と仮定を確認する。文献は `papers/references.bib` と `research/LITERATURE.md`。私有repoの未公表内容を公開repoへ無断転記しない。本研究の証明は他repoの未監査分類に依存させない。
5. 日本語LuaLaTeXを原則とする。research-hubのpaper-template.tex、papers/README.md、.latexmkrc、.vscode設定を参考にする。本文は成果の論理順に統合し、必要な証明を削らない。AIによる調査・執筆・検算支援を原稿に明記する。
6. ノートには論文外の有用な着想・反例・本質的障害・再取得困難な情報を置く。日誌・旧会話・旧版対応表・重複証明を蓄積しない。
7. 量子行列式の有限群軌道による記述は、まずindexed同型類の集合について主張する。無標識Z代数の全自己同型を含むstack同値を自動的に主張しない。
8. constructibility、cutoffの存在、cutoffの有効計算、個別同型判定、全分類を区別する。一般Frobenius族の反例をbinomial型へそのまま適用しない。

## 保存と再現
- 研究方針・ノート・原稿・必要最小限の計算コードと再現入力を現行一式として保持し、日付・版を揃える。
- 研究の区切りに通常コミットとmain反映を追加承諾なしに行う。長時間は15〜30分ごとを目安に保存。他の作業者の変更を保持し、force push・GitHub Actionsの追加や起動はしない。
- GitHub管理中はLibraryへの定常二重保存やZIP不要。push不能時の緊急保存または明示依頼時のみ使う。既存Libraryファイルは明示指示なしに削除しない。
- PDFとSyncTeXは `build/` に生成しGitで追跡しない。中間物・キャッシュ・旧ZIP・バックアップを現行研究資産に含めない。再現に必要な証明書・入力は保持する。
- `latexmk` はrepoルートから実行。エンジンは.latexmkrcに集約し、分割原稿には正しいroot指定を置く。VS Code設定の検査・CLI組版・UI実操作を区別する。
- 保存前に必要な範囲の論理点検、計算、組版、参照整合を確認し、未実行の検証を完了扱いしない。現状の確認範囲は `research/VALIDATION.md`。

## research-hub更新
1. まず本repoの原稿・ノート・PLAN・READMEを現状へ更新してmainへ保存する。
2. hubの最新READMEとAGENTS.mdを読み、本研究の主要到達点、確実性、核心、次の一手、依存、正本・再開先、実際の資料確認日を更新する。
3. hubには詳細todoや証明を複製しない。実質的変化がない日付更新は不要。
4. 他研究・並行変更を保持し、通常コミットでhub/mainへ反映する。本repo保存とhub更新の成否を別々に確認し、失敗は理由と未反映事項を報告する。

