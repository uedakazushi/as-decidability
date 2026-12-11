# 検証範囲

2026-12-11 / v0.31

## 数学的点検

一導分の新節 `fourfold-rank-one-isomorphisms.tex`、`fourfold-rank-one-normal-forms.tex` と全分類節 `fourfold-lift-classification.tex` は、本文の証明をrootと別担当が分担して独立点検した。前者は非零共通固有値二平面の排除、隣接可換三空間の比例、別Ore基底の中央曲率例外、位置依存性のEuler補正への帰着、平方値域への復帰不能を確認した。D′=0の多項式標的、曲率の全境界も含む。後者はr=2三型のtorus不変量、r=1四型の三角安定化群と全曲率軌道、ρ≥2でのH・Uの内在的回復、ρ=1四点の中心を用いた分離を確認した。全分類は正規対作用比の射影共役不変性、H(κ)のunipotent rank2と微分Ore型のrank≤1の相違、量子・対称型の半単純比による分離を確認し、六行の母数集合と全ての重複除去を独立に点検した。一般AS4の分類、moduli stack、形式証明、人間の査読を完了したという意味ではない。

`fourfold-nonsymmetric-forms.tex`、`fourfold-symmetric-classification.tex`、`fourfold-commutative-forms.tex` の新しい三節は、rootと執筆から独立したAIが証明を読解した。非可換・非対称枝では、量子平面の正次数導分と指定されたJordan導分の内的表示、二次中心の消滅、δ=0、六母数chart、点集合による部分空間の回復、全indexed同型の係数比較を確認した。Jordan平面の全一次導分が内的という主張ではない。

対称枝では、全三係数でのPBW・双対Frobenius性、交代表示Cと一周期模型Bの同型、一次正規対nV=Vmによる境界を含むUの回復、全indexed写像の対角・反対角条件を点検した。Cの同型類集合A¹⊔四点と、選んだBの通常graded同型類集合A¹⊔六点を区別し、従来の二係数族が取り逃す二境界を明示した。可換枝では導分交換子の五小行列式、階数0/1/2への整理、全係数の逐次Ore表示、階数0の三類、階数2の三直線配置とλ=±κによる全indexed分類を確認した。階数1は後続の剛性・曲率標準形の二節で全indexed同型を決定し、正規対の作用比による枝間分離と合わせて全持上げの同型表を完成した。Jordan模型と中心平方曲率の実際の重複を一導分表へ統合した。

`fcf-all-iterated-ore` の全表示の尽くし上げと、Zhang–Zhangのdouble extensionの定義およびTheorem 0.1(a)(b)を一次本文と照合した。`fcf-cubic-as-recognition` は、純関係の非退化性で純平方を排除して三次剛性・PBWを先に得て、各模型の独立AS証明へ戻るので循環しない。固定周期での局所閉性は、純関係線の開集合上で64×48挿入行列のrankが44以上であることと全45次minorの消滅による。nc-p3の固定版1681f359の同じ三次認識と非対称枝の定理を読み、先行して保存された並行結果と本稿の独立Ore証明を区別した。これらは形式証明・人間の査読・新規性の最終確認ではない。

`fourfold-dual-frobenius.tex` の全候補の階数定理をrootと執筆担当とは独立のAIが全文読解した。η=WZの零の両方向伝播、η=0の場合の中間対合による次元矛盾、ηの零化子の両側性を二段シフト同型なしで示す論理、商Fの行(1,r,1)と左右完全対合、r=1で二次性から無限の一矢商が生じる矛盾を点検した。r=2の場合の混合対合の符号と非退化性から二次切断の射影rank2を導き、純二変数関係の係数行列の非退化性まで確認した。切断の正規性、表示の周期性、AS代数一般の整域性は用いない。

`fourfold-frobenius-pbw.tex` では、E₃=4からA₃=20を得る次元式、既存の非周期三次剛性への接続、長さ・w,z文字数・辞書式順序の停止性、四つの三次重なりと既約語20個の一次独立性をrootと独立AIが点検した。Diamond Lemmaによる全次数PBW性、左右Koszul性、Frobenius双対からAS性を得る順序を確認した。Bergman78 Theorem 1.2・§9.4とLPWZ08 Corollary D・§9.3を原典と照合し、多項式増大は別にHilbert級数から得る。非退化な二生成元平面Dとgr A=D[w,z]から、合成可能な非零経路の積の非消滅も結論する。正規性不要の全持上げ存在域はδ一定であり、固定周期の六関係候補では双対幅0,…,5と最高次数対合がAS性の必要十分条件となる。幅5の最適性や一般四次元候補への適用は主張しない。

`fourfold-lift-isomorphisms.tex` はrootと独立AIが読解した。対称二生成元関係での混合導分の内的表示、w,zの平行移動と曲率の符号、位置別のuの符号による通常graded表示を確認した。これにより全AS持上げの最小正indexed周期は1となる。明示族A(d,η)の分類では、左点集合の三場合からUを内在的に回復する論理、混合関係から位置別写像を共通ブロックへそろえる操作、shear消滅、対角・反対角の必要十分式を点検した。非零母数の[d²:η²]と原点により同型類集合P¹(ℂ)⊔{*}を得る。これは明示族だけの全indexed・通常graded模型の同型分類であり、全持上げの同型分類やmoduli scheme・stackの記述ではない。商写像を恒等で固定する場合、核だけを保つ場合、商を忘れる場合も区別する。これらの証明読解と下記の厳密計算は、形式証明・人間の査読・新規性の確認とは別である。

`sequential-normal-recognition.tex` の一般次元認識についてrootが新規部分を全文読解した。三次商次元による全prefixの幅1単射性、三次交わりの係数抽出による双対正規化、有限周期foldの全Hilbert級数、零化子の最小非零次数の正値性、半単純次数零での二行Tor列、全中間商のKoszul性と正則性の回収を点検した。Goetz v3 §3の一次本文と照合し、Prop.3.5の弱い仮定とProp.3.6の既知Koszul仮定を区別した。最終商の二段シフト同型は最後の元自身のイデアル保存から直接証明し、ambient pencilの保存を必要とする従来の説明を精密化した。原稿の全次元定理は全二項係数型Frobenius双対を仮定する。次数四以下の双対だけからの旧命題は全正則性・深さの弱形式として保持した。

既存の四次元の別証明では、混合核の三角形状、A₄の上下界、正規化自己同型を得る順序、二段のTor上界、捩りを含むRees同型を点検済み。Jordan例と既知Heisenberg反例も保持する。後者では双対側の零化子Hilbert級数5t²+4t³+t⁴を求め、一般の無条件持上げが新定理に含まれない理由を明示した。

`fourfold-dual-normal-obstruction.tex` の正規切断による別証明はrootと執筆担当とは独立のAIが読解した。双対正規列の逆順、二変数量子平面への射影、符号変換による可換平面とのindexed同型、重根を含む一切断商の左右socle消滅、零の両方向の伝播、二次汎函数の制限による階数公式を点検した。正規化が射影核を保存するという追加仮定は用いない。三次剛性と合わせて、非横断・非周期も含む全逐次正規正則AS持上げの存在域δ一定を得る。`fdno-linear-zero-divisor-obstruction` はAS性を仮定せず、A₃=20とE₅=0を満たす非定常δの候補に純テンソル関係、従って非零一次矢の零積が必要となる低次数障害として保持する。有限Frobenius条件を加えた全残余層の排除は、上記 `fdf-frobenius-binary-rank` と `ffp-finite-frobenius-as` で完了した。

`fourfold-binary-rigidity.tex` はrootと独立のAIが、純二変数関係が一本の全層の証明を読解した。重み別三次元数19/20、純平方をE₅=0で除く論理、混合導分と曲率の添字、q=0を含む量子型・Jordan型、可換型で等差変動を消す係数恒等式、反可換型で交代成分だけが残る計算を点検した。周期平均を使わず任意の両側列に適用する。交代AS族についてはPBW基底、双対146410と全対合、二切断の正規性、第一商の基底と左右正則性を点検した。表示の非定常性だけから最小indexed周期や同型類の分離を推論せず、その実際の一周期化と分類は上記 `fourfold-lift-isomorphisms.tex` の別証明による。既存の横断chartの証明、非被約graph、Picard作用、商の周期同型、対角Ore構成も有効な特殊場合として保持する。

`unbalanced-graph-obstructions.tex` はrootに加え、執筆担当とは独立のAIがq=1での曲線・graph・pure cycleの証明を点検した。三成分の正規化と巡回方向、全chart、κ/u/vの二つのテンソル交叉への所属、cycle恒等式、λ(z)=1とλd₄=0を確認した。rootは普遍u/v/w版の関係式・対角変換・非境界証明と、非被約CM曲線の成分重複度表も読解した。q=1のH₃,₅の一次元性は有限QQ検算であり、他パラメータでは本文が非零性を証明する。H₃,₅をTor₃,₅と同一視せず、八関係商と切断環の全次数同型も結論しない。これらは形式証明や人間による査読ではなく、具体結果の新規性は未確認である。

`uniform-elliptic-certificates.tex` の証明をrootと独立したAIが全文読解した。HRLST09の原論文Propositions 1.3, 1.13とTheorem 1.20を確認し、標数零・Gorenstein・種数1・自明双対化束の範囲に非被約曲線が含まれることを照合した。H⁰(O)=H¹(O)=kを明示し、構造層のSimpson半安定性、generic lengthによるtensorのEuler標数変化、同成分次数で全傾きが+1となること、WIT₀から評価全射とH¹消滅を同時に得る論理を点検した。全評価核の(rank,χ)=(2n+1,−4n)の帰納、正tailの消滅、最小成分と上位成分を分ける全syzygy構成、二次性、反対代数も確認した。既知定理からの系であり、新規性の確定・形式証明とは区別する。

`reduced-elliptic-certificates.tex` では導手次数と種数分解による被約型の分類、非負多重次数の線束の消滅・生成、次数2への評価核filtrationを読解した。nc-p3の固定出典にある二束交互の証明を任意列へ拡張したものである。次数保存判定では、非被約CIの被約台がdegree≤3で各成分の導手次数≤2であること、重み付き総次数零から正負の成分が生じること、平方の支持切断と負成分での消滅を点検した。総次数と成分次数を同一視しない。

`fourfold-line-certificates.tex` と有限検証コードの規約をrootと独立したAIが照合した。Picard群Z⊕Ga、Cech変換の符号、標準語から実切断への全次数の三角基底、停止する重み還元とfiltered barによる左右Koszul性を確認した。差分の周期性に和零を課さない点、任意非定常列を単一Ore拡張と扱わない点も確認した。

`geometric-incidence.tex` の有限incidenceは、任意の二次完全交叉と成分次数保存へ拡張した。次数保存から四周期monodromyも含む全整数の束輸送が共通数値類を保つこと、一様定理で商を独立にKoszul認証してから二正規元認識へ戻る非循環性を点検した。正規性の次数3所属、fold上の対合、群次数と逆コサイクルによる関係変換、証明書を忘れる有効可構成像という構成を維持する。全AS候補の被覆、証明書像の開性、一般消去算法の全実装は結論していない。

`gic-exact-graph` ではグラフの包含と零点対応全体の一致を区別し、両方向の飽和イデアル一致と全射影点でのrank≥3から、局所環上のSchur消去でスキーム同型を得ることを確認した。三次式で生成されるイデアルの射影零点が空であることと次数9部分が全体であることの同値には、四つの三次式の正則列とsocle次数8を使う。この9を非可換Koszul複体のcutoffとは扱わない。整性の判定では、完全交叉のCohen--Macaulay性によりembedded成分を排除し、基本サイクルの次数4から直線または平面conicの存在を得る。射影incidenceの固有性と有限Gröbner分割も点検した。

`integral-elliptic-certificates.tex` と長さ2交叉へ拡張した `nodal-elliptic-certificates.tex` をrootと独立したAIが読解した。整な(2,2)曲線からWeierstrass曲線への還元、BK06 Proposition 4.13とCorollary 4.5の対象・仮定、評価coneの負rankと振幅から核の局所自由性・安定性を得る順序、任意の次数4束列の再帰と正のtailのH¹消滅を確認した。二conic型では交叉部分スキームが非被約でも、Cartier長2の制限列、閉点fiberでの生成、Nakayama、成分上の分裂型が使える。節点とtacnodeの局所環、二平面証明書も点検した。BK06の分類を新規成果とはせず、任意束列版の新規性、人間の独立確認、形式証明は未確定・未実施である。

`klein-bivariate-recognition.tex` の全AS locus・最適cutoff・二基本開集合表示の証明をrootと三つの独立したAIが点検した。滑らかな開域、七本の節点開域、残余九交点が候補領域を尽くし、九点が五つのAS点と四つの指数増大点に分かれることを確認した。四点が (Φ,Ψ) の被約零点スキームに等しいこと、余次元2の非空な補集合から単一の基本開集合にならないことを点検した。軌道を除いた二方向の独立性、飽和元、交比も保持し、全同型分離・新規性を結論しない。

滑らかな開域では多変数のgcdを被覆判定の代用にせず、実小行列式の局所化イデアルを使う。七本の境界では各一変数環で、実minorのgcdから既知の単元因子だけを除き、残余の既約因子における正確な剰余体計算で追加minorを選ぶ。全関係の恒等式と階数上下界から特殊化を正当化し、先に平坦性を仮定しない。K₄の生成には一定階数と単元成分を持つ核ベクトルを用い、K₅=0のrank矛盾は各fiberで述べる。

`degenerate-elliptic-certificates.tex` はrootと独立したAIが読解した。四直線の輪では節点値基底、添字に依存する非零係数を持つ書換えの重なり、標準語数4n、有限な内部次数でのbar filtrationを点検した。一頂点型ではconductorが各枝の二次以上であること、定数項一致と一次係数和の条件、任意の束の比較単元とλの加法性、消滅次数による生成、別のz個数filtrationによる次元の挟み撃ちを確認した。可換随伴次数のKoszul性は二重の有限filtrationと線型分解で示す。ribbonでは非分裂も許し、局所自由な評価核の制限、O⊕O(−1)^(2n)の再帰、正のtailのH¹消滅、全syzygy列の添字を確認した。有限graphの認識には一頂点型でも実際の三次・四次rankを要求する。これらの任意束列版の新規性、人間による独立確認、形式証明器での検証は未確定・未実施である。

四孤立負点では14641 Frobenius性・二正規族・Aの内部次数6までの標準次元がすべて保たれる。偶位置の二点には既存の奇位置用free-corner補題を流用せず、同じyを位置0と2で使い全四関係を消す射影を作る。矢次元(1,2,1,2)の自由巡回quiver商から全cornerの指数増大が従う。奇位置の二点は既存補題の仮定を直接確認する。最適cutoff 7はΩ=D(H)上の右A-Koszul複体の内部次数に関する主張であり、双対bar複体や左右双方を今回独立計算したという意味ではない。

`enr-automatic-low-injections` はrootと三つの独立したAIが読解した。三つの関係部分空間の包含排除の不等式の向き、K₃/K₄からの交差次元、混合核(q₁,−q₀)の両成分の非零性、A₄の上下界35、核が混合直線に等しいことからの各元の単射性、indexedの端点、σによる左右の比較を確認した。q₀q₁≠0、Koszul性、分配律を途中で追加仮定していない。`esc-quartic-only-graph` も同じ範囲で独立読解し、階数2以下で全最大minorの微分が零になること、非特異な鉛筆成分による矛盾、可逆な三次minor上の消去によるスキームとしての同型を確認した。特異曲線にも適用できるが、鉛筆の条件を省かない。

境界の `biv-negative-line` は、全入力域で有効な六関係frame、実際のWのrank6小行列式、偶位置交換、位置1の定数rank2評価行列、自由corner補題の向きをrootと複数のAIで点検した。u=28/25の指数増大は全t≠5/3の結論である。一般点でA₃=22であることと表示行列の階数の特殊化から、この直線上の全fiberでA₃≥22、E₃≥6が従い、Frobenius候補locusは正確にΩとなる。負の直線の良い節点商からambientのAS性を推論せず、一般点でのA₃=22と一元商の次元16により正規性そのものの失敗を明記した。

`biv-relative-projectivity` は二つのAS chart R=Q[u,t,(HΦ)⁻¹] と Q[u,t,(HΨ)⁻¹] の双方で成立する。Jacobson性と被約性、一定閉fiber階数からの有限射影性、A₂の直和因子による二次双対の基底変更、分数体上の正規化恒等式をA₂・A₃のtorsion-free性で降下する段階、各内部次数のNakayamaと分裂をrootと独立AIが確認した。自由性、非体上のAS性、代数加群上の分裂、中心の基底変更可換性は主張しない。

`elliptic-section-certificates.tex` をrootと二つの独立したAIが全文読解した。Butler Theorem 1.2の一次本文の安定性仮定、全評価核の階数・次数・傾き、最低成分の恒等写像と正のtailのH¹消滅、実際の全syzygyの短完全列、K²からの二次性、反対代数の添字、グラフ上の関係消滅と関係次元8による全代数同定を点検した。M_nそのもののH¹消滅は用いていない。コサイクル捩りのbar鎖写像も係数と向きを確認した。固定直線束の場合の方法はButler §6の既知結果であり、任意束列版の新規性は未確定である。

`elliptic-normal-recognition.tex` をrootと二つの独立したAIが全文読解した。Koszul商Cから第二元の正則性、二行の変環スペクトル系列でTor_n(B)の内部次数n,n+1、t₃(B)≤4と第一元のcutoff2、頂点+2を保持したHilbert式、中心平方二列の消去、深さ二と14641双対による全Koszul完全性を確認した。途中商のKoszul性、Noether性、整域性、既知AS特殊点を仮定しない。

`nodal-elliptic-certificates.tex` はrootと二つの独立したAIが全文読解した。二成分への制限完全列、節点のfiberでの大域生成、評価核の局所自由性、成分上のO⊕O(−1)^(2n)という分裂型、正のtailに対するH¹消滅、実際の全syzygy列、二次性と左右Koszul性、対角鉛筆の唯一の従属列対から二conic・二節点を得る論証を確認した。特異曲線へButlerの安定性を移していない。有限graphのスキーム上の同定と、捩り前後の代数を区別する点も点検した。全任意束列版の新規性は未確定である。

`ker-universal-flatness` はrootと複数のAIが独立読解した。PID上の定fiber次元からの自由性、A₂自由性から関係直和因子を得て二次双対の基底変更を正当化する順序、Frobenius対合の単元性、各正規乗法列の係数環上の分裂、各内部次数の有界Koszul複体へのNakayamaと右端からの分裂を点検した。任意可換R₀代数への基底変更に完全性が保たれる結論であり、非体上のAS性、代数加群としての分裂、相対中心の基底変更可換性は主張しない。

`klein-elliptic-recognition.tex` の全域被覆と五節点の証明をrootと別担当が独立読解した。元の関係全列の展開、全関係行の商射影消滅、実際の小行列式、二次完全交叉のI₄次元19による特殊化を点検した。六幾何chartと五代数chartのgcdによる被覆方向、両者が同じ元の代数と商を認証すること、五節点と唯一の入力極の完全な場合分けを確認した。`enr-dimension-recognition` は正規イデアルの像と全始点のA/B/C次元から左右低単射を導き、Cの全Hilbert式を独立な幾何証明書から得るため循環しない。

`central-finiteness-obstruction.tex` を複数のAIとrootが独立に全文読解した。中心正則商への変化環Extのshift、socleの頂点置換、P線型Frobenius対合のgraded Nakayama、分数体上の半単純性を確認した。有限h進段で特殊中心の分母が左右正則・Oreとなること、局所化の平坦な逆極限、中央blockの持上げ、形式中心の還元体、モニック関係の付値正規化と標数零の導分消滅を点検した。素性・一般fiberのNoether性・中心有限性の完備化による保存は使っていない。結論は一般fiberの中心上非有限性であり、一般の非PI性ではない。超越的fiberへの帰結では中心の体拡大可換性と加群有限性の忠実平坦降下を使い、固定次数型の有限集合そのものは未出力である。

`central-base-change.tex` はSmith基底の任意基底変更、自然なTor完全列、Ann(f)の値と剰余加群の区別、相対認証域D(Ann f)を点検した。位相的Int V(f)との一致には被約性が必要で、双対数の反例を明記した。任意基礎の全fiber AS性は局所Dへの写像の場合だけに主張し、有限型開近傍の全閉fiberへ拡大していない。ord(f)での最初のjet障害、Artin–Reesと正確な核を用いる停止判定を独立読解した。

`klein-normal-pencil.tex` の正規性の向き・始終点、σ²=1とσ(qᵣ)=qᵣからの三中心積、特殊化でKを張ること、中心正則な平方対から元の正規対を得る消去、各次数での局所単元分裂を点検した。全次数の局所正則性は数学的証明であり、低次数の数値一致を根拠にしていない。Klein捩り後の全四位置の両射影で、三次minorが全三次単項式を張ることと四次minor空間の一致から、曲線・同型グラフをスキームとして得る。商全体の幾何的同定と独立Koszul証明書は、次に記す評価核と二正規元認識により完成した。

`ecr-alternating-kernel`、`ecr-simultaneous-obstruction`、`ecr-simultaneous-lifting` は複数のAIとrootが独立に読解した。各小拡大の障害の代表独立性、内導分補正による必要十分性、同時liftと全中心の場合の任意基底変更、一次中心関係と高次での関係変形を確認した。交代核の非零性と実障害の存在を区別し、一次jetだけからJacobiを結論していない。

`klein-centre-deformations.tex` 全体を複数のAIとrootが独立読解した。Uのrank2と中心作用表から全gの評価rank5/6・共同評価を導く論理、中心生成環の次元から高次の追加関係を排除する論理、中心正規化上自由性からK内の正則対を得る論理を確認した。同補完曲線の一般AS性は各有限bar開のgenerization、全次数DVR自由性は既存補題による。固定した一つのAS開近傍を仮定していない。一次障害rank2とgeneric rank137からSmith因子h,hを得ること、全接障害像rank1と一方向の障害rank2の違いも点検した。

同節のPoisson構造は実際のDVR平坦形式族から構成し、Kの実中心リフトによる全中心に対するCasimir性を確認した。節点Rのfiber productと有限自由な道空間の等化子からM₄=R³⊕(s)²、剰余加群5次元と値像3次元の区別、認証域D(s)/V(t)を確認した。これは具体局所模型の構造計算であり、全候補の多変数Gröbner実装やAS locusの非開性の証明ではない。新規性の確定・形式証明・人間による独立確認は未実施である。

`rco-liftable-centres`、`rco-effective-maximal-open`、`rco-fibre-constructible` の証明を、複数のAIとrootが独立に全文読解した。相対交換子核の特殊化像と局所・形式中心の同値、非負ホモロジー次数に集中する斉次P自由複体の完全fiberがD(∏Ann∩R)となること、H₀のR平坦性による任意基底変更後の完全性、正の重みによる各次数の有限自由性を確認した。さらに有限格子補間による係数イデアルの等式、有限個の道基底による全認証点の網羅、Schur complementがスキーム上零となる階数chartと任意基底変更可換性を点検した。非被約方向を切る層化・元のX上の中心延長・fiberwise点集合を区別する。この一般算法全体の実装・普遍候補上の実行は未実施である。

`kpf-euler-at-two` の有理数コードは複数のAIとrootが読解し、矢の始終点、Leibniz条件の左右乗法、内導分の符号・頂点、中心Euler倍の全関係検査を点検した。rank5の唯一の中心二次関係から全非零gの評価単射性を導く論理と、既認証の一点＋一般定理から全候補上のAS開近傍を得る依存も確認した。具体的な局所成分・全中心の構造はこの証明の入力ではない。

`ecr-evaluation-lifting` と `ecr-effective-as-neighbourhood` には、正次数外導分の評価単射性から、任意次元・固定有限周期のAS開近傍を有効に構成する証明を記載した。中心持上げの各段でD(g)=0となる点、有限交換子核と完成の平坦基底変換、形式係数の剰余による選択中心の代数化、非被約基礎上の有限評価行列からのP自由性、有限生成Pホモロジーの消去と全fiberへの完全性の基底変更を、独立したAI読解とrootの全文読解で点検した。全中心核の定階数やArtin近似を入力にしない。Euler持上げ自体はnc-p3の既存補題であり、新規性は未確定。一般の開近傍を出力するGröbner算法全体を実装・実行したものではない。

nc-p3の固定commit `9cf1a65a747d259e2f2dcf86189775659a1ed654` では、Euler持上げと全中心構造の節の本文、接空間・局所成分の主定理と入力を読んだ。同じt=2の接次元・中心持上げが既にあることを確認したが、その全成分定理の全証明依存・全計算を今回独立に再監査したとはしない。t=2とEuler条件を計算したrank16の点を区別する。

主原稿には、有限テンソル模型、二次性の幅d+1検査、可構成性と有限cutoffの同値、可算可構成証明書の被覆からの有限認識、条件付き軌道分類、有限ホモロジー生成によるcutoffの証明を記載した。

基礎部分はAIによる独立の読み合わせで、Frobenius周期性、右加群のExt添字、未標識indexed同型とテンソル軌道、複素閉点から全スキーム点への移行、証明書探索の停止、有限ホモロジー生成の基底変換の論理を点検した。これは形式証明器による検証や人間による独立確認ではない。外部定理の適用箇所は[LITERATURE.md](LITERATURE.md)。新規性は未確定。

有限filtration・記号式による無限filtrationの十分性と有効可構成性、楕円型の有限filtration障害と無限族のcolon閉性、Sklyaninへの橋、CRV型完全交叉の障害も本文に証明し、AIによる独立の読み合わせで点検した。WWYの有限位数仮定の範囲は引用する定義・補題に限定して確認した。

既存研究との比較では、as4の有限係数像からの可構成性とKoszul開性・cutoffの証明、nc-p3の構成可能被覆とbar小行列式証明書、nc-quadric-surfaceの有限ambient認識と20式以内の開条件の本文を読んだ。as4の全分類依存、quadricの体上分類・相対復元の全依存、各repoの全計算を再監査したものではない。これらの正確な仮定・固定出典・確認範囲はLITERATUREに記す。

通常gradedと有限周期indexedの正規拡大について、一般次数mのcutoff、二次Koszul商からの二行スペクトル系列、Frobenius双対による任意dのAS認識、Noether性を使わない全加群の大域次元評価を本文に証明した。複数のAIによる独立の読解で、最初の消滅元の内部次数、入る微分の二つの始域、有限Koszul双加群複体のfiltrationと分裂、foldのTor₁の左右twistと端点を点検した。正規族からのm周期・gcd周期、低次数条件からの2周期、有限rankによる可構成supportも確認した。

高次数m≥3では、K₂商・超曲面型Hilbert級数・二項係数型双対を仮定し、mが偶数またはm≥dのKoszul持上げを本文第11節に証明した。Frobenius性を追加するとmが偶数または2m>dまで強化でき、AS認識とindexed版もこの範囲で得られる。通常gradedの議論を複数のAIが独立に読解し、CS08 §6の別々の左右長完全列、uの正規性、対角部分の同定、欠損のEuler等式、m=dの非冪零性による境界処理、安定torsion核のHilbert多項式の整除性とFrobenius完全対による矛盾を点検した。indexed版でも右乗法と左乗法の端点を区別し、始点別Hilbert級数の一致、各行の非冪零性、u乗法の始点移動、標準d周期表示とp周期証明書（d|p）の対応を独立に確認した。商の全次数のK₂性・Hilbert式の有限認証や全対象被覆は、持上げ定理そのものの結論ではない。独立した商の証明書は下記の第13節で扱う。

第12節では、安定したu-torsion核の両側イデアル性、通常gradedの(1+t^m)整除性、indexedのh_K(t)∈(I+t^mP)Z[t]^p、Grassmann多様体上の有限不存在条件と有効開性を証明した。AIによる独立の読解で、左イデアル性の正規作用素の使用、Euler等式の始域・終域の始点置換、d=2m境界のactive m-orbitと乗法rankによる排除を確認した。境界のrank条件の自動性や、存在した候補イデアルの実際のtorsionへの実現は未確認である。

第13節では、有限な代数・像の加群Gröbner基底、全Hilbert有理関数、自己同型で輸送される周期行列を用いる独立したK₂証明書を証明した。複数のAIが独立に読み、完全性を調べる範囲1≤n≤N+q−1、CS行列を調べる範囲3≤n≤N+qの違い、半線型輸送、固定型の有効可構成性を確認した。Phanのessential条件から二次coverのPBW性が従う証明も点検した。必要な像が有限加群Gröbner基底を持つことや、全商でのこの型の存在は証明していない。

可換超曲面についてTate分解の完全性を有限濾過で証明し、明示chain map X_i,Uのaugmentationが全Yoneda双対基底を与えることを、数式と多項式行列の両方で確認した。量子版はFerraro–Mooreの一次資料に基づき、colorの群・正規性・最小性・Ext生成の仮定を照合した。この部分は既知理論の明示化であり、周期1やPBW coverを越える一般被覆とは扱わない。

外積代数6変数の例について、左右乗法の階数と、環変換スペクトル系列による商のTor₃の内部次数5が14次元という論証を独立に点検した。非捩れ楕円商の固定因子による正規元不存在、および通常gradedのSklyaninへの適用も確認した。indexed同型後の任意の正規族の不存在は主張していない。Le Bruyn–Smith–Van den Bergh、Cassidy–Shelton、Ardizzoni–Saracco–Ştefan、Lu–Palmieri–Wu–Zhangとの比較を行ったが、同形の先行定理の不存在や新規性の確定を意味しない。

第14・16節には中心模型の同型認証と直接AS判定、非PBW Clifford族、有限高次ホモトピー、任意次元の二次CIからの曲率構成を記した。AIの独立読解で、固定順序の語加群基底の無限反鎖、全admissible順序のPBWから一次元商への帰結、λ付き中心性と双方向写像、Koszul性とg正則性の独立認証、濾過の完全性、周期開始の次数を点検した。任意次元の構成ではSの自由性、右加群の転置規約、曲率係数と次数を点検した。形式証明や人間による独立確認とは区別する。

`ihh-finite-construction` には、独立に認証済みの有限Koszul分解と正則正規元から、商の全最小分解を有限高次ホモトピーで構成する定理を証明した。AIによる独立読解で、ag=gσ(a)に対する右加群twist T(M)=M^{σ⁻¹}(-m)、自然変換λ(v)=vg、h_j:T^jK_r→K_{r+2j−1}、障害のchain map性、最上段の単射性、求解幅L=2+⌊(d+1)/2⌋(m−2)、二段のホモロジーを消す濾過、twistを伴う周期開始を確認した。K₂生成性はU:P[2]→TPの反復と対角Extから示し、twistされた次数二の類を中心元や同じ正規化の元と同一視しない。有限頂点の始点・終点も確認し、折り畳み側のe_(i+r+mq)C(-r-mq)と、unfold側の追加shiftを持たないe_(i+r+mq)Bを区別した。中心性、中心上の有限性、σの有限位数を仮定しないが、ambientのKoszul性とgの全正則性をこの幅で認識する定理ではない。一般indexed対象の全被覆は結論していない。最小周期4の独立な入力は以下の中心証明書で認証した。

`ea-nontorsion` の有理Sklyanin点(1:2:3)の無限位数性は、明示的Weierstrass変換と二つの良い還元、prime-to-p torsionの単射性を用いる証明である。`ea-centers` のZ(A)=C[g]、Z(A/(g))=Cは、Sklyanin点曲線・三次中心元に関する既知結果と函数体上の並進の議論から導く。有限回の有理点の軌道や低次数の中心の計算だけから、無限位数性や全中心を推論していない。具体的な有限行列の完全性・K₂性には、先に独立認証したambient分解とgの正則性を使う。

固定Hesse族の中心上有限な点の非可構成性、固定中心模型型の支持が有限になること、中心変数添加での上昇・降下、一様な高次ホモトピー方程式の存在もAIが独立に読解した。有限個の係数チャート上の解の存在を主張し、大域的に正則な解の選択やAS locusの非可構成性は主張しない。非可構成性の現象自体は量子平面にもあることを本文に明記した。

有限中心商からの模型構成、有限頂点のKoszul直接認識、固定中心次数・商cutoffの有効可構成性を本文に追加し、AIが独立に読解した。全短道の形式基底、全列の関係閉包、cyclic vectorによる相互逆、普遍Noether係数環上の特殊化を確認した。層化では各項と各微分のcokernelのHilbert級数からfiber homologyを計算し、核・homologyの基底変更や全次数平坦性を先取りしていない。

中心自由性の幅max{s+r,max e_j}、空語への中心作用だけで十分な点、二つの中心正則元によるHom/Ext¹消滅、Frobenius自己双対とEuler式による4D Koszul完全性、有限双対のDVR自由性からの良い還元持上げも独立点検した。新しい周期4入力のAS証明は一般点のAS性に依存しない。最小周期の証明ではENの長さ20・DVR平坦性を確認し、P(Mat₄)の特異極限を点配置で排除する。純粋な量子交換関係の三次Diamond条件と対角一周期化も本文の計算を点検した。

第20節の中心を選んだ開認証について、有限barの下からの単元分裂によるA≤14の局所自由性、Euler式、中心商の上界と形式自由加群の次元による挟み撃ち、相対中心自由性、終端11–14への形式変数の冪による核移動を、複数のAIが独立に読解した。中心選択の忘却はrank一定のスキーム層上で行い、全空間上の開性を仮定していない。

同節の点配置の開性では、rank3の6×4行列を局所的に三方程式へ変形し、被約零次元fiberからJacobianの可逆性を得ることを確認した。一つの被約fiberから任意の有限射の平坦性を推論していない。全番号付けの有限エタール被覆、P(Mat₄)上の全置換incidence、特異rank1–3の排除、固有像の閉性を点検した。使用するStacks Projectの五つのTagは一次資料本文を確認した。

具体的一変数族では、Q(t)とt=2の低次数商の次元一致からDVR上の自由性を得て中心恒等式を正則近傍へ延長する点、全巡回縮約とFrobenius双対から既存のtensor-orbit対応を適用する点、最大軌道の境界次元から各同型類の有限逆像を得る点を独立読解した。四係数比そのもののGL不変性は主張せず、基点での対数微分のconormal性を使う。最小周期4を保証するΔの有限構成手順と非空性は証明したが、その係数展開と全周期低下locusは未決定である。全AS locusについては、別に下記の判定多項式を完全に出力した。

第21節の一般点からのHilbert下界、中心商による上下界一致、相対中心自由性、PID上の中心格子の飽和、局所整域での一般rankと閉fiber次元の一致による自由性、有限体の点から不可約因子への一般化を複数のAIで独立読解した。二次商の自由性から関係格子を直和因子とし、二次双対の形成と基底変更を可換にする点、中心のrank一致で核を持ち上げる点、一般AS点を独立入力とする非循環性を点検した。全域双対の対角化とA≤5の開被覆は以下に記す別の有限計算であり、任意次数や中心核全体のSmith標準形を計算したものではない。

境界の有限Koszul基準は、最小射影分解Fの対角部分Kと商F/Kの内部次数Nの完全列で点検した。U_(N−1)の下でこの商がTor_(h,N)からなる零微分複体になるため、H_i(K)_NとTor_(i+1,N)の一段ずれが正しい。t=1/2のA側H₂とE側H₅、始点2・折り畳み終点1、双対乗法による右Koszul微分をコードと照合した。巨大bar行列の実行ではない。

補完交換の全文字ブロックの恒等式、偶位置I・奇位置Pの周期2同型、X₀とX₁の射影非同値性による周期1の排除、有限エタール点配置と固有性を用いる標数零への移行を独立読解した。c=123/196のAS性は別の中心商認証に依存し、周期の計算だけから結論しない。次数7の偏差だけで直接否定するのは四次元二項係数型ASへの所属であり、全増大条件の否定には別の自由cornerの論証を用いる。

四非Koszul点の一次変形では、次数6以下の語商の単元pivotによる自由性と、次数7の関係行列の核から余核への一次法線写像を用いる。特殊fiberと一般fiberの次元差6、および良い還元での法線写像rank6から、D=Q[t]_(t−a)上の該当する行がD^120⊕(D/(t−a))^6となる論理を点検した。有限体上の一次計算を、任意次数の全Smith標準形の計算とは扱わない。

`kod-homology-ext` のFrobenius対合による右Koszul複体と左単純の表示の双対との同定を、複数のAIで独立読解した。固定trace λ_i(uv)と結合律を用いるので、この左・右の比較では追加のNakayama捩りを要しない。始点1・内部次数8のH₃は、左単純s₁に対するExt¹の内部次数4・右終点1の成分に対応する。有限生成射影表示によって斉次Extの非零性が次数を忘れても残ること、`mic-depth-two` の対偶が全ての正次数の中心正則列長2を排除することも確認した。これは中心上の有限加群性そのものの否定とは区別する。

全域双対の証明では、関係空間のパラメータに依存しない非零minor、双対格子の形成、QQ[t]上の左右単元変換、二次関係の全挿入、全Frobenius対合をコードと照合した。A≤5の三chartでは、全中間pivotを非消滅条件にする代わりに、元の最大minorの積倍率と最終商射影を保持する論理を複数のAIが独立読解した。追加の二次因子の根については、有限体の非零minorがその既約因子では割れないことから、全複素共役根へrankを持ち上げる。

全パラメータの不変量分離は、四つ全ての巡回テンソルが全域でE₄双対直線を張ること、trace比のGL共変性・巡回不変性、二resultantの共通因子による全非対角点の排除、I=0での直接の比tr(C⁴)/tr(C²)²の正則性を独立に点検した。共通の有限根からresultantの消滅を使う向きには、最高次係数の非消滅を追加する必要がない。全点での横断性は不変量の微分から得るもので、全点の軌道次元を新たに計算したとはしていない。

全中心商の被覆では、A≤5のt*外平坦性を使って一般の中心恒等式を移し、三chartの和と有限残余点の正認証により全T\Σを覆うことを確認した。中心上有限性・多項式増大・左右Noether性の同一locusは五点の自由corner障害と合わせた帰結である。有限AS認識については、普遍証拠空間への `icc-constructible-coverage` の適用と、既知AS開集合の補集合を数体ごとに全四次中心の有限模型で判定する直接算法を独立読解した。数体上の全中心核は体拡大と可換なので、選んだ五中心の個別下降を仮定しない。具体的なδと最小bar cutoff7の出力には、下記の四中心による正認証を用いた。普遍有限加群模型のGröbner層化全体を実装・実行したという意味ではない。

一cornerの中心式cの消滅からcB≥3=0・c²=0を導く道の論証、P₅/(q²)からGK上界4を得る論証、qのrank≥3で中心部分環が二次超曲面または一次元socle厚化となる二択を、複数AIで独立読解した。一般点のAS性からのsocle消滅と、特殊fiberでの平方零性を区別した。三次数認証は(1+x⁴)h(x)と(1+x+x²+x³)⁴の差16x⁹+24x¹⁰+16x¹¹から導き、五中心商のcorner対合だけで残る三次数を置換していない。

算術被覆は、原始整数化、既約性、根の整数演算による再検査、低次数局所自由性、中心核の基底変更、(f)⊂(p,t−r)からの一般化を再監査した。D(t)W(t)が整数多項式であることも別に再計算した。元の全W列を有限体へ移した後に独立6列を選ぶ実装であり、一般の行簡約基底を極へ代入しない。一般一corner chartと、同じ五中心が生成する環上の有限性を保証するchartの両方の例外を補っている。

全AS locusの証明 `kas-exact-as-locus` は、三つの担当による独立読解とrootの点検を行った。選んだ関係行だけから構成するFから真の商への全射、共有分母の分子行による有限体での行選択、QQ(t)上の元の最大小行列式と射影分母による特殊化、全次数Hilbert下界と有限上界の一致を確認した。省いた行の従属性や計算空間F全体の結合律は使わない。全正fiberの中心自由性、AS性、明示δ、評価rank判定、族内同型分類への論理も点検した。最小cutoff7には、四つの遅い点で既に認証済みのU₆\U₇と第五点のU₃\U₄を用い、`kbc-first-koszul-obstruction` の命題文を既存計算の四点全ての範囲へ揃えた。既存の障害計算を今回新たに再実行したとは扱わない。

`rco-central-finite-regular` の中心版Artin–Tate、斉次Noether正規化、有限長加群へのAS–Gorenstein条件の延長、hyper-Extの総次数a+q、Tor₁とgraded NakayamaによるP自由性を複数のAIとrootが独立読解した。`kpf-period-two-evaluation` は一corner上の中心の単射性、7代表×5中心の圧縮、225×35系の全係数恒等式から全gの7-minor恒等零への移行、曲線上の相対中心認証への所属を点検した。十分条件の失敗から持上げ不能を推論していない。

## 実行した厳密計算

一導分の剛性について `python3 code/verify_fourfold_rank_one_isomorphisms.py --certificate-json build/fourfold-rank-one-isomorphisms-certificate.json` をrootが再実行し、約0.62秒、PASSを確認した。一般係数での10×10対称化行列式1、隣接超平面の係数式、Euler補正の唯一候補と共通因子、位置別混合式、中心二変数型のSL₂と剪断、18軌道等式の係数を検算する。canonical証明書SHA256は `4a3a589bf48b6515e0f107c382d1cf99bf6fed8763e66f1cfab2d1ca15fe3386`。

`python3 code/verify_fourfold_rank_one_normal_forms.py` は全七型の普遍正規化恒等式、安定化群、曲率商作用、旗同型式、自然対称化と二つのrank不変量をQQ上で検算する。有限分類CLI `code/classify_fourfold_one_derivation.py` を組み込んだ現行実行もrootが再実行し、例示CLIと合わせ約0.59秒、PASSだった。各型と境界の代表、関係を保存する対角・交換・非対角変換、zへの剪断、w/z尺度について同じkeyを確認する。CLIはFractionだけで有理7係数から複素数体上のindexed同型類キーを出力し、平方根や浮動小数計算を使わない。全軌道の尽性・内在性・indexed剛性は本文で証明し、標本の一致から外挿しない。

`python3 code/verify_balanced_curve_certificates.py --certificate-json build/balanced-curve-certificate.json` は1.766秒でPASS。四重直線の二つの隣接差分を独立変数とするQQ[a₀,a₁]上で、八先頭語から生じる全12三次critical overlapの残差が恒等的に零であることを検査した。四重直線の差分0・1、line＋twisted cubicの次数保存グラフ・交換グラフの計四模型について、両射影の四chartのイデアル一致と次数9条件をQQ上で確認した。四重直線のイデアル(x²,y²)を被約化せず保持する。交換グラフでは四次minor span18、CI span19、次数差(2,−2)、平方のh⁰=3かつ非大域生成を確認した。全位置の二次関係挿入行列のQQ階数から、二次提示の次数0–4の次元(1,4,8,12,16)、双対の次元(1,4,8,12,25)、内部次数4のKoszul Euler差9も確認した。この9を特定のTor群の次元とは扱わない。canonical SHA256は `58d75946ef76597a40e23e134cc7eb61f74b28bacd46be3dfd77c7ea916cdaef`。この交互列の非Koszul性は、支持切断の積零から二次双対の自由二矢商を構成する別の手証明でも確認した。一般曲線上のFourier–Mukai証明や任意族のコホモロジー・消去の全算法はコード化していない。

`python3 code/verify_geometric_incidence.py --certificate-json build/geometric-incidence-certificate.json` はQQ上で7.527秒、PASS。既約節点・既約尖点・接触二conicの三模型について、通常積と符号対合によるZhang twistの計六例を構成した。全例の両射影で四chartのイデアル一致、三次minorイデアルの次数9余次元0（rank220）、八関係の独立性を検査し、通常の速い次数3・4のrank条件も記録した。節点・尖点の特異性と無限遠点の非特異性、二平面制限の非退化性、三模型の完全交叉も厳密計算した。三次純冪イデアルの次数8余次元1・次数9余次元0、rank2以下の点を持つ行列の失敗、同じ台を持つ厚化イデアルとの不一致を対照として検査した。canonical SHA256は `580830a83b5a69ee5ca8bd71b5ade35c575c5233ca37a3690b07f4bf8d82f5f4`。この実行は商の有限幾何入力の検証であり、任意束列の全Koszul性、ambient AS代数の構成、一般incidenceの存在消去の全実装を計算で確認したとはしない。

現行の全分類入口 `python3 code/verify_klein_bivariate_classification.py --certificate-json build/klein-bivariate-classification-v023.json` を別担当がキャッシュなしで通し実行し、226.439秒でPASSした。滑らかな開域、七節点開域、九交点、四孤立点の自由商と右Koszul複体、負の直線をすべて元テンソルから再生成する。九直線配置の残余交点、七開域の除外因子、(Φ,Ψ)の厳密lex Gröbner基底と平方因子のない四次式、四交点の非零Jacobian、被約な長さ4の零点スキームを検査した。統合証明書は既定で7,658 bytes、canonical SHA256は `3180273b5aec3b23bd4c8a01dbe8b586b7263ff8b22541e3acdb15f19d147bbf`。rootは以下の構成計算と数学的証明を点検し、別担当も配置と組立てを独立監査した。全次数の結論は本文の独立な切断代数・正規拡大認識定理と自由商の証明による。

`verify_klein_boundary_locus.py` の七直線を元テンソルから再生成した通し実行は147.956秒でPASSし、616個の階数被覆に1,113個の実minorを使用した。42回の残余体pivotにより余分な除外を解消する。canonical SHA256は `3147f564b84e1b715de30ad2b9bdb9c877e454a932c33a69b89d5a47a7648188`。二垂直線は別担当が最終CLIを独立再実行し、u=7/5で21.527秒、u=10/3で20.672秒PASS、全七線証明書の対応部分と一致した。

`verify_klein_boundary_points.py` の九点の通し実行は18.065秒、最終版の独立再実行は19.602秒でPASSし、双方のSHA256は `3d105445ec7847f879f6889ba091f871055597c160d336115ffa32ed7a12bc6a`。全点の元関係、A/B≤4、E≤5、20対合、正規恒等式と全八射影の実minorを検査した。正の五点は四直線の輪が二点、ribbonが二点、一頂点型が一点である。負の四点では全四位置のうち半数でquartic/cubic graph rankが17/18へ落ち、C₃は12/14、C₄は22になる。一般点の鉛筆だけの特殊化で代用しない。

`verify_klein_isolated_obstructions.py` はrootの通し実行23.969秒でPASSし、統合入口でも全四点を再計算した。canonical SHA256は `0275917fcf9c0ef6371a6aa5f410a5e798617f0d123a623681e21abcb0c1e832`。必要な二次数体上の階数2評価と自由商、QQ上のA≤7・E≤5、右Koszul複体の全微分の二乗零・階数を直接検査した。全点・全始点で内部次数6以下は完全で、7の第二ホモロジーは前半二点で(8,18,8,18)、後半二点で(18,8,18,8)。A₇は前半で(128,138,128,138)、後半でその偶奇交換である。全四点が指数増大で、他の全候補が全次数Koszulであることと合わせてcutoff7の最適性を証明する。

統合証明書の負の直線成分のSHA256は `4ac19822f180970bd4052a4f21abaab7341c9fd13d07e4de15f0727967c0849e`。滑らかな開域・七直線・九点・四孤立点の各hashは別途の自立実行と完全一致した。以下の既存開域・比較計算も有効だが、より小さい十分開条件を全AS locusと同一視しない。

`python3 code/verify_klein_bivariate_locus.py --certificate-json build/klein-bivariate-locus-certificate.json` はrootの自立した通し実行で48.738秒PASS。幾何・正規性・双対を各々元のテンソルから計算し、領域と依存を一致させた。canonical SHA256は `feb82a390b01cc113ae4a8c57a81730463889be6945dcf2df4b393781928833f`。全次数の結論は本文の商認識・切断代数定理・強化した二正規元認識に依存し、形式証明ではない。

構成部分はそれぞれ別担当の自立実行でも一致した。全グラフ認証は32局所化イデアル・98実minor、SHA256 `22dd1825854b2e069e16d45143211c0bb7db94c664fdf036ca23837bc72132d8`（別担当37.786秒、root単独再実行45.770秒）。正規恒等式は16三次rankブロックと24+8+32所属式、SHA256 `5950b77023299a5a9c492b25edf293482a4093811e64b83f5ecc99800c2d0cb7`（別担当5.322秒、root単独5.062秒）。双対は32局所化イデアル・143実minor、SHA256 `9c8f4ea04ada9840b98e7535680836d23a92b271247737a902c84b63d7d3d0de`（別担当最終コード4.934秒）。各コードの単元除算、全関係の所属、階数上下界、特殊化は複数のAIとrootが独立読解した。一般AS点・有限体標本・保存済み証明書を入力していない。

`python3 code/verify_klein_bivariate_boundary.py --certificate-json build/klein-bivariate-boundary-root.json` はrootの独立通し実行147.458秒PASS、別担当176.105秒PASSで、双方のSHA256は `e2aa9a05764e64ef1240d680c742d3de1fe38e120102f1eda03b15f7d2d4df1e`。u=28/25全域のframeと定数評価点、一般三次の非零正規性欠損、別にその良い節点商の7因子開域を確認した。u=7/5,10/3では全八グラフ、A/B≤4、実正規性とE≤5・全20対合を直接確認した。24因子・次数30、20因子・次数23の条件を `code/data/klein-bivariate-boundary.json` と計算後に完全比較した。compact条件は入力に使わない。

`python3 code/verify_klein_bivariate_open.py --write-open-data --certificate-json build/klein-bivariate-open-certificate.json` はrootの自立通し計算337.579秒でPASSした。QQ(u,t)上で飽和正規族・基点(0,2)を用い、全八楕円グラフ、A/B≤4、双対≤5、全20Frobenius対合、正規性・共通自己同型・交換性、二方向の接独立性を元テンソルから再計算した。71因子・全次数176・個別次数(106,94)の基本開条件を `code/data/klein-bivariate-open.json` に生成し、P(0,2)P(1,2)≠0を検査した。canonical SHA256は `4afddc3035c6702b48cb42dd9a08ed7b559240077a529ce97f9b6ac37aced0e2`。幾何部分は48因子・次数121、有限代数部分は33因子・次数67。全行列の大きなJSONはbuild/で再生成する。保存するcompact JSONは有限な開条件の具体式であり、検証時は元テンソルから得た結果との一致を検査する。

二変数コードの独立点検では、別担当が元の正規族・基点(1,2)の幾何を再実行し、94.088秒で25因子・全次数31・個別次数(21,19)を認証した。更新済みスキーマのSHA256は `6a5d831486b03cb4f29b90418be81d7118206da1e7f9766ba28f090cdb9152cf`。色別核を全35列へ埋め戻した16×35行列が、元の全四次係数行列を零化し階数16を持つことも別実装の関係frameから確認した。共有多変数recorderの因子正規化・入力分母・全関係恒等式と、次元差による低単射性の条件付けを独立監査した。

`verify_klein_bivariate_tangent.py` は有理数上で軌道61・拡大63と、二つの軌道零化線型形式の評価行列[[-3,3/2],[0,5]]を確認した。SHA256は `90ece3e320d14d8f9aedfd52f93cc871f99b8906d9e3572e22c10a3bc16ad720`。元の正規鉛筆の全核次元はQQ(u,t)上で色別(0,0,1,1)。u=0では新しく特殊化した実テンソルと飽和族から、QQ(t)上のA/B≤4・E≤5・全八射影を別に確認した。これはu=0を否定条件と扱えないことの追加検査であり、主定理は通し二変数計算だけで成立する。これらの計算は全次数の証明の形式検証ではない。

共有有限計算の抽出後、`verify_klein_elliptic_open.py` の元の一変数既定計算を106.562秒で通し再実行し、SHA256が既存の `f359e47ca1775fbc073688e691c0277f9c64297acbadda4ce3c77c3dde4e76e1` と完全一致することを確認した。多変数用の変更により既定の一変数証明書は変わっていない。新しいcompact開条件6302 bytesも、通し計算が生成した全証明書386998 bytesから再構成して保存内容との一致を検査した。

`python3 code/verify_klein_same_completion_locus.py --certificate-json build/klein-same-completion-locus-certificate.json` を元のテンソルから自立通し実行し、532.006秒でPASSした。六つの幾何chartと五つの代数chartの両gcdは厳密にΔ=(2t−1)(3t−5)(3t−4)(5t−2)(21t−25)(25t−14)である。出力後にも同じ有理多項式ルーチンで両gcd等式を別に確認した。幾何除外積の次数は(19,46,18,49,20,20)、代数側は(36,34,172,46,50)。代数側は `injection_mode='dimensions'` で、全A/B≤4・正規性・E≤5・20対合を検査し、q₁低単射に必要なC次元は独立な幾何証明書から用いる。五節点fiberとcでは元の関係を特殊化して取り直し、144注入・全八グラフ・真の二次鉛筆を直接再計算した。元テンソルの唯一の分母3t−5、その極での分母払済flattening rank2、Δ/(3t−5)の全根が指定五点であることもQQで確認した。canonical SHA256は `050b9fcf2e624112a8f61c0007fbb52e7a4b25c66707e881ef6c2500fd498fcb`。再生成可能な約1.9MBのJSONは追跡しない。全次数の結論は本文の二種類の切断代数定理と正規拡大認識に依存する。

`verify_klein_nodal_boundary.py` は別担当とrootの独立通し実行でともにPASSし、同一canonical SHA256 `4248ae6578c88becdfc9baa328c65471ec0222a760cde104d6721d832fdb7121` を得た。五節点値は1/2,4/3,2/5,25/21,14/25で、各全四鉛筆の係数列は非零、六minorの厳密に一つだけが零だった。c=123/196は全鉛筆が滑らかである。計算済みのA/B/C≤4の標準次元だけからAS性を結論せず、nodal型も全syzygyの理論証明へ接続する。

`klein_normal_open_inputs.py` の五つのdimensionsチャートは独立担当も全て新規計算し、gcd=Δを確認した。選択順序・有理基点・有限体でのpivot選択の指定を追加したが、最終被覆では有理数上の選択だけを用いる。標準 `compute_open_inputs()` を最終helperで再実行し、従来のt=2・144注入型証明書との辞書完全一致も確認した。有限体でのpivot選択を使う場合も、実際のminor・全関係恒等式はQQ(t)で再検査する。全域verifierと主要依存、全AS定理・相対自由性の系を独立AIが読解したが、全コードの別実装や形式証明器による監査ではない。

`python3 code/verify_klein_normal_pencil.py --as-at-two --certificate-json build/klein-normal-as-at-two-certificate.json` はrootで12.353秒、独立担当で10.205秒、双方PASS。同補完曲線のt=2だけから六・七・八関係、σ保存・正規性、A/B/C≤4、144個の左右低単射ブロック、E≤5の146410型と20対合、全8楕円グラフをQQ認証した。canonical SHA256は `1e7b293136e4b5736849b78aa51f6b58ee84ed7d0d286fe71f9d3f5c1b4bfea8`。旧曲線、cのAS性、全次数Hilbert級数は入力していない。

`python3 code/verify_klein_elliptic_open.py --certificate-json build/klein-elliptic-as-open-certificate.json` はrootの自立通し実行84.923秒でPASS。QQ(t)上の全8射影を認証し、特殊化に適合する元の関係frame・語商・双対・全低単射・Frobenius対合を併せ、39既約因子・次数55・P(2)≠0を出力した。canonical SHA256は `f359e47ca1775fbc073688e691c0277f9c64297acbadda4ce3c77c3dde4e76e1`。有限代数入力だけは30因子・次数45、幾何入力だけは18因子・次数19。共通helper `klein_normal_open_inputs.py` は別担当による自立実行でもPASS。別担当は全8記号的評価行列を直接の双線型評価と照合し、t=2で全2352個の三次・四次minorを通常の行列式計算と全係数比較して一致を確認した。最終二次式の係数がQQ[t]に入るassertも追加した。ここで計算したのは有限証明書であり、全次数の数学的証明を形式検証したものではない。

`python3 code/verify_klein_normal_pencil.py --geometry-at-two --certificate-json build/klein-normal-pencil-certificate.json` はrootの独立再実行で12.218秒、PASS。全40二次未知数を四文字ブロックに分け、QQ(t)上の二つの正規族・σ不変性、cで三積のrank3・K一致を検証した。t=2の元の商の四次minor rank35、Klein捩り後の全八射影で三次minor rank20・四次minor rank19・二次完全交叉イデアルとの一致・全鉛筆の四単根をQQ上で検証した。別担当の独立実行でも11.354秒、同一canonical SHA256 `4237af601f87e31d99b98419ab9c8bf3aacdb16a39a43a6329d3a72e1611bf8e` を得た。全四次中心をQQ(t)上で再生成した実行ではなく、その次元3は既存の認証を入力する。t=2の正規性とσ不変性は別担当がQQ上で直接構成し直して追加確認した。

`python3 code/verify_central_base_change.py --certificate-json build/central-base-change-certificate.json` はrootによる独立再実行でもPASS。有理数上の50件の有限jet核・剰余像と、5件の全主零化イデアルのgcd証明書を検査した。canonical SHA256は `bb55eacf22b34c42a4045efcb715305e98f9275048db9928866117a0724543a2`。入力は圧縮Smith模型であり、元の896×140交換子行列の再生成は行っていない。

`verify_klein_euler_derivations.py` のt=2モードは全QQ計算でPASS。各文字224未知数、条件行数(496,496,512,512)、rank(188,184,192,192)。Der=(36,40,32,32)、Inn=(33,38,32,32)、Z₄Euler=(3,2,0,0)と和のrank一致を検査した。維持版を58.383秒で通し実行し、同一の証明書を確認した。canonical SHA256は `4d6fb0e6d6bdbb69f443b3c6e8c872ec55cfaab6f2d2c3f67324e137e0321ea5`。

同じ維持コードの `--period-two --certificate-json build/klein-period-two-euler-certificate.json` は49.885秒でPASS。c=123/196で法1009の核次元上界と有理数列の下界が一致し、Der=(38,40,32,32)、Inn=(33,38,32,32)、HH¹=(5,2,0,0)を標数零で厳密認証した。端点0のA≤8、中心積rank14・二次関係rank3、追加中心ηを含む像rank15、五評価rank(6,6,6,5,5)、共同rank7、混合rank6、普遍一次syzygyの225×35系rank34は全てQQ計算。普遍syzygyを係数行列の恒等式として独立に再検査した。さらにUのrank2・核3、全25個のE_iU_j=β_ijΘ、βのrank2、中心二次関係の有理正規形C²−AB、Euler像とimUの直和、二中心の共同評価rank7を全QQで検査した。canonical SHA256は `a5f184a19d2156fd4673b5f474766bdb1058544dad7d4916038632b2112a857f`。AS性は既存の独立証明を入力にし、全Z₈の次元は計算していない。

`python3 code/verify_klein_tangent_space.py --certificate-json build/klein-tangent-certificate.json` は有理数上でPASS。二つの16×16 rank6条件から200×256行列を作りrank180、接核76、GL₄⁴軌道61、商15を確認した。文字別の商次元は5,2,4,4。全12係数のKlein構成への微分rank11、軌道との和65、商4で、U00,U01,V00,S00が独立。12本の座標曲線のrank6・偶位置交換を恒等的に検査し、各始点の双対146410と全Frobenius対合も再検査した。全代表・行列のcanonical SHA256は `5d5a7f7734a706994654cc91b93f5f649f2b33c86edda61cae4c4baf73359799`。一次計算から滑らかさ・全成分被覆・中心の高次持上げを推論しない。次元結果はnc-p3の既知結果の独立検算である。

`python3 code/verify_klein_center_obstruction.py --certificate-json build/klein-center-obstruction-certificate.json` は自立通し実行8.423秒でPASS。QQ(t)上の同補完曲線の全cyclic rank6と偶位置交換・c一致、QQ候補接77・軌道61・商16、全A≤5の双数上の平坦性、δ₀のrank135、δ₁から余核への中心障害rank2・kernel K3を検査した。全関係の一次項を検査し、選んだpivot行だけで終えていない。canonical SHA256は `65e5bc46761e71c234d590abafa147bf88e15b17cfa138d8e72103a6dd876ce6`。全接の障害像rank1・核76は交代評価核の次元1とこの実非零例からの数学的帰結である。

同コードの `--generic --certificate-json build/klein-same-completion-centers-certificate.json` は356.015秒で自立通しPASS。QQ(t)上でA≤5標準、E≤5の146410と全Frobenius対合、全四文字の中心核(1,2,0,0)、三つの正規化中心sectionの全交換子零を検査した。各係数のcでの正則性と、実際のc道基底への再還元後の独立rank3・Kとの一致も検査した。canonical SHA256は `e722491d0948a541ad27895cfc4a5347c6b4cb97e99dd4f62daef6460462f256`。同じ一般中心次元はrootの別実行でも確認した。原稿の全次数DVR平坦性・一般AS性・Smith形・節点模型は有限計算と本文の証明を組み合わせた結論であり、これらを全次数の直接行列計算や形式証明とは扱わない。

`python3 code/verify_euler_center_obstruction.py` は標準ライブラリFractionのみの厳密QQ・双対数演算でPASS。q=−1の量子平面のDer₂=5、Inn₂=1、Z₂Euler=2、その和rank3をPBW乗法から再生成した。q=−1+εで中心障害Z₂→Der₂/Inn₂はrank2・核0で、変形後の二次中心はε〈x²,y²〉、旧中心への還元像0となる。canonical SHA256は `a12df32dc1fac80701c524f50318bc62fdd8d8ddc2bcd24f6b7b1c49e72a9dc9`。全非零qのAS平坦族における中心持上げの失敗を表す標準例であり、一般のAS locusの非開性を示すものではない。

`python3 code/verify_klein_as_charts.py --certificate-json build/klein-as-chart-certificate.json` は中間チェックポイントを使わず完全に再生成し、646.099秒でPASSした。QQ(t)上で四中心z₀,z₁,z₃,z₄による商の次数0–13を全四始点で構成し、上界(1,4,10,20,31,40,44,40,31,20,10,4,1,0)と141個の十分な例外既約因子を出力した。コードの次元状態は明示的に「upper bounds」とし、真の商との一致はAS認証定理の帰結として扱う。canonical SHA256は `98fd0084fd7b0c0b3fa7aa63ff937e7641c96929377b2b880a65f32577a67692`。共有分母による計算は既存の完全関係計算との次数7・8の射影の全係数比較でも一致し、実装全体を別担当が独立監査した。

`python3 code/verify_klein_as_locus.py --chart-certificate build/klein-as-chart-certificate.json --certificate-json build/klein-as-locus-certificate.json` は41.928秒でPASSした。直前の独立に再生成したchartを読み込み、この実行内でchart自体も再計算したとはしていない。全80一般中心交換子を再検査し、141因子のうち五負点・二入力極を除く134因子を128個の剰余点で認証した。素数は1009,1013,1019,1021,1031で、失敗した剰余点と未解決因子はともに零。各点でA≤5、E≤5、全Frobenius対合、中心核、四中心商≤13を再計算する。各原始既約因子の根であることも整数演算で確認した。証明書SHA256は `a7dbfa4c501e45ca2699dafea3492e46d00ce310b55f70690f2655b6ed2d2d5e`。五次δの全係数、平方因子の不存在、内容1、入力極との互いに素性、δ(2)=96283512も確認した。最適cutoff7の結論は、コードが明記する既存の五つの否定証明・初出障害の依存と合わせた数学的結論である。

`verify_klein_generic_center_structure.py --certificate-json build/klein-generic-center-structure-certificate.json` は169.203秒でPASS。原入力と80中心交換子、一つの終点についてA≤7の全色・A₈の色0を計算し、九中心積のrank8と原始多項式係数の唯一の関係を厳密検証。係数次数は(11,11,11,10,10,10,10,10,10)、gcdは1、5×5対称行列式の次数は52で11因子。ambient chartは47既約因子を除外する。全中心商の四cornerの16色ブロック(6,8,8,8)の対称性・非退化性もQQ(t)で検証した。証明書SHA256は `8b6fe27e5e831830988673a8aa92e8e24f05c5fea34cc6528dea926f96675557`。qの全corner恒等式には一般AS点のsocle消滅を用い、特殊fiberでは別のnilpotence補題を使う。

`verify_klein_locus_cover.py --generic-certificate build/klein-generic-center-structure-certificate.json --certificate-json build/klein-locus-cover-certificate.json` は13.793秒でPASS。上記一般計算の結果を明示的に引き継ぎ、この実行内で再計算したとはしていない。47因子と既存全中心商の17因子の和は51因子で、五負点と二入力極の外の44因子を43個の剰余点で全てAS認証。素数は1009,1013,1019,1021,1031。各点でA≤5、E≤5、全Frobenius対合、中心次元5、四中心商≤13を再計算した。証明書SHA256は `4d4c362557209d42242f8abc39c8ce41b20dbeed1a124b966f58e3705934863a`。GK次元4の全域への結論は本文の中心二次関係・有限性・Hilbert下界と合わせる。一般AS性だけや有限体の標本点から全域へ外挿していない。


`verify_klein_flatness.py --certificate-json build/klein-flatness-certificate.json` は7.791秒でPASS。QQ[t]上で二次双対の80個の次数・始点・文字成分を構成し、非自明な表示行列の全Smith左右変換、単元行列式、商射影と持上げを検証した。入力の二極を除けば非零対角因子は全て単元となり、全56個の非空Frobenius対合も完全である。A≤5は三つの有理chartを再生成し、残る四有理点と既約二次因子44100t²−112731t+71278を良い還元1009（後者は根342）で補修した。唯一の実例外t*ではQQで(1,4,10,20,36,68)を確認。証明書SHA256は `0cfff183aa7d379960cf6c925389e20415e1713f129601e8bd4b9b145c60ffd2`。A₄のtorsionの指数1は既存の局所一次認証を用いる。全約506KBの変換行列証明書は再生成物でありGitで追跡しない。

`verify_klein_parameter_invariants.py --certificate-json build/klein-parameter-invariants-certificate.json` は16.19秒でPASS。原入力W(t)から多項式縮約Iと全256成分の勾配を再構成し、Euler恒等式、四つ全ての巡回flatteningと勾配の対応、三つのtrace比の分母P、分子との互いに素性をQQで確認した。二resultantの次数154,210とgcd=P²⁰、I=0での第二不変量の冪基底を厳密計算し、後者の行列式mod1009は753。証明書SHA256は `5930ebc8ca510e5e40fb7208c15bbd09801598b8283dc06765eac09a1d16775b`。全Tでの同型分離には、別に証明したE₄双対直線の自然性と全域一次元性を使う。全AS locusの判定はこの不変量計算の結論ではない。

`verify_klein_full_center.py --certificate-json build/klein-full-center-certificate.json` は121.007秒でPASS。追跡された33,484bytesの五中心式を入力し、canonical二次関係を再生成してQQ(t)上の全80中央性交換子を再検証した。三文字順で次数9までの全中心商を計算し、全四始点のprofile (1,4,10,20,30,36,34,20,1,0)、非零最大小行列式と最終射影の分母、三例外集合の共通17因子を確認。追加六有理点は既存の四中心認証をQQ・F₁₀₀₉で通し再実行した。証明書SHA256は `d3b6e699d28537fed9ecb2330348d73b81abcb00af8201fdb304783960160f06`。特殊化後の中央性はt*外のA≤5平坦性、残る七複素根と周期2点は既存の独立認証に依存する。既存の五自由corner障害と合わせた全中心有限locusの決定は本文の証明による。

`verify_klein_center_structure.py --certificate-json build/klein-center-structure-certificate.json` は90.68秒でPASS。t=2でQQ上のA≤8、全五中心と80交換子、Sym²中心→B₈の色別rank(8,6)、唯一の二次関係の対称行列rank5を確認。全五中心商の四cornerは次数4・8の文字次元(6,8,8,8)、(1,0,0,0)を持ち、全ての30×30積対合が対称・非退化である。再生成証明書は3276bytes、SHA256 `4c7a9755c6208bf1308ea5bdc380a2d4a22b3c93e389aec9d9398e1bbaaf44cd`。これは固定基点の構造計算であり、全族のClifford表示やAS性の証明へ外挿しない。

`python3 code/verify_finite_model.py` を実行し、全assertionが成功して `status: PASS` を出力した。Python標準ライブラリのFractionを使い、浮動小数点や確率的rank判定は用いていない。

| 入力 | 確認した内容 |
| --- | --- |
| d=2交代テンソル | 巡回flattening列121、二次商1210、双対の次数0–5の次元、結合性、bar内部次数5までの対角外消滅 |
| d=3交代テンソル | 巡回flattening列1331、二次商13310、双対の次数0–5の次元1,3,6,10,15,21、結合性、bar内部次数5までの対角外消滅 |
| d=3対角テンソル | apolar列1331、二次商13333、各始点で内部次数3のbar H_2が2次元 |
| d=4交代テンソル | 巡回flattening列14641、結合性、有限座標flag証明書 |

座標flagのcolon条件は全内部次数0,…,dを対象に、d=2,3,4でそれぞれ12,36,80個の包含・次元等式を厳密確認した。d=3対角例では15条件が不成立。証明書の失敗だけで非Koszul性を結論せず、対角例では上のbar H_2を根拠とする。

`python3 code/verify_sklyanin_identity.py` も実行してPASS。整数係数多項式環Z[a,b,c,u,v,s]でHesse行列式と Mq=(0,0,-det M)^T を恒等式として検証した。非捩れ楕円点の存在は数学的証明であり、有限回の軌道計算から無限位数と判定していない。

`python3 code/verify_normal_extensions.py` はΛ(C⁶)のg=e₁e₂+e₃e₄+e₅e₆による左右乗法を有理数上で構成し、源次数0,…,6のrankが1,6,15,6,1,0,0、商のHilbert関数が1,6,14,14,0,0,0であることを確認してPASSした。次数1,2で注入的でも次数3の核が14次元となる。このコードは乗法の検算であり、商のTorを独立に実装したものではない。

`python3 code/verify_hypersurface_tor.py` はQ[x₁,…,x_d]/Σx_i^m、(d,m)=(3,3),(4,4)のreduced bar微分を構成し、内部次数1–5の全ホモロジー次数でd²=0とTorの次元を厳密確認してPASSした。三次例のTor₂は内部次数2,3に次元3,1、Tor₃は内部次数3,4に次元1,3。四次例のTor₂は内部次数2,4に次元6,1、Tor₃は内部次数3,5に次元4,4。いずれも(1+st)^d/(1−s²t^m)に一致する。全次数のK₂生成性を有限計算で判定したとは扱わない。

`python3 code/verify_tate_certificate.py` は四変数Fermat四次式と、35個の係数を独立変数とした普遍四次式について、16×16外積行列を整数係数多項式環上で構成した。D²=fz、DX_i+X_iD=0、平方・反交換関係、augmentation後の最小性と全16外積双対基底を確認しPASSした。zはdivided-power指数を下げる全段共通の形式作用素であり、これらは全tailの恒等式を表す。完全性は本文のKoszulホモロジーと濾過の証明に基づき、コードで形式証明したものではない。許容係数は原点を除く全域で、滑らかさは不要。

bar複体については微分の二乗が零であることも有理数上で確認した。bar計算は指定した内部次数までである。Tateの35係数の普遍四次式と、個別Clifford・Sklyanin例の曲率式・行列因子分解では、全段に共通する有限行列恒等式を検証した。これを一般次元の数値計算や全候補の認識とは扱わない。外積代数の全次数Koszul性は既知の数学的証明に基づく。

`verify_clifford_certificate.py` は有理数上で全assertion成功。双対の次数0–5の次元146410、Frobenius対合14641、20個のClifford重なり、aの224未知数・700式・rank196、bの32未知数・237式・rank31、16×16曲率式、8×8因子分解を確認した。全係数の再生成SHA256は `14b9d5030ad8ce3f939752e137689c7ca6baf4d1370ed3251c5946a1e96a3540`。全完全性・K₂性は本文の証明に依存し、計算だけから結論しない。

`python3 code/verify_elliptic_reduction.py` は整数・有理数・有限体演算でPASS。Hesse曲線X³+Y³+Z³−6XYZ=0からV²W=U³−864UW²−5616W³への射影変換について、行列式42336、方程式の恒等式の倍率84672、逆変換と原点の一致、点(1:2:3)の像P=(-8,-28)を確認した。判別式は2¹²3⁹7³。良い還元5で点数9・Pの位数9、良い還元17で点数21・Pの位数21を全列挙と加法公式で確認した。無限位数性は、もしPがtorsionなら位数9の有理点が存在し、17での単射性に反するという数学的証明による。

`python3 code/verify_sklyanin_cubic_certificate.py` は、S(1,2,3)の有限語空間を関係の全挿入で割り、有理数上でPASS。Aの次数0–4の次元は1,3,6,10,15、双対Eの次数0–4は13310、Frobenius対合の階数は1331。文献の正規化g=57y³+52yxz−19xyz−78x³を使い、次数4の交換子から次数3の中心が一次元（10未知数・42式・rank9）であることとg≠0を確認した。全中心やgの全次数正則性の認識はこの有限計算の結論ではない。

同スクリプトは右Koszul微分dと、h₁の90未知数・200式・rank73、h₂の10未知数・76式・rank10の線型系を解いた。非零行列成分数はd,h₁,h₂で15,14,1、係数次数は1,2,3。dh₁+h₁d=gI、h₁²+dh₂+h₂d=0、高次の零恒等式、8×8のD(z)²=gzI、各15非零成分を持つ4×4行列P,QのPQ=QP=gIを厳密に検証した。選んだh₂は商A/(g)でも非零で、h₁²の六成分もgA₁で割って非零であることを確認した。別のh₁の選択でも第二補正が必須だとは主張しない。必要な語空間は次数4までであり、有限の非可換Gröbner基底を仮定しない。完全行列は `--certificate-json build/sklyanin-cubic-certificate.json` で再生成でき、SHA256は `ec890a1ac6785b5a77072821553e9d05c6f0436917db840245eaacbaf1d969d5`。

`python3 code/verify_indexed_klein_certificate.py` はQQ・F₁₀₀₉・F₁₂₆₁₉の厳密演算でPASS。QQでAの次数0–5の次元1,4,10,20,35,56、双対146410と全Frobenius対合、中心四次族の文字次元3,2,0,0と選んだ四式の全交換子を確認した。F₁₀₀₉で各始点のAの次数0–14がbinom(n+3,3)、双対が146410、四中心商の次数0–13が1,4,10,20,31,40,44,40,31,20,10,4,1,0であることを確認した。NumPyの整数演算を法1009で用い、浮動小数点は使わない。商空間再帰が関係イデアルの全挿入を尽くすことは別途論理監査した。

同スクリプトはWとWᵀの6×4評価行列の点スキームを独立に全列挙し、F₁₂₆₁₉でいずれも相異なる20点と確認した。正逆kernel、奇配置の20点、三点非共線、48個の四点平面、内在的な四点frame、射影写像の全候補を検査し、X₀,X₁,X₃の写像数行列diag(4,4,4)を得た。有限体の非同型から標数零へ移る根拠は本文のEN・固有性の証明であり、数値観察だけではない。全中心係数と検査結果を `--certificate-json build/indexed-klein-certificate.json` で再生成でき、SHA256は `dc6be01c1d38bdd1c117647289878b102be387d16eb2b79b68c8a2a4569cbce0`。使用版はSymPy 1.14.0、NumPy 2.3.5。

`python3 code/verify_klein_family.py --certificate-json build/klein-family-certificate.json` を通し実行し、約205秒でPASSした。Q(t)上のA≤5は全四始点で1,4,10,20,35,56、双対≤5は146410、全Frobenius対合は14641。四次中心の文字次元3,2,0,0と五基底を構成し、四つの選択断面の全交換子とt=2での特殊化を厳密確認した。四断面の係数の分子・分母次数は高々7、分母の既約因子は9個で全て2で非零。全係数JSONのSHA256は `a1ca8897669ac2fbc8b885e551e73a2fe83e8c0d7f3bc7dea80c42e907db4a2a`。既存一点の証明書JSONとの全四中心の一致も別途確認した。

同コードは256×64の軌道接行列を有理数上で構成し、rank61、族の微分列を加えたrank62、四文字ブロックのrank13,16,16,16を確認した。明示conormalが全64列を消し、族の微分では9487/15664となることも検査した。コードの全添字・核の正規化・特殊化・Frobeniusのassertを別のAIが読解した。浮動小数点は用いず、Q(t)上のA≤14や全bar14行列の実行ではない。

`python3 code/verify_klein_boundary.py --certificate-json build/klein-boundary-certificate.json` を通し実行し、約39秒でPASSした。四非Koszul点の全始点のA≤7、E≤5、全Frobenius対合、四次中心、t=1/2の両Koszul複体の内部次数1–7の全微分の二乗零・rank・ホモロジーをQQ上で確認した。EのTor₆,₇の次元6は本文の有限Koszul基準による数学的帰結である。二有理点709/588,123/196で中心性をQQ上、C≤13の標準列をF₁₀₀₉上で認証した。

同コードは二次因子f₂と四次因子f₄のQQ既約性、素数、剰余根、入力分母の非消滅を検査し、(p,t)=(1009,460),(1013,336)で全縮約を有限体へ移してから関係基底を選び直した。全始点のA≤5、E≤5とFrobenius、中心次元3,2,0,0、C≤13の標準列を確認した。全複素根のAS性は本文 `ccs-arithmetic-boundary` による。数体上の次数13までの全語商や、有限体上のA≤14を実行したとはしない。全結果・中心係数JSONのSHA256は `68cec9b5c7f3ecade5855ab722e61d0a38f17ee1de2604be1d46d48b78ca47c0`。

`python3 code/verify_klein_collision_period.py --certificate-json build/klein-collision-period-certificate.json` を通し実行し、約1秒でPASSした。QQ上の補完交換恒等式・全四位置の周期2同型・接作用rank61と微分追加62、conormal値6347068/1017825を確認した。F₉₉₄₁上の関係rank6、全四射影チャートの消去による20点、正逆kernel、三点非共線・五点非共面、48四点平面、内在的四点frame、射影写像数行列diag(4,4)を検査した。証明書のSHA256は `96caf0fb069e2a5f9be632eeda8683fe00d9cd6b4e32c7654e61c54ea9ce038b`。

`python3 code/verify_klein_first_order.py` を通し実行し、約1.5秒でPASSした。四つの非Koszul有理点についてF₁₀₀₉[ε]/(ε²)上でt=a+εと置き、特殊化後に選んだ六関係とその微分から全語商を次数7まで構成した。次数6以下では残余一次ブロックが零、次数7では指定始点の二文字成分が各rank3となる。非零小行列式も証明書に含む。残余rank6から六つの単純torsion因子を得る部分は本文のDVR補題に基づく。証明書SHA256は `d91bc25e0d52e8186253150f3fa96c902c95c6e5be68cfa4a845c37d6f6cc7ba`。

`python3 code/verify_klein_obstruction_growth.py --certificate-json build/klein-obstruction-growth-certificate.json` の既定範囲（内部次数8）を通し実行し、43.05秒でPASSした。QQ上でA≤8、E≤5と全Frobenius対合、右Koszul複体の全始点・全文字成分のd²=0とrankを確認した。次数8のAの行次元は167,182,182,167、H₂の次元は2,0,17,2、H₃は0,7,0,0、H₄はすべて零である。証明書SHA256は `84e2c8197345a9418a7e5ce77104135b7f1262ecd4895d58ffea3bec39d8e4a2`。

同じ有理語商とKoszul微分のルーチンを用い、内部次数9,10も全始点で厳密計算した。Aの次元は次数9で260,270,260,244、次数10で388,388,388,388。H₂はそれぞれ8,2,32,16および8,0,28,28、H₃は0,20,0,0および4,46,10,8であり、H₄は零だった。この計算は作業用プログラムで商の構成約114秒、全rankを含め約340秒を要した。最終検証スクリプトの `--maximum 9` / `--maximum 10` は同じ表を再生成する選択肢として備えているが、その最終スクリプトを次数10まで再実行したとはしていない。再現に作業用チェックポイントは不要である。

`python3 code/verify_klein_obstruction_cycles.py --certificate-json build/klein-obstruction-cycles-certificate.json` を作業用チェックポイントを使わず通し実行し、116.79秒でPASSした（SymPy 1.14.0）。全計算はQQ上である。t=1/2のH₂の内部次数7の六代表の文字次元は0,3,0,3、整数代表の非零支持数は24,13,10,22,12,12。右一次作用は24次元から17次元への全射で、標的の文字次元は2,6,3,6、核は7次元である。A側Koszul複体≤8、E側≤7、他の三非Koszul点の両複体≤7も検査した。反転対合の16本の随伴式、全項の非退化性、文字1,3の各3×3ホモロジー対合を確認した。全代表・対合を含む約307KBのJSONは再生成物で、SHA256は `cdceda10e82b9a8a98ae8bd318ffb805f2dcaeafe8b70a36476a2fb5bd3f9c11`。

内部次数9への右一次作用も作業用プログラムでQQ計算し、始点0,1,2,3で像のrankは4,0,28,8、新規生成元数は4,2,4,8だった。この次数9の右作用は最終cycles検証スクリプトの範囲には含めていない。

自由cornerの検証 `python3 code/verify_klein_free_corner.py --certificate-json build/klein-free-corner-certificate.json` は五点全体で8.057秒、PASS。四つの二次数体と第五点の四次数体上で、矢射影、関係像rank、16×24ブロック行列rank12、四つの自由生成語1200,1210,1300,1310を確認した。各指定評価行列の射影全層のGröbner計算も含む。証明書SHA256は `260940fb78f98c86a5c63035ab712243a9706b31ce5025cf7a80ec7b06b80fdc`。全次数の自由性は `kod-free-corner` のブロック理想の証明による。

`python3 code/verify_klein_rank_locus.py --certificate-json build/klein-rank-locus-certificate.json` は3.46秒でPASS、別担当による再実行も4.01秒で同一証明書を得た。Q(t)上の構造恒等式、十二候補×射影四層、各80個の三次小行列式と表示イデアルの双方向包含、rankがちょうど2であることを検査。SHA256は `6ac84e2be159fa38a7b827235242f8b9a68cb7c07d254eff009a0128c128c606`。support分類・Plücker比較・分母の非消滅・全射影層の網羅性を複数のAIが独立読解した。

`python3 code/verify_klein_early_obstruction.py --certificate-json build/klein-early-obstruction-certificate.json` は既定内部次数6まで7.240秒でPASS。QQ上でA/Eの全四始点次元、14641 Frobenius対合、両Koszul複体の全微分と二乗零、中心の文字次元(2,2,0,0)、次数4のH₂=1と次数6のH₃=10を確認。F₁₀₀₉の一次計算で各60→80表示の特殊rank44とnormal rank1、非零witness(254,17,969,357)を確認。SHA256は `7afb5248cfe9c63fa89d45437d4afad1c9e2f6fd1a9f4c078be60cef`。DVR分解・相対bar模型・TorとExtの添字は本文の既存補題への適用を独立読解した。

`python3 code/verify_klein_boundary_invariants.py --certificate-json build/klein-boundary-invariants-certificate.json` は0.795秒でPASS。全ε置換と文字次数を利用した最適化の双方で、四点のIと全256勾配成分が一致する。非単項基底変更（χ=210）でI,G,C,JのGL共変性、scalar倍、二歩移動の転置、E₄双対線とW/Wᵀの一致をQQ検査。mod1009でI=(394,444,448,668)が非零、J=(544,435,880,332)が相異なる。SHA256は `028e163f9f2f49d5d27219c05d5dfebe14c78e54f7be96156ad32cd36ff53c48`。

一般rankからのfreecorner補題、五点の指数増大・中心上非有限性・左右非Noether性、相互shift非同型性、左自由rank11のcorner誘導による通常有限次元加群の完全充満忠実埋込みについて、複数のAIが独立に証明を読解した。一次元矢を可逆化せず、中心と体拡大の交換を仮定せず、Noether性の否定には商とcornerを用いる。有限次元加群の埋込みをAS代数の有限分類の否定へ結び付けていない。

変更のない既存の計算コードは記載済みの検証結果を保持し、全コードを今回一括再実行したとはしない。新しい認証の実行範囲も個別に記す。有限計算、全次数の数学的証明、形式証明器による確認を区別する。

同じ第五点verifierを `--maximum 7 --certificate-json build/klein-early-obstruction-degree7-certificate.json` でも通し実行し、57.507秒でPASSした。全始点のA₇=260、A側H₂=32・H₃=16、対応するE側ホモロジーと一次計算を含む。証明書SHA256は `c4855bfe889b12f7a8a2f41a4208db116a38f75e8b011fcd48f67b2bdee17002`。

## 逐次正規列・四重直線持上げ・三成分障害の厳密検算

全Ore表示と同型分類の新しい3本をrootと独立担当が実行し、全てPASSした。`verify_fourfold_nonsymmetric_forms.py` は量子導分・制限付きJordan導分、二次中心、内的導分の消去と曲率、商座標、量子同型式・indexed shear・Jordan写像の有限多項式恒等式を検査する。`verify_fourfold_symmetric_classification.py` は全母数での4+20重なり、双対直交性、146410と全最高次数対合、偶奇二位置の一周期化、商の関係rank8、正規対係数、同型式を検査した。canonical証明書SHA256は `c302fee66494d1c258637199d85d0f4fe8ce8a8fda1428391f13ace4b0400da2`。`verify_fourfold_commutative_forms.py` は交換導分の五minor、階数2の局所化恒等式、4重なり、曲率shear、3点chart、κの同型式を検査した。canonical証明書SHA256は `38360a8f11c61fd291c38ec2bc7396f4554585c46f332a3ce346d92fef59ec02`。後二者は `--certificate-json build/<任意名>.json` で証明書を再生成できる。全次数のAS性・任意同型の尽くし上げは本文の証明による。

既存の有限Frobeniusの階数、普遍PBW、持上げ同型の3本も独立担当が今回再実行し、全てPASSした。既に記録したrootの実測時間は順に0.035秒、2.461秒、0.080秒で、今回も独立実行の認証値と一致した。最初の2本は整列・圧縮JSONから計算するcanonical証明書SHA256、同型分類コードはJSON内の `source_sha256` に記すコード本体のSHA256であり、両者を区別する。実ファイルを読み戻してハッシュ対象を照合した。下表の同型分類以外のハッシュはcanonical証明書SHA256である。

既存の二変数剛性と正規双対射影については、rootの実測0.489秒、0.284秒のPASSと独立実行との証明書一致を保持する。逐次正規認識・横断持上げ・三成分障害も既確認の証明書を保持し、全てを今回一括再実行したとは扱わない。全計算は有理数または明記した多項式・Laurent係数環上で行い、浮動小数点rankを使わない。

| 再現コマンド | 主な確認範囲 | SHA256（同型分類のみコード本体） |
| --- | --- | --- |
| `python3 code/verify_fourfold_dual_frobenius.py --certificate-json build/fourfold-dual-frobenius-certificate.json` | 任意隣接母数での双対直交関係・全12重なり、ηの幅1正規性、混合対合行列式、零積枝の階数不等式、QQ[d]上の146410模型・全最高次数対合・ηの左右乗法rank(1,2,1,0,0) | `cb405cea59efb45f3b1a4e0782c8f017cef654f4e0b57e9ee1b361be10f79eca` |
| `python3 code/verify_fourfold_frobenius_pbw.py --certificate-json build/fourfold-frobenius-pbw-certificate.json` | 32独立係数の普遍書換え、48三次関係context・44単元pivot・20標準語・20×4残余行列、量子q=0/一般q・Jordan・反交換交代曲率、素朴非定常曲率の三次次元18 | `779e5faf01e59c733fb10407f3531b08e88a9a77f1bb5c30b95322c79c8ad6c3` |
| `python3 code/verify_fourfold_lift_isomorphisms.py --output build/fourfold-lift-isomorphisms-certificate.json` | 偶奇二位置の一周期化・切断像、一般の混合内的導分と曲率補正後の全六関係、graded模型の四重なり、左点集合の行列式、shear rank4、対角/反対角の変換式と不変量[d²:η²] | コード本体 `9934a316d66f7e2700910bbb1e0ee1c31bf1b7362bc66ce16b22eedd5a1245ba` |
| `python3 code/verify_fourfold_binary_rigidity.py --certificate-json build/fourfold-binary-rigidity-certificate.json` | 全9射影chartのbinary挿入行列、量子型・Jordan型の隣接係数式、q=±1の曲率恒等式、QQ[d,c]上の交代AS族の両parityで4+20重なり・全10最高次数対合・直交性・正規化・最終商 | `98673cd21c410e9a2f0fc280ff54bd9c955d95471b4aa5217efd05cd84f2b79c` |
| `python3 code/verify_fourfold_dual_normal_obstruction.py --certificate-json build/fourfold-dual-normal-obstruction-certificate.json` | 双対関係の直交性と射影、符号変換、重根を含む正規二次商の階数、汎函数制限の全階数層、非正規な一切断が有限次元となる対照例 | `a31f1da5e85c686adee981f963ebe877fea56a6ae2a357f41c690470b0920439` |
| `python3 code/verify_sequential_normal_recognition.py --certificate-json build/sequential-normal-recognition-certificate.json` | QQ[λ]上の4+20重なり、全Frobenius対合、正規化とpencil非正規性、独立な全テンソル商A/B/C≤4・E≤5、混合rank19、全8非被約graph chart、既知Heisenberg例と双対零化子、普遍Jordan逆双対列、(d,c)=(1,1),(2,1),(2,2),(5,1),(5,3),(5,5)の正規切断と双対Hilbert式 | `e2f126f380ac021a9f7ebf12fca156731f5b9bb46facfb8da2fa85fbe087cb75` |
| `python3 code/verify_fourfold_normal_lifts.py --certificate-json build/fourfold-normal-lifts-certificate.json` | 四重直線graph、Picard作用、二段シフト同型域の消去と二平面の和の一致、普遍三次障害、対角上の双対Frobenius、全横断chartの普遍minorとshuffle/曲率式、binary intertwiner階数、非横断例の座標変換 | `3f3a581277a8d28ef42b67578597d5dfe0b6f51998d079545d0c2da3caa97c4c` |
| `python3 code/verify_unbalanced_cycle_obstructions.py --certificate-json build/unbalanced-cycle-obstructions-certificate.json` | 正規化の積・graphとminor rank19/20、全挿入行列と独立な語同値による商、次数≤5の右Koszul微分とd²=0・rank、明示cycleと検出汎函数、Laurent環上の普遍非境界cycleとgraph変換 | `c7ad3b4e2e695cae77f2371abf3b3826128f0ba898c81d51053b699cb9f4e93f` |

全候補に対するFrobenius階数定理、全次数の正則性・Koszul性・AS性、Picard作用からの必要性、任意indexed同型を尽くす分類は本文の証明による。有限計算の一致や有限個の母数点から外挿していない。JSONは再生成物でありGitでは追跡しない。同型分類JSONの実行時間は実行ごとに変わるため、そのJSON全体の固定ハッシュは認証値として用いない。

## 組版と編集環境

日本語LuaLaTeXとBibTeXをlatexmkから実行する。組版環境はLuaHBTeX 1.18.0、LaTeX 2024-11-01 patch 2、対応するLuaTeX-ja、HaranoAjiフォントで確認した。この実行環境のシステムTeXにはformat・日本語パッケージ・一部のfont mapが欠けていたため、既存のTeX Liveパッケージとkernelに対応するLuaTeX-jaを作業用環境で補い、相対cacheを使ってlatexmkを完走した。通常のLuaTeX-jaを含む整合したTeX Live/MacTeXで再生成する。環境固有のformat・cache・ラッパーは研究ソースに含めない。

一導分の剛性・曲率を含む標準形・全持上げの分類表を含む現行原稿は343頁。latexmkによる日本語LuaLaTeX組版が終了コード0で完了し、最終ログに未定義参照・引用、LaTeX/Package警告、overfull/underfull、欠落文字、重複定義がないことを確認した。249・251・253・254・259・260頁を画像で目視し、Euler補正排除、全indexed剛性、二つの全曲率標準形表、全持上げの六行分類表、有限計算とscopeが欠けずに表示されることを確認した。既存本文の有効な数学内容と証明は保持している。全頁の目視検査や既存全コードの一括再実行は行っていない。

TeXソース72本・input71個・root指定71個、重複なしlabel836個、参照1391箇所、Bib全59キー中の使用57キー・引用出現171件を静的に確認した。全inputと参照、README・AGENTS・papers/README・research内のMarkdownローカルリンク141件、Python68本の構文、VS Code設定JSON2本と入力JSON3本、git diff --checkおよび新規6ファイルの空白検査が正常である。全157対象の検査前後で内容変更はなく、未定義参照・引用、欠落リンクは零。外部リンクの網羅的な到達検査はしていない。

PDF・SyncTeX・中間ファイルはbuild/に出力し、Git追跡対象外である。VS Code設定は静的な確認対象であり、エディタUIを実操作して検証したとは扱わない。

## 未実施・未解決

- 四重直線の全候補では、正規性不要の有限Frobenius認識、純二変数関係と三次次元による認識、局所閉性、AS持上げ存在iffδ一定、全AS持上げの一周期化と逐次Ore表示が証明済みである。一導分の全曲率軌道、全indexed剛性と表示間の重複を決定し、商を忘れた全持上げの同型分類を完成した。一般四次元候補への有限認識の拡張、判定幅の最適性、各同型類での指定商のfiber・退化・moduli stackは未解決である。正式な形式証明と新規性の確定は未実施である。

- 同補完曲線と二変数族の全AS locus、二変数族の右Koszul最適cutoff7、二つのAS基本開上の任意基底変更後の分解、非AS locus全域の指数増大は証明済み。共通数値類の下では全二次完全交叉の曲線型を非被約も含めて一様に認証し、次数保存も有限条件化した。逐次正規二族・必要な捩り・被約枝の次数保存が全ambient候補で存在すること、次数不保存の束列でKoszulとなる範囲の特徴付け、最小周期4枝の高次認識、全同型分離は未解決。全代数的パラメータでの中心有限性・全中心表示・一般の非PI性、一般次元の全対象被覆も残る。一般incidence算法の全実装、新規性の最終確認、人間による独立査読、形式証明は未実施。

本ファイルは検証の現在地を記す。main反映とresearch-hub更新の成否は、それぞれ実際のリモート内容で確認する。
