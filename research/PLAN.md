# AS正則Z代数の有限認識と有効分類：現行研究方針

2026-12-12 / 数学内容 v0.38 / 研究方針 2026-12-12

## 現在の判断

**現在の主課題は、通常graded AS4の可構成性に、全分類atlasを使わない構造的な証明を与えることである。** as4の現行稿には既に全分類からの可構成性の証明がある。その結果の位置付けを保ち、低次数のFrobenius対合から全次数の正規構造を回復する方法と、相対双対代数の有限性からKoszul開性を導く方法を進める。成功の基準は、分類への依存を減らすこと、認証される全候補の範囲を広げること、残る一様性の仮定を正確に特定することである。

**四次元の主な境界は三交換子で既に現れる。** 交換子三本、可換化の三二次式が正則列でも、旗条件と内部六次までのbar条件を同時に満たす指数増大例を得た。したがって四次判定の直接延長は打ち切り、一次の正規族を検出できる範囲で最適上限七を確定した。新しい入力はindexedでも意味があり、生成空間を最初から同一視しない。四次最高形式の超平面への制限が零かつ対応する一次元の左右乗法が幅一で単射という条件である。この範囲で三重線型形式の幾何学性とAS正則性が同値で、任意の標準AS三次元商を持つ候補を含む。

**四本以上の独立な交換子関係を持つ全通常graded候補で、最適なbar判定次数四を得た。** 六関係の対称射影の階数≤2が正確な入力である。任意の可換(2,2)完全交叉への持上げでは、双対の四次完全対合だけから正規列を回復する当初の目標には反例がある。そこで独立な一次元 u,v の u²=uv=vu=0 を障害として取り出した。失敗時は指数増大、成功時は正規切断・PBW基底または別の中心切断からAS性を証明した。障害は dim A₄>35 と同値。共通因子を持つ二式は三次元正則商の自動正規性で閉じた。この範囲を公表候補に加え、分類に依存しない証明を次の層へ広げる。閉じた全域と、それを張るだけの一般点の証明を区別する。

相対strongly right Noetherianな双対を持つ有限幅二次族では、一般平坦性による有限層別化とホモロジー有限生成からKoszul開性・一様cutoffを得る。曲線基底では通常の相対right Noetherian性で足りる。Koszul点での全次数の局所自由性と、Noether fiberから相対stalkへのNoether性の持上げも得られるが、一つのZariski開近傍への一様化は別である。これらは追加仮定付きの一般原理であり、全14641候補での仮定の成立や一般cutoffの数値を証明したものではない。

楕円Sklyanin双対の有限／無限Koszul filtrationの分離と、ribbonの全通常graded認識は公表候補として保持する。新規性・依存の確定を続けつつ、今回の構造研究を理由に過去の有効な証明を削除しない。

## 目標と未解決の核心

複素数体上、多項式環と同じ二項係数型の線型最小分解を持つAS正則Z代数について、大域次元dを入力する有限分類算法の存在を研究する。分類は有限個の代数的パラメータ空間とindexed同型の必要十分条件を与える意味であり、有限個の同型類を列挙する意味ではない。noetherian性・整域性・PBW性・周期1を追加仮定しない。graded同型、indexed同型、shift同値、Zhang twist、全自己同型を持つstackを区別する。

有限型の二次・二項係数型Frobenius候補空間Q_dとKoszul locus K_dを用いると、K_dは有限bar条件による開集合U_(d,N)の共通部分である。固定d・複素数体では、K_dの可構成性、開性、ある有限NでK_d=U_(d,N)となることは同値である。ただしNの存在と、dからNを計算する算法の存在は別である。代数的係数の個別入力に停止する判定法も、全複素点での有効可構成性と同一ではない。

正則であると保証された二対象のindexed同型性は既に有限多項式系へ帰着している。現在の核心は、候補から正則対象を認識する一様cutoff、または全正則対象を覆う有効な可構成証明書族の完全性である。有限型性・Noether性・有限次元Frobenius性だけでは、この核心は解けない。証明先は [finite-detection.tex](../papers/sections/finite-detection.tex) の `prop:fd-promised-isomorphism`、`prop:fd-certificates` と [NOTES §1–3](NOTES.md)。

### 四次元の通常gradedと全indexedの区別

**通常gradedの標準14641型では、as4の現行稿に可構成性の証明がある。** [as4固定main f8965ae](https://github.com/uedakazushi/as4/blob/f8965aec456812f369e91eef566f478e5fbd5087/papers/sections/as4-consequences.tex) の `cor:constructible-as-relation-locus` は、全許容点で正則な有限係数atlasの像にChevalleyを適用する。[有限判定の節](https://github.com/uedakazushi/as4/blob/f8965aec456812f369e91eef566f478e5fbd5087/research/proofs/MODULI_APOLAR_OPENNESS.tex) はそこから通常gradedのHilbert級数(1+t)^4のFrobenius代数のKoszul開性と一様有限cutoffの存在を導く。cutoffの数値は未算出だが、有限atlasからの多項式可解性による直接認識経路は既にある。

従って「四次元でもconstructibilityが未解決」と通常gradedを含めて一括しない。本研究で未解決なのは全indexed標準14641型の候補locusである。as4の全許容点の正則性・全代数閉拡大体上の被覆を入力すれば周期1のindexed像も可構成となるが、最小周期2・4を含む全対象の可構成性は従わない。as4には全分類とその系の証明があることと、本研究側で全終端・全閉係数の依存を独立監査したことを分ける。後者は未実施であり、外部文献が問題として残していることをas4の現行到達点の否定に使わない。

## 主要到達点と確実性

以下は現行原稿に証明がある結果を研究価値の順に整理したもの。今回の再読・計算済み範囲・形式証明・新規性の確定は別であり、[VALIDATION](VALIDATION.md) と [LITERATURE](LITERATURE.md) を参照する。詳細な定理一覧・係数・全証明・再現資産は [README](../README.md)、[主原稿](../papers/as-decidability.tex)、[NOTES](NOTES.md) に保持する。

| 成果 | 範囲・証明先 | 残る点 |
| --- | --- | --- |
| indexed超平面と最適七次判定 | [本文](../papers/sections/indexed-hyperplane.tex) の `ihp-cutoff`〜`ihp-class`。左右単射は幅一だけ。三次元商への全射の有限探索、正例の中心元による一周期化、負例の指数増大。七次で初めて脱落する全点のindexed同型類は A⁵/μ₃。上限と分類には多項式行列の計算を使う | 超平面のない候補、幅一の退化、正則列一般の上限、独立査読と既出性 |
| 四本以上の交換子関係の全認識 | 通常graded。四次対合と dim A₄=35 が必要十分。全可換CI・三次元正則商の自動正規性・自由商反例。`ccir-main` から `ccir-four-commutators` | 最適bar次数四の境界計算の独立点検、既出性、対称射影三以上への拡張 |
| 有限と無限のKoszul filtrationを分離する8次元例 | 通常の一頂点Sklyanin双対。`thm:elliptic-filtration-gap`。非捩れ楕円並進が有限filtrationを妨げ、曲線と二平面族が無限filtrationを与える | Piontkovskiの問いとの定義の一致は点検した。既出解決・新規性は未確定。有限証明書一般の不存在は主張しない |
| 二重二次曲線への全通常graded持上げを四次で認識 | 全一定差分・全六関係候補。`rnc-all-stationary-lifts-recognition`、`rnc-locally-closed-as-locus`。双対の次数0〜4が14641で全最高次数対合が完全 iff AS4 | 任意indexed・非定常候補、全同型分類、幅4の最小性は未解決 |
| 四重直線への全AS持上げのindexed同型分類 | `flclass-complete-indexed-classification`、`fri-indexed-graded-rigidity`。全持上げ存在 iff 差分一定、全て最小周期1、曲率を含む六行の非交和。三次認識もある | 導分単独等は既知分類。全枝統合・曲率・標識を忘れた剛性の新規性を比較する。一般AS4被覆は含まない |
| 任意次元の逐次二次正規認識 | `snr-general-as-recognition`。二項係数型Frobenius双対、幅1逐次正規列、独立にKoszulと認証した標準Hilbert最終商から全AS性・全正則性を得る | 最終商の独立認証と証明書の全対象被覆が必要。既知の正規双対性・Koszul降下との距離を明示する |
| 非被約を含む全二次完全交叉の一様切断認証 | `uec-koszul-section-algebra`、`gic-effective-incidence`。種数1 Gorenstein曲線、共通の成分数値類を持つ次数4束列。HRLST09の半安定性保存を使用 | 次数不保存の任意列には非Koszul反例がある。全ambient候補にこの幾何が存在することは未証明 |
| 明示周期族の全AS locus・成長・最適cutoff7 | `ker-full-as-locus`、`biv-complete-as-locus`、`biv-optimal-cutoff`。正負全fiberと境界を認証し、四孤立点では次数6以下を通過して7で失敗 | この族の最適値は全AS4の上界ではない。二変数族の全同型分離や既知族照合は未完 |
| 固定中心次数の相対・fiberwise認証と障害 | `rco-effective-maximal-open`、`rco-fibre-constructible`、`cbc-base-change`。固定型の有限算法と中心持上げの障害を明示 | 全型・全AS被覆は別。中心上有限な部分の非可構成性からAS locusの非可構成性は出ない |

## 分類に依存しない証明の次の課題

1. **対称射影階数三の残余と周期一表示。** `ihp-one-line` により最初の一本を射影三空間で動かし、三つの核を計算して超平面への零制限を調べる。該当すれば `ihp-full` と幾何学性を検査する。組が存在しない場合と全ての組で一次乗法が退化する場合を分ける。前者では三二次式が正則列をなす領域から、双対Clifford代数の三切断とKlein二次曲面の交わりを調べる。後者では隣接二つの一次零化空間の次元積が四以下という `ihp-quotient` の証明を利用する。目標はこの残余で七次上限を証明するか、内部七次を通る反例を構成すること。対象外の全indexed候補に一周期性を仮定しない。

2. **相対Noether性の共通近傍。** `thm:sno-koszul-open` と `cor:sno-local-neighbourhoods` の入力を、通常gradedのKoszul点で分類を使わず検証する。個別fiber・相対stalk・一つのZariski開近傍を区別する。既知のOre模型や中心上有限な模型では、係数を残した実際の族でNoether性を証明し、その族が候補空間の開近傍であるかまで確認する。
3. **四次判定の公表準備。** `ccir-main` の指数増大との二者択一は一般係数の計算に依存しない。`ccir-defect` の包含直線の二境界で使う102×121行列の上界を、全行列での別計算に加え、可能なら明示的な17本の行依存式で説明する。既存の三次元正則商からの拡大定理と、一次核の自動回復を比較する。内部次数四の最小性は上記の全族でのbar検査についてであり、全14641への上界ではない。

`python3 code/verify_commutative_ci.py` が二つの多項式行列の分数体階数85、反例の対合と四次元数、各枝の回帰例を再現する。六関係のCLIはREADME参照。四直線cycleでのより強い正規旗は `python3 code/verify_clifford_flag_recognition.py` で検算する。

一般理論の再開先は [strong-noetherian-openness.tex](../papers/sections/strong-noetherian-openness.tex)、[koszul-homology-openness.tex](../papers/sections/koszul-homology-openness.tex)。構造回復の再開先は [commutative-ci-recognition.tex](../papers/sections/commutative-ci-recognition.tex)、[clifford-flag-recognition.tex](../papers/sections/clifford-flag-recognition.tex) と、一般化した [ribbon-central-cut.tex](../papers/sections/ribbon-central-cut.tex) の `rcc-clifford-central-line`。証明の要点と障害はNOTES、一次資料との比較はLITERATURE、実際の検証範囲はVALIDATIONを参照する。

## 四次判定と並ぶ公表候補

### 1. 楕円並進とKoszul filtration

再開先は [elliptic-obstruction.tex](../papers/sections/elliptic-obstruction.tex) と [elliptic-arithmetic.tex](../papers/sections/elliptic-arithmetic.tex)。普通のconnected graded代数Cに対し、H_C=(1+t)^3、曲線上でann_r(x)=yC、[y]=α([x])という対応を使う。有限filtrationは主イデアルを含み、αで閉じる有限非空集合を強制する。非捩れ並進では不可能である。他方、曲線上の主イデアル、全二平面イデアル、0、augmentation idealは無限filtrationになる。

Piontkovski03 Question 7.3および2005年公刊ロシア語版 Question 6.3（p.59）の問いと定義を一次資料で確認した。後続解決の限定検索では同一結果を同定していないが、未解決性や優先権の根拠にはしない。公刊版の英訳本文は未取得。比較対象と確認範囲はLITERATUREに記す。

達成基準は、(i)一頂点の定義とann対応の向きを固定する、(ii)全二平面と各colon条件を含む証明を独立に閉じる、(iii)S(1,2,3)の非捩れ性を使う場合はHesse曲線・原点・並進点を `ea-nontorsion` と一致させる、(iv)後続研究との重複を調べ、主張できる新規性をIntroductionで限定すること。非捩れなら有限filtrationなしという片方向で十分であり、捩れなら有限filtrationありとは推論しない。既出と判明すれば正しく引用して証明書の限界を示す例として残す。

新規性が確定すれば短い独立論文の第一候補とする。indexed一般化、全AS認識、全捩れ点のfiltration分類を完成条件にしない。有限個のイデアルへの置換不能性と、無限族を有限な代数式で記述できることを併せて伝える。

### 2. 二重二次曲線への全持上げの四次認識

再開先はribbon関連六節と `rnc-all-stationary-lifts-recognition`。中心定理は、任意の二次二切断の四次までのFrobenius条件が、予め仮定していない中心切断と商内の正則正規切断を強制することである。模型の構成やPBW性だけを貢献として掲げない。

Hu–MoriのClifford quadratic complete intersectionは中心正則列を入力し、He–YeはKoszul–Frobenius代数を入力する。Cassidy–Sheltonの有限次数認識は既に中心拡大を与えた場合の定理である。本稿では中心二次像rank≤1の強制と全第二切断の尽くし方を中心に、既存定理との仮定の差を整理する。同じ認識定理の既出性全体は未確定である。

達成基準は、主定理・既存結果との差・未解決範囲をそれぞれ一段落で説明でき、六節の証明依存を他の多数の計算から切り離せること。混合族の次数一中心が零という事実は斉次化U(sl₂)とのgraded同型を除くが、他の既知族やZhang twist・indexed同型を除かない。点スキーム、Nakayama、正規一次元、中心二次部分等の比較に必要な不変量を先に揃え、全同型分類をこの認識論文の完成条件にしない。

四重直線の全indexed分類は第三の公表候補として保持する。CLOR14の導分単独の分類、ZZ09のdouble extension、LV26の点スキーム定理と照合し、曲率軌道・内在的な部分空間の回復・indexed剛性・枝間分離を主役にする。最初の二候補と無理に一つの論文へ統合しない。現行主原稿は `papers/as-decidability.tex` とし、独立論文を実際に作成するときだけ役割とpathをREADME・本方針へ反映する。現時点では分割原稿は未作成である。

## 全対象被覆へ進む構造研究

**認証された族の個数ではなく、未被覆部分の縮小を成果の基準とする。** 有効可構成な証明書像C_mについて、可構成性・正しさ・全対象被覆を分ける。有限個をまとめたD⊂K_4を固定し、Q_4のどの層がDの外に残るか、そこで何が不足するかを明記してから新しい証明書を作る。K_dを可算個の有効可構成な正の証明書で覆えれば有限部分被覆と停止探索が得られるが、個別例の認証だけで完全性は出ない（`prop:fd-certificates`）。

- **非定常ribbonは限定した問いとして進める。** 位置依存F_i,d_iの周期2・4入力で、添字四移動のFrobenius同型と W_i h_(i+1)−h_i W_(i+2)=(d_(i+1)−d_i)Ω_i を保持する。次数2の輸送空間と四次対合のtrace条件を作り、定常証明の中心像階数制限が残るかを調べる。成果は新しい非定常AS層の認識、または非定常性を排除する構造定理とする。行列の大型化や同じ一周期模型の再発見だけなら拡張を止め、公表準備・別の未被覆層へ戻る。再開先は `rnc-nakayama-lift` とNOTESのribbon節。
- **最小周期4には高次切断を用いる。** 四重直線の持上げは最小周期1であり、二次正規族にも周期2の制約がある。既認証の周期4入力で四次切断後の独立K₂証明書を具体化し、商の有限高次ホモトピーからambientの認識へ戻す条件を調べる。d=m=4では次数6までの線型代数へ帰着しているが、全行列は未計算。大型行列そのものを目標にせず、どの未被覆層を認証するかを先に決める。
- **否定方向は固定した二項係数型で試す。** 固定dのQ_d内で最初の対角外ホモロジーの次数が無限に遅れる族が得られれば、一様cutoffと可構成性を否定できる。一般Frobenius型(1,14,14,1)の遅延や、dとともに大きくなる例、中心証明書の不完全性では代用しない。cutoff7は機構を調べる基準例であって一般上界の予想値ではない。

族の全周期低下locus、指定商のfiber、退化・閉包・moduli stack、五つの非Koszul代数の全分解、二変数族の全同型分離は副課題とする。保持入力の20点配置と全GL₄⁴同値の方程式は必要時に用いるが、S=S′だけから周期2 locusを結論しない。各障害・入力・再開手順はNOTESに保持する。

## 次の区切りの達成基準

1. Filtration反例の一頂点の証明と既出性比較が、全稿を読まずに評価できる形で閉じる。
2. Ribbon認識の中心定理・必要性の新しい部分・既存理論への依存・未解決範囲を固定する。
3. 公表候補ごとに「原稿に証明あり」「今回の独立読解」「厳密計算」「形式証明」「新規性確認」を別々に記す。
4. 次の計算に入る前に、対象とする未被覆層と、成功時に除ける仮定を明記する。

## 現行資料と再現

超平面判定の証明と反例は `papers/sections/indexed-hyperplane.tex`。整数多項式消去、五変数上の左A-Koszul複体、七次までの右E-Koszul複体は `python3 code/verify_indexed_hyperplane.py`。一般の超平面探索は `ihp-incidence` の有限消去手順を使う。検算コードは任意入力の消去ソルバーではない。

二重二次曲線の現行証明は`papers/sections/ribbon-dual-presentation.tex`、`ribbon-dual-obstruction.tex`、`ribbon-central-cut.tex`、`ribbon-frobenius-center.tex`、`ribbon-nonzero-center.tex`、`ribbon-nonzero-cut.tex`の六節。全一定差分の通常graded認識は`python3 code/recognize_commutative_ribbon_lift.py --difference 1 --cut 0,0,0,-1,0,0,0,1 --cut 0,1,0,1/2,0,1,0,0`で実行でき、この混合例はASとなる。基底は`XY,XZ,XW,h,YZ,YW,ZW,s`。`--difference`の既定値は0で、従来の可換商への入力も保持する。独立な二つの有理8係数列と有理差分を入力し、任意indexed・記号係数は扱わない。有限恒等式は`python3 code/verify_ribbon_nonzero_center.py`、`python3 code/verify_ribbon_nonzero_cut.py`で再現する。d=0とh切断、表示・切断前の障害は既存のribbon検算四本で再現できる。PBW語還元器を共有する厳密計算と、独立な証明読解・形式証明を区別する。

正本は本repo/main。主原稿は `papers/as-decidability.tex`、研究ノートは `research/NOTES.md`。日本語LuaLaTeXの研究草稿であり、公表価値・全目標・新規性の確定を意味しない。`python3 -m pip install -r requirements.txt`、`make verify`、`latexmk` で再生成する。有理7係数の一導分表示の分類CLIは `python3 code/classify_fourfold_one_derivation.py a b c d r s t`（複素数体上の同型、整数/分数のみ）。一導分の剛性と曲率を含む標準形の有限係数検算は `python3 code/verify_fourfold_rank_one_isomorphisms.py`、`python3 code/verify_fourfold_rank_one_normal_forms.py`。全Ore表示と他の分類の有限係数検算は `python3 code/verify_fourfold_nonsymmetric_forms.py`、`python3 code/verify_fourfold_symmetric_classification.py`、`python3 code/verify_fourfold_commutative_forms.py`。既存の四重直線の全候補の有限認識・全一周期化・明示族の同型式は `python3 code/verify_fourfold_dual_frobenius.py`、`python3 code/verify_fourfold_frobenius_pbw.py`、`python3 code/verify_fourfold_lift_isomorphisms.py` で検算する。二変数の剛性と正規射影の別証明は `python3 code/verify_fourfold_binary_rigidity.py` と `python3 code/verify_fourfold_dual_normal_obstruction.py` に保持する。逐次正規列、横断持上げ、三成分反例は `python3 code/verify_sequential_normal_recognition.py`、`python3 code/verify_fourfold_normal_lifts.py`、`python3 code/verify_unbalanced_cycle_obstructions.py` で再生成する。共通数値類の有限模型は `python3 code/verify_balanced_curve_certificates.py --certificate-json build/balanced-curve-certificate.json` で、普遍重なり・非被約グラフ・次数不保存の非Koszul反例を再検証する。既約特異型の幾何的入力は `python3 code/verify_geometric_incidence.py --certificate-json build/geometric-incidence-certificate.json` で、既約節点・尖点・接触二conicと各対合twistを再検証する。一般の存在消去算法の実装とは区別する。二変数族の全認証は `python3 code/verify_klein_bivariate_classification.py --certificate-json build/klein-bivariate-classification.json` から、滑らか域・七直線・九交点・四孤立障害・負の直線をキャッシュなしで再構成する。計算はSymPy・NumPy・python-flintを使い、浮動小数点rank判定は使わない。全中心の追跡入力 `code/data/klein-central-quartics.json` は検証時に中央性を再確認する。PDFとSyncTeXはbuild/に生成し追跡しない。GitHub接続はmain更新に必要で、公開範囲を変更しない。

as4は通常graded四次元、nc-p3はindexed四次元、非可換del Pezzo研究は幾何的復元を担う。本repoは任意次元の認識・効果性の一般原理と証明書を正本とし、分類本体を重複管理しない。

## 研究間の成果還元（研究固有の運用）

本研究をAS正則代数・非可換代数幾何の共通理論基盤として運用する。一般定理・有限証明書・反例は本repoを正本とし、具体的な適用先（nc-p3、as4、非可換Fano・del Pezzo、重み付き射影空間、Ginzburg正則性等）はresearch-hubから選ぶ。新成果が他研究に有用な場合は、適用条件・既存結果との比較・実際に減る証明義務を確認し、対象repoのmainへ限定的な成果還元を行う。逆に対象研究の認識障害を共有可能な範囲で取り込む。主担当の自律性・実行状態・並行変更を維持し、外部成果を待つことを求めない。具体的な手順、共有範囲、検証・保存・hub更新は [AGENTS.md](../AGENTS.md) の「他研究への成果還元」に従う。現在の一般有限認識と全対象被覆の未解決性は変えない。

**具体的な成果還元。** 本repoの四交換子判定の固定出典は 8e44f39f3420f3ac858567163126c5c392fb6467。as4の独立外部ノート版2で、交換子関係四次元以上のapolar族のAS開性を三つの階数条件へ還元した。nc-p3の独立認識ノートv13・閲覧module v14では、四窓を一つの自己同型で閉じて同じ四交換子模型へ移せる有限入射の像で K∩D=U₄∩D を得た。両mainの保存と遠隔一致を確認。四直線cycle・相対Noether性の入力ほか従前の適用は保持した。全分類・実行中の課題・本文と計算は変更していない。出典、利用側の保存先、残る証明義務は [NOTES](NOTES.md) §6 を参照。

## 一般原則と保存許可

以下は研究固有の計画と区別する恒常的な運用原則である。

1. **入口・正本。** research-hubの該当項目、本方針、AGENTS.mdを確認する。数学の詳細は本repo/mainを正本とし、日常todoは分離する。全旧資料の通読を再開条件にしない。
2. **目標。** 数学的重要性、新規性、理解、応用、正確性、実現可能性を総合して研究価値を高める。重要な変更理由と、解決済み部分・残余を現在形に統合する。
3. **確実性。** 証明済み・追加仮定付き・未完成・予想・計算的観察を区別し、仮定・依存・証明先を明示する。本文、論理点検、計算、形式証明、新規性確認は別の状態。誤りは依存先とhubまで訂正する。
4. **文献・論文。** 重要な既知結果は一次資料で仮定と参照箇所を確認する。未確認書誌や優先権を推測しない。日本語LuaLaTeXを基本とし、本文付き主原稿をpapers/as-decidability.texに置く。価値のある結果と必要な証明を保持し、論理順に統合する。
5. **ノート。** 着想・例・反例・本質的障害・再取得困難な情報を現在有効な知識として整理する。日誌・全試行・会話・重複証明を蓄積しない。
6. **軽量な一式。** 方針・ノート・論文と必要な最小限のソース、入力、証明書、コード、書誌、再現手順を保持する。旧ZIP・旧原稿・バックアップ・キャッシュ・組版中間物を除き、有用な元内容を移行・確認前に失わない。軽量化のために数学内容や検証可能性を削らない。
7. **保存許可。** 通常コミットとmain反映を追加承諾なしに行い、長時間は15〜30分を目安に保存する。並行変更を保持し、force pushとGitHub Actionsの追加・起動を行わない。GitHub管理前は現行一式とPDFをLibraryへ保存するが、本repoのGitHub管理開始後は定常二重保存やZIP不要。Libraryはpush不能時の緊急保存または別途依頼時に使い、既存ファイルは明示指示なしに削除しない。
8. **再現。** 日付・版・記法・参照を揃える。hubのLuaLaTeX/latexmk/VS Code設定を参考にしPDF・SyncTeXはbuild/に出力、原則Git追跡しない。必要な組版・計算・参照確認を行う。生成、検証、組版、main反映、Library保存、hub更新は実際に確認した範囲を別々に報告する。
9. **hub。** 区切りには先に本repoの原稿・ノート・方針・READMEを保存し、その内容に基づいてresearch-hubの到達点、確実性、核心、次の一手、依存、再開先、実際の資料確認日を更新する。最新hubと並行変更を保持し通常コミットを用いる。詳細todoと証明をhubへ複製せず、失敗時は本repoを保存した上で未反映事項と理由を報告する。

