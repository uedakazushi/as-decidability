# 原稿と組版

2026-12-15 / v0.128

主原稿は [as-decidability.tex](as-decidability.tex)。日本語LuaLaTeXの研究草稿で、**任意の大域次元dについて、二項係数型AS正則Z代数を有限認識し、有効分類すること**を主目標とする。一般次元の全対象認識と、有効可構成な正証明書の全対象被覆は未解決である。主稿の導入は、一般の有限化、任意次元で使える証明書とその適用範囲、低次元の検証例・障害・応用の順に読む構成とした。既存の定理・証明・再現資産は保持する。

## Noether 性、整域性と中心

[fo-domains.tex](fo-domains.tex) は第三稿。`latexmk papers/fo-domains.tex` で組版する。全点正則性と旗の分割は第一稿の固定版 FOReg を引用する。第二稿への依存はない。主定理 fodom-main に対して、fogn-all で全点の両側 Noether 性・整域性、fogn-critical で旗の臨界性、fogn-free で周期積の完全線型系と自由性を示す。fogn-pi、fogn-center は全捩れ点の PI 次数と中心の Hilbert 級数を決める。第三稿と主稿は証明を共有する。主稿ではさらに第二稿の復元定理と合わせ、mft-pi で同じ indexed 同型類の上での値の分布を求める。対称積のグラフによる直接の別証明も残した。

## 楕円族の既約成分と復元

[fo-components.tex](fo-components.tex) は独立した第二稿。repo ルートで `latexmk papers/fo-components.tex` を実行する。正則性とテータ関数の先頭の一の除去に第一稿の固定版を引用し、接錐、節点計算、Poisson コホモロジー、成分定理、一般点の復元は主稿と本文を共有する。第二稿の主定理は focm-main。主稿だけの [mft-global、mft-degree](sections/fo-main-components.tex) が正則な境界の認識と固定曲線での次数計算へ接続する。

## 全パラメータの楕円代数

[fo-regularity.tex](fo-regularity.tex) は別の根を持つ独立稿。ルートで `latexmk papers/fo-regularity.tex` を実行する。本文の入力はこの一ファイル、文献は共通の [references.bib](references.bib)。主稿の既存証明は保持し、独立稿ではテータ恒等式と Yang–Baxter 方程式、動く旗の三次判定、完全対合、双加群の自己双対までを順に証明する。CKS の正則性定理を仮定しない。中心定理は fo-main。PBW は各次数の次元が多項式環と同じという意味。Noether 性と整域性は仮定にも結論にも含めない。主稿とは別々に参照を検査する。

## 一般次元の論理と読書順

| 読む内容 | 証明先・主要ラベル | 現在残る義務 |
| --- | --- | --- |
| 有限候補とindexed同型 | [有限テンソル模型](sections/finite-model.tex)：`prop:quadratic-finite-test`、`thm:tensor-orbit-classification` | 候補の有限表示からKoszul性は従わない |
| 可構成性・有限cutoff・有効分類の接続 | [有限認識](sections/finite-detection.tex)：`thm:fd-scheme`、`cor:fd-effective`、`prop:fd-certificates`、`thm:fd-orbits` | 各dの存在、一様算法、個別入力の判定を区別する。証明書の全対象被覆は未証明 |
| 重み零環への次元降下 | [一段低い大域次元への帰着](sections/weight-zero-reduction.tex)：wzr-main、wzr-reconstruct、wzr-first | 幅四の検査後、$(1,m,1)$ の認識と重み零環のAS正則性が同値。幅二の生成元や三次関係のため、通常の二項係数型への再帰は別問題 |
| 平方根による再帰 | [二項係数型と二頂点版](sections/weight-square-root.tex) の wsr-main、wsr-unfold、wsr-two、wsr-obstruction | 平方根を一行列で判定し、あれば $Q_{d-1}$ へ移送。なければ各位置二頂点の認識を要する。奇置換が全 $d\ge5$ でこの方法の一頂点化を妨げる |
| 端加群と商なしの中央降下 | [重みで分離される相対Tor](sections/weight-end-descent.tex)：wed-tor、wed-descent、wed-indexed、wed-band、wed-noether | $(1,m,1)$ で双対の端の一次の元の片側正則性と同値。全Tor欠損幅は高々一、双側indexed Noether条件下で降下。無条件の正則性と有限認証は残る |
| 端の自己準同型環の障害 | [一次生成を妨げる中央補正](sections/weight-endomorphism-obstruction.tex)：weo-end、weo-obstruction | 中央補正が非零なら自己準同型環は非Koszul。この環を経由する降下は使わない |
| 既存非Koszul因子の除外 | [切断階数と周期](sections/weight-factor-obstructions.tex)：wfo-multiplication-cut、wfo-klein-excluded、wfo-period | 既存四例は全総幅で因子にならない。階数・周期の両方に適合する別候補が必要 |
| 初回相殺の正確な計算 | [対角核と流入](sections/weight-transgression.tex) | 商なしで流入総階数を二次核から計算。初回次数の上界と実相殺例の存在は未解決 |
| 二方向の補正の共存 | [双方向補正族](sections/weight-feedback.tex) | 全次元でKoszul・Frobenius・全切断階数。中央もKoszulであり、実相殺の例ではない |
| 四以下の因子と商ファイバーの認識 | [小さい因子](sections/small-block-recognition.tex)：sbr-input、sbr-block、sbr-open、sbr-saturation | nc-p3固定版の全四窓認識を入力。数値 $N_4$ は未算出。積を持たない閉軌道は残る |
| 非分裂な純色商と初回障害 | [商への有限検査の移送](sections/weight-quotient-recognition.tex)：wqr-quotient、wqr-first、wqr-finite、wqr-four | 共通重み・外積指標・先頭切断階数が必要。商がない場合の混合対角から欠損幅一への流入が残る |
| 商と分裂の差、端の除去の限界 | [非分裂PBW族](sections/weight-quotient-examples.tex)：wqe-family、wqe-torus、[商条件の反例](sections/weight-quotient-obstruction.tex)：wqo-family | 両例は既存の認証域内。全有限認識への反例ではない |
| 四文字共鳴を持つ量子点の近傍 | [有効開部分と有理数上の族](sections/four-block-neighborhoods.tex)：q4n-open、q4n-prime、q4n-period-one | 四次元入力に依存。全量子点や全候補の被覆は未証明 |
| 認証族への退化と全候補の軌道の有限記述 | [軌道閉包の核](sections/orbit-closure-certificates.tex)：oc-uniform、oc-as-parameters、oc-certificate | 明示的次数 $D_d$ はbar打切りではない。認証族の全対象被覆は未証明 |
| 有限安定化群と全通常gradedファイバー | [巡回交叉数](sections/finite-orbit-bounds.tex)：fob-forest、fob-order、fob-one-slot、fob-graded | 有限射影安定化群を仮定。全族の同型入射の固有性は含まない |
| 成分の閉包・連結分割と交叉 | [成分認識](sections/component-recognition.tex) の `cr-irreducible`、`cr-connected`、`cr-effective`、`cr-specialization` | 有限段階での安定化は無条件。正例探索の一様停止は未完 |
| 量子点の一辺と階数別の延長数 | [一辺の捩り](sections/quantum-edge.tex) の qe-twist、qe-single、qe-rank、[階数別上界](sections/rank-multiplicity.tex) の qe-count | 一辺での一意性の一般化、階数の低い部分での上界が残る |
| 一辺からの有限復元・成分数の上界 | [三次条件](sections/short-window.tex) の sw-window、sw-finite、sw-stabilizer、sw-count、sw-profile | 内部次数 d までの検査後に有限候補。最後のKoszul判定は別問題 |
| 二辺からの変形・商・連結分割 | [滑らかな射影](sections/pair-smooth.tex) の sw-pair、[代数空間](sections/pair-atlas.tex) の sw-atlas、[正規化](sections/pair-normalization.tex) の sw-branches、sw-generic-count | 二辺からの延長数の計算、商全体の分離性。像の上界を全成分へ移すには多重度の制御が必要 |
| 素商での集中と片側の有限性 | [素商上の双対](sections/perfect-prime.tex) の prp-comparison、prp-local、prp-concentration、[増大と経路の積](sections/onesided-path.tex) の osp-growth、osp-test、osp-path | 片側Noetherかつ反対側次数付きcoherentで経路の積は非零。片側Noetherのみは未解決 |
| 両側Noetherな周期表示 | [局所双対と半素性](sections/indexed-semiprime.tex) の is-duality、is-concentration、is-semiprime、[斉次経路の積](sections/indexed-domain.tex) の is-path、is-hyperplane | 両側Noether性そのものは仮定。一般点での自動性、任意の重みへの拡張が残る |
| 直交射影と半単純代数 | [組紐関係](sections/braid-neighbor.tex) の bn-mixed、bn-regular、[等号の代数](sections/sharp-braid.tex) の sb-rigid、[窓の復元](sections/braid-window.tex) の sb-window、bn-open | 直交性を持たない閉軌道の近傍 |
| 閉軌道の最小周期と全幅を仮定しない切断判定 | [置換族](sections/braid-period.tex) の bp-edge、bp-count と [切断の等号](sections/braid-nonquadratic.tex) の bq-equality、bq-last | 残り三位置以上で二次性を仮定しない判定 |
| 半安定性の仮定と延長の障害 | [巡回群](sections/braid-chain.tex) の bc-class、bc-sharp、[圧縮](sections/braid-compression.tex) の br-bound、br-half、br-last、br-period | 窓の前半で最初の不安定性が生じる場合 |
| 出現数からの積分解 | [指標行列式の剛性](sections/cyclic-rigidity.tex) の cy-trace、cy-rigid、cy-exterior、cy-order、cy-product-all、cy-bound。別証と中間構造は [cf-top、cf-pole、cf-edge、cf-lie](sections/color-forcing.tex)、[cf-perfect、cf-coherent](sections/color-perfect.tex) | 一つの色順も単射にならず先頭の階数条件も欠く点は残る |
| 一辺から量子点への退化 | [重みの一致](sections/positive-jump.tex) の cy-jump、cy-profile、[平方補正](sections/square-limit.tex) の cy-square | 両端の重複度がともに変動する場合、異なる二文字の和同士が衝突する場合 |
| 閉軌道と有限認識 | [商](sections/closed-recognition.tex) の cl-transfer、cl-incidence、cl-four と [四次元](sections/four-closure.tex) の fc-four | 一般次元の閉包条件と安定点での判定。四次元の全正則点への適用は nc-p3 の辺の定理に依存 |
| 積の次元帰納 | [軌道閉包](sections/product-closure.tex) の pc-product、pc-small と [切断](sections/cyclic-product.tex) の cy-product | 積への退化がない点の制御 |
| 延長の判別 | [零積](sections/front-bound.tex)、[残り三位置](sections/three-remainder.tex)、[反射](sections/braid-parabola.tex)、[重複度](sections/braid-purity.tex) の fr-zero、tr-gap、bp-parabola、bp-nested | 全幅の階数の下での不安定性 |
| 切断と一辺からの復元 | [相補切断](sections/complementary-cuts.tex) の cc-orbit、cc-four、cc-product と [色の復元](sections/color-uniqueness.tex) の cu-product、cu-period | 全幅の同時半安定性、閉極限での二次性、幅二の下界の除去 |
| 一辺の延長の障害 | [低次元への射影](sections/pencil-overlap.tex) の po-bound、po-three | 特殊な射影像、幅二の階数を課さない場合 |
| 量子点を通る成分と量子点への退化 | [三次重なりの極値](sections/quantum-neighbor.tex) の qn-trace、qn-quantum、qn-open、[二辺と一辺の模型](sections/quantum-incidence.tex) の qi-components、qi-orbit、qi-model | 量子点に会わない交叉と、近傍の外側不安定な候補の認識は残る |
| 点対応の線型空間と超平面 | [共通零化域](sections/point-planes.tex) の pp-plane、pp-ann、[超平面の一辺](sections/point-hyperplane.tex) の pp-hyperplane、pp-single、pp-cubic、[平行移動](sections/shear-extension.tex) の se-extension、[濾過](sections/shear-filtration.tex) の sf-extension | [一辺の反例](sections/point-edge-limit.tex) の pp-edge-limit は全幅の反例ではない |
| 一辺ずつの安定性と点列 | [鉛筆と積](sections/edge-stable.tex) の es-pencil、es-detect、es-product、[点列の次数](sections/edge-degree.tex) の ed-transport、ed-line、ed-strict、ed-four、[準射影商](sections/edge-quotient.tex) の edge-extend、edge-quotient、edge-minors、edge-example | 一般次元の全辺での不等式は未解決。辺の反例は全窓の反例ではない |
| 階数条件と中心元の核 | [局所反例](sections/local-rank.tex) の lr-local、[中心元](sections/central-torsion.tex) の ct-growth、ct-semiprime | 局所例は全幅には延長できない。中心商への仮定は自動とは限らない |
| 基底を指定した商と正規直線 | [同型の延長](sections/flag-transport.tex) の ft-jumps、ft-rank、ft-extend、ft-quotient と [正規直線](sections/normal-lines.tex) の nl-search、nl-central、nl-obstruction | 切断階数の仮定または閉軌道が候補に残る条件が必要。正規直線の計算は非零純テンソル関係のない範囲 |
| 周期表示の同時極限・閉軌道 | [周期表示](sections/periodic-limits.tex) の pl-finite、pl-lattice、pl-torsion、pl-classical、pl-stable と [混合積](sections/mixed-limits.tex) の st-mixed-limit | 元の格子と別の共通格子、指定周期とindexed同型類を区別。混合積の閉軌道の正則性は残余因子次第 |
| 二段の旗・濾過の境界 | [二段の旗](sections/two-step-flag.tex) の flag-equality、flag-kernel と [有限検査](sections/filtration-cutoff.tex) の fb-polynomial | 超平面の正規一次族の全次数単射性は未解決。多安定点での境界は有限barで排除 |
| 量子多項式環の全indexed変形 | [量子成分](sections/quantum-components.tex) の `qc-chart`、`qc-global`、`qc-identification`、`qc-interference`。支持分離の局所環・大域成分・交叉と二平方の干渉 | 形式枝同士の大域的な一致を検査する。一般の非分離支持の局所環は未決定 |
| Koszul開近傍と行列式点を通る成分数 | 同節の `qc-cone-lemma`、`qc-pointed`、`qc-bidirectional`、`qc-many`。検算は `python3 code/verify_quantum_components.py` と `python3 code/verify_resonance_paths.py` | 半群の判定は十分条件。個数は一つの連結成分内での下界 |
| 重みの重複と共通周期 | [順序付き分割](sections/resonance-reduction.tex) の `rr-block`、`rr-quantum`、`rr-period`、[素数次元](sections/prime-period.tex) の `pp-prime`。証明の有限検査は `python3 code/verify_prime_period.py` | 開近傍の共通周期と各点の最小周期は別。周期からKoszul性は出ない |
| 行列式点を通る全成分 | [Poisson構造](sections/determinant-poisson.tex) の `dp-main`、`dp-global`、`dp-count`、`dp-product`。一次の検算は `python3 -B code/verify_cyclic_slice.py` | 同一の大域成分を与える枝をまとめる。行列式点を離れた成分の列挙が残る |
| 生成点における除外と置換語 | [トーラス指標](sections/character-obstruction.tex) の `cho-factor`、`cho-mean`、`cho-quantum` | 指標行列式の分解は必要条件に限る |
| 安定化群の階数と候補の認識 | [安定化群の射影](sections/torus-projection.tex) の `tp-inject`、`tp-count`、`tp-gap`、`tp-quantum` | 最大階数で純テンソル関係がある場合は追加検査を要する |
| 色の積と全候補への開性 | [積分解](sections/color-product.tex) の `col-product`、`col-koszul`、`col-period` と [色を保つ変形](sections/color-deformation.tex) の `cd-preserve`、`cd-three`、`cd-test` | 一般の交換倍率と特殊な倍率を区別する。有限行列検査は十分条件。五次元の接条件の検算は `python3 -B code/verify_color_example.py` |
| 量子点を含まない成分の移送 | [部分空間の閉条件](sections/product-exclusion.tex) の `px-incidence`、[成分の移送](sections/nonquantum-transfer.tex) の `nt-transfer`、`nt-common`、`nt-separate`、`nt-growth`、`nt-cross` | 四次元で一つの孤立例を入力。複数因子の回復と交叉の持上げは指定開近傍で使う。量子点の不在から量子多項式成分との非交叉は出ない |
| 積を通る全成分と交叉への射影 | [混合関係](sections/mixed-relations.tex) の `mix-chart`、`mix-global` と [Poisson構造と可換な対称性](sections/poisson-symmetries.tex) の `dec-chart`、`vert-six`、`vert-pbw`、`vert-family` | 残りの通常表示と可換な自己同型を使う。形式枝の数と大域成分数は一般には区別する |
| 一つの連結成分の全点と一文字追加の効果 | [付値比較](sections/path-valuations.tex) の `val-product`、[中心変数を使う変形](sections/isolated-extension.tex) の `be-central`、[全倍率の積](sections/isolated-connected.tex) の `kun-clopen`、`kun-class`、`kun-one` | 四次元因子だけなら開閉。一文字追加では別成分と接続。固定入力は `python3 -B code/verify_block_rigidity.py` で検査 |
| 色付き積のKoszul特殊化 | [付値比較](sections/path-valuations.tex) の col-specialization、col-product-closed、col-boundary-certificate | 任意次元・任意色数。一般点が積であることを仮定し、特殊点の純色Frobenius性は仮定しない。固定色のKoszul locusで積条件は開閉。[一括排除次数](sections/color-cutoff.tex) は col-polynomial-cutoff の五次上界で足りる |
| 全倍率の近傍での有限検査 | [混合積の濾過](sections/filtered-reduction.tex) の `ht-filter`、`ht-effective`、`ht-character` | 残りの通常表示と可換な自己同型に帰着。残りの次元は任意 |
| 積の閉軌道と退化 | [安定性](sections/product-stability.tex) の `st-rank`、`st-closed`、`st-twist` と [付値と連結性](sections/filtered-limits.tex) の `good-order`、`filt-limit`、`filt-nerve` | 交換倍率以外を固定した色付き積を使う。純色の良い還元、極大トーラス等の仮定を確認 |
| 動く色付き一般点の閉軌道極限 | [安定性](sections/product-stability.tex) の ccr-valuative、ccr-colored、ccr-product | 色別格子に加え、一般点が積なら純色の良い還元と可逆な交換を持つindexed模型を得る。通常表示・指定した自己同型の共通模型は別条件 |
| 全ての d≥4 の非連結性 | [二文字・三文字の分離](sections/residual-components.tex) の `two-residual`、`three-residual`、`res-components` | 既約成分の神経が錐になる連結成分を有限認識。`python3 -B code/verify_residual_components.py` は巡回と小さい個数の検算 |
| 可約な一つの連結成分の全同型類と多重交叉 | [一文字の中心化](sections/one-letter-pbw.tex) の `one-pbw` 、`pbw-split` 、`one-space` 、`one-many` | d=4s+1 の指定成分で、全点が一周期。規格化と成分の対応を証明。`python3 -B code/verify_isolated_extension.py` は一因子の補正の恒等式を検査 |
| 一文字の全既約成分・交叉・個数の公式 | [グラフによる分類](sections/single-components.tex) の `single-fibre`、`single-graphs`、`single-count` | d=4s+1 の指定した一つの連結成分の内部 |
| 固有値の等号条件と連結成分数 | [二次完全交叉](sections/binary-chain.tex) の `bc-max`、`bc-rigid`、`bc-components` | 行列式比の最良界と任意 m≥3 での孤立した系列。全 K_d の被覆は未決 |
| 残りの文字の有限選択と生成点 | [濾過の回復](sections/intrinsic-filtration.tex) の ir-etale、ir-degree、ir-generic、fb-finite-etale | 任意 m でエタール、$U_s$ 上で有限エタール。具体的な次数 $\binom ts$ は指定した積の近傍での値 |
| 多安定なKoszul点での濾過の境界 | [濾過の境界](sections/intrinsic-filtration.tex) の fb-no-boundary、fb-finite-etale | 純色対合は自動的に完全となり、全多安定Koszul点を含む有効な開集合 $U_s$ 上で有限エタール。次数零を許す。非正則な閉軌道へ退化する点は別途扱う |
| 濾過を指定した全変形と二周期 | [交換の規格化](sections/residue-gauge.tex) の `rg-kill`、`rg-pbw`、`rg-all`、`rg-two` | 残りのKoszul性を前提とする。奇数次元なら一周期 |
| 最大位数の族の全点・全交叉 | [中心二次部分での検査](sections/binary-lifts.tex) の `ba-model`、`ba-all`、`ba-dim` | 定理27.4の各連結成分で一周期、全交叉と次元を決定 |
| 全次数への行列による縮約 | [三文字の条件](sections/three-cert.tex) の tc-main、tc-spectrum、tc-point、tc-universal、tc-rank、tc-edge | 一般の行列での補助次元・周期の制限の除去、正則点の全被覆 |
| 非零スカラーでの延長 | [二周期分の復元](sections/tc-period.tex) の tc-period、tc-unfold、tc-interval | 全整数位置の解の存在を有限判定。零スカラーの延長、可変な冪根の扱いは未解決 |
| 安定化群とスカラー | [全ての幅でのトレース](sections/tc-trace.tex) の tc-trace、tc-finite、[部分トレース](sections/tc-partial.tex) の tc-partial、tc-partial-example | 単位成分がユニポテントなら非零スカラーの認証は $q=1$ に帰着 |
| 全候補の初回障害 | [関係空間の射影](sections/compat-basis.tex) の cb-main、cb-first、[有限表示加群](sections/projection-module.tex) の pm-identity、pm-detect | 指定した一つの射影、点加群の単射性、周期積の作用による検出 |
| 正証明書と必要な組成因子 | [有限次元商](sections/projection-module.tex) の pm-rank、pm-cover、pm-sweep、pm-top、pm-resolution | 有限階数の同時実現と有限次元商は同値。pm-square で幅 $2m+2$ までの検査に帰着 |
| 周期的な有限行列による全被覆の反例 | [pme-bounded、pme-generated、pme-socle、pme-obstruction、pme-polynomial](sections/pm-elliptic.tex)、[po-extension、po-main、po-skew](sections/periodic-obstruction.tex) | 有界な加群の中心元、一般点から全点への延長、点列の移動。全 $d\ge3$ で有限次元商と周期的な三文字解を排除 |
| 全候補の射影の検査 | [ns-main](sections/np-socle.tex) | $d\ge3$ で一か所の隣接条件から，幅一の一次類と幅 $d+1$ の第 $d-1$ 段か第 $d$ 段の微分を強制 |
| 必要条件の限界 | [nl-main](sections/np-lines.tex) | 楕円曲線上の直線の族から、二種類の点列を持ちどの正の幅の移動も許さない行列列を構成。隣接条件は一か所でも不可 |
| 中心元の安定核 | [nk-main、nk-points、nk-tail、nk-project](sections/np-kernel.tex) | 周期三の加群への射影と分母の除去。非周期認証があれば安定核には並進と次数の下がる点列がともに必要 |
| 非周期の列と中心元 | [nc-powers、nc-slopes、nc-translation、nc-limit、nc-obstruction](sections/np-central.tex) | 楕円例で係数変換により移る列を取り、中心元の冪の可除指数の損失を一様に抑える。周期解への移行を妨げる線型条件 |
| 位置ごとの認証 | [np-path、np-rank](sections/nonperiodic-projection.tex) | 周期を課さず各切断位置の階数を指定した存在判定。被覆は未証明 |
| 一次元の補助空間の限界 | [零スカラー](sections/tc-zero.tex) の tc-zero-rank、tc-zero-elliptic、tc-zero-simple、[楕円並進](sections/sklyanin-slide.tex) の ss-obstruction、ss-uniform | 無限位数の楕円例を全スカラーで排除。[aux-local](sections/aux-local.tex) は一つの区間でのみ成功 |
| 導来切断と最大増大次数の商 | [特殊ファイバーの冪零イデアル](sections/vertical-nilpotence.tex) の vn-euler、vn-main、vn-fiber、vn-open、vn-orbit、vn-drop、vn-path | 相対両側coherent・片側完全の下で非Koszulなら非零平方零イデアルがある。全非対角列の増大次数は $d$ 未満。この非平坦性は後の og-open により排除。仮定の自動性・有効化は未解決 |
| 単独の有限欠損 | [コバール双対](sections/bounded-cobar.tex) の bc-main、bc-balance、bc-prime、bc-growth | 欠損の有界性と各列の両側有限表示から、対角代数の片側Noether性と反対側coherent性の下でKoszul性を導く |
| 欠損の位置 | [両端の微分](sections/tor-endpoints.tex) の te-edge、te-euler、te-main、te-dual、te-flat | 最高二段の増大、正の偶奇の相殺、最初に最大増大に達する位置、六以下の相対平坦性 |
| 任意次元の平坦性 | [有限欠損の剛性](sections/cobar-rigidity.tex) の cr-rigidity、cr-open | 左右の候補複体の有限性、正の切断の双対、両側相対coherent性による開性の十分条件 |
| 片側の消滅区間 | [局所コホモロジーの有限切断](sections/one-gap.tex) の og-main、og-split、og-finite、og-linear、og-one | 両側有限性を除いた剛性。片側の消滅区間が強制する欠損の増加と出現幅。最初の幅の上界は残る |
| 初回の非対角類と次段 | [cyd-window、cyd-cutoff](sections/cyclic-decision.tex)、[fir-cut、fir-successor、fir-gap](sections/first-relations.tex) | 初回幅未満の両側で切断し、符号の相殺を許して隣接段に必要な生成元数を下から評価。隣接段を許さない範囲の有限認識 |
| 初回より短い積からの制限 | [pk-paths、pk-bound、pk-moments、pk-cutoff](sections/packed-cuts.tex) | 両側から完全な部分複体を入れ、第一ホモロジーに戻る核も制限する。短い積の仮定の下で隣接二段の有界階数まで認識。[整数検算](../code/verify_packed_cuts.py)。 |
| 初回で変わる経路次元 | [pk-jump、pk-neighbour、pk-side、pk-family](sections/packed-cuts.tex) | 正則点の閉包で標準次元の商への核を延長。六本の最短の配置で二本の関係の向きを揃える。 |
| 複数頂点の同時の初回 | [sj-short、sj-period、sj-test](sections/simultaneous-jumps.tex) | 最小捩れ指数を取る頂点に制限し、両側に共通な三次関係と四次の交わりを得る。[検算](../code/verify_simultaneous_jumps.py)。 |
| 固定族の自己拡大代数と級数 | [fir-product、fir-witness、fir-series](sections/first-relations.tex) | 片側の自由性から積を決定。非二項係数型の同一の族で有限生成性と二つの級数の有理性・代数性・D有限性がそれぞれ $\Sigma^0_2$ 完全 |
| 生成幅の濾過と増大 | [lp-width、lp-gap、lp-high、lp-growth、lp-standard、lp-every、lp-four](sections/lifted-pairs.tex) | 標準の経路次元と有界欠損で第四段以上の有限性に帰着。個数の比較から指数増大。全候補での成立は未証明。 |
| 候補複体の持上げ | [最小分解とBetti数](sections/lifted-classes.tex) の lv-compute、lv-free、lv-gap、lv-high、lv-betti、lv-test | 巡回頂点で第三段からの有限性に帰着。持上げの下で各段のBetti数を制御。全幅の持上げと増大条件の有効化は未完 |
| 上位欠損と低増大 | [イデアル](sections/thin-ideal.tex) の ti-end、ti-rank、ti-ideal、ti-prime | 劣指数増大で生じる右イデアルと半素性を使った両側への移行 |
| 初回の上端での積 | [tpw-product、tpw-growth、tpw-five](sections/top-products.tex) | 両側で定義域を変えた飽和による積の非消滅。五次元の有限比較で片側第四段以上の仮定を除く |
| 初回幅の上界 | [fct-main、fct-survive、fct-four、fct-local、fct-expand、fct-chart](sections/fraction-cutoff.tex) | 分数環内の量子多項式変数と両側切断。劣指数増大と積の条件、六以上で初回に上端が現れない場合が残る |
| 分数斜体と対角複体 | [ffr-main、ffr-recognize、ffr-finite、ffr-chart、ffr-weyl](sections/filtered-fractions.tex) | 重み付きの補正、有限拡大の上界、双対による増分の維持。左右の飽和と局所化後の消滅の条件を区別する。 |
| 分数上の完全性 | [ftr-main、ftr-split、ftr-cert、ftr-test、ftr-cut](sections/fraction-transfer.tex) | 基底の特殊化を要求せず平坦性と双対で分裂。両側の消滅を有効に保証。 |
| 片側だけによる判定と限界 | [ost-main、ost-one、ost-gb、ost-local、ost-size、ost-point、ost-clifford、ost-simple、ost-elliptic、ost-limit](sections/one-sided-test.tex) | 有限表示の存在検査、補助環の変数の下限、有界巡回商と単純加群、楕円並進による全階数の排除。 |
| 初回幅からの有効な比較 | [fp-square、fp-cycle、fp-drop、fp-long、fp-height、fp-test、fp-semi](sections/finite-propagation.tex) | 有限幅での二段の比較と二つの厚みの間での捩れ指数の降下。曲線の次数を入力する[整数計算](../code/finite_propagation.py)。 |
| 経路と欠損の増大 | [fp-growth、fp-low、fp-four、fp-five](sections/finite-propagation.tex) | 経路次元の増加による高い列の増大。初回の上端での乗法の単射、四次元の有限切断と五次元のBetti数。 |
| 欠損の列を指定した判定 | [ri-interval、ri-five、ri-search](sections/rank-intersection.tex) | 係数環上の自己Torと高い欠損の制御。正則部分の計算が別にある場合の検査幅探索。 |
| 分数階数と特殊化 | [ri-rank、ri-pivot、ri-euler、ri-four、ri-special](sections/rank-intersection.tex) | 距離四の交叉。[整数証明書](../code/verify_rank_intersection.py)。一般点で正則、特殊点で経路の積が消えず欠損二以下なら五次元・周期五で正則性を保つ。全幅の仮定が残る。 |
| 終端への射影と通常の積 | [ds-tail、ds-ratios](sections/derived-specialization.tex) | 生成幅の大きい項を残し、距離と最小生成元数に関する有理線型不等式を得る。[整数検算](../code/verify_tor_tails.py)。 |
| 導来積と基本因子の混在 | [ds-three、ds-both、ds-five、ds-two-residues](sections/derived-specialization.tex) | 距離二までは指数の仮定なし。五次元以上では距離三も通常の積が非零。 |
| 係数の捩れと短い区間 | [ds-window、ds-distance](sections/derived-specialization.tex) | 標準経路次元と頂点環とのTorの条件から、片側の有限区間だけで通常のテンソル積の非消滅。相殺を許す五次元の初回剰余類の制約 |
| barサイクルの連結 | [br-split、br-variation、br-klein](sections/bar-retract.tex) | 指定幅で切れないサイクルと自由代数への分裂全射。第五点で正則点の閉包上の欠損の有界性を反証 |
| 相対完全性なしの特殊化 | [ds-flat、ds-cube、ds-reduced、ds-outer、ds-goldie、ds-top、ds-pair、ds-dimension、ds-intersection、ds-indexed](sections/derived-specialization.tex) | 導来商による経路次元の保持、二重導分の内性、最短の二つの障害と係数の捩れ。通常表示と周期表示の接続条件を区別。 |
| 動く旗による認識 | [fr-cubic、fr-binomial、fr-effective、fr-scalar](sections/flag-recognition.tex) | 射影した二次関係を旗の間で動かすときの三次判定と行列の段差の限界 |
| スカラーの旗の特殊化 | [fl-main、fl-grade、fl-recognize](sections/flag-limits.tex)、[fl-product、fl-gap](sections/flag-products.tex) | 閉条件の反復、巡回加群のgrade、因子を加える操作、全増大次元の線型商があっても旗の極限に入らない例 |
| 比較先の自由度と限界 | [mv-tails、mv-support、mv-parameters、mv-sizes、mv-sklyanin、mv-four](sections/moving-targets.tex) | 点加群の族、量子多項式環からの比較の最良下界と[検算](../code/verify_moving_targets.py)、楕円因子の積からの最大次元 |
| 有界な臨界加群の尾部 | [bt-dichotomy、bt-pencil、bt-quotient](sections/critical-tails.tex) | 右次数付きNoetherの下での二分法と単射の鉛筆、GK次元二の両側商からの非可算性 |
| 中間の正則点を経ない移送 | [ts-main、ts-scalar、ts-effective、ts-jump、ts-flags、ts-eval、ts-four、ts-square、ts-exception](sections/two-step-action.tex) | 任意段数での部分旗の判定。楕円四次での[検算](../code/verify_two_step_action.py)。行列の全後続の有限表示は未証明 |
| 全比較先を許す一段降下の反例 | [ed-curve、ed-move、ed-degree、ed-target、ed-main](sections/elliptic-no-descent.tex) | 中心商の楕円曲線への一価の射を導き、四次元の正則点で全三次元正則点を排除。多段をまとめた比較は別 |
| 一つ低い大域次元への比較 | [oa-detect、oa-main、oa-top、oa-moving、oa-bounds、oa-neighbors](sections/one-step-action.tex) | 二文字での移送、周期なしの有効判定と両隣の復元。oa-clifford、oa-elliptic はスカラーや全有限周期との差を与える。[厳密検算](../code/verify_one_step_action.py) |
| 片側有限な作用 | [fa-main、fa-quantum、fa-points、fa-weyl、fa-outside、fa-size、fa-twist](sections/finite-action.tex) | 商の級数と有限幅の検査。量子多項式環の全重みでの限界と基礎環の変更。[厳密検算](../code/verify_finite_action.py) |
| 反復した捩りと閉包 | [cc-step、cc-compact、cc-order、cc-torus](sections/compact-comparisons.tex) | 有限群のリストを入力。曲線ごとの退化の閉包と非固有な族での軌道和の閉包を区別。 |
| 行列係数と有限判定 | [mt-main、mt-ci、mt-size、mt-pi](sections/matrix-transfer.tex)、[mb-main、mb-uniform](sections/clifford-bounds.tex) | 最高次での比較と全幅の移送、Clifford代数の適用、行列サイズと有界巡回商の下界。[検算](../code/verify_matrix_transfer.py) |
| 行列の旗と有界巡回商 | [捩りと下界](sections/flag-twist.tex)、[既約成分](sections/flag-component.tex)、[多安定点](sections/flag-boundary.tex)、[特殊化](sections/flag-specialization.tex) | 奇数平方次元での最小段差、横断変形、成分と退化する全候補の閉包での判定 |
| 捩りと有限認識 | [量子多項式環](sections/flag-abelian.tex)、[一般の候補](sections/twist-universal.tex) | 前者は全捩りの軌道和の閉包。後者は位置別の次数も許した一回の捩り |
| 標点から同型類への写像 | [fodeg-main、fodeg-quotient、fodeg-frame](sections/fo-degree.tex) | 剰余の置換による全成分の次数。固定曲線上で $k<n-1$ なら有限射。関係行列の固定列による全点の基底は $k=1$ に限る |
| 楕円曲線自体の退化 | [一辺の安定性](sections/fo-stability.tex)、[付値](sections/fo-annulus.tex)、[増大](sections/fo-cusp.tex)、[fore-no、fore-main](sections/fo-reduction.tex) | 全曲線を動かしてから閉じた領域の有限認識。特殊点での正則性を仮定すると標点の付値が制約される |
| 同時特殊化 | [軌道関係の閉包](sections/path-separation.tex)、[楕円代数](sections/fo-separation.tex) | 全次元で二つの模型の比較に必要な幅を有効化。各滑らかな曲線上での閉包へ適用 |
| 楕円代数の全点正則性 | [fot-split](sections/fo-theta.tex)、[foge-rank、foge-koszul、foge-certificate](sections/fo-general.tex)、[fop-main](sections/fo-pairing.tex)、[fom-moduli](sections/fo-moduli.tex) | 任意の互いに素な二添字で全曲線・全標点を認証し、indexed 同型類を有効に記述 |
| 対称積の幾何 | [旗](sections/fo-flags.tex)、[最高対合](sections/fo-socle.tex)、[転置](sections/fo-determinant.tex)、[関係束](sections/fo-semistan.tex)、[商と核](sections/fo-geometric.tex) | 幾何学的別証明、関係束の半安定性、三次からの両側の線型分解と再帰 |
| 再帰の幾何学的必要条件 | [有界な巡回商](sections/bounded-points.tex) の bp-closed、bp-uniform、bp-search、[最終定数](sections/constant-tails.tex) の ctai-linear、ctai-window、ctai-family、ctai-recursion | 上界別の有効な閉条件と閉包全体の一様上界の探索、一定次元の加群の有限延長と再帰 |
| 表示の有界性と障害 | [純加群](sections/pure-bound.tex) の pb-pure、pb-eval、pb-acc、pb-rank、pb-small、[非有界な枝](sections/unbounded-branches.tex) の ub-tree、ub-root | 二重Extによる制御、最高位の多重度の条件、有限個の級数だけでは不足する例 |
| 右正則加群からの認識 | [正移動による補正](sections/projective-recursion.tex) の psr-main、psr-short | 右Noetherな正則点では右正則加群の再帰だけでよい。一般には型の有限段のTorの上界を使う |
| 再帰が必要とする降鎖と移送 | [降鎖](sections/recursive-chains.tex) の rc-equal、rc-descent、rc-chains、rc-regular、[片側の余核](sections/recursive-transfer.tex) の rt-count、rt-tail、rt-transfer、rt-syz、rt-stable | 各極位数の部分商と降鎖、三頂点への移送と正移動の追加 |
| 三頂点と生成本数 | [両端の余核](sections/balanced-endpoints.tex) の bep-delta、bep-algebra、[加群の族](sections/module-recursion.tex) の mr-exact、mr-search、mr-critical | 可構成な族による再帰を列挙する。全対象の被覆は未証明 |
| 再帰を持たない部分商 | [Ore拡大](sections/ore-recursion.tex) の orc-invariant、orc-gap、orc-main、orc-positive、orc-restrict | 認識用の加群では再帰が存在し、一般の巡回商では成り立たない例 |
| 初回障害の上限 | [二重導分と自由閉路](sections/first-derivation.tex) の fd-top、fd-derive、fd-free | 無条件の $d-2$ と積の非消滅を要する自由性を区別する |
| 一次のExtと任意の切れ目 | [係数環](sections/first-extension.tex) の fx-test、fx-strand、[区間の制限](sections/retained-cuts.tex) の rcu-torsion、rcu-delta、rcu-only、rcu-one、rcu-action | テンソル冪を使わず初回幅を検出する。一頂点への帰着では内部次数の上界が残る |
| ねじれた層と分数環 | [対角双加群](sections/twisted-fractions.tex) の twf-main、twf-grade、twf-top、twf-local、twf-diagonal | 成分を置換しても最高段を揃えられる。半素商の分数環の存在に注意 |
| 両側イデアルと検出 | [全幅での厚み](sections/ideal-detection.tex) の id-acc、id-growth、[半素な商](sections/ideal-filter.tex) の if-main、if-corner、if-flat | 片側相対完全性の下で、半素な閉点に斉次両側イデアルの昇鎖条件を使える。閉点の増大も分数環も仮定しない |
| 経路次元が標準の失敗と相対的な失敗 | [飽和](sections/saturation-depth.tex) の sd-top、sd-depth、sd-five、[共通商](sections/common-lift.tex) の cl-first、cl-cutoff | 初回幅の欠損を制限する。相対コバールでの初回の検出には左右への像の共通商を使える |
| 正の列の生成元と非平坦性 | [分数環と片側の生成元](sections/fraction-growth.tex) の frg-main、frg-local、frg-corner、frg-path、frg-thick | 特異な基底でも最小関係の初項を使う。商環と増大の条件の下で片側の生成元数だけを扱える。経路次元の一致とKoszul性を区別する |
| 正則列と高次の障害 | [正則列](sections/parameter-socle.tex) の ps-sequence、ps-spectral、[最高段](sections/top-projection.tex) の tp-bound、tp-klein、[高次の切断](sections/higher-cuts.tex) の hc-main | 片側相対完全性の必要条件、有限幅の反証、任意個のパラメータでの高次Torの部分商 |
| 導来商と半素性 | [零化イデアルの冪零性](sections/normal-annihilator.tex) の na-main、na-dvr、na-one、na-pair、na-surface、na-weight | 片側相対完全性の下での特殊化と三重みの中央降下。半素性を使い、coherent性は不要。全対象での仮定は未確定 |
| 係数による判定 | [中央の係数と打切り](sections/central-fp-test.tex) の cfp-local、cfp-persistence、cfp-curve、cfp-cutoff、og-open、cfp-ms | 特異基底での片側の有限分解の段数、曲線の零化イデアル、一つの相対複体の生成次数からの打切り |
| 全因子への降下 | [重みごとの端加群](sections/weight-face-descent.tex) の wfd-edge、wfd-main、wfd-recognize | 欠損幅の上界、片側ずつの有限性の継承、純色商を要しない条件付き有限認識 |
| 各始点での非対角Tor | [高次数からの写像](sections/vertical-growth.tex) の vg-sections、vg-chain、[共通パラメータと増大](sections/vg-faithful.tex) の vg-cut、vg-strip、vg-thin | 片側の仮定で低成長の昇鎖条件。両側での仮定から最も対角から遠いTorに二次下界。初回内部次数の上界は未解決 |
| 低成長を除いた圏と閉路 | [忠実性と一元の両側イデアル](sections/vg-faithful.tex) の vf-ideal、vf-length、vf-faithful、vf-adjunction、vf-generator、vf-socle、vf-product、vf-width、vf-finite、vf-open | 非平坦性から商の平方零イデアルと、左右同時の有限生成性が崩れる閉路の線型部分空間を得る。開性の十分条件であり有効な次数上界は未証明 |
| 左右の有限性の弱化 | [片側Noether性](sections/flat-one.tex) の fo-flat、fo-open、fo-path、[閉点のイデアル](sections/vertical-growth.tex) の vg-sections、vg-chain、vg-one、vg-ann、vg-lower、vg-end | 両側次数付きcoherentの場合に高次双対に残る増大を除くこと、相対有限性自体の証明 |
| 判定不能性の範囲 | [三次の巡回テンソルと直線族](sections/cyclic-decision.tex) の cyd-main、cyd-words、cyd-lift、cyd-boundary、cyd-kernel、cyd-padding、cyd-small | 二次対称Frobenius族での否定結果。二項係数型の正則候補には指数増大の双対を移せない |
| 有限分解の下での限界と二項係数型の必要条件 | [受理計算と逆Hilbert行列](sections/cyclic-decision.tex) の cyd-dimension、cyd-history、cyd-smooth、cyd-sign | 非二項係数型では有限分解と階数上界でも生成次数を有効に抑えられない。二項係数型では劣指数増大の失敗点に偶奇両段が必要 |
| 初回幅・非線型段・随伴素点 | [余核による認識](sections/cokernel-recognition.tex) の cor-width、cor-ass、cor-torsion、cor-source、cor-sharp | 二つのHilbert上界のいずれかを全幅で有効に証明する。族では基底の随伴素点と新しい随伴素点を分ける |
| 初回障害と生成次数 | [テンソル冪](sections/tensor-test.tex) の tt-first、tt-component、tt-segre、tt-central、tt-unbounded | 全次数にわたる生成次数上界または根基の交わりの安定化を有効に保証する |
| 両側Noether性からのKoszul開性 | [基底変換の公式](sections/relative-cobar.tex) の rc-base、[相対平坦性](sections/relative-flatness.tex) の rf-flat、rf-open | 一般の正則点から共通の開部分での有限性を導けるか。通常のNoether性も追加仮定 |
| 最低重みの積による認識 | [昇順の積](sections/weight-blocks.tex) の wb-edge、wb-factor、wb-ordered、wb-three、wb-retract | 射影で関係を保たない大きな重複度での逆向き、非自明な重みがない点 |
| 全次数を共通の開部分で制御する十分条件 | [相対strongly Noetherian性](sections/strong-noetherian-openness.tex)と[相対ホモロジー・基底変換](sections/koszul-homology-openness.tex) | 相対ホモロジー有限生成と同時平坦性を一般候補で得る。fiber、stalk、単一開近傍を区別する |
| 正規切断と独立な商の認証 | [正規拡大](sections/normal-extensions.tex)、[indexed版](sections/indexed-normal-extensions.tex)、[高次切断](sections/higher-normal-indexed.tex)、[逐次認識](sections/sequential-normal-recognition.tex)、[K₂証明書](sections/finite-k2-certificates.tex) | 最終商のKoszul性・K₂性・全Hilbert級数の独立認証。二次切断の周期制約を残す |
| 中心模型と局所認識 | [中心加群](sections/central-module-certificates.tex)、[indexed模型](sections/indexed-central-certificates.tex)、[導分評価](sections/euler-central-recognition.tex)、[相対中心](sections/relative-centre-open.tex) | 固定次数型の認証を全対象被覆と区別し、中心上非有限な対象も扱う |
| 証明書の制約を検証する例 | [filtrationの障害](sections/elliptic-obstruction.tex)、[中心有限性の障害](sections/central-finiteness-obstruction.tex)、[超平面認識](sections/indexed-hyperplane.tex)、[相対完全性の障害](sections/koszul-homology-openness.tex) | 個別方式の不完全性から一般認識の不可能性を結論しない |

曲線上の相対Noether性の定理で制限する「一次元」はパラメータ基底の次元であり、AS次元dではない。一般理論を読むために四次元の分類を先に完成させる必要はない。任意dで成立する追加仮定付き定理と、全対象がその仮定を満たすという完全性定理を分ける。

## 低次元で検証する範囲

新しい低次元の計算・証明は、検証する一般次元の候補命題、一般認識への接続、継続・停止を判断する条件を先に明記した有限の検証として扱う。特定次元にしか成立せず一般化につながらないと確定した課題は、新たに追究しない。一般化の可能性が未判定な場合には、その可能性を判断する検証を行う。研究全体の主目標を、通常graded AS4や個別族の分類の完成へ置き換えない。

以下の既存成果は、全証明を主稿と分割節に保持する。表は一般目標に対する役割を示し、新しい公表課題の優先順位を定めるものではない。

| 保持する成果 | 一般認識での役割 | 範囲と確認事項 |
| --- | --- | --- |
| [楕円並進とfiltrationの有限性](sections/elliptic-obstruction.tex) | 有限リストのfiltrationだけでは不十分であることを示す障害 | 一頂点8次元Koszul–Frobenius代数。無限filtrationと有限filtrationの不存在を区別する。既出性は未確定 |
| 全一定差分ribbonへの全通常graded持上げの四次認識 | 有限Frobenius対合から全次数の正規構造を回復する検証例 | 任意候補からの回復と既知Clifford・PBW結果の仮定の差を保持する |
| 四重直線への全AS持上げのindexed同型分類 | 有限認識後の分類を実行した応用 | 曲率・内在的復元・indexed剛性を含む。一般AS4の被覆ではない |
| 四本以上の交換子関係の四次認識とindexed超平面の七次認識 | 判定次数が延長できる条件と破れる機構の検証 | 最適値は各対象範囲の値であり、全Q₄や一般dの上界ではない |
| 明示一変数・二変数族の全AS locusと最適cutoff七 | 開chartだけでなく閉境界まで証明書で覆う検証例 | 族内の全域認証・同型分離と、一般の全対象被覆を区別する |

通常gradedの標準14641型では、as4の有限atlasから可構成性が得られ、Koszul開性・一様有限cutoffの存在も同原稿に証明されている。cutoffの数値と全分類の独立監査は別に残る。この結果を未解決とは扱わず、全indexed四次元候補や一般dへの拡張とも混同しない。

本稿は複数の成果を保持する統合研究草稿である。独立論文のファイルはまだ作成していない。既存成果の新規性・依存の確認状態は [LITERATURE](../research/LITERATURE.md) と [VALIDATION](../research/VALIDATION.md) を参照する。有限filtrationの不存在は有限証明書一般の不存在ではなく、混合ribbon族の中心一次部分が零であることも他の全既知族との非同値性を証明しない。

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

## 逐次正規認識と四次元の曲線商

`sequential-normal-recognition.tex` は任意d・cの幅1逐次正規性からのAS認識、双対Hilbert等式によるKoszul持上げ、弱い低次数入力からの全正則性、およびJordan例を担う。`unbalanced-graph-obstructions.tex` は19/20小行列式条件も通過する三成分の非Koszul例と最初のホモロジーを扱う。いずれも本文の一部であり、独立論文ではない。

`uniform-elliptic-certificates.tex` は、非被約を含む種数1 Gorenstein曲線上の共通数値類・次数4の任意束列をFourier–Mukai半安定性保存からKoszul認証する。`reduced-elliptic-certificates.tex` は被約型の初等証明と全CIの有限次数保存判定、`fourfold-line-certificates.tex` は四重直線の明示非定常PBW表示を担う。`geometric-incidence.tex` が二正規族、任意CI、次数保存グラフを有限証明書へ接続する。いずれも主原稿から読み込み、独立論文ではない。一般の全AS候補被覆と系の新規性は未確定である。

## 任意次元の中心認証

[全中心有限性への障害](sections/central-finiteness-obstruction.tex)は、特殊AS fiberの中心正則列と非零中心Poisson括弧から、同補完曲線の一般fiberが全中心上有限でないことを証明する。[二次正規鉛筆](sections/klein-normal-pencil.tex)の二元による商を、[滑らかな楕円切断代数](sections/elliptic-section-certificates.tex)と[二成分節点曲線の切断代数](sections/nodal-elliptic-certificates.tex)の全Koszul分解、[二正規元認識](sections/elliptic-normal-recognition.tex)へ接続した。[同補完曲線への応用](sections/klein-elliptic-recognition.tex)は、元のテンソルが定義される全t≠5/3でAS正則性を認証する。六つの幾何chart・五つの代数chartの除外積のgcdで滑らかな開域を覆い、残る五つの節点fiberは独立な評価束の証明と有限行列計算で認証する。既知AS点や途中商のKoszul性は入力しない。

再現は `python3 code/verify_klein_normal_pencil.py --geometry-at-two --certificate-json build/klein-normal-pencil-certificate.json`。[任意基底変更](sections/central-base-change.tex)の中心R³⊕Ann(f)²と有限jetの例は `python3 code/verify_central_base_change.py --certificate-json build/central-base-change-certificate.json` で検算する。後者は認証済みSmith模型の帰結を扱い、元の交換子行列を再計算するコードではない。

[相対中心の節](sections/relative-centre-open.tex)は、中心正則列の次数型を指定し、元の族上で局所延長する中心を持つAS点の最大開集合を計算する。既知のAS基点や導分条件は不要であり、有限交換子核、有限中心自由模型、Koszulホモロジーの零化イデアルの縮約、有限格子補間から実際の中心固定証明書を出力する。階数層化により、fiberごとに同次数の中心正則列を持つAS点全体も有効可構成に決定する。一般算法全体の実装・普遍候補への実行は未完である。

[導分による認識](sections/euler-central-recognition.tex)は、一点で評価単射性またはEuler条件を検査することで、相対認証域への所属を保証する。保持するt=2のDer₄=140、Inn₄=135、Z₄Euler=5をQQで独立認証した。再現は `python3 code/verify_klein_euler_derivations.py --certificate-json build/klein-euler-derivations-certificate.json`。既認証のAS・中心正則性と合わせ、同点の全候補上のAS開近傍を本稿の一般定理から得る。開近傍の全不等式の展開は未実行である。

周期二の点の比較は `python3 code/verify_klein_euler_derivations.py --period-two --certificate-json build/klein-period-two-euler-certificate.json` で再生成する。HH¹₄=7、普遍syzygyのrank2・核3、全単一評価rank5/6・共同評価を認証する。[中心変形の節](sections/klein-centre-deformations.tex)は別の同補完曲線の実障害、中心3→5、中心のPoisson構造、二枝の節点での相対中心R³⊕(s)²と認証域D(s)/V(t)を証明する。前者の曲線ではcを相対認証できるが、全候補上では同次数の四中心を延長できない。

実変形の一次認証は `python3 code/verify_klein_center_obstruction.py --certificate-json build/klein-center-obstruction-certificate.json`。一般点のQQ(t)中心とcへの特殊化は `python3 code/verify_klein_center_obstruction.py --generic --certificate-json build/klein-same-completion-centers-certificate.json` で再生成する。一般点ASの初期のgenerizationによる証明も保持するが、現在は同補完曲線の全域を切断代数から独立認証できる。有限のHilbert一致だけから結論しない。中心有限ASの斉次中心正規化上の自由性と、中心次数の一般の非有界性も[相対中心の節](sections/relative-centre-open.tex)に証明した。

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

[中心加群模型](sections/central-module-certificates.tex)と[任意次元の高次ホモトピー](sections/indexed-homotopy-certificates.tex)が一般の認証を担う。[Clifford例](sections/clifford-certificate.tex)と[楕円三次切断例](sections/elliptic-cubic-certificates.tex)では、非PBWな完全交叉、中心上非有限なSklyanin例、有限体還元、実際の行列、中心模型の有限型被覆の障害を検証する。完全性を保証する理論証明と、個別の有理係数行列の厳密計算は区別する。

[indexed中心模型](sections/indexed-central-certificates.tex)と[有限幅・還元](sections/modular-indexed-certificates.tex)は、有限中心商からの構成と有限周期indexedの直接認識、中心自由性の有限幅、良い還元による持上げを扱う。[Kleinの具体入力](sections/indexed-klein-example.tex)と[量子交換係数](sections/indexed-quantum-gauge.tex)は、最小周期4の独立認証と一周期化の検証例である。中心商と低次数の単なる一致ではなく、全次数へ進む論証を本文に含む。具体的indexed商の高次ホモトピー行列はまだ計算していない。

[中心族の開性](sections/central-family-openness.tex)、[導分評価](sections/euler-central-recognition.tex)、[相対中心次数型](sections/relative-centre-open.tex)は一般の局所認証を扱う。[四周期族](sections/period-four-family.tex)と[パラメータ族](sections/klein-parameter-family.tex)では、20点配置の射影非同値性と明示一変数族への適用を検証する。Q(t)上の中心断面・双対と、有理基点での軌道接空間を厳密計算し、t=2を含む非空開集合上のAS性と最小周期4を証明する。全AS locusは[族内の認識](sections/klein-as-locus.tex)で決定する一方、最小周期4のlocus全体は別に残る。

[中心格子](sections/curve-central-saturation.tex)と[境界の認証](sections/klein-boundary-certificates.tex)以降の各節は、曲線族の境界での検証を扱う。既知一般点のHilbert下界と有限中心商による認証、中心格子の飽和、有限体一点から数体の全共役点への持上げを証明する。同じ一変数族で、正しい14641 Frobenius双対を保つU₆\U₇の四点とU₃\U₄の第五点、ASである七つの分母例外点、ASのまま最小周期2になる点を区別する。評価rank≤2の発生域を五点に決定し、自由corner、局所torsion、有限次元加群の完全充満忠実な埋込みを論証する。さらに全入力点での双対Frobenius性、次数5までの平坦性、三trace不変量による全パラメータのindexed・shift同型分離を証明する。

[全中心と増大](sections/klein-full-center.tex)および[全AS locus](sections/klein-as-locus.tex)は、この族内の中心上有限性、増大、左右Noether性、AS locusの全域認識を扱う。五中心商と残余点の認証により中心有限locusを決定し、一般の中心二次関係と一cornerの恒等式から、五点の外でGK次元がちょうど4となることも独立に証明する。四歩cornerの構造、中心のsocle厚化の可能性、三次数のAS十分条件を整理した後、四中心商の選択関係行による上界と全残余因子の認証によって、上記の判定多項式と最適cutoff 7を得る。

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

主原稿末尾の「一般次元の有限認識に残る数学的問題」と [研究方針](../research/PLAN.md) に従い、次の三つを中心とする。

1. **共通開部分を与える一般原理。** 任意dの候補空間の、有効な有限データで与えられた任意の被約既約局所閉部分族で、generic fiberがKoszulなら、全次数の完全性を保証する非空開部分と有効な有限証明書を得る。これは未解決の中間目標である。相対ホモロジーの有限生成と同時平坦性を、二項係数型の構造から導く方法を調べる。個別fiberやstalkの性質から共通開近傍へ飛躍しない。
2. **有効可構成な証明書族の全対象被覆。** 各証明書の健全性・支持の有効可構成性・完全性を分け、dに関する一様性を保持する。正規切断では最終商を独立に認証し、二次切断の周期制約や中心模型の非被覆部分を残す。既知証明書を増やすだけで完全性の進展としない。
3. **固定dでの遅延による否定方向。** 一つのQ_d内で最初の対角外ホモロジーが任意に遅れるかを検討する。一般Frobenius型の反例、dとともに大きくなる検出次数、基底方向のjet遅延では代用しない。

低次元の追加検証は、このいずれかに接続する候補命題と停止条件を明記して行う。非定常ribbon、個別族の全周期分類、非Koszul点の全Hilbert級数・全最小分解、指定商のfiberや閉包などを独立した優先課題として増やさない。一般化へ接続しないと確定した追究は止め、得られた証明・障害・再現資産を保持する。数学的結論の追加、計算の実行、全証明の監査、組版、保存の状態はそれぞれ区別する。
