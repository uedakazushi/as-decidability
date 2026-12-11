# 原稿と組版

2026-12-12 / v0.34

主原稿は [as-decidability.tex](as-decidability.tex)。日本語LuaLaTeXの研究草稿で、一般次元の有限認識・有効分類の問題と、そのための有限証明書を扱う。全一定差分の二重二次曲線への通常graded持上げでは、双対の四次までの次元14641と全最高次数対合だけからAS性を認識した。次数5の消滅や有限性は入力せず、中心正則切断と商内の正則正規切断から導く。四重直線商を持つ全候補では、正規性を仮定せず有限Frobenius条件とAS性の同値を証明し、全持上げの存在域・一周期性・逐次Ore表示、曲率を含む全標準形と商を忘れた全indexed同型を決定した。純二変数関係と三次成分による局所閉な認識も独立に証明した。明示的なKlein一変数族の全AS locus、最小認識幅、族内のindexed・shift同型類も保持する。一般次元の全対象の有限認識や、全indexed四次元候補の被覆は未解決である。通常gradedの標準14641型ではas4の有限atlasから可構成性が得られ、Koszul開性・一様有限cutoffの存在も同原稿に証明されている。cutoffの数値と全分類の独立監査は別に残り、通常gradedの可構成性を未解決とは記さない。

## 公表の中心結果と構成

現行369頁は複数の成果を保持する統合研究草稿である。一般有限認識の完成を公表の条件にせず、次の二つを優先して独立に評価できる証明へまとめる。ここにあるのは公表構成の方針であり、独立論文のファイルはまだ作成していない。主原稿と有効な全証明は引き続き `as-decidability.tex` と分割節に保持する。

| 優先 | 中心結果 | 公表前に閉じること |
| --- | --- | --- |
| 第一候補 | [楕円並進とfiltrationの有限性](sections/elliptic-obstruction.tex)：一頂点8次元Koszul–Frobenius代数に無限filtrationがあり、有限filtrationがない | Piontkovski03 Q7.3／公刊2005年版Q6.3の後続調査、ann対応と全colon条件、[有理係数例](sections/elliptic-arithmetic.tex)の規約。既出性は未確定 |
| 第二候補 | 全一定差分ribbonへの全通常graded持上げの四次認識 | 任意候補から中心・正則正規構造を強制する部分を主定理にし、既存Clifford・PBW結果との仮定の差を明記する |
| 第三候補 | 四重直線への全AS持上げのindexed同型分類 | 既知の導分単独分類と、曲率・内在的復元・indexed剛性・枝間分離の貢献を分ける |

有限filtrationの不存在は有限証明書一般の不存在ではない。混合ribbon族の中心一次部分が零であることも、他の全既知族やZhang twistとの相違を証明しない。これらの範囲はIntroductionでも保持する。一般の認識・幾何的証明書・中心模型・最適cutoff7は必要な依存と応用として用い、二つの短い公表核を全研究の完成まで待たせない。

## 二重二次曲線の全graded認識と残る範囲

[差分零の中心像](sections/ribbon-frobenius-center.tex)と[非零差分の中心像](sections/ribbon-nonzero-center.tex)から、[全一定差分の認識](sections/ribbon-nonzero-cut.tex)を得る。S_dの八関係内の全六次元関係空間を扱い、E=A!の次数0〜4が14641で、次数4への全積対合が完全であることがAS4の必要十分条件となる（`rnc-all-stationary-lifts-recognition`）。次数5は判定に使わない。中心二次像の階数2をNakayama作用と直交標準形で排除し、残る第二切断の全場合を三次元数と四次対合で決定する。全差分と全切断を動かすA¹×Gr(2,8)内でAS locusは有効局所閉となる。次数3・4の挿入行列は12×16・16×64で、必要な階数は8・15である。

[中心切断の認識](sections/ribbon-central-cut.tex)は、全一定差分dのh=Y²を殺す切断を完全に決定する。f=W²+uW+v、u=aX+bY+cZ、v=pXY+qXZ+rYZに対して、du=0とar−bq+cp=0が必要十分条件であり、悪い場合を含めて全Hilbert級数を与える。さらに差分零では他の全中心直線も扱い、Cliffordノルムと最高次数対合から第二切断の正則正規性を導く。有限性を入力しないため、h切断のW²係数は、係数零なら四次元数が2以上となる商によって排除する。

[全束列の表示](sections/ribbon-dual-presentation.tex)は、既知のsplit ribbon幾何とPicard群から任意のλ列を記述し、八関係と双対の位置依存PBW基底を与える。標準六関係模型はAS iff 全差分一定で、隣接係数の一致・不一致による三次元数20・16を決定する。一定非零模型は既知の斉次化U(sl₂)である。[切断前の障害](sections/ribbon-dual-obstruction.tex)には、定常双対の全中心C[Y²,W²]上自由階数16の素性、通常の正規冪零元の不在、非両側零化子の例を保持する。この障害を越えて切断後に正規列を回復する。非零差分の混合型YW+(d/2)(2XZ+h)ではκ≠d²/4が正の条件であり、d=1で双対Aの次数一中心が零となる例も明示する。

全一定差分の通常graded判定CLIはrepoルートから実行する。`--difference d`の既定値は0である。二つの切断の係数基底は`XY,XZ,XW,h,YZ,YW,ZW,s`である。

```sh
# 非零差分の混合正例：AS
python3 code/recognize_commutative_ribbon_lift.py --difference 1 \
  --cut 0,0,0,-1,0,0,0,1 --cut 0,1,0,1/2,0,1,0,0
# d=0：AS、双対次元 [1,4,6,4,1]
python3 code/recognize_commutative_ribbon_lift.py \
  --cut 0,0,0,1,0,0,0,0 --cut 0,0,0,0,0,0,0,1
# nonAS、双対次元 [1,4,6,3,0]
python3 code/recognize_commutative_ribbon_lift.py \
  --cut 0,0,0,1,0,0,0,0 --cut 0,0,1,0,1,0,0,1
python3 code/verify_ribbon_nonzero_center.py
python3 code/verify_ribbon_nonzero_cut.py
python3 code/verify_ribbon_central_cut.py
python3 code/verify_ribbon_frobenius_center.py
```

`rfc-degenerate-pairing-example`の切断s−h,XZ+hは次元14641を保つが、対合rankが3・4・3なのでnonASとなる。CLIでは`--cut 0,0,0,-1,0,0,0,1 --cut 0,1,0,1,0,0,0,0`で再現できる。

CLIは有理入力を複素数体上で解釈し、次元と全積対合を厳密に計算する。入力エラー、数学的なnonAS、検算と全候補への本文証明を区別する。任意indexed・非定常持上げの判定ではない。既存の表示と障害の再現は`verify_ribbon_dual_presentation.py`と`verify_ribbon_dual_obstruction.py`。PBW語還元を共有し、独立した実装による形式証明とは扱わない。

全六節は主原稿の一部であり、独立した別論文ではない。Bayer–Eisenbudのribbon分類、Le Bruyn–Smithの斉次化sl₂、Hu–MoriのClifford二次完全交叉と今回の認識の範囲は[文献比較](../research/LITERATURE.md)に記す。全六関係に対する有限認識の新規性と認識次数4の最小性は未確定である。

## 四重直線商の有限認識と同型分類

[有限Frobenius双対の階数](sections/fourfold-dual-frobenius.tex)は、S(δ)の双対を任意の二次二族で割った146410型Frobenius候補について、純二生成元関係が全位置で一本かつ非退化となることを証明する。[PBW性と有限認識](sections/fourfold-frobenius-pbw.tex)は、この結果と非周期な三次剛性を合わせ、六関係Rᵢ⊂Qᵢという四重直線商を持つ全候補で、AS性と有限Frobenius条件が同値であることを示す。三次の四つの重なりをA₃=20から解消し、全次数PBW性と左右Koszul性へ進む。正規列・整域性・Noether性・表示の周期性は入力しない。

任意両側列δについて、四次元二項係数型AS持上げが存在することはδᵢが一定であることと同値である（`ffp-complete-lift-locus`）。固定周期pの候補ではEの幅0,…,5と幅4への全積対合だけで判定でき、PBW証明書も有限計算で構成できる（`ffp-effective-finite-test`）。この幅5の最適性や一般の四次元候補への同じ判定幅は主張しない。

[持上げの一周期化と明示族分類](sections/fourfold-lift-isomorphisms.tex)は、全AS持上げが通常graded AS代数のZ代数にindexed同型となり、最小正indexed周期が1であることを証明する。対称関係で残る交代係数は、混合導分の内的表示と位置別の符号により消去する。明示族A(d,η)の全indexed同型類と一周期模型の通常graded同型類は、非零母数の[d²:η²]と原点によりP¹(ℂ)⊔{*}と同定される。これは明示族の同型類集合であり、全持上げの同型分類やmoduli scheme・stackの同値ではない。商写像を恒等で固定する場合と、核だけを保つ場合も区別する。

普遍恒等式と明示模型の厳密検算はrepoルートから次を実行する。

```sh
python3 code/verify_fourfold_dual_frobenius.py --certificate-json build/fourfold-dual-frobenius-certificate.json
python3 code/verify_fourfold_frobenius_pbw.py --certificate-json build/fourfold-frobenius-pbw-certificate.json
python3 code/verify_fourfold_lift_isomorphisms.py --output build/fourfold-lift-isomorphisms-certificate.json
```

任意次数へのPBW結論、有限Frobenius条件からの全階数定理、任意indexed同型の尽くし上げは本文の証明である。これらのコードが任意の関係空間を入力する汎用認識CLIを実装したという意味ではない。既知のDiamond LemmaとKoszul--Frobenius対応、および本稿の具体的証明の関係は [文献比較](../research/LITERATURE.md) に記す。具体的な認識・分類の新規性は未確認である。

既存の `fourfold-normal-lifts.tex` は商の周期と横断チャート、`fourfold-binary-rigidity.tex` は純二変数関係一本の全層での非周期剛性と交代AS族、`fourfold-dual-normal-obstruction.tex` は正規二切断による別証明と低次数の一次零積障害を担う。これらの有効な証明と検算を保持する。後二節の再現は `python3 code/verify_fourfold_binary_rigidity.py --certificate-json build/fourfold-binary-rigidity-certificate.json`、`python3 code/verify_fourfold_dual_normal_obstruction.py --certificate-json build/fourfold-dual-normal-obstruction-certificate.json`。全て主原稿の一部であり、独立論文ではない。

## 四重直線への全持上げのindexed分類

[一導分の剛性](sections/fourfold-rank-one-isomorphisms.tex)は、任意indexed同型を位置別スカラーと通常graded同型へ帰着する。可換超平面を標識として固定せず、別のOre基底が現れる中心曲率例外も含む。[全曲率標準形](sections/fourfold-rank-one-normal-forms.tex)はr=2の三型と二曲率、r=1の四導分とP¹⊔12点の全曲率軌道を与え、内在的な旗・中心・交換子像によって全同型に昇格する。[全分類表](sections/fourfold-lift-classification.tex)は正規対の作用比で表示群を分離し、六行の非交和として全持上げの同型類を記述する。一般AS4の全被覆、粗モジュライschemeやstackの主張は含まない。

有理7係数の一導分表示は `python3 code/classify_fourfold_one_derivation.py a b c d r s t` で複素数体上の同型類キーへ分類できる。CLIは零導分と中心曲率も扱うが、任意の六関係からの認識全体は実装していない。

係数恒等式の再現は `python3 code/verify_fourfold_rank_one_isomorphisms.py` と `python3 code/verify_fourfold_rank_one_normal_forms.py`。導分単独の分類はCLOR14の既知表で、Sierra11の一般twist対応と今回の強い剛性を区別する。LV26の点スキーム定理はスキームとしての三次式の出典であり、同型分類の代用ではない。

## 全Ore表示と境界を含む同型分類

[非対称非可換型](sections/fourfold-nonsymmetric-forms.tex)はδ=0、量子平面・Jordan平面への二変数多項式拡大、固定座標の六母数chart、全indexed同型と自己同型を扱う。[対称型](sections/fourfold-symmetric-classification.tex)は三係数族C(α,β,γ)のAS性を明示双対で証明し、正規一次矢対からUを回復して全indexed類A¹⊔四点を決定する。選んだ通常graded模型Bの類はA¹⊔六点であり、二つのrank一境界だけが二分される。

[可換型と認識](sections/fourfold-commutative-forms.tex)は二導分の五小行列式、階数0三類、階数2H(κ)のκ²分類、全持上げの逐次Ore表示を証明する。純二変数関係一本・非退化・A₃=20 iff ASを全Ore模型で証明し、固定周期のAS locusを局所閉と記述する。同じ三次判定が先に保存されたnc-p3固定版も引用し、本稿への独立の証明経路として整理する。導分階数1と全表示間同型は後続の三節で決定し、Jordan型と中心平方曲率の重複を分類表に統合する。ZZ09からの強Noether等の性質と具体的分類の新規性を区別する。

```sh
python3 code/verify_fourfold_nonsymmetric_forms.py
python3 code/verify_fourfold_symmetric_classification.py
python3 code/verify_fourfold_commutative_forms.py
```

全三節は主原稿の一部であり、別の論文ではない。全次数証明と任意同型の尽くし上げは本文による。有限コードは普遍係数恒等式・対合・同型式の検算であり、形式証明ではない。

## 曲線による一様認証

`sequential-normal-recognition.tex` は任意d・cの幅1逐次正規性からのAS認識、双対Hilbert等式によるKoszul持上げ、弱い低次数入力からの全正則性、およびJordan例を担う。`unbalanced-graph-obstructions.tex` は19/20小行列式条件も通過する三成分の非Koszul例と最初のホモロジーを扱う。いずれも本文の一部であり、独立論文ではない。

`uniform-elliptic-certificates.tex` は、非被約を含む種数1 Gorenstein曲線上の共通数値類・次数4の任意束列をFourier–Mukai半安定性保存からKoszul認証する。`reduced-elliptic-certificates.tex` は被約型の初等証明と全CIの有限次数保存判定、`fourfold-line-certificates.tex` は四重直線の明示非定常PBW表示を担う。`geometric-incidence.tex` が二正規族、任意CI、次数保存グラフを有限証明書へ接続する。いずれも主原稿から読み込み、独立論文ではない。一般の全AS候補被覆と系の新規性は未確定である。

## 任意次元の中心認証

[全中心有限性への障害](sections/central-finiteness-obstruction.tex)は、特殊AS fiberの中心正則列と非零中心Poisson括弧から、同補完曲線の一般fiberが全中心上有限でないことを証明する。[二次正規鉛筆](sections/klein-normal-pencil.tex)の二元による商を、[滑らかな楕円切断代数](sections/elliptic-section-certificates.tex)と[二成分節点曲線の切断代数](sections/nodal-elliptic-certificates.tex)の全Koszul分解、[二正規元認識](sections/elliptic-normal-recognition.tex)へ接続した。[同補完曲線への応用](sections/klein-elliptic-recognition.tex)は、元のテンソルが定義される全t≠5/3でAS正則性を認証する。六つの幾何chart・五つの代数chartの除外積のgcdで滑らかな開域を覆い、残る五つの節点fiberは独立な評価束の証明と有限行列計算で認証する。既知AS点や途中商のKoszul性は入力しない。

再現は `python3 code/verify_klein_normal_pencil.py --geometry-at-two --certificate-json build/klein-normal-pencil-certificate.json`。[任意基底変更](sections/central-base-change.tex)の中心R³⊕Ann(f)²と有限jetの例は `python3 code/verify_central_base_change.py --certificate-json build/central-base-change-certificate.json` で検算する。後者は認証済みSmith模型の帰結を扱い、元の交換子行列を再計算するコードではない。

[相対中心の節](sections/relative-centre-open.tex)は、中心正則列の次数型を指定し、元の族上で局所延長する中心を持つAS点の最大開集合を計算する。既知のAS基点や導分条件は不要であり、有限交換子核、有限中心自由模型、Koszulホモロジーの零化イデアルの縮約、有限格子補間から実際の中心固定証明書を出力する。階数層化により、fiberごとに同次数の中心正則列を持つAS点全体も有効可構成に決定する。一般算法全体の実装・普遍候補への実行は未完である。

[導分による認識](sections/euler-central-recognition.tex)は、一点で評価単射性またはEuler条件を検査することで、相対認証域への所属を保証する。保持するt=2のDer₄=140、Inn₄=135、Z₄Euler=5をQQで独立認証した。再現は `python3 code/verify_klein_euler_derivations.py --certificate-json build/klein-euler-derivations-certificate.json`。既認証のAS・中心正則性と合わせ、同点の全候補上のAS開近傍を本稿の一般定理から得る。開近傍の全不等式の展開は未実行である。

周期二の点の比較は `python3 code/verify_klein_euler_derivations.py --period-two --certificate-json build/klein-period-two-euler-certificate.json` で再生成する。HH¹₄=7、普遍syzygyのrank2・核3、全単一評価rank5/6・共同評価を認証する。[中心変形の節](sections/klein-centre-deformations.tex)は別の同補完曲線の実障害、中心3→5、中心のPoisson構造、二枝の節点での相対中心R³⊕(s)²と認証域D(s)/V(t)を証明する。前者の曲線ではcを相対認証できるが、全候補上では同次数の四中心を延長できない。

実変形の一次認証は `python3 code/verify_klein_center_obstruction.py --certificate-json build/klein-center-obstruction-certificate.json`。一般点のQQ(t)中心とcへの特殊化は `python3 code/verify_klein_center_obstruction.py --generic --certificate-json build/klein-same-completion-centers-certificate.json` で再生成する。一般点ASの初期のgenerizationによる証明も保持するが、現在は同補完曲線の全域を切断代数から独立認証できる。有限のHilbert一致だけから結論しない。中心有限ASの斉次中心正規化上の自由性と、中心次数の一般の非有界性も第20節に証明した。

同補完曲線では `ker-universal-flatness` により、R₀=Q[t,(3t−5)⁻¹]上の全次数自由性と、任意可換R₀代数への基底変更後の14641型線型分解の完全性も得る。係数環上の各内部次数での分裂完全性を使い、中心の基底変更可換性や非体上のAS性は主張しない。

## 異補完曲線で完了した分類

入力域と五つの障害点を

$$
T=\mathbb C\setminus\{5/3,142/159\},\qquad
\Sigma=\{1/2,14/25,4/3,25/21,36107/31164\}
$$

とすると、全ての $a\in T$ で、四次元二項係数型AS正則性の必要十分条件は

$$
\delta_{\mathrm{AS}}(a)=P_\Sigma(a)\ne0,\qquad
P_\Sigma(t)=(2t-1)(25t-14)(3t-4)(21t-25)(31164t-36107)
$$

である。展開した原始整数係数も本文と検証器に収録した。各正則fiberでは、四つの四次中心元を選び、各始点の行をその中心多項式環上の自由加群、階数256として認証できる。行のHilbert級数は $(1-u)^{-4}$、四中心商は $(1+u+u^2+u^3)^4$ である。

双対の有限bar条件は $U_7=U_8=\cdots=T\setminus\Sigma$ で安定し、最小の一様内部次数cutoffは **7** である。また、関係の全ての $6\times4$ 評価行列が全射影点でrank 3以上となることも、この族ではAS性と同値になる。異なるパラメータは任意のindex shiftを許しても同型にならないので、$T\setminus\Sigma$ がこの族内のAS同型類を重複なく表す。

これらは [sections/klein-as-locus.tex](sections/klein-as-locus.tex) の `kas-exact-as-locus`、`kas-optimal-cutoff`、`kas-evaluation-criterion`、`kas-family-classification` にまとめた。中心上有限性やGK次元4だけからKoszul性を推論せず、四中心商の有限上界と算術的な全例外認証を使う。全四次元候補、Zhang twist同値、各fiberの最小周期の全分類へは主張を広げない。

## 組版と資料

repoルートで `latexmk`、または `latexmk papers/as-decidability.tex` を実行する。LuaTeX-jaを含むTeX Live/MacTeX、latexmk、BibTeXが必要。出力は `build/as-decidability.pdf`、SyncTeXは同じbuild/。PDFと中間物は追跡しない。

VS Codeではrepo全体を開き、LaTeX Workshopの既定レシピを使う。分割原稿には `% !TeX root = ../as-decidability.tex` を置く。エンジンを迂回するprogram指定は置かない。テンプレートと設定はresearch-hubの2026-11-20版を参考にした。

引用・書誌は [references.bib](references.bib)、一次資料確認箇所は [研究文献](../research/LITERATURE.md)、実際の確認範囲は [検証状況](../research/VALIDATION.md) に置く。AIによる調査・執筆・計算支援を本文に明記する。本文の証明、有限行列計算、形式証明器による確認、人間による独立確認を区別する。

## 本文の構成

本文は `sections/` に分割するが、同一論文として読む。前半では有限テンソル模型、有限認識・軌道分類、低次元、filtration証明書とその楕円障害、正規拡大、indexed正規族と周期制約、高次数のK₂商と反標準切断、双対イデアルの不存在証明書、商の周期的分解とTate証明書を扱う。高次数の持上げは商のK₂性と全Hilbert級数を独立の入力とし、そのための有限証明書と適用制限を明記する。

第14節は中心上の有限模型、第15節は任意次元・有限周期indexedの高次ホモトピー、第16節は非PBWなClifford例と二次完全交叉の切断、第17節は中心上有限でないSklyanin例、有限体還元、三次商の実際の行列、中心模型の有限型被覆の障害を扱う。完全性を保証する理論証明と、個別の有理係数行列の厳密計算は区別する。

第18節は有限中心商からの模型構成と有限周期indexedの直接認識、第19節は中心自由性の有限幅、良い還元による持上げ、最小周期4の具体入力の独立認証、量子交換関係の一周期化を扱う。中心商と低次数の単なる一致ではなく、全次数へ進む論証を本文に含む。具体的indexed商の高次ホモトピー行列はまだ計算していない。

第20節は中心を選んだ族の有効開認証、任意次元の導分評価による持上げ、相対中心次数型の最大開集合と階数層化、20点配置の射影非同値性の開性、明示的一変数族を扱う。Q(t)上の中心断面・双対と、有理基点での軌道接空間を厳密計算し、t=2を含む非空開集合上のAS性と最小周期4を証明する。全AS locusは第22節で決定する一方、最小周期4のlocus全体は別に残る。

第21節は曲線族の境界を扱う。既知一般点のHilbert下界と有限中心商による認証、中心格子の飽和、有限体一点から数体の全共役点への持上げを証明する。同じ一変数族で、正しい14641 Frobenius双対を保つU₆\U₇の四点とU₃\U₄の第五点、ASである七つの分母例外点、ASのまま最小周期2になる点を区別する。評価rank≤2の発生域を五点に決定し、自由corner、局所torsion、有限次元加群の完全充満忠実な埋込みを論証する。さらに全入力点での双対Frobenius性、次数5までの平坦性、三trace不変量による全パラメータのindexed・shift同型分離を証明する。

第22節は中心上有限性、増大、左右Noether性、AS locusの全域認識を扱う。五中心商と残余点の認証により中心有限locusを決定し、一般の中心二次関係と一cornerの恒等式から、五点の外でGK次元がちょうど4となることも独立に証明する。四歩cornerの構造、中心のsocle厚化の可能性、三次数のAS十分条件を整理した後、四中心商の選択関係行による上界と全残余因子の認証によって、上記の判定多項式と最適cutoff 7を得る。

## AS locusの再現

repoルートで依存ライブラリを導入し、次を実行する。Python、SymPy、NumPy、python-flintを使い、浮動小数点によるrank判定は使わない。

```sh
python3 -m pip install -r requirements.txt
python3 code/verify_klein_as_locus.py --certificate-json build/klein-as-locus-certificate.json
```

既定の実行は、追跡した二次関係と `code/data/klein-central-quartics.json` から四中心商の次数13までをQ(t)上で再生成し、全80交換子を再検査し、chartの全例外因子を算術認証する。最終chartの141因子は、134個の正の因子、五つの否定点、二つの入力極からなる。134因子の全複素根は128個の剰余点の証明書で覆われ、未判定因子は残らない。

長いchart計算と例外認証を分けて再現する場合は、次を使う。

```sh
python3 code/verify_klein_as_charts.py --certificate-json build/klein-as-chart-certificate.json
python3 code/verify_klein_as_locus.py \
  --chart-certificate build/klein-as-chart-certificate.json \
  --certificate-json build/klein-as-locus-certificate.json
```

後者は指定したchartを再計算せず、その出典とdigestを記録する。chartの再生成と算術認証の成否は別々に確認する。出力は `build/` に置き、再生成可能な大量JSONは追跡しない。

この検証器は正の全域認証と判定多項式の係数を出力する。定理全体には `verify_klein_flatness.py` の全域Frobenius性、`verify_klein_free_corner.py` の五点の否定証明書、`verify_klein_boundary.py`・`verify_klein_obstruction_cycles.py`・`verify_klein_early_obstruction.py` の最初のTor障害、`verify_klein_rank_locus.py` の全評価rank低下域、`verify_klein_parameter_invariants.py` の同型分離も用いる。各コードは `code/` にあり、依存する数学的証明と実行済み範囲は主原稿の再現節および検証状況に記す。cutoff 7は正の全域認証と五点の障害を合わせた結論であり、普遍bar行列を全パラメータで一括消去したものではない。

同補完曲線A°(t)の全域認証は `python3 code/verify_klein_same_completion_locus.py --certificate-json build/klein-same-completion-locus-certificate.json` で再生成する。元のテンソルから六つの幾何chart・五つの有限代数chart・五節点fiberとcを全て再計算し、除外積のgcdと入力の唯一の極を検査する。元のテンソル以外の既知AS性やキャッシュは入力しない。境界だけは `verify_klein_nodal_boundary.py`、一つの開chartは `verify_klein_elliptic_open.py`、一点t=2は `verify_klein_normal_pencil.py --as-at-two` で実行できる。

## 次の課題

まず上記二つの中心結果について、一次資料との比較と短い証明依存を閉じる。位置依存切断へのindexed拡張は、新しい未被覆層を認識するか、非定常性を排除する構造定理が得られる範囲で進める。任意次元の逐次正規認識は、独立なKoszul商の有限証明書へ接続する。最小周期4等のambient対象には高次切断を併用する。指定商のfiber、退化・閉包、moduli stack、全候補上のAS開性、一般次元の有限分類、新規性の確定は未解決である。

各fiberの最小周期の全分類は副課題とする。五つの非Koszul代数の全Hilbert級数・全最小分解、他の族で初出Tor障害を遅らせる機構、中心上有限でないindexed対象を含む全被覆も残る。研究全体の優先順位と具体的な再開先は [研究方針](../research/PLAN.md) を正本とする。
