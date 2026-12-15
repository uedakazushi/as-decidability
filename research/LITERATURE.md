# 一次資料と適用箇所

2026-12-15 / v0.128。以下の一次資料の確認箇所と適用範囲を保持する。版の更新は一次資料の新たな再確認を意味せず、関連文献の網羅的な調査や新規性の確定とも区別する。書誌の正本は[papers/references.bib](../papers/references.bib)。既存の自研究は固定commit・命題・仮定・確認範囲を区別して参照する。

## 節点と中心

[CKSMod](https://arxiv.org/abs/2108.09143v2) 定理4.5、系4.8 による周期基底の変更と、[CKS18](https://arxiv.org/abs/1812.09550v3) §4.1、定理4.3、系5.2 の積の向きと符号を照合した。節点での初項は同論文命題2.6を使用した。中心の持ち上げには第一稿 FOReg §3 の基底の規約と定理7.2 の通常の Calabi–Yau 性を使った。一般の PI 次数、中心の構造についての先行結果の網羅的調査と優先権の確定は別課題である。

## 片側イデアルと整域性

[Chen–Liu 第2版](https://arxiv.org/abs/2612.03454v2) の定義2.1、定理1.2、補題3.3–3.5、命題3.6を照合した。両側 Noether を仮定する。focrit-chen で有限射と素商環の局所化を [YZ99](https://arxiv.org/abs/math/9804005v3) 定理4.16、系6.7、[YZ06](https://arxiv.org/abs/math/0412013v2) 補題4.1、4.8、補題6.3の証明まで戻って確認した。CKS18 命題3.22 の反自己同型により本研究で片側から両側へ進める。

CKSGeom §1.2 の Noether 性の紹介は $k=1$ の結果と区別する。対称積の幾何学的商は同論文の系3.7、定理7.5、系7.6を使用する。[Odesskii の概説](https://arxiv.org/abs/math/0303021v1) pp.6–7 は捩れ点での中心上有限性を一般に記し、[37] を挙げる。[原論文](https://doi.org/10.1007/BF01080006) は書誌までで証明と適用範囲の照合は残る。第三稿はこの記述を仮定せず、一般の連分数の全ての周期で中心を構成し、大きい位数の構成を正標数に移す。独立稿 FOReg の補題3.1、3.2、定理3.3、4.2 から二位置での入力を取り、命題5.2 の線型代数の証明を特殊ファイバーにも使う。優先権は未確定。

## 楕円族の成分と一般の同型類

Matviichuk–Pym–Schedler [2411.10425v1](https://arxiv.org/pdf/2411.10425v1) Definition 3.1、Lemma 3.2 の重み計算と Proposition 5.7 の余階数一の仮定を、Proposition 5.10、Remark 5.11 の楕円代数の展開と区別した。[第二稿](../papers/fo-components.tex) は射影空間上で重みと微分を直接計算し、余階数と偶奇の制限を置かない。行列の符号は交換子の順序による。

CKS [1812.09550v3](https://arxiv.org/pdf/1812.09550v3) Propositions 3.21–3.22、Lemma 4.2、Theorem 4.3 で逆数、反対環、標点の移動を、CKSMod Theorem 4.5、Corollary 4.8 で周期変更を照合した。逆数への添字の移し方は関係式に代入して確認した。既知の同型の十分性と一般の始点からの必要性を区別する。

## 全点定理の独立稿での依存

Odesskii [math/0303021v1](https://arxiv.org/pdf/math/0303021v1) pp. 3–4 と式 (18) 直後の PBW 条件、Chirvasitu–Kanda–Smith [1812.09550v3](https://arxiv.org/pdf/1812.09550v3) のテータ規約、Definition 3.11、Lemma 4.1、Corollary 5.2、[1903.11798v4](https://arxiv.org/pdf/1903.11798v4) Theorem 5.8 の多変数恒等式と比較した。[2006.12283v1](https://arxiv.org/pdf/2006.12283v1) の §5.4.1、Theorems 6.12, 7.7, 9.17, 10.1、Proposition 10.3、Theorem 10.4 を区別する。特に二次双対の Frobenius 性の例外上界は有限、AS 正則性の例外上界は可算である。

[独立稿](../papers/fo-regularity.tex) は既知のテータ恒等式や反転・Yang–Baxter 恒等式も必要な形で導く。論証の中心は両方の子を結ぶ射影と旗、三次の交叉の延長、最高対合と中山自己同型である。文献上の優先権は主張しない。

## 無限位数の三次元Sklyanin代数の有限次元表現

Chelsea Walton, *Representation theory of three-dimensional Sklyanin algebras*, [arXiv:1107.2953v2](https://arxiv.org/pdf/1107.2953v2) の原文で Definition 1.1 の係数条件、Theorem 1.3(i)、Lemma 3.2 とその証明を確認した。標数は2、3を除き、滑らかな楕円曲線と無限位数の自己同型を持つ場合である。原論文では中心三次式が零で作用する場合に射影的単純性を使い、他方では既存の単純対象の結果を引用する。引用先の全依存は再監査していない。

[ost-elliptic](../papers/sections/one-sided-test.tex) の結論はこの既知定理。本文では ss-obstruction の中心三次式と幾何学的商から、零因子の平行移動、線型分解の行列式を使う証明を記した。ここでの用途は ost-simple の必要条件を通じて ost-limit で最少変数の全階数を除くこと。分数環の移送、片側判定とこの応用についても網羅的な優先権調査は未了。

## 濾過付き分数環の比較

[ffr-grade、ffr-expand、ffr-finite、ffr-diagonal](../papers/sections/filtered-fractions.tex) は単項式への移行、双対を二回取るスペクトル系列、左右の増分の比較、相対barから本文で証明。斜体の拡大に対する増分評価は lower transcendence degree とその左右を使う強化に関係する。Bellらの先行する分解法、濾過環の双対と増大の標準理論との比較は未完。方法自体の新規性や最適性は主張しない。

## 分数環と初回幅

[tpw-product](../papers/sections/top-products.tex) は本稿の半自由分解と二方向のbar連結写像を使用。[fct-main、fct-expand](../papers/sections/fraction-cutoff.tex) では量子多項式環の分数、二段の平坦分解による消滅、Loomis–Whitney型の射影不等式を使う。必要な主張は本文で示した。分数を許す変数での部分空間の増分と、遅い失敗を制限する両側切断の結合を独立の論文候補とする。特に下超越次数、代数の等周不等式、量子多項式環上の加群の次元評価に関する先行研究との比較と、公表前の新規性確認は残る。

## 有限切断での伝播

[fp-drop、fp-long、fp-height、fp-low](../papers/sections/finite-propagation.tex) は本稿の hc-main、tp-top、ds-flat、psep-curve、sd-top を使用。新たな外部分類を入力せず、曲線上の束の次数と捩れの長さの加法性、Grassmann多様体上の普遍束とその外冪を使う。公表単位では、相対完全性を使わない特殊化とその定量化を中心に、第三段以上の指定列での検査と初回の上端での単射を区別する。高次のbar操作、次数評価、非可換射影幾何での飽和との新規性比較は未了。

## 複数頂点の障害と三次関係

[sj-short、sj-period](../papers/sections/simultaneous-jumps.tex) の四次テンソルは二生成三次関係の三次元正則代数との比較対象である。ここでは短い幅での積の核、共通の三次関係、両端の階数を証明した。三次代数の分類・正則性判定や大域的な埋込みを外部定理として使わない。比較の焦点は正則点の閉包の初回からこれらの関係を強制する部分であり、先行例との網羅比較は未実施。

## 持上げの個数と短い消滅区間

[lp-width、lp-gap、lp-growth、lp-four](../papers/sections/lifted-pairs.tex) は本稿の og-main、lv-free、lv-gap に依存する。比較対象は持上げが全射でない場合の指数下界と、二つの低い段の有限性を問わない認識。[ri-interval、ri-five](../papers/sections/rank-intersection.tex) は特殊化による相殺の定理群の一部として扱う。既存のKoszul欠損・Betti増大の定理との新規性比較は未了である。

## 生成幅の終端と交叉

[ri-rank、ri-pivot、ri-four、ri-special](../papers/sections/rank-intersection.tex) の分数の構成はOreの局所化による。増大と共通倍、整数証明書での不等式は本文で導いた。公表単位としては、全幅の欠損の制限から相対完全性なしに正則性を保つ特殊化の定理群に含める。経路の分数階数から捩れ加群の交叉を強制する部分の新規性と、既存の非可換交叉定理との照合は未確定。

[ds-tail、ds-ratios](../papers/sections/derived-specialization.tex) は離散付値環上の基本因子分解と生成幅の射影を用いる。比較すべき主張は、非可換の経路代数で通常の積の消滅から一方の生成元数だけに課す有限不等式と、その距離への帰結。一般の交叉定理は引用していない。先行結果との逐条照合は未了。

## 初回の非対角生成元の個数

[pk-bound、pk-moments](../papers/sections/packed-cuts.tex) では短い経路の積を用いて切断の両側を異なる幅の直和で近似する。自由分解の交代次数から得る整数等式と補間は標準的な手法である。比較対象は初回前の積だけから上界を得る部分、有限区間での本数の制限、非可換の最小双加群分解への適用である。可換環の階数予想や重複度公式を仮定していない。先行結果の網羅照合は未了。

[pk-jump、pk-neighbour、pk-side](../papers/sections/packed-cuts.tex) は有限切断のGrassmann多様体の固有性、Segre多様体への射影次元定理、始点別の逆Hilbert行列を使う。これらの道具は標準的である。初回での一次零化空間の強制と二方向の分離の排除について先行例との照合を残す。

## barの切断と係数の捩れの交叉

[br-split、br-variation、br-klein](../papers/sections/bar-retract.tex) は標準のbarの積を使い、内部で指定幅をまたぐ隣接積の核に制限して、特殊化の一例に全欠損の非消滅を与える。比較すべき点はこの制限と有界欠損による相対完全性の排除。入力は本稿の kst-first-obstruction、kod-free-corner、kas-exact-as-locus。[ds-window](../papers/sections/derived-specialization.tex) は離散付値環上の長さの計算で、係数が平坦でない加群同士の通常のテンソル積を扱う。一般の交叉多重度定理を引用していない。いずれも先行結果との網羅照合は未実施。

## 最小双加群分解と固定族での級数

[fir-cut、fir-successor](../papers/sections/first-relations.tex) は二項係数型において、初回をまたぐコバールの切断と最小双加群分解の線型部分の商を組み合わせる。比較写像と線型部分の構成自体の新規性は主張しない。[fir-product、fir-witness、fir-series](../papers/sections/first-relations.tex) については下記の Anick、Fröberg–Gulliksen–Löfwall、行列積によるTorの計数との比較を要する。数列の空隙、有限状態の行列表現、線型常微分方程式の正則点での延長は標準的な方法である。独立に調べるべき主張は、固定した二次対称Frobenius族での積の決定と、一定の大域次元の双対の滑らかさ・自己拡大代数の有限生成性・両級数の諸条件の同時実現。先行結果との逐条比較は未了。

## 導来商と二重導分による特殊化

[ds-flat、ds-cube、ds-reduced、ds-outer、ds-goldie、ds-pair、ds-indexed](../papers/sections/derived-specialization.tex) は本文中の導来商、両側bar、最高対合および離散付値環上の基本因子の議論から導いた。独立した公表単位の候補は相対完全性を経ない経路次元の保持と、次元が変わらない特殊化での自己Torの制約。二重導分の内性は一般の経路代数に使える。導来係数変更や対角分解そのものの新規性は主張しない。二重導分の消滅と成長度、Koszul性の特殊化の既存結果との網羅的な比較は未実施。

## 部分旗の移動と楕円四次の二段降下

[ts-eval、ts-four](../papers/sections/two-step-action.tex) の四生成表示は Smith–Staniszkis（下記）p.57 で交換子と反交換子の符号を再確認。楕円曲線上での関係の消滅は mv-sklyanin と同じ入力。符号付き巡回テンソルの表示と点対応は [nc-p3 数学版2347](https://github.com/uedakazushi/nc-p3/blob/32161814421b6fb561f09a24292d47abc8d413a9/sections/sklyanin_four_inputs.tex) の lem:sk-four-frobenius、lem:sk-four-pencil と照合した。ここでも縮約と空間座標の小行列式で必要部分を証明し、四窓の全分類は使わない。

独立の公表単位とするなら、一段の全比較先の排除と同じ点での補助次元四の二段降下を一組にする。既知の正則性や最高テンソルの表示の新規性は主張しない。任意の段数をまとめる ts-jump では本稿の fr-cubic の最上段を比較先の検査に置き換える。Koszul filtration や線型加群の理論との先行関係にはなお照合が必要である。

## 楕円中心商からの降下と臨界尾部

[ed-main、ed-target](../papers/sections/elliptic-no-descent.tex) は下記 Smith–Staniszkis の有限次元単純と中心商、Bondal–Polishchuk の三次元の階数条件（Theorem 7.4 直後の系と Theorem 7.6、本稿 thm:three-dimensional-recognition）を使う。三次の正規元の構成は本稿内でも両側の第一Torで確認した。新規性を問う対象は二つの濾過と全ファイバーでの分離から曲線の射を得る ed-curve、及び動く比較の全サイズでの排除である。既知の線型加群や楕円曲線間の対応に関する先行研究との網羅照合は未了。

[bt-quotient](../papers/sections/critical-tails.tex) では [is-goldie](../papers/sections/indexed-semiprime.tex) の証明の右側を使用。二次増大の整域の分類を使わず、右次数付きNoetherな折り畳みの素商を直接扱う。曲線の分類や点加群の存在定理との重複範囲、二分法の先行形は未確定。

## 比較先の最大次元と有限次元単純

Smith–Staniszkis, [Irreducible Representations of the 4-Dimensional Sklyanin Algebra at Points of Infinite Order](https://sites.math.washington.edu/~smith/Research/Joanna1.pdf), J. Algebra 160 (1993), 57–86。著者配布の原論文で p.57 の表示、p.58 Main Theorem、pp.60–62 の基本性質と中心商を確認。無限位数の並進を仮定する。次元を固定してスカラー捩りを除けば有限次元単純は有限個である。本文の二つの中心二次元とその商の記述は同論文が引用する先行結果であり、全引用先の証明を今回再監査したものではない。有限次元単純の分類と、Staniszkis の linear module の結果は区別する。

[mv-curves、mv-sklyanin、mv-four](../papers/sections/moving-targets.tex) ではこの有限性を代数閉拡大体上で使い、楕円曲線の異なる因子をともに長く使う作用の消滅と合わせる。比較先の最大次元は本稿の議論である。mv-index の捩れ群環の単純次元の計算には標準的な半単純代数の理論を用い、証明を付けた。mv-parameters の定義体の下界、mv-sizes の全補助次元、これら比較の先取性は未確定。bp-closed の有効性には下記の np-path を用いた。

## 周期を要求しない次元降下

[oa-moving、oa-elliptic](../papers/sections/one-step-action.tex) は、下記の有効差分零点定理に関する np-path と、WWY17 から ss-obstruction の証明(i)および pme-bounded で採用した楕円三次の点列・中心商・有界加群の結果を使う。次数三の鉛筆の評価完全列、Riemann–Roch、標準交代式は通常の道具である。点列と中心商を用いる三文字の射影への既存の障害とは証明する対象が異なる。次数ごとに動く補助空間から一つ少ない文字への比較、最小サイズの整除性、二次の単射からの全次数判定とその両隣の復元についての先取性は未確定である。

## 片側有限な作用と有限群による反復

[fa-main、fa-weyl](../papers/sections/finite-action.tex) の二重複体による比較、最小分解、Laurent級数上の定数項の跡は標準的手段である。片側有限性から射影性を得る部分と、明示した幅での作用の復元・全完全性の判定、全ての重みとindexed表示を扱う排除を区別する。有限拡大の自由性、非可換正規化、量子斜体の交換子に関する先取性の確認は未了。

[cc-step、cc-compact、cc-order、cc-torus](../papers/sections/compact-comparisons.tex) は、捩った群環そのものやKoszul性の移送に新規性を主張しない。既出の Davies16 と均衡代表の判定、内部の psep-main を参照。非可換な次数分解を直交化する接空間の議論、閉包での一様な検査、補助転置を使う付値不等式の組合せの先取性は未確定である。

## 二次式の階数と有界巡回商

Kevin De Laet, *Character series and Sklyanin algebras at points of order 2*, [arXiv:1412.7001v2](https://arxiv.org/pdf/1412.7001v2) の Definition 3.1、§3.2 Proposition 3.4 とその直後を確認した。行列式が恒等的に零でない次数付きClifford代数でAS正則性を課した場合、中心部分環の射影点で階数 $r$ が奇数なら一つ、偶数なら二つの類があり、多重度は $2^{\lfloor(r-1)/2\rfloor}$。同所で Le Bruyn, *Central singularities of quantumspaces*, J. Algebra 177 (1995), 142–153, Proposition 9 に帰属する。後者の原文の照合は未了。ここで使う系では基点なしとBertiniから行列式は非零である。

[mb-main、mb-uniform](../papers/sections/clifford-bounds.tex) はこの多重度公式の新規性を主張しない。任意の有界な有限生成右加群の整除性、初めの次数を含む巡回商の最小上界、全正則点を覆うための必要量と、[mt-main](../papers/sections/matrix-transfer.tex) の補助空間に必要な一般階数での整除性を別に示す。比較における二次関係の式は Manin の準同型代数と関係し、行列構成には通常のClifford表現を使う。最高次条件による双方向移送、[fl-gap](../papers/sections/flag-products.tex) の全ての巡回商に関する範囲、これらの組合せの先取性は未確定。可換二次完全交叉そのもののKoszul性とClifford表示は下記 CRV01、CV10 を参照。

## 捩りと閉包の比較

[軌道関係の閉包](../papers/sections/path-separation.tex) は本稿の val-compare と有限幅のKoszul複体を使う。経路格子の四次元での先行は同節の引用 NCP3Val を参照。[群次数による移送](../papers/sections/flag-specialization.tex) の入力は val-pbw の行列式比較と good-order の整列法。アーベル群の二重コサイクルと交代双指標の対応は標準的であり、[量子多項式環の有限化](../papers/sections/flag-abelian.tex) に必要な議論を記した。[楕円代数の特殊化](../papers/sections/fo-separation.tex) では下記 CKSR の Lemma 5.1、§5.4.1 を再照合した。これらの境界定理の先取性の調査は未完。

## 楕円代数と動く旗

番号は各 arXiv 版（Tate–Van den Bergh は刊行版）。未公表の結果や先取性は未確定。

- [Odesskii](https://arxiv.org/pdf/math/0303021v1) pp.3–4 の定義と式(2)直後、p.22 の式(18)直後で全曲線・全点の PBW 条件を予想する。ここでの PBW は Hilbert 関数の一致であり、固定順序での二次 Gröbner 基底を含まない。[Tate–Van den Bergh](https://doi.org/10.1007/s002220050065) p.620, Thm.1.1, Cor.1.3 は $k=1$, $n\ge3$ で任意の並進における正則性等を与える。Staniszkis は [著者自身の抄録](https://zbmath.org/0854.16026) と下記の 1903.11798 §1.1 で線型加群と短完全列の扱いを確認した。原論文全文の個別仮定は未確認で、外部入力にしていない。
- Chirvasitu–Kanda–Smith [1812.09550v3](https://arxiv.org/pdf/1812.09550v3) Prop.2.6, Lem.2.8, Def.3.1, Prop.3.21, Prop.3.22, Thm.4.3, Cor.5.2–5.3 のテータ基底、添字逆元、符号反転での同型、$n$ 捩れ点の加算に伴う捩りを照合。[fodeg-quotient](../papers/sections/fo-degree.tex) はこれらの同型を使い、全ての同一視を列挙せずに商曲線の正規化と有限性を導く。[1903.11798v4](https://arxiv.org/pdf/1903.11798v4) Lem.2.4, Prop.2.13, (2-15), (2-17), §§5.1.1,5.3, Thm.5.8 が [fot-operator](../papers/sections/fo-theta.tex) の入力。任意の定数ベクトルで $u=v=\tau$ と置く。片側評価からの混合部の全射、両端の交叉、先頭の1を除く恒等式は本文で論証した。
- [2006.12283v1](https://arxiv.org/pdf/2006.12283v1) §5.4.1 の像による定義を採用。一般証明が使う R 行列の入力は Thm.3.7、Lem.5.1、Prop.5.2、Lem.5.5 まで。Thm.5.10 の階数の範囲は $(C\setminus C[2n])\cup C[n]$。Thm.6.5、Lem.6.11 で零点の剰余類を分離する理由、Thms.6.12,7.7,9.17,10.1–10.4 の範囲も確認。非捩れと $C[n]$ で Hilbert、Koszul、大域次元、有限個を除き双対 Frobenius、高々可算個を除き AS。[刊行版](https://doi.org/10.1007/s00029-023-00827-0) 冒頭と[神田の報告](https://doi.org/10.14989/287001) Thms.2.1–2.2 を確認した。定理番号は版間で異なる。
- [1908.06525v3](https://arxiv.org/pdf/1908.06525v3) §§3,5,7 および [刊行版](https://doi.org/10.1017/fms.2020.60) pp.36–39。Prop.7.2, Lem.7.4, Thm.7.5, Cor.7.6 から対称積上の並進、束、商と関係次数を使う。Lem.7.7 と Prop.7.8 の記載範囲は $(C\setminus C[2])\cup\{0\}$ だが、引用される上記 Thm.5.10 の v1 より広い。そこに頼らず [fod-main](../papers/sections/fo-determinant.tex) でも全点を検証した。次数三の次元は [fog-linear](../papers/sections/fo-geometric.tex) で片側生成とともに導出。
- 後続の [2108.09143v2](https://arxiv.org/pdf/2108.09143v2) Thm.4.5, Cor.4.8 は標点を保つ群同型が代数同型を与える。[Hua–Polishchuk](https://arxiv.org/pdf/2306.14719v1) Thm.1.3, Prop.4.4 は束の鎖と半古典 Poisson 射を扱う。[Matviichuk–Pym–Schedler](https://arxiv.org/pdf/2411.10425v1) §6 の FO 因子の可算例外、[Rogalski](https://arxiv.org/pdf/2307.03174v2) §4.2 の Noether 性・整域性の問いも区別する。単一旗と PBW 表示は [Piontkovski](https://arxiv.org/pdf/math/0301233v1) Prop.1.2, Def.4, Prop.2.1, Thm.4.1 を参照。調査範囲で今回の全点定理と同じ結論は未発見。

[一辺の安定性](../papers/sections/fo-stability.tex) では 1903.11798v4 の Cor.4.19、Def.5.3、Prop.5.4、§5.1.1、§5.3 と (5-7) を照合した。有限群による商の既知の記述を、先頭の一を全て除いた子に適用する。行列の無限小作用を二つの評価で分離する部分は本稿の議論。[節点](../papers/sections/fo-cusp.tex) では 1812.09550v3 の Prop.2.6 (2-6)、反転と捩れによる基底変更に Prop.3.22、Thm.4.3、[一般点の一様化](../papers/sections/fo-reduction.tex) では 2108.09143v2 の Thm.4.5、Cor.4.8 を確認。指数の比較で節点を除くことと、特定の三角関数極限を得ることの先行性は別に監査する。全依存の独立査読、先取性の確定は残る。

## 判定不能性の独立監査

- [Fröberg–Gulliksen–Löfwall](https://doi.org/10.1007/BFb0075457) は[出版社公開の序論](https://page-one.springer.com/pdf/preview/10.1007/BFb0075457) pp.170–171 を直接確認。一変数で無限個の Poincaré 級数、別の族での超越性、二次代数の Hilbert 級数からの移送に先行例がある。pp.172–191 は未確認。
- [Matoušek](https://arxiv.org/pdf/1304.7705v1) pp.2–3 と [Skotnica](https://arxiv.org/pdf/2209.09788v1) p.2 は消滅語数から Tor 列への帰着を Anick 1989 Thm.3.4 に帰し、1985 Thm.1.3、1987 Thm.7.6 も挙げる。[Piontkovski](https://arxiv.org/pdf/math/0404419v2) §2.1 は関係行列の核と第三 Tor、有限生成性の判定不能性に言及。これら原文を確認した。Anick 本人の [1985](https://doi.org/10.2307/1971370)、[Generic algebras and CW complexes](https://doi.org/10.1515/9781400882113-012)、1989 の本文との次数・表示の逐条比較は未実施で、定理番号は後続資料による。
- Polishchuk–Positselski, [Quadratic Algebras, Chapter 6](https://doi.org/10.1090/ulect/037/06), pp.119–131 はCrossrefで章別書誌まで確認。両著者サイトからはAMSへの案内だけで、§6の公開原文は未取得。[Positselski, 2301.09561v4](https://arxiv.org/pdf/2301.09561v4) p.5 は、連結局所有限な二次代数でも Ext³ が無限次元となる例について [1, Theorem 7.6], [7], [17, Section 6 of Chapter 6] を併記する。同節に別の主張を帰属しない。
- [Keller, 0908.3499v5](https://arxiv.org/pdf/0908.3499v5) §6.7, Prop.6.8 p.28 の二段の生成空間を持つテンソルDG圏で、次数零に X,c,p,u、−1次に v_j、d(v_j)=r_j と置くと巡回類 ∑v_j* d(v_j) が第一項になる。追加項も変形ポテンシャル W' として同じ形式に入る。§6.9–Thm.6.10 は大域次元≤2の代数の最小関係からの構成。[Erratum, 1809.01126v1](https://arxiv.org/pdf/1809.01126v1) §3 p.4 は刊行版Thm.6.1にイデアルの実際の生成を補う。本稿の旧代数一般が上記DG圏と擬同型であるとは限らない。
- [Iyudu–Shkarin, 1806.06829v1](https://arxiv.org/pdf/1806.06829v1) Lemma 1.4 p.3、(2.2) p.9、Lemmas 3.2,3.4 と Examples 3.5–3.6 pp.16–18 は三次ポテンシャルの proper の次元条件、proper の場合のKoszul性と完全性の同値、右零化元なしと標準Hilbert級数による判定、唯一の重複の解消を与える。cyd-lift の比較対象は特定の補助項と語順で任意の旧関係の重複から新重複を分け、逆級数の誤差全体、初回非対角Torの次元を保存する点である。
- [Rote, 2405.03035v2](https://arxiv.org/pdf/2405.03035v2) Theorem 4(a) pp.5–6、(10),(11) pp.30–31、§§7.3–7.4 pp.31–33 は固定行列と初期分布、可変出力ベクトルの空性を扱う。構成で得る入力では閾値以上となるのは一致時であり、行列数と分母の条件を緩めれば構成した各入力で高々一語にできる。全出力ベクトルには主張しない。[2412.05198v1](https://arxiv.org/pdf/2412.05198v1) §5.2 p.17 は小さい別構成のTheorems 1(b),2(b)での一意性を主張しない。固定行列での一語性自体を新規と扱わず、cyd-history の一つの一次パラメータによる証人数の保持、自然数外の全複素点で高々一語、cyd-smooth の同時移送、滑らかさの算術的階層を追加調査の対象とする。

## 有界巡回商と純加群

[有界巡回商](../papers/sections/bounded-points.tex) と [最終定数の加群](../papers/sections/constant-tails.tex) は射影的な切断と最高対合を用いて直接に証明した。[純加群](../papers/sections/pure-bound.tex) の pb-eval では下記の Artin–Small–Zhang Theorem 0.1 を両側で適用した。固定した次数での生成性と上位多重度だけをその次数で捉える条件は異なる。純性の判定、表示の有界性、有限延長判定の先行性は調査中。

## 右正則加群の再帰からの移送

[psr-main](../papers/sections/projective-recursion.tex) の構成では次数付き馬蹄補題と可縮対の分離、中心変数に対するHilbertの基底定理を使った。有限型の係数拡大で各幅の平坦性を得る箇所は、一定のHilbert級数と被約性からの直接の議論である。下記の mr-critical 末尾で表示の有界性から一定の級数を得る場合とは仮定が異なる。[降鎖](../papers/sections/recursive-chains.tex) は斉次部分加群に対し有限段を定義して証明し、非可換Krull次元についての外部の比較定理を使わない。[三頂点への移送](../papers/sections/recursive-transfer.tex) の高次数の同型も表示から示した。これらの新規性は未確定。

## 加群の族と再帰の制約

[加群の族](../papers/sections/module-recursion.tex) の mr-critical は可算可構成被覆の有限化と臨界濾過から論証した。末尾で一点の強いNoether性から表示の有界性を族の条件に移す際だけ、下記で一次確認した Artin–Small–Zhang の Theorem 0.1 を使う。表示の有界性自体は追加条件である。[Ore拡大](../papers/sections/ore-recursion.tex) の不変曲線を持たない導分は古典的なJouanolou型の例であり、ここでは必要な不変因子の非存在を七点での重複度から証明した。葉層の分類定理への依存はない。[両端の余核](../papers/sections/balanced-endpoints.tex) と [低増大のイデアル](../papers/sections/thin-ideal.tex) も既出の内部比較を用いた。証明書の適用限界とこれらの帰結の新規性は未確定。

## 初回幅、区間の制限と分数環の成分

[任意の切れ目](../papers/sections/retained-cuts.tex) は有限区間の分配性に関する cb-main、cb-first と関連する。切れ目を一つ以上残す部分複体の比較を直接証明し、一般のVeroneseのKoszul性を外部入力としていない。[一次のExt](../papers/sections/first-extension.tex)、[初回の最高二段](../papers/sections/first-derivation.tex) は基底の随伴素点、標準切断と対角分解から導く。[分数環](../papers/sections/twisted-fractions.tex) は両側Ore局所化の平坦性と双加群のExtの比較を用い、有限長と成分ごとの双対性を本文で論証した。類似のVeronese判定、二重導分、分数環の双対性を含む先行研究との新規性の比較は未完了。

## 両側イデアルによる検出と左右の持上げ

[id-acc、id-growth](../papers/sections/ideal-detection.tex) は中心変数を加える際の最高係数の議論とKrullの交叉定理を用いる。非可換環の一般的なArtin–Rees性は仮定しない。[if-corner](../papers/sections/ideal-filter.tex) は極大なイデアルの族と標準切断のスペクトル系列で証明し、Goldie性や商圏の構造定理は使用していない。[sd-depth、sd-five](../papers/sections/saturation-depth.tex) の対角分解と [cl-first](../papers/sections/common-lift.tex) の相対コバールの比較は本文内の構成に基づく。外部の分類の利用や新たな文献の先取性調査は行っていない。

## 片側の生成元と分数環

[frg-main、frg-path](../papers/sections/fraction-growth.tex) では古典Ore局所化の基本性質（共通分母、平坦性、普遍性）を用いる。fo-fractions の両側有限生成と片側Noetherの仮定は使わず、分数環の存在を仮定する箇所と経路の積から構成する箇所を分けた。局所化した列の消滅、片側だけでの核と余核の評価、Krullの交叉定理を使う最小関係の初項は本文で論証した。[ps-sequence、ps-spectral](../papers/sections/parameter-socle.tex)、[tp-top](../papers/sections/top-projection.tex)、[hc-main](../papers/sections/higher-cuts.tex) は既存の対角分解を用いる。外部の分類結果は使用していない。先取性は未確認。

## 正規元と二元の導来商

[na-main〜na-weight](../papers/sections/normal-annihilator.tex) は対角の核、次数二の持上げ、二元での符号付き相殺を直接証明する。基底の切断にはNoether正規化、次元定理、曲線の正規化と正則局所環の基本性質を用いる。零因子を許す場合の冪零性や半素性による特殊化を外部定理として仮定していない。新規性の判定はしていない。

## 三次の巡回テンソルと整数入力

[cyd-history、cyd-smooth](../papers/sections/cyclic-decision.tex) では、決定性機械の計算履歴を二つの準同型の一致に移す標準的な対応問題の考え方を使う。有限個の解を持つDiophantine表現の存在、行列の零判定の判定不能性、有限集合の添字集合の完全性を外部入力としていない。語の一意性、行列表現、算術的階層での還元は本文で直接示す。これらの個々の手法や結論の先取性は未確認。

[cyd-main](../papers/sections/cyclic-decision.tex) の外部入力はDavis–Putnam–Robinson–Matiyasevich定理。2026-12-14に [Larchey-Wendling–Forster, Hilbert's Tenth Problem in Coq, arXiv:2003.04604v5](https://arxiv.org/pdf/2003.04604v5) の Theorems 8.3, 10.5 を確認した。自然数上の固定した一変数の半決定手続を機械に移し、パラメータ一つと有限個の存在変数を持つ単一の多項式等式を得る。両辺の差を整数係数多項式とする。同論文 Theorem 7.4 の問題全体の決定不能性だけでは、固定族を選ぶことの根拠にならない。[Coq資料のDPRM_1](https://github.com/uds-psl/coq-library-undecidability/blob/11c41e0637f0c5219ad1c4c92d11609b7e072c31/theories/H10/DPRM.v) も照合した。Coqの再実行や今回の代数的構成の形式化はしていない。

[Piontkovski, arXiv:1706.06470v1](https://arxiv.org/pdf/1706.06470v1) §4 Theorem 4.1、§5 Corollary 5.1 は、一つの作用素による部分空間の移動で幅 $n+3$ の次元を変え、線型漸化式の零を記録する。使用する単項式関係と次元式を原文で照合した。本稿では複数の移動文字を許し、線型増大のための単項式関係を使わず、逆Hilbert級数の誤差と関係の三文字での交叉を計算してから対称Frobenius族に移す。

[Anick, Diophantine equations, Hilbert series, and undecidable spaces](https://annals.math.princeton.edu/1985/122-1/p04) は出版社の書誌とDOIを確認した。本文の定理との逐条比較は未実施で、証明には使用していない。Diophantine符号化、Hilbert級数の判定不能性、Koszul locusの非可構成性一般の新規性は主張しない。固定Hilbert級数の二次対称Frobenius族、一次の構造定数、自由な関係行列の核への同時移送も独立の新規性調査を要する。

## 余核のHilbert関数と随伴素点

[cor-width、cor-source、cor-ass、cor-torsion、cor-sharp](../papers/sections/cokernel-recognition.tex) は本稿の kbc-truncated-koszul、tt-first、tt-depth による。一般の加群の平坦性をテンソル冪の捩れから判定する問題との比較が必要である。ここでは最後に相対複体の切断の余核を使い、非正則基底でも初回失敗成分の深さと分解長を一致させる。外部のテンソル冪による平坦性定理を適用していない。Hilbert上界と一頂点拡大も含め、先行研究との同定と新規性の確定は未実施。

## 中央の係数による打切り

[cfp-local、cfp-persistence、cfp-curve、cfp-cutoff](../papers/sections/central-fp-test.tex) は rc-base、tt-depth、cr-rigidity と、一次Extからsocleの大きさを抑える議論による。有限射影次元と深さの比較は tt-depth の局所自由複体についての証明を使う。tt-segre のテンソル冪や四次元の分類・認識への依存はない。有限表示の次の段を要求する型の条件と相対coherent性を区別する。新規性の独立調査は未実施。

[cfp-ms](../papers/sections/central-fp-test.tex) について [McCullough–Seceleanu の一次PDF](https://arxiv.org/pdf/2004.10237v2) p.10 の Theorem 5.1 で、標数、関係式、idealization、線型な段数と非Koszul性を再照合した。可換な剰余体上の代数については下記の Avramov–Peeva, Corollary 3 の確認結果を使った。出版社のPDFは今回も検証画面で直接閲覧できず、再照合したとはしていない。開部分ごとの相対関係加群の非有限生成と高次元への移送は本稿の議論である。

## 有限欠損の剛性

[cr-rigidity、cr-open](../papers/sections/cobar-rigidity.tex) は bc-balance の両側の比較、DG加群の切断とテンソル・Homの随伴から導く。二項係数型の増大次数の推定、素商の局所化、外部の四窓認識は用いない。wfd-recognize で重複度四の因子を有限認識する段階には四次元入力が残る。この形の剛性と関連するDG代数の振幅の結果との先行研究の比較は未完である。

## 正の欠損が占める範囲

[te-edge、te-euler、te-main、te-dual、te-flat](../papers/sections/tor-endpoints.tex) では bc-finite の二つの単純加群分解を対角双加群の分解に合わせ、両端の代表の間の原始元の係数を用いる。vn-orbit の加法関数と bc-balance の左右の双対を組み合わせ、局所化を使わず二段での相殺を排除する。さらに正の切断の双対と随伴の単位を使って三段を排除する。相対版には rc-base を使う。六以下の平坦性は nc-p3 の認識定理を用いない。今回の一般次元での評価について独立の新規性調査は未実施。

## 単独の代数のコバール双対と重みの端

[bc-balance、bc-prime](../papers/sections/bounded-cobar.tex) は局所コホモロジーの左右比較、素商での二重双対の集中という既存の方法を使う。従来の is-concentration、fo-fractions と下記 Chen–Liu の適用箇所を区別し、DGでの単純加群の双対、局所コホモロジーと導来評価、負次数による排除を本文で証明した。下記 KWZ の一般の問題に対してはFrobenius性や自己拡大上の有限性が加わっており、一般の場合を解決したとはしない。[wfd-edge、wfd-main](../papers/sections/weight-face-descent.tex) ではbarの余作用と片側の有限表示の移送を直接計算した。いずれも今回新たに採用した外部定理はなく、関連するDG双対性・自己拡大環・重み付き代数の既存結果との比較は未完である。

## 係数切断と増大次数

[vn-euler、vn-main、vn-fiber、vn-orbit、vn-drop](../papers/sections/vertical-nilpotence.tex) は既存の相対Koszul分解、Koszul複体による導来テンソル、有限長のSerre商、切断に伴うスペクトル系列を用いる。必要な半自由分解の有限性、Euler標数に適用する加法関数、最大増大次数の消滅は本文で証明した。一般の非可換環のgeneric flatnessや全冪根基の冪零性を前提にしていない。新たな外部定理の入力はなく、既存のDG代数や増大次数の結果との比較、新規性の確定は未了。

## 正規元と二項係数型の再帰

[wsr-main、wsr-unfold、wsr-two、wsr-obstruction](../papers/sections/weight-square-root.tex) では歪多項式環のモニックな関係による除法、偶奇に分けた複体、点対の射影を直接計算した。正規元の非零因子性を要する外部の正則拡大定理は使用していない。$d=5$ の一頂点への帰着後に限り下記 nc-p3 の四次元認識を入力にできる。歪拡大や複数頂点の認識に関する新規性の確認は未了。

## 重み零環による認識

[wzr-reconstruct、wzr-strip、wzr-main](../papers/sections/weight-zero-reduction.tex) の移動と正規元の表示は一般化Weyl代数に関連する。二つの移動が互いに逆であることや正規元の正則性を前提とする外部定理は用いず、表現による独立性と次数四からの復元を直接証明した。左端加群の線型双対には下記 BGS96 §2.14 の確認済みの範囲を使う。非負係数級数の正実収束境界の議論はPringsheimの定理の標準的な証明を本文中で行った。一般化Weyl代数の正則性に関する既存結果との網羅的比較は未了である。

## 初回流入と有限な摂動式

- `CrainicPerturbation04`: [arXiv:math/0403266v1](https://arxiv.org/pdf/math/0403266v1)、§2.1–2.4 と §3.6（pp.1–5、資料確認日2026-12-14）。縮約、有限濾過を下げる摂動、可縮部分の除去を原文で確認した。原文の $ip=1+dh+hd$ と本稿の $1-ip=dh+hd$ では $h$ の符号が逆となる。`weight-transgression.tex` はこの既知手法を初回の色付きTorへ適用し、二次乗法の最上微分へ圧縮する。摂動補題自体の新規性は主張しない。
- 双方向補正族はBergman78の既知原理と本文の対合・色濾過の直接計算で扱う。代数そのものの既存分類との厳密な照合は未完了であり、目的は一般的な補正排除案への反例を確定することにある。

## 重み商・端加群からの降下とPBW例

- `wqr-finite` は `wb-ordered` の随伴次数代数のbar分解、最初の非対角次数、濾過bar写像の自然性から本文で直接証明した。一般の二次商へのKoszul降下は主張しない。既知結果との厳密な包含関係と、この移送自体の新規性は未確定。
- `BGS96`: [原論文PDF](https://pages.uoregon.edu/njp/bgs.pdf) §2.14（pp.495–496、資料確認日2026-12-14）の二次加群のKoszul複体、Proposition 2.14.5、同節末尾の線型加群の双対性を確認した。次数零環が半単純で各次数が有限なKoszul環上では、有限生成Koszul加群の二次双対もKoszulとなる。`wed-descent` と `wed-indexed` は、本稿の左右・添字規約に直してこの既知の双対性を用い、$L$ の線型性を $L_Z$、または全始点の $L_{Z_p}$ の単射性へ移す。Theorem 2.12.6 が有限生成加群の有界導来圏全体の同値に課す双対代数のleft Noether性は、この適用には使わない。
- `ReyesRogalskiDomain24`: [arXiv:2407.13119v1](https://arxiv.org/pdf/2407.13119v1) Definition 1.1、Theorems 1.3, 3.10（pp.2, 13–14、資料確認日2026-12-14）を確認した。有限生成connected graded Koszul代数がdomainであることは、双対がKoszul syzygy conditionを満たすことと同値である。一般の半単純次数零環では、一次成分の左右の有限生成性の下で、piecewise domain性と同条件が同値となる。同条件は全単純加群の全段の正規化syzygyから単純加群への次数付き写像の核がKoszulであることを要求する。従ってKoszul双対上の零因子と線型加群のsyzygyを結ぶ一般原理は既知である。本稿で追加して直接証明する部分は、端の $(D,E)$ 両側加群と重みで退化する相対Torのスペクトル系列により、特定の $L$ の線型性から中央因子 $D$ のTorを取り出す `wed-tor` / `wed-indexed` である。一般のsyzygy基準やdomain性の自動性を本研究の成果とはしない。
- `PolishchukKoszul05`: [arXiv:math/0412441](https://arxiv.org/pdf/math/0412441)（取得したPDFはv4、2005-06-27）Theorem 1.2（pp.3–4、資料確認日2026-12-14）は、connected nonnegative graded代数の射 $A\to B$ と $\operatorname{Tor}^{A}_{i,j}(k,B)=0$（$j>i+1$）、$A$ Koszulから $B$ Koszulを得る。ここで $B$ は左 $A$ 加群であり、§1冒頭は非可換の場合にも左加群・左イデアルを使って成立すると明記する。本文に変環スペクトル系列による証明があり、Positselskiの博士論文Theorem 5へ帰属されている。`weo-obstruction` の $\bar q=0$ の場合には $C=E/xE$ が右 $E$ 線型商なので、$E^{\mathrm{op}}\to C^{\mathrm{op}}$ に適用する。相対Torは内部次数 $i$ に集中するため仮定を満たす。一方、一般の `wqr-finite` の重み商仮定からこの相対Tor上界を導いたわけではなく、同定理全体との包含関係は未確定である。
- `CG17`: [arXiv:1708.02514v2](https://arxiv.org/pdf/1708.02514v2) §2.1、Theorem 5.3、Example 7.3を確認（同日）。internal twisted tensor productは両因子の埋込みを仮定し、片側twistingでは因子のKoszul性から全体へ移せる。Example 7.3は全体がKoszulでも因子が有限表示でない例。`wqe-family` では指定した純色商を部分代数に埋め込めないので、その因子をそのまま使う標準的定理の仮定を満たさない。別表示を通じた包含まで否定していない。
- `Bergman78`: [原論文PDF](https://jthartwig.net/F20-699/papers/Bergman-1978.pdf) Theorem 1.2の、降鎖条件を持つ語順と全曖昧性解消から正規形を得る方向を確認した（同日）。`wqe-family` と `wqo-family` の二次PBW計算に使う。二次PBWからKoszulへのbar濾過、Ore拡大、Frobenius対合は本文の一般原理と直接計算による。これらの一般原理や具体的代数自体を新規と主張しない。
- `q4n-open` は既存 `rr-quantum` の小次元開性の移送と `sbr-input` の帰結、`q4n-period-one` は既存 `rr-period` の適用である。素数で分離する共鳴族の計算は `q4n-prime` に完全証明した。通常gradedの量子変形に関する `MPS24` と、全indexed候補の開近傍という本稿の結論の範囲を区別する。

## 全四窓認識と一般次元への移送

- `NCP3Global2224`: [固定版の全認識](https://github.com/uedakazushi/nc-p3/blob/3cdd84b55b6ff4b3fbc1d2a0a610c77cf3c8a7dc/sections/global_as_orbits.tex)、数学版2224、資料確認日2026-12-14。`thm:global-as-recognition` と `cor:effective-global-bar-search` を `sbr-input` に使う。候補の対応は `frobenius_tensor.tex` の `thm:frobenius-tensor-reconstruction`。有限辺の直接依存 `finite_two_mark_overlap.tex` の `cor:all-components-period-one`、`bisymmetric_finite_path_test.tex` の `thm:bisymmetric-two-length-test`、`constructible_as_recognition.tex` の認識からbar打切りへの接続を点検した。正次元辺の幾何学的アトラスの全依存監査は未実施。固定as4分類を入力する定理とは区別する。
- `sbr-saturation` の閉包保存には既存の `NCP3Edges46`（`ed-four`）、本稿 `fc-four`、`pc-product` が別に必要。一般の可構成認証族への射影退化 `oc-certificate` はこの入力を必要としない。
- 三次元認識は既存の `prop:three-dimensional-effective-open`、`rem:three-dimensional-cutoff` と `BP94` の適用を再利用した。今回BP94本文の再取得・再監査はしていない。
- `Kemper07`: [著者の原稿](https://www.math.cit.tum.de/fileadmin/w00ccg/algebra/people/kemper/kemper.rosenlicht.pdf)のIntroduction、Theorem 2.2とAlgorithm 3.1を参照。構成的Rosenlichtによる全軌道の層別化は既知。`oc-uniform` はテンソル軌道写像に明示的次数 $r^{\sum n_i^2-1}$ を与える形で直接証明する。射影像の次数評価、外点を避ける線型射影、多重斉次Bézoutは既知の一般原理であり、今回の具体的上界・帰結の新規性は未確認。

## 有限欠損幅の比較

`LPWZ08` の [正式PDF](https://nyjm.albany.edu/j/2008/14-16v.pdf) Definition 1.1（p.330）、Theorem 1.5（p.332）、Corollary 2.7の証明（p.341）で、内部次数を保つ最小構造と次数計算を確認した。NOTESの $\delta(m_r)=\sum\delta+r-2$ はその直接の帰結であり、有限表示やKoszul性の定理ではない。

- `KWZConcavity26`: Kirkman–Won–Zhang, [arXiv:2107.07474v3](https://arxiv.org/pdf/2107.07474v3), Definition 0.9（p.4）、非負性（p.5）、Question 5.15（p.32）を確認した（資料確認日2026-12-14）。有限次元 $D$ には有限写像 $\mathbb k\to D$ があるので $c(D)=0$ となる、という適用は定義からの推論。従って有限Frobenius・二項係数型・Tor欠損一は同設問の特殊例であるが、この特殊例の未解決性を設問だけから断定しない。出版社著者索引で *Algebra & Number Theory* 20 (2026), 1559–1595を確認した。定義・設問番号は内容を確認したarXiv第3版によるもので、正式版PDFの番号との照合は未実施。
- `JorgensenLinear04`: [arXiv:math/0307304v1](https://arxiv.org/pdf/math/0307304), Setup 0.1、Theorems 2.5–2.6、Corollary 2.9、Theorem 3.1（原稿pp.1, 5–8）を確認。Noether性とbalanced dualizing complexの下のCM/Tor正則性の不等式は有限次元 $D$ に使えるが、$\operatorname{CMreg}D=m$、$\operatorname{CMreg}\mathbb k=0$ なので欠損一を排除しない。切断が線型となるTheorem 3.1はKoszul性を仮定しており、ここで結論を先取りする用途には使えない。
- `DongWu08`: [arXiv:0808.0407v1](https://arxiv.org/pdf/0808.0407), Definition 4.8、Theorem 4.11（pp.11–13）、Theorem 5.4（p.15）を確認。有限Frobeniusでsocle次数 $m>0$ の型は $(0,-m)$ であり、standard AS-Gorensteinの条件 $d=\ell$ と異なる。Koszul性を仮定した定理や有限射影次元を仮定した等式から、自明加群のKoszul性を導かない。
- `Cassidy09`: [arXiv:0903.0344v1](https://arxiv.org/pdf/0903.0344), Theorem 2.7と証明（pp.9–10）は、二次・非Koszul・有限Tor正則性一の例を与える。有限大域次元の無限次元代数であり、有限次元Frobenius・二項係数型の反例ではない。
- `AvramovPeeva01`: *Finite regularity and Koszul algebras*, Theorem 2 / Corollary 3（p.277）と証明（pp.278–281）を、[一次PDFの検索索引本文](https://citeseerx.ist.psu.edu/document?doi=3cc30b569767514cbbbd4c1b2d5c9cbbf5380d7b&repid=rep1&type=pdf) で確認した。直接のPDF取得は404であり画像照合はしていない。次数一生成の可換代数では有限Tor正則性とKoszul性が同値なので、可換 $D$ には `wed-band` と合わせて適用できる。証明のDG可換・divided-power最小分解を一般の非可換Frobeniusへ移す根拠はない。
- `WuYiRegularities26`: [arXiv:2503.08288v3](https://arxiv.org/pdf/2503.08288), Definition 1.1（p.3）、Corollary 5.16（pp.39–40）を確認した。小文字の $\mathrm{cmreg},\mathrm{asreg}$ による有限次元性の特徴付けは、大文字 $\operatorname{Torreg}_D\mathbb k=\sup(j-i)$ の消滅とは別である。有限次元性から今回のKoszul結論を与えない。

## 素性を降下の仮定とする際の境界

`ReyesRogalskiDomain24` §5末（arXiv第1版p.21）では、Guo05 Theorems 4.1–4.2の一般的なprime性証明について、安定圏のsyzygy自己同値を通常の加群圏の全射保存へ移す議論の不備を指摘する。同頁のindecomposable twisted Calabi–Yau代数のprime性は予想として述べられる。Theorem 3.10はKoszul syzygy conditionからpiecewise domainを得た上でquiverのstrong connectednessを使い、Theorem 5.4の直接のprime性結果は次元二である。本稿の任意 $m$ の折り畳み双対へFrobenius性だけで適用しない。

`ChenLiu26` [arXiv:2612.03454v2](https://arxiv.org/pdf/2612.03454)（2026-12-09）、Theorem 1.2（p.1）とLemma 3.7（p.5）の仮定を再確認した。domain結論とprime/semiprimeとの比較は両側Noether条件付きであり、今回の無Noetherの場合を解決しない。引用先を含む全証明の再監査ではない。`wed-prime` の新しい直接論証は、端の零化イデアルの反対重みから零積の両側イデアルを作る部分である。新規性の確定、一般の素性・Noether性の自動性、primeかつ非domainの新例の構成は行っていない。

## 全候補での隣接条件と高い段の微分

[ns-main](../papers/sections/np-socle.tex) では Frobenius の完全対と有限二重複体の濾過を用いた。左右の Koszul 候補複体を分解と仮定せず、総次数の最上段の単射を直接示した。新たな外部定理への依存はない。

## 移動する直線

[nl-main](../papers/sections/np-lines.tex) では ss-obstruction の楕円曲線、二次までの切断表示と三次中心元の記述を引き継ぐ。平面三次曲線の一直線上の三点の和、種数一での Riemann–Roch と次数零の非自明な直線束のコホモロジー消滅を使う。直線加群の分類やその間の射の分類は仮定せず、二文字の積の零因子を比較して必要な射を構成した。既存の直線加群の族との網羅的な比較はしていない。

## 中心元の安定核

[nk-main、nk-points、nk-tail、nk-project](../papers/sections/np-kernel.tex) では pme-bounded、pme-generated、pme-socle で用いた曲線上の切断と点列の議論を係数変換のある列に適用。安定核と周期三の左加群の比較、射影の極が長い積で消える条件は本文で直接証明した。新たな外部定理は仮定していない。

## 非周期の列と中心元

[nc-powers、nc-obstruction](../papers/sections/np-central.tex) の外部入力は ss-obstruction の楕円例、pme-bounded の有界加群の表示、np-path の全整数列の判定に用いたものと共通。斉次Ore条件はHilbert関数から、完備化上の分解は重み付き基底と収縮から、係数変換を消去する次数比は二つの並進の比較から本文で示す。歪体上の傾き分解の一般定理は引用していない。この論証についての独立した新規性調査は未実施。

## 低成長の昇鎖条件と各始点での増大

[vg-sections、vg-chain](../papers/sections/vertical-growth.tex) は切断からの射を用い、単純加群からの Hom と一次の Ext の有限次元性を rf-simple の分解から直接導いた。非可換射影スキームの一般的な Noether 性や点加群のパラメータ空間の安定化を前提にしない。[vg-cut、vg-strip](../papers/sections/vg-faithful.tex) は通常の随伴素イデアルによる零因子の記述、Nakayama の補題、正則パラメータ系の Koszul 分解を使う。一般の次数付き coherent 環の昇鎖条件との新規性比較は未完である。

## 増大次数による商と一元の両側イデアル

[vf-length、vf-adjunction、vf-generator、vf-product、vf-open](../papers/sections/vg-faithful.tex) ではアーベル圏の Serre 商の標準的な表示、有限長の議論、Galois 降下を使う。Harada–Sai の非同型射の合成の消滅は使用する長さの形を本文で証明した。射空間が有限次元のときに限る構造定理を一般の商圏に適用していない。増大次数と両側双対の入力は vg-ann、fo-duality と共通である。非可換環の各種有限性条件との同定および新規性は未確定である。

## 楕円曲線上の反例と差分方程式

- [pme-obstruction](../papers/sections/pm-elliptic.tex) と [po-main](../papers/sections/periodic-obstruction.tex) で使う幾何学的入力は ss-obstruction (i) と共通である。体拡大後の切断環の次数付き有限性、有界な加群の中心元の作用、点列の移動は直接示した。点加群以外の全分類に依存しない。
- [Ovchinnikov–Pogudin–Scanlon v3](https://arxiv.org/pdf/1712.01412v3) Definition 2.10、Theorem 3.1、Corollary 3.2（PDF 7–8頁）、Definition 6.2、Proposition 6.3、Definition 6.4、Lemma 6.5（16–18頁）を確認。非可算な代数閉体 $\mathbb C$ に恒等自己同型を入れ、未知の列にシフトを使う。[np-path](../papers/sections/nonperiodic-projection.tex) の両側無限列と有効な有限検査の同値はこの定理の適用である。可構成関係の各枝の非零条件を一つの積にまとめ、枝ごとにシフト零の補助変数を取る。本文では既約な対応の両射影を用いる独立の定性的証明と停止算法も与える。与えた初期状態からの延長や周期点の存在には適用しない。

## 関係空間の分配性と自己準同型代数

- [Positselski–Vishik v2](https://arxiv.org/pdf/alg-geom/9507010v2) §2.2, Definition 4, Lemma, Proposition 3 と証明（PDF 4–5頁）は体上の連結二次代数・余代数に対し、真部分族の分配性の下での交叉複体と有限段階の判定を扱う。[Raedschelders–Van den Bergh v1](https://arxiv.org/pdf/1509.03157v1) Propositions 2.3.1–2.3.2, Lemma 2.4.4（PDF 8–9頁）は局所有限な連結次数付き二次圏で同時適合基底、交叉複体、Koszul分解を扱う。[cb-main、cb-first](../papers/sections/compat-basis.tex) はこの既知の判定を、指定した一つの射影、初回の各分配則の欠損とTorとの対応、補空間の次元和の公式を含めて直接証明する。
- [Kriegk–Van den Bergh v1](https://arxiv.org/pdf/1004.4210v1) §3 (3.1)–(3.2), Propositions 3.2–3.3（PDF 10–12頁）は任意の体、有限次元の生成空間での斉次関係を対象とする。[pm-detect](../papers/sections/projection-module.tex) の $B$ はその二次・周期的な場合で、各生成元の二因子を交換している。左余作用を用いて双対を合成代数と比べるときには反対代数が現れる。本文では線型空間と語の積を使い、余積を使わない。Hankel行列の行空間による実現は一般の形式級数でも標準的であり、pm-rank では点の固有値の正規化と有限表示への適用を含め直接証明した。新規性の調査は継続する。

## スカラーの制限と楕円曲線上の反例

[tc-trace、tc-finite](../papers/sections/tc-trace.tex) は挿入の再帰と cho-factor の算術的議論を使う。[tc-partial](../papers/sections/tc-partial.tex)、[tc-zero-elliptic](../papers/sections/tc-zero.tex) の制約は線型代数から導出した。三次元の正則性は既出の thm:three-dimensional-recognition を参照する。

[ss-obstruction、ss-uniform](../papers/sections/sklyanin-slide.tex) について [Walton–Wang–Yakimov v3](https://arxiv.org/pdf/1704.04975v3) の §2.3、Definition 2.12、Definition–Lemma 2.13、式 (2.14)–(2.15)、Definition 2.16、Lemma 2.19、Proposition 2.21 と Hypothesis 3.1 の位置を再確認。左点加群と函数の引戻しの規約の混同を避けるため、右の点列の向きは多重線型化で決め、切断環への全射と核は正則中心元から本文で確認した。長さ二の層による記述は本文中で導く。スカラー解の不在や位数上界は引用元の主張ではない。

## 特殊ファイバーの増大と三文字の縮約

[fo-fractions、fo-duality](../papers/sections/flat-one.tex) での分数環の議論は既出の is-goldie と prp-local を劣指数増大の下で使い、完備化後の局所双対は本文で比較した。[vg-ann、vg-end](../papers/sections/vertical-growth.tex) では有限射影分解上のテンソルとHomの評価および二重双対を用いた。[tc-main](../papers/sections/three-cert.tex) は組紐関係に基づく既出の認識とは仮定が異なり、三文字の関係式から直接証明している。量子微分やKoszul複体の縮約に関する一般文献との網羅的比較、新規性の確定は未了である。

[tc-period、tc-unfold](../papers/sections/tc-period.tex) の二色の積の標準表示・最高次トレースによる復元は本稿中で証明した。安定化群の射影には既出の tp-inject を使う。組紐関係や安定化群の有限性は仮定しない。

## 相対完全性と初回障害

[tt-first](../papers/sections/tensor-test.tex) の深さの比較、[rc-base](../papers/sections/relative-cobar.tex) のbar双対の比較は本文で証明した。[rf-flat、rf-open](../papers/sections/relative-flatness.tex) は既出の is-duality、is-goldie、is-concentration の議論を閉点を含む局所基底に移す。Artin–Small–Zhang の generic flatness を通常の両側Noether環へ拡張する主張はしていない。[wb-three](../papers/sections/weight-blocks.tex) は先に因子の全ての非零スライスの階数下界を証明してから既出の BP94 による判定を適用した。これらの結果の新規性は未確定。

## 巡回行列式と量子極限

[cy-trace、cy-rigid](../papers/sections/cyclic-rigidity.tex) の負定値性は級数の係数と留数の比較で本稿内に証明する。cy-exterior と cy-order では既出の cho-factor の必要条件とKoszul複体のEuler式を使い、一般のAS正則代数の指標が外積型であるという外部定理は仮定しない。[cy-jump、cy-profile、cy-second](../papers/sections/positive-jump.tex) は ft-jumps と ft-rank、[cy-square](../papers/sections/square-limit.tex) は sw-stabilizer、cho-quantum と pc-small の一文字因子の場合に基づく。外部の四次元分類への依存はない。特殊次元の重みごとの既存分類との優先関係は網羅的に調査していない。

## 色付きの候補と片側の完全性

[色の出現数と積](../papers/sections/color-forcing.tex) は既出の指標行列式と純色の周期の議論を用いる。一辺での重みの判定の四次元への適用は、nc-p3 [固定版の二重みの窓](https://github.com/uedakazushi/nc-p3/blob/8004066715349b6e5b499d07fa96bd21485eed61/sections/binary_torus_windows.tex) の thm:binary-torus-windows と重複する範囲がある。同定理は全位置で二重み以下の作用を仮定して通常表示やチャートを分類する。cf-edge は一辺の片方での重みから全位置へ移す。こちらの証明にその分類は使わない。[片側の完全性](../papers/sections/color-perfect.tex) では二重次数を固定した両側bar複体のスペクトル列を用いる。一般のAS正則環がcoherentであるという外部入力は使わない。

## 閉軌道での正則性と認識

[fc-four](../papers/sections/four-closure.tex) の $B$ での結論は本稿の等号解析と既出の BP94 の三次元判定を用いる。全 $K_4$ への適用、pc-small の四次元因子、cl-four は下記 NCP3Edges46 の thm:all-as-semistable に依存する。必要なのは純テンソルの不在と両射影のファイバー条件であり、半安定性という結論だけでは足りない。nc-p3 の有限窓等に関する既存の閉極限の結果とは適用域が重なる。全依存の再証明や優先性の主張はしない。[cl-transfer](../papers/sections/closed-recognition.tex) の不変式の計算は既出の Derksen99、DK07alg の ft-quotient での議論を適用。tr-classical の集合族の下界は影の古典的な問題の特別な場合を直接数えた。一般の影の定理の新証明とは主張しない。

## 組紐関係、半単純代数と窓の復元

[br-last、br-period](../papers/sections/braid-compression.tex) は本文の重み判定、半安定な隣接辺の一意性、極分解からの帰結であり、追加の分類定理には依存しない。[bp-edge、bp-count](../papers/sections/braid-period.tex) は有限Weyl行列の基底で積の台を比較しており、置換解の同型分類は仮定しない。[bq-equality](../papers/sections/braid-nonquadratic.tex) は部分トレースで等号と接条件を移す。既存の周期構成や量子情報での射影の評価との関係は未調査。

[bn-mixed](../papers/sections/braid-neighbor.tex) と [sb-rigid](../papers/sections/sharp-braid.tex) でのノルム最小化は既出の AKRS20 と片側の重み計算を使う。組紐関係を満たす代数のKoszul性には外部の分類を仮定せず、各内部次数の対称群表現と挿入空間で直接証明した。入出力は位置ごとに異なる対合を許す。ユニタリな対合型解、構造モノイド、対称群表現による既存の正則性・Koszul性の諸判定と新規性を比較する調査は残る。半単純代数による全半安定隣接軌道の記述と接空間、[窓の反復判定](../papers/sections/braid-window.tex) の主張を切り分けて照合する。

## 切断・色の復元・三次の射影

[cc-four、cc-product](../papers/sections/complementary-cuts.tex) で全標準AS窓に適用する際の入力は NCP3Edges46 の thm:all-as-semistable の辺の条件。テンソルの半安定性だけではこの適用に足りない。[cu-period](../papers/sections/color-uniqueness.tex) の具体例は NCP3Split26 のうち本文 sec:nt-input の分裂積の性質を使用。いずれも外部入力の再証明はしていない。[po-bound](../papers/sections/pencil-overlap.tex) の有限Weyl行列を使う一様評価は本文に証明を置き、展開性の外部定理は用いない。

## 量子点の近傍と一辺による分類

[三次重なりの評価](../papers/sections/quantum-neighbor.tex) の圧縮と部分転置、半安定商の固定点からの復元、[成分・軌道の対応](../papers/sections/quantum-incidence.tex) は本文で計算する。商の計算には既存の ft-quotient、二辺への滑らかさには sw-pair を使う。超平面での閉軌道の判定は px-closed で使うノルム規格化と同じ外部入力を用いた。四次元での全AS窓への適用に限り、ed-four で述べた nc-p3 の辺の定理が必要である。一般次元の結論はこの四次元の分類に依存しない。

## 素商の有限性条件と量子型の延長

[完全加群となる商](../papers/sections/perfect-prime.tex) では下記 Chen–Liu の集中の議論を用い、有限性条件を商に移す変環、左右の分母の比較、[増大次数との関係](../papers/sections/onesided-path.tex) は本文で証明する。[一辺の捩り](../papers/sections/quantum-edge.tex) は双指標による積の変換を、指定した位置以外の基底変更で割った延長集合で行う。既知の量子多項式環どうしの同型判定や捩り操作自体の新規性を主張しない。

## 有限周期と素商の双対、点対応の偏極

2026-12-12 に Chen–Liu v2 の Lemmas 3.3–3.5、Proposition 3.6、Lemma 3.7 と、Amnon Yekutieli–James J. Zhang, [Rings with Auslander dualizing complexes](https://arxiv.org/abs/math/9804005v3) §4 の冒頭と Theorem 4.16、[Homological transcendence degree](https://arxiv.org/abs/math/0412013v2) Lemma 6.3(c) とその証明を照合した。前者は連結次数付き、後者は連結な濾過を仮定する。有限周期の折り畳みに対しては、局所コホモロジーの左右比較、古典商環での両側局所化、二重Extからの集中を本文で証明した。Goldieの定理の必要部分も is-goldie に証明を置く。半素性への道筋は Chen–Liu による。連結な場合や標準の双対・局所化理論の新規性を主張しない。

公開の [nc-p3 の固定版](https://github.com/uedakazushi/nc-p3/tree/d00a30f11ce7a63a7c34effec4998a489aaef5b4/sections) で point_graph_curves.tex の thm:point-graph-curve-degree の偏極と行列式の証明、all_as_semistability.tex の thm:all-as-semistable の仮定と結論、直接の証明を確認。前者の方法を ed-transport で一般化した。ed-four の全正則点への適用は後者を外部入力とし、同研究の分岐・曲面被覆などの全依存は再監査していない。一般の階数仮定下での乗法像による点の復元、余次元二の等号排除、片側の安定性の議論は本文にある。優先権と新規性は未確定。

## 二辺上の変形と中心商

2026-12-12 に The Stacks Project の原文を確認。有限型複素スキームの閉点で [02HX](https://stacks.math.columbia.edu/tag/02HX) (4) の小拡大判定、[07TD](https://stacks.math.columbia.edu/tag/07TD) の滑らかな基底変換と正規化の可換性を使う。[02WW](https://stacks.math.columbia.edu/tag/02WW) はエタール同値関係からの代数空間、[03XX](https://stacks.math.columbia.edu/tag/03XX) はスキーム上の分離的局所準有限代数空間の表現可能性、[03BB](https://stacks.math.columbia.edu/tag/03BB) は有限な単射射の閉埋込み性を与える。二辺への障害の消滅、切片を取る手続、成分認識に十分な計数の選択は本文に置いた。

Zeyu Chen–Silu Liu, [Noetherian Artin–Schelter regular algebras are domains](https://arxiv.org/abs/2612.03454v2), v2 (2026-12-09) の Theorem 1.2、p.2 の両側Noetherの約束、Proposition 3.6 と Lemma 3.7 を確認した。連結次数付きの場合のプレプリントの結果で、任意の有限周期の折り畳みにそのまま適用できない。Lemma 3.7 の加法的階数の方法は既知。本文の ct-semiprime は右大域次元の有限性と右Noether半素な中心商を仮定して、単射包と有限自由分解の跡を用いる。片側条件や増大による十分条件の新規性は未確定。

## 基底を指定した商の計算

[ft-quotient](../papers/sections/flag-transport.tex) で使う不変式環の計算は既知のDerksenの方法である。2026-12-12 に Harm Derksen–Gregor Kemper, [Computing Invariants of Algebraic Group Actions in Arbitrary Characteristic](https://www.math.cit.tum.de/fileadmin/w00ccg/algebra/people/kemper/kemper.reductive.pdf), 著者版 2007-04-11 の p.10 Algorithm 1.7 直前の標数零についての記述、p.11 §1.3 の二組の変数の片側を零にする手順、文献 [1] を確認。正標数の Algorithm 1.7 や正規既約性を要する Algorithm 1.10 は適用していない。Harm Derksen, [Computation of Invariants for Reductive Groups](https://doi.org/10.1006/aima.1998.1787), Adv. Math. 141 (1999), 366–384 の書誌を照合。1999年の原論文全文は取得できていない。本文はここで必要な標数零の錐に対する消去・平均化の証明を含む。四次元への適用は nc-p3 の全AS窓の辺の定理を引き続き仮定する。

## 周期表示、一辺の延長と有限境界

[周期表示の商](../papers/sections/periodic-limits.tex) では、以下で確認済みのノルム判定と同じ極分解の議論、ccr-valuative の後半の曲線選択を使う。特性係数を加えた有限性は、可換な行列の同時三角化・冪零対数の変分と次数付き不変式によって本文で証明した。巡回補正の有限位数化は bc-max の有向接続行列の小行列式評価を再利用する。固定点商や対角対称群の一般論の新規性は主張しない。

[一辺からの復元](../papers/sections/short-window.tex) の三次からの開近傍はKoszul変形原理に属する。必要な有限区間の証明と次数評価を本文で与えた。四次元での既存の二窓からの復元や被約有限域での周期の特殊化と、一辺に固定した有限軌道性、安定域での移動入射の有限不分岐性を区別する。2026-12-12 に nc-p3 固定 [6bdbd874](https://github.com/uedakazushi/nc-p3/blob/6bdbd874cf0b879f55488399285f676ef0315692/sections/four_cycle_quantum_component_germs.tex) の cor:finite-as-graded-fiber-specialization と [有限位数の根についての注意](https://github.com/uedakazushi/nc-p3/blob/6bdbd874cf0b879f55488399285f676ef0315692/research/notes/graded_image_fibers.tex) を照合した。これらの分類結果を一般証明の入力にはしていない。一般定理と五次上界について網羅的な優先権調査は未実施。

## 色付き積の特殊化と既知のKoszul保存

2026-12-12に一次本文を確認。Pascual Jara, Javier López Peña, Dragoş Ştefan, *Koszul pairs and applications*, J. Noncommut. Geom. 11 (2017), no. 4, 1289–1350, [DOI](https://doi.org/10.4171/JNCG/11-4-3)（JLPS17）。[arXiv:1011.4243v3](https://arxiv.org/pdf/1011.4243v3) §4.15, p.25 と Theorem 4.18, p.26 は、可逆なtwisting・entwining mapと整合条件を入力してKoszul pairの積を構成する。刊行版では §5.15, pp.1325–1326、Theorem 5.18, p.1327 へ番号が変わる。本文の引用はarXiv v3と明記する。

Andrew Conner, Peter Goetz, *The Koszul property for graded twisted tensor products*, J. Algebra 513 (2018), 50–90, [DOI](https://doi.org/10.1016/j.jalgebra.2018.07.030)。既存の書誌キーCG17を保持して刊行情報を補った。[arXiv:1708.02514v2](https://arxiv.org/pdf/1708.02514v2) Theorem 1.1, p.3 は二重次数を保つ可逆なtwisting mapによるKoszul保存を既知結果として引用する。§2.1, pp.4–5 の内部積分解の定義では積写像が既にベクトル空間同型であり、Proposition 2.4, p.7 はそこからtwisting mapを一意に復元する。刊行版の個別定理の頁は未確認。

本稿の col-specialization、col-product-closed は、二項係数型Frobenius候補のDVR族で一般点の積分解をKoszulな特殊点へ延ばす。特殊点の積写像の可逆性・純色Frobenius性を入力しないことが上記保存定理との相違である。純色Koszul複体の整なトーション、交換回数の二次評価、ambientの最高幅の完全対合を用いる。同じ一般閉性定理の既出性は今回の限定した調査では確認できておらず、優先権・新規性は未確定。

## 固定点商の有限性と閉軌道極限

2026-12-12に Michael Bate–Haralampos Geranios–Benjamin Martin, *Orbit closures and invariants*, Mathematische Zeitschrift **293** (2019), 1121–1159, [DOI](https://doi.org/10.1007/s00209-019-02228-6)、[arXiv:1604.00924v2](https://arxiv.org/pdf/1604.00924)（`BGM19`）の Theorem 1.1、Proposition 4.1、Remarks 4.2(i),(iii) を一次本文で確認した。標数零の簡約部分群 $H$ は $G$-completely reducible であり、$X^H/\!/N_G(H)\to X/\!/G$ は有限。固定点の正規化群軌道が閉じていることと全群軌道が閉じていることを比較できる。本稿 `ccr-valuative` はこの既知のLuna型有限性を、元の一般軌道を保つ有限拡大後の模型へ適用する。有限性定理・閉軌道比較自体を本研究の成果とはしない。

有限multisectionには The Stacks Project の [01TI](https://stacks.math.columbia.edu/tag/01TI)（準有限部分の開性）、[01TC](https://stacks.math.columbia.edu/tag/01TC)（準有限射と残差体の有限性）、[00IA](https://stacks.math.columbia.edu/tag/00IA)（局所整域を支配する付値環）、[09E8](https://stacks.math.columbia.edu/tag/09E8)（有限分離拡大でのDVRの整閉包と延長）を確認した。曲線の切り出しとReynoldsによる $B^N=\mathcal O$ は本文に証明を置く。

濾過の境界の fb-no-boundary、fb-finite-etale は、色付き積の閉性を既存の色別積分解、純粋な四次元因子の全倍率での閉性、全安定化群 $H_B$ と組み合わせる。純色の対合条件は多安定Koszul境界で自動的に成立する。有限エタール性への移行には Stacks の固有準有限射の有限性を使い、この一般原理自体を新規とはしない。二生成元の純色退化例と二行二列の共役例はAS境界の反例ではない。

共同研究 nc-p3 の [固定mainの `split_regular_limits.tex`](https://github.com/uedakazushi/nc-p3/blob/6bdbd874cf0b879f55488399285f676ef0315692/sections/split_regular_limits.tex)（`NCP3SplitLimits26`）の `thm:split-regular-limits` と証明「分解を保つ群の商への延長」を2026-12-12に確認した。可逆な二平面分解とその閉軌道への流入の族について、中心化群の不変式環の有限性と純成分の体積公式から正則特殊化の閉性を示す既存特殊例である。本稿の任意次元・元の一般軌道を保つ模型という結論と、同稿の射影規格化・可逆性・非閉軌道も許す正則特殊点の制御を区別する。この照合からnc-p3の現行仮定を削減したという結論は得ていない。

## 濾過の指定とエタール射

2026-12-12確認。The Stacks Project の [024T](https://stacks.math.columbia.edu/tag/024T) は不分岐射の切断の開埋込み、[02LC](https://stacks.math.columbia.edu/tag/02LC) は普遍単射なエタール射の開埋込み、[02LS](https://stacks.math.columbia.edu/tag/02LS) は固有かつ有限ファイバーの射の有限性、[02K9](https://stacks.math.columbia.edu/tag/02K9) は有限局所自由射の次数分解に使う。特殊な濾過の境界排除と二項係数の計算は定理28.3の本文による。§29の係数付きの重なりと移動の行列は本文で証明し、§30のClifford表示は順序語とHilbert級数を用いて導出する。全般の先行研究に対する優先権は未確認。

## 行列式比と連結成分の個数

2026-12-12確認。Ivanov–Keus–Vdovin, [Abelian symmetries in multi-Higgs-doublet models](https://arxiv.org/pdf/1112.1660), Theorem 3, §5.1 は多重Higgs模型で実現される有限対角対称性群に最良界 $2^{N-1}$ を与える。二つの根の和を行とする整数行列の評価が共通する。定理27.1では二次関係部分空間と最高次の指標に使い、巡回の等号条件から各固有値を求める。上界の整数行列部分を新規とはしない。Mori–Smithの最高次直線による解釈は下記参照。

Fedorchuk–Isaev, [Stability of associated forms](https://arxiv.org/pdf/1703.00438), Theorem 2.4 は終結式非零の多安定な部分空間について付随形式の多安定性を示す。二次完全交叉という条件だけでこの定理の多安定性の仮定を省けない。補題27.2では文字数の期待値とGram行列を直接使い、位置ごとに独立な群の積の下で示す。一般の代数への移行、固有値の等号分類、成分数とグラフの公式の文献上の新規性は未確定。

## 中心化とPBW変形の使い分け

2026-12-12確認。Braverman–Gaitsgory, [Poincaré–Birkhoff–Witt theorem for quadratic algebras of Koszul type](https://arxiv.org/pdf/hep-th/9411113) §§0.4–0.5 の条件 (I),(J) と主定理は、Koszulな斉次二次代数に対する非斉次二次関係のPBW判定を与える。本稿の一因子では斉次代数が二次PBWなので Bergman の Diamond Lemma で直接検査する。一般のPBW判定やRees構成と、正規直線の復元・因子をまたぐ補正の消去・成分の閉性の降下を区別する。後者の一式と組合せ的下界の優先性は未確認。

共同研究 nc-p3 [量子窓への流入の閉性](https://github.com/uedakazushi/nc-p3/blob/743daa9cb099e03c5804d41a2cd1decea1a7c106/sections/quantum_regular_closure.tex) の `thm:quantum-regular-closure` は四次元の量子窓について、正重みの補正のある場合も正則特殊化で閉じることを既に証明している。`good-order` は純色を任意の大きさの積とし、色ごとのKoszul複体を使って任意次元へ広げる。`filt-limit` と `filt-nerve` は一つの有限次数による判定と全交叉の縮約を導く。

## 閉軌道とホモロジー行列式

2026-12-12確認。Mori–Smith, [m-Koszul Artin-Schelter regular algebras](https://arxiv.org/pdf/1502.06015) Theorem 3.3 は最高次直線の倍率を homological determinant と同定する。Theorem 7.2 の特別な三次元の例外も参照。ここでは通常表示かつKoszulな残りの因子についてこの解釈を用いる。`ht-character` の位数の上界は本稿の指標等式と整数小行列式から得る。三文字の具体的な七語の計算、開閉性、置換による同一視は本文で行う。

Kempf, [Instability in invariant theory](https://arxiv.org/pdf/1807.02890) Theorem 6 は初期原稿の転記版の番号。Améndola–Kohn–Reichenbach–Seigal, [Invariant theory and scaling algorithms for maximum likelihood estimation](https://arxiv.org/pdf/2003.13662) Theorem 2.2 のノルムと閉軌道の判定も参照。`st-flag` と `st-block` では必要な形を複素数上で論証しており、一般の不変式論を本研究の新規結果としない。

共同研究 nc-p3 の [全窓の半安定性](https://github.com/uedakazushi/nc-p3/blob/0e2d26cbf80f8ee4137cfb233964433d96347b04/sections/all_as_semistability.tex) の `lem:relation-fiber-semistability` と `thm:all-as-semistable` を照合。`st-rank` の全幅の切断条件と積に関する同値は本稿で証明し、サイズ四の全正則因子への適用だけは上流の辺の結果を仮定した。非連結性には全四次元窓の半安定性を使わない。以下の孤立例、正則模型の比較と本稿の付値比較の分担も参照。全次元の非連結性と下界の文献上の優先性は未確定。

## 色で分解した代数と量子点を含まない成分

2026-12-12確認。Conner–Goetz, [The Koszul Property for Graded Twisted Tensor Products](https://arxiv.org/pdf/1708.02514) §2 と Theorem 5.3 は通常次数付きの片側条件における二次性とKoszul性の順方向の移行を扱う。Briggs–Witherspoon, [Hochschild cohomology of twisted tensor products](https://arxiv.org/pdf/2005.01087) Theorem 3.1 は有限性仮定下の双指標による二因子の捩れテンソル積のコホモロジー分解を与える。本稿では有限Frobenius候補の積写像から全順序の積を回復し、全始点でのbar検査の同値と、全indexed変形を許す開近傍を扱う。通常表示の既知のKoszul移行自体を新規としない。極大トーラスの共役は Milne, [Algebraic Groups](https://math.ucr.edu/home/baez/qg-fall2016/Milne_iAG.pdf) v2.00, Theorem 18.14 による。

四次元の入力は共同研究 nc-p3、固定commit 5fb0b8a2039ad4fc2948aecd60165376eee8f4bd の [二平面の可逆部](https://github.com/uedakazushi/nc-p3/blob/5fb0b8a2039ad4fc2948aecd60165376eee8f4bd/sections/split_inverse_windows.tex) `thm:split-inverse-regularity`、[孤立六次型](https://github.com/uedakazushi/nc-p3/blob/5fb0b8a2039ad4fc2948aecd60165376eee8f4bd/sections/split_bell_locus.tex) `thm:split-bell-locus` の第三型、[開軌道と通常表示](https://github.com/uedakazushi/nc-p3/blob/5fb0b8a2039ad4fc2948aecd60165376eee8f4bd/sections/isolated_split_component.tex) `thm:isolated-split-component` と `thm:isolated-split-graded-fiber`。必要な仮定は `sec:nt-input` で列挙した。複数の因子の識別には、射影軌道次元59から従う射影安定化群の次元一も使う。一色指定の分解の有限性は同じ二平面の節の `cor:split-finite-unmarking` に先例がある。本稿は一位置の忠実性で全次元の明示上界を与え、四次元の一例から高次元で量子点を含まない成分を作る。四次元の例そのものは同共同研究に帰属する。一般の移送定理と漸近下界の新規性は未確定。

2026-12-12確認。混合関係とその同型判定には上記の孤立例の全射影安定化群が一つのトーラスであることも使う。共同研究 nc-p3 の固定commit [0e2d26c の節](https://github.com/uedakazushi/nc-p3/tree/0e2d26cbf80f8ee4137cfb233964433d96347b04/sections) の `regular_orbit_valuations.tex` の `thm:regular-orbit-valuations`、`pbw_valuative_boundaries.tex` の `thm:pbw-valuative-boundaries` は四次元で経路格子の比較とPBWの極を扱う。本稿の `val-compare`、`val-pbw` は任意の幅 d について級数の極の次数から行列式を比較し、`val-product` は異色交換の付値を全ての順序で評価する。積の閉軌道は同じ四文字のGram計算を使い、ノルムの最小化から本文で証明した。

同じ固定版の `polynomial_window_poisson_components.tex` の `thm:polynomial-poisson-slice`、`thm:polynomial-six-global-components-and-orbit-parameters` を六成分の相異性に使う。Pym [arXiv:1403.6444](https://arxiv.org/abs/1403.6444) §3、Theorem 3.1、式 (12) の六型と例外型の一形式を確認。六成分への共通特殊化と可換な対称性を加えた高次元成分は本文で論証する。完備化の被約性は Stacks [032E](https://stacks.math.columbia.edu/tag/032E)、[07NZ](https://stacks.math.columbia.edu/tag/07NZ)。既存の四次元分類、量子化、可換行列の線型代数そのものの新規性は主張しない。成分の分離と追加成分の文献上の優先性は未確定。

## 行列式点・共通周期・指標

2026-12-12確認。[Pym, §2](https://arxiv.org/pdf/1403.6444) Definitions 2.2, 2.8、Proposition 2.9、Theorem 2.10 は通常gradedのCalabi–Yau変形とPoisson構造の解析的な芽を比較する。[nc-p3 の固定出典](https://github.com/uedakazushi/nc-p3/blob/5e5e964b29f71580a191f655f74327a8cdd9b87b/sections/polynomial_window_poisson_components.tex) `thm:polynomial-poisson-slice` に四次元の全indexed変形での巡回切片と六枝の記述がある。本稿では任意 d≥4 の位置別基底変更を扱い、階数スキームの完備化で直接比較し、接錐と飽和で大域的な同一視を計算する。解析的収束や既存の四次元分類には依存しない。

[Kontsevich, §§4–6、特に §6.4](https://arxiv.org/pdf/q-alg/9709040) のアフィン空間でのグラフ公式の定理を実多項式から複素化し、各Artin商で適用する。量子化の存在は既知である。符号付き巡回は [Bocklandt–Schedler–Wemyss, §2](https://arxiv.org/pdf/0802.0162) と照合し、行列式を固定する符号 (−1)^{d−1} を使う。等次元性は Stacks Project の [07QW](https://stacks.math.columbia.edu/tag/07QW)、[0AW2](https://stacks.math.columbia.edu/tag/0AW2)、[0AW6](https://stacks.math.columbia.edu/tag/0AW6) による。

三文字への帰着には下記 BP94 の開性の適用範囲を使う。[Reyes–Rogalski, Proposition 2.8(3)](https://arxiv.org/pdf/1808.10538) では通常の有理行列Hilbert級数に共通根がない仮定で成長と分母の根を比較している。`cho-factor` はトーラス指標を残し、自明指標での特殊化と大きい素数位数の特殊化を合わせて群環上の一次因子分解を示す。一般次元の共通周期、指標判定、Poisson成分数の漸近下界の優先権は未確認。

## 成分認識と量子多項式環の変形

2026-12-12に [Ingalls 2612.06596](https://arxiv.org/pdf/2612.06596) の Theorem 8.3.1、Remark 8.3.2、Corollaries 8.3.3 と 9.3、Remark 9.4 周辺を確認。通常graded四次元の関係空間で、双対のHilbert列を保つ閉包上のKoszul点から生成点へ移り、共通の開近傍を主張しない議論、稠密部分から成分を得る議論が既にある。共同研究 [nc-p3の大域被覆節](https://github.com/uedakazushi/nc-p3/blob/7a6a99b5d529f2376693e043f58a1d3904f04ae3/sections/global_component_coverage.tex)の `prop:as-components-generic-points`、`thm:constructible-cover-finite-certificate`、`cor:period-one-component-finite-certificate` にも四次元indexedでの生成点・有限排除がある。本稿は任意dのリストの必要十分条件、交叉成分の安定化、連結分割の認証量、混標数の特殊点の利用を一つの方法にまとめた。位相的原理の新規性は主張しない。

Mykola Matviichuk, Brent Pym, Travis Schedler, [Creating quantum projective spaces by deforming q-symmetric algebras](https://arxiv.org/pdf/2411.10425), arXiv:2411.10425（MPS24）。§1の成分についての説明とTheorem A、§2 Lemma 2.5 と (2.1)、Lemmas 2.8–2.9 を確認。通常gradedで非負位置の文字が全て1という重み条件、対角twist、一般性を課した非トーリック方向の同時変形は既知。本稿は始点ごとの関係の差分で共通値を許し、支持分離の場合にトーリック母数との積の方程式を全indexed候補の完備局所環として与える。二次補正のない通常graded族を新作と主張せず、同論文の全変形計算を再検証したとも、一般性条件の包含を証明したとも扱わない。四次元の成分・交叉のアフィン次元61,63,60と積の方程式は、[nc-p3の量子点の局所環](https://github.com/uedakazushi/nc-p3/blob/7a6a99b5d529f2376693e043f58a1d3904f04ae3/sections/four_cycle_quantum_component_germs.tex) の既存定理 `thm:quantum-simple-wall-full-germ` と一致する。ここでは任意dに拡張し、d≥5で現れる二種類の大域成分を区別した。成分数下界の記録更新、定式化の優先権は未確認。

Matviichuk–Pym–Schedler, [A local Torelli theorem for log symplectic manifolds](https://arxiv.org/pdf/2010.08692) Proposition 5.16 は偶数次元射影空間の smoothing diagram の辺が道と閉路に分解すること等を述べる。[MPS24](https://arxiv.org/pdf/2411.10425) §1.1、Definition 4.6、Theorems 5.4, 5.13, 6.2 の記述を確認した。既に量子射影空間の多数の成分の記述、量子 P⁴ での下界40、所定の一般性での道からの平坦な濾過変形とそのKoszul性がある。本稿の `qc-identification` と `qc-many` は任意の位置別基底変更に関する枝の同一視と交叉、任意長の道における指定の復元、行列式点を通る成分数の漸近下界を扱う。通常gradedの成分数からの移送はしていない。道の変形の構成自体の新規性を主張しない。二平方の干渉は通常graded側の一般性を仮定しない計算であり、同時変形定理への反例とは扱わない。漸近下界・半群判定の既出性は未確定。

完備局所環同型からのétale性は [Stacks Lemma 41.11.3](https://stacks.math.columbia.edu/tag/0257)、開写像性は [Lemma 29.26.10](https://stacks.math.columbia.edu/tag/01UA) の一次本文を確認した。有限型複素スキームの閉点に用いる。

## 超平面と七次認識

2026-12-12 に Bondal–Polishchuk の英語本文（下記）の p.254、Theorem 7.4直後の系、Theorem 7.6、Lemma 7.7 と pp.255–256 の非幾何学的場合の議論を再確認した。三次元の幾何学性判定は既知。彼らの非幾何学的な四標準形の数値を上限の入力にしない。ここでは C の一周期性を先に導き、三次元の退化を直接扱う。

Natalia Iyudu and Stanislav Shkarin, *Potential algebras with few generators*, Glasgow Math. J. 62 (2020), S28–S76, [DOI](https://doi.org/10.1017/S0017089520000233), [arXiv:1806.06829](https://arxiv.org/abs/1806.06829)。[出版本文](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CBB38AE7F7A44C9E596680820EF3B8D3/S0017089520000233a.pdf/potential_algebras_with_few_generators.pdf) の Theorem 1.7 表 P9 と Remark 7.1 を確認。P9 の関係、Hilbert 級数、proper だが非 Koszul という結論は既知。表で x を x−y−z に替え yz=0 を使えば本文 `ihp-pnine`。同表の番号は出版版による。本稿は P9 自体の分類を新規とせず、その上の六係数の斉次中心拡大の七次元数、indexed の超平面への適用と最適性を扱う。この組合せ、最適次数、七次で初めて脱落する五係数族のindexed同型類の既出性は未確定。

## 四次認識の先行研究との比較

2026-12-12 に [Hu–Mori, arXiv:2302.04446](https://arxiv.org/pdf/2302.04446) の Definition 2.6 と Theorem 3.28 を再確認した。可換CIに対するClifford双対の使用は既知であり、`ccir-main` はここから更に二次二方向を任意に切った商の認識を扱う。既存の中心列を入力する定理から、この追加二切断の正規性や自由商反例は出ない。四次元AS正則代数・graded skew Clifford・三次元正則代数の正規拡大・非Koszul Frobenius例を対象とする限定検索では同一の必要十分条件を同定していない。既出性は未確定。特に `ccir-hyperplane` の核の自動性と、既に正規な一次元を仮定する拡大定理との照合を継続する。

## 相対Noether性・一般平坦性とClifford認識

M. Artin, L. W. Small, J. J. Zhang, *Generic Flatness for Strongly Noetherian Algebras*, Journal of Algebra 221 (1999), no.2, 579–610, [DOI:10.1006/jabr.1999.7997](https://doi.org/10.1006/jabr.1999.7997)（`ASZGeneric99`）。既存のAjitabh–Smith–Zhangのキー`ASZ99`と区別する。2026-12-12に出版社一次本文のTheorem0.1（p.580）、Theorem0.2（p.581）、Proposition2.2（p.586）、Lemma3.3（p.593）を確認した。有限型体上の基底は同論文のadmissibleという仮定を満たす。Theorem0.1は基底上strongly right Noetherianな代数の有限右加群のgeneric flatnessを与える。Proposition2.2は有限被約局所閉層別化への移行を扱う。Lemma3.3は通常の右Noether加群の基底torsionを一つの係数で消せることと、Dedekind域上のtorsion-freeとflatの同値を与える。

本稿 `thm:sno-koszul-open` はこれらの入力と既存の `lem:homology-generation-cutoff` を組み合わせる系である。曲線版 `kho-curve-openness` ではstrongを不要にできる。一般平坦性そのものやDedekind域上の議論を新結果と扱わず、組合せの独立新規性も未確認とする。元の基底で全次数flatを入力せず有限層へ分ける点と、数値cutoffを与えない点を明示する。

The Stacks Project, [Lemma10.51.4, Tag00IP](https://stacks.math.columbia.edu/tag/00IP)（`StacksKrullIntersection`）を2026-12-12に確認した。Noether局所環上の有限加群に対するKrull intersectionを `lem:sno-stalk-noetherian` の各内部次数に用いる。無限次元代数全体へ有限加群の定理を直接適用する証明ではない。

McCullough–Seceleanu, arXiv:2004.10237v2, Theorem5.1（PDF pp.10–12）を再確認した。係数αが二本の二次関係に線形に現れること、RのHilbert列(1,6,8)、idealizationのHilbert列(1,14,14,1)、整数α≥2で最初のα段だけ線型になることを一次本文で照合した。本稿 `prop:sno-ms-curve-nonnoetherian` はαを変数にした有限自由な一曲線族と、上の曲線開性定理の対偶から、二次性を満たす任意の非空開上で相対双対が右Noetherでないことを導く。既知の非Koszul例や無限遅延を新発見と扱わない。14641型への反例ではなく、特定fiberのNoether性も結論しない。

Hu–Mori, *Clifford quadratic complete intersections*, arXiv:2302.04446v3, Theorem1.3/3.28と中心正則列を含む定義を2026-12-12に再読した。可換二次完全交叉の双対をClifford代数として扱うことは既知である。本稿 `cfr-ci-central-intersection-recognition` は、そのClifford表示・自由基底を自己完結に確認した上で、四次のFrobenius条件から第二切断の正則正規性を回復する。量子外積代数自体も既知であり、`cfr-independent-center-recognition` の焦点は四直線cycleの全候補の認識と正規構造の強制にある。これらの認識命題の既出性は未確認である。

## 二重二次曲線の全束列・双対構造と有限認識

Dave Bayer and David Eisenbud, *Ribbons and their canonical embeddings*, Transactions of the American Mathematical Society 347 (1995), no. 3, 719–756。[著者公開本文](https://www.math.columbia.edu/~bayer/papers/Ribbons_BE95.pdf)のTheorem 1.2（PDF p.8）、Proposition 4.1（PDF p.22）と§4の束の貼合せを直接確認した。ribbonの平方零拡大をExt¹(Ω_C,J)で記述し、P¹上のPicard群を計算する。C=P¹、J=O(−2)ではExt¹=H¹(O)=0、H¹(J)=Cなので、抽象的にはsplitで制限次数を固定した束は加法一母数となる。これらの幾何自体は既知結果であり、本稿`rdp-split-ribbon`は必要な特殊化とČech座標を記す。

本稿`rdp-section-presentation`と`rdp-dual-pbw`は、その束列をλᵢで表し、dᵢ=(λᵢ₊₁−λᵢ)/2に対する八関係と双対の全PBW基底を明示する。十二の重なりは独立な隣接係数でも解消する。`rdp-canonical-lift`の標準六関係模型では、三次元数20/16と差分一定による必要十分条件を直接証明する。任意の六次元関係空間の認識を既知定理の帰結としてはいない。

Lieven Le Bruyn and S. P. Smith, *Homogenized sl(2)*, Proceedings of the American Mathematical Society 118 (1993), no. 3, 725–730。[著者公開本文](https://sites.math.washington.edu/~smith/Research/Homog-sl2.pdf)の§2冒頭（印刷p.727、PDF p.4）で、中央のtと関係ef−fe=Ht、He−eH=2et、Hf−fH=−2ft、Hilbert級数(1−t)⁻⁴、Auslander regular dimension4等、および中心C[Ω,t]を確認した。本稿の一定d≠0の模型は(e,f,H,t)=(x,−z,−2y,dw)によりこの代数そのものに一致し、文献のCasimir Ω=H²+2ef+2feは本稿q=xz+zx−2y²の−2倍である。従って定常AS模型の存在・正則性・代数族を新発見と扱わない。本稿では任意の位置依存列での三次欠損を扱い、AS性の証明もPBWと有限双対の完全対合により自己完結に示す。

Roberto Martínez-Villa, *The homogenised enveloping algebra of the Lie algebra sl(2,C)*, Glasgow Mathematical Journal 56 (2014), 551–568（`MV14`）。[DOI:10.1017/S0017089514000032](https://doi.org/10.1017/S0017089514000032)の[出版本文](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1ACBD8C5481894FDCFAF990D59069E74/S0017089514000032a.pdf/the-homogenised-enveloping-algebra-of-the-lie-algebra-s2.pdf)、§2の印刷pp.554–555を2026-12-12に確認した。四変数の二次PBW・Koszul性・大域次元4、有限双対の十関係と外積三変数部分C!に対する分解B!=C!⊕C!zを明示する。本稿d≠0のh切断の標準模型と一致する既知結果である。固定したこの模型の性質から任意のD_d/(F)の正規性・Koszul性や低次数認識は従わない。混合正例`rnc-mixed-positive-family`は次数一中心零によりこの模型とgraded同型でないが、既知の他のAS4族に含まれる可能性を排除しておらず、その文献照合と新規性は未確定である。

`rdo-prime-normal-obstruction`と`rdo-exact-center`は、一定dの普遍双対が全中心C[Y²,W²]上自由階数16の素環であることを、明示的Clifford行列から証明する。普通の正規冪零元の全次数での不在、d=0のindexed正規一次対、平方零二矢の積と右零化子が両側でない例を認識法の障害へ用いる。Clifford代数の一般論と素環の一般原理は既知であり、この具体的な認識問題への適用の既出性は未確認である。二切断後の有限Frobenius商を排除した定理とは解釈しない。

**graded skew Clifford認識の訂正。** Cassidy–Vancliffの2010年論文Theorem 4.2は、既に得たgraded skew Clifford表示に対応する二次式系のnormalizing性とbase-point-free性による認識である。[2014年訂正本文](https://bpb-us-e1.wpmucdn.com/websites.uta.edu/dist/0/5123/files/2022/10/scliff-cor.pdf)、*JLMS* 90(2), 631–636、[DOI:10.1112/jlms/jdu030](https://doi.org/10.1112/jlms/jdu030)のDefinitions 1–2、Proposition 10、Corollary 11を確認した。base pointにはfat point moduleも含める必要があり、四変数では点スキームの空性だけでは足りない。有限次元性との同値にはnormalizing列の仮定がある。この結果から、任意のribbon持上げがその表示・正規列を持つとは結論しない。既存のordinary Clifford Theorem 1.1の適用は別のもので、今回の訂正により取り消す内容はない。

nc-p3公開固定版9d0c3a58092f11f13641efa5d7ac1c0718b1fc42の[既存ribbon定理](https://github.com/uedakazushi/nc-p3/blob/9d0c3a58092f11f13641efa5d7ac1c0718b1fc42/sections/ribbon_and_graph_recognition.tex)、`thm:conic-ribbon-as`と`computations/verify_ribbon_trace.py`も読解した。split/Picard群、交互二束列のKoszul性、基点自由鉛筆からのAS構成は対象側で既に持つ。本稿の任意束列の明示双対・切断前の障害・以下の通常graded認識とは、構成の向きと適用範囲を区別する。対象の鉛筆層の認証は保持し、その全依存・全分類の監査を済ませたとはしない。

### Hu–MoriとHe–Ye：Clifford完全交叉・変形の適用範囲

Haigang Hu and Izuru Mori, *Clifford quadratic complete intersections*, Mathematische Zeitschrift 308 (2024), article 30（`HM24`）。[出版社](https://link.springer.com/article/10.1007/s00209-024-03575-9)で書誌を確認し、[arXiv:2302.04446v3](https://arxiv.org/pdf/2302.04446v3)のDefinition 2.6、Proposition 3.23、Remark 3.27、Theorem 3.28を直接読解した。Theorem 3.28は、n変数・長さrのClifford二次完全交叉と、n変数・長さn−rの可換二次完全交叉を二次双対で対応させる。前者は、Noether・AS正則でHilbert級数(1−t)⁻ⁿのClifford ambientを、**そのambientの中心に最初から属する**二次正則列で割るという定義である。Remark 3.27は、各先行切断後に初めて中心となる逐次中心列との違いを明記する。Proposition 3.23の独立な中心二次元の正則性も、正則Clifford ambientへの主張であり、任意の商へ移さない。

この双対性から、可換二重二次曲線S₀=C[x,y,z,w]/(w²,xz−y²)の双対D₀自体は既知のClifford二次完全交叉に属する。d≠0ではD_dの双対S(d)が非可換なので、同じ対応をD_dに適用する仮定が満たされない。一方、S₀に二次式を加えた有限可換完全交叉Fから得る全射は **F!→D₀** であり、本稿の **A→S₀とD₀→E=A!** という認識とは向きが異なる。一般のsection algebra Sから有限商Fを取って双対化する場合も同様である。逐次中心性を区別する具体例はD₀/(h,s−XY)：hを殺した後ではs−XYが中心正則だが、商にはW²=XY≠0が残る。本稿の直接PBW証明で得るこの商は、HM24のCorollary 3.24がいう長さnの同一ambient中心切断の唯一の商である外積代数とは異なる。

Ji-Wei He and Yu Ye, *Clifford deformations of Koszul Frobenius algebras and noncommutative quadrics*, Algebra Colloquium 31 (2024), 63–82（`HY24`）。出版情報はHM24の出版社掲載文献と照合し、[arXiv:1905.04699v2](https://arxiv.org/pdf/1905.04699v2)のDefinition 2.1、Proposition 2.2、Lemma 2.8、Lemma 3.3を直接確認した。出発点E=T(V)/(R)には**KoszulかつFrobenius**を仮定し、(θ⊗1−1⊗θ)(V⊗R∩R⊗V)=0を満たすθ:R→kから定数項PBW変形E(θ)を作る。その随伴次数代数はEで、Frobenius対合も濾過を通じて持ち上がる。θと双対の中心二次元の対応はLemma 2.8である。これはZ/2次数を持つ濾過変形の理論であり、任意の次数付きFrobenius商のKoszul性を導く定理ではない。

### 本稿の四次認識と既知模型の区別

差分零の`rfc-center-rank-bound`と非零差分の`rnc-center-rank-bound`は、任意の二次二切断で四次までの次元14641と完全対合から中心二次像の階数を一以下に抑える。`rcc-central-line-recognition`と`rnc-central-line-recognition`の逐次正則正規列の回復を合わせ、`rnc-all-stationary-lifts-recognition`は全一定差分の通常graded六関係持上げを四次までで認識する。`rnc-locally-closed-as-locus`はA¹×Gr(2,8)上の有効局所閉性を与える。E₅=0は入力せず帰結とする。Clifford理論、正規切断のKoszul降下、Koszul–Frobenius対応は既知原理として使い、中心像制限と全二切断の認識は本文で証明する。任意indexed・非定常持上げは未解決で、幅4の最適性・全同型分類・具体的な新規性は未確定である。

`rcc-complete-h-cut`が扱うh=Y²を殺す許容枝は、標識を忘れると既知模型へ帰着する。d≠0ではu=0であり、primalのx,y,zをそれぞれ(p/d)w、(q/2d)w、(r/d)wだけ平行移動すると、既知の斉次化U(sl₂)となる。d=0では、u=v=0は四変数多項式環、u=0かつv≠0は第一Weyl代数の斉次化と一変数多項式環のテンソル積である。u≠0ならu=(1,0,0)へ正規化してτ=r=0となり、y−pw,z−qwが中心なのでJordan平面と二変数多項式環のテンソル積を得る。これらは本稿の関係式の座標変換による同定であり、新しいAS代数族の発見とは扱わない。この模型への帰着はh切断の枝だけのもので、他の中心直線を含む全持上げの同型分類ではない。

## Ajitabh–Smith–Zhang (1999)：正規正則元とReesの補題

K. Ajitabh, S. P. Smith, J. J. Zhang, *Injective resolutions of some regular rings*, Journal of Pure and Applied Algebra 140 (1999), 1–21。著者公開の[一次本文](https://sites.math.washington.edu/~smith/Research/ASZ2.pdf) p.5、Lemmas 1.1–1.2を確認した。正規正則元による商に対する変環スペクトル系列、Extの一段移動、正規化自己同型による捩りを扱う。文献全体のNoether仮定を黙って外して引用せず、本稿 `snr-normal-depth-two` は必要なHom/Ext¹消滅を長さ一の自由分解から直接証明する。

`snr-sequential-recognition` の寄与は、この既知原理を二次正規列の低次数の三角混合核と結び、二段の幅1正規性だけから全正則性と四次元AS性を回復する点にある。正規化作用の共通性・有限位数、第二の元のambient正規性を仮定しない。Jordan平面の例自体は既知のOre構成であり新しいAS代数族とは扱わない。この有限入力の正確な定式化の新規性は未確定である。

四重直線族のPicard作用による二段シフト同型域、正規性を仮定しない全AS持上げの対角存在域、および三成分巡回の明示非境界cycleは本文で直接証明する。四重直線の全持上げの現行認識は次項にまとめる。これらの正確な族・cycleが先行研究にないことの確認は未完である。後者のH₃,₅は右Koszul複体のホモロジーであり、Tor群と追加同定した先行結果として引用しない。

## 四重直線の全持上げの有限認識・Ore表示・同型分類

[fourfold-dual-frobenius.tex](../papers/sections/fourfold-dual-frobenius.tex) の `fdf-frobenius-binary-rank` は、S(δ)の双対の任意の二次二切断が146410型Frobeniusなら、純二変数関係が全位置で一本となることを証明する。切断の正規性と表示の周期性は要求しない。二つの平方零一次族W,Zの積η=WZ、完全な中間次数対合、ηの零化子商、一次元矢の商が与える二次性と有限性の矛盾、混合二次対合を用いる。これらは本稿内の直接証明であり、一般のAS代数の整域性や、別研究の未監査の全分類を入力しない。`fdf-binary-nondegenerate` は唯一の二生成元関係の係数行列の非退化性も与える。

[fourfold-frobenius-pbw.tex](../papers/sections/fourfold-frobenius-pbw.tex) は、この階数結論を `fbr-rank-five-rigidity` の非周期三次剛性へ接続する。六つの先頭語に対する四つの重なりとA₃=20から全次数PBW性を得る段階は、Bergman78 Theorem 1.2と線型圏版§9.4の具体的適用である。二次Gröbner基底からのKoszul性も既知のPBW原理であり、本文では有限な内部次数のbar濾過でindexed版を説明する。Koszul双対のFrobenius性からAS性への移行はLPWZ08 Corollary D・§9.3との関係を明記し、多項式増大はPBW Hilbert級数から別に示す。これらの既知原理自体を新規成果としない。

この結果、六関係Rᵢ⊂Qᵢという四重直線商を持つ全候補上で、AS性と双対146410型Frobenius性が同値となる（`ffp-finite-frobenius-as`）。任意両側列δについてAS持上げが存在することとδᵢが一定であることも同値である（`ffp-complete-lift-locus`）。固定有限周期の入力ではEの幅0,…,5と最高次数対合だけで認識できるが、幅5の最適性や一般四次元候補への同じ認識幅は主張しない。正規二切断を使う `fdno-complete-normal-lift-locus` と、一次零積を導く `fdno-linear-zero-divisor-obstruction` は有効な別証明・中間障害として保持する。正規切断側の双対化には下記Goetz §3に対応する `snr-dual-normal-cut` を使うが、新しい全候補のFrobenius証明ではこの正規性を必要としない。

[fourfold-lift-isomorphisms.tex](../papers/sections/fourfold-lift-isomorphisms.tex) の `fli-all-fourfold-lifts-one-period` は、非退化な二生成元関係と三次剛性から、全AS持上げが通常graded代数のZ代数にindexed同型となることを示す。対称関係の場合には混合導分を明示した内的導分で消し、位置別の符号で交代係数を一周期化する。外部のtwist分類定理を仮定しない。明示族A(d,η)については左点集合から二生成元部分を回復し、混合shearを消して任意のindexed同型を尽くす。`fli-indexed-classification` と `fli-graded-classification` は、非零母数の不変量[d²:η²]と原点に対応する一つの同型類により、この族のindexed同型類と一周期模型の通常graded同型類をそれぞれP¹(ℂ)⊔{*}として記述する。これは同型類集合の分類であり、moduli scheme・stackの同値でも、全持上げの同型分類でもない。指定した商写像を恒等で固定する場合と、核だけを保つ場合も区別する。

非周期な三次剛性、対称関係でだけ残る交代補正、交代AS族と正規正則列の証明も保持する。全候補の有限認識、全持上げの存在域・一周期化、明示族の同型分類という正確な組合せについて、同一の既出結果の有無と新規性は未確認である。先行研究調査の完了や優先権の確定を意味しない。


### Zhang–Zhang (2009)：double extensionの既知構造定理

James J. Zhang and Jun Zhang, *Double extension regular algebras of type (14641)*, Journal of Algebra 322 (2009), no.2, 373–409, DOI [10.1016/j.jalgebra.2009.03.041](https://doi.org/10.1016/j.jalgebra.2009.03.041)、[arXiv:0712.2550v1](https://arxiv.org/pdf/0712.2550)。Theorem 0.1(a)(b)（PDF p.2）とDefinition 1.3（pp.4–5）を直接確認した。二次元AS正則代数のdouble extensionで四つの次数1元によって生成されるconnected graded代数は、strongly noetherian・Auslander regular・Cohen–Macaulayなdomainで14641型Koszulとなる。本稿の全持上げの一周期模型は左右PBW基底と双方向の混合式からdouble extensionであり、この既知定理を正確に適用する（`fcf-all-iterated-ore`）。任意のiterated Ore代数を条件なしにdouble extensionと呼んでいるのではない。

同論文の26族はtrimmed dataと一部の非Ore型の分類であり、一般のtailや導分を含む全double extensionの同型類を分類したものではない（Theorem 0.1(c)とIntroduction）。今回の対称境界の全indexed同型や可換階数2のκ²分類は、その一覧から引用せず直接証明する。二次元量子平面・Jordan平面やその導分の一般理論自体は既知であり、新しい代数族の発見を主張しない。

### nc-p3の並行結果との固定出典比較

[main1681f359](https://github.com/uedakazushi/nc-p3/tree/1681f35995d5d6b9c506080816a6731b89d7a8d4)、`sections/global_component_coverage.tex` の `thm:fourfold-line-cubic-recognition` は、任意両側列δと六関係R⊂Qに対し、純二変数関係一本・非退化・三次元数20とAS性の同値、固定周期での局所閉性を証明する。必要性には本稿の固定v0.29の双対階数定理、十分性にはPBW Rees変形と対合の開性を用いる。今回、定理文と全証明を確認した。本稿 `fcf-cubic-as-recognition` は同じ判定へ全Ore模型から至る独立証明であり、新しくnc-p3で発見した適用として報告しない。同じ固定版の `thm:fourfold-nonsymmetric-quantum-stratum` もδ=0・六母数chart・量子/Jordan分類と量子成分所属を保持する。本稿はその成分分類やas4入力を依存に持たず、全indexed自己同型を直接計算する。量子成分への所属を本稿の独立な新成果に数えない。

対称型CのA¹⊔四点、選んだ一周期Bのgraded類A¹⊔六点、可換階数0/2の全族内同型、全Ore表示による認識の正確な組合せについて新規性は未確定である。既知原理・並行結果・本稿の独立証明を分け、全rank1同型と枝間重複は本稿の後続三節で解決するが、それらの新規性は別に照合する。

### Casas–Ladra–Omirov–Rozikov (2014)：導分単独は既知のevolution algebra分類

J. M. Casas, M. Ladra, B. A. Omirov, U. A. Rozikov, *On Evolution Algebras*, Algebra Colloquium 21(2) (2014), 331–342, DOI [10.1142/S1005386714000285](https://doi.org/10.1142/S1005386714000285)。[出版版一次PDF](https://www.math.uci.edu/~brusso/Onevolutionalgebras.pdf) p.337, Theorem 4.1と証明を確認した。D(x)=ax²+by²,D(y)=cx²+dy²を双対化した可換積はe₁e₂=0となり、二次元evolution algebraである。wの尺度はUの尺度へ吸収でき、D単独の同型条件は同論文の代数同型に一致する。r=1の四型はE₁–E₄、r=2の型IはE₅、型II/IIIはE₆の非零/零母数に対応する。出版版はE₆の母数a₄=0を含む。arXiv v1の境界条件と区別し、本稿の根拠には出版版を用いる。

導分単独の表は既知として引用し、安定化群が曲率商Sym²U/D(U)に及ぼす作用と全indexed同型への移行を本稿で証明する。`fcr1-image-two-forms`、`fcr1-image-one-forms`の導分部分を新規な分類とは扱わない。曲率軌道・indexed剛性・全表示統合についても、関連する全Ore型分類との新規性の網羅的な確認は未完である。

### Sierra (2011)：indexed同型とZhang twist

Susan J. Sierra, *G-algebras, Twistings, and Equivalences of Graded Categories*, Algebras and Representation Theory 14(2) (2011), 377–390, DOI [10.1007/s10468-009-9193-y](https://doi.org/10.1007/s10468-009-9193-y)。[著者所属機関の一次PDF](https://www.pure.ed.ac.uk/ws/portalfiles/portal/16723581/G_algebras_twistings_and_equivalences_of_graded_categories.pdf)のTheorem 1.2 = Corollary 4.4を確認した。通常graded代数A,Bについてassociated Z-algebrasの添字保持同型はZhang twistに同値である。本稿 `fri-indexed-graded-rigidity` は平方値域を持つ微分Ore族においてその同型がcᵢgとなることを追加証明する。一般のtwist対応自体を新規とせず、通常graded同型との一致を一般族へ拡張しない。

### Lozano–Vancliff (2026)：微分Ore模型の点スキーム

José E. Lozano, Michaela Vancliff, *The point scheme of quadratic algebras that are Ore extensions of a twist of the polynomial ring*, Beiträge zur Algebra und Geometrie (2026), published 23 September 2026, DOI [10.1007/s13366-026-00867-5](https://doi.org/10.1007/s13366-026-00867-5)。[出版者の一次全文](https://link.springer.com/article/10.1007/s13366-026-00867-5)のTheorem 3.10、Corollary 3.11、Theorem 4.1および§4のgᵢⱼを確認した。R=Sym(V)のautomorphism twist、可逆σ、次数1のσ-derivationによるOre拡大では双線型関係スキームは点スキームの自己同型graphで、点スキームは指定三次式gᵢⱼの零スキームとなる。今回n=3、τ=σ=id、[h,w]=D(h)を入れるとxQ−yP、xF−zP、yF−zQを得る。この式は閉点だけでなくスキームとして既知定理の直接の特殊化である。本稿の内在的旗・Euler補正排除・曲率軌道・枝分離は同定理に含まれるとは主張しない。

## Etingof (2016)：中心の付値とPoisson障害

Pavel Etingof, *A PI degree theorem for quantum deformations*, Journal of Algebra 466 (2016), 308–313. DOI: [10.1016/j.jalgebra.2016.07.026](https://doi.org/10.1016/j.jalgebra.2016.07.026)、[arXiv:1602.06480](https://arxiv.org/abs/1602.06480)、[一次本文](https://arxiv.org/pdf/1602.06480)。

Theorem 2.1とその証明、Lemma 2.2、Theorem 3.1の本文を確認した。標数零の可換な体・整域のPI形式変形を扱い、中心係数の付値をそろえた関係式の還元と、代数拡大上の導分の消滅を用いる。本稿の特殊fiberは非可換なので、この定理をそのまま引用して非PI性を結論しない。`cfo-poisson-excludes-central-finiteness` は、中心正則列を持つAS特殊fiberを分数体上で半単純化し、形式Ore局所化の各blockに同じ付値原理を適用する自足的な証明である。結論を一般fiberの中心上非有限性に限定する。この半単純特殊fiber版と具体的indexed族について、同形の先行定理がないことまでは確認していない。

## Davies (2016)：Klein捩り後の楕円商

Andrew Davies, *Cocycle twists of 4-dimensional Sklyanin algebras*, [arXiv:1512.05717v2](https://arxiv.org/abs/1512.05717v2)、[一次本文](https://arxiv.org/pdf/1512.05717v2)。

§3 と Theorems 1.3、1.4 も照合。Sklyanin 代数の捩りに20個の点加群と重複度2のfat pointがあり、点加群を持たないという結論は楕円商の捩りについてである。[ft-example、ft-minimal](../papers/sections/flag-twist.tex) の比較点は、AS正則代数自体での最終次元の整除性、最小の段差、その非有界性である。捩りによるKoszul性の保存自体の新規性を主張しない。点加群がない正則代数とこの成分の先行例の網羅的調査は残る。

§§4–5、特にHypotheses 4.1、Lemma 5.2、Theorems 5.5・5.13の本文を確認した。通常gradedの四次元Sklyanin代数とKlein cocycle捩りについて、二つの中心二次元の正則列による商、Koszul性、無限位数仮定の下での点加群の不存在を扱う。本稿の同補完indexed族は同論文の代数と同定済みではない。`knp-twisted-point-curve` の空の点スキームと捩り後の楕円グラフは本repoで直接計算した結果であり、商全体の切断代数としての同定・Koszul性をDaviesの結果から移してはいない。

二変数の同補完族も、Daviesの通常graded族と同定したものではない。`biv-complete-as-locus` は、指定した標識付きindexed入力族の全入力域でAS性と増大を判定し、AS locusを直線25u−28=0と明示的な四孤立点の補集合として決定する。九直線の外、七本の節点境界の交点外全域、五つの正の交点を独立に認証し、残る直線と四点では自由cornerによる指数増大を証明した。`biv-optimal-cutoff` はこの族の14641型Frobenius候補上で右A-Koszul複体の最適な一様内部次数cutoffが7であることを与える。`biv-nonprincipal-open` は候補領域上のAS locusが一つの正則函数の非消滅集合ではなく、明示的な二つの基本開集合で覆われることを示す。

この全域判定は明示的な標識付き二係数族の内部での結果であり、全AS正則代数の同型類分類や、二変数の全パラメータ間の同型分離を主張しない。軌道接商での二方向の独立性は証明したが、既知族との重複、全同型分離、新規性は未確定である。低次数単射性を除いた二正規元認識と四次minorだけのグラフ認識も本文内の独立した証明であり、これらの定式化の初出は確定していない。

## Hernández Ruipérez–López Martín–Sánchez Gómez–Tejero Prieto (2009)：非被約種数一曲線の半安定性保存

Daniel Hernández Ruipérez, Ana Cristina López Martín, Darío Sánchez Gómez, Carlos Tejero Prieto, *Moduli Spaces of Semistable Sheaves on Singular Genus 1 Curves*, International Mathematics Research Notices 2009(23) (2009), 4428–4462. [DOI:10.1093/imrn/rnp094](https://doi.org/10.1093/imrn/rnp094)、[arXiv:0806.2034v2](https://arxiv.org/abs/0806.2034v2)、[一次本文](https://arxiv.org/pdf/0806.2034)、[著者公開本文](https://diarium.usal.es/anacris/files/2012/03/Moduli-Spaces-of-Semistable-Sheaves-on-Singular-Genus-One-Curves.pdf)。2026-12-11に一次本文の下記箇所を確認し、出版情報を[出版社の頁](https://academic.oup.com/imrn/article-abstract/2009/23/4428/751022)と照合した。arXiv v2は2009-06-03の最終版であり、PDFの自動再生成日を出版年と混同しない。

- **全体規約（arXiv p.3）とProposition 1.3（pp.4–5）**：基礎体は標数零の代数閉体。射影Gorenstein曲線、h¹(O)=1、自明な双対化層を仮定し、対角イデアルIΔを核とするFourier–Mukai変換Φが導来自己同値である。被約性・既約性は要求しない。§1.3（p.13）では非被約・非既約のfiberも許すことを明記している。
- **Proposition 1.9、式(1.1)・(1.2)（pp.7–8）**：定義三角Φ(F)→RΓ(F)⊗O→Fと、P_F(t)=at+bに対するP_Φ(F)(t)=(bh−a)t−bを与える。hは固定polarizationの次数である。
- **Proposition 1.13（p.8）**：固定polarization Hに関してSimpson半安定な純1次元層Fは、μ_H(F)>1/hのとき、かつそのときに限りWIT₀である。ここでμ_H=b/aであり、通常のrank当たりの次数と混同しない。
- **Theorem 1.20（pp.10–11）**：Φとその逆向きの変換はHに関するSimpson半安定性を保存する。Corollary 1.21の安定性保存までは本稿の一様な証明に必要ない。
- **Remark 1.17とその直前の例（p.10）**：二成分節点cycle上の多重次数(2,−2)の直線束により、任意のtensorは半安定性を保存しないことを示す。異なる成分次数の束列に、固定polarizationの保存定理を無条件に反復してはいけない。

本稿 [共通数値類の一様な切断証明書](../papers/sections/uniform-elliptic-certificates.tex) は、h⁰(O)=h¹(O)=1、ω=O、次数4の豊富なH、および全ての被約既約成分上でL_i≡Hという仮定の下で、上記の既知結果から任意の束列のKoszul性を導く。`uec-numerical-twist` はgeneric lengthによるdevissageから、数値同値な束によるtensorが全ての部分層のSimpson傾きを一律に1増やすことを証明する。Oの半安定性は真部分層のH⁰消滅から得る。`uec-evaluation-kernel` はWIT₀と定義三角から評価全射・H¹消滅・核の局所自由性を同時に導き、既知定理で核の半安定性を得る。

`uec-evaluation-recursion` はM₀=O、F_n=M_n⊗L_(i+n)、M_(n+1)=M_(F_n)に対してrank M_n=2n+1、χ(M_n)=−4n、χ(F_n)=4n+4を与える。μ_H(F_n)=(n+1)/(2n+1)>1/2なのでWIT₀条件を全段で保ち、正の長さのtailに対するH¹消滅も得る。`uec-koszul-section-algebra` は最低成分の恒等写像を分けた既存のsyzygy構成を適用し、左右Koszul性、二次性、β_n=4nを証明する。`uec-ci-section-algebra` はこの系を非被約を含む全(2,2)完全交叉へ適用する。固定した一つの束のsection ringが二次完全交叉であることだけを根拠に、任意列へ拡張しているわけではない。

文献にはKoszul性や任意束列の切断Z代数についてのこの主張は記されていない。Fourier–Mukai自己同値、WIT判定、半安定性保存は既知結果であり、本研究の成果とは扱わない。本稿はそれらから導く系の証明と、有限グラフ認識へ入力する条件を明示する。任意の共通数値類列という正確な定式化と認識への接続について、同形の先行結果の有無・新規性は未確定である。共通成分次数は本証明の十分条件であり、その必要性や全total degree4列のKoszul性は結論しない。

## Burban–Kreussler (2006)：整な種数一曲線の球面対象と評価核

Igor Burban and Bernd Kreussler, *Derived categories of irreducible projective curves of arithmetic genus one*, Compositio Mathematica 142(5) (2006), 1231–1262. [DOI:10.1112/S0010437X06002090](https://doi.org/10.1112/S0010437X06002090)、[arXiv:math/0503496v2](https://arxiv.org/abs/math/0503496v2)、[一次本文](https://arxiv.org/pdf/math/0503496)。arXiv本文と出版版の該当箇所を確認した。

- §4（出版版pp.1243–1245、arXiv pp.17–20）：Weierstrass曲線に対するOの球面twistとその定義三角、rank・degreeへの作用を確認した。Theorem 2.18はそこで引用する別論文BK05の番号であり、この論文の定理番号として引用しない。
- Corollary 4.5（出版版p.1247、arXiv p.23）：simpleな連接層はstableである。
- Proposition 4.13（出版版pp.1251–1252、arXiv pp.28–30）：球面対象はsimpleなベクトル束、または滑らかな点の長さ1の層のshiftである。既約性を維持し、可約・非被約曲線へこの分類を無条件に拡張しない。

本稿 `iec-evaluation-kernel` は安定束Gのd>rに対し、H¹(G)=0とconeのrank=r−d<0から評価写像の全射・核の安定局所自由性を得る。この帰結を評価核の全syzygy構成へ接続して、整な二次完全交叉上の任意の次数4束列の二次性・Koszul性を証明した。球面対象分類、twist、simple層の安定性は既知結果であり、本稿の新規成果とは扱わない。この任意束列版と有限incidenceを組み合わせた定式化の初出は未確認である。

二conicのtacnode型への拡張はこの既約曲線定理には依存しない。交叉スキームの長さ2に対する構造層の完全列と各P¹上の評価核の分裂型を使う。非被約な交叉も扱うが、曲線全体は被約である。有限incidenceの有効性は可換消去と既知のcomprehensive Gröbner手法を用いる一般的帰結であり、消去の一般理論そのものの新規性は主張しない。

## Butler (1994)：評価束の安定性と全syzygyの構成

David C. Butler, *Normal generation of vector bundles over a curve*, Journal of Differential Geometry 39(1) (1994), 1–34. DOI: [10.4310/jdg/1214454673](https://doi.org/10.4310/jdg/1214454673)、[一次本文p.5](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-39/issue-1/Normal-generation-of-vector-bundles-over-a-curve/10.4310/jdg/1214454673.pdf#page=5)、[§6 p.28](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-39/issue-1/Normal-generation-of-vector-bundles-over-a-curve/10.4310/jdg/1214454673.pdf#page=28)、[p.29](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-39/issue-1/Normal-generation-of-vector-bundles-over-a-curve/10.4310/jdg/1214454673.pdf#page=29)。

一次本文を確認した範囲と依存は次のとおりである。

- **Theorem 1.2（p.5）**：種数gの滑らかな射影曲線上の半安定束Fについて、μ(F)≥2gなら完全な評価写像の核M_Fは半安定である。Fが安定でμ(F)>2gならM_Fも安定である。安定性の例外はμ(F)=2gの境界に限られる。本稿は複素楕円曲線上の厳密な不等式μ(F)>2だけを用いる。
- **Theorem 2.1（p.12）**：標数零またはg≤1で、二束の最小傾きがそれぞれ2g以上・2gより大きいとき、切断の乗法は全射となる。本稿の乗法全射性は評価列とH¹消滅からも直接証明しており、この定理は独立な照合先である。
- **§6（pp.28–29、特に式(6.2)）**：固定した直線束Bの冪から作る通常graded環S=⊕H⁰(X,Bⁿ)について、反復評価核の切断空間でsyzygyを表し、全syzygyの線型生成を切断の乗法全射性へ帰着している。評価束で全分解を調べる方法はこの先行議論にある。

本稿 [楕円切断証明書の節](../papers/sections/elliptic-section-certificates.tex) は、この方法の添字を任意の次数4直線束列L_iへ整える。`esc-evaluation-recursion` ではF_n=M_n⊗L_(i+n)の傾きが2+2/(2n+1)>2となるためTheorem 1.2を全段で適用でき、rank M_n=2n+1、deg M_n=−4nを得る。`esc-koszul-section-algebra` はKⁿ_j=H⁰(M_(n−1)⊗L_(i+n−1)⊗⋯⊗L_(j−1))（j≥i+n）を実際の右syzygyへ同定し、最低成分の恒等写像と正の長さのtailに対するH¹消滅を分けて、全成分で完全な最小線型分解を証明する。第n≥1項の係数次元は4nである。束列の周期性や並進の位数は仮定しない。`esc-degree-at-least-four` は各次数が4以上で一定でない場合も扱う。

具体的な二次表示への適用は別の段階である。`esc-finite-graph-recognition` と `esc-finite-minor-certificate` は、有限周期の滑らかな楕円グラフ上での関係の消滅、八次元の関係空間、切断の乗法全射性、および上記の二次性を合わせて商全体と切断Z代数を同定する。`esc-klein-at-two` はこの認識をKlein二次商へ適用し、indexed代数と四周期折り畳みを区別してKoszul性を得る。これは点スキームの一致だけからの推論でも、ambientのAS性・正規元の全次数正則性を前提にした証明でもない。

評価核の安定性、評価束でsyzygyを構成する方法、次数4以上の固定直線束の場合のKoszul性を新規成果とは扱わない。任意の次数4束列についての同じindexed定式化、有限グラフ認識との組合せ、および具体的なKlein族への適用に同形の先行結果があるかは未確認である。当該節の証明を構成し、独立読解による論理点検を行ったが、これを形式証明や初出・優先権の確認とは区別する。

二成分節点型は [節点曲線の節](../papers/sections/nodal-elliptic-certificates.tex) で別に証明する。二つのP¹が二点で交わる曲線上の多重次数(2,2)の任意の束列について、成分上の評価核O⊕O(−1)^(2n)を直接計算し、全syzygyへ進む。Butlerの滑らかな曲線の安定性定理をこの特異曲線へ適用してはいない。全任意束列版と有限グラフ認識の組合せの既出性は未確認であり、新規性を確定したとは扱わない。

[四直線型・二重二次曲線の節](../papers/sections/degenerate-elliptic-certificates.tex) では、四直線の輪と一頂点を共有する四直線上の任意の多重次数(1,1,1,1)の束列、および冪零イデアルがO_P¹(−2)であるribbon上の被約化への制限が次数2の任意の束列について、切断Z代数の二次性・左右Koszul性・全最小線型分解を独立に証明する。四直線の輪には八つの二次関係の還元を、一頂点型にはconductorによる貼合せ表示と可換二次完全交叉を随伴次数とするfiltrationを、ribbonには評価核の成分上の分裂と正のtailのH¹消滅を用いる。`dec-finite-graph-recognition` がこれらを有限グラフ証明書へ接続する。評価核法、単項式関係のbar計算、有限filtrationによる持上げ、二次完全交叉の線型分解は古典的な方法であり、方法自体を新規成果としない。本稿では必要な部分を自己完結に証明しており、Butlerの定理をこれらの特異曲線へ拡張して引用していない。任意の束列という正確な定式化、有限グラフ認識との組合せ、およびこの二変数族への適用の既出性は未確認である。

## Stacks Project：Artin–Reesによる有限jetの停止

[Tag 00IN, Lemma 10.51.2](https://stacks.math.columbia.edu/tag/00IN) の主張と証明を確認した。Noether環R、イデアルI、有限加群Mと部分加群Nについて、十分大きいnで IⁿM∩N=Iⁿ⁻ᶜ(IᶜM∩N) となる。本稿 `cbc-finite-jet-detection` は有限自由加群間の行列δの像へ適用し、ある有限jetで剰余体上の核の値像が正確な核の値像と一致することを導く。停止判定は先に加群Gröbner基底で求めた正確な核との比較で行う。連続する二つのjetで次元が等しいことを停止条件にしていない。

## Bondal–Polishchuk (1994)

A. I. Bondal and A. E. Polishchuk, *Homological properties of associative algebras: the method of helices*, Russian Acad. Sci. Izv. Math. 42(2), 219–260. DOI: [10.1070/IM1994v042n02ABEH001536](https://doi.org/10.1070/IM1994v042n02ABEH001536)。[英語本文](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=877&what=fullteng)。

- Proposition 4.1, pp.234–235：Koszul Gorenstein性と二次双対のFrobenius性。原論文の積・双対の向きは本稿の正向き右加群規約へ変換する。
- §5, equation (5.1)：Frobenius対合による周期同型。
- Proposition 5.6, p.243：量子行列式による復元。Example 5.4が可換多項式環の双対の例であり、命題番号を混同しない。
- Theorem 7.4直後のCorollaryとTheorem 7.6, p.254：幅3、各次数1成分3次元のFrobenius Z代数について、幾何学的量子行列式とKoszul性を結ぶ。
- Lemma 7.7およびTheorem 7.6の証明、pp.254–256：非幾何学的な二次Frobenius候補の排除。四つの標準形の正確な関係式と数値cutoffの独立再計算は未完。

本研究で使う範囲は公開済みの有限テンソル模型と低次元判定であり、それら自体を新規成果としない。

## Kemper (2007)

Gregor Kemper, *The computation of invariant fields and a constructive version of a theorem by Rosenlicht*, Transformation Groups 12(4), 657–670. DOI: [10.1007/s00031-007-0056-5](https://doi.org/10.1007/s00031-007-0056-5)。[著者公開本文](https://www.math.cit.tum.de/fileadmin/w00ccg/algebra/people/kemper/kemper.rosenlicht.pdf)。

Algorithm 3.1は既約アフィン多様体への代数群作用から、不変稠密開部分と軌道を分離する不変量、さらに幾何学的商を構成する。§3末尾は連結群のとき補集合の既約成分へ反復し、全軌道を有限の場合分けで分離することを明記する。本稿第4節では有効可構成な不変部分集合へ適用する。

この結果は正則locusの可構成性を保証しない。GITの閉軌道だけの分類と混同しない。

## McCullough–Seceleanu (2020)

Jason McCullough and Alexandra Seceleanu, *Quadratic Gorenstein algebras with many surprising properties*, [arXiv:2004.10237v2](https://arxiv.org/html/2004.10237v2)。

§5 Theorem 5.1：任意の整数α≥2について、剰余体の分解が正確にα段まで線型となる非Koszul二次Artin Gorenstein代数を構成する。同箇所のidealizationのHilbert列は(1,14,14,1)。固定した有限次元Frobenius型でも一般には一様な初期段検査が成立しないことを示すが、本稿の二項係数型の反例ではない。論文の全計算を今回独立再実行したわけではない。

## Bhatoy–Ingalls–LaRoche–Nookala (2025)

Vishal Bhatoy, Colin Ingalls, Félix LaRoche, Ravali Nookala, *Some components of the moduli space of Koszul Artin-Schelter regular algebras of dimension four*, [arXiv:2511.08390v1](https://arxiv.org/html/2511.08390v1)。

Introductionと§2.3：通常gradedのHilbert級数(1+t)^4を持つFrobenius代数の構造定数によるモジュライを定義し、無限条件であるKoszul性を定義に含めないことを明示している。有限型のFrobeniusモジュライの構成とKoszul locusの認識が別問題であることの確認に用いる。本稿のindexed Z代数同型と同じ同値関係ではない。

## Ingalls (2026)

Colin Ingalls, *A classification of four-dimensional Koszul Artin–Schelter regular algebras whose Nakayama automorphism has distinct eigenvalues*, [arXiv:2612.06596v1](https://arxiv.org/html/2612.06596v1)。

Remark 9.4は通常graded四次元の正則関係空間について可構成性が分かっていないことを明記し、そのZariski閉包の既約成分を扱う。§14(4)は正則locusの開性と有限次数のKoszul検査を問題として挙げる。個々の分類族や計算証明書の正しさを独立検証済みとはしない。

§7.2の一次本文では、Hilbert関数の最初の不一致が次数7となる候補も報告されている。この現象だけを本研究の新規な発見とは扱わず、本文 `kbc-first-koszul-obstruction` は四周期indexedで正しい14641 Frobenius型を保つU₆\U₇の具体的な再現認証として位置付ける。文献の該当候補すべてがこのFrobenius型を満たすかは未確認である。

Theorem 8.3.1は、標数零・通常gradedの既約二次関係族で、一般点の双対Hilbert級数が(1+t)^4、閉包に同じ双対Hilbert級数のKoszul点があるという仮定から、一般点のKoszul性を導く。Remark 8.3.2では一様な有限認識幅の問題を残している。生成点への伝播と、全次数で共通の開集合の存在を同一視しない。本稿の `ccs-boundary-certificate` は既知一般AS点に加え有限中心商を用い、その開条件を満たす全fiberを認証するという追加構造を持つ。

Lemma 5.4およびRemark 5.5の一次本文も確認した。単項関係を持つ商を作り、その語の指数増大または隣接行列から多項式増大を排除する。従って「商への全射から増大率の下界を得る」という原理自体は本研究の新規性ではない。本稿 `kro-rank-free-corner` と `kod-free-corner` は、偶位置対称テンソルの評価kernelを用いた線型の矢商と、indexedな四歩ブロックの自由cornerによりこの方針を実現する。五つの具体fiber、全rank locus、相対bar模型と有理不変量の組合せについて、外部文献との完全な重複調査は未完である。

## Piontkovski (2003/2005)：Koszul filtration

Dmitri Piontkovski, *Noncommutative Koszul filtrations*, [arXiv:math/0301233v1](https://arxiv.org/abs/math/0301233)。Definition 4とProposition 2.1が非可換の線型生成右イデアル族とTorの二重帰納による十分条件。定義に有限性はない。Question 7.3は無限filtrationから有限filtrationへの移行を問題とする。本稿の半単純次数零・projective版と楕円障害は本文で証明したが、同問題の後続研究との重複は未確認。PDF再生成の日付とarXiv投稿年を混同しない。

公刊版は *Koszul Algebras and Their Ideals*, Funct. Anal. Appl. **39** (2005), 120–130, [DOI:10.1007/s10688-005-0024-6](https://doi.org/10.1007/s10688-005-0024-6)。ロシア語原版はFunktsional. Anal. i Prilozhen. **39**(2), 47–60、[DOI:10.4213/faa39](https://doi.org/10.4213/faa39)。[MathNet書誌](https://www.mathnet.ru/eng/faa39)と[公刊ロシア語本文](https://www.mathnet.ru/links/3f58b9fb0d74bf9ff7c31ec2320ae70a/faa39.pdf)を確認した。印刷p.59のQuestion 6.3が同じ有限／無限filtrationの問いである。公刊版の定義にも有限性の限定はない。英訳本文は今回取得していないので、英訳中の問いの番号と頁を独立確認したとはしない。Bibキーは `PiontkovskiFiltrations05`。

本稿の一頂点版 `thm:elliptic-filtration-gap` は、この定義の下で8次元二次Koszul–Frobenius代数の負例を与える。ordinary gradedと多頂点の違い、右annと点対応の向き、全二平面colonを確認対象とする。問題番号・有限／無限・Sklyanin・elliptic等による限定的な後続検索で既出解決を同定できなかったが、現時点の未解決性や優先権の根拠にはしない。新規性が確定するまで「新しい解決」とは表現しない。

## Berghofer–Nicklasson–Thompson–Westerbäck (2026)：可換filtrationの構成と限界

Emily Berghofer, Lisa Nicklasson, Peder Thompson, Thomas Westerbäck, *Constructing Koszul filtrations: existence and non-existence for G-quadratic algebras*, [arXiv:2602.06490v3](https://arxiv.org/abs/2602.06490v3), 2026-12-01改訂。Introduction、Theorem 1.2、Algorithms 5.2/5.4、Remark 5.5を確認した。可換標準次数代数を対象に、G-quadraticだがKoszul filtration自体を持たない例と、有限集合の一次形式からのfiltration構成を扱う。Remark 5.5は、無限体上ではその有限探索から一般のfiltration非存在を結論できないと明記する。

本稿は非可換8次元代数で無限filtrationが存在する一方、有限filtrationが存在しないという区別を扱う。同論文の非存在例を本稿の反例と同一視せず、Piontkovskiの問いへの既出解決をこの論文から読み込まない。可構成な無限族を有限記号式で認証する動機付けとして比較する。Bibキーは `BNTW26`。

## Conca–Rossi–Valla (2001)：filtrationを持たない二次完全交叉

Aldo Conca, Maria Evelina Rossi, Giuseppe Valla, *Gröbner Flags and Gorenstein Algebras*, Compositio Math. 129(1), 95–121, [DOI:10.1023/A:1013160203998](https://doi.org/10.1023/A:1013160203998)。

p.101は、5変数の一般の二次完全交叉がKoszulだがKoszul filtrationを持たないことを、関係空間に可約二次式がないことから説明する。明示5二次式も同頁にある。著者Concaの[2007年名古屋講義原稿](https://www.math.nagoya-u.ac.jp/~hasimoto/proc-crt07/16-Conca2.pdf)のExample 2.5にも再掲されている。今回の本文はこの既知障害をd≥5とindexed対象へ適用するもので、反例の新規性を主張しない。

## Walton–Wang–Yakimov (2018年改訂)：Sklyaninの点曲線

Chelsea Walton, Xingting Wang, Milen Yakimov, *Poisson geometry of PI 3-dimensional Sklyanin algebras*, [arXiv:1704.04975v3](https://arxiv.org/abs/1704.04975v3)。

Definition 2.12、Definition–Lemma 2.13、式(2.14)–(2.15)を確認した。三次元Sklyaninの関係式、Hesse点曲線、原点[1:-1:0]と点[a:b:c]による並進を用いる。Lemma 2.18はtwisted homogeneous coordinate ringの函数体上のskew Laurent環への埋込み、Lemma 2.19と式(2.20)は三次中心元gと商S/(g)の幾何学的表示を与える。Proposition 2.21はAS正則性とHilbert級数、Proposition 2.22（原稿本文p.10）はSおよびS/(g)が中心上有限であることと並進の有限位数性との同値を述べる。これらは[公開本文](https://arxiv.org/pdf/1704.04975)で確認した。

前記の定義・補題には有限位数の仮定がなく、Proposition 2.22自身が有限位数性を判定する。§2.3の別の個別結果には有限位数仮定があり、論文後半全体の常設仮定はHypothesis 3.1で置かれる。本稿は非捩れの具体例S(1,2,3)に前記の幾何を適用する。また、固定Hesse曲線上の族の中心上有限な部分をtorsion点集合と同定する際にProposition 2.22を用いる。非可構成性と中心模型の有限型被覆への障害は、同命題に本稿の可構成性の議論を組み合わせた帰結であり、WWYの主張そのものとは区別する。

元の出典はArtin–Tate–Van den Bergh, *Some algebras associated to automorphisms of elliptic curves*, The Grothendieck Festschrift I, Progress in Math.86 (1990), 33–85, (1.6)–(1.7)。書誌とWWYでの引用は確認したが、ATV原典本文の該当箇所は今回未取得。WWY以外の原典確認は今後の課題。

## Silverman (2006)：良い還元による非捩れ性の認証

Joseph H. Silverman, *An Introduction to the Theory of Elliptic Curves*, Summer School on Computational Number Theory and Applications to Cryptography, University of Wyoming, June 19–July 7, 2006。[講義スライド](https://geolis.math.tecnico.ulisboa.pt/fb/silverman%20slides%20ell%20curves%20Slides.pdf)。表紙と印刷頁63–64（PDF第72–73頁）を直接確認した。印刷頁63は良い還元での還元写像が群準同型であること、64はgcd(N,p)=1のとき有理N-torsion上で単射であることを述べる。

本稿のHesse曲線X³+Y³+Z³−6XYZ=0とp=[1:2:3]は、明示射影変換によりV²=U³−864U−5616、P=(−8,−28)へ移る。判別式は2¹²3⁹7³であり、5と17はいずれも良い還元の素数である。有限計算でord(P mod 5)=9、#E(F₁₇)=21を確認する。もしPがtorsionなら位数9の有理点が存在し、それが17での還元により単射的に移るため矛盾する。これは既知の還元定理を用いる有限証明であり、軌道の有限観察による推測とは区別する。本文の証明は `ea-nontorsion`、整数・有限体計算は[code/verify_elliptic_reduction.py](../code/verify_elliptic_reduction.py)にある。例や還元法の新規性は主張しない。

## 認証手法の比較に使う補助資料

- Dmitri Piontkovski, *Linear equations over noncommutative graded rings*, [arXiv:math/0404419v2](https://arxiv.org/abs/math/0404419v2), Theorem 1.3 / Corollary 3.17および直後の注意。strongly Noetherian性から生成次数関数の存在を与えるが、一般の評価取得は別問題である。本文の有限ホモロジー生成補題と混同しない。
- Natalia Iyudu and Stanislav Shkarin, *Three dimensional Sklyanin algebras and Gröbner bases*, J. Algebra 470 (2017), 379–419, [DOI:10.1016/j.jalgebra.2016.08.023](https://doi.org/10.1016/j.jalgebra.2016.08.023)、[著者機関公開原稿](https://pureadmin.qub.ac.uk/ws/portalfiles/portal/117643825/skly3.pdf)。Theorems 1.1–1.2のKoszul性と通常graded PBW性の判定を比較した。indexed基底変更下のPBW性とは区別する。

## Cassidy–Vancliff (2010)：次数付きClifford代数の正則性

Thomas Cassidy and Michaela Vancliff, *Generalizations of graded Clifford algebras and of complete intersections*, J. Lond. Math. Soc. 81(1) (2010), 91–112, [DOI:10.1112/jlms/jdp057](https://doi.org/10.1112/jlms/jdp057)、[著者公開本文](https://bpb-us-e1.wpmucdn.com/websites.uta.edu/dist/0/5123/files/2022/10/scliff.pdf)。§1.1とTheorem 1.1（公開原稿pp.5–6）を直接確認した。

代数閉体、標数が2でない場合を扱う。次数一生成元x_iと中心次数二生成元z_jを持ち、反交換子が対称行列で与えられる次数付きClifford代数Cについて、対応する可換二次式系が射影空間で共通零点を持たないことと、Cが二次・大域次元nのAuslander regular・Cohen–MacaulayでH_C(t)=(1−t)⁻ⁿを持つことを同値にする。その場合はAS regularかつNoether整域でもある。独立な行列からz_jが次数一元の積で表せても、中心性が二次関係の帰結になるとは定義だけから結論できないという注意も同節にある。

この普通のClifford代数の定理は同論文でも既知結果としてAubry–Lemaire (1985) とLe Bruyn (1995) に帰属されている。一般のgraded skew Clifford代数を扱うTheorem 4.2や後のcorrigendumに関係する非可換quadricの定義は、今回の可換二次双対の例では使わない。本稿の有限証明書は既知のClifford正則性を新規定理とはせず、中心係数環上の有限計算と商の認証を区別して提示する。

## Gateva-Ivanova (2012)：PBW性と多項式Hilbert級数

Tatiana Gateva-Ivanova, *Quadratic algebras, Yang–Baxter equation, and Artin–Schelter regularity*, Adv. Math. 230(4–6) (2012), 2152–2175, [DOI:10.1016/j.aim.2012.04.016](https://doi.org/10.1016/j.aim.2012.04.016)、[著者公開原稿MPIM 12-05](https://archive.mpim-bonn.mpg.de/id/eprint/818/1/preprint_2012_5.pdf)。IntroductionのPBW定義とTheorem 1.1（原稿本文pp.1–2）を直接確認した。

次数一生成元n個の二次PBW代数について、H_A(t)=(1−t)⁻ⁿ、有限大域次元と多項式増大、および適切な個数の関係と平方を含まない先頭単項式の条件を同値にする。特に(4)⇒(3)が、PBW表示の二次先頭単項式はx_i²にならないという既知の制約である。同論文のPBW定義はdegree-lexicographic順序を用いる。本稿では正規二文字の隣接行列とHilbert級数の分母から同じ制約を直接証明し、任意の両側admissible単項式順序を扱う。最大生成元だけに非零値を与えるcharacterの存在と、これを用いた全線型基底変更にわたる非PBW性は本文の議論として記す。

Theorem 1.2は非退化かつ平方を含まない二項関係という追加仮定を持つ。これは本研究の最小分解の「二項係数型」とは別の条件であり、Clifford例の三項関係へ同定理を適用しない。

## 正規拡大の有限認識と既存のPBW判定

以下で拡大代数をD、商をBと書く。各原典のA、Dの文字と区別する。

### Le Bruyn–Smith–Van den Bergh (1996)

Lieven Le Bruyn, S. Paul Smith, Michel Van den Bergh, *Central extensions of three dimensional Artin–Schelter regular algebras*, Math. Z. 222 (1996), 171–212。[著者公開本文](https://sites.math.washington.edu/~smith/Research/Central-extns.pdf)。

- Theorem 2.1, pp.174–175：有限生成二次Dの次数1の正規元zが左右1-regular、B=D/(z)がKoszul、双対Hilbert式とB⊗_D K(D)のホモロジー次数3以上での完全性を満たせば、DはKoszul、zは正則となる。
- **Remark 2.2, p.175は次数2版をすでに述べる。** 同じKoszul・完全性条件とH_{D!}(t)=(1−t²)H_{B!}(t)から同じ結論を得る。この完全性仮定は全次数に及ぶため、そのまま有限認識定理ではない。
- Theorem 2.6, pp.179–180：次数1正規元については、正規化写像がDの自己同型へ延長するという仮定の下で、B!→D!の次数3での注入性を含む有限条件と、DのKoszul性・zの正則性を同値にする。次数2版へこの有限条件を無条件に転用しない。

本稿の二次正規拡大の論点は、上記の全次数完全性を前提にせず、annihilatorの最小次数とchange-of-rings spectral sequenceにより低次数注入性から全正則性を得ること、その後の双対Hilbert・Frobenius検査を有限化することである。次数2のKoszul拡大という主題自体を新規としない。

### Cassidy–Shelton (2006年原稿)

Thomas Cassidy and Brad Shelton, *PBW-deformation theory and regular central extensions*, [arXiv:math/0603375v2](https://arxiv.org/abs/math/0603375v2)、[本文](https://arxiv.org/pdf/math/0603375v2)。

Definition 1.4とTheorem 1.5を確認した。標準次数付き代数Bの有限表示を非斉次変形して斉次化する**次数1中心拡大**Dについて、c(B)=sup{n:Ext_B^{3,n}(k,k)≠0}−1が有限なら、zの全正則性はD_{≤c(B)}上の注入性と同値となる。global dimension<3ではc(B)=0と定義する。Koszul商ならc(B)は0または2である。Theorem 3.6は分解の最初の三段から作る行列条件との同値を与える。

今回の一般次数mの正規元に対する上界N=max{0,2−m,t₂(B),t₃(B)−m}との比較では、m=1、D二次、Tor₃^B(k,k)≠0の場合はBも二次なのでN=t₃(B)−1となり、上記の数値と一致する。Tor₃=0の特別な場合は本稿の安全な上界の方が大きく、同定理をすべての場合に厳密に強化したとは主張しない。次数m>1・非中心の正規拡大について、同じ形の先行定理があるかは継続調査する。

### Ardizzoni–Saracco–Ştefan (2022)

Alessandro Ardizzoni, Paolo Saracco, Dragoş Ştefan, *PBW-deformations of graded rings*, Israel J. Math. 249(2) (2022), 769–856, [DOI:10.1007/s11856-022-2325-3](https://doi.org/10.1007/s11856-022-2325-3)。書誌は[著者ページ](https://paolo.saracco.web.ulb.be/research.html)、本文と以下の番号は[arXiv:1710.04444v1](https://arxiv.org/pdf/1710.04444v1)で確認した。

Theorem 3.14は、一般の基底環S上で次数1中心元zによる拡大を扱い、低次数正則性に加えて補助複体のH₁消滅を要求する。Theorem 4.15は、関係双加群・次数1成分の左S-projectivityとfiltered deformationに由来する拡大という条件の下でH₁消滅を保証し、三次syzygyの次数から正則性の有限判定を得る。§5.22–5.23はseparable基底の場合を扱う。したがって半単純次数零への拡張そのものを未着手の新規問題とは扱わない。本稿で必要な次数mの非中心元・可逆双加群・indexed正規族との対応は別に証明する。

### Shelton–Tingey (2001) とKoszul性を持ち上げる際の制限

Brad Shelton and Craig Tingey, *On Koszul Algebras and a New Construction of Artin–Schelter Regular Algebras*, J. Algebra 241(2) (2001), 789–798, [DOI:10.1006/jabr.2001.8781](https://doi.org/10.1006/jabr.2001.8781)。出版社の書誌・要旨と、検索で得た原稿の[本文転記](https://www.docsity.com/en/docs/on-koszul-algebras-and-new-construction-artin-schelter-regular-algebras-math-106/6121170/)を確認した。原稿の[PDFコピー](https://citeseerx.ist.psu.edu/document?doi=6572aab4e46631dc138f48d3f8878e15273da42d&repid=rep1&type=pdf)は検索索引にあるが直接取得が失敗した。Theorem 1.2と直後の議論は転記本文で確認したものであり、出版社PDFを直接読解済みとはしない。

Theorem 1.2は、二次DがKoszul、q∈D₂が正則かつ正規ならD/(q)もKoszul、と述べる。直後には非可換の場合の逆は著者らに不明と明記され、可換の場合の同値はBackelin–Fröbergに帰される。したがって逆を既知の無条件定理として用いない。本稿は追加の双対Hilbert式を明示してKoszul性を持ち上げる。逆の一般命題は偽であり、次段落の2005年の既知反例で否定されている。2001年の未解決という記述を現在の未解決性へ読み替えない。

Polishchuk–Positselski, *Quadratic Algebras*, University Lecture Series 37, AMS (2005), [DOI:10.1090/ulect/037](https://doi.org/10.1090/ulect/037), Chapter 2, Corollary 6.3も正規な二次非零因子による**商**のKoszul性を扱う。Chapter 2, Corollary 5.4と直後のExample 1の同値は次数1の場合である。本文は[書籍コピー](https://djvu.online/file/T1DOlccPNeqX0)で確認した。これらは次数2の逆や低次数だけからの正則性を保証する文として引用しない。Backelin–Fröberg原典の該当箇所は今回未取得。

同書Chapter 2, §6, Example 2（Corollary 6.3直後）の一次本文も確認した。rank4以上の交代形式に付随するHeisenberg Lie代数の包絡環は、二次代数で非Koszulだが、正則な二次中心元による商は多項式環になる。非Koszul性はChapter 2, §2, Example 1、二次性はChapter 1, §2, Example 5で説明される。本稿 `snr-heisenberg-obstruction` は最小のrank4の場合を、Jacobi恒等式・PBW基底・双対Hilbert列(1,4,5)から自足的に再確認する。これは既知反例であり、新規成果や14641型の反例として扱わない。

### Goetz (2026)：Koszul性を仮定しない二次切断の双対化

Peter Goetz, *Curved DG Modules and Matrix Factorizations from Noncommutative Quadric Hypersurfaces*, [arXiv:2606.10146v3](https://arxiv.org/abs/2606.10146v3)、[一次本文](https://arxiv.org/html/2606.10146v3)、2026-12-03版。2026-12-11に本文§3、Propositions 3.4–3.6、Corollary 3.8を確認した。

- Proposition 3.4はST01 Lemma 1.3を再掲する。二次Aの非零二次元fについて、fの正規性と、(A/(f))!上の双対元f!の次数1両側単射性が同値である。
- Proposition 3.5はA quadratic、f normal and 1-regularだけを仮定し、f!もnormal and 1-regular、正規化の線型部分が元の逆写像の双対であることを証明する。ここではAのKoszul性・fの全次数正則性を仮定しない。印刷pp.13–14の三次交わりの証明を確認した。
- Proposition 3.6で初めてA Koszulとf全正則を加え、f!の全正則性を結論する。本稿の未知のAにこの強い命題を先取りして適用しない。Corollary 3.8直前にはST01 Theorem 1.2の正則二次商へのKoszul降下を明記している。

本稿 `snr-dual-normal-cut` はProposition 3.5の三次線型代数を正向きindexed双対の規約で直接証明する。`snr-hilbert-normal-regular` は正規列の両端Hilbert等式と零化子の最小非零次数の正値性から全正則性を得る。`snr-dual-hilbert-lifting` はこれらとKoszul降下を組み合わせ、`snr-general-as-recognition` は二項係数型で必要な1-regular性をA₃/C₃から自動化する。既知の双対化とKoszul降下自体を新規成果としない。有限周期・逐次列・二項係数型の有限入力を合わせた定式化の初出は未確認である。

ST01 Theorem 2.4の一次PDF検索索引も確認した。同定理は、既にAS正則なd次元の代数と長さdの正規正則二次列から、その全切断の双対が再びAS正則となる構成である。本稿の認識ではambientのAS性を入力せず、有限双対条件と独立な最終商を入力する点を区別する。ST01出版社PDF全体を取得・再監査したという意味ではない。

### Cassidy–Shelton (2008)：K₂商と二つのchange-of-rings列

Thomas Cassidy and Brad Shelton, *Generalizing the notion of Koszul algebra*, Math. Z. 260 (2008), 93–114, [DOI:10.1007/s00209-007-0263-8](https://doi.org/10.1007/s00209-007-0263-8)。書誌は[出版社](https://link.springer.com/article/10.1007/s00209-007-0263-8)、以下の番号と本文は[arXiv:0704.3752v1](https://arxiv.org/pdf/0704.3752v1)で確認した。ここでは拡大をA、商をB=A/(g)、deg(g)=mと書く。

- Definition 1.1：K₂とはYoneda代数がExt¹とExt²で生成されること。二次K₂代数はKoszulである。
- Theorem 4.4, 原稿p.9：最小graded自由分解Qの微分の自由代数への斉次持上げをM̂_n、I′=VI+IVとする。L_nはM̂_nの線型部分、E_nはM̂_n M̂_{n−1}のI/I′への像である。代数がK₂であることと、すべての2<n≤pd(k)についてQ_nが有限生成で、連結行列[L_n:E_n]の行が体上線型独立であることが同値。これは**完全な最小分解**を入力とする全段数条件であり、単なる複体や初期行列からの無条件の有限判定ではない。
- Theorem 5.3, 原稿pp.14–15：有限個の単項式関係について、関係の有限なproper left endsから最小左annihilatorを再帰的に構成する有限のK₂判定を与える。Phanの判定と組み合わせる場合の単項式側の有限計算に用いる。
- §6, Lemmas 6.1–6.2、Theorem 6.3、式(6.1)–(6.2), 原稿pp.19–20：gが正則正規なら、同一edge map φ*:Ext_B(k,k)→Ext_A(k,k)を持つ右加群・左加群の二つの長完全列がある。この段階でAのKoszul性・K₂性・中心性は仮定しない。両列を同一の双加群長完全列とみなしてはいけない。
- Theorem 7.4はBのK₂代数性に加えてA上のK₂加群性を要求する。Theorem 8.1によるK₂性の持上げはm=1の場合である。m>1の正則主商ではA上のExt¹(B,k)の内部次数がmなので、Theorem 7.4の加群仮定は自動的には成立しない。
- Theorem 9.1：m>1、AがK₂、γ:Ext²_A(k,k)→Ext¹_B(k,k(m))が零なら、BはK₂、標準類u∈Ext_B^{2,m}(k,k)は正則正規で、Ext_A≅Ext_B/(u)。直後の次数説明よりAが二次ならγ=0。これは拡大から商への結果であり、無条件の逆ではない。

本稿で使う追加の推論は次の通り。二つの長完全列からuExt_B=ker φ*=Ext_Bu′を得る。m>1ならExt¹_A→k(m)は零で、cohomological degree 2のkernelは1次元だからu′はuの非零スカラー倍となる。したがってuの**正規性だけ**はAのKoszul性なしで得られる。高次数正規拡大の節ではm≥3とし、この事実と商のK₂性、二項係数型双対、超曲面Hilbert式から、m≥dまたはmが偶数の場合にEuler係数の欠損を消し、uの正則性とAのKoszul性を導く。この数値条件付き逆向きの主張は本文で証明するもので、Theorem 9.1自体の主張とは区別する。同形の先行結果の有無と初出は未確定である。

### Cassidy–Conner–Kirkman–Moore (2016)：有限な行列分解と無限分解の認証

Thomas Cassidy, Andrew Conner, Ellen Kirkman, W. Frank Moore, *Periodic free resolutions from twisted matrix factorizations*, J. Algebra 455 (2016), 137–163, [DOI:10.1016/j.jalgebra.2016.01.037](https://doi.org/10.1016/j.jalgebra.2016.01.037)。[著者公開の出版本文](https://users.wfu.edu/moorewf/Papers/twistedMFs.pdf)、[arXiv:1307.8415](https://arxiv.org/abs/1307.8415)。

Definition 2.2とProposition 2.4は、正則正規元fと有限なtwisted matrix factorizationから、商上の全次数で完全な分解を構成する。Lemma 2.11はreduced性と最小性の対応を与える。これらはambient代数の有限大域次元やNoether性を仮定しない。Theorem 4.2による高次syzygyの行列分解の**存在**はambientの有限大域次元を仮定する。Corollary 4.4では剰余体の分解が最終的に2周期となり、正規化自己同型の有限位数は不要である。Theorem 5.8の特異圏との同値には左Noether・AS regular仮定がある。

本研究では外部から与えられた有限行列による分解の末尾を検証する候補としてProposition 2.4を参照する。Theorem 4.2の存在を、認識対象自身の有限大域次元の証明に先取りして使うことはできない。有限な周期末尾とCassidy–Sheltonの行列条件を結ぶ証明書は、下記の加群Gröbner基底から完全性を独立に認証する形で本稿に与える。また、独立に認証された有限Koszul分解を入力する場合には、高次ホモトピーからtwistを含む末尾そのものを有限に構成する。こちらは以下のShamash構成との関係を明記し、有限頂点でのtwistとYoneda生成を本文で証明する。いずれも未知のambientの認識や全対象被覆を自動的に与えるものではない。

### Eisenbud–Peeva (2016)：Shamash構成と有限高次ホモトピー

David Eisenbud and Irena Peeva, *Minimal Free Resolutions over Complete Intersections*, Lecture Notes in Mathematics 2152, Springer, Cham, 2016, [DOI:10.1007/978-3-319-26437-0](https://doi.org/10.1007/978-3-319-26437-0)。[著者公開本文](https://pi.math.cornell.edu/~irena/papers/ci.pdf)の以下の箇所を直接確認した。

- Definition 3.4.1、Proposition 3.4.2、本文pp.32–33：指定した元列で零化される加群の自由分解上に、高次ホモトピーの系を構成する。この存在命題自体は元列の正則性を要求しない。単一元の構成をShamashに、複数元の場合をEisenbudに帰属する。
- Construction 4.1.3、Proposition 4.1.4、本文pp.36–37：divided-power変数を用いるShamash複体を定義し、正則列で切った商環上の自由分解となることを述べる。

本稿の[高次ホモトピーの節](../papers/sections/indexed-homotopy-certificates.tex)の `ihh-finite-construction` は、独立に認証された長さdの線型分解と、次数m≥3の正則正規元を入力とする。ag=gσ(a)の規約でT(M)=M^{σ⁻¹}(−m)を使い、J=⌊(d+1)/2⌋個の高次ホモトピーから商の全最小分解、twistを伴う周期末尾、K₂性を構成する。係数比較に必要な上限はL=2+⌊(d+1)/2⌋(m−2)である。半単純次数零kᵖと固定p周期のindexed正規族も扱い、自己同型の有限位数・中心性・Noether性は要求しない。

この上限はホモトピーの求解範囲であり、ambientのKoszul性や元の全次数正則性を同じ範囲で認識する上限ではない。有限周期の正規族の存在と指定周期との両立も入力に残る。既知のShamash構成、twisted matrix factorization、Cassidy–SheltonのK₂商定理を新規成果とせず、有限幅と頂点を明示したこの定式化の先行例は未確認である。

### Bergman (1978)：有限な代数・加群還元による完全性の認証

George M. Bergman, *The diamond lemma for ring theory*, Adv. Math. 29 (1978), 178–218, [DOI:10.1016/0001-8708(78)90010-5](https://doi.org/10.1016/0001-8708(78)90010-5)。[出版本文](https://jthartwig.net/F20-699/papers/Bergman-1978.pdf)、[著者による訂正](https://math.berkeley.edu/~gbergman/papers/updates/diamond.html)。

Theorem 1.2, pp.181–182は、降鎖条件を持つ両側積と両立する順序について、包含・重なりambiguityの解消と既約語の基底性を同値にする。§9.4–9.5, pp.203–204はk線型圏と有限生成自由加群の商へ同じ議論を拡張し、代数還元と加群還元の混合ambiguityを明示する。著者訂正のLemma 1.1(ii)の帰納法補強も確認した。

四重直線の認識ではTheorem 1.2と§9.4を用いる。`ffp-triangular-pbw` の長さ・w,z文字数・辞書式順序は停止し、三次の重なりはwvu,zvu,zwu,zwvの四つだけである。20個の既約三次語がA₃の基底になることから曖昧さを解消し、既知定理により全次数へ進む。頂点付きの主張を通常graded代数にのみ述べられた定理へ無条件に移すのではなく、端点を保つ線型圏版の適用としている。四重直線商のFrobenius条件からこの表示を導く部分はBergmanの定理の主張ではなく、本稿の別の証明である。

本稿では有限斉次代数Gröbner基底に加え、有限個の微分像の加群Gröbner基底と所属の証人を入力する。既約な加群語は有限個の禁止部分語と端の条件で記述できるので、そのHilbert級数を有限オートマトンから有理式として計算できる。複体条件とH(P_n)=H(im d_n)+H(im d_{n+1})を合わせて全内部次数の完全性を保証し、自己同型で捩れた周期末尾へ移す。このHilbert計算と周期化は本稿で説明する帰結であり、Bergmanの定理自体がK₂性や周期分解の存在を主張するわけではない。

参考として、Seok-Jin Kang and Kyu-Hwan Lee, *Gröbner–Shirshov bases for representation theory*, J. Korean Math. Soc. 37(1) (2000), 55–72の[著者公開本文](https://www2.math.uconn.edu/~khlee/Papers/GS-pair.pdf)、Definition 2.5とTheorems 3.1–3.2にも加群のComposition Lemmaがある。一方Green–Solberg, *An algorithmic approach to resolutions*, J. Symbolic Comput. 42 (2007), 1012–1033, [DOI:10.1016/j.jsc.2007.05.002](https://doi.org/10.1016/j.jsc.2007.05.002)、[arXiv:math/0509020v1](https://arxiv.org/pdf/math/0509020v1)の§5は一般の加群計算に有限なright tip-reduced Gröbner基底rt(G)を仮定する。有限な両側Gröbner基底だけから、任意の加群syzygy計算の停止を結論しない。本稿の証明書は必要な有限加群基底そのものを入力・検証するため、この存在問題を先取りしない。

### Phan (2009)：essential Gröbner基底によるK₂性と二次coverの制限

Christopher Phan, *Generalized Koszul properties for augmented algebras*, J. Algebra 321 (2009), 1522–1537, [DOI:10.1016/j.jalgebra.2008.12.011](https://doi.org/10.1016/j.jalgebra.2008.12.011)。公刊書誌は[著者CV](https://blog.chrisphan.com/cv/)、本文と番号は[arXiv:0711.3480v1](https://arxiv.org/pdf/0711.3480v1)で確認した。

- Definition 3.5, 原稿p.10：essential generating setは、各元がI/(VI+IV)で非零であることに加え、真部分集合ではIを生成しないことを要求する。直後にその元数がdim I/(VI+IV)に等しいと記す。各関係が個別に非零という弱い条件で代用できない。
- Lemma 3.9：essential Gröbner基底の先頭単項式は互いに両側整除されない。
- Theorem 1.7 / Theorem 3.13, 原稿pp.11–12：essential Gröbner基底が存在すること、Ext²の次元が単項式退化で保存されること、比較写像Λ²の全射性が同値であり、さらに単項式退化がK₂なら元の代数もK₂である。逆方向はExample 3.15で否定される。Example 3.14は、essential条件を落として単項式退化のK₂性だけを用いることができない例である。

有限なessential Gröbner基底とCassidy–Shelton Theorem 5.3を組み合わせれば、独立した有限K₂証明書となる。ただしB=T(V)/(R₂,g_m)、m≥3、g_mの二次cover A=T(V)/(R₂)での像が非零の場合、この証明書が存在すると同じ生成元・順序でAは二次Gröbner基底を持つ。m>3では二次関係の重なりの次数3にg_mを使えず、m=3でもI/(VI+IV)での三次関係の独立性により、二次関係のS多項式の降順還元で三次関係を使う係数は零となる。この制限は本稿で証明する帰結であり、Phanの主張そのものとは区別する。したがってこの方法だけでは非PBWの二次coverへ認識範囲を広げられない。有限な通常のGröbner基底を使う周期分解証明書にはessential条件を課さない。

### Tate (1957) とFerraro–Moore (2020)：独立に構成できる超曲面商のK₂入力

John Tate, *Homology of Noetherian rings and local rings*, Illinois J. Math. 1(1) (1957), 14–27, [DOI:10.1215/ijm/1255378502](https://doi.org/10.1215/ijm/1255378502)、[出版本文](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-1/issue-1/Homology-of-Noetherian-rings-and-local-rings/10.1215/ijm/1255378502.pdf)。Theorem 4, pp.20–21は、可換Noether環の二つの正則列と包含関係から、次数1の外積変数と次数2のdivided-power変数を用いる明示自由分解を構成する。Theorem 6, p.23は局所完全交叉の最小性とPoincaré級数を与える。本稿の多項式超曲面に対する分解はこの既知構成の斉次版である。TorのDG代数構造だけからYoneda Extの生成を結論せず、本稿では明示chain mapからK₂性を確かめる。

Luigi Ferraro and W. Frank Moore, *Differential graded algebra over quotients of skew polynomial rings by normal elements*, Trans. Amer. Math. Soc. 373(11) (2020), 7755–7784, [DOI:10.1090/tran/8132](https://doi.org/10.1090/tran/8132)。巻号頁は[Ferraroの著者ページ](https://faculty.utrgv.edu/luigi.ferraro/index.html)、DOIは[Mooreの著者ページ](https://sites.google.com/wfu.edu/frank-moore/research)のリンクで確認した。本文・以下の番号は[arXiv:1902.06607v1](https://arxiv.org/pdf/1902.06607v1)で確認し、公刊版との番号対応は未確認である。

- Lemma 3.5：skew polynomial環の斉次正規元は、対応するcolor gradingに関して斉次である。
- Theorem 10.4：次数2以上の斉次正規正則列によるskew complete intersectionで、homological degree 1と2の変数だけを持つacyclic closureを明示する。最小性はTheorem 5.8に従う。
- Theorem 10.7はYoneda代数の有限表示、Corollary 10.8はPoincaré級数(1+z)^n/(1−z²)^c、Corollary 10.13は次数1生成のskew complete intersectionのK₂性を与える。

skew polynomial環自体のPBW基底・整域性が既知である場合、非零斉次元の正規性を有限な係数比較で確かめれば、超曲面商のK₂性と全Hilbert式を認識対象の未知のAS正則性に依存せずに供給できる。任意のPBW代数にこのcolor構成が適用できるとは主張しない。これらの既知定理を有限入力の基準例として実装・整理することと、未知の非PBW ambient代数を認識することを区別する。

### Chirvasitu–Kanda–Smith (2020年改訂)

Alex Chirvasitu, Ryo Kanda, S. Paul Smith, *New Artin–Schelter regular and Calabi–Yau algebras via normal extensions*, [arXiv:1706.05754v3](https://arxiv.org/pdf/1706.05754v3)。

Proposition 2.1は任意正次数mの正規元Ωについて、正則性とH_D(t)=H_{D/(Ω)}(t)/(1−t^m)を同値にし、商がAS regularならDのAS regular性を持ち上げる。Lemma 2.2はtwistを含むchange-of-rings Ext同型、Proposition 2.3は有限GK dimensionと左右Noether性を商から持ち上げる。必要な本文を確認した。本稿で扱う二次超曲面商は一般にはAS regularでないので、Proposition 2.1のAS部分をそのまま使うことはできない。またHilbert級数の全次数一致は、有限次数だけの確認とは区別する。

## Lu–Palmieri–Wu–Zhang (2008)：Noether仮定なしのFrobenius判定

Di Ming Lu, John H. Palmieri, Quan Shui Wu, James J. Zhang, *Koszul equivalences in A∞-algebras*, New York J. Math. 14 (2008), 325–378。[正式公開本文](https://nyjm.albany.edu/j/2008/14-16v.pdf)、[書誌](https://nyjm.albany.edu/j/2008/14-16.html)。

Corollary D、Definition 9.1、§9.3の証明を確認した。connected graded代数Rについて、Ext_R^*(k,k)のFrobenius性とAS regular性を同値にする。Noether仮定はなく、定義は左右の有限injective dimensionと通常のglobal dimensionを含む。ただし有限GK dimensionはこの文献の定義に含まれないので、本稿の二項係数型ではKoszul Hilbert式から別にGKdim=dを得る。

`ffp-finite-frobenius-as` では、先に四つの三次重なりから全Koszul性を証明した後にこの対応を使う。有限二次双対のFrobenius性だけを一般の代数でAS性と同一視してはいない。indexed版の線型Koszul複体と完全対合は頂点ごとに扱い、PBW基底が本稿のAS定義に含まれる多項式増大を供給する。Bergman78と本論文の上記箇所はこの適用に際して原典を再確認したが、具体的な四重直線の全存在判定や同型分類の既出性を確定したものではない。

Koszulの場合の先行出典としてSmith, *Some finite dimensional algebras related to elliptic curves*, CMS Conf. Proc. 19 (1996), 315–348, Theorem 4.3 / Proposition 5.10を同論文が挙げる。Smithの[著者PDF](https://sites.math.washington.edu/~smith/Research/mexico.pdf)は取得できたが文字抽出が壊れており、当該箇所の直接読解は今回未完。Noether不要の引用は確認済みのLu–Palmieri–Wu–Zhangに置く。indexed版の積規約・Gorenstein shiftは本稿とBondal–Polishchukで別に扱う。

## 二次正規元による証明書の被覆範囲

三次元楕円Sklyanin Sについて、WWYのDefinition 2.16、Notation 2.17、Lemma 2.19を追加確認した。B(E,L,σ)=S/(g)、deg(g)=3、L=O_E(1)という記述は有限位数の仮定を置く前の箇所である。

ここから非捩れ並進σの場合にSの非零次数1・2正規元が存在しないことを次のように導ける。B内の正次数斉次正規元fがあればfB₁=B₁fとなる。B₁の線型系はbasepoint-freeなので、この二つの線型系の固定因子はそれぞれdiv(f)とσによるその平行移動である。従って正次数有効因子がσ不変となるが、非捩れ並進には有限軌道がなく矛盾する。Sの次数1・2成分はBへ単射なので同じ不存在が従う。これは引用した幾何からの本稿での推論であり、中心がk[g]であることだけから正規元不存在を導くものではない。同じ観察の先行文献上の初出は未確定である。

## as4：通常graded四次元の有限認識

**現行到達点の再確認。** 2026-12-12に[main f8965ae](https://github.com/uedakazushi/as4/blob/f8965aec456812f369e91eef566f478e5fbd5087/research/plan_ja.tex)の方針と、`GLOBAL_CLASSIFICATION_ATLAS.tex`、`as4-consequences.tex`の可構成性と所属判定、`MODULI_APOLAR_OPENNESS.tex`を確認した。通常graded標準14641型の有限係数atlas・可構成性・Koszul開性・一様有限cutoffの存在は現行稿の証明付き主張であり、「四次元で未解決」と一括しない。全依存の独立監査と数値cutoffの算出は未実施。全indexed対象は別である。以下の固定入力と確認範囲を保持し、外部文献で可構成性が未確定とされることと、as4の未投稿稿の結果を区別する。

固定出典は [as4, commit 9197144423f730ba874fda5804a41c6e8bc36a54](https://github.com/uedakazushi/as4/tree/9197144423f730ba874fda5804a41c6e8bc36a54)。現行方針は研究509版・分類本体477・モジュライ31。2026-12-10のrepo APIでpublicを確認した。公開研究草稿であり、全依存の独立監査、人間による数学確認、外部査読の完了を意味しない。

- [research/proofs/GLOBAL_CLASSIFICATION_ATLAS.tex](https://github.com/uedakazushi/as4/blob/9197144423f730ba874fda5804a41c6e8bc36a54/research/proofs/GLOBAL_CLASSIFICATION_ATLAS.tex)、`thm:global-classification-atlas`：有限個の全許容係数族Cと通常自己同型HからC^Hを構成して全対象を覆い、最終関係六平面で全同型を判定する。対象は標数零の通常graded標準14641型。domain・Noether・PBWは追加仮定でない。主定理の証明経路を読んだが、各終端の全閉係数の正則性と全被覆を支える依存全体は今回未監査。
- [papers/sections/as4-consequences.tex](https://github.com/uedakazushi/as4/blob/9197144423f730ba874fda5804a41c6e8bc36a54/papers/sections/as4-consequences.tex)、`cor:constructible-as-relation-locus` と「有限個の代数的存在条件による所属判定」：有限型の係数・自己同型・基底変換の空間の像から可構成性を得る。補助変数を含む多項式可解性も明示され、数値cutoffを知らない直接認識の形となる。この系と証明・所属判定式を確認した。入力は前項の全係数被覆であり、成分総数の定理ではない。
- [research/proofs/MODULI_APOLAR_OPENNESS.tex](https://github.com/uedakazushi/as4/blob/9197144423f730ba874fda5804a41c6e8bc36a54/research/proofs/MODULI_APOLAR_OPENNESS.tex)、`prop:moduli-apolar-open`、`cor:moduli-apolar-cutoff`、`thm:moduli-frobenius-koszul-open`：可構成性と有限bar複体から、一定縮約階数の族の開性、さらにHilbert級数(1+t)^4の通常graded Frobenius族のKoszul開性・有限判定を導く。全文を確認した。cutoffの数値は与えず、分類入力の独立検証を代替しない。
- [research/proofs/CY_ONE_COMMUTATOR_TWO_SQUARES_FINITE_REGULAR.tex](https://github.com/uedakazushi/as4/blob/9197144423f730ba874fda5804a41c6e8bc36a54/research/proofs/CY_ONE_COMMUTATOR_TWO_SQUARES_FINITE_REGULAR.tex)、`thm:cy-two-squares-finite-regular`：全許容係数での13イデアル・12colonを用いる個別認証。定理・証明を読んだが、検証コードは今回再実行していない。[TERMINAL_FAMILY_PRESENTATIONS.tex](https://github.com/uedakazushi/as4/blob/9197144423f730ba874fda5804a41c6e8bc36a54/research/proofs/TERMINAL_FAMILY_PRESENTATIONS.tex) の `prop:cy-ore-terminal-unified`、`prop:cy-central-terminal-unified`、`prop:clifford-ore-terminal-unified` は、Ore・中心拡大・二次完全交叉双対・twistによる別種の証明書を与える。
- [research/proofs/SCALAR_CLIFFORD.tex](https://github.com/uedakazushi/as4/blob/9197144423f730ba874fda5804a41c6e8bc36a54/research/proofs/SCALAR_CLIFFORD.tex)、`thm:scalar-clifford-finite`：対称な六次元二次関係空間について、可換双対の四二次式の完全交叉性、射影共通零点の不存在、56×80乗法行列の全階数と四次元AS性を同値にする。本文を読み、可換二次完全交叉のKoszul・Frobenius性からの証明と、中心多項式環上で平方因子なしの十六語を基底とするClifford表示を確認した。分類全体の被覆定理はこの個別結果の入力ではない。`prop:scalar-clifford-cyclic` はq_i=y_i²−t y_{i+1}y_{i+2}（添字はmod 4）を扱い、正則域t⁴≠1を与える。源repoのコードと小行列式証明書は今回移植・再実行していない。

本稿の有理係数の双対例q₁=y₁²−y₂y₃、q₂=y₂²−y₃y₄、q₃=y₃²−y₄y₁、q₄=y₄²−2y₁y₂は、この既存の巡回族の特殊化に同型である。具体的にρ²⁰=2、t=ρ⁵とし、(z₁,z₂,z₃,z₄)=(y₁,ρ⁻³y₂,ρ⁻²y₃,ρ⁻⁹y₄)と置けば、z_i²−t z_{i+1}z_{i+2}は順に(1,ρ⁻⁶,ρ⁻⁴,ρ⁻¹⁸)をq_iに掛けた式となる。従ってt⁴=2である。これは公開された固定commitの具体族との明示的照合であり、例そのものや一般Clifford正則性の新規性を主張しない。有限証明書のための計算は本repoで独立に構成し、非公開資産を移さない。

これらはas-decidabilityの一般原理の既存内部出典・具体的試験例である。本稿の任意次元定理にas4の全分類を無条件の前提として追加せず、通常gradedの認識と全indexedの認識を区別する。

## nc-p3：indexed候補の有限被覆証明書

固定出典は [nc-p3, commit 3d88120200dba79212727e791daddae371c993f9](https://github.com/uedakazushi/nc-p3/tree/3d88120200dba79212727e791daddae371c993f9)、[sections/global_component_coverage.tex](https://github.com/uedakazushi/nc-p3/blob/3d88120200dba79212727e791daddae371c993f9/sections/global_component_coverage.tex)。

- `thm:constructible-cover-finite-certificate`：標準14641型の有限Frobenius候補X、全幾何点でのAS locus K=∩U_N、任意の可構成Dについて、K⊂DとあるNでのU_N⊂Dの同値。Kの可構成性は不要。局所閉分割の一般点を用いる証明を確認した。
- `prop:bar-minor-cover-certificate`：bar微分の小行列式イデアルJ_Nを使い、補集合V(a)∩D(b)の排除をbJ_N⊂√aという根基所属へ変換する。定理と証明を確認した。被覆が真のとき停止する探索であり、偽のときの停止や全AS locusの可構成性を結論しない。
- `cor:period-one-component-finite-certificate` と直後の条件付き移植：周期1 incidence全体の有限排除を扱う。as4由来atlasの全許容幾何点でのAS性と全代数閉拡大体上の被覆を入力すれば、周期1 AS部分が可構成となる。全indexed対象や全成分の周期1接続はこの入力だけでは得られない。

本稿の有限cutoffと証明書被覆の共通部分は、この既存自研究からの抽出・一般化として扱う。nc-p3の全分類・計算資産は今回独立監査していない。

### nc-p3：被約四次曲線の評価核filtration

固定出典は [commit a54a5e3357c198c1eae021cd39c13d363e6d72c9](https://github.com/uedakazushi/nc-p3/tree/a54a5e3357c198c1eae021cd39c13d363e6d72c9)。2026-12-11に [sections/elliptic_reversible_pencil.tex](https://github.com/uedakazushi/nc-p3/blob/a54a5e3357c198c1eae021cd39c13d363e6d72c9/sections/elliptic_reversible_pencil.tex) の `prop:elliptic-pencil-polygons` と、[sections/additive_pencil_boundary.tex](https://github.com/uedakazushi/nc-p3/blob/a54a5e3357c198c1eae021cd39c13d363e6d72c9/sections/additive_pencil_boundary.tex) の `thm:additive-degree-balance`・`cor:reduced-quartic-conductor` を確認した。

前者は2・3・4成分の節点cycle上の正の共通多重次数d、総次数4の二束からの鉛筆構成を扱う。後者は二枝のtacnode、三枝、四枝の加法型を同じ評価核filtrationで扱い、conductorによる被約(2,2)完全交叉の曲線型の整理も含む。Koszul性の証明部分は、0≤b≤d、総次数2・3・4の直線束を滑らかな点で総次数2のpencilへ下げ、その評価核の逆束とO(−p)に次の次数dの束をtensorすると同じ範囲へ戻ることを使う。この部分では束が二つ交互であることを使わず、任意の共通多重次数列へ拡張できる。

従って本稿の被約任意列版は、この既存自研究の証明を明示して有限グラフ認識へ接続する拡張として扱う。線と三次曲線、三成分型などを初めて扱った成果とはしない。`uec-koszul-section-algebra` の非被約を含む一様な証明は、上記filtrationや被約曲線型の分類に依存せず、HRLST09のSimpson半安定性保存を使う。どちらの方法も、nc-p3の鉛筆構成で得るAS性・曲線データ復元・同型分類の全主張を本稿へ無条件に移すものではない。

### nc-p3：最小周期4と中心四次式

固定出典は [commit dd42d5bfc1cbfe78d66b4e95f87a55ce2ade7d54](https://github.com/uedakazushi/nc-p3/tree/dd42d5bfc1cbfe78d66b4e95f87a55ce2ade7d54)。2026-12-10に公開範囲と以下の本文・コードを確認した。上の有限被覆証明書の出典commitは変更しない。

- `sections/klein_two_doublets.tex`、`computations/verify_klein_two_doublets.py`：U,V,S,S′からの有限テンソル、flattening rank6、評価点計算。
- `sections/klein_doublet_boundary.tex` の `thm:klein-rational-period-four`、`computations/verify_klein_period_four_center.py`：有理入力、四次中心、各始点で(1+t+t²+t³)^4の中心商。元のAS証明は一般点ASの下界を用いる。本repoではその下界に依存せず、A≤14の追加有限計算と有限双対の良い還元で証明する。
- `sections/parallel_third_rectangle.tex` の `lem:parallel-residue-border`：四中心四次式・A≤14の次元一致から中心上自由階数256を得る。本文と証明を確認し、本repo `mic-bounded-central-freeness` で一般の関係次数・中心次数に整理した。
- `sections/klein_generic_isomorphisms.tex`、対応Python：F₁₂₆₁₉上の20点配置、射影同型の全列挙、P(Mat₄)の固有性による最小周期4の認証。固定有理入力で再実行した。本repoはWとWᵀのsourceを個別に計算し、その標数零での一致を仮定せずに論証する。

これらは既存の自研究の入力・手法である。例の新規性、nc-p3の全分類、全成分の被覆を独立確認したとは主張しない。

本repoの `kpf-input` は同じ入力構成の有理一変数切片である。中心断面・双対をQ(t)上で再計算し、独立認証済みのt=2から開族のAS性と最小周期4を導く。非定数性には全多変数族の同型分類を使わず、最大次元軌道と横断微分の計算を用いる。入力族や一般の軌道次元の議論自体の新規性は主張しない。

### nc-p3：中心持上げと全接空間

固定出典は [commit 9cf1a65a747d259e2f2dcf86189775659a1ed654](https://github.com/uedakazushi/nc-p3/tree/9cf1a65a747d259e2f2dcf86189775659a1ed654)。2026-12-10に公開範囲、以下の一次本文、対応する接計算コードの入力を確認した。以前の結果の固定出典は保持する。

- `sections/quartic_euler_lifting.tex`、`prop:euler-central-lifting`：正次数mのDer^S_m=Inn^S_m+Z_m·Eulerから、正則な中心元の完備平坦変形での全段持上げを証明する。補題自体は四次m=4に限られない。`prop:euler-central-open-criterion` は四次元のAS開近傍を扱う。本稿のEuler持上げはこの既知の自研究に帰属する。
- 同節 `thm:full-component-central-open` と `computations/verify_quartic_euler_derivations.py`：導分条件を認証する点は、反対flattening rank16の点である。rank10のt=2の基点ではない。対応する導分計算の全実行は今回行っていない。
- `sections/unrestricted_doublet_deformations.tex`、`thm:unrestricted-doublet` と対応コード：U=[[1,2],[3,5]], V=[[2,3],[5,7]], S=[[2,1],[5,3]]は本稿のt=2と一致。全接76・軌道61・商15という次元は既出。本稿は同じ有限行列を独立実装でQQ再検算する。
- `sections/klein_two_doublets.tex`、`thm:klein-two-doublets-generic`：U,V,Sを動かす12入力の有理構成。本稿の接計算では微分rank11、軌道商rank4を再生成する。
- `sections/twenty_conormal_component.tex`、`thm:full-fifteen-component`：基点の局所一意な滑らかな76次元候補成分と、片側対称因子を扱う。
- `sections/symmetric_center_cover.tex`、`thm:symmetric-center-cover`：t=2を含む全成分開近傍のAS性、四次中心5本、P自由な全中心P{1,z,y,zy}と関係を扱う。従ってこの基点の全15商方向の中心一次持上げは既知結果の帰結である。

本稿の同時持上げは、上記の外導分障害を同次数中心Wの全体について線型に集め、評価の交代条件で有限核に制限するものである。Rainsの式(2.16)–(2.20)にある内導分補正・中心からHH¹への導分と、Etingof–Schedler Example 2.17(4)の実形式変形からのPoisson作用を一次本文で再照合した。一次双数変形だけにはJacobiを要求せず、同補完曲線については全次数DVR平坦性を別に証明してPoisson構造を得る。cの評価階数層、同補完曲線の中心3→5と節点認証模型は維持入力と有限行列から導くが、同形の既存結果の不存在や初出は主張しない。補完の入力構成自体はnc-p3からの既存入力である。

本稿 `ecr-evaluation-lifting` はEuler分解を、各中心元への外導分評価の単射性として整理する。`ecr-effective-as-neighbourhood` は任意次元・固定有限周期において、選択中心の代数化、有限窓でのP自由性、P上の有限Koszulホモロジーの消去に接続する。一般化の新規性・外部先行研究との重複は未確定。nc-p3の全成分・全中心定理の証明依存と全計算を本repoで独立監査したとは主張せず、本稿の一般定理の前提にも用いない。

### nc-p3：Euler認証の入力と独立性

補足の固定出典は [commit a71e413ab5870da7ad809a0483857c867af7ddb7](https://github.com/uedakazushi/nc-p3/tree/a71e413ab5870da7ad809a0483857c867af7ddb7)。2026-12-10に `klein_elliptic_completion`、`quartic_euler_lifting`、`klein_doublet_boundary`、`main_domain_quartic_parameters` の本文と関連コードの入力を確認した。

既存Euler検証の入力は二つの二重文字行列 A=[[1,1],[1,2]]、B=[[-13/14,1/13],[-14,-16/11]]、z=λ=−2で、隣接flatteningのrankは6、反対flatteningのrankは16、後者の行列式は−29506135761/19712である。入力をソースから独立抽出してこの値をQQで検算したが、同入力のEuler・中心商計算は再実行していない。`prop:klein-rational-full-opposite` のAS証明には幾何的な一般AS点からのHilbert下界がある。これを独立のA≤14認証と同一視しない。

本repoの `kpf-euler-at-two` は反対rank10のt=2について、A≤6から四次導分を独立実装し、Der=140、Inn=135、Z₄Euler=5をQQで認証する。したがって `kpf-unrestricted-as-open` は本repoの一点のAS・中心正則性と一般認識定理だけに依存する。同点の全候補上のAS開近傍自体は上記nc-p3の既知結果なので、新しい存在定理とはしない。既存repoの全成分定理の依存関係を再監査したものでもない。

### 中心持上げの外部先行研究

- [Pavel Etingof and Travis Schedler, *Poisson traces and D-modules on Poisson varieties*, arXiv:0908.3868v4](https://arxiv.org/abs/0908.3868v4)、2010-12-22版、Ivan Losevによる付録付き。一次PDFの印刷頁7、Example 2.17(4)–(5)を確認した。平坦形式変形のHochschild spectral sequenceの最初の微分を Z(A₀)=HH⁰(A₀)→HH¹(A₀) とし、中心元の交換子から得る外導分を記述する。本稿の `ecr-evaluation-lifting` の障害原理の先行例である。一般次元AS候補の有限認識を述べた箇所ではない。
- [Eric M. Rains, *Filtered deformations of elliptic algebras*, arXiv:2107.13540v2](https://arxiv.org/abs/2107.13540v2)、2022-02-17版。一次PDFの印刷頁10–11、Lemma 2.7、式(2.16)–(2.20)、Proposition 2.9、および頁16のTheorem 2.13を確認した。Lemma 2.7の「中心上自明な導分は内導分」は滑らかな楕円曲線上の ⊕Hom(V,V⊗L^i) に関する主張であり、任意代数に適用しない。Proposition 2.9はL ample、Hom(V,V⊗L⁻¹)=0の設定でfiltered変形の中心を扱い、導分の内導分補正と中心上の負次数biderivationの消滅を用いる。Theorem 2.13は標数零で捩れ並進を持つ楕円代数を扱う。この楕円幾何・filtered次数の仮定は本稿の一般の次数付き候補族とは異なる。

Rainsは障害の手法をHayashiおよび上記Etingof–Schedlerへ帰属させている。Hayashiの原文は未確認なので、原理の最初の発見者や新規性を断定しない。本稿で整理したのは、指定中心への正次数評価の単射性、有限交換子核への降下、相対中心を用いた最大認証開集合、可換ホモロジー消去と有限格子による証明書の出力である。これらの組合せの新規性も網羅的には未確認である。

## 有限中心模型と係数族の可換計算

[Ken A. Brown and Marjory J. Macleod, *The Cohen Macaulay Property for Noncommutative Rings*, Algebras and Representation Theory 20 (2017), 1433–1465](https://link.springer.com/article/10.1007/s10468-017-9694-z)、DOI 10.1007/s10468-017-9694-z。一次PDFのTheorem 3.7と証明、pp.1446–1447を確認した。中心上有限なNoether環Rについて、(i)は正則中心部分環上の有限射影性から中心CM性、(ii)はequicodimensionalかつZ(R)-Macaulayの仮定から、有限加群となる正則可換部分環上の射影性を示す。有限大域次元だけで(ii)の仮定を満たすとはしていない。本稿 `rco-central-finite-regular` は、固定されたgraded AS–Gorenstein条件を有限長加群へ延長し、中心Koszul複体のhyper-Extとgraded Nakayamaを用いてB₀=k^pの場合も直接P自由性を証明する。Cohen–Macaulay性と中心正規化の原理の新規性は主張しない。

[Månsson, On linear equations in some non-commutative algebras (1999)](https://portal.research.lu.se/en/publications/on-linear-equations-in-some-non-commutative-algebras/) は、中心部分環上のNoether加群となる代数の線型方程式を可換syzygyへ帰着する方法を記す。著者所属機関の書誌・要旨を確認したが、本文未入手である。本稿の模型構成・AS認識との定理単位の重複は未確認。この方針自体の新規性を主張しない。

[Weispfenning, Comprehensive Gröbner bases, J. Symbolic Comput. 14(1), 1–29 (1992)](https://www.sciencedirect.com/science/article/pii/074771719290023W)、DOI 10.1016/0747-7171(92)90023-W。出版社の書誌と要旨で、任意の体への係数特殊化後にGröbner基底となる有限集合の構成を確認した。全文の定理番号は未確認。本稿では有限加群表示のgeneric Gröbner計算・分母を避ける開集合・閉補集合での次元帰納も記し、homologyの基底変更を無条件に仮定しない。

[Bruns–Vetter, Determinantal Rings, LNM1327 (1988)](https://www.home.uni-osnabrueck.de/wbruns/brunsw/detrings.pdf)、§2.C, Theorem (2.16), 印刷p.18：Noether環上の行列g:Aⁿ→Aᵐでgrade I_m(g)=n−m+1ならEagon–Northcott複体D₀(g)がA/I_m(g)を長さn−m+1で解消する。著者公開本文を確認した。6×4の線型行列では分解のrank15,24,10とshift4,5,6から零次元点スキームの長さ20を計算する。特殊fiberの完全性からDVR上の各内部次数で単元分裂を行うことで、点配置の平坦性を証明する。

## Stacks Project：係数族の開性と点配置

2026-12-10に以下の一次資料本文を確認した。いずれも標準的な代数幾何の結果であり、本研究の新規結果としていない。

- [Tag 01UA, Lemma 29.26.10](https://stacks.math.columbia.edu/tag/01UA)：局所有限表示で平坦な射は普遍開。`cfo-unmarked-open` で、中心方程式のrank一定層上のベクトル束射影に適用する。
- [Tag 02GU, Lemma 29.37.15](https://stacks.math.columbia.edu/tag/02GU)、条件(8)：三変数三方程式のJacobianが可逆ならエタール。6×4評価行列をrank3の小行列式チャートで三方程式に変形して用いる。
- [Tag 02LS, Lemma 37.44.1](https://stacks.math.columbia.edu/tag/02LS)：固有かつ局所準有限な射は有限。被約20点fiberを含む射影的なエタール近傍を有限エタール配置へ移す。
- [Tag 04HN, Lemma 41.18.3](https://stacks.math.columbia.edu/tag/04HN)：有限エタール射のエタール局所的な分裂。本文では全番号付けの有限エタール被覆を直接構成する。
- [Tag 01WC, Lemma 29.44.5](https://stacks.math.columbia.edu/tag/01WC)：局所射影射の固有性。P(Mat₄)への閉incidenceを用い、配置条件から特異行列を排除した後に、射影同値なfiberの集合が閉と結論する。
- [Tag 00MT, Lemma 10.102.2](https://stacks.math.columbia.edu/tag/00MT)：有限自由複体の微分の単元成分から、R→¹Rの可縮直和因子を分離できる。局所環上で反復し、剰余体上の完全性から各内部次数の分裂完全性を得る。非被約基礎にも適用できる。
- [Tag 00MC, Lemma 10.97.3](https://stacks.math.columbia.edu/tag/00MC)：Noether局所環の完成は忠実平坦。有限交換子行列の核と完成の可換性により、選んだ中心元の形式持上げを実際の局所環の核へ降ろす。形式級数自体の代数性は主張しない。

有効な行列・消去条件の構成法は本文に記す。最小周期4を保証する全例外多項式の展開は未実行である。一方、AS locusだけの判定多項式は `kas-explicit-polynomial` で五つの一次因子の積として完全に出力した。この二つの条件を区別する。

## Hatcher (2002)：普遍係数定理とBocksteinの局所模型

Allen Hatcher, *Algebraic Topology*, Cambridge University Press, 2002。[著者公開PDF](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf) のTheorem 3.2（印刷頁195）とPID係数への説明（196頁）、Proposition 3E.3とCorollary 3E.4（305–306頁）を確認した。有限自由複体の双対コホモロジーがExt¹とHomの短完全列で記述されること、Smith型の二項複体でBocksteinがtorsion指数1を検出することが、今回用いる既知原理である。

本稿 `klo-bar-torsion` は二次双対の次数N成分をbar最上微分の双対の余核と同定し、tors(A_N)=Ext¹_D(H_(N−1),D)を自己完結に証明する。`klo-bockstein-model` はDVR上の隣接二次数の跳躍へ適用し、`klo-first-order-fibers` の有限一次計算で本例の指数を確定する。普遍係数定理、Smith標準形、Bockstein写像自体は新規性の対象ではない。五つの具体的indexed fiberへの適用、明示サイクル、中心深さ障害、自由代数cornerを持つ商、相互非同型性の同じ組合せが既出かは未確認である。自由cornerの全次数性は関係がブロック境界を跨がないことから直接証明し、有限次数の表からの推論には用いない。

## nc-quadric-surface：有限ambientと幾何的認証

固定出典は [nc-quadric-surface, commit 46af62afb6b490e51b0b9988572e609521c6de79](https://github.com/uedakazushi/nc-quadric-surface/tree/46af62afb6b490e51b0b9988572e609521c6de79)。指定した強いH2クラスとsquare/rotated squareのAS型を扱う公開研究草稿である。

- [papers/sections/finite_ambient_test.tex](https://github.com/uedakazushi/nc-quadric-surface/blob/46af62afb6b490e51b0b9988572e609521c6de79/papers/sections/finite_ambient_test.tex)、`thm:finite-ambient-test`：Bが左右Noetherな二次Koszul代数、H_B(t)=(1+t)/(1−t)^3であることを入力する。関係超平面によるAと次数二の元gについて、次数3の正規性、次数1・2の左右注入性、A!の次数0,…,5の列146410とFrobenius対合から全次数AS性・gの左右正則性を認識する。定理とchange-of-ringsによる全証明を確認した。BのKoszul性を認識するアルゴリズム、全候補の二次切断の存在、一般dまたはindexed版はこの定理の結論ではない。
- [papers/good-moduli/square_explicit_h2_open.tex](https://github.com/uedakazushi/nc-quadric-surface/blob/46af62afb6b490e51b0b9988572e609521c6de79/papers/good-moduli/square_explicit_h2_open.tex)、`thm:qa-square-explicit-h2-open`、`cor:qa-square-h2-twenty-polynomials`：標数零でsquare foundationの二積から作る四つの交差縮約のkernelがSegre曲面を避けることによる全H2開の認識。determinantとadjugate列の二次式で20式以内に表す。定理・有限線型代数部分を確認した。cubic geometric quintuple、noncubicの体上分類、論文Bの相対開認識の全依存は今回独立再監査していない。
- [papers/moduli/finite_foundation_recognition.tex](https://github.com/uedakazushi/nc-quadric-surface/blob/46af62afb6b490e51b0b9988572e609521c6de79/papers/moduli/finite_foundation_recognition.tex)、`thm:qa-intrinsic-h2-open-in-foundation-stack`、`cor:qa-realizable-foundation-finite-open-criterion`：有限foundation内の実現開と、有限式の存在・有効計算の区別。今回の担当別読解で確認し、前項の明示式と比較した。
- [papers/quiver-avatar/as_helix_classification.tex](https://github.com/uedakazushi/nc-quadric-surface/blob/46af62afb6b490e51b0b9988572e609521c6de79/papers/quiver-avatar/as_helix_classification.tex)、`lem:qa-as-serre-unique-recovery`、`thm:qa-as-avatar-bijection`、`prop:qa-as-avatar-noetherian`：指定最小分解型から有限EndとSerreによる全整数復元、avatarとの相互逆構成、Noether性の回収。[canonical_helix_complexes.tex](https://github.com/uedakazushi/nc-quadric-surface/blob/46af62afb6b490e51b0b9988572e609521c6de79/papers/quiver-avatar/canonical_helix_complexes.tex) の `prop:qa-core-forward-ext-vanishing` と `rem:qa-core-helix-not-as` は、全整数の消滅と、曲線上の完全列だけではAS性が完結しないことを区別する。今回は必要部分の担当別読解であり、avatar全分類・相対再構成の全依存を独立監査したとはしない。

有限foundationから全整数の完成へ進む際のAS-Gorenstein・全域acyclicity・必要なNoether/AZ条件を保持する。これらの数値型と任意dの二項係数型の一致は仮定しない。

## Okawa–Ueda (2020)：acyclic spherical helix

Shinnosuke Okawa and Kazushi Ueda, *AS-regular algebras from acyclic spherical helices*, [arXiv:2007.07620v1](https://arxiv.org/abs/2007.07620v1)。公開本文のDefinition 1、Definitions 3–4、Theorem 5と直後のAS-Gorenstein性・有限大域次元の議論を確認した。

properでSerre関手を持つidempotent-complete pretriangulated dg圏とspherical collectionを入力する。Definition 4のacyclicityは全整数i<jについて非零次数Homが消えるという条件であり、有限foundation内の条件ではない。Theorem 5はこれを対応するexceptional helixへ移す。本稿で目指す二項係数型・線型分解・多項式増大の認識、および全域acyclicityの有限証明書は別途必要である。この文献自体が任意次元の有限判定アルゴリズムを与えるとは扱わない。

## Chan–Nyman (2024)：楕円helixからの三次正規切断

Daniel Chan and Adam Nyman, *Noncommutative linear systems and noncommutative elliptic curves*, Trans. Amer. Math. Soc. 377(3) (2024), 1957–1987, [DOI:10.1090/tran/9051](https://doi.org/10.1090/tran/9051)、[arXiv:2211.12465](https://arxiv.org/abs/2211.12465)。書誌は[著者所属機関](https://research.unsw.edu.au/people/professor-daniel-sai-ping-chan/publications?type=journalarticles)、本文と番号は[著者公開原稿](https://web.maths.unsw.edu.au/~danielch/paper/ncelliptic.pdf)で確認した。

Theorem 1.2、Theorem 5.4、Proposition 8.5、Theorem 8.7は、標数零代数閉体上の滑らかな楕円曲線のperiod 3 elliptic helixで、次数1のHom空間が一定次元rを持つ場合を扱う。quadratic cover AはKoszul・3周期で、H_A=(1−rt+rt²−t³)⁻¹、H_B=(1−t³)H_A、A→Bのkernelは正則正規な三次の族で生成される。二項係数型に一致するのはr=3であり、r>3の場合を本研究の多項式増大を含むAS正則性へそのまま代入しない。

Definition 5.3のhelix条件は全添字に及ぶ。Theorem 7.14は再帰的に定まるrankが全段で正という条件を持ち、一般の有限foundation認識を完了しない。Theorem 7.23の明示有限入力族はr≥5の奇数の場合であり、上記の二項係数型とは異なる。本研究の三次元基準例とindexed三次正規族の既知の供給源として用い、一般次元の全被覆を与える文献とはしない。

### 同著者の後続公開原稿

*Three-periodic helices on elliptic curves and their associated regular algebras*, [著者公開本文](https://faculty.nymana.wwu.edu/three%20periodic%20helices%20on%20elliptic%20curves-ChanNyman.pdf)。[著者ページ](https://faculty.nymana.wwu.edu/)ではsubmittedと表示され、発表年は確認できていない。

Corollary 6.5は三次の正則正規族の存在をequigeneratedでない楕円helixへ拡張する。Proposition 10.2は有限の数値不等式によるhelix生成の十分条件を与える。ただし二項係数型のΔ_i=3では、その条件の一つ3−3/l>lが実数lについて不可能となるため、この判定は本研究の三次元基準例に直接適用できない。一般の全分類・必要十分判定は主張されていない。

Introduction Theorem 1.2のHom次元式と、§8本文の3r_j=Δ_{j−1}には係数3の不整合がある。この部分は無監査で引用せず、必要になった際に本文の導出と照合する。ここで確認した後続稿の結果を本稿の正規拡大定理の証明には使用しない。

## Smith–Tate (1994)：中心上有限なSklyanin代数

S. P. Smith and J. Tate, *The Center of the 3-Dimensional and 4-Dimensional Sklyanin Algebras*, K-Theory 8(1) (1994), 19–63, [DOI:10.1007/BF00962089](https://doi.org/10.1007/BF00962089)、[著者PDF](https://sites.math.washington.edu/~smith/Research/tate.pdf)。Theorem 4.6(c)（印刷頁45）とProposition 4.13（印刷頁53）を確認した。代数閉体、char(k)∤d、d=3,4、有限位数nの楕円並進という共通仮定の下で、次数nの代数的に独立な中心元z_iがあり、Aはk[z_i]上有限となる。gcd(n,d)=1は要求しない。中心模型証明書の存在範囲の根拠とし、全パラメータでの具体的乗法表を今回計算したとはしない。

固定Hesse曲線C: a³+b³+c³=6abcのU=C∩{abc≠0}上の族S(a,b,c)では、WWY Proposition 2.22により中心上有限な点はU∩C_torsである。Smith–Tateの定理は、その各点が斉次中心部分環上有限な模型を持つことを保証する。一方、この集合は可算無限なので複素既約曲線Uの可構成集合ではない。各固定型の中心模型証明書の支持は可構成であり、torsion集合に含まれる以上有限となる。従って有限個の型では中心上有限な点全体を覆えない。この結論と中心変数の添加による全d≥3への移行は、[楕円三次証明書の節](../papers/sections/elliptic-cubic-certificates.tex)の `ecc-central-nonconstructible` と `ecc-central-nonconstructible-all-d` で証明する。この楕円族での証明書の比較として記す。非可構成性という現象自体は量子平面の一の冪根のパラメータでも起こる既知の障害であり、その新規性は主張しない。固定証明書型の被覆との同じ定式化の既出性は未確認である。この族のAS正則locusはU全体であり、ここからAS正則locusの非可構成性や個別の決定不能性を結論しない。

## Walton–Zhang (2019)：中心有限・Frobenius双対でも非Koszul

Chelsea Walton and James J. Zhang, *On the quadratic dual of the Fomin–Kirillov algebras*, Transactions of the American Mathematical Society **372** (2019), no. 6, 3921–3945, [DOI 10.1090/tran/7781](https://doi.org/10.1090/tran/7781), [arXiv:1806.09263v1](https://arxiv.org/pdf/1806.09263v1)。書誌は著者所属機関と出版版の検索表示で照合し、数学本文はarXiv v1を確認した。以下のページ・番号はこのv1による。

Theorem 0.3（p.2）はA=E₃!の中心有限性、Noether性、GK次元1を与える。Theorem 3.6（p.18）は双対E₃の有限Frobenius性、Theorem 3.10（pp.19–20）はH_A=(1+x)(1+x+x²)/(1−x)を与える。Introduction p.3も非Koszul性を明記する。H_E₃=1+3x+4x²+3x³+x⁴との積はH_A(x)H_E₃(−x)=1−x⁶で、Koszulの必要恒等式を満たさない。

従って中心有限・Noether・有限GK・有限Frobenius二次双対からKoszul性を一般には導けない。本研究で全域GK次元4を得た後も、中心深さや四中心商の追加rankを省略しない。ただしこの例は三生成元・13431型の双対なので、四生成元・14641型で同じ障害が実現するという引用ではない。反例そのものは既知であり、本研究の新規性とは扱わない。

## 新規性の未確認点

明示的一変数族の全域Frobenius性、AS locus・中心有限locusの五点補集合としての決定、最小内部bar cutoff7、評価rank≥3によるAS判定、三trace不変量による全パラメータのindexed・shift同型分離は、本稿の有限表示・厳密計算と証明に基づく。Smith型対角化、resultant、第二不変量chart、可換加群による認識の一般手法を新規原理とは扱わない。一般の中心二次関係、一corner恒等式からの平方零性、全域のGK次元4、三次数のAS十分条件も本文と厳密計算に整理した。一cornerの消滅を全中心恒等式と同一視しない。曲線全体の有効認識に加え、四中心上界chartと全残余因子の算術認証によって実際のAS判定式を得た。これは元のnc-p3例の構成や一般四次元分類の新規性とは区別する。選択関係行による上界計算は計算の省力化であり、一般の有限列挙可能な証明書の完全性を意味しない。これらの具体的な全locus、最適幅、分離結果に同じ既出定式化があるかは未確認である。

固定次元のbar複体からの開条件、Noether空間の可構成性と有限停止、非可算体上の可算可構成被覆の有限化は一般原理である。as4の可構成性からの有限認識、nc-p3の構成可能被覆の有限証明書は既存自研究にあるため、本稿はその抽出・任意次元への整理と追加範囲を明記し、共通部分の独立新規性を主張しない。可算の証明書被覆の有効探索と有限記号式によるfiltration認証が外部文献で同じ形に定式化されているかは未確認。楕円Sklyanin双対の無限filtrationと有限filtrationの不存在については本文に証明を与えたが、Piontkovski03 Question 7.3への既出解決の有無を含めた新規性の調査は継続する。検索で既出例を発見できなかったことを、現在の未解決性や本研究の優先権の根拠にはしない。

正規拡大の有限認識にはLe Bruyn–Smith–Van den Bergh、Cassidy–Shelton、Ardizzoni–Saracco–Ştefanによる先行定理がある。本稿の任意次元二項係数型への適用、一般次数mの非中心正規元の上界、indexed正規族と周期制約は、既存の特殊化・直接の一般化・追加の主張を区別して位置付ける。同じ形の既出定理がないことは確定していない。

楕円切断代数の証明では、Butler94の安定性定理と§6の評価核法を外部入力・先行方法として明示する。任意の次数4束列の全線型分解と有限グラフ認識についての確認範囲は上のButler節に記した。これらを二つの二次正規切断の有限認識へ接続する `enr-two-normal-criterion` は、途中商のKoszul性を仮定せずTorの次数上界を使う本文内の証明である。この組合せと同形の既出認識定理がないことは確認していない。

高次数の場合の標準Ext類の正規性はCassidy–Shelton §6からの帰結であり、本稿の独立した先行結果とは扱わない。商K₂・二項係数型双対・超曲面Hilbert式とm≥dまたは偶数mからKoszul性を持ち上げる数値条件、Frobenius性を加えた2m>dへの強化、および正規元の有限正則性判定との組合せについては、今回の検索と確認では同一の既出定理を特定できていない。これは初出の確認ではない。商のK₂性・全Hilbert式を有限に認証することと、与えられた認証を用いて拡大を有限認識することを区別する。

有限な代数・加群Gröbner基底、周期行列、Cassidy–Sheltonの条件を組み合わせる証明書は、既知の判定法を用いて本稿で完全性と有効性を説明するものである。同じ形の既出定式化の有無は未確認であり、周期分解と有限加群基底の存在を全対象に保証するものではない。Phanのessential基底による方法、Tate・Ferraro–Mooreの超曲面分解、Shamashの高次ホモトピー構成そのものを新規成果としない。任意次元・有限頂点でのtwistを含む高次ホモトピーの有限幅とK₂生成の明示、および固定曲線上の中心模型の有限型被覆の障害についても、同一の既出定式化と優先権は未確認である。S(1,2,3)の有限体還元と行列恒等式は本repoで再現可能にした計算証明書であり、既知Sklyanin代数の例そのものの新規性とは区別する。

## 次数不保存の切断代数に対する非Koszul反例の位置づけ

本文 `gic-unbalanced-exact-graph` は、二節点曲線の多重次数(1,3)、(3,1)を交互に並べた切断代数について、正確な同型グラフと全行Hilbert値4nがあってもKoszulとは限らないことを示す。証明は隣接する支持切断二空間の積零から、二次双対の自由二矢商を作る。Fourier–Mukai半安定性を失うという既知の一般的注意だけでなく、この具体的切断代数の非Koszul性を直接証明した点を区別する。次数保存条件を満たさない全列の非Koszul性や、この明示例の初出は主張しない。対応する既出例の有無・新規性は未確認である。

Polishchuk, *Noncommutative two-tori with real multiplication as noncommutative projective varieties* の [arXiv:math/0212306v1](https://arxiv.org/pdf/math/0212306v1)、§1.1、Proposition 2.3、Theorem 2.4(c)を一次確認した。対象は滑らかな楕円曲線X上の安定対象ℱと導来自己同値Fであり、同命題の条件の下で、N=tr π(F)、M=χ(ℱ,Fℱ)に対しKoszul性とM≥N+2が同値となる。通常の滑らかな曲線のtwisted homogeneous coordinate ringではℱ=O_X、F=L⊗τ*からN=2、M=deg Lとなり、次数4の場合はこの既知結果に含まれる。今回の二成分曲線はその仮定外である。定理番号は版により異なり、刊行版をTheorem 3.4として参照する文献があるため、ここでは一次確認したarXiv v1のTheorem 2.4(c)に固定する。HRLST09の半安定性保存も任意の数値類のtensor積に対する主張ではなく、同論文のRemark 1.17前後の注意と区別する。

Van den Bergh, *Non-Commutative Quadrics* の [arXiv:0807.3753v3](https://arxiv.org/pdf/0807.3753v3)、Proposition 1.2（本文Proposition 5.1.2）、§5.4、Lemma 5.4.9を一次確認した。三次元三次AS正則Z代数を構成する次数2のelliptic quadrupleには、各既約成分上でdeg L₀=deg L₂というregularity条件がある。§5.5のhelix関係から隣接二束の積は共通多重次数を持つので、今回の(1,3)と(3,1)の交互列へこの構成をそのまま適用できない。Lemma 5.4.9はnonregularityを成分ごとに支持を分離した切断の零積により特徴付けており、支持分離による零積という機構は近縁の既知結果として位置付ける。本稿で証明したのは、指定した次数4の切断代数における二次双対の自由商とHilbert恒等式の矛盾であり、上記文献からこの具体的非Koszul例が既出かどうかまでは確定していない。
