# as-decidability

**AS正則Z代数の有限認識と有効分類** — 2026-12-15 / v0.128

研究の入口は [research/PLAN.md](research/PLAN.md)。複素数体上で、多項式環と同じ二項係数型の線型最小分解を持つAS正則Z代数を、任意の大域次元について有限計算で分類できるかを研究する。正本は本repoのmainである。

**当面の主軸。** 一般次元の全対象の有限認識と有効分類を長期目標とし、Feigin–Odesskii 楕円代数の構造とモジュライを優先する。[独立稿](papers/fo-regularity.tex) で全パラメータでの PBW 予想を Hilbert 級数の意味で解き、Koszul 性、AS 正則性、通常の Calabi–Yau 性を示した。[第二稿](papers/fo-components.tex) で $k<n-1$ の楕円族の成分性と一般の indexed 同型類からの復元を示した。[第三稿](papers/fo-domains.tex) では全 $n,k$ と全標点で両側 Noether 性・整域性と動く旗の線型商の臨界性を証明した。$k<n-1$ のとき中心上有限性は標点の捩れ性と同値である。全捩れ点で PI 次数と中心の Hilbert 級数を決定し、中心の正規性と Gorenstein 性を示した。[到達基準](research/PLAN.md#当面の主軸と到達基準) と [検証範囲](research/VALIDATION.md) を参照。

**研究運用。** Codexが理論・計算・反例探索・文献調査・検証・執筆を一貫して自律的に遂行し、Chatは最新の研究成果を基に研究戦略を評価・再設計する。必要に応じてChatも独立研究を行うが、主担当の作業を妨げない。通常の研究にChat待ちや個別承認を要求しない。実行規則は [AGENTS.md](AGENTS.md#codex主担当chat戦略評価の運用)、研究上の分担は [PLAN](research/PLAN.md#研究遂行と戦略評価の分担) に記す。

**統合目標（方針 v0.128）。** 任意次元の標識付き非可換射影空間の有効モジュライ理論を構築する。有限認識（またはその限界）、成分認識、GIT・退化、古典点を含む連結成分、成分数の漸近、分解と次元帰納の七課題と優先順位・達成基準・公表構成案は [研究方針の統合目標](research/PLAN.md#統合目標と研究課題の階層) に集約する。全候補では有界巡回商の自動存在と、固定次元で任意に遅い初回 bar 障害を優先する。

**課題の採否。** 特定次元にしか成り立たず一般化につながらないことが確定した課題は追求しない。一般化可能性が未確定の低次元実験は、任意dで目指す候補命題、有限の検証範囲、継続・停止条件を先に明記して行う。個別層の分類や最適cutoffの決定を単独の次課題にしない。既存の有効な証明・反例・再現入力は、一般原理の検証と方法の限界を理解する資産として保持する。

## nc-p3の全四窓認識から一般次元へ

[nc-p3の固定版](https://github.com/uedakazushi/nc-p3/blob/3cdd84b55b6ff4b3fbc1d2a0a610c77cf3c8a7dc/sections/global_as_orbits.tex) の `thm:global-as-recognition` と `cor:effective-global-bar-search` を、四次元の有効認識を与える外部入力として採用する。固定as4全分類を使わないという上流の主張と直接依存を点検したが、幾何学的被覆の全依存は再監査していない。以下の四次元入力を用いる結論は、その定理に依存する。

- **全次元共通の有限検査。** [sbr-block](papers/sections/small-block-recognition.tex) は、適当な位置別基底で大きさ4以下の因子からなる全順序の積を持つ候補部分 $S_d$ を有効可構成に認識し、$S_d\cap K_d=S_d\cap U_{d,N_*}$、$N_*=\max_{m\le4}N_m$ を与える。色分解は入力に不要。$N_*$ は次元 $d$ に依存しないが、今回その数値を計算したものではない。上流に現れる16・21とも同一視しない。
- **近傍と商ファイバー。** 同節の `sbr-open` は $\operatorname{int}_{Q_d}(S_d)$ に同じ検査を広げる。`sbr-saturation` は既存の四次元半安定性・積の閉包定理も用い、認証済み部分 $C_d=S_d\cap U_{d,N_*}$ と同じGIT商点に写る全候補を認証する。閉軌道が小さい因子の積を持たない場合は残る。
- **非分裂な商への拡張。** [wqr-finite、wqr-four](papers/sections/weight-quotient-recognition.tex) は、共通重みと外積指標・先頭切断階数の下で、最低重みから作る純色因子への商があれば、分裂を仮定せず全有限bar検査を双方向に移す。四の因子にだけ商条件を課し、全因子の大きさが四以下なら、同じ $N_4$ で全次元を認識できる。商がない場合も、初回障害の相殺は混合対角から $\operatorname{Tor}_{n-1,n}$ への流入に限られる。
- **二つの正則PBW反例。** [非分裂商](papers/sections/weight-quotient-examples.tex) と [商の不存在](papers/sections/weight-quotient-obstruction.tex) を一般次元で構成した。前者では任意の安定化トーラスでも中央重複度を分けられず、後者では端を商で除くとsocleが二次元となる。全幅・全位置の切断階数条件を満たすが、いずれも既存認証域内の例であり、一般有限認識への反例ではない。
- **初回相殺を小行列へ圧縮。** [対角核と流入](papers/sections/weight-transgression.tex) は、因子を通じて最初の失敗次数 $n$ において、流入の総階数を $\rho=P+M-\kappa$ と正確に与える。$P$ は純色対角Tor、$M$ は混合対角Tor、$\kappa$ は元の代数の対角核の次元である。$K_r=\ker(K_{r-1}\otimes V\to K_{r-2}\otimes E_2)$ の再帰により、全barを作らず二次乗法から計算できる。重複度 $(1,4,1)$、$n=7$ の重み零部分は928行680列になる。有限群の表現が流入元と障害を分離すれば、商なしでも相殺を排除できる。
- **双方向補正を禁じる方針の反例。** [共存する二つの補正](papers/sections/weight-feedback.tex) は、純色関係から混合積への補正とその逆向き補正が同時に非零でも、一般次元で二項係数型Frobenius・Koszul・全切断階数が成立する族を与える。中央作用を有限位数としても両補正が共存する。この族の中央因子はKoszulであり、実際の初回障害の相殺例ではない。
- **重み零環への次元降下。** [wzr-main、wzr-first](papers/sections/weight-zero-reduction.tex) は重複度 $(1,m,1)$ の昇順基底を持つ全候補を、幅四の指標検査と双対の重み零環の大域次元 $d-1$、AS指数 $d$ の正則性で認識する。劣指数増大と二本の対角線へのTorの集中も必要十分。環の提示は三次までで作れ、幅 $\max(d,4)$ の検査後は最初の失敗次数も保存する。中央因子への降下は不要。重み零環の全次数判定を残す。
- **二項係数型への再帰。** [wsr-main、wsr-unfold、wsr-two](papers/sections/weight-square-root.tex) により上の三重み族で、正規元 $T$ を保つ一位置移動の平方根条件を一つの可逆行列で判定できる。成立すれば $Q_{d-1}$ へ全有限bar検査を移し、一様打切りは $\max(4,N_{d-1})$ で足りる。常に各位置二頂点へは移せるが、各位置一頂点の認識をそのまま使えない。[厳密検算](code/verify_weight_square_root.py) を伴う奇置換の例では、全 $d\ge5$ で正則でも平方根を持たない。
- **商なしの中央降下を片側正則性へ帰着。** [端加群による降下](papers/sections/weight-end-descent.tex) は、共通重み $(-1,0,1)$、重複度 $(1,m,1)$ の昇順基底の下で、中央因子 $D$ のTorを端加群のTorから重み別に回復する。全体 $E$ がKoszulなら、$D$ のKoszul性は $A=E^!$ の端の一次の元 $Z$ による左乗法の単射性と同値になる。共通有限周期を持つindexed版も成立し、双側indexed Noether条件の下では既存の `is-path` により $E$ と $D$ のKoszul性が同値となる。Noether条件の自動性や有限判定は結論しない。
- **素な双対からの降下。** 同節の `wed-prime` は、全体 $E$ がKoszulの下で、有限周期を折り畳んだ双対 $A=E^!$ が素なら中央因子もKoszulとする。降下の失敗は、正重みの右零化イデアル $N$ と負重みの左零化イデアル $K$ を同時に非零とし、$(AN)(KA)=0$ を強制する。Frobeniusの場合には両側イデアル自身も正負に分かれ、逆積も零となる。Noether性は要らないが、素性の自動性や有限認証は未解決。
- **障害の誘導加群構造と無限持続。** `wed-band` は中央因子のTorを内部次数 $i,i+1$ に限り、`wed-defect-persistence` は欠損一が一度現れると全ての後続次数に残ることを示す。`wed-ann-free`、`wed-induced` は $N=B\otimes_S T_X=B\otimes_{D^!}A/(ZA)$ を与える。$T_X$ は端の一変数道代数で、通常gradedでは $\mathbb k[X]$。$N$ が右 $T_X$ 上有限生成なら降下が従う。有限Tor正則性だけからの一般的なKoszul降下は結論せず、KWZ Question 5.15と可換版のAvramov–Peevaを [LITERATURE](research/LITERATURE.md) で比較する。
- **自己準同型環を経由する方法の障害。** [端の自己準同型環](papers/sections/weight-endomorphism-obstruction.tex) は、$M=E/xE$ の自己準同型環が $D\oplus\ker R_{\bar q}\,z$ となることを示す。$zx$ の中央補正 $\bar q$ が非零なら、この環は一次生成ですらなく、Koszul性をこの環へ移す方針は成立しない。
- **既存の悪い四因子は使用不可。** [切断階数と周期](papers/sections/weight-factor-obstructions.tex) は、既存の四つの非Koszul境界が幅三で必要な第一切断階数に違反し、総幅によらず `wb-factor` の因子になれないことを示す。最小周期も正確に四であり、総幅六の中央因子には周期だけでも適合しない。928行680列の数値は、別の階数・周期適合因子が存在する場合の条件付き検査目標である。
- **四文字共鳴の開近傍。** [q4n-open、q4n-prime](papers/sections/four-block-neighborhoods.tex) は、共鳴の零和格子で同一視される文字の各組が四以下なら、量子点に有効なKoszul開近傍を与える。全 $d\ge7$ に有理数上の明示族があり、その近傍全体が一周期表示を持つ。この近傍の認証に純色商は不要。
- **任意の認証族への退化。** [oc-uniform、oc-certificate](papers/sections/orbit-closure-certificates.tex) は、有効可構成な認証族へ射影軌道閉包が達するかを有限判定する。全 $Q_d$ で $D_d=d^{d^3-1}$ 次の式の核が軌道閉包とindexed同型を区別する。$D_d$ はKoszul性のbar打切りではない。
- **有限安定化群と通常graded表示。** [fob-order、fob-graded](papers/sections/finite-orbit-bounds.tex) は、$d\ge3$ で有限射影安定化群の位数を $B_d=\sum_{j=0}^{d^2-1}\binom{d^2-1}{j}^{d}$ 以下に抑える。同じ上界は対応する全通常gradedファイバーの同型類数にも使える。有限性を仮定していない点にこの上界を適用しない。

一般次元の全候補認識は未解決。次は $(1,m,1)$ で生じる正負の零積両側イデアルの不存在、または端零化イデアルの一変数道代数上の有限生成を調べる。素性を仮定した降下を全候補の有限認識とは扱わない。反例方向では因子の切断階数・周期を先に検査する。五以上の因子、両端が多重な重み分解、認証済みGIT領域の外側も残る。商条件の自動性、二方向補正の同時排除、自己準同型環全体へのKoszul移送には戻らない。証明点検・厳密計算・組版の範囲は [VALIDATION](research/VALIDATION.md)、外部入力の照合は [LITERATURE](research/LITERATURE.md) に分ける。

既存の端加群・境界例の検算は `python3 -B code/verify_weight_end_descent.py --max-degree 5 --prime 1009` で再現する。有理係数の端加群・自己準同型環、既知Koszul例の次数一〜四での双対乗法の核、除外四例の明示点での全小行列式を検査する。既存の検算は `python3 code/verify_weight_feedback.py`（形式係数環で27曖昧性・全対合）、`python3 code/verify_weight_diagonal.py --max-degree 7 --prime 1009`（既知正例の対角核）、`python3 code/verify_weight_quotient_examples.py`（56重なり・64対合行）、`python3 code/verify_four_block_resonances.py`（d=7,8,10,16の全候補共鳴）で再現する。これらは実相殺の構成、全次数の正則性の計算的証明、数値 $N_4$ の計算、一般定理の形式証明ではない。

## 全対象に対する有限認識

**正則点の閉包での非有界性。** [br-split、br-variation、br-klein](papers/sections/bar-retract.tex) は有限個のbarサイクルから自己拡大代数の自由な商と切断を与える。Klein族の第五点では対角四文字、欠損一の八文字で成立し、欠損が非有界である。どの可換Noether局所環上でもこの点を特殊ファイバーとする有限自由な二次Frobenius族で片側の相対Koszul完全性を実現できない。[有理数での検算](code/verify_klein_bar_retract.py)は幅八までを使う。初回が四なので有限認識の反例にはならない。

**任意次元の初回障害と次の段。** [cyd-window、cyd-cutoff](papers/sections/cyclic-decision.tex) と [fir-cut、fir-successor、fir-gap](papers/sections/first-relations.tex) は、特殊点の増大を問わず、初回が十分遅ければ二次双対の最小分解でその非対角生成元の各段に続く段が必要であることを示す。初回幅 $s$ に対して次の幅までの差は $O_d(s^{1-1/d})$ 以下。非対角の段が互いに隣接しないことが既知の範囲では有限認識が得られる。全対象でこの仮定を検査できるとはしていない。

**隣接する二段を許す判定。** [pk-paths、pk-bound、pk-moments、pk-cutoff](papers/sections/packed-cuts.tex) は、初回未満の非零な経路の積が非零なら、十分遅い初回の各段に対し次段の本数が真に増えることを示す。指定した行列単位の倍を含む短い経路の表現でもよい。幅 $s$ から $\lfloor 3s/2\rfloor$ までの非対角Torは合計六次元以上。三連続段がなく各段の総次元が一様有界な範囲では有限認識を得る。仮定を全点には課さない。

**周期表示の初回と零因子。** [pk-jump、pk-neighbour、pk-side、pk-family](papers/sections/packed-cuts.tex) では正則点の閉包で初回に生じる経路を両側から延ばす。全頂点を合わせて初回が一本、その次に二本の一次関係がある最短の六本の配置には、初回未満の積に零因子がなく初回が十分遅いとき、同じ側の独立な二文字がその経路を消すことが必要。族の閉包上での検査幅と、閉包を特定していない場合の検査幅の存在を区別する。

**複数頂点で同時に生じる初回。** [sj-short、sj-period、sj-test](papers/sections/simultaneous-jumps.tex) は、初回の前後の積に零因子がなく、第三段から第五段までの生成幅と本数が所定の範囲にある場合を扱う。正則点の閉包での十分遅い初回には、階数二以下の二次関係か、各位置を二次元に制限した三次関係が必要。前者がなく第七段までを指定の上限で抑えると、初回が全頂点に現れ、周期全体で四次の交わりが生じる。

**二項係数型を外した場合。** [fir-product、fir-witness、fir-series](papers/sections/first-relations.tex) は固定した対称Frobenius族の自己拡大代数を計算する。その有限生成性、二次双対の滑らかさとHilbert級数の有理性、単純のPoincaré級数のD有限性を同じ $\Sigma^0_2$ 完全集合で実現した。全点で滑らかな別の族では両級数が有理的でも欠損の有界性は判定不能。

**全サイズでの比較先の制約。** [mv-tails、mv-parameters、mv-sizes、mv-sklyanin](papers/sections/moving-targets.tex) で、二変数多項式環まで降りるには非可算個の異なる臨界加群の尾部が必要となる。量子多項式環の全体を一段降下で覆う整域の比較先には $\binom{d-2}2$ 個の独立なパラメータが必要で、この数で足りる。可換多項式環へは全サイズを決定した。無限位数の四次元Sklyanin代数 $s\ge1$ 個と中心変数 $r$ 個の積からは、二次関係を保つ一文字の全射で比較できる可換多項式環の最大変数数は $\max\{2,s+r\}$。多段を直接降りる全射だけで正則性を認証する主張は含まない。[厳密検算](code/verify_moving_targets.py) は量子の場合を扱う。

**相対完全性なしの特殊化。** [ds-flat、ds-reduced、ds-pair、ds-indexed](papers/sections/derived-specialization.tex) で、一般点が正則な複素既約族について、特殊点の二次双対が半素で欠損が高々二なら経路次元の増加を排除した。初回幅の欠損一の二つの類が頂点で接続できるなら失敗には $d\ge7$、非零な経路の積が消えないか左古典商環が単純Artinなら $d\ge8$ が必要。通常表示では接続が自動。[ds-both、ds-five、ds-two-residues](papers/sections/derived-specialization.tex) で、周期五の五次元では初回幅は五を法として一、初回の始点は一つに限られる。さらに接続可能な非零斉次経路の積が消えない場合は、[ri-rank、ri-pivot、ri-four、ri-special](papers/sections/rank-intersection.tex) によりこの最後の剰余類も排除でき、周期五の全ての始点で正則性が保たれる。[交叉の整数証明書](code/verify_rank_intersection.py) を含む。[ds-tail、ds-ratios](papers/sections/derived-specialization.tex) は標準経路次元と頂点環との高次Torの消滅の下で、距離 $l$ が $3l\le d-2$ なら捩れ指数を問わず通常の積の非消滅を与える。一般の周期表示での相殺と、欠損の上界の有限判定は残る。

**中間の正則点を経ない有限認識。** [ts-main、ts-scalar、ts-jump、ts-effective](papers/sections/two-step-action.tex) によって、任意の $1\le c<d$ について、$d-c$ 次元への一文字の全射、最初の $c$ 段の部分旗の移動と二文字の階数条件から、比較先の全ての有限検査幅をそのまま移せる。スカラーで二段降りる場合は三文字までの局所条件から必要な移動が従い、周期なしの存在域も有効可構成。行列の場合には二種類の移動に対する有限証明書を与えた。ts-four は下記の反例でも補助次元四で二変数に届く。さらに ts-square、ts-exception は整域上の一次の正方行列の核を有限幅で検出し、楕円四次上の次数四の束で作る乗法の非単射点を一点に決める。一方、比較先が完全な行列の旗を持てば元の候補にも旗がある（ts-flags）。全認識域の拡大と一段降下の反復を越えたことを区別する。[係数の検算](code/verify_two_step_action.py) も参照。

**全ての一段降下が失敗する正則点。** [ed-curve、ed-main](papers/sections/elliptic-no-descent.tex) により、無限位数の四次元Sklyanin代数からは、補助次元・周期を制限せず二次関係の保存だけを課しても、どの三次元正則点にも一文字の全射で降りられない。二変数への直接比較は存在する。一方、[bt-dichotomy、bt-pencil、bt-quotient](papers/sections/critical-tails.tex) は任意次元の右次数付きNoetherな正則点で、所定の右加群間の単射の鉛筆またはGK次元二の斉次両側商から、重複度に共通の上界を持つ連続体濃度の臨界尾部を導く。こうした尾部の存在から一段降下は従わず、一段降下の失敗から有限認識の不可能性も従わない。

**周期を仮定しない次元降下。** [oa-detect、oa-main、oa-top、oa-moving](papers/sections/one-step-action.tex) で $d-1$ 次元への行列係数の一文字の全射に、二次関係の保存と一つの交叉の消滅を課す。補助次元を固定すれば両側無限列の存在を有限判定でき、比較先で合格する全ての検査幅をそのまま使える。正則な比較先では両隣を基底変更を除いて復元できる。無限位数の三次元Sklyanin代数から二変数多項式環へは、任意の有限周期で解がない一方、周期を外せば最小サイズ3で降りる。全ての正則点が一段ずつ降りるという主張には上記の反例がある。[厳密検算](code/verify_one_step_action.py) も参照。

**中心性を使わない有限認識。** [右射影加群上の片側有限な作用](papers/sections/finite-action.tex) により、基礎環が重み付き量子多項式環なら、有限次元の商の級数と最大シフト＋重みの総和までのbar検査で認識できる。この基礎環を全て使っても斉次化したWeyl代数は漏れる。基礎環を広げると、全 $d\ge8$ でこの障害とスカラーの旗の障害を併せ持つ例にも適用できる。[厳密検算](code/verify_finite_action.py) を添えた。

**反復した捩りの閉包。** [有限群と均衡代表](papers/sections/compact-comparisons.tex) により、有限群のリストを任意に指定し、各段で全ての許容次数分解とコサイクルを動かせる。楕円代数では固定曲線ごとに射影退化の閉包を同じ幅で認識する。量子多項式環では交換倍率の極を経路の行列式で除き、軌道和の閉包を認識する。有限群は非可換でもよい。

**動く旗の特殊化。** [閉じた移動の反復](papers/sections/flag-limits.tex) を全候補で有限回行い、スカラーの旗を持つ点の閉包を含む閉集合を計算できる。残る階数の跳びを持つ正則点があれば、右次数付きcoherent性または巡回加群のgrade下界が破れる。[積と巡回商](papers/sections/flag-products.tex) では、各 $d\ge6$ で全ての $0\le g\le d$ に級数 $(1-t)^{-g}$ の線型巡回商があっても、この閉集合に入らない正則点を構成した。

**行列による比較と下界。** [最高次直線の比較](papers/sections/matrix-transfer.tex) は二候補で全幅のbar判定を双方向に移し、可換二次完全交叉の双対全体を多項式環と結ぶ。同じ入力からのアーベル群による一回の捩りが有限個にとどまる場合にも、正次元の同型類の族へ届く。一方、[二次式の階数](papers/sections/clifford-bounds.tex) により、全正則点を覆う巡回商の上界には $2^{d/2-O(\sqrt d)}$ が必要である。固定 $d$ の上界の不存在や有限認識の否定は意味しない。

**楕円代数の全点正則性。** 任意の互いに素な $n>k\ge1$、複素楕円曲線 $C$、全ての $\tau\in C$ に対し、Feigin–Odesskii 代数 $Q_{n,k}(C,\tau)$ の二項係数型AS正則性を示した。[動く旗の三次判定](papers/sections/flag-recognition.tex)、[関係の二分割](papers/sections/fo-theta.tex)、[Koszul性](papers/sections/fo-general.tex)、[最高対合](papers/sections/fo-pairing.tex) が証明の順序。[全曲線を含む有効分類](papers/sections/fo-moduli.tex) によりこの族の indexed 同型類は次元二以下の有効可構成集合で表せる。$n=2k+1$ では [対称積への商の核](papers/sections/fo-geometric.tex) の左右の分解も決定した。一般の $Q_d$ 全体の認識は未解決。

**標点と同型類。** [二次双対の次数公式](papers/sections/fo-degree.tex) により、固定した滑らかな複素楕円曲線上で $Q_{n,k}$ の最高次直線が与える射の次数は、$1,\ldots,n-1$ を $n$ を法として $k$ 倍したときに順序を保つ対の数の $n^2/3$ 倍。$k<n-1$ では標点からindexed同型類の曲線への射は有限で、像の正規化は射影直線になる。[各層の整数検算](code/verify_elliptic_degrees.py) を付す。

**曲線も動かした楕円代数の全境界。** [一辺の安定性](papers/sections/fo-stability.tex) と [節点に向かう標点の排除](papers/sections/fo-reduction.tex) から、全曲線・全標点の楕円代数へ退化する候補を集めてから閉じた領域で、有限認識と有効分類を得た。正則な境界の判定には、元の族に加えて交換指数 $n-a-[ka]_n$ の一変数量子多項式環への退化を調べればよい。[二つの端での規格化](papers/sections/fo-annulus.tex)、[行列式の増大](papers/sections/fo-cusp.tex)、[整数検算](code/verify_elliptic_cusp.py) を参照。

**標点と基底を動かしたときの境界。** [軌道関係の閉包の有限幅比較](papers/sections/path-separation.tex) から、各滑らかな楕円曲線上で [楕円代数へ退化する全候補の閉包](papers/sections/fo-separation.tex) を有限認識できる。幅は次元だけから計算できる。曲線を固定して閉包を取った後に曲線を動かす。

**点加群がない成分での認識。** 奇数 $m\ge3$、$d=m^2$ で、[行列の旗の最小段差と巡回商の最小上界](papers/sections/flag-twist.tex) がともに $m$ になる。これらは [既約成分](papers/sections/flag-component.tex) を与え、その安定な開部分は小さい因子の積の認証域からも外れる。[多安定点の決定](papers/sections/flag-boundary.tex) と [行列式の比較](papers/sections/flag-specialization.tex) により、成分の全境界を含めて有限認識・有効分類できる。$B(d)$ があれば全ての十分大きな $d$ で少なくとも $\sqrt d$ のオーダーで増える。

**捩りによる認識域の拡張。** [量子多項式環の全てのアーベル群による捩り](papers/sections/flag-abelian.tex) の軌道和の閉包で有限認識・有効分類を得た。[一般の認識域](papers/sections/twist-universal.tex) では、位置ごとに次数を選んで一回捩る操作を同じ有限次数で扱える。

**再帰と有界な巡回商。** [bp-closed、bp-uniform、bp-search](papers/sections/bounded-points.tex) は、各次数で次元が1以上 $B$ 以下の巡回商を持つ候補の集合 $P_B$ が相対閉であることを示す。各正則点で右正則加群または cor-width の加群に正確な再帰があれば、固定 $d$ ごとに一つの $B(d)$ で $\overline{K_d}\subset P_{B(d)}$ となる。固定した $B$ では $d,B$ から切断幅を計算できる。各正則点で何らかの有界巡回商があるなら、$U_{d,n}\subset P_B$ となる対の探索で一つの $B(d)$ が求まる。仮定なしの停止は未証明。正則点の閉包で全ての $P_B$ から外れる点があれば、再帰による全被覆を反証できる。

**低い増大度の加群の有限表示。** [ctai-window、ctai-family、ctai-recursion](papers/sections/constant-tails.tex) は左次数付きNoether性と左の指定加群のgrade条件の下で、最終定数の右加群の有限延長を判定し、右Noether性なしにその再帰を構成する。[pb-pure、pb-small、pb-rank](papers/sections/pure-bound.tex) は両側の強いNoether性とExtの条件の下で、Hilbert関数を固定した臨界加群の生成・関係次数を抑える。純加群では最高位の多重度を捉える次数を指定する必要がある。[ub-tree、ub-root](papers/sections/unbounded-branches.tex) は全 $d\ge4$ で、右正則加群から始めた分解の木が有限個の級数と移動量でも生成次数が非有界になることを示す。別の再帰による認証は可能である。

**右正則加群一つからの認証。** $d\ge3$ で [psr-main、psr-short](papers/sections/projective-recursion.tex) により、二次双対 $A=E^!$ の右正則加群に正確な再帰があり、その型の全点で第 $d-2$ 段までのTorの内部次数が有界な正則点全体が、有効に列挙できる可構成集合の和となる。上界の事前計算は不要。一点で $A$ が右Noetherなら、そこでの再帰だけで足りる。馬蹄補題で増える射影の移動が正なので、初回失敗幅より前の経路次元で補正できる。判定に使うのは各始点の $L_0,\ldots,L_{d-3}$ である。全正則点の被覆は未証明。

**再帰の必要条件と移送。** [rc-descent、rc-chains、rc-regular](papers/sections/recursive-chains.tex) により、正確な再帰から各極位数の部分商と降鎖を取り出せる。右次数付きNoetherな正則点では、右正則加群または cor-width の $L$ に再帰があれば、斉次部分加群の降鎖で測る右Krull次元は $d$ となる。[rt-count、rt-transfer、rt-stable](papers/sections/recursive-transfer.tex) は片側で余核を取った三頂点の代数で初回の各欠損を重み一で測り、十分高い次数の同型によって再帰を移す。$L$ 自体の再帰から移すときは正移動した直和因子を許す。

**三頂点で測る初回欠損。** $d\ge3$ で [bep-delta、bep-algebra](papers/sections/balanced-endpoints.tex) は任意の $Q_d$ に適用できる。幅 $d(d-1)$ までの合格後、三頂点の二次代数の重み付きHilbert関数を、計算可能な標準有理級数で係数ごとに上から抑えることが必要十分。両端の余核は各側で $m=\lceil(d-3)/2\rceil$ 段まで使う。初回の失敗幅では欠損 $j$ の次元がそれぞれ $1+2\min(j-1,2m-j+1)$ 倍で超過に寄与し、相殺はない。全幅の上界の検証が残る。

**加群の族による生成と限界。** [mr-search、mr-critical](papers/sections/module-recursion.tex) により、可構成な族の全点で次の分解が選べることを有限に検査し、幅移動と濾過による全次数の上界の証明書を有効に列挙できる。補助の族の点は毎回変えてよい。[orc-main、orc-positive、orc-restrict](papers/sections/ore-recursion.tex) では二項係数型の正則な四文字のOre拡大で、任意の正次数の一般元で割った巡回加群が正確な級数のこの再帰を持たない。同じ例の認識用の加群には再帰がある。障害は任意の $d\ge4$ にも移る。全正則点で認識用の加群に証明書があるかは未解決。

**初回幅での低増大のイデアル。** [ti-end、ti-rank、ti-ideal、ti-prime](papers/sections/thin-ideal.tex) は接続可能な経路の積の非消滅を仮定しない。劣指数増大の二次双対で初回幅 $w$ に欠損 $d-2$ が現れると、幅 $w-d+1$ の非零元で各幅の次元が有界な右イデアルを生成するものがある。半素ならその両側イデアルでも成り立つ。素環で各幅の次元が非有界ならこの欠損はない。

**任意の切れ目と一頂点への帰着。** [rcu-compare、rcu-only、rcu-one、rcu-action](papers/sections/retained-cuts.tex) は全 $Q_d$ で成立する。元の周期を保つ平行移動を用い、密度を任意に小さくできる一つの周期的な頂点集合への制限で、単純の第3段から第 $d$ 段までに非対角Torがないことが必要十分となる。別の帰着では元の幅 $d^2$ までの検査と、通常の連結次数付き代数 $B_a=A_{0,da}$ 上で $d$ 個ずつの両端加群の間の第1段から第 $d-2$ 段までのTorでよい。代数と両端加群は幅 $2d$ までで有限表示できる。両端の正次数の作用で正のTorが消されるので、対応する核の生成幅上界が得られれば打切りに使える。全候補でこの上界を有効に計算する段階が残る。

**初回の欠損と係数環上の判定。** [fd-top、fd-derive、fd-free](papers/sections/first-derivation.tex) で初回幅での正の欠損は無条件に $d-2$ 以下。最大値 $d-2$ が現れると負次数の左加群射を構成でき、接続できる非零斉次経路の積が常に非零なら自由代数を生成する二本の閉路がある。[fx-test、fx-strand、fx-socle](papers/sections/first-extension.tex) は基底の随伴素点を別に扱い、テンソル冪を使わず、相対微分の余核の係数環上の一次のExtで初回幅を検出する。被約基底で全成分の一般点がKoszulなら、[rcu-torsion、rcu-count、rcu-delta](papers/sections/retained-cuts.tex) により、任意の $j+1$ 個の切れ目で作る最高余核の捩れが初回幅の同じExtを回復する。体上では隣り合う二つの切れ目個数での対角Torの標準値との差を足すと欠損 $j$ の次元になる。

**分数環の成分を置換する場合。** [twf-main、twf-top、twf-local、twf-diagonal](papers/sections/twisted-fractions.tex) により、半素商の両側古典商環が半単純Artinなら、層ごとに異なる自己同型で右作用をねじったイデアルの濾過でも、片側相対完全性と有限の厚みによる検出からKoszul性が従い、商の核も零となる。分数環の各単純成分の対角双加群は射影次元 $d$ を持つ。

**全候補での一元の消滅判定。** 任意の $d\ge2$ で、最初の失敗次数は[先頭の関係空間への射影](papers/sections/compat-basis.tex)が他の関係を個々に保てなくなる最小の幅である。[有限表示加群](papers/sections/projection-module.tex)に移すと、各始点で一つの元に一周期の積を何度掛けても消えないことが正則性と同値になる。指定した元を残す有限次元商の存在は、次元上界 $m$ に対し幅 $2m+2$ までの射影係数の階数で判定できる。

**全ての $d\ge3$ での反例と位置ごとの判定。** [楕円並進](papers/sections/pm-elliptic.tex) により、正則な $S(1,2,3)$ とその多項式拡大では、どの次元の商でもこの方法は失敗する。[三文字の方法](papers/sections/periodic-obstruction.tex) も全ての有限補助次元・全周期で失敗し、係数行列を特異にしても解消できない。一方、[周期を課さない行列による認証](papers/sections/nonperiodic-projection.tex) は、全始点で後続の作用を共有し各切断位置の階数上界を固定すれば有効可構成である。この方式での全正則点の被覆と、一般の有効な認識次数は未解決である。

**三文字から全次数を認証する。** [三文字の縮約](papers/sections/three-cert.tex) では補助空間上の行列 $Q$ と隣接二文字の作用を用いる。三つの条件が成立し、$[N]_Q=I+Q+\cdots+Q^{N-1}$ が全ての正整数 $N$ で非零なら、全次数のKoszul複体を縮約できる。$Q$ が可逆なら解は一辺から一意に復元される。行列の可換性も組紐関係も不要で、代数的数の一点で補助空間の次元と周期を固定するとこの証明書の存在を決定できる。非正則点で三条件を満たせば、全ての失敗次数が二以上の共通の約数を持つ。[非零スカラーの場合](papers/sections/tc-period.tex)は、連続する $2d$ 辺と射影安定化群の一元で整数位置全体の解の存在を判定でき、周期の事前指定を要しない。共役を変数に含めない有限区間の検査長も $d$ から計算できる。

**スカラーによる全被覆の反例。** [全幅のトレース](papers/sections/tc-trace.tex)と[一辺の線型条件](papers/sections/tc-partial.tex)により、射影安定化群が有限なら非零スカラーの認証は $q=1$、周期 $2d$ の有限系に帰着する。[零スカラーの階数障害](papers/sections/tc-zero.tex)と[楕円曲線上の証明](papers/sections/sklyanin-slide.tex)により、正則な $S(1,2,3)$ はどのスカラーでも三条件を満たさない。このスカラーの結論は任意の整数位置の列について成立する。[補助次元二の局所解](papers/sections/aux-local.tex) は左右どちらにも一辺延長できない。

**全候補で隣接条件が要求する微分。** $d\ge3$ では、一か所で先頭への射影を与えるだけで、後続作用の核に左から一文字を掛けると境界になる非零の一次類が必要になる。[ns-main](papers/sections/np-socle.tex) はその係数が張る空間の次元を二以上とし、左右の Koszul 候補複体を組み合わせた幅 $d+1$ のスペクトル系列で、第 $d-1$ 段か第 $d$ 段に非零の微分を強制する。後続作用を与えたときに検査できる必要条件である。

**二種類の点列は両立する。** [nl-main](papers/sections/np-lines.tex) で、楕円曲線上で動く直線から、指定元と二次関係を保つ補助次元七の行列列を作った。安定核には並進と二射影の次数が $(4,1)$ の点列がともに現れ、どの正の幅の移動も三辺で既に不可能である。しかし一か所でも隣接条件を課すと矛盾する。非周期認証の全被覆を決めるには、これらの中心元の制約以外の条件も必要になる。

**中心元で消える部分に必要な二種類の点列。** [nk-main、nk-project](papers/sections/np-kernel.tex) により、楕円例の非周期認証から、長い積の像を使って周期三の加群への射影を作れる。右からの中心元の冪で消える安定核に、左の中心元で割って一般点に移したとき、並進 $y=x+c$ の点列と、有限被覆上で $\deg y<\deg x$ となる点列の両方が必要である。中心元の作用が全位置で分数上可逆な場合は排除された。任意次元の多項式拡大にも三文字に制限して使える。安定核が両条件を満たす場合は残る。

**周期を課さない射影と中心元。** [nc-powers、nc-obstruction](papers/sections/np-central.tex) により、無限位数の楕円例で位置ごとに階数 $m$ 以下の認証があれば、拡大体で係数変換により $P$ 段ずつ移る表示を取れ、全ての $n\ge mP-1$ で三次中心元 $g^n$ の作用行列は出力側の $g^{n-mP+1}$ で割り切れる。一方、全位置で $g^n$ で割り切れる正の $n$ はなく、各冪で一定の有限線型系が不整合となる。任意次元の多項式拡大でも三文字への制限に適用できる。これらの必要条件が全て同時に成立しうるかは未解決。

**単独のFrobenius代数の有限欠損。** [bc-main、bc-balance、bc-prime](papers/sections/bounded-cobar.tex) は変形族を使わず、自己拡大の欠損が有界で各列が対角代数の左右で有限表示なら、対角代数の片側次数付きNoether性と反対側の次数付きcoherent性からKoszul性を導く。両側coherent性だけでも、二項係数型では非Koszulなら最後の列の累積増大次数は三以上で、正の全列で $d$ 未満となる。

**閉点での両側イデアルと一様打切り。** [if-main、if-corner、if-flat](papers/sections/ideal-filter.tex) は任意の可換Noether局所基底上で、片側相対完全性の下、閉点の二次双対 $C$ が半素なら、閉点のKoszul性を係数のTorの各正の段が有限の厚みで全幅同時に検出されることと同値にする。半素な商の両側イデアルを層とする有限濾過を持つ $C$ でもよい。[id-acc、id-growth](papers/sections/ideal-detection.tex) により $C$ の斉次両側イデアルの昇鎖条件で検出が従う。片側Noether性、商環、増大の制限は不要。このとき [cl-first、cl-cutoff](papers/sections/common-lift.tex) により相対コバールの第一から第 $d-1$ 段の左右の持上げの共通商に生成幅上界を与えれば、一様bar打切りに使える。有限生成性や上界の有効計算を全対象で証明することは未達。

**経路次元が全幅で一致する場合。** [sd-top、sd-depth、sd-semi、sd-five](papers/sections/saturation-depth.tex) は相対完全性を仮定しない。標準の経路次元、接続可能な非零斉次経路の積の非消滅、欠損の有界性を仮定し、正のコバールホモロジーの各段で同じ片側の最小生成元数が幅 $n$ まで累計で $o(n)$ とする。非Koszulなら初回幅で現れる正の欠損は $d-4$ 以下で偶奇の両方が必要。従ってこの条件で $d\le5$ ならKoszulである。初回の幅そのものの上界ではない。

**非平坦性が強制する生成元の増大。** [frg-main、frg-local、frg-initial、frg-corner、frg-path、frg-thick](papers/sections/fraction-growth.tex) は任意の可換Noether局所基底を扱う。閉点の二次双対 $C$ が劣指数増大で両側古典商環が単純Artinなら、片側相対完全性の下、閉点のKoszul性はコバールの正の列が同じ片側で有限生成であることと同値。多項式増大なら各列の最小生成元数が幅 $n$ まで累計で $o(n)$ でも足りる。非平坦なら左右それぞれである列の累積個数が少なくとも $c n/\log(n+1)$、$C$ の累積次元が一定の冪と同程度なら少なくとも $c n$ となる。巡回頂点では接続可能な非零斉次経路の積が非零なら劣指数増大から商環の条件が従う。欠損が有界なら相対完全性を使わずに平坦性と生成元の評価を得る。この場合、経路次元だけでの全認識は主張しない。

**正則列と高次の障害。** 片側相対完全性の下、[ps-sequence、ps-torsionfree、ps-spectral](papers/sections/parameter-socle.tex) で正則整域上の半素な相対二次双対には捩れがない。[hc-main](papers/sections/higher-cuts.tex) により任意次元の複素正則局所基底で閉点の二次双対が半素なら、非Koszul性には第三段または第四段以上の偶数段の係数のTorの一元生成部分加群から非零片側イデアルへの全射が必要である。[tp-top、tp-bound、tp-klein](papers/sections/top-projection.tex) は巡回頂点の二項係数型で特殊像の冪零指数を曲線で $\lceil d/2\rceil$、曲面で $2^{2\lceil d/2\rceil-2}$ に改善する。既知の四窓の第五点では幅八までに左右の相対完全性が破れる。

**半素性と特殊化。** [na-main、na-cut、na-dvr、na-open、na-one、na-pair、na-surface](papers/sections/normal-annihilator.tex) は片側の相対Koszul複体が全幅で完全な場合を扱う。離散付値環で非平坦なら、相対二次双対と閉点の二次双対には $(\lfloor d/2\rfloor+1)$ 乗が零となる非零斉次両側イデアルがある。閉点の単純のTorの欠損が高々一なら複素有限型の局所基底、二以下なら複素数体を含む正則局所基底の任意次元で、閉点が非Koszulなら閉点の二次双対に非零冪零両側イデアルがある。後者の指数上界は $2^{2\lfloor d/2\rfloor}$ であり、特に滑らかな曲面で使える。閉点の半素性でこれらの失敗を排除できる。coherent性は不要である。全対象での仮定の成立や初回幅の上界は得ていない。

**素性から半素性への緩和。** [na-weight](papers/sections/normal-annihilator.tex) は重み $(-1,0,1)$、重複度 $(1,m,1)$ の昇順基底を持つ二次Frobenius候補で、全体がKoszulなら、重み零環 $R$ の正規元 $T=ZX$ の零化イデアルの $(\lfloor m/2\rfloor+1)$ 乗が零になることを示す。二つの端の障害も一つの冪零両側イデアルに入る。従って有限周期を折り畳んだ二次双対 $A$ または $R$ が半素なら、純色商を仮定せず中央因子もKoszulである。


**検査する段とBetti数。** [lp-width、lp-gap、lp-high](papers/sections/lifted-pairs.tex) は任意次元で片側の候補複体の第二、第三段の有限性をともに検査から外す。経路次元が十分大きい幅で標準で、欠損が有界なら、第四段以上のホモロジーの総和が有限次元であることが正則性と同値。全幅で標準なら、各幅・頂点対で持ち上がらない類の個数が一段前の持ち上がる類の個数以下という条件から、非正則な場合に全ての十分大きい段で単純のBetti数が指数的に増える。この比較は第四段以上が零なら自動で、その場合は全ての正の欠損が現れる（同節 lp-growth、lp-standard、lp-every）。これらは全幅への仮定である。

**片側の補助加群からの認識。** [ftr-main、ftr-cut](papers/sections/fraction-transfer.tex) は重みを固定して局所化後の消滅条件を有限bar検査から導く。[ost-main、ost-local](papers/sections/one-sided-test.tex) では分数斜体の変数の仮定も外し、片側だけに補助環上の有限表示を持つ加群を置く。劣指数増大と積の非消滅は別に必要。表示の型ごとに必要な消滅を有限検査し、打切りを計算できる。最少変数では有界巡回商に加え非自明な有限次元単純加群が必要。無限位数の三次元Sklyanin代数のテンソル冪は点加群を持つが、指定した周期表示でこの方式の最少変数の場合を全階数で排除する。全候補の有限認識の反例ではない。

**補正項を許した分数による認識。** [ffr-main、ffr-recognize、ffr-finite、ffr-chart](papers/sections/filtered-fractions.tex) は、下記の分数の交換式に軽い重みの項を許し、初回の上端を下げても同じ増分を得る。経路次元が標準の有限区間から斜体の拡大次数も計算可能に抑える。全次元での判定には劣指数増大、積の非消滅、分数の変数に加えて左右の飽和と局所化の消滅条件がある。四次元と標準の五次元では消滅は自動。Weyl関係の例では従来の分数の条件が成立しないことまで証明した。この例の正則性はPBWでも既知である。

**初回幅の上界。** [fct-main、fct-survive、fct-expand、fct-chart](papers/sections/fraction-cutoff.tex) は、経路環が劣指数増大で非零斉次経路の積が消えず、一頂点の分数斜体に $d$ 個の独立な量子多項式変数があれば、初回に欠損 $d-3$ が現れる場合に [上界](code/fraction_cutoff.py) を与える。入力は次元と変数の分数式の長さ。四次元と標準経路次元の五次元でこの仮定下の有限認識を得た。正則点の閉包上では、指定された大きさのLaurent単項式による作用の表示を有限検査すれば、標準次元と変数の独立性は従う。劣指数増大と積の条件は別に必要である。

**上端の任意個の積。** [tpw-product、tpw-growth、tpw-five](papers/sections/top-products.tex) は初回の欠損 $d-3$ の非零な頂点成分を非零経路でつないだ積を、総幅に比例する幅までの標準次元と積の条件で検出する。五次元では下記の fp-test の第四段以上の仮定を除ける。四、五次元で正則点の閉包に属し積の条件が成立すれば、非正則な場合のBetti数は $\Omega(n^5)$ となる（四次元は fct-four）。

**初回からの有限検査。** [fp-test、fp-semi、fp-growth、fp-low](papers/sections/finite-propagation.tex) は、初回の上限を $w$ として指定すると、高い欠損を検出する幅を計算する。有限検査の合格域の閉包と経路の積の条件を使い、標準次元のままの場合に限り片側の第四段以上の消滅を使う。いずれも有限幅でよい。固定次元での検出幅は $\exp(O_d(\log^2(w+1)))$ 以下。[整数計算](code/finite_propagation.py) は曲線の次数の上界を入力とする。標準の場合の初回の最高欠損 $d-3$ での左右乗法の単射には閉包も第四段の仮定も不要。$w$ 自体の一様上界は未解決である。

**指定した欠損での特殊化の判定。** 一般点が正則な複素既約族で、四次元の半素な閉点では [lp-four](papers/sections/lifted-pairs.tex) により欠損三の列の消滅が正則性と同値。五次元・周期五で接続可能な非零斉次経路の積が消えない閉点では、[ri-interval、ri-five、ri-search](papers/sections/rank-intersection.tex) により欠損三と四の列の消滅が正則性と同値である。正則部分が別に計算できる有効可構成な部分族で、これらの仮定を全点で満たせば、指定した欠損だけを検査する共通幅も計算できる。

**第二段の有限性を省く認識とBetti数。** [lv-compute、lv-free、lv-gap、lv-high、lv-betti、lv-test](papers/sections/lifted-classes.tex) は片側の候補複体の正のホモロジーをコバールの正の欠損の類から持ち上げる写像とその余核を使う。巡回頂点で $d\ge4$、欠損が有界なら、Koszul性は片側の第三段から第 $d-1$ 段までのホモロジーの合計有限次元性と同値である。第二段の有限性を別に示す必要はない。非Koszulなら持ち上がらない類が左右の各側で有界間隔で現れる。

全 $Q_d$（$d\ge2$）で片側の全ての類が持ち上がるなら、非Koszulのとき単純の第 $n$ 段のBetti数と正則時の値 $d\binom{n+d-1}{d-1}$ の比は一より大きい極限を持つ。無限大も許す。正則点の閉包内なら非Koszulのとき少なくとも $n^d$ の速さで増える。持上げは各幅で有限計算できるが、初回失敗幅では全て持ち上がる。余核の出現幅の制御と増大上界の有効化は未解決。

**片側の消滅区間と任意次元の剛性。** [og-main、og-finite、og-linear、og-one](papers/sections/one-gap.tex) は一次生成有限次元Frobenius代数 $E$ で、単純のTorの内部次数 $n$ と段 $p$ の差を扱う。最大の正の差が幅 $w$ に現れれば、左右のKoszul候補複体のそれぞれで、長さ $w+d$ の正の内部次数の全区間に正のホモロジーがある。従って差が有界なら、一方の複体で任意に長い消滅区間があるだけでKoszulとなる。差の有界性を外しても、片側の正のホモロジーが有限次元の非Koszul例では、幅 $N$ 以下の差の最大値は少なくとも一次の速さで増える。[両側の双対による証明](papers/sections/cobar-rigidity.tex) で必要だった反対側の有限性を外した。

[og-open](papers/sections/central-fp-test.tex) により、一般点がKoszulな各被約既約閉部分族のある非空アフィン開部分で相対二次双対が片側で次数付きcoherentなら、開性と一様有限bar次数の存在が従う。基底の正則性や閉点のNoether性は不要である。全対象での仮定の成立と打切りの有効化は未解決。

**一つの相対複体と中央の係数による判定。** [cfp-local、cfp-persistence、cfp-curve、cfp-cutoff](papers/sections/central-fp-test.tex) は特異点や非被約な基底を許す。可換Noether局所基底上で閉点のKoszul性は、片側相対完全性と、$C=A/\mathfrak m A$ が少なくとも片側で $A$ 上の型 $\mathrm{FP}_{d-1}$ であることの組と同値である。すなわち係数を剰余体に移した加群の分解は第 $d-1$ 段まで有限生成射影ならよい。相対二次双対 $A$ が右次数付きcoherentなら、通常の右相対Koszul候補複体の正のホモロジーの生成次数上界 $b$ をそのまま一様bar打切りに使える。全対象でこの上界を求める算法は未解決である。

**余核による各点と族の認識。** [cor-width、cor-source](papers/sections/cokernel-recognition.tex) は二次代数 $E$ の相対二次双対 $A$ と右Koszul候補複体の微分の余核をまとめた有限表示右加群 $L$ を使う。二項係数型で頂点数 $v$ のとき、そのHilbert級数を $v+v((1+t)^d-1)/(1-t)^d$ 以下に係数ごとに抑えれば十分であり、必要でもある。初回の失敗幅では超過が全非対角Tor次元に等しい。一つの始点を加えた二次代数 $D$ の場合は予測値 $1+v((1-t)^d+2^dt)/((1+t)(1-t)^d)$ が使え、最初の非線型段 $p$ の一つ先で初めて超過する。$A$ 単独についての数値判定は仮定していない。

[cor-ass、cor-torsion、cor-sharp](papers/sections/cokernel-recognition.tex) は、次元 $r$ の可換Noether基底上で $Y=A^{\otimes_R(\max(1,r)-1)}\otimes_R L$ の係数環上の随伴素点を使う。各検査幅で、失敗集合は基底の随伴素点のうち失敗する点と、その幅までの $Y$ に新しく現れる随伴素点の特殊化の和である。被約かつ各一般点がKoszulなら、$Y$ の係数の捩れが各点で初めて残る最大成分幅が初回の失敗幅に等しい。一般の有限幅二次族では $r$ 個の因子が必要になる。全対象での生成元数の一様な証明、随伴素点の有限性や有効列挙は未解決である。

**二項係数型を外したときの判定不能性。** [cyd-main、cyd-words、cyd-lift、cyd-boundary、cyd-kernel、cyd-padding](papers/sections/cyclic-decision.tex) は、任意の帰納的可算集合を、一つの有理係数直線族の整数入力における非Koszul性として実現する。固定した十分大きい $N$ で、全ファイバーがHilbert級数 $1+Nt+Nt^2+t^3$ の二次対称Frobenius代数であり、積の構造定数は一次以下である。停止集合を選ぶと、Koszul性、さらに特殊化した関係行列の核の有限生成性が判定不能になる。Koszul入力の全てを覆う有効列挙可能な健全な有限証明書も存在しない。DPRM定理を外部入力とする。任意の最高幅 $d\ge3$ にも移せる。

この族のKoszul点の二次双対は指数増大で、$Q_d$ の反例ではない。[cyd-small](papers/sections/cyclic-decision.tex) の十八文字の別例では、正整数 $l$ で最初の失敗幅はちょうど $l+3$ になる。この別例には一様打切りがないが、整数入力は容易に判定できる。

**分解の長さ・階数と生成次数。** [cyd-dimension、cyd-history、cyd-smooth](papers/sections/cyclic-decision.tex) は決定性機械の受理計算を一語として表し、DPRMの証人の個数に依存しない。任意の $d\ge3$ で、二次双対の左右の大域次元を $d$ に固定し、全ての複素点で有限生成の有限双加群分解があり、各段の階数が一様有界でも、整数入力でKoszul性とAS–Gorenstein性が判定不能になる。別の直線族では、大域次元を同じく固定してホモロジー的滑らかさの判定が $\Sigma^0_2$ 完全になる。両族とも指数増大である。

**二項係数型での必要な相殺。** [cyd-sign](papers/sections/cyclic-decision.tex) は $Q_d$ の周期 $d$ の折り畳みで、$A=E^!$ の逆Hilbert行列と $H_E(-t)$ の差を調べる。幅 $s$ に正の係数があれば幅 $d(s+1)$ 以内に負の係数がある。負の係数があり以後も含めて正の係数がなければ指数増大する。従って劣指数増大かつ非対角 $\operatorname{Tor}^A$ の段が一方の偶奇に限られればKoszulである。指数増大する場合も上記の fir-successor により遅延には隣接段が必要であり、残る問題はそのような相殺をもつ点である。

**有限生成の限界。** [cfp-ms](papers/sections/central-fp-test.tex) は McCullough–Seceleanu の可換族で、第二微分の核がどの非空開部分でも有限生成にならず、相対二次双対が左右いずれの側でも次数付きcoherentでないことを示す。最高幅を任意の $d\ge3$ に上げても残る。Hilbert級数は $(1+14t+14t^2+t^3)(1+t)^{d-3}$ であり、二項係数型の主予想の反例ではない。

**任意個の重みでの全因子への降下。** [wfd-edge、wfd-main、wfd-recognize](papers/sections/weight-face-descent.tex) では昇順基底の下、全体がKoszulなら各因子の欠損はその色より低い文字数と高い文字数の小さい方以下となる。正則点での二次双対の片側次数付きcoherent性の下、純色商やNoether性を仮定せず全因子のKoszul性と同値になる。重複度四以下なら四次元入力の下で因子ごとの有限検査で足りる。正則点での仮定の自動性と全体での同じ幅のbar判定は未証明。五重みの有限例は `python3 -B code/verify_weight_face.py` で検算できる。

片側相対coherent性と片側相対完全性を同時に課すと og-open により非平坦性は生じない。[te-edge、te-euler、te-main、te-dual](papers/sections/tor-endpoints.tex) の両端の微分、正の偶奇の相殺と合わせ、非平坦性の必要条件は仮定を弱める際の独立の議論として残す。

**任意次元での非平坦性の必要条件。** [vn-fiber、vn-main、vn-open](papers/sections/vertical-nilpotence.tex) は両側の相対次数付きcoherent性と片側相対完全性の下で、非Koszulな閉点の二次双対 $C$ に両側有限表示の非零平方零斉次両側イデアルを与える。一般の直線に制限する際に高次Torを保持し、$C$ の局所冪零イデアル $I$ による商で全幅の二項係数の一般階数を回復する。基底次元や重みに依存しない。一般点がKoszulな各既約閉部分族の滑らかな非空開部分で両側の相対次数付きcoherent性と閉点の半素性があれば、一様な有限bar検査次数が存在する。仮定の自動性・打切りの有効計算は残る。

**最大増大次数での構造。** 同節の vn-orbit、vn-drop、vn-path により、上の局所的な仮定で増大次数 $d$ 未満を除くと単純対象はシフトを除いて一種類となる。非対角Torの各列は幅 $n$ ごとに $O(n^{d-2})$（$d\ge2$）。$C$ の各始点のHilbert関数の最高次係数は一般点と同じで、右イデアルの増大次数が $d$ 未満になる元を除くと合成可能な非零経路の積は非零となる。このイデアルの有限生成性・消滅や、$C/I$ 自体のKoszul性は結論しない。

**非正則な閉点での二次下界。** [vg-sections、vg-chain](papers/sections/vertical-growth.tex) では、片側相対完全性と片側の相対次数付きcoherent性から、特殊ファイバー上の同じ側で累積次元が高々二次の有限表示加群が次数付きNoetherであることを示した。[vg-strip、vg-thin](papers/sections/vg-faithful.tex) では、相対次数付きcoherent性を両側で仮定すると、非Koszulな閉点で最も対角から遠いTorの次元が各始点で $n^2-O(n)$ 以上になる。ここで $n$ は内部次数である。最初の非対角が現れる次数はこの下界からは決まらない。

**長い閉路による開性の条件。** [vf-product、vf-width、vf-open](papers/sections/vg-faithful.tex) は、一般点がKoszulな各既約閉部分族の滑らかな非空開部分で相対二次双対が両側で次数付きcoherentであると仮定する。その上で各閉点の特殊ファイバーの十分長い各閉路が生成する両側イデアルが左右とも有限生成なら、一様な有限検査次数が存在する。さらに、失敗する閉路だけからなる線型部分空間の最大次元を幅の二乗で割った下極限が $1/2$ 未満という条件まで緩められる。全ての片側イデアルを調べる必要はない。この仮定の自動性と検査次数の有効計算が残る。

**相対有限性の仮定を減らす。** [fo-open、fo-path](papers/sections/flat-one.tex) で、相対二次双対が片側Noetherかつ反対側次数付きcoherentなら有限検査次数が存在すると示した。二項係数型で一般点が正則な各既約閉部分族の滑らかな非空開部分において、相対片側次数付きcoherent性と全閉点での非零経路の積の非消滅からも同じ結論を得る。[vg-lower、vg-end](papers/sections/vertical-growth.tex) では、両側の次数付きcoherent性だけで平坦性が崩れるなら、基底の局所化とパラメータによる商を経て、累積次元が少なくとも三次の閉点に支持されたイデアルが現れることを示した。

**最初の失敗を相対複体で検出する。** [テンソル冪](papers/sections/tensor-test.tex) では次元 $r$ の基底上で、右Koszul複体から第零項を除き一段下げた同じ内部次数の複体を $r+1$ 個テンソルする。各点でその正のホモロジーが局所化後に初めて現れる内部次数は、fiberの最初のbar障害の内部次数に等しい。従ってSegre積上の正のホモロジーの生成次数上界があれば、それを有限検査次数に使える。基底上の平坦性は不要である。一般の有限幅二次族では有限検査次数が存在しても、全次数を殺す共通の冪は存在しない例がある。

**通常の相対両側Noether性で十分な場合。** [基底変換の公式](papers/sections/relative-cobar.tex) と [平坦性定理](papers/sections/relative-flatness.tex) により、有限型基底上の二次Frobenius候補族で相対二次双対が両側Noetherなら、Koszul locus は開で一様な有限検査次数が存在する。基底の次元に制限はない。全候補での有限性と検査次数を計算する一様算法は未解決である。

## 一般次元の成分認識

**重み和の一致を許した認識。** [最低重みの積](papers/sections/weight-blocks.tex) により、$B\cap U_{d,d}$ で一辺の第一位置に単純な重みがあれば指標行列式の検査だけで正則性を決定できる。全位置で共通の重みと外積指標、先頭の階数条件の下では、重複度三以下で正則、二以下で二次PBW基底が得られる。

**任意の色の大きさでの次元帰納。** [巡回行列式の剛性](papers/sections/cyclic-rigidity.tex) により、色の出現数がその色の次元に等しい候補で、一つの色順で異色二文字の積が単射、または先頭の縮約階数が各幅以上なら、正則性は一つの指標行列式の検査と各純色の正則性に帰着する。最大公約数やcoherent性の仮定は不要。各色の次元が有界なら、行列式の検査後は各因子の検査次数の最大値で足りる。

**一辺から量子点への退化。** 両端と先頭から二番目の縮約階数が各幅以上なら、正則点のトーラスの重みは位置ごとの平行移動を除き一致し、全幅の指標は外積型になる。[正の跳びの比較](papers/sections/positive-jump.tex) と [平方補正を許す判定](papers/sections/square-limit.tex) により、両端の縮約階数条件と内部次数 $d$ までのbar条件の下、一辺の片方で全重みが単純で異なる二文字の和が互いに異なれば、任意次元で指標行列式の分解が正則性と同値。正則なら量子点への退化があり、アフィン軌道閉包全体が正則である。

**軌道閉包と有限認識。** [閉軌道への帰着](papers/sections/closed-recognition.tex) により、全正則点のアフィン軌道閉包が正則な次元では、閉軌道での有限cutoffから全点の次数を計算できる。連結成分と多重交叉の非空性も商上に移る。[四次元の証明](papers/sections/four-closure.tex) は両端の階数条件を使い、全 $K_4$ への適用は nc-p3 の辺の定理に依存する。この閉包定理と別に、全四窓の所属認識は `sbr-input` の外部定理で得られる。一般次元の閉包条件、小さい因子の積を持たない閉軌道の全認識は未解決。

**任意次元の積。** [各因子の閉軌道極限の正則性](papers/sections/product-closure.tex) から、積のアフィン軌道閉包全体の正則性が従う。異色の交換に追加条件はない。サイズ四以下の因子の正則な積へ射影退化する $F_d$ の点にも適用できる。切断の半安定性自体の移送には [色の巡回移動](papers/sections/cyclic-product.tex) を使う。

**追加辺の判定。** [零積の次元](papers/sections/front-bound.tex) と [入れ子の切断](papers/sections/braid-purity.tex) で半安定な窓を検出する。[最後の三位置](papers/sections/three-remainder.tex) の多安定性から期待階数は従わず、[各辺別の多安定性](papers/sections/braid-parabola.tex) から全体への延長も従わない。

**閉軌道の最小周期。** [巡回群の置換族](papers/sections/braid-period.tex) でindexed同型類と最小周期 $d/\gcd(d,a^3)$ を決定した。多安定なKoszul AS正則例で全ての正整数を最小周期として実現し、$d=2^e,\ e\ge4$ では周期 $d/8$ を得た。一般上界 $d$ の増大の次数は下げられない。[切断の等号](papers/sections/braid-nonquadratic.tex) は、指定した対合の鎖の下で、二次性を仮定せずに最後の二位置について半安定かつ一切断が最小階数のテンソルを分類する。得られる表現の既約性が正則性と同値になる。

**半安定な隣接辺の分類と延長の限界。** $d\ge4$ で一辺から作る対合が [bn-basis](papers/sections/braid-neighbor.tex) を満たせば、三次の重なりが $\binom d3$ 以上の右側半安定な次辺を [半単純代数の表現](papers/sections/sharp-braid.tex) で分類できる。[行列環の判定](papers/sections/braid-window.tex) を $d-3$ 回繰り返すと半安定な窓の存在が決まり、存在すれば一意でKoszulかつ閉軌道。[巡回群の例](papers/sections/braid-chain.tex) は最後の一辺での失敗を示す。[長い区間での圧縮](papers/sections/braid-compression.tex) により、全幅の二つの階数下界の下で追加辺の半安定性の仮定は窓の前半だけで足りる。さらに、直交性と組紐関係を持つ $d-3$ 辺を指定すれば、残る二位置のテンソル半安定性だけで最後の行列環判定が必要十分となる。成功例の最小周期は一辺の再現で判定できる。一般の不安定な延長は未解決。

**切断と一辺からの復元。** [相補な切断](papers/sections/complementary-cuts.tex) の両像がそれぞれ全位置で半安定なら、アフィン軌道閉包でその階数が保存される。$U_{d,d}$ で片方が多安定なら他方だけの退化で足りる。四次元の全標準AS窓への適用には nc-p3 の辺の定理を使う。[一辺の色の復元](papers/sections/color-uniqueness.tex) は、各色の重複度が二以下の独立な倍率作用と有限個の階数条件の下、$U_{d,d}$ 内で積分解、Koszul性、延長の一意性を与える。[三次の重なりによる障害](papers/sections/pencil-overlap.tex) は不安定な一辺の一般の射影像から、幅二の階数下界を保つ延長を排除する範囲を与える。

**量子点を通る成分と量子点への退化。** $d\ge4$ で [三次の重なりの極値](papers/sections/quantum-neighbor.tex) と [成分の対応・一辺による分類](papers/sections/quantum-incidence.tex) を得た。量子点を通る全既約成分と、量子点を通る多重交叉の枝は、二辺だけの空間から決まる。これらの大域既約成分数の対数は $O(d^4\log d)$。量子点へ軌道退化する全対象には、一辺の空間上の有効可構成な分類と退化の必要十分条件がある。成分内で係数を動かす接続と一つの軌道の退化を区別する。

**点対応からの判定。** [点対応の線型空間](papers/sections/point-planes.tex) と [超平面の一辺からの判定](papers/sections/point-hyperplane.tex) で、点対応が超平面を含み両射影のファイバーが高々一点で純テンソル関係のない一辺について、外側半安定な延長の存在を一つの三次階数で判定できる。[有理数での三次判定](code/hyperplane_edge.py) は、仮定を満たす一辺と超平面の移動前後の零化直線が入力である。他方、$d\ge7$ には [点対応が空で半安定でない一辺](papers/sections/point-edge-limit.tex) がある。全窓に延びる反例は得ていない。

**一辺からの量子点の認識。** $d\ge3$ で [一辺の捩りと一意性](papers/sections/quantum-edge.tex) により、量子多項式環型の一辺を持つ候補は内部次数 $d$ までのbar検査で正則性を判定できる。延長は残りの位置の射影基底変更を除き一意。[階数別上界](papers/sections/rank-multiplicity.tex) は射影安定化群の階数が $d-1-s$ 以上のとき延長数とその部分の既約成分数の対数を $O((d^3+ds^4)\log d)$ に抑える。

**経路の零積と一辺の安定性。** [周期表示の半素性](papers/sections/indexed-semiprime.tex) と [非零経路の積](papers/sections/indexed-domain.tex) により、両側Noetherな場合は合成可能な非零斉次経路の積は非零で、超平面の旗の最小重みが零なら極限も正則。Chen–Liu の連結次数付きの場合の証明を有限周期に移した。[素商の双対](papers/sections/perfect-prime.tex) と [最大増大の素商](papers/sections/onesided-path.tex) により、片側Noetherかつ反対側次数付きcoherentでも同じ結論を得る。これらの有限性は追加仮定である。[各辺の片側の安定性](papers/sections/edge-stable.tex) からは、[同型の逐次延長と準射影商](papers/sections/edge-quotient.tex) を得る。[点対応の乗法像](papers/sections/edge-degree.tex) により、双対の三つの幅での階数下界から余次元二の等号を排除する。四次元では外部の全標準AS窓の辺の定理を入力すると、全正則点で各辺が左右それぞれ安定となる。

**標識と二辺への射影。** [エタール表示](papers/sections/pair-atlas.tex)では、一位置以上に射影基底を指定した全候補の商を代数空間として計算し、分離性を判定する。$d\ge4$ の $U_{d,d}$ では [隣接二辺への射影](papers/sections/pair-smooth.tex) が滑らかで、三位置を指定した商は二辺上準有限エタールとなる。二辺に映した成分の相異なる閉包は $D^{2M}$ 個以下。[正規化の二重ファイバー積](papers/sections/pair-normalization.tex) から選んだ有限個の幾何生成点でのKoszul延長数が分かれば、$K_d$ の成分の閉包と連結分割を有効に得る。延長数の計算法は未解決。

**一辺からの有限復元。** [三次条件と有限復元](papers/sections/short-window.tex) の sw-window、sw-finite。$d\ge3$ で内部次数 $d$ までのbar検査を通れば、任意の隣接二位置の二次関係空間を固定したときのindexed同型類は有限個で、代表を計算できる。一辺の射影安定化群と全体の射影安定化群の単位成分は同型。各辺における正則な延長の同型類数の可構成性は全体の有限認識と同値である。候補の列挙後、どれがKoszulかは残る。

**基底を指定したモジュライ。** [§22 の旗と同型延長](papers/sections/flag-transport.tex) では各幅の先頭・第二位置の切断階数が幅以上となる開部分で、一位置の射影基底を固定した候補の幾何学的商を準射影多様体として構成した。隣接二位置を固定し $U_{d,d}$ に制限した商から一辺への射は準有限不分岐。素数次元では両端の階数条件でもよい。全正則点での成立は未解決。[正規直線](papers/sections/normal-lines.tex) では非零純テンソル関係のない範囲で両側無限列を有限の閉条件に還元した。幅二の乗法単射から中心化と周期性が従うが、正規一次元の全次数での単射性は残る。

**成分数の上界。** $d\ge4$、$M=(d^2-1)(d^2-4)/4$、$D=2(d(d^2-1)/3+1)$ とすると、全既約成分数は $D^{(d-2)M}$ 以下、行列式点を通る数は $2^M$ 以下（sw-count）。一周期点を含む連結成分数の対数は $O(d^4\log d)$。全連結成分数の対数の二次下界に対する二次上界は未証明。

**周期と閉軌道。** [周期表示の商](papers/sections/periodic-limits.tex) の pl-finite、pl-lattice、pl-torsion、pl-stable。周期 $h\mid d$ の表示は、indexed同型の範囲で位数 $(d/h)2^{h(d-1)}$ 以下の巡回補正に規格化できる。多安定部分では周期が $h$ を割る条件は閉で、行列式点を通る成分の多安定点は符号付き巡回表示を持つ。指定した巡回補正と可換自己同型を含む一般点を保ち、位置別の閉軌道極限を共通格子で実現する条件は全行列の固有値が単元であること。安定な特殊点では元の格子上に射影移動同型が延びる。[混合積と濾過変形](papers/sections/mixed-limits.tex) では閉軌道の階数・二次性・各bar検査・Koszul性を残りの通常表示の閉軌道に帰着した。[二段の旗](papers/sections/two-step-flag.tex) は片側の積の包含と商のFrobenius性の下で、重み零の極限を決定する。

**色付き積の特殊化と濾過の有限エタール性。** 任意次元・任意の色の重複度で、色分解を保つ二項係数型Frobenius候補のDVR族を考える。一般点に色の積分解があり特殊点がKoszulなら、特殊点でも純色の完全対合と全順序の積分解が保たれる（[付値比較](papers/sections/path-valuations.tex) の col-specialization、col-product-closed）。純色のFrobenius性や多安定性を仮定しない。積条件の部分は、固定した色のKoszul locus内で開閉となる。 さらに色付き積の閉包で積構造を失う境界には、全点を一括で除外する有限bar次数が存在し、[明示上界](papers/sections/color-cutoff.tex) $T_d=2+(d-2)^2\lceil 5(d+2)\lfloor d^2/4\rfloor/2\rceil$ が使える。[濾過境界](papers/sections/filtration-cutoff.tex) でも $U_{d,T_d}$ の多安定点は全て $U_s$ に入る。これは積領域内部や全 $Q_d$ のKoszul判定次数ではない。

$d=4s+m,\ s,m\ge1$ では、$\overline I_s$ の多安定なKoszul点上に境界はなく、純色対合は自動的に完全となる。$U_s=Q_d\setminus\pi(\overline I_s\setminus I_s)$ は有限消去で構成できる開集合で、全ての多安定なKoszul点を含み、$I_s|_{U_s}\to U_s$ は有限エタールである（[濾過の境界](papers/sections/intrinsic-filtration.tex) の fb-no-boundary、fb-finite-etale）。濾過数はこの開集合で局所一定で、正則な閉軌道へ退化する点でもその閉軌道と等しい。次数零も許すので全点に濾過が存在するとは限らない。[ccr-product](papers/sections/product-stability.tex) は、色付き積の閉軌道極限で純色の良い還元と可逆な交換を持つindexed模型を与える。非閉軌道の正則点の最小成分が再び正則になること、一般の色付き格子の通常表示への変更、全Koszul locusの有効認識は別に残る。

**任意次元での連結成分数。** [定理27.1・27.4](papers/sections/binary-chain.tex) で、m 文字の標準Koszul通常表示に対するホモロジー行列式と通常の行列式の比の最大位数を $2^{m-1}$ と決定した。等号ならスペクトルは単純である。各固有値系を二次完全交叉の双対で実現し、四次元因子との混合関係が孤立することを使う。$d=4s+m,\ s\ge1,\ m\ge3,\ M=2^{m-1}$ について

$$
P_{s,m}=(m-2)!\left(\binom{s+M^2-1}{s}-(1+\mathbf1_{2\mid m})\binom{s+M^2/4-1}{s}\right)
$$

個の連結成分を重複なく有限認識できる。下表の m=3 はこの式に含まれる。下表の下界に **同じ d で m≥4 となる全ての $P_{s,m}$ の和** を加えられる。例えば d=7,8,9,10,11,12 で少なくとも 13, 66, 1154, 12295, 368767, 5901858 個である。$s=\lfloor d/8\rfloor$ の項だけで

$$
\log_2\#\pi_0(K_d)\ \ge\ d^2/8+(3/8)d\log_2d-O(d)
$$

を得る。全連結成分の上界を決めたわけではない。

**既約成分と全交叉まで決まる範囲。** この $P_{s,m}$ 個の各連結成分の全点について、[定理30.2・30.3と系30.4](papers/sections/binary-lifts.tex) は一周期の表示、indexed同型、全既約成分とその次元、多重交叉の非空性を決定する。和が零の指数対に限って $3m$ 種の補正が可能で、重複度 $d_\lambda$ の各該当対ごとに $\binom{d_\lambda+3m}{3m}$ を掛け合わせると既約成分数になる。交叉は各記号の必要個数の最大値を足せば判定できる。この系列だけでの個数は次の通り。

| d | 連結成分 | 既約成分 |
|---|---:|---:|
| 7 | 12 | 30 |
| 8 | 64 | 64 |
| 9 | 1152 | 1872 |
| 10 | 12288 | 12288 |
| 11 | 368766 | 450405 |
| 12 | 5901856 | 5915680 |

**一般の混合積への濾過。** [定理28.1・28.3と系28.4](papers/sections/intrinsic-filtration.tex) で、残り m 文字の空間を指定する射影がエタールであることを証明した。像 $\Omega_s$ は開で、この開集合に会う成分・多重交叉の生成点の検査を m 文字の通常表示へ帰着できる。濾過は有限個、m≤3 なら存在すれば一意。指定した t 因子の族に退化する全点の近傍で、s 個を取り出す濾過はちょうど $\binom ts$ 個ある。$\Omega_s$ 内の連結性は、残りの通常表示と交換行列の組の連結成分を、同じ点を与える表示で結ぶことで決まる。

[定理29.1・29.2・29.6](papers/sections/residue-gauge.tex) は、残りがKoszulなら補空間を一意に規格化し、全位置の補正を一位置の三次の検査で決める。$\Omega_s\cap K_d$ の全点は二周期、d が奇数なら一周期。d が偶数でも、残りの通常表示で一次と一次・一次と二次の間に非自明な零積がなければ一周期。$\Omega_s$ の外側に対する周期の主張ではない。

**全ての d≥4 で K_d は非連結である。** [定理24.4](papers/sections/residual-components.tex) は、行列式点を含む成分から分離した連結成分を全点まで有限認識する。d=4s+m、s≥1、0≤m≤3 とする。四次元因子には共同研究 nc-p3 の孤立例を用いる。以下は総数の下界で、他の連結成分の有無は残る。

$$
 b_s=\tfrac12\left(\binom{s+3}{3}+\mathbf1_{2\mid s}(s/2+1)\right),\qquad
 c_s=\binom{s+15}{15}-\binom{s+3}{3}.
$$

| m | 連結成分数の下界 | s=1 の下界 | 行列式点から分離した成分を決めるデータ |
|---|---:|---:|---|
| 0 | 2 | 2 | 積自身の全倍率 |
| 1 | 2 | 2 | 一文字を加えた積に退化する全候補。一つの可約な連結成分 |
| 2 | 1+b_s | 3 | 符号の対の多重集合を同時反転で割る |
| 3 | 1+c_s | 13 | 四乗根の対の多重集合で奇数の指数が少なくとも一つ |

[混合積の近傍](papers/sections/filtered-reduction.tex)では残りの因子の次元と交換行列の半単純性を問わず、内部次数ごとの検査を残りの通常表示に帰着する。[積の安定性](papers/sections/product-stability.tex)で閉軌道を調べ、[交換倍率の族への退化](papers/sections/filtered-limits.tex)で開性と正則特殊化を結ぶ。`filt-limit` は純色のPBW性を仮定せず、閉軌道と極大トーラスを持つ指定した積について連結成分となる必要十分条件を有限判定する。認識した各連結成分内では多重交叉の神経は錐で、元の積の族で全ての交叉を判定できる。

**d=4s+1 の一つの連結成分の全同型類。** [定理25.1・25.4・25.5](papers/sections/one-letter-pbw.tex) は、この可約な連結成分の全点で正規な一次の直線列を一意に復元し、一周期の中心拡大に直す。平行移動で規格化した一因子のPBW変形と因子間の交換倍率を使い、同型類・既約成分・交叉の判定を固定した一因子の計算とトーラスの整数行列に帰着する。内部倍率は同一因子の二色の間でも動かす。[定理26.2・26.3](papers/sections/single-components.tex) は、可能な補正を全て決定して、全既約成分と任意の交叉の非空性を有限グラフで分類する。s=1,…,5 での個数は順に **6, 152, 6476, 675458, 228990460**。例えば d=9 の指定した45成分は152成分の一部である。

**既約成分の閉包と連結分割は、全点のKoszul認識に先立って有限段階で安定する。** [成分の有限認識](papers/sections/component-recognition.tex)では、Q_d内で相互に包含のない既約閉集合 Y₁,…,Yₛ が正しい一覧である必要十分条件を、各 Yᵢ 上の正例一つと、和の外側がある有限 bar 段階で空になることに分けた。全 Q_d の既約分解も省ける。連結分割には各ブロック内の全域木と、ブロック間の交叉の一括排除で足りる。証人が多重交叉にあれば一度に複数の辺を認証できる。成分をまたぐ交叉は必ず K_d 内で取る。閉包だけの交叉では足りない。

**生成点の正の認証。** 成分または交叉成分の関係空間への像の閉包で、双対の幅 d+1 までの二項係数型を保つ一点がKoszulなら、生成点がKoszulとなる。特殊点ではFrobenius性を失ってよく、数体上の水平閉包で正標数の点も使える。任意の生成点で成功する一様な正の半判定法は未解決であり、成分安定化次数の存在からその計算法は従わない。

**量子点だけでは全成分を認証できない。** 任意の d≥5 で、Q_d 内の閉包がどの量子多項式環の点も含まない成分を構成した。[成分の移送](papers/sections/nonquantum-transfer.tex)の `nt-separate`、`nt-growth` により、このような成分のうち一つのKoszul点を共有するものの数 M_d は、行列式点を通る成分数 N_d に対して

$$
M_d\ge N_{d-4},\qquad
\log M_d\ge 2d\log d-2d\log\log d-O(d).
$$

四次元の[孤立した二平面分解の例](https://github.com/uedakazushi/nc-p3/blob/5fb0b8a2039ad4fc2948aecd60165376eee8f4bd/sections/isolated_split_component.tex)と d−4 文字の多項式環を取り、二色と多項式環との交換倍率を一般に選ぶ。その点を通る**全成分**がこの性質を持ち、有限計算で認識できる。この点でのKoszul開性は d−4 文字の行列式点での開性と同値であり、特に d=5,6,7 では成立する。d=5,6 ではこの一覧と行列式点側は異なる連結成分に入る。一般の残りの次元での分離は未解決。

**四次元因子の個数による区別。** 同じ孤立因子を s 個、残りを m=d−4s 文字の多項式環として、異なる因子の色の間の交換倍率を一般に取る。この点を通る全大域成分の一覧は s ごとに重ならず、それぞれ少なくとも N_m 個の成分がある。従って N₀=1 として

$$
\#\operatorname{Irr}(K_d)\ \ge\ \sum_{s=0}^{\lfloor d/4\rfloor}N_{d-4s}.
$$

この和への加算分は m=0 で s≥3 なら 1、それ以外の m=0 では 0、m=1 は定理26.3の個数から一を引いた値、m=2,3 はそれぞれ $b_s-1,R_{s,3}$ が保証される。さらに残りが四文字以上の $R_{s,m}$ の和を加えられる。$R_{s,m}$ は系30.4の既約成分の総数である。各一覧の内部の連結性は共通点一つで決まる。全一覧間の接続の決定はなお未解決である。s を最大にすれば m≤3 なので、全ての d≥4 で量子点を含まない成分上にKoszul開近傍が得られる。`nt-cross` は近傍で残りの因子を取り出し、全ての有限bar検査とKoszul性を m 文字に帰着する。小さい成分の交叉は対応する大きい成分の和の交叉へ持ち上がる。

**四次元因子だけの積と一文字の拡大。** d=4s のとき、四次元因子だけの積を全交換倍率・全基底変更にわたり動かした集合は、K_d で開かつ閉の滑らかな既約成分である。indexed同型類は次元 (s−1)(2s−1) のトーラスを因子の置換で割った集合となる。従って K_d は少なくとも二つの連結成分を持つ。d=4s+1 でも一文字を足した積の既約成分の全AS点を決定したが、捩らない積で[別の成分への変形](papers/sections/isolated-extension.tex)がある。[経路格子の付値](papers/sections/path-valuations.tex)と[全倍率での変形](papers/sections/isolated-connected.tex)を併用する。

**生成点が小さい交叉にとどまる場合。** [混合関係の決定](papers/sections/mixed-relations.tex)で、各一覧の全成分を m 文字の通常表示と可換な自己同型の組から求める。m≥4 では[Poisson構造と可換な対称性の錐](papers/sections/poisson-symmetries.tex)が形式枝を与える。m=4、s≥2 では六成分すべての交叉に残りの代数が入る追加成分を得た。これが上記 m=0 の加算分である。追加成分には明示的なKoszul族が稠密に入る。

**生成点・交叉の判定。** [安定化群](papers/sections/torus-projection.tex)は一つの位置に忠実に作用し、純テンソル関係がない最大階数の候補は量子点になる。[色別の積分解](papers/sections/color-product.tex)を持つ候補では全ての内部次数でbar検査が各色に帰着する。[変形複体](papers/sections/color-deformation.tex)は、色の分解を全候補の開近傍へ広げられることを有限行列で認証する。量子点への特殊化は[部分空間と最高次直線の閉条件](papers/sections/product-exclusion.tex)で排除する。

**行列式点を通る全成分の有限認識（d≥4）。** [行列式点とPoisson構造](papers/sections/determinant-poisson.tex)では、位置別基底変更の軌道方向を分けた完備局所環が、射影空間 P^{d−1} のPoisson構造の原点での完備局所環になる。Poisson成分は形式枝と一対一に対応する。正規化した符号付き巡回切片の各成分の接錐と、基底変更群による飽和の閉包を比較し、同じ大域成分となる枝をまとめる。行列式点一つで全ての組の生成点のKoszul性と相互の接続が決まる。これで行列式点に来ない成分を尽くしたことにはならない。

**一般の量子点と残余の判定。** [共鳴の零和部分](papers/sections/resonance-reduction.tex)で文字をまとめ、各組が三文字以下なら全候補中で有効なKoszul開近傍を得る。より大きい組を持つ一般のブロック型量子点では、四組以上なら小さい行列式点の開性との同値を得た。共鳴の整数関係から近傍の共通周期も決まり、[素数次元](papers/sections/prime-period.tex) d≥23 では全量子点を含む開集合で一周期表示が存在する。[指標行列式](papers/sections/character-obstruction.tex)は全候補に対する必要条件を与える。置換語の外で零の候補ではKoszul性は全 d! 個の置換係数の非消滅と同値。

**行列式点を通る成分数。** その個数を N_d とすると、**log N_d ≥ 2d log d − 2d log log d − O(d)** となる。任意長の道に沿って関係を変形し、一般点の安定化トーラスと二項関係から道と各補正を復元する。こうして区別した大域成分は一つの点を共有するため、全て同じ連結成分に入る。同じ下界が射影空間のPoisson成分数にも移る。連結成分数の下界は与えない。

**量子点での開性と成分の識別。** [量子成分](papers/sections/quantum-components.tex)の `qc-pointed` は、負位置一つの共鳴がなく、共鳴重みの生成半群と両立する文字順序があれば、候補全体に共通するPBW開近傍を与える。補正の台の重なりも両方向の補正も許す。支持分離の下では `qc-identification` が当該点を通る全大域成分と局所交叉次元を復元する。安定化トーラスが文字を分離すれば枝の同一視は有限置換で決まる。`qc-interference` は d≥6 の非分離例で、二つの平方補正の混合項 (1+q₃₄)tu による三枝と四枝の差、二枝が同じ大域成分に入る現象を示す。

**基本の二成分と交叉。** [量子多項式環の変形](papers/sections/quantum-components.tex)では始点依存の三次関係を使い、負位置一つの共鳴がなく、二つの負位置を持つ共鳴重みの負と正の台が全体で分離するとき、全indexed候補の完備局所環と全点Koszulの開近傍を得た。d≥4で量子多項式成分のアフィンテンソル次元は D=d³−2d+2+binom(d−1,2)。d≥5で平方補正と異文字積補正から互いに異なる次元 D−d+4 の二成分を得る。各々と量子多項式成分との交叉に次元 D−d+3 の成分があり、いずれも行列式点を含む。d=4では次元61と63の成分が次元60の部分で交わる。全成分の列挙・全連結分割の決定は未了。先行する通常gradedの変形理論および四次元共同研究との重複は[文献比較](research/LITERATURE.md)を参照。新規性の確定・形式証明は未実施。

再開は [PLAN](research/PLAN.md) の成分認識から。小さい検算は `python3 code/verify_quantum_components.py`（有限体の接次元）と `python3 code/verify_resonance_paths.py`（整数と有理数での三次項・共鳴・道の同一視）。行列式点の一次交換子は `python3 -B code/verify_cyclic_slice.py`、素数次元の証明に使う有限検査は `python3 code/verify_prime_period.py`。三色の変形の五次元例は `python3 -B code/verify_color_example.py`（標数109、幅二の接条件）。五本とも Python 3.9 以上の標準ライブラリで実行できる。

## 一般次元への到達点と残る核心

**一般の認識問題は未解決である。** 任意dの候補を有限テンソルと二次・Frobenius条件で表し、正則性が保証された対象のindexed同型を有限多項式系で判定する段階は本文にある。固定d・複素数体では、K_dの可構成性、開性、一様有限bar cutoffの存在は同値である。有効に列挙できる可構成なKoszul証明書族が全K_dを覆えば、有限認識へ進める。一方、各dでのcutoffの存在と、dからcutoffを計算する算法は区別する。[有限認識への帰着](papers/sections/finite-detection.tex)と[研究ノート§1–3](research/NOTES.md)を参照。

**相対双対の有限性から、全分類を使わずKoszul開性を導ける。** 有限型基底上の有限局所自由な二次族Eに対し、A=E!が基底上strongly right NoetherianならKoszul locusは開で、一様有限bar cutoffを持つ（`thm:sno-koszul-open`）。曲線基底ではAの通常のright Noetherian性、さらにcoherent性とtorsionイデアルの有限生成で足りる（`kho-curve-openness`、`kho-curve-coherent-criterion`）。全次数の平坦性を初めから仮定せず、既知のgeneric flatnessから有限層別化して既存のホモロジー生成補題を適用する。Koszul点では全Aₙの局所自由性が自動的であり、fiberがNoetherなら相対stalkもNoetherになるが、共通のZariski開近傍は追加の課題である。これらの組合せの新規性は未確認。[相対Noether原理](papers/sections/strong-noetherian-openness.tex)、[曲線版と基底変換障害](papers/sections/koszul-homology-openness.tex)。

**任意次元の逐次二次正規列からAS性を有限認証できる。** 有限周期の二次Z代数Aの双対EがHilbert級数(1+t)^dのFrobenius代数であり、c≤d本の二次族が各段の商で幅1正規で、最終商Cを独立にKoszulかつH_C=(1−t²)^c/(1−t)^dと認証できれば、Aはd次元二項係数型AS正則となる。全段の商もKoszulで、切断列は左右正則となる（`snr-general-as-recognition`）。次数3の次元比較で各段の次数1単射性を得て、二次双対側の逆順正規列へ移す。両端のHilbert級数が一致するため、途中の零因子の最初の次数の寄与は相殺できず、双対列の全正則性が従う。四次元の二正規元認識はその特例であり、正規化自己同型・有限位数・共通対合・低次数単射性は入力しない。Aの周期はgcd(d,2)を割り、最後の正則二次元の正規化作用から最終商も二段シフト同型を持つ（`snr-final-quotient-period`）。既知の正規切断双対性とKoszul降下を用いた定式化で、新規性は未確定。この二次正規列だけでは最小周期4の既認証例を覆えず、異なる型との組合せによる全対象被覆が未解決である。

**任意次元で、中心正則列の次数を固定したAS認証域を有限計算で決定する定理を得た。** 固定有限周期の二項係数型Frobenius候補族 X と正整数の次数組 e=(e₁,…,e_d) を入力する。元の族上で局所的に延長する次数型eの中心正則列を持つAS点の集合は、有効に計算できる開集合である。既知のAS基点やEuler条件を入力する必要はなく、実際の中心切断・自由模型・Koszul完全性を備えた有限個の認証チャートを出力できる。さらに有限交換子行列の階数で層化すれば、**各fiberが次数型eの中心正則列を持つAS点の集合そのもの**を有効可構成集合として決定できる。証明は[相対中心の認識](papers/sections/relative-centre-open.tex)。この一般算法全体の実装・普遍候補への実行は未完であり、中心次数には一般の一様上界がなく、全AS点の被覆には他の型の証明書も必要である。

**証明書の適用範囲と全被覆を区別する。** 相対Noether性・coherent性、最終商の独立認証、中心上有限な模型は、それぞれの定理の追加仮定または証明書の入力である。全AS対象に無断で課さない。既存の周期制約、filtrationの非存在、中心次数の非有界性は、単一の証明書型で全対象を覆う方法の限界として使う。任意dの全被覆も一様停止も、これらの個別結果だけからは得られていない。

## 既存の低次元成果と方法の限界

以下には有効な成果と再現情報を保持する。四次元の個別層の分類、ribbonの標準形、族ごとの最適cutoffは、一般次元の証明に使う仮説・反例・証明書の参照であり、それ自体を継続の目的にしない。新規性、全証明の独立監査、計算の実施範囲は[文献比較](research/LITERATURE.md)と[検証状況](research/VALIDATION.md)で区別する。

**四次元の範囲。** 通常gradedの標準14641型については、as4の有限係数atlasからAS関係locusの可構成性、Frobenius双対のKoszul開性と一様有限cutoffの存在が現行稿に証明されている。数値cutoffは未算出。ここで未解決とする四次元の一般認識は、周期1に限らない全indexed対象についてである。全分類の独立再監査は別の確認事項として保持する。出典と依存は[研究方針](research/PLAN.md)と[文献比較](research/LITERATURE.md)に記す。

**四つの超平面の条件を満たす indexed 候補で、最適なbar判定次数は七。** [超平面判定](papers/sections/indexed-hyperplane.tex) の正確な入力は、全始点の双対の幅四までの14641完全対合、四次最高形式の超平面直積上での消滅、対応する一次元による左右乗法の幅一での単射性。AS正則性と多項式増大と三重線型形式の幾何学性が同値になる。任意の標準AS三次元商への全射があれば、完全対合だけで正則正規な一次核を回復できる。全射の核も最初の一本を射影三空間上で探索し、後続三本を線型代数で復元できる。

**七次で初めて失敗する点の全分類。** 上の範囲で U₆∖U₇ の indexed 同型類の集合は A⁵/μ₃ である（`ihp-class`）。全点で超平面の組が一意で、一次元どうしの非自明な零積はない。通常graded表示では可換化の三式が正則列であり、全五係数で最初の対角外Torの位置と次元が一定となる。

**三交換子への四次判定の拡張は不成立。** 中心元 t と yz=xt, zx=−y², xy=−z² を持つ例は、可換化の三式が正則列で、旗条件(P)と内部六次までのbar条件を満たすが指数増大する。七次元数は124、最初の対角外 Tor は dim Tor₆ᴱ(k,k)₇=4。三交換子全体での七次上限は未証明である。`python3 code/verify_indexed_hyperplane.py` が五変数上の一様計算とこの例の有理数計算を再現する。

**四本以上の独立な交換子関係を持つ全候補で最適bar判定次数は四。** 四生成元六二次関係の通常graded代数 A で、関係空間 R の対称射影の階数が二以下、同値に dim(R∩Λ²)≥4 とする。E=A! の次数0〜4が14641で次数四への全対合が完全なら、標準AS正則、EがKoszul、多項式増大、dim A₄=35、E₁に独立な u,v で u²=uv=vu=0 となるものがないことは全て同値である。失敗時には A が二生成一平方関係代数に全射し、dim A₄≥36。実際に dim A₄=38 で二生成自由代数に全射する完全対合付き反例がある。内部次数三までのbar条件は二次性から自動。全可換(2,2)完全交叉への持上げと共通一次因子の両方を含む。さらに任意の標準三生成元AS3商があれば、四次対合条件から正則正規な一次核が自動的に得られる。[主定理と証明](papers/sections/commutative-ci-recognition.tex) の `ccir-main`、`ccir-defect`、`ccir-effective`、`ccir-hyperplane`、`ccir-four-commutators` を参照。

**再現。** `python3 code/verify_commutative_ci.py` で反例・両境界の多項式行列・各枝の検算を実行する。`python3 code/recognize_commutative_ci.py input.json` は A の六関係を6行16列のJSON配列で受け取る。各行は 00,01,…,03,10,…,33 の辞書式順、係数は整数または分数字列。対称射影階数≤2および階数3で共通一次因子のある範囲で、複素数体上の判定を有理数行列だけで行う。`--flags` で旗の12 chartをGröbner基底で検査し、四次判定と照合できる。`in_scope=false` は適用外。数値実験による推定と区別する。

**四直線cycleへの全通常graded持上げを四次で認識できる。** S□=k[x₁,x₂,x₃,x₄]/(x₁x₂,x₃x₄)の八関係から任意の六次元関係空間を取ったAについて、E=A!の次数0〜4が14641で全最高次数対合が完全であることは、Aが標準AS4であることと同値である（`cfr-all-lifts-recognition`）。双対D□は二つの双曲Clifford平面の積であり、二次中心h,sの像が独立なら追加二関係はba+qab, dc+rcd（q,r≠0,1）に強制される。中心像が一以下なら、任意の非零二次形式を許す `rcc-clifford-central-line` を使う。中心切断を持たない正例もあるため、一般化する構造は中心列でなく正規列である。[完全証明](papers/sections/clifford-flag-recognition.tex)。

**任意の一定差分の二重二次曲線への全通常graded持上げを四次までで認識した。** S_dの八次元二次関係空間Q_dに含まれる任意の六次元Rに対して、A=T(V)/(R)が四次元二項係数型AS正則であることは、双対E=A!の次数0〜4の次元が(1,4,6,4,1)で、次数4への全積対合が完全であることと同値である（`rnc-all-stationary-lifts-recognition`）。d=0の可換商S₀=C[x,y,z,w]/(w²,xz−y²)に加え、全てのd≠0を含む。E₅=0・有限次元性・Koszul性・切断の正規性は入力しない。中心二次像の階数をNakayama作用から一以下に抑え、中心正則切断と第二正則正規切断を回復する。非零差分ではNakayama作用のU⊕kWへの分解を二次関係の次元から証明し、六つの直交標準形を全て排除する（`rnc-center-rank-bound`）。全差分と全切断平面を動かしたAS locusもA¹×Gr(2,8)内の有効局所閉集合である（`rnc-locally-closed-as-locus`）。任意indexed・非定常持上げ、標識を忘れた全同型分類、認識次数4の最小性、具体的な新規性は未確定である。

**非零差分の残る中心方向と第二切断を決定した。** c=s−κhを殺したC=D_d/(c)、h=Y²、s=W²で、θ=(Y³−2XYZ)/h、K=W+(d/2)θと置く。K自体はhを逆にした代数の元だが、二次以上のClifford次数成分はCと一致する。四次までの条件を満たす第二切断は、SO(q)による基底変更と非零スカラー倍の下で、純P₂型f=αh+φ(a)、α²−q(a)≠0、または混合型f=YW+(d/2)(2XZ+h)、κ≠d²/4に限られる（`rnc-central-line-recognition`）。ここでP=k⟨X,Y,Z⟩、q(aX+bY+cZ)=b²−ac、φ(X)=XY、φ(Y)=2XZ+h、φ(Z)=YZ。両型は正則正規切断を与える。混合型の双対は次数一中心が零で、斉次化U(sl₂)と通常graded同型ではない（`rnc-mixed-positive-family`）。これは指定中心切断を選んだ表示の一覧であり、抽象的な全同型類の重複を除いた分類ではない。

**任意の一定差分で、h=Y²を殺す全有限切断も決定した。** D(d)/(h)で第二切断は有限性からf=W²+uW+v、u=aX+bY+cZ、v=pXY+qXZ+rYZに正規化できる。AS持上げとなる必要十分条件はda=db=dc=0とτ=ar−bq+cp=0である（`rcc-complete-h-cut`）。この場合は二次PBW・Koszul・Frobeniusで、逐次正則正規列を得る。全有限切断のHilbert列は、許容域で(1,4,6,4,1)、du=0・τ≠0で(1,4,6,3)、du≠0で(1,4,6,2)である（`rcc-hilbert-strata`）。他の中心方向は上の二型と中心像制限により認識できる。

**二重二次曲線の全束列の表示と、零化子法の具体的な障害を得た。** 任意の直線束列を差分dᵢ=(λᵢ₊₁−λᵢ)/2で表し、八つの二次関係と、任意の位置依存係数に対する双対のPBW基底を明示した（`rdp-section-presentation`、`rdp-dual-pbw`）。一定差分の双対D(d)は全中心C[Y²,W²]上自由階数16の素環であり、通常の非零正規冪零元をどの次数にも持たない（`rdo-prime-normal-obstruction`、`rdo-exact-center`）。差分零ではindexedな平方零正規一次族も存在しない。全dで平方零元XYの右零化子は両側でなく、d=0では二つの平方零一次元の非零積も冪零にならない。従って四重直線の普遍的な平方零正規矢の積をそのまま使う方法には障害がある。二切断後には新たな正規元が生じ得るため、全持上げの有限認識を否定する結果ではない。[表示と標準持上げ](papers/sections/ribbon-dual-presentation.tex)、[中心・素性・零化子の障害](papers/sections/ribbon-dual-obstruction.tex)。

**二重二次曲線への標準六関係持上げは三次で判定できる。** 八関係からw²とq=xz+zx−2y²だけを外したA(d)について、AS4であること、全三次元数が20であること、全dᵢが一定であることは同値である（`rdp-canonical-lift`）。隣接係数が違う位置の三次元数は厳密に16となる。一定係数ではw²,qが中心正則列で、非零係数の模型は既知の斉次化U(sl₂)である。全一定差分の通常graded持上げは上の全認識定理で扱う。位置依存の任意の六関係にはこの標準模型の非定常排除を広げない。

**四重直線商を持つ全六関係候補で、有限Frobenius条件とAS性が同値になる。** 任意の両側列δᵢと、S(δ)の八関係空間Qᵢ内の六次元空間Rᵢを取る。Aの二次双対Eについて、全始点で幅0〜5の次元が(1,4,6,4,1,0)、次数4への全積対合が完全であることは、Aが四次元二項係数型AS正則であることと同値である（`ffp-finite-frobenius-as`）。正規切断・整域性・表示の周期性は仮定しない。双対の平方零族W,Zの積ω=WZの零化子商から純二変数関係が一本かつ非退化と分かり（`fdf-frobenius-binary-rank`、`fdf-binary-nondegenerate`）、三次元数20が四つの重なりを全て解消する。従って全次数のPBW基底、左右Koszul性、H_A=(1−t)⁻⁴を得る。固定有限周期の入力なら幅5と有限個の積対合だけで判定でき、この候補族のAS locusは有効可構成である（`ffp-effective-finite-test`）。幅5の最適性や一般四次元候補への同じ判定幅は主張しない。

**正規性を課さない全持上げの存在域はδ一定であり、全て最小indexed周期1である。** S(δ)が次数1で同型な二次商として四次元二項係数型AS代数から得られることは、δᵢが一定であることと同値である（`ffp-complete-lift-locus`）。二変数関係が非対称なら関係は定常であり、対称なら混合補正を内的導分として消した後、位置別の符号変更で一周期化できる（`fli-all-fourfold-lifts-one-period`）。全AS持上げで合成可能な非零経路の積も非零となる（`ffp-composable-domain`）。この枝の非正規持上げの残余は解消したが、指定した二次核が正規列になるとは結論しない。全持上げの逐次Ore表示と全indexed同型分類は下記で尽くす。一般AS4候補の有限被覆は未解決である。

**四重直線商を持つ全AS持上げのindexed同型類を分類した。** 指定商・その核・二変数部分を忘れた同型類は、量子型Q_q（q≠0,±1、q↔q⁻¹）、対称型C（A¹と四点）、二導分型H(κ)（κ²）、一導分型の二つの表、残る中心曲率二類の非交和である（`flclass-complete-indexed-classification`）。一導分型ではD:U→Sym²Uの階数r=2の類が{0,1}×({(s,p)∈A²:p≠1}⊔Gm⊔{*})、r=1の類がP¹と12点となる。全曲率軌道を明示し、可換三空間Hと二変数部分Uの内在的回復、中心・交換子像を用いて標識を忘れた通常graded分類を証明した（`fcr1-unmarked-graded`）。階数0/1の微分Ore模型の任意indexed同型は位置別スカラーを除いて一つのgraded同型である（`fri-indexed-graded-rigidity`）。正規一次矢の対の作用比を用い、量子・対称・二導分・一導分/中心曲率の四群を分離した。Jordan型と中心平方曲率だけを一導分r=1の表へ統合し、全表示の重複を除いた（`flclass-branch-separation`、`flclass-central-overlap`）。これはこの商を持つ対象の同型類集合の分類であり、全AS4の被覆やmoduli stack同値ではない。導分単独の分類はCLOR14の既知の二次元evolution algebra分類に対応し、曲率・indexed剛性・全枝統合の新規性は未確定である。

**四重直線商の全候補は三次までの行列で認識でき、AS locusは局所閉である。** 純二変数関係が一本、その行列が非退化、全始点でA₃=20という三条件がAS性の必要十分条件となる（`fcf-cubic-as-recognition`）。固定周期では、関係線・非退化性の開集合上で64×48関係挿入行列の全45次小行列式を零とすればよい（`fcf-locally-closed-as-locus`）。双対四・五次と最高次数対合は入力しない。nc-p3の固定版1681f359に同じ三次認識があることを確認し、本稿では全Ore模型による独立証明を与えた。従来の幅5のFrobenius認識も有効であり、一般AS4の三次認識や最小判定幅は主張しない。

**非被約枝の次数保存は自動である。** 純一次元CM曲線のgeneric multiplicityをmα、豊富な束の成分次数をdαとすると、Σmαdα=4、全dα>0となる。非被約なら少なくとも一つのmα≥2であり、可能な重複度の各組で正整数解dαは一意である（`ugo-nonreduced-automatic-balance`）。従って非被約な二次完全交叉間の同型グラフは成分次数を自動的に保存し、追加の平方評価検査は不要となる。被約な混合次数の枝は別に検査する。

**速い19/20小行列式条件も通過する非Koszulグラフを構成した。** 三成分の輪に多重次数(2,1,1)の束を置き、三成分を巡回する同型を用いる。E=V(ab−x²,cx)の両射影はスキームとして正確な同型グラフで、四次minorのspanは19次元、三次minorは20次元だが、切断代数は非Koszulである（`ugo-exact-fast-graph`、`ugo-non-koszul-cycle`）。右Koszul複体は内部次数4以下で完全、内部次数5に初めてH₃,₅≅kが現れる（`ugo-first-obstruction`）。非境界cycleとそれを検出する汎函数を本文で明示し、全テンソルのQQ計算でも確認した。これはKoszul複体のホモロジーであり、Tor₃,₅との同一視は主張しない。

**被約性を仮定せず、全ての二次完全交叉曲線の切断代数を一つの定理で認証できる。** H⁰(O_C)=H¹(O_C)=k、ω_C≅O_Cを満たす射影Gorenstein曲線Cと次数4の豊富な束Hに対し、各被約既約成分上でHと同じ次数を持つ任意の束列Lᵢを取る。その切断Z代数は二次・左右Koszulで、行Hilbert級数は(1+z)²/(1−z)²、線型Betti数はβₙ=4nである（`uec-koszul-section-algebra`）。Hernández Ruipérez–López Martín–Sánchez Gómez–Tejero Prietoの既知のFourier–Mukai半安定性保存から評価核の再帰を構成する。非被約・可約・特異な型を分類して個別認証する必要はなくなった。この任意列の系の新規性は未確定。完全な仮定と証明は[一様切断定理](papers/sections/uniform-elliptic-certificates.tex)。

**成分次数保存も有限計算で判定し、一般incidenceへ組み込んだ。** 同型グラフΓの被約化F上でB=O(−2,2)|Fと置くと、次数保存は「H⁰(F,B)=0、または評価写像H⁰(F,B)⊗O_F→Bが全射」と同値である（`rec-balance-square-test`）。被約台の有限incidenceと有限層コホモロジー計算により有効可構成になる。逐次正規二族・固定有限群の捩り・任意の二次完全交叉・実際の次数保存グラフの存在も、有効可構成なAS認証域を与える（`gic-effective-incidence`）。全AS locusとの一致や、認証外の点の非AS性は結論しない。一般の存在消去の全実装は未完である。

**グラフの条件をスキームとして正確に有限判定する。** 各8×4評価行列Mについて、I₄(M)の射影飽和が曲線の二次完全交叉イデアルと等しいことと、I₃(M)₉=S₉（dim S₉=220）が必要十分である。前者は四つのアフィンchartのGröbner基底で判定し、後者はrank≤2の射影点を排除する。次数9は射影座標環の上界であり、AS認識のKoszul cutoffではない。整な四次完全交叉の条件も、直線・平面conicを含む二つの固有incidenceの像の補集合として有効に求められる。詳細は[有限incidence](papers/sections/geometric-incidence.tex)。

**次数条件の必要な役割と非被約入力を具体化した。** 直線と有理正規三次曲線を交換する同型グラフでは、両射影がスキームとして正確なグラフでも、多重次数が(1,3)から(3,1)へ変わる。四次minorの線型包も18次元で、速い19次元条件を満たさない（`gic-unbalanced-exact-graph`）。この交換を交互に繰り返す切断代数は、二次双対が自由二矢代数へ全射するため非Koszulである。全ての次数不保存列が非Koszulという主張ではない。別に四重直線V(x²,y²)の全次数4束をPic=Z⊕Gaで記述し、任意の非定常差分係数の八二次関係と全次数PBW基底を与えた（`qll-koszul-section-algebra`）。[有限検証コード](code/verify_balanced_curve_certificates.py)は全12三次曖昧さを独立隣接パラメータ上で解消し、四重直線と直線＋三次曲線の全グラフをQQ上で検査する。被約型には[初等的な評価核filtration証明](papers/sections/reduced-elliptic-certificates.tex)も保持する。

**独立な二変数族の全AS locusを決定した。** U=[[u,2],[3,5]]、V=[[2,3],[5,7]]、S=S′=[[t,1],[5,3]] とする同補完族 Aᵇⁱ(u,t) を用いる。入力域と四つの孤立障害点を

$$
T=D(3t-5)\subset\mathbb A^2_{\mathbb C},\qquad
\Sigma_{\mathrm{bi}}=\left\{
\left(\frac{294}{625},\frac{14}{25}\right),
\left(\frac83,\frac43\right),
\left(\frac75,\frac7{10}\right),
\left(\frac{10}3,\frac{250}{63}\right)\right\}
$$

と置くと、**四次元二項係数型の両側AS正則性は、(u,t)∈𝒰:=T∖(V(25u−28)∪Σ_bi)と同値**である。𝒰上では二つの二次正規族が左右正則列をなし、各行のHilbert級数は(1−z)⁻⁴となる。残る入力はすべて指数増大するので、有限GK次元のlocusも𝒰に一致し、そこでのGK次元は4である。二つのパラメータが同型類を重複なく表すという主張は含めない。[全域の定理と証明](papers/sections/klein-bivariate-recognition.tex)は `biv-complete-as-locus`。

**全認証域は二つの基本開集合で明示できる。**

$$
\begin{aligned}
H&=(3t-5)(25u-28),\\
\Phi&=(u-2t)(25u-21t),\\
\Psi&=(25u-71t+28)(71u-42t-70),\\
\mathcal U&=D(H\Phi)\cup D(H\Psi).
\end{aligned}
$$

V(Φ,Ψ)はちょうど被約な四点Σ_biである。二次双対が146410型Frobenius代数となる候補locusはΩ=D(H)であり、Ω内のAS locusは開集合だが、一つの正則函数の非消滅集合ではない。補集合が非空な余次元2の集合であることを主イデアル定理に用いる（`biv-nonprincipal-open`）。

**この二変数候補族の右A-Koszul複体の最適な一様内部次数cutoffは7である。** Ω上で内部次数7以下の完全性とAS性は同値となる。四つの孤立点はすべて次数6まで通過し、次数7で第二ホモロジーが発生する。その四始点の次元は、上の四点の前半二点で(8,18,8,18)、後半二点で(18,8,18,8)である。直接計算したのは右A-Koszul複体であり、双対のbar複体や両側の複体を独立に再計算したという意味ではない（`biv-optimal-cutoff`）。

全域の認証は、九直線の補集合、七本の境界直線の交点外全域、残る九交点を尽くす。滑らかな領域D(Δ_bi)の境界は

$$
\Delta_{\mathrm{bi}}=(3t-5)(3t-4)(25t-14)(2t-u)(5t-2u)
(3u-10)(5u-7)(25u-28)(21t-25u)
$$

で与えられる。この領域では幾何32個・双対32個の局所化小行列式イデアルをQQ上で単位とし、境界直線では実際の小行列式の局所化gcdを使う。二方向の軌道接商での独立性（61→63）、鉛筆の交比N/DとD=N+Mも保持した。元のテンソルから全層を再生成する現行の入口は [verify_klein_bivariate_classification.py](code/verify_klein_bivariate_classification.py) である。全次数の結論には本文の独立な切断代数定理と正規元認識を用いる。

**共通対合を持つ旧証明書も特例として保持する。** `enr-automatic-low-injections` の混合核(q₁,−q₀)を、一般の逐次正規列では(u,−q₀)へ置き換える。第二成分の非零性だけで必要な次元を決められるため、uの非零性を先取りしない。四次積の非零性、Noether性、整域性も追加仮定しない。非特異な二次曲面を含む鉛筆の四次minorだけによる認証は `esc-quartic-only-graph` に保持する。

**退化曲線の独立な全次数認証を拡張した。** 四直線の輪、一頂点を共有する四直線、二重二次曲線について、所定の多重次数を持つ任意の直線束列の切断Z代数が二次かつ左右Koszulであることを証明した。四直線の輪では節点値基底と二次関係、一頂点型ではconductorによる降下と有限filtration、二重二次曲線では評価核の再帰を使う。いずれも行Hilbert級数は(1+z)²/(1−z)²である。[三つの退化型の切断証明書](papers/sections/degenerate-elliptic-certificates.tex)を、滑らかな楕円型・二conic節点型と合わせて、残る五つの正の交点を認証した。

**負の直線と孤立四点では全次数の指数増大を証明した。** u=28/25の全t≠5/3には既存の自由corner構成を適用する。孤立四点のうち偶位置の二点では同時評価から矢次元(1,2,1,2)の自由巡回quiver商を作り、奇位置の二点では既存の自由corner補題を使う。各場合に次数4の少なくとも四つの自由生成元を得る。孤立四点ではFrobenius双対と正規性が保たれるが、二正規商の次数3は12または14、次数4は22となり、独立な商の認証条件が失われる。u=7/5の全AS locusはt≠5/3,7/10、u=10/3ではt≠5/3,250/63である。

**二つのAS基本開集合上で任意基底変更も認証した。** g=HΦまたはHΨ、R=Q[u,t,g⁻¹]とすると、全次数のA/B/Cと二次双対は有限射影R加群となる。正規元の乗法完全列と左右の相対Koszul複体は、R上で内部次数ごとに分裂完全である。従って平坦性・被約性・Noether性を仮定しない任意の可換R代数への基底変更後も、完全性と両正規元の左右正則性が保たれる（`biv-relative-projectivity`）。この二変数族による全四次元候補の被覆は主張しない。全四窓の認識は別途 sbr-input の外部定理で得られるが、二変数族の全同型分離と任意次元の全候補認識は未解決である。

**中心が落ちる同補完曲線の一般点は、AS正則でありながら全中心上有限でない。** 特殊fiberの中心正則列から得る半単純局所化と、既に認証した非零中心Poisson括弧を用いて証明した。一般中心上有限だと仮定すると、中心係数モニック関係の付値還元により特殊中心が形式中心の還元体上代数的となり、標数零では括弧が零となって矛盾する。素性や一般fiberのNoether性は仮定しない。従って高次数の中心正則列へ変更してもこの一般点は認証できず、全てのQ超越的複素fiberでも同じ結論となる。固定中心次数型の認証域は有限個の代数的点に限られるが、その有限集合の具体出力と全代数的パラメータでの中心有限性の分類は未実施。[全中心に対する障害](papers/sections/central-finiteness-obstruction.tex)に証明した。一般fiberの非PI性は主張しない。

**同補完曲線の全AS locusを決定した。** A°(t)は、元のテンソルが定義される全入力域 T°=C\{5/3} で四次元14641型AS正則となる。滑らかな楕円商は六つの幾何chartと五つの有限代数chartで覆い、それぞれの除外積のQQ[t]上のgcdが Δ=(2t−1)(3t−5)(3t−4)(5t−2)(21t−25)(25t−14) となることを厳密計算した。残る五点 1/2,4/3,2/5,25/21,14/25 では商が二つの滑らかな二次曲線の二節点での和になるが、各成分の次数が2の任意の直線束列について評価核から全線型分解を構成でき、同じAS認識が通る。証明は[全域認証](papers/sections/klein-elliptic-recognition.tex)、全次数の入力は[滑らかな楕円曲線](papers/sections/elliptic-section-certificates.tex)と[二成分節点曲線](papers/sections/nodal-elliptic-certificates.tex)、持上げは[二正規元認識](papers/sections/elliptic-normal-recognition.tex)。既知AS点や全次数Hilbert級数を計算の入力にせず、途中商のKoszul性も仮定しない。入力極5/3の表示上の極限はflattening rank2であり、この族のAS fiberには数えない。一般点と全Q超越的fiberの中心上非有限性は上の定理と両立する。

**全入力域の相対自由性と普遍的な分解も従う。** R₀=Q[t,(3t−5)⁻¹]上で、A°と二つの正規商、二次双対の全次数成分は有限自由となる。相対14641型Koszul複体は各内部次数でR₀加群として分裂完全なので、平坦でない基底や非被約な基底を含む任意の可換R₀代数への基底変更後も完全である（`ker-universal-flatness`）。二次双対の基底変更には次数2の関係空間が直和因子であることを先に用いる。これは中心の形成と任意基底変更が可換という主張ではなく、中心の跳躍と両立する。

**同補完曲線の任意の基底変更に対して、中心と認証域を決定した。** h=t−cをf∈Rへ送ると、相対四次中心はR³⊕Ann_R(f)²、fiberwise認証域はV(f)、相対認証域はD(Ann_R(f))となる。被約基礎では最後の集合はV(f)の内部だが、非被約基礎では異なり得る。滑らかな局所整基礎でもf≠0なら相対四中心認証域は空である。h=u^rにより、失われる二中心の最初の障害を変形次数rまで遅らせられる。一方、固定した有限交換子行列ではArtin–Reesにより有限jet判定が停止する。[基底変更の節](papers/sections/central-base-change.tex)に証明した。変形次数とKoszul複体の内部次数cutoffを区別し、独立な全変形方向の計算とは扱わない。

**中心の持上げを保証する導分条件も、具体的な基点で認証した。** 保持する t=2 の入力で、四次導分は140次元、内導分は135次元、四次中心のEuler倍は5次元となり、両者の和が全導分を張ることをQQで確認した。この一点のAS・中心正則性の独立認証と[任意次元の開近傍定理](papers/sections/euler-central-recognition.tex)を合わせると、全四次元候補上で同点を含むAS開近傍を構成できる。ここでの計算済み対象は一点の有限行列であり、開近傍の全定義不等式の展開は未実行である。

**中心の同時持上げと、実際の失敗を分離した。** 同次数の中心空間WからHH¹への写像で、中心評価が交代的になる有限核を定義した。各段階の実障害はこの核に入り、その消滅が指定された同時持上げの必要十分条件となる。核全体が零なら全Wが任意の完備平坦変形へ同時に延びる。最小周期2の点 c=123/196 では核は一次元、生成写像Uはrank2で、その核Kは3次元となる。全単一四次中心評価はK上でrank5、それ以外でrank6、二中心の共同評価は商V/Kで独立ならrank7である。

**同じAS点を通る別の曲線では、中心が実際に五次元から三次元へ落ちる。** S′=Sとした同補完曲線のQQ一次障害rank2と、QQ(t)上の四次中心の次元3を計算した。特殊fiberと一般fiberはASであり、相対中心の特殊化像は厳密にKとなる。全候補接77・軌道61・全中心持上げ接76を得て、全候補上へ四つの四次中心正則元を延ばすことはできないと分かった。四次中心生成環はQ[x,y,α,β,γ]/(γ²−αβ)で、Kからの中心正則列の最大長は2。実形式変形は全中心に非零のPoisson括弧を与え、KはCasimirになる。同補完曲線の全AS locusは上記の全域認証で決定したが、全中心の表示は未決定である。

**二変数の節点局所族では認証域を式まで計算した。** 二曲線をR=Q[s,t]_(s,t)/(st)上で貼ると、相対中心はR³⊕(s)²となる。剰余加群自体は5次元だが、節点での中心値の像は3次元である。固定次数(4,4,4,4)の相対認証域はD(s)、fiberwise認証域はV(t)。[中心変形の節](papers/sections/klein-centre-deformations.tex)に証明し、全候補の多変数算法の実装とは区別する。

中心上有限なAS代数は、任意の斉次中心Noether正規化上で自由となることを、AS–Gorenstein条件と中心Koszul複体から直接証明した。従って全次数型の認証域の和は中心有限AS locusに一致する。ただし原始n乗根の量子平面は中心の最小正次数がnなので、次数型の有限リストでこの全体を覆う方法は一般には不可能である。AS分類そのものの不可能性とは異なる。

**関連研究との役割を区別する。** t=2の接空間76・軌道61・商15、中心の全成分方向への延長、AS開近傍そのものはnc-p3の既知結果である。本repoでは同点のAS・中心・Euler条件からなる有限証明書を独立認証し、一般次元の算法へ接続する。中心持上げの外導分による障害原理にはEtingof–SchedlerとRainsの先行研究があり、一次資料の仮定・参照箇所を[文献比較](research/LITERATURE.md)に明記した。一般化と有限算法の組合せの新規性は未確定である。

**明示一変数族のAS locus、最小認識幅、族内の同型分類を決定した。** 対象は四周期の族 A(t) で、入力域と五つの障害点は

$$
T=\mathbb C\setminus\{5/3,142/159\},\qquad
\Sigma=\left\{\frac12,\frac{14}{25},\frac43,\frac{25}{21},\frac{36107}{31164}\right\}.
$$

入力域 T 上でのAS判定多項式は、明示的に

$$
\delta_{\mathrm{AS}}(t)=P_\Sigma(t)
=(2t-1)(25t-14)(3t-4)(21t-25)(31164t-36107)
$$

と取れる。**A(t) が四次元二項係数型AS正則であることと、δ_AS(t)≠0 は同値**である。全ての正のfiberで四つの四次中心元を選べ、各始点の行 e_iB(t) は、それらが生成する四変数多項式環上自由階数256となる。証明には四中心商の次数13までの上界、独立に既知の一般AS点から得る全次数Hilbert下界、残る全既約因子の算術認証を用いる。全域の定理と証明は[AS locusの節](papers/sections/klein-as-locus.tex)にある。

**この曲線の最小の一様内部次数cutoffは7である。** 全入力域で二次双対は1,4,6,4,1型のFrobenius代数となる。双対を四周期で折り畳んだ E(t) と S=ℂ⁴ について、AS性は

$$
\operatorname{Tor}^{E(t)}_i(S,S)_j=0
\quad(1\leq i<j\leq7)
$$

と同値であり、U₇=U₈=…=T\Σとなる。四つの障害点がU₆を通過するため、6以下のcutoffでは足りない。この値7はこの一変数族の認識幅である。

**族内のAS同型類は T\Σ によって重複なく分類される。** 全a,b∈Tで、ある整数rについて A(a)≅A(b)(r) となることとa=bは同値であり、ASでないfiberも含めて異なるパラメータのindexed同型・shift同値を排除した。t=2を含む非空開集合では最小周期4、t=123/196ではASのまま最小周期2となる。各fiber自身の最小周期の全決定は残っている。

一般の対象については、有限テンソルによる候補の表示とindexed同型類の群軌道表示を明示した。残る核心は、候補の**Koszul性を全次数にわたって有限認識できるか**である。全四次元候補の認識は別途 sbr-input の外部定理で得られる。任意次元の全候補認識は未解決であり、この一変数族による全被覆は主張しない。

**この曲線ではAS、中心上有限、有限GK次元、左右Noetherの各locusが全て T\Σ に一致する。** 折畳みB(t)のGK次元は、t∉Σで厳密に4、t∈Σで∞である。五中心の二次関係をQQ(t)上で求め、一cornerでの恒等式から中心式の平方零性を導く独立の増大証明も保持している。一般点の四次中心部分環は非退化二次超曲面となる。これらの同値はこの明示族の全域計算に基づくもので、一般の代数への含意ではない。

四つの遅い非Koszul点ではE∈U₆\U₇で、該当する始点のA₇は局所パラメータuについて **D¹²⁰⊕(D/(u))⁶** となる。t=1/2では六サイクルと次数8への右作用24→17を構成し、最小分解の対角外Torを次数8まで決定した。第三Koszulホモロジーから左単純のExt¹が7次元となり、正次数の中心正則列長2を排除した。

**評価rankによるAS性の必要十分条件も得た。** 六つの二次関係R_i(t)の第一変数を[x]∈ℙ³で評価した6×4行列をM_i(x;t)とすると、全i=0,1,2,3と全[x]でrank M_i(x;t)≥3であることがAS性と同値となる。rank≤2の評価点が存在するlocusは厳密にΣである。第五点t*=36107/31164ではE∈U₃\U₄、全始点でA₄の次元は36、局所成分は **D³⁵⊕D/(t−t*)** である。入力域でA≤5が標準次元から外れるのもこの一点だけである。五点全てに、四生成元自由代数をcornerに持つ明示商を構成したため、指数増大、中心上非有限性、左右Noether性の否定が全次数で従う。各foldの通常の有限次元右加群圏には、二生成元自由代数の加群圏が全次元11倍で完全充満忠実に埋め込まれる。この加群圏の主張はAS代数の有限分類の否定を意味しない。

境界の正の認証には、独立に既知の一般AS点から得る全次数Hilbert下界と、中心商の次数13までの上界を併用する。局所整域上の低次数自由性と中心核の基底変更から、有限体の一点で数体の全共役根を認証できることも証明した。一般点のAS性を入力しない元の認証とは依存を区別する。

本研究は、既存の **as4の有限係数被覆と通常graded四次元の有限認識**、**nc-p3の有限bar被覆証明書**、**非可換二次曲面の有限ambient認識**を、任意次元の証明書の枠組みへ抽出する研究でもある。対応する現行原稿の仮定・固定出典・今回の確認範囲は[文献比較](research/LITERATURE.md)と[研究ノート](research/NOTES.md)に記す。as4の全分類依存を今回独立監査したわけではなく、その通常graded対象を全indexed対象と同一視しない。

## 主張と証明先

任意次元に使う一般原理と証明書を先に置き、既存の低次元適用・反例を続ける。各行の仮定と到達範囲を保持し、未完の全被覆を既証明と扱わない。

| 主張 | 状態と証明先 |
| --- | --- |
| Frobenius双対、d周期性、量子行列式への帰着 | BP94の既知結果を用い、[有限テンソル模型](papers/sections/finite-model.tex)に規約と証明を明記 |
| 二次性は幅d+1までで認識できる | [有限テンソル模型](papers/sections/finite-model.tex)。Koszul性の判定範囲とは異なる |
| 固定有限型族で、Koszul locusの可構成性・開性・一様有限cutoffが同値 | [有限認識と軌道分類](papers/sections/finite-detection.tex)に証明。複素閉点版には非可算性を用いる |
| 可算な可構成Koszul証明書の完全な族があれば有限認識できる | [有限認識と軌道分類](papers/sections/finite-detection.tex)に証明。有効列挙できればcutoffを探索可能。全二項係数型への証明書の完全性は未証明 |
| 有効可構成な正則locusから全同型類を有限分類 | [有限認識と軌道分類](papers/sections/finite-detection.tex)。構成的Rosenlichtを用いる条件付き結論 |
| 有限長候補複体のホモロジー有限生成からのcutoff | [有限生成による判定](papers/sections/low-and-certificates.tex)に証明。全次数での平坦性・必要な有限生成性・効果性は追加仮定 |
| 有限filtrationと、可構成な無限イデアル族の証明書 | [有限filtration](papers/sections/filtration-certificates.tex)・[楕円型のfiltration障害](papers/sections/elliptic-obstruction.tex)・[記号的filtration](papers/sections/symbolic-filtrations.tex)。固定した有限の型・記号式について、存在locusが有効可構成でKoszul性の十分条件となる |
| filtrationだけでは全対象を覆えない | d≥5の一般の二次完全交叉による既知障害を本対象へ適用。有限・無限いずれのfiltrationも持たないKoszul binomial例がある |
| 正規元の全次数正則性の有限認識 | [正規拡大](papers/sections/normal-extensions.tex) `ne-regularity`、[indexed正規族](papers/sections/indexed-normal-extensions.tex) `ine-general-regularity`。次数mの正規元と商Bについて、t₂,t₃が既知ならN=max{0,2−m,t₂,t₃−m}までの左右注入性で判定 |
| 任意dの二次正規拡大によるAS認識 | [正規拡大](papers/sections/normal-extensions.tex) `ne-finite-recognition`。Koszul商とH_B=(1−t²)/(1−t)^dを入力し、Aの次数4、A!の次数d+1までで認識。Noether仮定不要 |
| 有限周期のindexed正規族による認識 | [indexed正規族](papers/sections/indexed-normal-extensions.tex) `ine-recognition`。Tor₁の頂点置換を記録して上の認識を移す。商の全次数性質は別の認証済み入力 |
| 二次正規族の被覆制約 | [indexed正規族](papers/sections/indexed-normal-extensions.tex) `ine-period-obstruction`。次数mの正則正規族はgcd(d,m)周期性を強制。二次族は最小周期4の対象を覆えない |
| 高次数K₂商からのKoszul持上げ | [高次正規拡大](papers/sections/higher-normal-extensions.tex) `hne-koszul-lift`。H_B=(1−t^m)/(1−t)^d、H_(A!)=(1+t)^d、正規正則切断を仮定し、mが偶数またはm≥dなら持上げ。新規性未確定 |
| Frobenius双対による範囲の強化 | [高次正規拡大](papers/sections/higher-normal-extensions.tex) `hne-frobenius-lift`。双対がFrobeniusならmが偶数または2m>dで持上げ。AS有限認識とindexed版もこの範囲で成立。奇数2m≤dには下記の追加条件を用いる |
| 反標準次数m=dの有限認識 | [高次正規拡大](papers/sections/higher-normal-extensions.tex)・[高次切断のindexed版](papers/sections/higher-normal-indexed.tex) `hne-anticanonical`、`hine-recognition`。通常graded・有限周期indexedでAの幅2d、A!の幅d+1までで認識。d=4では8と5。商のK₂性・全Hilbert式は独立の認証済み入力 |
| 全奇数mの追加有限証明書 | [双対イデアル証明書](papers/sections/torsion-ideal-certificates.tex) `tic-finite-recognition`、`tic-indexed-recognition`。安定u-torsion核のHilbert条件を満たす両側イデアルの不存在を、有限個のGrassmann多様体上で判定。固定族で有効開条件。全対象での成立は未証明 |
| 境界d=2mの乗法条件 | [双対イデアル証明書](papers/sections/torsion-ideal-certificates.tex) `tic-boundary-rank`。各始点の全非零の次数一元についてE_(m−1)→E_mの乗法rank≥2なら十分。通常graded・indexed双方に証明。外積代数で成立 |
| 商の独立した有限K₂・Hilbert証明書 | [有限K₂証明書](papers/sections/finite-k2-certificates.tex) `k2-periodic-certificate`。有限の代数・像の加群Gröbner基底、有理Hilbert式、周期行列から全分解を認証し、CS行列の有限rank検査でK₂性を得る。固定証明書型の支持は有効可構成。全商での存在は未証明 |
| 本質的Gröbner基底の適用制限 | [有限K₂証明書](papers/sections/finite-k2-certificates.tex) `k2-essential-pbw-obstruction`。高次数商に本質的Gröbner基底があれば、二次coverは同じ基底・順序でPBW。Phanの十分条件だけでは非PBW coverへ広がらない |
| 中心上の有限模型による直接AS認識 | [中心加群模型](papers/sections/central-module-certificates.tex) `cmc-direct-recognition`。模型を相互写像と所属証拠で認証し、Koszul複体の全完全性を可換加群Gröbner計算で判定。商は不要。固定型の支持は有効可構成 |
| 任意次元・有限周期の正規切断の全分解 | [有限高次ホモトピー](papers/sections/indexed-homotopy-certificates.tex) `ihh-finite-construction`、`ihh-indexed-certificate`。独立に認証した長さdのKoszul分解から、次数2+⌊(d+1)/2⌋(m−2)までの線型代数で高次ホモトピー、全最小分解、twisted tail、K₂性を構成。未知ambientの認識とは区別 |
| 有限中心商からの停止するindexed模型構成 | [indexed中心模型](papers/sections/indexed-central-certificates.tex) `icc-central-quotient-model`、`icc-indexed-recognition`。中心元と商の有限幅消滅だけから有限可換加群模型を構成し、全Koszul完全性を直接判定。ambient AS性は入力しない |
| 中心次数・中心商の消滅幅を固定した有限認識 | [indexed中心模型](papers/sections/indexed-central-certificates.tex) `icc-constructible-coverage`。そのような中心元を持つ候補、およびAS部分が有効可構成。閉包段数・最終加群表示・Gröbner基底の型は事前固定不要。全中心有限AS点を覆う次数の一様有界性は量子平面により否定される |
| 中心自由性の明示的な有限幅と良い還元 | [有限幅と良い還元](papers/sections/modular-indexed-certificates.tex) `mic-bounded-central-freeness`、`mic-good-reduction-lift`。最高商次数s・関係次数r・中心次数e_jに対しmax{s+r,max e_j}までで自由性を認証。有限双対の整係数自由性から標数零へKoszul性を持上げ |
| 相対中心次数型の最大開認証域 | [相対中心の認識](papers/sections/relative-centre-open.tex) `rco-effective-maximal-open`。元の族上に延長する指定次数の中心正則列を持つAS点を、既知AS基点・導分条件なしに正確に計算。有限格子で実際の中心を固定した有限証明書を出力 |
| 固定中心次数型のfiberごとの有限認識 | [相対中心の認識](papers/sections/relative-centre-open.tex) `rco-fibre-constructible`。交換子の有限階数層化後に最大開算法を適用し、同次数の中心正則列を持つ全AS fiberを有効可構成に決定。元の基礎上の開性や中心延長とは区別 |
| 中心の持上げからの任意次元AS開認識 | [中心持上げと導分評価](papers/sections/euler-central-recognition.tex)。中心正則列を持つ既知AS点で、各元への正次数外導分の評価単射性を有限検査し、有効なAS開近傍を構成。形式核の平坦基底変換と有限生成Pホモロジーを用いる。全点被覆・新規性は未確定 |
| 中心有限AS点の正則正規化と次数の限界 | [相対中心の認識](papers/sections/relative-centre-open.tex) `rco-central-finite-regular`。AS–Gorensteinとhyper-Extから中心Noether正規化上の自由性。次数型の和は中心有限AS locusだが、量子平面により次数は非有界 |
| 全一定差分ribbonへの通常graded持上げ認識 | `rnc-all-stationary-lifts-recognition`。全dで双対の次数0〜4の14641と全最高次数対合 iff AS4。E₅=0・有限性・正規切断は帰結。任意indexedへの拡張は未完 |
| 中心二次像と全中心直線 | `rfc-center-rank-bound`、`rnc-center-rank-bound`、`rcc-central-line-recognition`、`rnc-central-line-recognition`。全一定dで階数2を排除し正則正規切断を回復。非零差分の純P₂型と混合型を尽くす |
| h切断と全差分の局所閉性 | `rcc-complete-h-cut`、`rcc-hilbert-strata`は全一定dでdu=0,τ=0を認識。`rnc-locally-closed-as-locus`はA¹×Gr(2,8)上の全AS locusを有限rankと開条件で記述 |
| 四重直線商の全候補の有限認識 | `fdf-frobenius-binary-rank`、`ffp-finite-frobenius-as`、`ffp-effective-finite-test`。正規性なしで有限Frobenius iff PBW・KoszulなAS4。固定有限周期なら双対幅5と最高次数対合による有効可構成判定 |
| 全持上げ存在域と一周期性 | `ffp-complete-lift-locus`、`fli-all-fourfold-lifts-one-period`。δ一定 iff AS持上げが存在。全て最小indexed周期1であり、非零合成可能経路の積も非零。二次核の正規性は結論しない |
| 四重直線への全持上げのindexed分類 | `flclass-complete-indexed-classification`。六行の非交和で全同型類を分類。一導分の剛性・全曲率軌道・正規対作用比による枝分離。全AS4の被覆やstack同値ではない |
| 交代AS族の全同型分類 | `fli-indexed-classification`、`fli-graded-classification`。A(d,η)のindexed同型類と一周期模型の通常graded同型類はP¹(C)⊔{*}。全持上げの分類やstack同値とは区別 |
| 独立な二変数族の全AS locus | `biv-complete-as-locus`。AS locusと有限GK次元のlocusは𝒰=T∖(V(25u−28)∪Σ_bi)に一致し、そのGK次元は4。残る入力はすべて指数増大。全層を元のテンソルから再生成して認証。二変数の全同型分離は未決定 |
| 二つの基本開集合と非基本開性 | `biv-two-principal-charts`、`biv-nonprincipal-open`。V(Φ,Ψ)は被約な四孤立点で、𝒰=D(HΦ)∪D(HΨ)。Frobenius候補Ω=D(H)内の𝒰は単一の正則函数の非消滅集合ではない |
| 二変数候補の最適cutoff | `biv-optimal-cutoff`。Ω上では右A-Koszul複体の内部次数7以下の完全性とAS性が同値。四孤立点は次数6まで完全で、次数7のH₂が非零。7はこの族の最小一様上限 |
| 全二次完全交叉の一様切断定理 | `uec-koszul-section-algebra`、`uec-ci-section-algebra`。非被約を含む共通数値類の任意束列で二次・左右Koszul、βₙ=4n。HRLST09からの系、新規性未確定 |
| 二正規切断の有限incidenceと次数保存 | `gic-effective-incidence`、`rec-balance-square-test`。任意のCIと次数保存グラフを認証。証明書の像は有効可構成。全AS被覆と一般消去の全実装は未完 |
| 四重直線と次数の非自動性 | `qll-koszul-section-algebra`、`gic-unbalanced-exact-graph`。任意非定常差分の明示PBW、exact graphから次数保存やrank19条件が従わない具体例 |
| 既約節点・尖点と接触二conic | `iec-koszul-section-algebra`、`nec-koszul-section-algebra`。任意の所定次数束列の全線型分解。前者はBK06の球面対象分類を使用、後者は長さ2の交叉に評価核帰納を拡張 |
| スキームとしてのグラフ認識 | `gic-exact-graph`、`gic-cubic-degree-nine`。四chartのイデアル一致と三次minorイデアルの次数9条件が必要十分。`gic-integral-pencil` は直線・conicの固有incidenceから整性を認識 |
| 二正規元認識の入力削減 | `enr-automatic-low-injections`。Eの14641型と正規性、独立なCのKoszul性・Hilbert式から低単射性は自動。`esc-quartic-only-graph` は非特異鉛筆成分により三次minor検査を省く |
| 滑らか域・七境界・九交点の全被覆 | `biv-full-smooth-locus`、`biv-seven-nodal-lines`、`biv-positive-intersections`。九直線の補集合、七本の交点外、残る九点を尽くす。九点のうち五点は三つの退化型の切断定理でASと認証し、四点は自由cornerで排除 |
| 負の直線・四孤立点と垂直切片の全決定 | `biv-negative-line`、`biv-isolated-negative`。u=28/25全域と四孤立点に指数増大の自由corner商。u=7/5ではt≠5/3,7/10、u=10/3ではt≠5/3,250/63が全AS locus |
| 四直線の輪・一頂点型・二重二次曲線の切断定理 | `flc-cycle-section-algebra`、`flc-concurrent-section-algebra`、`dec-ribbon-section-algebra`。所定の多重次数の任意の束列で二次性・左右Koszul性・行Hilbert級数(1+z)²/(1−z)²を証明。`dec-finite-graph-recognition` で実際の商代数へ接続 |
| 二変数の幾何と任意基底変更 | `biv-two-directions`、`biv-pencil-cross-ratio`、`biv-relative-projectivity`。軌道61→63、交比N/DとD=N+M。二つのAS基本開D(HΦ),D(HΨ)上で全次数成分が有限射影となり、任意基底変更後も正規列と左右Koszul分解を保つ |
| 全次数の中心有限性障害 | `cfo-poisson-excludes-central-finiteness`、`kcd-generic-not-center-finite`。特殊中心の非零Poisson括弧から一般AS fiberの中心上非有限性。固定中心次数型は有限個の代数的点のみ |
| 二次正規鉛筆と楕円グラフ | `knp-normal-pencil`、`knp-local-regular-sequence`、`knp-twisted-point-curve`。QQ(t)上の正規二族・三中心積、D上正則列、t=2のKlein捩り後の四つの楕円曲線と同型グラフ |
| 楕円切断Z代数の全Koszul分解 | `esc-koszul-section-algebra`、`esc-finite-graph-recognition`。任意の次数4直線束列で全線型分解、二次性、有限グラフからの全代数同定。Butlerの既知方法を用い、新規性は未確定 |
| 二成分節点曲線の全Koszul分解 | `nec-koszul-section-algebra`、`nec-finite-graph-recognition`。任意の多重次数(2,2)の束列で、評価核の成分上の分裂型から全線型分解と二次性を証明。滑らかな曲線の安定性定理を特異曲線へ移さない |
| 二正規切断と同補完曲線の全AS locus | `enr-two-normal-criterion`、`enr-dimension-recognition`、`ker-full-as-locus`。商Cの独立な全Koszul性とA/Bの次数4・双対の次数5まででAS認識。六幾何・五代数chartのgcdと五節点fiberにより、全t≠5/3を認証 |
| 全入力域の自由性と普遍完全性 | `ker-universal-flatness`。A/B/C/Eの全次数がR₀自由、q列は任意基底変更後も正則、相対14641型分解は各内部次数でR₀分裂完全。中心の基底変更可換性は別問題 |
| 任意基底変更と有限jet | `cbc-base-change`、`cbc-delayed-obstruction`、`cbc-finite-jet-detection`。M₄=R³⊕Ann(f)²、認証域V(f)/D(Ann f)、最初のjet障害ord(f)、固定行列の有効な停止 |
| t=2のEuler条件と全候補上の開近傍 | [Kleinパラメータ族](papers/sections/klein-parameter-family.tex) `kpf-euler-at-two`、`kpf-unrestricted-as-open`。Der₄=140、Inn₄=135、Z₄Euler=5をQQ認証。全非零四次中心への外導分評価は単射。一点の独立認証を一般定理へ接続 |
| 周期二の中心作用と実変形障害 | [中心変形](papers/sections/klein-centre-deformations.tex) `kpf-period-two-action-normal-form`、`kcd-center-jump`。全評価階数5/6と共同評価を決定。同補完曲線で中心3→5、QQ一次障害rank2、相対像Kを認証 |
| 全候補での中心認証の限界と節点模型 | `kcd-full-candidate-obstruction`、`kcd-nodal-recognition`。接77・中心持上げ接76、全候補の相対四中心認証はcを含まない。二枝局所模型ではM₄=R³⊕(s)²、O_rel=D(s)、C=V(t) |
| Euler条件の適用限界 | [中心持上げと導分評価](papers/sections/euler-central-recognition.tex)。q=−1の量子平面ではDer₂=5、Inn₂+Z₂Eulerは3次元。q=−1+εで二次中心の非零元は一つも持ち上がらない。標準例の手計算と厳密QQ検算 |
| 候補接空間とKlein方向の独立検算 | [Kleinパラメータ族](papers/sections/klein-parameter-family.tex) `kpf-full-tangent`。二つのrank6条件の200×256行列がrank180、軌道61、商15。Kleinの全12入力の商rank4。次元自体はnc-p3の既存結果で、接計算単独による滑らかさ・全被覆は主張しない |
| d=1,2,3の有限分類 | 既知理論の帰結。d=3は全非零sliceのrankが2以上という条件を9個のアフィンチャートの消去に帰着 |
| 楕円Sklyanin双対の有限filtration障害 | 無限位数並進の場合、無限filtrationは存在するが有限filtrationは存在しないことを本文に証明。新規性と後続文献との重複は未確認 |
| 可換・量子超曲面の全係数認証 | [Tate証明書](papers/sections/tate-k2-certificates.tex) `tate-commutative-certificate`、`tate-quantum-certificate`。既知Tate理論の明示化。全非零四変数四次式の16×16多項式行列恒等式を35係数のまま厳密検証。量子版は正規性の有限比較と既知color DG理論による |
| 非PBWなClifford族の有限認証 | [Clifford証明書](papers/sections/clifford-certificate.tex) `clifford-central-model`、`clifford-non-pbw`。基底変換後も二次PBWでない四次元族が中心上自由階数16。既存as4の具体族と照合済み。例の新規性は主張しない |
| 非PBW例の四次切断と任意次元のClifford切断 | [Clifford証明書](papers/sections/clifford-certificate.tex)・[切断の高次ホモトピー](papers/sections/finite-homotopy-certificates.tex) `clifford-computed-certificate`、`fh-general-clifford-certificate`。4D例の16×16曲率行列と8×8因子分解を厳密計算。一般の二次CI双対の指定中心多項式環内の切断にも有限構成法を証明。通常graded・周期1の範囲 |
| 中心上有限でない非PBW例の実計算 | [楕円型の算術](papers/sections/elliptic-arithmetic.tex)・[楕円三次切断](papers/sections/elliptic-cubic-certificates.tex) `ea-nontorsion`、`ea-centers`、`ecc-computed-certificate`。S(1,2,3)の並進を良い還元5,17で非捩れと認証し、三次商の8×8曲率行列と4×4因子分解を有理数上で構成。全正則性・Koszul性は既知理論による独立入力 |
| 中心模型の型の限界と楕円族の一様認証 | [楕円三次切断](papers/sections/elliptic-cubic-certificates.tex) `ecc-central-nonconstructible`、`ecc-uniform-homotopies`。固定曲線上で中心上有限な点は非可構成なtorsion集合で、中心模型の各固定型は有限点のみ。高次ホモトピーは全族を有限個のチャートで扱う。AS locus自体は全族 |
| 最小周期4の具体入力の独立認証 | [Klein具体入力](papers/sections/indexed-klein-example.tex) `ike-certified-period-four`。nc-p3既存例を、有理中心四式、F₁₀₀₉でA≤14・中心商≤13・双対≤5、F₁₂₆₁₉で点配置から再認証。各始点は中心四変数上自由階数256。一般点のAS性は不要 |
| 純粋なindexed量子交換関係の制約 | [量子交換係数](papers/sections/indexed-quantum-gauge.tex) `iqg-cubic-gauge`。三次元数が二項係数型なら対角基底変更で周期1となる。一般PBW関係への主張ではない |
| 中心を選んだ族の有効開認証 | [中心族の開認識](papers/sections/central-family-openness.tex)。有限双対のbar内部次数14までの完全性と、四中心商の次数13までの次元上界からAS性と中心自由性を認証。中心方程式のrank一定層では、中心選択を忘れた像も開 |
| 最小周期4を保つ開近傍 | [四周期族](papers/sections/period-four-family.tex) `pff-period-four-open`。被約20点の有限エタール近傍とP(Mat₄)の特異行列の排除により、二つの奇配置の射影非同値性が開となる |
| 同型類が変化する有理一変数族 | [Kleinパラメータ族](papers/sections/klein-parameter-family.tex) `kpf-open-family`。t=2を含む有効構成可能な開集合でAS正則・最小周期4。Q(t)上の四中心断面と双対を実計算し、軌道rank61・微分追加rank62から各indexed同型類の逆像が有限 |
| 既知の一般点からの境界認証と中心の飽和 | [中心格子と境界](papers/sections/curve-central-saturation.tex) `ccs-boundary-certificate`、`ccs-saturated-centres`。全次数Hilbert下界とC≤13・E≤5からAS性と中心自由性を認証。PID上の中心格子の飽和で人工的な極を除去。中心核全体のSmith基底は未計算 |
| 全入力域のFrobenius双対と低次数平坦性 | `kfl-global-dual`、`kfl-low-flatness`。QQ[t]の単元変換を伴う表示行列の対角化とFrobenius対合を検証。全TでEは146410、A≤3は標準、A₄の唯一のtorsion因子はt−t*。A≤5はT\{t*}で平坦 |
| 全パラメータのindexed・shift同型分類 | `kti-all-parameters-distinct`。全a,b∈Tで、あるrについてA(a)≅A(b)(r) iff a=b。三つのtrace比、二resultantのgcd=P²⁰、I=0の第二chartで全点を分離。C(J₂,J₃)=C(t)かつ全点で族の接方向は軌道に横断 |
| 中心上有限なlocusの完全決定 | [全中心](papers/sections/klein-full-center.tex)・[中心と増大](papers/sections/klein-center-geometry.tex) `kfc-center-finite-locus`。全五中心商の一般Hilbert列は(1,4,10,20,30,36,34,20,1,0)。三つの有理計算chartと残余点のAS認証で、中心上有限 iff t∉Σ。補集合全域で商の次数13消滅を保証。多項式増大・左右Noetherのlocusも同じ。GK次元の厳密値は `kcg-global-growth` で全域決定 |
| 中心二次関係と増大の全域分類 | [中心と増大](papers/sections/klein-center-geometry.tex) `kcg-generic-quadric`、`kcg-global-growth`。QQ(t)上の九項の二次関係はrank5。一cornerの消滅から平方零性を導き、有限例外の全根を算術認証してGKdimB(t)=4 iff t∉Σ、Σでは∞を証明。AS性は別の四中心商認証で得る |
| 五中心商のcornerと三次数認証 | `kcg-generic-corners`、`kfc-three-degree-recognition`。一般の四歩cornerは可換Artin–Gorenstein (1,30,1)。五中心商profileと実際の中心二次関係が与えられれば、四中心商の次数9,10,11の上界20,10,4でAS性を認証。t=2には独立のQQ検証もある |
| 明示曲線の全AS locusと族内分類 | [族内AS判定](papers/sections/klein-as-locus.tex) `kas-exact-as-locus`、`kas-family-classification`。AS iff δ_AS(t)=P_Σ(t)≠0を証明し、五つの一次因子を明示。全ての正のfiberに四中心四次式上の自由階数256の認証を与え、T\Σが族内のindexed同型類・任意shiftを許す同値類を重複なく表す |
| 明示曲線の最適な有限認識 | [族内AS判定](papers/sections/klein-as-locus.tex) `kas-optimal-cutoff`。双対の有限bar条件はU₇=U₈=…=T\Σで安定する。四つの非AS点がU₆に属するため、この曲線の一様内部次数cutoffの最小値は7 |
| 正しいFrobenius型を保つ非Koszul四点 | [境界の認証](papers/sections/klein-boundary-certificates.tex) `kbc-nonkoszul-boundary`。t=1/2,14/25,4/3,25/21でA≤6は標準、Eは14641型Frobeniusだが、A₇の一始点が120から126へ増加。四次元二項係数型ASへの不所属を認証 |
| 有限検査U₆を通過する具体的な障害 | [境界の認証](papers/sections/klein-boundary-certificates.tex) `kbc-first-koszul-obstruction`。四点1/2,14/25,4/3,25/21の双対はいずれもU₆\U₇で、最初のTor₆,₇が一始点で6次元。両Koszul複体の全微分・二乗零・rankをQQで計算。この曲線のcutoff7の最適性と、全四周期候補の共通cutoffが存在する場合の下限7を与える |
| 四つの非Koszul点の一次torsion | [局所障害](papers/sections/klein-local-obstruction.tex) `klo-first-order-fibers`。D=Q[t]_(t−a)上の悪い次数7成分はD¹²⁰⊕(D/(t−a))⁶。F₁₀₀₉の一次normal写像のrank6と良い還元で認証 |
| 相対bar複体の局所模型 | [局所障害](papers/sections/klein-local-obstruction.tex) `klo-bar-torsion`、`klo-concrete-bar`。自然なtorsion双対はExt¹_D(H₆,D)、t=1/2で可縮部分を除く模型はD¹²⁰[7]⊕[D→ᵘD]⁶。Fitting理想は(u⁶)であり被約性とは異なる |
| 六サイクルと最初の最小分解の補正 | [局所障害](papers/sections/klein-local-obstruction.tex) `klo-cycles-action`、`klo-initial-betti`。H₂の次数7から8への右作用24→17が全射。Tor₃,₈=(2,0,0,2)、Tor₄,₈=(0,7,7,0)を始点順に決定 |
| 自由代数cornerによる五点の全次数障害 | [障害と深さ](papers/sections/klein-obstruction-depth.tex) `kod-free-corner`。五点それぞれの二次または四次数体で明示的な矢商を作り、四歩ブロック商を四生成元自由代数に同定。指数増大・GK次元∞・中心上非有限性・任意の正次数中心商の指数増大・左右Noether性の否定 |
| rank≤2 locusの完全消去とAS判定 | `kro-rank-locus`、`kas-evaluation-criterion`。評価rank≤2点が存在するパラメータは厳密にΣ。この曲線では、全四位置の全射影点で評価rank≥3であることとAS性が同値。rank6等の明記した仮定を満たす対称テンソルについて、rankから自由cornerへの構成も証明 |
| 第五点の早いKoszul障害と局所模型 | [早期障害](papers/sections/klein-early-obstruction.tex) `kst-first-obstruction`、`kst-simple-torsion`。E∈U₃\U₄、各始点のTor₃,₄が1次元。A₄=D³⁵⊕D/(u)、相対barはD³⁵[4]⊕[D→ᵘD]。Ext¹による中心深さ障害も認証 |
| 五点の任意shift非同型性と加群埋込み | [境界の不変量](papers/sections/klein-boundary-invariants.tex) `kbi-five-distinct`、`kbi-wild-embedding`。四次相対不変量と勾配からGL₄⁴不変量を作り四つの遅い点を区別。第五点はHilbert関数で区別。各foldへのmod_fd C〈X,Y〉の完全充満忠実関手、次元ベクトル(n,2n,4n,4n)を構成 |
| 中心正則列への構造的障害 | [障害と深さ](papers/sections/klein-obstruction-depth.tex) `kod-homology-ext`、`kod-no-central-depth-two`。t=1/2でH₃(K)_8の7次元を左単純のExt¹に同定し、全正次数の中心正則列長2を排除。中心上有限でないことはこの議論から結論しない |
| 分母の二次・四次因子の全根のAS認証 | [中心格子と境界](papers/sections/curve-central-saturation.tex)・[境界の認証](papers/sections/klein-boundary-certificates.tex) `ccs-arithmetic-boundary`、`kbc-algebraic-as`。F₁₀₀₉のt=460、F₁₀₁₃のt=336から各既約因子の全複素根を認証。t=709/588も別中心でAS。最小周期はこの正認証だけから結論しない |
| AS族内での周期4から2への低下 | [周期境界](papers/sections/klein-period-boundary.tex) `kpb-minimal-period-two`。t=123/196で補完交換から周期2同型を明示し、F₉₉₄₁の20点配置で周期1を排除。AS性は中心商で独立認証。この点の軌道rank61・微分追加62も確認 |
| 仮定を外せない具体例 | [正規拡大](papers/sections/normal-extensions.tex)。外積代数6変数では二次中心元が次数1,2で単射、次数3で核14。非捩れ楕円Sklyaninは通常gradedの非零二次正規元を持たない |

分類は有限個の同型類の列挙ではなく、有限個の代数的パラメータ空間と同型の必要十分条件を意味する。indexed同型、通常graded同型、shift同値、Zhang twistを区別する。全自己同型を含むモジュライstackの同値は主張しない。

## 次の主課題

一般次元の全候補認識を主課題とする。四以下の因子の認識とそのGIT飽和を既認証部分として分離し、外側を覆う存在命題を優先する。成分認識・交叉の検査は、その全対象認識への接続を明記して進める。

1. **全因子への降下と非平坦性の障害。** 単独のFrobenius代数で最高二段の微分と正の欠損列のEuler標数を比較し、片側Noether性を外す。 [導来切断](papers/sections/vertical-nilpotence.tex) の正のホモロジーを低い増大次数でも消すことを目指す。自己Torの最高段が検出する単純対象と、正のホモロジーの単純部分対象を比較する。三重み族では平方根の存在を周期の拡大だけで示す試みを停止する。中央因子への直接降下には、重み零環でこの正規元の単射性を示す必要がある。 `wed-prime`、`wed-separated-ideals` から、任意 $m$ の三重み分解で正負の両側イデアルが零積になる配置を排除する。`wed-induced` から欠損加群の追加有限性を得る方向も調べる。両端が多重な場合への一般化では、使った一次元性を一つずつ確認する。
2. **残余の相対有限性と正証明書。** $R_d$ の外側の閉軌道と五以上の因子を持つ候補に、相対有限生成・coherenceの仮定削減や認証族への退化を適用する。有限Tor欠損幅、$A_\infty$ 演算の入力数の上界、内部次数の有限上界を区別する。個別族の再認証だけで全被覆の進展とはしない。
3. **固定した $d\ge5$ での限界。** 二項係数型候補の中で最初の非Koszul障害が無限に遅れる仕組みを探すか、排除する。採用した四次元定理の下では $d\le4$ でこの反例はない。有限個の遅い例、次元とともに増える検査次数、特定証明書の不完全性では代用しない。

既存のSklyanin双対の有限／無限filtrationの分離（`thm:elliptic-filtration-gap`）、ribbonの四次認識、四重直線のindexed分類は、全証明と再現資産を現行原稿に保持する。独立原稿はまだ作成していない。Sklyaninの結果ではPiontkovski03 Question 7.3と2005年公刊ロシア語版Question 6.3（p.59）の定義・問いを確認済みだが、後続の既出解決・優先権は未確定であり、ann対応・colon条件・S(1,2,3)の規約の確認事項も保持する。ribbonでは既知Clifford・PBW入力との関係、四重直線では既知導分分類と曲率・剛性・枝間分離の関係を記す。これらの個別分類の拡張や原稿分割を一般次元の主課題に置き換えない。

## 現行資料

- [有限認識・一様cutoff・証明書完全性](papers/sections/finite-detection.tex)、[相対Noether開性](papers/sections/strong-noetherian-openness.tex)、[ホモロジーと基底変換](papers/sections/koszul-homology-openness.tex)。
- [任意dの逐次正規認識](papers/sections/sequential-normal-recognition.tex)、[高次正規切断](papers/sections/higher-normal-extensions.tex)、[商の有限K₂証明書](papers/sections/finite-k2-certificates.tex)、[固定中心次数の相対認識](papers/sections/relative-centre-open.tex)。

以下は既存成果を理解・検証するための詳細な参照先であり、列挙順を研究の優先順位としない。

- [非零差分の中心像制限](papers/sections/ribbon-nonzero-center.tex)、[全一定差分の認識と第二切断](papers/sections/ribbon-nonzero-cut.tex)。
- [全中心方向とh切断の認識](papers/sections/ribbon-central-cut.tex)、[中心階数の排除・全graded持上げ認識](papers/sections/ribbon-frobenius-center.tex)。
- [全graded持上げ判定CLI](code/recognize_commutative_ribbon_lift.py)、[中心切断の普遍検算](code/verify_ribbon_central_cut.py)、[中心階数の普遍検算](code/verify_ribbon_frobenius_center.py)。
- [二重二次曲線の全束列・双対PBW・標準持上げ](papers/sections/ribbon-dual-presentation.tex)、[全中心・素性と零化子法の障害](papers/sections/ribbon-dual-obstruction.tex)。
- [ribbon表示と三次障害の検算](code/verify_ribbon_dual_presentation.py)、[Clifford構造と零化子の検算](code/verify_ribbon_dual_obstruction.py)。

- [一導分のindexed剛性](papers/sections/fourfold-rank-one-isomorphisms.tex)、[曲率を含む全標準形](papers/sections/fourfold-rank-one-normal-forms.tex)、[全持上げの分類表](papers/sections/fourfold-lift-classification.tex)。
- [非対称非可換型の全標準形](papers/sections/fourfold-nonsymmetric-forms.tex)、[対称型の全indexed・graded分類](papers/sections/fourfold-symmetric-classification.tex)、[可換型・全Ore表示・三次認識](papers/sections/fourfold-commutative-forms.tex)。

- [Frobenius双対の零化子と射影階数](papers/sections/fourfold-dual-frobenius.tex)、[全候補の有限認識・PBW性](papers/sections/fourfold-frobenius-pbw.tex)、[全一周期化と明示族の同型分類](papers/sections/fourfold-lift-isomorphisms.tex)。
- [双対Frobeniusの厳密検算](code/verify_fourfold_dual_frobenius.py)、[普遍PBW重なりの検算](code/verify_fourfold_frobenius_pbw.py)、[一周期化・同型式の検算](code/verify_fourfold_lift_isomorphisms.py)。
- [二変数関係の剛性と交代AS族](papers/sections/fourfold-binary-rigidity.tex)、[双対射影と全正規持上げ存在域](papers/sections/fourfold-dual-normal-obstruction.tex)。
- [二変数剛性の厳密検算](code/verify_fourfold_binary_rigidity.py)、[双対射影・正規族・零化子の検算](code/verify_fourfold_dual_normal_obstruction.py)。

- [全CIの一様切断定理](papers/sections/uniform-elliptic-certificates.tex)、[被約型の初等証明と有限次数判定](papers/sections/reduced-elliptic-certificates.tex)、[四重直線の明示表示](papers/sections/fourfold-line-certificates.tex)。
- [次数保存と非被約模型の有限検証](code/verify_balanced_curve_certificates.py)：四重直線の普遍12重なりと、次数を保存する／保存しない二つの直線＋三次曲線グラフ。
- [有限incidenceの汎用グラフ検査](code/verify_geometric_incidence.py)：既約節点・尖点・接触二conicの三模型と各対合Zhang twistについて、全二射影のスキームイデアル・次数9条件をQQで再生成する。普遍の存在量化消去の実装とは区別する。
- [研究方針](research/PLAN.md)：到達点、未解決の核心、次に着手する具体的問題、保存・hub運用。
- [主原稿](papers/as-decidability.tex)：本文と証明を備えた日本語LuaLaTeX研究草稿。
- [研究ノート](research/NOTES.md)：方法の障害、未完の計算、証明書の候補。
- [一次資料の確認箇所](research/LITERATURE.md)と[書誌](papers/references.bib)。
- [検証範囲](research/VALIDATION.md)：論理点検、有限計算、組版を区別。
- [厳密計算コード](code/verify_finite_model.py)：有理数演算によるapolar商・二次商・有限bar複体の基準例。
- [Sklyaninの恒等式検証](code/verify_sklyanin_identity.py)：整数係数多項式によるHesse行列式と消滅イデアル対応。
- [正規拡大の仮定の検算](code/verify_normal_extensions.py)：外積代数6変数の低次数注入性と高次消滅元を厳密な乗法行列で確認。
- [三次・四次商のTor検算](code/verify_hypersurface_tor.py)：Fermat超曲面の内部次数1–5の全barホモロジーを有理数上で計算。全次数のK₂認証とは区別。
- [全四次式のTate証明書](code/verify_tate_certificate.py)：35係数の普遍四次式について、全tailを表す有限行列恒等式とYoneda生成の基底を検証。完全性の根拠は本文の濾過の証明。
- [非PBW Cliffordの証明書](code/verify_clifford_certificate.py)：双対の146410とFrobenius対合、中心模型の20重なり、高次ホモトピー、曲率恒等式と8×8行列因子分解を厳密に構成・検証。

- [同補完曲線の全域認証](code/verify_klein_same_completion_locus.py)：元のテンソルから六つの幾何chart・五つの有限代数chartを再生成し、除外積のgcdと五節点fiberを検査する。`python3 code/verify_klein_same_completion_locus.py --certificate-json build/klein-same-completion-locus-certificate.json`。商の全次数性質は本文の二種類の切断代数定理に依存する。
- [二変数族の全域認証の入口](code/verify_klein_bivariate_classification.py)：滑らか域・七境界直線・九交点・四孤立障害・負の直線を元のテンソルから再生成する。直線配置とΦ,Ψの四点イデアルも検証し、全AS locus・二基本開被覆・最適cutoff7の有限入力をまとめる。全次数の根拠は本文の各認識定理にある。
- [七境界直線の全節点開認証](code/verify_klein_boundary_locus.py)：[局所化小行列式の共通実装](code/klein_boundary_locus.py)により、全グラフ・正規性・Frobenius性の実小行列式を検査し、表示のpivotに由来する余分な除外点を取り除く。
- [九交点の有限代数・幾何認証](code/verify_klein_boundary_points.py)：各点の原関係からA/Bの次数4、双対の次数5、正規性、全八グラフを再構成し、正の五点の曲線型と負の四点のグラフ破綻を記録する。
- [四孤立点の指数増大と最初のKoszul障害](code/verify_klein_isolated_obstructions.py)：数体上の明示自由corner商と、QQ上の右A-Koszul複体を内部次数7まで検証する。次数6までの完全性と次数7のH₂によりcutoff7の最適性を支える。
- [二変数の全滑らか域認証](code/verify_klein_bivariate_locus.py)：幾何・正規性・双対を元のテンソルから独立に再生成し、九直線補集合全域で認証する。全域認証を構成する成分検査として保持する。
- [負の直線と二つの節点chartの認証](code/verify_klein_bivariate_boundary.py)：負の直線全域の自由corner証明書と、二本の正の節点開域を再生成し、[明示条件](code/data/klein-bivariate-boundary.json)と照合する。正のchartの除外因子はAS障害の集合そのものではなく、全域の入口には上の統合コードを使う。
- [一つの基本開集合の直接認証](code/verify_klein_bivariate_open.py)：A/Bの次数4までの語商も直接計算する独立な検算。71因子の[明示開条件](code/data/klein-bivariate-open.json)を持つ。大きな行列JSONはbuild/へ再生成する。
- [節点境界の独立認証](code/verify_klein_nodal_boundary.py)：五節点とcを各fiberの元の関係から再構成し、八グラフ・二次鉛筆・144注入・双対をQQ検査。一chartの生成には [verify_klein_elliptic_open.py](code/verify_klein_elliptic_open.py)、一点t=2には `verify_klein_normal_pencil.py --as-at-two` も使える。
- [楕円並進の非捩れ性](code/verify_elliptic_reduction.py)：Weierstrass変換、良い還元5,17、点数と位数を厳密計算。
- [非中心有限Sklyaninの証明書](code/verify_sklyanin_cubic_certificate.py)：次数4以下の語商から13310双対、二つの高次ホモトピー、8×8曲率式と4×4因子分解を構成・検証。
- [最小周期4の独立認証](code/verify_indexed_klein_certificate.py)：四次中心、双対、有限幅の全商次元、二つの良い還元と点配置を厳密計算。入力のAS性を先取りしない。
- [一変数族の厳密認証](code/verify_klein_family.py)：Q(t)上の有限商空間・双対・四中心断面と特殊化、基点の軌道接空間・横断方向を計算。
- [全接空間の独立検算](code/verify_klein_tangent_space.py)：QQで200本のflattening接条件、軌道商15方向、Klein入力の商rank4を再生成。
- [四次導分の独立認証](code/verify_klein_euler_derivations.py)：保持するKlein入力のA≤6から、全導分・内導分・Euler中心倍の有限行列を再生成。
- [中心持上げの限界の検算](code/verify_euler_center_obstruction.py)：量子平面の導分・内導分・Euler方向と、双対数変形の二次中心障害を厳密計算。
- [境界の厳密認証](code/verify_klein_boundary.py)：非Koszul四点、最初のTor障害、二有理AS点と二不可約因子の全根の算術認証を再生成。
- [最小周期2の厳密認証](code/verify_klein_collision_period.py)：補完衝突の明示同型、良い還元での全点配置、周期1の排除と接空間を計算。

- [局所torsionの一次認証](code/verify_klein_first_order.py)：四つの特殊点で双対数環上の全関係を消去し、一次normal写像のrankと小行列式を検査。
- [明示サイクルと右作用](code/verify_klein_obstruction_cycles.py)：六つの整数サイクル、次数8への作用、反転双対性、残る三点の次数7までの両Koszul複体を有理数上で検査。
- [高次Koszulホモロジー](code/verify_klein_obstruction_growth.py)：既定では内部次数8までを厳密検査。`--maximum 10`で次数10までの有限表を再生成する。

- [自由代数cornerの認証](code/verify_klein_free_corner.py)：五点それぞれの数体上で明示商の関係rankと16次元ブロックの余次元4を検査。全次数の自由性は原稿のブロック分解による。
- [低階数評価の全消去](code/verify_klein_rank_locus.py)：全パラメータの構造恒等式と十二候補の全射影層で、80個の三次小行列式のイデアルを計算。
- [第五点の最初の障害](code/verify_klein_early_obstruction.py)：QQ上の双対・両Koszul複体・中心次元と、F₁₀₀₉上の一次normal写像。既定は次数6、`--maximum 7`で有限表の次項も検証。
- [境界の同型不変量](code/verify_klein_boundary_invariants.py)：相対不変量と全勾配の独立な二通りの計算、GL共変性、shift2、E₄双対線を検査。
- [全パラメータの同型分離](code/verify_klein_parameter_invariants.py)：多項式テンソルの相対不変量・勾配・三trace比、二つのresultantとI=0の冪基底をQQで検証。
- [全域双対と低次数平坦性](code/verify_klein_flatness.py)：入力極を除く全パラメータの双対、Frobenius性、A≤5の平坦性と唯一の低次数障害を検証。
- [全四次中心による有限性](code/verify_klein_full_center.py)：追跡した五中心の式を再検証し、三chartの全中心商と残余の正認証を計算。生成済みキャッシュを入力にしない。
- [基点の中心とcornerの構造](code/verify_klein_center_structure.py)：t=2で五中心の唯一の二次関係と、全五中心商の各cornerの対称非退化積対合をQQで再生成する。
- [一般中心二次関係とcorner](code/verify_klein_generic_center_structure.py)：QQ(t)上で二次関係、rank5行列式、四cornerの全対合、特殊化chartを再生成する。
- [有限例外の算術的被覆](code/verify_klein_locus_cover.py)：一般中心chartと全中心商chartの例外を原始既約因子へ分け、有限体点で全共役根を認証し、GK次元4の全域を確定する。
- [四中心商の厳密な上界chart](code/verify_klein_as_charts.py)：選択した真の関係行をQQ(t)上で消去し、全四始点の次数13までの上界と、その特殊化に十分な因子を再生成する。
- [異補完一変数族のAS locusと最適認識次数](code/verify_klein_as_locus.py)：四中心上界と全残余因子の算術認証を再生成し、既知の五点障害と合わせてδ_ASとcutoff7を出力する。中心の交換子も再検査する。

新規性の網羅的な確認と一般次元の認識定理は未完である。公表用原稿の位置を固定しているが、現段階の成果を完成した新規分類論文として扱わない。

中心模型の型全体は、有限生成斉次中心部分環上で有限な通常graded・指定有限周期indexed対象を覆う。ただしこの部分クラス自体が非可構成になり得るので、型を有限リストに制限できない。固定Hesse族では幾何的な既知認証と高次ホモトピーにより全族を扱えるが、一般の全indexed被覆は未解決である。

## 再現

[一つおきの位置による同型判定](papers/sections/edge-quotient.tex) の edge-minors は一般の候補で使用できる。SymPy を用いる [有理数係数の実装](code/edge_isomorphism.py) の `recover(d,w,target,fixed)` は、射影候補の二つのテンソルと最後を除く奇数位置の可逆行列を与えると全位置での延長を復元し、延長がなければ `None` を返す。入力は零始まりの文字添字の組から係数への辞書と、位置から行列への辞書。指定そのものの探索や正則性の判定は含まない。`python3 -B code/edge_isomorphism.py` で検算できる。

幅四の[局所反例](papers/sections/local-rank.tex)は `python3 -B code/verify_local_rank.py` で再現できる。六次元の両端条件を満たす全幅のテンソルには延長できない。[中心元](papers/sections/central-torsion.tex)の全次数単射性には、中心商の増大または片側Noether性と半素性を用いる判定がある。

一般次元の式の検算は `python3 -B code/verify_periodic_bounds.py`。補間と次元式、全二色語の交換回数、二つの巡回補正を厳密に検算する。適用範囲と証明先は [VALIDATION](research/VALIDATION.md) を参照。

### 二次完全交叉と一文字の変形

`python3 -B code/verify_binary_ci.py`は二次完全交叉の重みの検算と個数式の評価、`python3 -B code/verify_single_pbw.py`は一因子の全補正の行列計算（SymPy）、`python3 -B code/count_single_components.py`は全グラフの軌道数を求める。Python 3.9 以上で assert を有効にする。

### 孤立因子の積とその変形

`python3 -B code/verify_block_rigidity.py` は [孤立例の関係式](code/verify_isolated_extension.py)をSymPyで検査し、[次数一・二の階数](code/verify_block_rigidity.py)を標数109で検査する。前者だけなら `python3 -B code/verify_isolated_extension.py`。二次式への置換の階数も `verify_block_rigidity.py` で調べる。`python3 -B code/verify_residual_components.py` は七語の巡回、s≤6 のラベル数、s=2 の45成分の二重・三重交叉を検算する。内部倍率四通りの二種類の補正の検算は `verify_isolated_extension.py` に含む。孤立例の全体の出典と各計算の役割は [LITERATURE](research/LITERATURE.md) と [VALIDATION](research/VALIDATION.md) を参照。

### 任意の一定差分の二重二次曲線への全通常graded持上げの判定

[判定CLI](code/recognize_commutative_ribbon_lift.py)には、D_dの二つの独立な二次切断を、順序付き基底

`XY, XZ, XW, h=Y², YZ, YW, ZW, s=W²`

の8係数で入力する。`--difference d`で一定差分を指定し、既定値0では可換商を扱う。互換性のためCLIのファイル名を保持する。係数と差分は整数・分数・有限小数を厳密な有理数として読み、複素数体上の二項係数型AS性を判定する。記号式と任意indexed入力は受け付けない。判定に次数5は使わない。

```sh
# 非零差分の混合正例：AS
python3 code/recognize_commutative_ribbon_lift.py --difference 1 \
  --cut 0,0,0,-1,0,0,0,1 --cut 0,1,0,1/2,0,1,0,0

# 退化値 κ=1/4：nonAS、次数0〜4は [1,4,6,4,4]
python3 code/recognize_commutative_ribbon_lift.py --difference 1 \
  --cut 0,0,0,-1/4,0,0,0,1 --cut 0,1,0,1/2,0,1,0,0

# 以下は既定値d=0。h と s：AS、双対の次数0〜4は [1,4,6,4,1]
python3 code/recognize_commutative_ribbon_lift.py \
  --cut 0,0,0,1,0,0,0,0 --cut 0,0,0,0,0,0,0,1

# h と s+XW+YZ：nonAS、双対の次数0〜4は [1,4,6,3,0]
python3 code/recognize_commutative_ribbon_lift.py \
  --cut 0,0,0,1,0,0,0,0 --cut 0,0,1,0,1,0,0,1

# s-h と XZ+h：次元は14641だが対合が退化しnonAS
python3 code/recognize_commutative_ribbon_lift.py \
  --cut 0,0,0,-1,0,0,0,1 --cut 0,1,0,1,0,0,0,0
```

最後の例は`rfc-degenerate-pairing-example`で、E₁×E₃・E₂×E₂・E₃×E₁のrankが3・4・3となる。次元列だけでは判定できないことを実際の入力で区別する。

d=0の(h,s)例の最高次数対合の行列式は出力基底で`[1,1,-1,1,1]`となる。`h,s+XY`も正の例で、第二切断を`--cut 1,0,0,0,0,0,0,1`とすればよい。JSONには次元、二次関係挿入行列の階数、商基底、対合行列式と失敗理由を返す。`--certificate-json build/ribbon-lift-result.json`で同じ結果を保存できる。先頭係数が負の場合は`--cut=-1,...`とする。入力エラーは数学的な`nonAS`判定と区別される。

有限恒等式の再現は次を使う。全候補を尽くす根拠は本文の中心階数・正規切断の証明であり、これらは形式証明ではない。

```sh
python3 code/verify_ribbon_nonzero_center.py --certificate-json build/ribbon-nonzero-center-certificate.json
python3 code/verify_ribbon_nonzero_cut.py --certificate-json build/ribbon-nonzero-cut-certificate.json
python3 code/verify_ribbon_central_cut.py --certificate-json build/ribbon-central-cut-certificate.json
python3 code/verify_ribbon_frobenius_center.py --certificate-json build/ribbon-frobenius-center-certificate.json
```

四重直線商の全候補の有限認識と一周期化・同型分類を支える普遍係数の検算は次で再生成する。零化子商の全候補への議論、任意次数のDiamond Lemma、任意indexed同型の尽くし上げは本文に証明する。

```sh
python3 code/verify_fourfold_dual_frobenius.py
python3 code/verify_fourfold_frobenius_pbw.py
python3 code/verify_fourfold_lift_isomorphisms.py
python3 code/verify_fourfold_nonsymmetric_forms.py
python3 code/verify_fourfold_symmetric_classification.py
python3 code/verify_fourfold_commutative_forms.py
python3 code/verify_fourfold_rank_one_isomorphisms.py
python3 code/verify_fourfold_rank_one_normal_forms.py
```

有理係数の一導分入力では、[分類CLI](code/classify_fourfold_one_derivation.py)が実装済みである。7係数a b c d r s tを整数・分数で入力すると、複素数体上のindexed同型類を表すJSONを返す。例えば `python3 code/classify_fourfold_one_derivation.py 1 1 0 0 0 2 1` は型V・β²=4を出力する。平方根・浮動小数計算は使わない。出力の一致はこの入力族内の同型と同値であり、任意の関係空間からの認識・標準化全体の実装ではない。

新しい幾何的入力と正確なグラフ条件の検算は次で実行する。三曲線型それぞれについて通常積と対合Zhang twistを検査し、同じ台を持つ厚化をスキームとして区別する対照例も含む。任意束列の全Koszul性の根拠は本文の証明である。

```sh
python3 code/verify_balanced_curve_certificates.py \
  --certificate-json build/balanced-curve-certificate.json
python3 code/verify_geometric_incidence.py \
  --certificate-json build/geometric-incidence-certificate.json
```

```sh
python3 -m pip install -r requirements.txt
make verify
latexmk
```

**二変数族の現行の全認証**は次の一つの入口から実行する。既存の計算結果を入力せず、滑らか域・七直線・九交点・四孤立障害の次数7まで・負の直線と直線配置を再生成する。226.439秒の通し実行がPASSした。

```sh
python3 code/verify_klein_bivariate_classification.py \
  --certificate-json build/klein-bivariate-classification-certificate.json
```

境界成分だけを再検査する場合は次を使う。七直線の検査には `--line 'u=7/5'` などで一本を指定することもできる。

```sh
python3 code/verify_klein_boundary_locus.py \
  --certificate-json build/klein-boundary-locus-certificate.json
python3 code/verify_klein_boundary_points.py \
  --certificate-json build/klein-boundary-points-certificate.json
python3 code/verify_klein_isolated_obstructions.py \
  --certificate-json build/klein-isolated-obstructions-certificate.json
```

`verify_klein_bivariate_locus.py`、`verify_klein_bivariate_boundary.py`、`verify_klein_bivariate_open.py` は、それぞれ滑らか域、負の直線と節点chart、A/B低次数の直接計算を担う成分検査として保持する。これら単独の除外因子の集合を全AS locusとは扱わない。有限行列の検証から全次数へ進む際には、本文の切断代数定理・正規元認識・自由cornerの証明を用いる。

Clifford例の全係数表は `python3 code/verify_clifford_certificate.py --certificate-json build/clifford-certificate.json`、Sklyanin例は `python3 code/verify_sklyanin_cubic_certificate.py --certificate-json build/sklyanin-cubic-certificate.json` で再生成できる。最小周期4の全中心係数と検査結果は `python3 code/verify_indexed_klein_certificate.py --certificate-json build/indexed-klein-certificate.json` で再生成できる。

一変数族の四中心の有理函数係数は `python3 code/verify_klein_family.py --certificate-json build/klein-family-certificate.json` で再生成できる。全入力域のAS判定は、本文の四中心商認証と有限例外の算術認証による。有限低次数の計算だけで全Koszul性を推論しない。

異補完一変数族A(t)のAS locusの全認証を一般chartの再生成から実行するには、次を使う。

```sh
python3 code/verify_klein_as_locus.py \
  --certificate-json build/klein-as-locus-certificate.json
```

二段階で実行する場合は次の通りであり、`make verify`もこの順序を使う。

```sh
python3 code/verify_klein_as_charts.py \
  --certificate-json build/klein-as-chart-certificate.json
python3 code/verify_klein_as_locus.py \
  --chart-certificate build/klein-as-chart-certificate.json \
  --certificate-json build/klein-as-locus-certificate.json
```

後段だけの実行はchartを読み込み、そのdigestを記録するもので、一般chartの再計算とは区別する。現行の再生成ではchartの141因子を五つの障害点・二つの入力極・134個の正の因子に分け、正の因子全てを128個の有限体剰余点で認証した。未認証の因子はない。全域双対・五点の否定認証・最適cutoffの依存計算も含む確認範囲は[VALIDATION](research/VALIDATION.md)に記す。

境界の全rank・有限体の中心係数は `python3 code/verify_klein_boundary.py --certificate-json build/klein-boundary-certificate.json`、周期2の証明書は `python3 code/verify_klein_collision_period.py --certificate-json build/klein-collision-period-certificate.json` で再生成できる。通常の全検査は `make verify`。各有限計算と本文の証明監査を区別し、実際の確認範囲はVALIDATIONに記す。一次torsion・サイクル・高次ホモロジーの各コードも `--certificate-json` で全rankと係数を再生成できる。

中心幾何と増大の被覆は `python3 code/verify_klein_locus_cover.py --certificate-json build/klein-locus-cover-certificate.json` で一般計算から再生成できる。二段階では `verify_klein_generic_center_structure.py --certificate-json build/klein-generic-center-structure-certificate.json` の実行後に、前者へ `--generic-certificate build/klein-generic-center-structure-certificate.json` を渡す。後者だけの実行は一般計算の再検証とは記録しない。

従来の八本の計算はPython 3標準ライブラリだけを使う。最小周期4の認証にはSymPy 1.14.0・NumPy 2.3.5、全パラメータの計算にはpython-flint 0.9.0も用いる（`requirements.txt`）。浮動小数点によるrank判定は使わない。組版にはLuaTeX-jaを含むTeX Live/MacTeX、latexmk、BibTeXが必要。PDFとSyncTeXは`build/`に出力し、Gitで追跡しない。VS Codeでrepo全体を開くとLaTeX Workshopの既定レシピを利用できる。詳細は[papers/README.md](papers/README.md)。GitHub Actionsは使わない。

全体の位置付けは[research-hub](https://github.com/uedakazushi/research-hub)を参照する。既存研究の構造定理を有限証明書として利用する際は、必要な全被覆・全許容点での十分性・同型の範囲を個別に確認する。本稿の一般原理はそれらの全分類を前提とせず、既存成果との重複と一般化の範囲を明記する。
