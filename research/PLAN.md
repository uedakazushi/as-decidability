# AS正則Z代数の有限認識と有効分類：現行研究方針

2026-12-12 / v0.34

## 研究固有の目標と現状

**任意の一定差分の二重二次曲線への全通常graded持上げを四次までで認識した。** S_dの八次元二次関係空間Q_dに含まれる任意の六次元Rに対して、A=T(V)/(R)が四次元二項係数型AS正則であることは、双対E=A!の次数0〜4の次元が(1,4,6,4,1)で、次数4への全積対合が完全であることと同値である（`rnc-all-stationary-lifts-recognition`）。d=0の可換商S₀=C[x,y,z,w]/(w²,xz−y²)に加え、全てのd≠0を含む。E₅=0・有限次元性・Koszul性・切断の正規性は入力しない。中心二次像の階数をNakayama作用から一以下に抑え、中心正則切断と第二正則正規切断を回復する。非零差分ではNakayama作用のU⊕kWへの分解を二次関係の次元から証明し、六つの直交標準形を全て排除する（`rnc-center-rank-bound`）。全差分と全切断平面を動かしたAS locusもA¹×Gr(2,8)内の有効局所閉集合である（`rnc-locally-closed-as-locus`）。任意indexed・非定常持上げ、標識を忘れた全同型分類、認識次数4の最小性、具体的な新規性は未確定である。

**非零差分の残る中心方向と第二切断を決定した。** c=s−κhを殺したC=D_d/(c)、h=Y²、s=W²で、θ=(Y³−2XYZ)/h、K=W+(d/2)θと置く。K自体はhを逆にした代数の元だが、二次以上のClifford次数成分はCと一致する。四次までの条件を満たす第二切断は、SO(q)による基底変更と非零スカラー倍の下で、純P₂型f=αh+φ(a)、α²−q(a)≠0、または混合型f=YW+(d/2)(2XZ+h)、κ≠d²/4に限られる（`rnc-central-line-recognition`）。ここでP=k⟨X,Y,Z⟩、q(aX+bY+cZ)=b²−ac、φ(X)=XY、φ(Y)=2XZ+h、φ(Z)=YZ。両型は正則正規切断を与える。混合型の双対は次数一中心が零で、斉次化U(sl₂)と通常graded同型ではない（`rnc-mixed-positive-family`）。これは指定中心切断を選んだ表示の一覧であり、抽象的な全同型類の重複を除いた分類ではない。

**任意の一定差分で、h=Y²を殺す全有限切断も決定した。** D(d)/(h)で第二切断は有限性からf=W²+uW+v、u=aX+bY+cZ、v=pXY+qXZ+rYZに正規化できる。AS持上げとなる必要十分条件はda=db=dc=0とτ=ar−bq+cp=0である（`rcc-complete-h-cut`）。この場合は二次PBW・Koszul・Frobeniusで、逐次正則正規列を得る。全有限切断のHilbert列は、許容域で(1,4,6,4,1)、du=0・τ≠0で(1,4,6,3)、du≠0で(1,4,6,2)である（`rcc-hilbert-strata`）。他の中心方向は上の二型と中心像制限により認識できる。

**二重二次曲線では全束列の双対を明示し、零化子法の直接拡張を妨げる構造を特定した。** 種数一ribbonの既知の分裂とPicard群を用いて、任意の差分列dᵢに対する八関係と双対の全PBW基底を得た（`rdp-section-presentation`、`rdp-dual-pbw`）。一定差分の双対は全中心C[Y²,W²]上自由階数16の素環であり、通常の非零正規冪零元がどの次数にもない（`rdo-prime-normal-obstruction`、`rdo-exact-center`）。差分零では位置依存の平方零正規一次族も排除した。平方零元XYの右零化子が両側でない明示例もある。これは切断前の障害であり、二つの追加関係を課した有限Frobenius商のKoszul性を否定しない。全ての一定差分の通常graded切断で中心像と正規列を回復した。位置依存のindexed拡張を次の主課題とする。

**標準六関係のribbon持上げを三次で認識した。** 八関係からw²とxz+zx−2y²を外した模型では、AS4 iff 全三次元数20 iff dᵢ一定である（`rdp-canonical-lift`）。係数の異なる隣接位置では三次元数は16となる。一定係数なら二つの切断は中心正則列で、非零係数は既知の斉次化U(sl₂)である。全一定差分の通常graded持上げは上の四次認識で解決した。非定常・indexed全持上げは未解決で、この標準模型の非定常排除を他の持上げへ広げない。

**任意次元の逐次二次正規列からAS性を有限認証できる。** 有限周期の二次Z代数Aの双対EがHilbert級数(1+t)^dのFrobenius代数であり、c≤d本の二次族が各段の商で幅1正規で、最終商Cを独立にKoszulかつH_C=(1−t²)^c/(1−t)^dと認証できれば、Aはd次元二項係数型AS正則となる。全段の商もKoszulで、切断列は左右正則となる（`snr-general-as-recognition`）。次数3の次元比較で各段の次数1単射性を得て、二次双対側の逆順正規列へ移す。両端のHilbert級数が一致するため、途中の零因子の最初の次数の寄与は相殺できず、双対列の全正則性が従う。四次元の二正規元認識はその特例であり、正規化自己同型・有限位数・共通対合・低次数単射性は入力しない。Aの周期はgcd(d,2)を割り、最後の正則二次元の正規化作用から最終商も二段シフト同型を持つ（`snr-final-quotient-period`）。既知の正規切断双対性とKoszul降下を用いた定式化で、新規性は未確定。全AS対象がこの証明書を持つことは未解決である。

**四重直線商を持つ全六関係候補のAS性を、正規性なしで認識できる。** 任意の両側列δᵢと、S(δ)の八関係空間Qᵢ内の六次元空間Rᵢを取る。Aが四次元二項係数型AS正則であることは、全始点で二次双対の幅0〜5の次元が(1,4,6,4,1,0)、次数4への全積対合が完全であることと同値である（`ffp-finite-frobenius-as`）。双対の平方零族W,Zの積ω=WZとその零化子商を使い、純二変数関係が一本かつ非退化と示す（`fdf-frobenius-binary-rank`、`fdf-binary-nondegenerate`）。三次元数20と四つの重なりから全次数のPBW基底、左右Koszul性、H_A=(1−t)⁻⁴を得る。固定有限周期なら双対幅5と最高次数対合で有限判定でき、AS locusは有効可構成となる（`ffp-effective-finite-test`）。表示の周期性・正規切断・整域性を定理の仮定に追加しない。幅5の最適性や全四次元Frobenius候補への同じ上界は未主張である。

**全持上げの存在域はδ一定で、全て最小indexed周期1となる。** 正規性を課さない四重直線へのAS持上げはδᵢが一定の場合に限り、定常Ore模型により全ての一定値で存在する（`ffp-complete-lift-locus`）。対称な二変数関係では混合導分を次数1の元による内的導分として消し、交代項を位置別符号で一周期化する。非対称な場合は関係が既に定常である（`fli-all-fourfold-lifts-one-period`）。非零な合成可能経路の積も非零となる（`ffp-composable-domain`）。非正規持上げの存在・認識の残余は解消したが、指定した二次核の正規性は結論しない。この枝の同型分類は下記で完了したため、双対零化子法を他の商へ拡張し、最小周期4を覆う高次切断と接続することを主課題とする。

**四重直線商を持つ全AS持上げのindexed同型類を分類した。** 指定商・その核・二変数部分を忘れた同型類は、量子型Q_q（q≠0,±1、q↔q⁻¹）、対称型C（A¹と四点）、二導分型H(κ)（κ²）、一導分型の二つの表、残る中心曲率二類の非交和である（`flclass-complete-indexed-classification`）。一導分型ではD:U→Sym²Uの階数r=2の類が{0,1}×({(s,p)∈A²:p≠1}⊔Gm⊔{*})、r=1の類がP¹と12点となる。全曲率軌道を明示し、可換三空間Hと二変数部分Uの内在的回復、中心・交換子像を用いて標識を忘れた通常graded分類を証明した（`fcr1-unmarked-graded`）。階数0/1の微分Ore模型の任意indexed同型は位置別スカラーを除いて一つのgraded同型である（`fri-indexed-graded-rigidity`）。正規一次矢の対の作用比を用い、量子・対称・二導分・一導分/中心曲率の四群を分離した。Jordan型と中心平方曲率だけを一導分r=1の表へ統合し、全表示の重複を除いた（`flclass-branch-separation`、`flclass-central-overlap`）。これはこの商を持つ対象の同型類集合の分類であり、全AS4の被覆やmoduli stack同値ではない。導分単独の分類はCLOR14の既知の二次元evolution algebra分類に対応し、曲率・indexed剛性・全枝統合の新規性は未確定である。

**四重直線商の全候補は三次までの行列で認識でき、AS locusは局所閉である。** 純二変数関係が一本、その行列が非退化、全始点でA₃=20という三条件がAS性の必要十分条件となる（`fcf-cubic-as-recognition`）。固定周期では、関係線・非退化性の開集合上で64×48関係挿入行列の全45次小行列式を零とすればよい（`fcf-locally-closed-as-locus`）。双対四・五次と最高次数対合は入力しない。nc-p3の固定版1681f359に同じ三次認識があることを確認し、本稿では全Ore模型による独立証明を与えた。従来の幅5のFrobenius認識も有効であり、一般AS4の三次認識や最小判定幅は主張しない。

**非被約枝の次数保存は自動である。** 純一次元CM曲線のgeneric multiplicityをmα、豊富な束の成分次数をdαとすると、Σmαdα=4、全dα>0となる。非被約なら少なくとも一つのmα≥2であり、可能な重複度の各組で正整数解dαは一意である（`ugo-nonreduced-automatic-balance`）。従って非被約な二次完全交叉間の同型グラフは成分次数を自動的に保存し、追加の平方評価検査は不要となる。被約な混合次数の枝は別に検査する。

**速い19/20小行列式条件も通過する非Koszulグラフを構成した。** 三成分の輪に多重次数(2,1,1)の束を置き、三成分を巡回する同型を用いる。E=V(ab−x²,cx)の両射影はスキームとして正確な同型グラフで、四次minorのspanは19次元、三次minorは20次元だが、切断代数は非Koszulである（`ugo-exact-fast-graph`、`ugo-non-koszul-cycle`）。右Koszul複体は内部次数4以下で完全、内部次数5に初めてH₃,₅≅kが現れる（`ugo-first-obstruction`）。非境界cycleとそれを検出する汎函数を本文で明示し、全テンソルのQQ計算でも確認した。これはKoszul複体のホモロジーであり、Tor₃,₅との同一視は主張しない。

複素数体上で、多項式環と同じ二項係数型の線型最小分解を持つAS正則Z代数について、大域次元dを入力とする有限分類アルゴリズムの存在を研究する。分類とは有限個の代数的パラメータ空間とindexed同型の必要十分条件を与えることで、有限個の同型類を列挙する意味ではない。noetherian性・整域性・周期1を追加仮定しない。graded同型、indexed同型、shift同値、Zhang twist、全自己同型を持つstackを区別する。

**一般次元の有限認識・全分類は未解決である。** 主要な帰着は、有限候補空間のKoszul locusが有効可構成か、または全対象を覆う有効な可構成証明書族を構成できるか、という問題である。肯定的認識、不可能性、成立範囲の特徴付けをいずれも到達点とする。

**全二次完全交叉の共通数値類に対する一様切断認証を得た。** `uec-koszul-section-algebra` は、H⁰(O)=H¹(O)=k、ω=Oの種数1 Gorenstein曲線、次数4の豊富な束H、および全被約既約成分でLᵢ≡Hとなる任意の束列を対象に、二次・左右Koszul性とβₙ=4nを証明する。HRLST09の対角イデアルによるFourier–Mukai変換の半安定性保存を用い、Mₙの(rank,χ)=(2n+1,−4n)、次の評価束のSimpson傾き(n+1)/(2n+1)>1/2から全分解を構成する。曲線の被約性・分類・束列の周期性は不要で、これにより曲線型を個別追加する主課題は解消した。この系の新規性は未確定である。

**任意CIと成分次数保存を有限incidenceへ統合した。** `gic-effective-incidence` は、一般の四周期14641型Frobenius候補上に逐次正規二族・固定有限群の捩り・全二次完全交叉・全八グラフ射影と次数保存を置く。次数保存は被約グラフF上のO(−2,2)の切断が零か評価が全射かで有限判定できる（`rec-balance-square-test`）。被約台の有限incidenceと有限層計算を用いる。その像と補集合は有効可構成だが、全AS被覆や補集合の非AS性は結論しない。グラフの射影座標次数9と非可換Koszul cutoffは区別し、一般消去の全実装は未完とする。直線＋三次曲線を交換するexact graphは次数保存せず、四次minor span18のため速いrank19条件とも異なる。四重直線V(x²,y²)は任意非定常差分の明示PBW模型を与え、普遍12重なりと四模型の両射影をQQで検証した。

**独立二係数族の全AS locusを決定した。** U₀₀=u、S₀₀=t、S′=Sの族について、T=D(3t−5)、Σ₄={(294/625,14/25),(8/3,4/3),(7/5,7/10),(10/3,250/63)}と置く。四次元二項係数型の両側AS正則性は、U=T∖(V(25u−28)∪Σ₄)に属することと同値であり、残る全入力は指数増大する。有限GK次元のlocusもUで、そこでのGK次元は4である（`biv-complete-as-locus`）。H=(3t−5)(25u−28)、Φ=(u−2t)(25u−21t)、Ψ=(25u−71t+28)(71u−42t−70)により、U=D(HΦ)∪D(HΨ)を得る。Ω=D(H)上では四つの余次元二の点を除いた非基本開集合であり、一つの正則函数の非消滅条件では表せない（`biv-nonprincipal-open`）。各基本開上の全次数成分は有限射影で、任意の可換基底変更後も正規列とKoszul分解を保つ（`biv-relative-projectivity`）。軌道を除いた二方向の独立性61→63、正規元のu=0での飽和、楕円鉛筆の交比N/DとN+M=Dも保持する。全パラメータの同型分離や既知族との同定は未完である。

**この二変数族では一様内部次数cutoffも最適に決定した。** 二次双対が146410型Frobeniusとなる候補locusはΩに等しい。Ω上で、右A-Koszul複体の内部次数7以下の完全性はAS正則性と同値で、7は最小である（`biv-optimal-cutoff`）。四孤立点はFrobenius性・二正規族・A≤6の標準Hilbert値を保ち、右複体も内部次数6以下では完全だが、次数7のH₂が非零となる。直接検証したのは右A-Koszul複体であり、双対bar複体や両側複体の独立な実計算とは区別する。この族のcutoffから全四次元候補や一般次元への一様上界は導いていない。

**一般認識定理の入力を削減した。** `snr-sequential-recognition` は、`enr-automatic-low-injections` の低単射自動性を逐次正規列へ拡張する。中心平方対を作る必要はなく、正則正規二列に対するReesの補題で深さ二を得る。`esc-quartic-only-graph` は非特異な鉛筆成分があれば四次minorだけで全グラフを認識する。各既存定理のより強い入力を用いた証明も有効な特例として保持する。

**全域認証は幾何的な層を有限個で覆う。** 九直線の外は `biv-full-smooth-locus`、七本の境界の交点以外は `biv-seven-nodal-lines` により認証した。後者は616個の階数被覆・1113個の実小行列式をQQ[s]上で検証する。残る九交点のうち五点は、四直線の環二点・二重二次曲線二点・頂点を共有する四直線一点であり、独立な切断代数定理 `flc-cycle-section-algebra`、`dec-ribbon-section-algebra`、`flc-concurrent-section-algebra` と、実際の全八同型グラフからAS性を得た（`biv-positive-intersections`）。四孤立点とu=28/25全域は自由corner商により指数増大する（`biv-isolated-negative`、`biv-negative-line`）。負の直線で一般に良い節点商が残っても、正規性は特殊化しない。四孤立点では有限Frobenius条件と正規性が残っても、実際のグラフが壊れる。全証明の正本は `papers/sections/klein-bivariate-recognition.tex` と `papers/sections/degenerate-elliptic-certificates.tex`、全入力を新しく再生成する入口は `code/verify_klein_bivariate_classification.py`。

**中心降下枝では、全中心上非有限性を証明した。** 特殊AS fiberの中心正則正規化と、認証済みの非零中心Poisson括弧から、同補完曲線の一般AS fiberは全中心上有限でないと分かった（`cfo-poisson-excludes-central-finiteness`）。素性や一般fiberのNoether性を追加していない。Q超越的な全複素fiberでも成立し、固定次数型の中心正則AS認証域は有限個の代数的点に限られる。一般の非PI性と全中心の表示は未決定である。この障害に対応する独立な幾何的認証は、次項の楕円商証明書で得た。

**同補完曲線の全AS locusは入力域そのものとなる。** A°(t)の定義域はT°=C\{5/3}であり、全てのfiberが四次元14641型AS正則となる。滑らかな楕円商の六つの幾何chartと五つの有限代数chartについて、除外積のgcdがともにΔ=(2t−1)(3t−5)(3t−4)(5t−2)(21t−25)(25t−14)であることを厳密計算し、D(Δ)を覆った。残る五点では二つの滑らかな二次曲線が二節点で交わる商を得る。任意の多重次数(2,2)の束列に対し、成分上の評価核の分裂型から全最小線型分解を構成し、二次性・左右Koszul性を証明した。独立な商の全Koszul性、正規性、A/Bの次数4までの次元、双対の次数5までのFrobenius性を二正規元認識へ渡すため、既知AS特殊点と途中商のKoszul性は不要である。正本は `esc-koszul-section-algebra`、`nec-koszul-section-algebra`、`enr-dimension-recognition`、`ker-full-as-locus`。全一般候補の被覆と新規性の確定は別に残る。

**任意次元で、中心正則列の次数型を固定した認識域を有限計算で決定できる。** 固定有限周期の二項係数型Frobenius候補族Xと次数組eを入力し、元の族上で局所延長する同次数の中心正則列を持つAS点を、正確な有効開集合として構成する。既知AS基点や導分条件は不要。有限交換子核の生成元、有限窓からのP自由性、有限生成KoszulホモロジーのAnn∩R、有限格子補間を用いて、実際の中心切断を持つ有限認証チャートを出力する。さらに交換子の階数層化により、fiberごとに同次数の中心正則列を持つ全AS点も有効可構成に決定する。一般算法全体の実装は未完。中心上有限なAS点は必ず中心正則Noether正規化を持つが、中心次数に一般の一様上界は存在しない。中心だけの有限型全被覆は期待せず、中心を使わない証明書との併用を課題とする。

**導分条件による一点認証は独立の入口として保持する。** 各中心元への正次数外導分の評価単射性は、その中心を全完備平坦変形へ持ち上げる有限十分条件である。保持するt=2の入力でDer₄=140、Inn₄=135、Z₄Euler=5をQQ認証し、全非零四次中心の評価単射性を証明した。これと既認証のAS・中心正則列から、全四次元候補上のAS開近傍を構成できる。開近傍を定義する全多項式の展開は未実行である。

**中心の同時持上げ障害と実際の適用限界を決定した。** 同次数中心WからHH¹への写像のうち評価が交代になる有限核K(W)を定義し、各段の実障害の消滅は指定した同時持上げの必要十分条件、K(W)=0は全完備平坦変形での十分条件とした。c=123/196ではK(V)は一次元で、生成Uのrank2・核K3と全評価階数5/6を決定した。S′=Sとした別の曲線ではQQ一次障害rank2が実現し、一般四次中心3・特殊5、相対像Kを認証した。特殊点と一般点はASである。全候補接77・軌道61・全中心持上げ接76となり、全候補上ではcは相対四次中心正則列の認証域に入らない。全候補のAS開性の否定ではなく、相対像とKの等号・高次の持上げは未決定である。

**相対中心算法の二変数局所模型を実行した。** 保持曲線と同補完曲線を節点R=Q[s,t]_(s,t)/(st)で貼ると、相対四次中心はR³⊕(s)²となり、相対認証域D(s)とfiberwise認証域V(t)が正確に得られる。中心生成部分環はQ[x,y,α,β,γ]/(γ²−αβ)で、Kからの中心正則列の最大長は2。実形式変形は全中心に非零Poisson構造を与え、KはCasimirになる。同補完曲線の全AS locusは上記の定理で決定したが、全中心の表示は未決定である。

**研究間の分担と先行研究。** nc-p3にはt=2の候補接76・軌道61・商15、全方向の四次中心の延長、AS開近傍が既にある。局所成分の再研究を主目標にせず、保持入力からの独立な有限証明書と任意次元の有効認識を担当する。外導分による中心持上げ障害はEtingof–SchedlerとRainsの先行原理であり、Euler十分条件はnc-p3の既知補題である。一次資料の仮定と本稿の接続をLITERATUREに分けて記し、新規性は未確定とする。nc-p3の全成分定理の全依存・全計算の独立再監査は未実施である。

具体面では、中心有限の非PBW Clifford例、非中心有限の楕円Sklyanin例、最小周期4のindexed例とその一変数族で、独立な認証を得た。前二者の商は全分解を表す有限行列を実際に計算した。周期4の明示族A(t)では、入力域T=C\{5/3,142/159}の全点で双対が14641型の二次Frobenius代数となり、異なる二点は任意のindex shiftを許しても同型にならない。t=2を含む非空開集合ではASかつ最小周期4である。入力族はnc-p3に由来し、例そのものの新規性は主張しない。

**この一変数族のAS locusと最小認識幅を決定した。** Σ={1/2,14/25,4/3,25/21,36107/31164}とすると、A(t)がAS正則であるための必要十分条件はt∉Σ、すなわちδ(t)=(2t−1)(25t−14)(3t−4)(21t−25)(31164t−36107)≠0である。全ての正のfiberに四つの四次中心元を選べ、各始点の行がその多項式環上自由階数256となる。双対の有限bar条件はU₇=U₈=…=T\Σで安定し、U₆に非AS点が残るので最小の一様内部次数cutoffは7である。全パラメータの同型分離と合わせ、T\Σはこの族内のindexed同型類・任意shiftを許す同値類を重複なく表す。一般次元・全四次元候補への被覆は別に残る。

**増大と評価階数も全域で分類できる。** B(t)のGK次元はΣの外で4、Σ上で∞である。QQ(t)上の五中心のrank5二次関係と、一cornerの恒等式から得る平方零性による証明も独立に保持した。さらに全評価行列のrankが全射影点で3以上であることもAS性と同値となる。この曲線ではAS、中心上有限、有限GK次元、左右Noetherの各locusが一致する。これらを一般の代数への含意とはしない。

この族の境界では、四つの有理点が正しい14641型Frobenius双対を保ちながら内部次数7で初めて非Koszulとなる。双対はU₆\U₇に属し、次数7の局所torsionは六つの単純因子である。t=1/2では六サイクルの右作用から次数8までの対角外Torと中心正則列長2への障害を決定した。一方、分母の七つの複素根はAS正則で、t=123/196はASのまま最小周期2となる。これらの正認証には独立に既知の一般AS点を用いる。

評価行列のrank≤2 locusも全入力開域でちょうどΣとなる。第五点t*=36107/31164はU₃\U₄に属し、全始点でA₄が36次元、局所成分はD³⁵⊕D/(t−t*)となる。A≤5の平坦性が破れる点もt*だけである。五点全てで四生成元自由代数のcornerを持つ明示商を構成したので、指数増大・中心上非有限性・左右Noether性の否定・任意の正次数中心商の指数増大が全次数で従う。各foldの有限次元右加群圏には二生成元自由代数の加群圏が完全充満忠実に埋め込まれる。この加群圏の複雑性からAS代数自体の決定不能性は結論しない。

## 主要到達点・確実性・証明先

同補完曲線をh↦f∈Rで引き戻した相対四次中心はR³⊕Ann_R(f)²、相対認証域はD(Ann_R(f))、fiberwise域はV(f)となる（`cbc-base-change`）。滑らかな基礎での交叉・尖点に沿う中心跳躍もこの式で扱えるが、独立な多変数moduli chartの計算とは区別する。h=u^rで最初の中心障害を変形次数rへ遅らせられ、全再パラメータ化に共通するjet上限はない。一方、固定行列の正確な核とjet解の剰余像を比較すれば、Artin–Reesによる有限jet認識が停止する（`cbc-delayed-obstruction`、`cbc-finite-jet-detection`）。全AS分類の内部次数認識とは区別する。

全入力域の全次数自由性と任意可換R₀代数への基底変更後のKoszul完全性も `ker-universal-flatness` に証明した。分裂は係数環上の各内部次数についてであり、代数加群としての分裂や中心の基底変更可換性とは区別する。

詳細な定理一覧は [README](../README.md)、証明は [主原稿](../papers/as-decidability.tex)、確認範囲は [VALIDATION](VALIDATION.md) を正本とする。

| 内容 | 現在の状態・参照 |
| --- | --- |
| 全一定差分ribbonへの通常graded持上げ認識 | `rnc-all-stationary-lifts-recognition`。全dで双対の次数0〜4の14641と全最高次数対合 iff AS4。E₅=0・有限性・正規切断は帰結。任意indexedへの拡張は未完 |
| 中心二次像と全中心直線 | `rfc-center-rank-bound`、`rnc-center-rank-bound`、`rcc-central-line-recognition`、`rnc-central-line-recognition`。全一定dで階数2を排除し正則正規切断を回復。非零差分の純P₂型と混合型を尽くす |
| h切断と全差分の局所閉性 | `rcc-complete-h-cut`、`rcc-hilbert-strata`は全一定dでdu=0,τ=0を認識。`rnc-locally-closed-as-locus`はA¹×Gr(2,8)上の全AS locusを有限rankと開条件で記述 |
| 二重二次曲線の全束列と双対PBW | `rdp-split-ribbon`、`rdp-section-presentation`、`rdp-dual-pbw`。既知ribbon幾何から任意のλ列の八関係を構成し、独立な隣接係数でも12重なりが解消。非定常なY²の交換子は`rdp-moving-casimir` |
| 標準ribbon持上げの三次認識 | `rdp-canonical-lift`。隣接係数一致時20、不一致時16。AS4 iff 差分一定。一定非零模型は既知の斉次化U(sl₂)。全六関係持上げを尽くす主張ではない |
| 定常ribbon双対の全中心と正規冪零障害 | `rdo-prime-normal-obstruction`、`rdo-exact-center`。全中心C[Y²,W²]上自由階数16の素環。普通の正規冪零元なし。差分零のindexed一次族・平方零二矢の積の排除、右零化子が両側でない例も保持。切断後は別問題 |
| 逐次正規列による四次元認識 | `snr-sequential-recognition`、`snr-jordan-example`。幅1正規性から低単射と自己同型を回復し、二次商の独立Koszul認証からAS性へ。共通対合・ambientでの第二正規性は不要 |
| 任意次元の逐次二次正規認識 | `snr-general-as-recognition`。有限二項係数型Frobenius双対・幅1逐次正規性・独立Koszul最終商から全AS性と全段Koszul性。双対の次数0〜4だけの場合の全正則性・左右深さは `snr-general-regularity-depth` |
| 四重直線商の全候補の有限認識 | `fdf-frobenius-binary-rank`、`ffp-finite-frobenius-as`、`ffp-effective-finite-test`。正規性なしで有限Frobenius iff PBW・KoszulなAS4。固定有限周期なら双対幅5と最高次数対合で決定 |
| 全持上げ存在域・一周期性・積の非消滅 | `ffp-complete-lift-locus`、`fli-all-fourfold-lifts-one-period`、`ffp-composable-domain`。δ一定 iff 存在。全て最小indexed周期1で非零経路の積も非零。指定二次核の正規性とは別 |
| 全持上げの逐次Ore表示と三次認識 | `fcf-all-iterated-ore`、`fcf-cubic-as-recognition`、`fcf-locally-closed-as-locus`。全表示を尽くし、純関係一本・非退化・A₃=20 iff AS。固定周期では局所閉。nc-p3の並行結果も固定出典で明記 |
| 非対称非可換型の全同型 | `fns-noncommutative-collapse`、`fns-six-parameter-chart`、`fns-quantum-indexed-isomorphisms`。δ=0、六母数表示、量子q↔q⁻¹とJordan。根の位数を一般位置に制限しない |
| 対称型の全indexed・graded同型 | `fsc-indexed-classes`、`fsc-graded-classes`。Cのindexed類はA¹⊔四点、一周期Bのgraded類はA¹⊔六点。二次正規対からUを回復。従来A(d,η)のP¹⊔{*}を包含 |
| 可換型の導分階数と同型 | `fcf-commuting-rank`、`fcf-rank-zero-isomorphism`、`fcf-rank-two-isomorphism`。五小行列式、階数0三類、階数2κ² |
| 一導分型の全indexed同型 | `fri-indexed-graded-rigidity`、`fri-effective-isomorphism-test`。全indexed写像が位置別スカラー×graded同型。18等式と可逆性による有限判定。`fcr1-unmarked-indexed`は曲率を含む全標準形 |
| 四重直線への全持上げの同型分類 | `flclass-complete-indexed-classification`、`flclass-effective-classification`。正規対作用比で四群を分離し、Jordan・中心平方曲率の重複を除く。母数集合としての全分類で、一般AS4の被覆ではない |
| 速いminor条件を通過する非Koszul例 | `ugo-exact-fast-graph`、`ugo-first-obstruction`。三成分巡回、19/20条件、最初の右KoszulホモロジーH₃,₅=kと純代数の非境界cycle |
| 非被約を含む一様切断定理 | `uec-koszul-section-algebra`、`uec-ci-section-algebra`。共通数値類の任意列をHRLST09の半安定性保存から認証。全CIを含むが異なる成分次数の列は未被覆 |
| 成分次数の有限判定と明示模型 | `rec-balance-square-test`、`qll-koszul-section-algebra`、`gic-unbalanced-exact-graph`。被約台上の平方による判定、四重直線の全PBW、次数不保存の非Koszul反例 |
| 有限incidenceと正確なグラフ認識 | `gic-effective-incidence`、`gic-effective-coverage`、`gic-exact-graph`。証明書の存在を有効可構成に決定。全AS被覆と一般消去の全実装は未完 |
| 整な特異曲線・長さ2交叉の切断代数 | `iec-koszul-section-algebra`、`nec-koszul-section-algebra`。既約節点・尖点・接触二conicを含む任意束列の全線型分解。BK06の既知分類との依存を明示し、新規性未確定 |
| 二変数族の完全なAS判定と最適cutoff | `biv-complete-as-locus`、`biv-nonprincipal-open`、`biv-optimal-cutoff`。AS locusはTから一本の直線と四孤立点を除いたU=D(HΦ)∪D(HΨ)、有限GK locusも同じ。Ω上の右A-Koszul認識の最小内部次数は7。全同型分離は未完 |
| 七本の境界と五つの正の特異交点 | `biv-seven-nodal-lines`、`biv-positive-intersections`、`flc-cycle-section-algebra`、`flc-concurrent-section-algebra`、`dec-ribbon-section-algebra`。二conic、四直線の環、共通頂点の四直線、二重二次曲線の独立切断認証を使い全層を被覆。一般の次数保存CI商は一様定理で認証するが、全ambient候補被覆は未証明 |
| 認識入力の削減 | `enr-automatic-low-injections`、`esc-quartic-only-graph`。低次数単射性の追加仮定と、非特異鉛筆成分がある場合の三次minor検査を除去 |
| 切断代数・二正規元認識・同補完曲線の全AS locus | `esc-koszul-section-algebra`、`nec-koszul-section-algebra`、`enr-dimension-recognition`、`ker-full-as-locus`。滑らかな楕円型と二成分節点型で全分解を証明し、六幾何・五代数chartと五節点を厳密認証。全t≠5/3がAS |
| 固定中心次数型の最大開認証域と有限層化 | `rco-effective-maximal-open`、`rco-fibre-constructible`。相対延長可能なAS点は有効開、fiberごとの同次数の中心正則AS点は有効可構成。有限固定中心証明書を出力する算法の証明。一般算法全体は未実装 |
| 同時持上げと二枝の中心障害 | `ecr-simultaneous-obstruction`、`ecr-simultaneous-lifting`、`kcd-center-jump`、`kcd-full-candidate-obstruction`。交代評価核による各段認識、中心3→5の実AS局所変形、全候補相対四中心認証の失敗 |
| 節点族の明示認証域と中心Poisson | `kcd-nodal-recognition`、`kcd-center-poisson`。M₄=R³⊕(s)²、O_rel=D(s)、C=V(t)。全中心に非零Poisson括弧、KはCasimir、全Poisson中心は未決定 |
| 保持基点のEuler条件 | `kpf-euler-at-two`。A≤6のQQ計算でDer₄=140、Inn₄=135、中心Euler倍5。rank5二次関係から全非零中心の評価単射。`kpf-unrestricted-as-open` は独立一点証明書からQ4上のAS開近傍を得る |
| 導分評価による一般次元AS開認識 | 中心正則列を持つ既知AS点で、Der^S_m/Inn^S_mからZ_(2m)への各中心元の評価が単射なら、中心の持上げと有効なAS開近傍を構成。Euler条件は特別な十分条件。非被約基礎も扱い、全対象被覆は主張しない。第20節 `euler-central-recognition.tex` |
| 導分条件の限界と独立接検算 | q=−1量子平面でDer₂=5、Inn₂+Z₂Euler=3、二次中心の一次持上げ核0をQQで検査。t=2の接76・軌道61・商15、Klein商rank4もQQ検査。接次元と局所成分構造はnc-p3の既存結果 |
| 有限候補と軌道分類 | BP94のFrobenius双対・d周期性・量子行列式から有限テンソルへ帰着。二次性は幅d+1、Koszul性は別の全次数条件。d≤3の有限分類は既知理論の帰結。原稿第2–4節 |
| 一般の停止問題 | 固定族でKoszul locusの可構成性・開性・一様有限cutoffが同値。可算可構成証明書が全Koszul点を覆えば有限個で覆い、有効列挙ならcutoffを探索可能。全対象被覆は未証明。第3節 |
| filtration証明書と限界 | 有限リスト・可構成無限族を認証。非捩れ楕円双対は前者を持たず、d≥5の一般二次CIはどちらも持たない。後者の障害は既知結果の適用。第6–8節 |
| 正規切断・K₂商 | 商のTor次数から正則性を有限認識。Frobenius双対とK₂商を入力すればm偶数または2m>dで持上げ、m=dはA幅2d・双対幅d+1で認証。奇数2m≤dには双対イデアル不存在という追加十分条件。全商の独立認証と全被覆は未証明。第9–13節 |
| 任意次元の商分解 | 独立認証済みKoszul分解と正則正規次数m≥3の元から、次数2+⌊(d+1)/2⌋(m−2)以下の有限線型代数で全分解・twisted tail・K₂性を構成。有限周期indexed版も証明。これは未知AS入力の認識幅ではない。第15節 |
| 中心上の直接法 | 有限中心商からNoetherな可換加群閉包で模型を構成し、有限周期indexedの全Koszul完全性を直接判定。中心次数と商消滅幅を固定した候補とAS部分は有効可構成で、閉包段数やGröbner型の事前固定は不要。`icc-central-quotient-model`、`icc-indexed-recognition`、`icc-constructible-coverage` |
| 中心自由性・良い還元 | 商の最高次数s、関係次数r、中心次数e_jならmax{s+r,max e_j}までで全自由性を認証。4DではA≤14・中心四次商≤13・双対≤5からAS性。有限双対の整係数自由性とbar rankで標数零へ持上げ。`mic-bounded-central-freeness`、`mic-quartic-certificate`、`mic-good-reduction-lift` |
| 三種の具体的入力 | Clifford中心階数16と16×16曲率式、S(1,2,3)の非捩れ性・非中心有限性と8×8曲率式を証明・厳密計算。周期4入力は四中心四次式上の各始点の自由階数256と最小周期4を独立認証。`clifford-computed-certificate`、`ecc-computed-certificate`、`ike-certified-period-four` |
| 周期4の非定数な開族 | 有限barと中心商の次元上界による開認証、20点配置の非同値性の開性、明示A1切片のQ(t)中心・双対・接方向を証明・厳密計算。t=2を含む有効構成可能な開集合でASかつ最小周期4。最小周期4を保証する例外多項式全体の展開は未実行で、全AS locusの判定式とは区別する。第20節 `kpf-open-family` |
| 全入力域の候補性と同型分離 | Eの146410型とFrobenius対合をQQ[t]上の有限表示から全域で認証。全a,b∈Tで、∃r:A(a)≅A(b)(r) iff a=b。C(J₂,J₃)=C(t)、三trace比のresultantと第二chartで全点を分離し、全点で接方向も非自明。`kfl-global-dual`、`kti-all-parameters-distinct` |
| 明示曲線のAS locus・最小cutoff・族内分類 | AS iff δ(t)≠0。全T\Σに四中心・商消滅幅13の認証を構成し、各行は多項式環上自由階数256。U₇以後はAS locusと一致し、最小内部cutoffは7。全パラメータの分離と合わせ族内のindexed・shift同型類を完全に記述。`kas-exact-as-locus`、`kas-optimal-cutoff`、`kas-family-classification` |
| 中心有限性と評価階数による判定 | 中心有限locusもT\Σで、五点では任意の正次数中心商も指数増大。AS iff全評価行列が全射影点でrank≥3。この族に限り中心有限・有限GK・左右Noetherも同値。`kfc-center-finite-locus`、`kas-evaluation-criterion` |
| 中心二次関係と増大の全域決定 | 一cornerでの中心二次恒等式から平方零性を導く。一般中心部分環はrank5二次超曲面。47因子chartと有限残余の算術認証によりGKdim=4は全T\Σ、Σでは∞。四歩cornerは一般に可換Artin–Gorenstein (1,30,1)。`kcg-global-growth`、`kcg-generic-quadric`、`kcg-generic-corners` |
| 境界の正認証 | 既知一般AS点の全次数下界とC≤13・E≤5による認証、中心格子のPID飽和、有限体一点から数体の全共役根への認証を証明。二次・四次分母因子と709/588の計七点でAS性を計算認証。第21節 `ccs-boundary-certificate`、`ccs-arithmetic-boundary`、`kbc-algebraic-as` |
| 真の非Koszul点と認識幅の最適性 | t=1/2,14/25,4/3,25/21は14641 FrobeniusだがA₇の一始点が126。四点とも双対がU₆\U₇でTor₆,₇が6次元。この曲線の最小cutoff7を証明し、全四周期indexed候補の共通cutoffが存在する場合の下限7も与える。`kbc-first-koszul-obstruction`、`kas-optimal-cutoff` |
| 局所torsionとbarの一次障害 | 四点でA₇=D¹²⁰⊕(D/(u))⁶。t=1/2の相対barはD¹²⁰[7]⊕[D→ᵘD]⁶で、一次Bocksteinのrank6。Fitting理想(u⁶)・自然なExt¹ torsion双対を区別。`klo-first-order-fibers`、`klo-concrete-bar` |
| 最小分解と中心正則性の障害 | 六つの明示サイクルの次数8への右作用24→17が全射。Tor₃,₈=(2,0,0,2)、Tor₄,₈=(0,7,7,0)。H₃(K)_8=(0,7,0,0)とFrobenius双対により全正次数の中心正則列長2不存在。`klo-initial-betti`、`kod-no-central-depth-two` |
| 低階数評価の全消去と自由corner | rank6のflattening・転置対の関係・偶位置交換対称性の下で、評価rank r≤3から自由生成元数≥(4−r)²のcorner商を構成。族のrank≤2 locusは厳密に五点、全fiberの被約点も決定。五点の明示商はちょうど四生成元自由cornerを持つ。`kro-rank-free-corner`、`kro-rank-locus`、`kod-free-corner` |
| 第五点の早い障害 | t*=36107/31164でE∈U₃\U₄、全始点のTor₃,₄が1次元、A₄=D³⁵⊕D/(u)。相対barはD³⁵[4]⊕[D→ᵘD]、Ext¹の内部次数2が10次元。`kst-first-obstruction`、`kst-simple-torsion`、`kst-depth-and-distinction` |
| 五点の区別と加群圏 | 四つの遅い点のGL₄⁴有理不変量Jが相異なり、第五点はA₄次元で区別。任意shiftでも非同型。各foldにmod_fd C〈X,Y〉が完全充満忠実に埋め込まれ、次元ベクトル(n,2n,4n,4n)。`kbi-four-distinct`、`kbi-five-distinct`、`kbi-wild-embedding` |
| AS族内の最小周期低下 | t=123/196は独立中心認証によりAS、明示同型とF₉₉₄₁の20点配置により最小周期2。最小周期4を保証する任意のΔは196t−123を因子に持つ。`kbc-rational-as`、`kpb-minimal-period-two` |

二次正規族はgcd(d,2)周期を強制するため、最小周期4の例を覆わない。純粋な量子交換係数だけを周期的に変えても、三次元数が正しければ対角基底変更で一周期化する（`iqg-cubic-gauge`）。また固定楕円族の中心上有限な点は非可構成で、中心模型の型を有限リストへ制限できない（`ecc-central-nonconstructible`）。いずれも一般のAS locusの非可構成性や決定不能性の証明ではない。

これらには本文内の証明とAIの独立読解があるが、形式証明、人間による全体確認、新規性確定とは区別する。既存as4の有限係数被覆、nc-p3の有限bar証明書・周期4入力、非可換del Pezzoの有限ambient認識との重複と依存は [LITERATURE](LITERATURE.md) に記す。本稿は他repoの未監査の全分類を前提にしない。

## 未解決の核心と優先課題

**核心：** 量子行列式の全候補上で、Koszul性を有限認識する計算可能な一様cutoff、または完全な有効証明書族があるか。候補空間の有限型性・Noether性・Frobenius性だけでは、減少する開集合列の停止は従わない。

1. **indexed・非定常なribbon持上げへ広げる。** 四重直線の全indexed同型分類と、全一定差分ribbonへの通常graded持上げの四次認識は解決した。次は位置依存の二切断Fᵢで中心直線を回復できるかを調べる。通常のNakayama自己同型を流用せず、添字を四つ移すFrobenius同型と、Wᵢhᵢ₊₁−hᵢWᵢ₊₂=(dᵢ₊₁−dᵢ)Ωᵢを保持する。まず周期2・4のPBW双対で次数2の中心に代わる輸送空間と四次対合のtrace方程式を構成し、中心像階数の排除に必要な条件を抽出する。全一定dの認識が非定常列の存在域を決めるわけではない。新たに得た混合正例のgraded/indexed同型、指定商のfiber、既知AS4族との照合は、この拡張の手掛かりとなる範囲で進める。再開先は`ribbon-nonzero-center.tex:rnc-nakayama-lift`、`ribbon-nonzero-cut.tex:rnc-central-line-recognition`とNOTESの「二重二次曲線の双対と切断後の構造」である。

2. **完成した四重直線分類の文献照合と幾何的意味を詰める。** CLOR14の導分単独の既知分類、ZZ09のdouble extension、LV26の点スキーム定理と、本稿の曲率軌道・indexed剛性・正規対作用比との関係を精査する。指定商を忘れた同型類集合は解決済みだが、指定δごとの商、商の選択のfiber、退化・閉包関係、moduli stackは別の問題である。一般AS4を覆うために必要な追加証明書が見える範囲を優先し、既知分類の再計算を主目標にしない。

3. **最小周期4を覆う高次切断の研究を継続する。** 四重直線への全AS持上げは一周期であり、この有限認識を広げるだけでは最小周期4部分へ届かない。二次正規族にも周期2の制約がある。既認証の周期4入力で四次切断後のK₂証明書と有限高次ホモトピーを具体化し、商を独立に認証する条件を抽出する。一般AS4の有限被覆、一般次元の一様cutoff、全同型分離は未解決のままである。

族の全周期低下locusと入力極の別チャートでの延長は副課題とする。周期4なので最小周期の候補は1,2,4であり、既存の20点配置と全GL₄⁴同値の有限方程式を使えるが、S=S′だけで周期2 locusを決定しない。周期4の商の高次ホモトピーはd=m=4で次数6までの線型代数に帰着済みだが、全行列は未計算である。必要に応じて検証例として作るが、大型行列の生成自体を研究の主目標にしない。失敗した方法・具体入力・再開方法は [NOTES](NOTES.md) の該当項に集約する。

## 現行資料と再現

二重二次曲線の現行証明は`papers/sections/ribbon-dual-presentation.tex`、`ribbon-dual-obstruction.tex`、`ribbon-central-cut.tex`、`ribbon-frobenius-center.tex`、`ribbon-nonzero-center.tex`、`ribbon-nonzero-cut.tex`の六節。全一定差分の通常graded認識は`python3 code/recognize_commutative_ribbon_lift.py --difference 1 --cut 0,0,0,-1,0,0,0,1 --cut 0,1,0,1/2,0,1,0,0`で実行でき、この混合例はASとなる。基底は`XY,XZ,XW,h,YZ,YW,ZW,s`。`--difference`の既定値は0で、従来の可換商への入力も保持する。独立な二つの有理8係数列と有理差分を入力し、任意indexed・記号係数は扱わない。有限恒等式は`python3 code/verify_ribbon_nonzero_center.py`、`python3 code/verify_ribbon_nonzero_cut.py`で再現する。d=0とh切断、表示・切断前の障害は既存のribbon検算四本で再現できる。PBW語還元器を共有する厳密計算と、独立な証明読解・形式証明を区別する。

正本は本repo/main。主原稿は `papers/as-decidability.tex`、研究ノートは `research/NOTES.md`。日本語LuaLaTeXの研究草稿であり、公表価値・全目標・新規性の確定を意味しない。`python3 -m pip install -r requirements.txt`、`make verify`、`latexmk` で再生成する。有理7係数の一導分表示の分類CLIは `python3 code/classify_fourfold_one_derivation.py a b c d r s t`（複素数体上の同型、整数/分数のみ）。一導分の剛性と曲率を含む標準形の有限係数検算は `python3 code/verify_fourfold_rank_one_isomorphisms.py`、`python3 code/verify_fourfold_rank_one_normal_forms.py`。全Ore表示と他の分類の有限係数検算は `python3 code/verify_fourfold_nonsymmetric_forms.py`、`python3 code/verify_fourfold_symmetric_classification.py`、`python3 code/verify_fourfold_commutative_forms.py`。既存の四重直線の全候補の有限認識・全一周期化・明示族の同型式は `python3 code/verify_fourfold_dual_frobenius.py`、`python3 code/verify_fourfold_frobenius_pbw.py`、`python3 code/verify_fourfold_lift_isomorphisms.py` で検算する。二変数の剛性と正規射影の別証明は `python3 code/verify_fourfold_binary_rigidity.py` と `python3 code/verify_fourfold_dual_normal_obstruction.py` に保持する。逐次正規列、横断持上げ、三成分反例は `python3 code/verify_sequential_normal_recognition.py`、`python3 code/verify_fourfold_normal_lifts.py`、`python3 code/verify_unbalanced_cycle_obstructions.py` で再生成する。共通数値類の有限模型は `python3 code/verify_balanced_curve_certificates.py --certificate-json build/balanced-curve-certificate.json` で、普遍重なり・非被約グラフ・次数不保存の非Koszul反例を再検証する。既約特異型の幾何的入力は `python3 code/verify_geometric_incidence.py --certificate-json build/geometric-incidence-certificate.json` で、既約節点・尖点・接触二conicと各対合twistを再検証する。一般の存在消去算法の実装とは区別する。二変数族の全認証は `python3 code/verify_klein_bivariate_classification.py --certificate-json build/klein-bivariate-classification.json` から、滑らか域・七直線・九交点・四孤立障害・負の直線をキャッシュなしで再構成する。計算はSymPy・NumPy・python-flintを使い、浮動小数点rank判定は使わない。全中心の追跡入力 `code/data/klein-central-quartics.json` は検証時に中央性を再確認する。PDFとSyncTeXはbuild/に生成し追跡しない。GitHub接続はmain更新に必要で、公開範囲を変更しない。

as4は通常graded四次元、nc-p3はindexed四次元、非可換del Pezzo研究は幾何的復元を担う。本repoは任意次元の認識・効果性の一般原理と証明書を正本とし、分類本体を重複管理しない。

## 研究間の成果還元（研究固有の運用）

本研究をAS正則代数・非可換代数幾何の共通理論基盤として運用する。一般定理・有限証明書・反例は本repoを正本とし、具体的な適用先（nc-p3、as4、非可換Fano・del Pezzo、重み付き射影空間、Ginzburg正則性等）はresearch-hubから選ぶ。新成果が他研究に有用な場合は、適用条件・既存結果との比較・実際に減る証明義務を確認し、対象repoのmainへ限定的な成果還元を行う。逆に対象研究の認識障害を共有可能な範囲で取り込む。主担当の自律性・実行状態・並行変更を維持し、外部成果を待つことを求めない。具体的な手順、共有範囲、検証・保存・hub更新は [AGENTS.md](../AGENTS.md) の「他研究への成果還元」に従う。現在の一般有限認識と全対象被覆の未解決性は変えない。

**具体的な成果還元。** nc-p3の数学版1932と主担当の現行作業を保持し、独立認識ノートv11・閲覧module v12へ、全一定差分の二重二次曲線S_dへの通常graded持上げの四次認識を統合した。ribbon認識の固定出典は本repo d3d434d000817c10f2a38c238a42b8c5c8517f64、対象main e54301bc2e9a5ed5049f5cb33cb2050f7b16cb9d への保存と遠隔二文書の全文一致を確認した。非零差分の中心像階数制限、s−κh上の純粋・混合二族、全定常dのh切断、有効局所閉性、差分を入力する厳密CLIを伝えた。四重直線の全indexed分類、ribbonの任意束列双対・普遍双対の障害、一般d認識・全CI切断・既認証純平方への適用も保持する。対象内部の三次認識・非対称分類・ribbon鉛筆構成と追加成果を区別し、双対化の向きも明記した。任意indexed・非定常持上げ、全同型分類と既知AS4族との全照合、一般AS4被覆は未完である。対象のSTATE・課題キュー・本文・計算は変更せず、内部本文への組込証明と成分所属・交叉は対象側の課題とする。固定参照と確認範囲はNOTESの「nc-p3への成果還元」を正本とする。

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

