# 検証範囲

2026-12-15 / v0.128

## PI 次数、中心、通常表示の個数

[第三稿](../papers/fo-domains.tex) の補題5.2–5.4で、局所化の単射性、跡に関する双対基底が与える中心への射影、節点での位相とテータ関数の Fourier 台、異なる剰余類での初項の分離、共通分母を払った中心元の持ち上げを確認した。定理5.1では全格子と次数和零の格子を分ける。命題6.2では中心正規化による商の対称性、局所化したオーダーの射影加群の跡イデアル、正規化跡を使った内部導分の貼り合わせを点検した。補題6.3は各次数で形式的に中心を持ち上げる。定理6.1で得るのは級数と正規 Gorenstein 性で、滑らかな全曲線の中心の生成元と関係式の決定は含まない。

`python -B code/verify_fo_center.py`（SymPy 1.14.0）で $2\le n\le32$ の323組の偏極行列と二つの Smith 標準形を検査した。さらに $1\le D\le12$、$D^n\le20000$ の482組、748340ベクトルで根基、Veronese への制限と中心の分子を全列挙と照合した。mft-pi の反転公式は $2\le m\le32,\ 1\le d\le32$ の992組で $T=(1/d,0)$ の全ての $m$ 分点の位数と比較した。これらは有限範囲での独立計算である。

主稿1140頁と第三稿44頁を組版し、全四稿についてラベル・内部参照、SyncTeX 圧縮整合と各入口の相対ファイルリンクを検査した。主稿には旧字体命令の警告が一件残る。

## 全ての楕円代数での Noether 性と整域性

[第三稿](../papers/fo-domains.tex) の定理3.9、3.11、4.1、系4.2と主稿の共有本文を点検した。長い周期では fogn-local の五条件と全定数の同時平行移動、先頭の一の消去、中心元を作る二つの周期の区別、各次数での持ち上げを確認した。短周期の補題3.7では第一座標の二点の和と二つの除法で同じ子が得られること、命題3.8では交換の差の濾過次数と周期の両端での評価を独立に再点検した。位数一は CKS18 の有限位数の捩りを使う。

臨界性の非捩れ点への移行には旗の族と最高対合も特殊化する。指定した一元の非零性を保ってから付加する関係の各次数での余核を比較した。$Z=0$ が Chen–Liu とは独立な整域性の証明を与える。周期積ではパラメータの各方向の降下、交叉数と多項式環の次元、周期をもつ経路代数の各頂点での双対複体を確認した。

主稿1133頁、第三稿37頁を組版。全四稿でラベルと内部参照、SyncTeX 圧縮整合、資料間の相対ファイルリンクを確認した。主稿に既存の旧字体命令警告が一件残る。査読・形式検証は未実施。

## 対称積型の全点と一般の正則元

[第三稿](../papers/fo-domains.tex) と主稿の共有本文を点検した。focrit-filtration の左右の積、fosd-sym の次元、fosd-kernel の捩れ点で残る項と先頭項の積を照合した。fosn-commute は長さ $d$ の交換と $D$ 周期の生成空間の同一視を分ける。fosn-span では二つの因子の降下と線型包の次元、fosn-free では余りの基底と Hilbert 級数を点検した。foss-graph は正標数での上からの評価のみを使い、foss-valuation は各次数でイデアルの縮約が直和因子となることから持ち上げる。fosn-critical の捩れ点では中心上の自由性と重複度一、非捩れ点では積の下界を使う。focrit-chen の外部入力は [一次資料](LITERATURE.md) に記した。数学的な点検であり形式検証ではない。

主稿1121頁と第三稿25頁を LuaLaTeX で組版した。第一稿・第二稿も含め SyncTeX の圧縮整合、各原稿内のラベル重複・未定義参照、現行資料の相対ファイルリンクを検査した。主稿には従来の旧字体命令警告が残る。

## 成分定理と一般点からの復元

- [第二稿](../papers/fo-components.tex) の階数条件、二次までの交換、接錐に対する平行移動、拡大 Rees 環での一意性、節点の展開、重みと一次微分、四変数の別計算、一辺の安定化群、一般点の復元と GIT 商を論理点検した。複数の AI による独立検算を含む。先頭の一を繰り返し除く際の平行移動と、方向の移送先の存在仮定を明記した。専門家査読、形式証明、文献上の新規性の確定は未了。
- `python -B code/verify_fo_poisson_weights.py` で $3\le n\le32$ の292組につき節点の行列と二次の全非零寄与重みを厳密検算し、四変数の Jacobi 写像の六列を確認した。任意次元の証明は [本文](../papers/sections/fo-poisson.tex) による。
- LuaLaTeX で第二稿23頁、主稿1102頁を組版し、SyncTeX、第二稿の表題・節点・成分・復元・文献の抜粋、主稿637・641・650頁の表示を確認。第二稿37ラベル80参照、主稿2227ラベル5722参照に重複定義、未解決参照なし。主稿に既存のフォント命令の警告一件。

## 全パラメータの正則性と通常の Calabi–Yau 性

- [独立稿](../papers/fo-regularity.tex) の四つの準周期則、留数、反転と Yang–Baxter 恒等式、多変数での対角極の消去、先頭の一の除去、評価と除法の移動量を点検。$n\tau=0$ の極限と $n\tau\ne0$ の二つの子を区別した。$2n\tau=0$ では三次融合行列の階数を特殊化しない。三次からの核の持上げ、Tor の帰納、最高層への左乗法、左右の対合の比較と双加群分解の符号を複数の AI が独立に再計算。[主稿への追加](../papers/sections/fo-calabi-yau.tex) も同じ次数規約である。専門家査読・形式証明・新規性確定は未了。
- `OPENBLAS_NUM_THREADS=1 python -B code/check_fo_kernel.py`（NumPy）で $2\le n\le7$ の互いに素な17組につき移動則、反転、Yang–Baxter 式を点検。二次・三次は各組4点、計68例で数値検算した。有限精度の補助検査であり証明には使わない。
- repo ルートの latexmk で独立稿14頁と主稿1085頁を組版し、SyncTeX、独立稿全頁と主稿600–602頁の表示を確認。各原稿内でラベル30・2197、参照44・5641に重複定義や未解決参照なし。主稿に従来のフォント命令の警告が一件ある。

## 分数上の完全性と片側の判定

- [ftr-split、ftr-cert、ftr-test、ftr-main](../papers/sections/fraction-transfer.tex) で有限左斜体次元を持つ核の双対、平坦な右加群からのExt、直和因子、充満冪等元を確認。列ごとの純テンソル分母の側、グラフでの消去、共通倍元の検証、可構成集合の共通点と打切りの停止を点検した。必要な集合に全幅の積や分数環の存在の判定を含めていない。
- [ost-main、ost-one、ost-gb、ost-local](../papers/sections/one-sided-test.tex) では反対側の飽和を使わない証明、斜体係数での先頭項の消去の順序、右補助環上の表示、核と像の検査、有限の分岐と停止を点検した。型ごとの探索法であり、一般の打切りの数値計算、Gröbner計算の実装や全被覆は行っていない。
- ost-size の二重複体の最高次数、極小分解と増大次数、ost-point の重みと次数の比、最高Torと有限切断の双対、ost-clifford の各頂点の剰余別の下限を確認。ost-simple の特殊化での小行列式、ost-elliptic の非零中心指標での線型分解と行列式、零指標での二つの零因子の台、ost-limit のテンソル積の整域性と組成列を点検した。[Waltonの一次資料](LITERATURE.md) は有限次元表現の既知結果の確認に使用。複数のAIによる独立検討を含む。形式証明、専門家査読、新規性の確認は未了。

v0.123は原稿の更新中に組版が中断し参照が安定しなかったため、更新後にルートから `latexmk -g papers/as-decidability.tex` で再実行し1084頁に組版した。4–5、506–515、1084頁の表示、SyncTeXの圧縮整合性、279 TeXファイル・2194ラベルと参照、変更Markdownのローカルリンクを確認。最終ログは既存の旧字体コマンドの警告のみ。

## 濾過と分数斜体の拡大次数

- [ffr-grade、ffr-expand](../papers/sections/filtered-fractions.tex) で、左右の斜体次元、斉次な先頭項の有限比較、単項式商の有限濾過、双対複体の像の厳密性、二重の双対の濾過の向きと自然性を点検した。ffr-diagonal、ffr-coker は相対barの各項の有限性、双対での捩りと符号、隅の充満性、第三段とそれ以降で異なる消滅の根拠を確認。
- ffr-finite の下降列が真に減ること、右乗法で増分を数える層が重ならないこと、反対の左乗法に使う分母の側と不等式の指数を確認した。ffr-main の初回の単射、両端の延長、欠損一で加える核、ffr-chart の重み付き順序、ffr-weyl の可換部分体とトレースを点検した。他のAIによる独立検討も利用。査読・形式証明・新規性確認とは区別する。
- [計算](../code/fraction_cutoff.py) を標準ライブラリで実行。次元4から20の68組で標準閉路の累積次元の前進差分、拡大次数の不等式が初めて成立する二冪、全ての許容段での上界、170組の直和の個数を検算。$L=1$ で $n_0$ は次元4,5,6,10の順に $2^{20},2^{28},2^{38},2^{78}$。追加の消滅や全幅の仮定自体を検査するプログラムではない。

v0.122はルートの `latexmk papers/as-decidability.tex` で1075頁に組版。4–5、501–506頁の表示、SyncTeXの圧縮整合性、277 TeXファイル・2175ラベルと参照、変更Markdownのローカルリンクを確認。最終ログは既存の旧字体コマンドの警告のみ。以前の1063頁の検証記録の版番号を当該版に修正。

## 上端の積と初回の打切り

- [tpw-product、tpw-growth、tpw-five](../papers/sections/top-products.tex) について、非負の幅、添字と定義域の移動、barの二つの連結写像、最高の生成元への微分、積の右からの反復、Betti数の異なる欠損の加算を確認。[有限比較](../code/finite_propagation.py) の336組のうち五次元24組では第四段以上の仮定を使わない幅とも比較。
- [fct-survive、fct-four、fct-local、fct-expand、fct-main](../papers/sections/fraction-cutoff.tex) で、両側飽和と平坦局所化、斜体を係数とする変数部分環のOre性、濾過を持ち上げた自由分解と双対、分母を払う側、各座標の射影不等式、分数の逆と増分、初回未満で使う経路の長さと上界の定数を点検した。五以上での証明の独立した他のAIによる点検を含む。劣指数増大への拡張では負次数の消滅の入力を ds-outer に替え、四次元では二つの部分複体の和の第一ホモロジーを別に加えた。
- [上界の計算](../code/fraction_cutoff.py) で次元4から20の68組の整数上界と170組の二冪の長さの直和の個数、残りの次元を検算。$L=1$ で $N(4,1)=2^{87}, N(5,1)=2^{123}$。打切りまでのbarを実行したものではない。fct-chart では順序単項式の従属から箱の境界への縮小、平坦極限の商による標準性、分母の幅と可換例の表示を確認。全候補被覆、専門家査読、形式証明、新規性確定は未了。

v0.121は日本語TeX環境を設定してルートの `latexmk -g papers/as-decidability.tex` で1070頁に組版。4–5、494–501頁の表示、SyncTeXの圧縮整合性、276 TeXファイル・2165ラベルと参照、変更Markdownのローカルリンクを確認。最終ログの警告は既存の旧字体コマンドのみ。

## 初回幅からの比較と上端での単射

- [fp-square、fp-cycle](../papers/sections/finite-propagation.tex) の長完全列、生成幅による核の下界、指定した生成元のsocleの行先、同じ幅での奇数から偶数への移動、閉路を除いた道の長さと中央二項係数を点検した。初稿では一頂点を飛び越えた後の再訪までの幅を一つ少なく数えた。奇数の道の一箇所だけを変える証明に置き換えた。
- 同節の fp-drop、fp-long で厚みを変える前後の平坦性の使用箇所、外積生成元の係数、長さ濾過での右作用、補正の個数と途中で必要な幅を確認した。fp-height、fp-test、fp-semi では実際の捩れと切れ目の商の捩れが一致する幅、曲線の選択、半素性の全点仮定、量化する元を含む可算被覆を点検した。
- fp-growth、fp-low、fp-four、fp-five では経路商への写像の核、可変な定義域での二次関係、次数負一での共通左倍、初回での単射と最大幅の成分の保存、Euler標数とBetti数の段を確認した。独立した他のAIによる提案・検討を含む。専門家査読、形式証明、新規性確定は未了。
- [比較幅の計算](../code/finite_propagation.py) を標準ライブラリで実行。次元3から16の336組で反復回数の最小性、整数指数の消滅、幅の閉じた式、共通左倍の次元不等式を検算。入力例の次数一は模型であり、普遍族のSegre次数の計算は未実施。初回幅の上界を計算するものではない。

v0.120はルートの `latexmk papers/as-decidability.tex` で1063頁に組版。4–5、486–494頁の表示、SyncTeXの圧縮整合性、274 TeXファイル・2154ラベルと参照、変更Markdownのローカルリンクを確認。最終ログの警告は既存の旧字体コマンドのみ。

## 持上げの個数と欠損の区間

- [lp-width、lp-gap、lp-high](../papers/sections/lifted-pairs.tex) で、最小半自由分解を濾過した第一頁、全頁を通じた出る階数、持上げの像の消滅、二回の区間の短縮、最高段のsocleを確認。第二段と第三段を省いた有限性の判定には有界欠損とEuler標数の条件を使う。
- 同節の lp-growth、lp-standard、lp-every、lp-four は、高い欠損の終点を選んだ後の最小幅、閉路上の二つの選択、段の間の上界、最大欠損の有無に応じた論法を点検。Betti数と経路次元を区別した。
- [ri-interval、ri-five、ri-search](../papers/sections/rank-intersection.tex) で係数変更による一段の移動、両側の作用、自己Torに移せる最後の段とEuler標数、二段以上の標準切断、可算被覆の有限化を確認。独立した他のAIによる提案・点検を含む。原稿上の証明の検討であり、全対象での仮定の成立、専門家査読、形式証明、新規性の確定は未了。指定された列の有限検査幅の数値計算はしていない。

v0.119はルートの `latexmk papers/as-decidability.tex` で1055頁に組版。4–5、423–426、485–486頁の表示、SyncTeXの圧縮整合性、273 TeXファイル・2141ラベルと参照、変更Markdownのローカルリンクを確認。最終ログの警告は既存の旧字体コマンドのみ。

## 分数階数からの交叉と特殊化

- [ri-rank、ri-pivot、ri-euler](../papers/sections/rank-intersection.tex) で頂点を揃える経路、単射と分母、幅で制限した核の逆像、行と列の射影、最小分解を剰余体へ移す際の第一ホモロジー、第四Torで使う最初の関係と幅四の交わり、一次の経路の積の次元を確認。他のAIによる提案と独立点検を含む。ds-three で核と余核を使う圏に下限と射の次数を明記した。
- 探索時の幅三の下界の係数の読み違いを訂正した。$j=1$ で $G_1$ の係数は $15-5=10$。三次までの単調性には第一微分の核の幅二から三への増大も用いた。探索中の補助式で共通項を消し過ぎた箇所を訂正し、最終証明書にはその補助式を含めていない。
- [ri-four、ri-special](../papers/sections/rank-intersection.tex) は距離四までの還元、片側の第二生成幅の消滅、左右の第一生成幅が正であること、残る五つの不等式と一次式の積の順序を点検。[整数証明書](../code/verify_rank_intersection.py) は標準ライブラリのみ。五次元で85項、六次元で70項の正の重みを付け、両側の単位ベクトルで各90係数を整数で評価した。最大は順に $-20,-24$。探索用の浮動小数点の結果は証明に用いていない。一般次元の全点への適用、専門家査読、形式証明、新規性の確定は未了。

v0.118はルートの `latexmk papers/as-decidability.tex` で1050頁に組版。4–5、478–481頁の表示、SyncTeXの圧縮整合性、272 TeXファイル・2130ラベルと参照、変更Markdownのローカルリンクを確認。最終ログの警告は既存の旧字体コマンドのみ。直前の二つの検算も再実行した。

## 複数頂点の初回と両側の生成元

- [sj-short、sj-period、sj-test](../papers/sections/simultaneous-jumps.tex) の初回の一つ先までの捩れ指数、最小指数の境目、第四段の微分の核の除去、左右の積の核、中央が一次元の場合の支持の一致、射影後のサイクルと境界、三つの整数等式、四次の両端の階数を点検。第三段の初回以外の項や射影で捨てた項を複体の直和因子と仮定しない。低幅の三次関係と射影複体の構成には他のAIの検討を含む。
- [ds-both、ds-five](../papers/sections/derived-specialization.tex) は、第一微分の各側の生成幅、経路を挟む長さ、頂点の一致、自由表示からの商および初回の位置を確認。左右の生成幅を同時に選ぶ議論には他のAIの検討を含む。五次元での初回の帰結には半素性、欠損二以下、一般点での正則性が必要である。
- [検算](../code/verify_simultaneous_jumps.py) を実施。射影後の三つの等式を記号計算で解き、長さ4から512の真の区間の係数とEuler標数を照合。初稿の検算コードで分子を展開する際の係数を訂正して再実行した。二重交換子の三次関係を使った二文字の模型で幅差一から三の核次元0、0、2と四次の両階数2を有理数で確認。距離三の片側の不等式で幅零の本数を20までとした残り400組を、両側の一文字の不等式が排除することも確認した。模型を実際の二項係数型候補とする主張、形式証明、専門家査読、新規性の確定は未実施。

v0.117はルートの `latexmk papers/as-decidability.tex` で1046頁に組版。4–5、431–434、476–477頁の表示、SyncTeXの圧縮整合性、271 TeXファイル・2124ラベルと参照、変更Markdownのローカルリンクを確認。最終ログの警告は既存の旧字体コマンドのみ。

## 生成幅の射影と距離三の訂正

- v0.114–0.115の ds-three の距離三の証明では、最小性から第二微分の幅三の生成元が最小幅との積で核に入るとしていた。より小さい生成幅には正次数で写り得るため、この推論は誤りである。他のAIによる独立点検で発見した。結論は [ds-tail、ds-ratios](../papers/sections/derived-specialization.tex) で新たに証明し強めた。$R_3=0$ を使わず、第一微分の標的への射影から $G_3=0$ を得る。
- 最小分解の係数変更、各捩れの層が商であること、幅と中間頂点、誘導加群からの単射、長さと個数の区別、比の単調性と比較列を点検。比較列の全行で差が正になることを確認し説明を訂正した。[整数検算](../code/verify_tor_tails.py) では二の冪の比較列1617組、五次元で不等式を満たす2319組と両端を確認した。数値条件を満たす加群の存在、形式証明、査読と新規性の確定は未実施。

v0.116はルートの `latexmk papers/as-decidability.tex` で1042頁に組版。4、471–473頁の表示、SyncTeXの圧縮整合性、270 TeXファイル・2118ラベルと参照、変更Markdownのローカルリンクを確認。最終ログの警告は既存の旧字体コマンドのみ。

## 経路を延ばしたときの次元

- [pk-jump、pk-neighbour、pk-side、pk-family](../papers/sections/packed-cuts.tex) で切断商の固有性、初回の核の共通選択、始点のずれ、余分な経路の積の次元、商複体での左右の向きと次段の全生成元を使う範囲を確認。周期表示で一本という条件、正則点の閉包の必要性、一様検査幅の存在と有効性を区別した。
- [整数検算](../code/verify_packed_cuts.py) を再実行。逆行列から次数順の漸化式で復元した次元と初回後の畳込みを、周期3から9の1624設定で比較し、左右に関係を一個ずつ置いたときの二項係数の和を照合した。候補の実現、一般の零因子の排除、形式証明、新規性の確定は未了。

v0.115はルートの `latexmk papers/as-decidability.tex` で1041頁に組版。5、429–431頁の表示、SyncTeXの圧縮整合性、270 TeXファイル・2116ラベルと参照、変更Markdownのローカルリンクを確認した。最終ログの警告は既存の旧字体コマンドのみ。

## 初回より短い積と生成元の個数

- [pk-paths、pk-bound](../papers/sections/packed-cuts.tex) で固定始終点、斜体上の列の次元、射影空間の入射、重みの増分、外側の射影が微分と可換であること、交わりの第零ホモロジーの核と同じ長さのときの消去順を確認。片側または両側で短い複体を入れる構成、行列による拡張、次段の本数の議論に他のAIの検討を含む。
- [pk-moments、pk-cutoff](../papers/sections/packed-cuts.tex) の最小性、補間の次元と分母、一つ前の段がない場合にのみ全生成元をサイクルとして数える箇所を点検。[整数検算](../code/verify_packed_cuts.py) を実行。長さと交わりの差の1521設定、幅差64までの高々二個の多重集合、六本の例と二項係数の差を照合。全ての経路代数を列挙した計算でも、具体的な打切り値の最適化でもない。
- [ds-three、ds-two-residues](../papers/sections/derived-specialization.tex) は核・余核への移行、係数変更、正規化barの長さの上界、距離二での部分加群の単射、距離三での誘導加群の像と等号の場合を確認。捩れの層を使う証明に他のAIの検討を含む。基本因子の個数は拡大で加法的ではないので、距離三での無条件の議論は採用していない。次の幅に新しい生成元がない側で証明した。数値部分は $5\le d\le199$ でも照合した。指数が混在する一般の場合の消滅の排除、形式証明、専門家査読、新規性の確定は未実施。

v0.114はルートの `latexmk papers/as-decidability.tex` で1040頁に組版。5、425–429、470–471頁の表示、SyncTeXの圧縮整合性、270 TeXファイル・2112ラベルと参照、変更Markdownのローカルリンクを確認した。最終ログの警告は既存の旧字体コマンドのみ。

## 有界欠損への反例と短い区間での交叉

- [br-split、br-variation、br-klein](../papers/sections/bar-retract.tex) の連結がサイクルであること、幅による区切りと三角形の基底変更、隣接積ごとの割り算、端の積の指数、第五点での初回、正則点の閉包への所属、深さによる上界を点検した。内部切断での零性を単独のブロックのホモロジーだけで確認する案は採用していない。
- [有理数上の検算](../code/verify_klein_bar_retract.py) を SymPy と python-flint で実行。幅四の四語、幅八の $384\times192$ 行列の階数88、評価を加えた階数96を確認した。核基底への制限でも階数8を照合。元の幅八の全bar行列を構成する必要はない。第五点の入力とKlein指標の選択および初期の計算には他のAIによる検討を含む。
- [ds-window、ds-distance](../papers/sections/derived-specialization.tex) は各シフトでの長完全列、最高係数の比較、有限区間に制限したTor、係数変更による一段の差、長さ二以上の積の誤差、各層への全射と中間頂点の整合を確認。短い区間への制限に他のAIによる検討を含む。任意の捩れ指数での交叉、他の四点への同じ構成の適用、形式証明、専門家査読と先取性確定は未実施。

v0.113はルートの `latexmk papers/as-decidability.tex` で1035頁に組版。29、464–468頁の表示、SyncTeXの圧縮整合性、269 TeXファイル・2105ラベルと参照、変更Markdownのローカルリンクを確認した。最終ログの警告は既存の旧字体コマンドのみ。

## 初回幅の切断と固定族の自己拡大代数

- [cyd-window、cyd-cutoff](../papers/sections/cyclic-decision.tex) では二つの係数の幅が共に初回未満となる範囲、行列積の順序、置換行列の総和、初回の係数と階乗の比を確認した。[fir-cut、fir-successor、fir-gap](../papers/sections/first-relations.tex) では切断をまたぐブロックの微分、二次性が必要な箇所、barへの包含、二つの長完全列のシフト、商での最小性と初回幅の生成元からの微分の消滅を点検した。切断の着想は別のAIによる検討を含む。
- [整数検算](../code/verify_cyclic_bounds.py) を実施。旧二検査の3072、9800例に加え、$2\le d\le30,\ 2\le s\le128$ の3683組で畳込みと階乗比を照合。初稿の $f(u)/c_u$ の下界の $d!$ を $(d-1)!$ に訂正して再実行した。語長が空のリスト、1個、重複あり、二の冪の四設定で、両次数付き級数を最後の追加文字による漸化式と分母から幅24まで比較した。
- fir-product、fir-witness、fir-series では、持上げの右作用、最後の自由生成元で分ける同型と逆向き、barの符号、双対数環を付ける前後、延長の一意性とパラメータ外での単射性、単位円で使う根と最高階の零点を点検した。符号化全体の計算実装、形式証明、専門家査読と新規性の確定は未実施。

v0.112はルートの `latexmk papers/as-decidability.tex` で1031頁に組版。5、371–372、422–425頁の表示、SyncTeX圧縮整合性、268 TeXファイル・2099ラベルと参照、変更Markdownのローカルリンクを確認した。最終ログの警告は既存の旧字体コマンドのみ。

## 相対完全性を経ない特殊化

- [ds-flat、ds-reduced、ds-cube](../papers/sections/derived-specialization.tex) で、相対コバールからの基底変更、収縮と微分、条件付きの配置の和、補正の次数、最高段での射影を点検した。三文字では三つの隣接積と内部微分が相殺し、第三の文字の右に任意の零段のサイクルを付けても相殺する。$t_*=36107/31164$ で kst-first-obstruction、kst-simple-torsion、tp-klein の仮定と始点零への適用を照合した。
- [ds-outer、ds-goldie、ds-top、ds-pair](../papers/sections/derived-specialization.tex) で入力幅と出力二因子、単純Artin環での共通分母、左作用の捩り、内的導分の符号、係数の完全列と自己Torの最低幅を確認。ds-flat、ds-reduced、ds-outer、ds-top、ds-pair の初稿には他のAIによる独立点検を含む。ds-goldie はその拡張案から別に証明した。
- ds-dimension、ds-intersection、ds-indexed では導来係数変更、左と右での切断の範囲、最高段の次数、各幅での対応付け、固定した始点と終点を結ぶ剰余類を確認した。捩れ指数の混在を排除する証明はない。専門家査読・形式検証・先取性の確定は未実施。
- [整数検算](../code/verify_normal_annihilator.py) を再実行。削除は長さ六、二ブロックの合併と三角形は三ブロック、barの符号は十二ブロックまで。[数体での検算](../code/verify_klein_cube.py) は跡 $-272317384912/141499521$ と三乗の検出値 $222353719286442357743072/473856708489763437$ を再現した。全ての幅での非消滅は論証による。

v0.111はルートの `latexmk papers/as-decidability.tex` で1026頁に組版。PDFの4、452–460頁の表示、SyncTeXの圧縮整合性、267 TeXファイル・2090ラベルと参照、変更Markdownのローカルリンクを確認した。最終ログの警告は既存の旧字体コマンドのみ。

## 中間の正則点を経ない移送

- [ts-main、ts-scalar、ts-effective、ts-jump、ts-flags](../papers/sections/two-step-action.tex) の右加群と左Koszul複体の向き、末尾を残す分解と微分、最小関係の生成、最後の単射性、巡回で移す添字、二種の対応の支配性、部分旗の高次交叉の両側評価、fr-cubic の最上段を使う箇所、初回失敗の段とTorの次数、完全な旗の引戻しを点検。任意に分岐する対応の存在自体を有限判定したわけではない。
- ts-eval、ts-four では Smith–Staniszkis p.57 の表示と符号、二対二の対合、曲線外の点、逆向きの並進、核の飽和、二つのPicard多様体と基底の選択を照合した。二段の証明とその任意段数への拡張、楕円四次の計算には他のAIによる独立点検を含む。ts-flags、ts-square、ts-exception はさらに、第一の後続での逆像の次元、分母、正方行列の上界、固定した束からの鉛筆の選択、前進と後退で使える範囲、例外での二次の核を確認した。既存の外部入力の全面監査・専門家査読・形式証明・新規性確定は未了。
- [検算](../code/verify_two_step_action.py) を `python3 -B code/verify_two_step_action.py` で実行。$\mathbb Q(a,b)$ 上で六関係、四次テンソルの隣接64切片、空間座標の左右の核、三つの小行列式と評価式、四つの縮約を確認。恒等式の特殊化は本文の非退化条件の範囲で行う。抽象的な移送や幾何学的議論の機械証明は含まない。

v0.110はルートの `latexmk papers/as-decidability.tex` で1020頁に組版。PDFの4、18、618–627頁の表示、SyncTeXの圧縮整合性、266 TeXファイル・2079ラベルと参照、変更Markdownのローカルリンクを確認した。最終ログの警告は既存の旧字体コマンドのみ。

## 全比較先の排除と臨界尾部

- [ed-move、ed-degree、ed-curve](../papers/sections/elliptic-no-descent.tex) の一般点での完全性、単純商の体拡大、正規化同型の逆の向き、二濾過での多重度の包含と有限性、並進の符号、軌道ごとの拡大の分裂、部分と商の次数の向き、飽和した旗の全ファイバーでの直和性、Galois共役と特異点の排除を点検した。中心元が比較加群上で単射とは仮定しない。ed-target で平面、直線を含む場合、整な三次（特異な場合を含む）の三通り、両側のKoszul微分と幅三の生成を照合。ed-main の反例では一文字の全射と二次関係の保存を使い、補助次元・周期・比較先を固定しない。
- [bt-dichotomy、bt-pencil、bt-quotient](../papers/sections/critical-tails.tex) は有限表示の使い方、係数体の濃度と超越基底、シフトの単射性、零化イデアルの積の各層、射影直線上での全ファイバー単射、右側だけのGoldieの議論、最小階数の元の始終点と像、重複度の正値を照合。極位数二の降鎖だけから単射の鉛筆は得ていない。
- 二濾過、次数比較、三次元の分類の使い方、臨界尾部の周期性、素商の議論には他のAIによる独立点検を含む。濃度と単射の鉛筆への拡張は提案を受けた後に本文で論証を確認した。今回は理論証明であり、新たな数値探索ではない。既存の依存の全面監査、専門家査読、形式証明、新規性の確定は未了。

v0.109はルートの `latexmk papers/as-decidability.tex` で1011頁に組版。目次の四桁の頁番号に合わせた幅の調整後、PDFの4、18、610–619頁の表示、SyncTeXの圧縮整合性、265 TeXファイル・2063ラベルと参照、変更Markdownのローカルリンクを確認した。最終ログの警告は既存の旧字体コマンドのみ。

## 比較先の制約と有界な商の有効性

- [bp-closed、bp-search](../papers/sections/bounded-points.tex) の始点の扱い、切断の長さと辺数の差、可算被覆を使う向き、[mv-tails](../papers/sections/moving-targets.tex) の共通の切断と点の分離を照合した。一般の $d,B$ の検査幅の数値計算、全正則点での商の存在、被覆探索の無条件の停止は得ていない。
- [mv-division、mv-support、mv-parameters、mv-index、mv-sizes、mv-order](../papers/sections/moving-targets.tex) の共通分母、剰余体での整域性、斜体上の左右、核と像の直和、終端射影後の次元、付値の両向き、交代形式の根基、構成の交換係数を点検した。比較先のパラメータ数の下界は整域の族に対するもの。
- [mv-curves、mv-sklyanin、mv-four](../papers/sections/moving-targets.tex) ではSmith–Staniszkis の原論文の表示、p.58 Main Theorem、pp.60–62 を確認。有限長層の台の移動、可逆行列での評価後の次元下界、中心元による直極限と単純商への像、全中心生成元が冪零のときの商、鉛筆の次数と整除性を照合した。以上には他のAIによる独立点検を含む。依存する既存の証明全体の監査、専門家査読・形式証明・先取性の確定は未了。
- [検算](../code/verify_moving_targets.py) を `python3 -B code/verify_moving_targets.py` で実行。一様な交換係数の52組で交代形式の像の濃度、基準の文字197通りで指数の独立性、四変数で位数が1から4の指定整数を割る全係数系から得る19,560組で三文字の行列の交換と全射性を整数演算で確認。位数 $2,3,3,2$ の混合例も検算。有限長の列だけで一般の不可能性や楕円因子の定理を検査したものではない。

## 二次関係からの一段の比較と周期を課さない列

- [oa-detect、oa-main](../papers/sections/one-step-action.tex) で左Koszul複体の第一段、最小表示の正シフトと初回障害、幅を制限した場合の核の生成、左右の射影性と最終Torの生存、零段を除いた複体の有限検査を照合した。[oa-top、oa-transfer、oa-moving](../papers/sections/one-step-action.tex) では先頭からの部分積の単射、シフトした直和への写像と微分、np-path への入力の有限性を点検。oa-bounds の巡回部分、oa-clifford でのスカラーの排除、oa-neighbors の二方向の核と必要な幅の差も確認。
- [oa-elliptic](../papers/sections/one-step-action.tex) で直線束の次数、評価の核の行列式、両方向の可算除外、分数体での次数の保持と pme-bounded の適用、$g$ の冪による各層の増大、標準交代式と斉次イデアルの余次元を点検した。既存の三次元Sklyaninの構造定理を用いる。oa-detect、oa-main、oa-top、oa-moving、oa-elliptic の検討には他のAIによる独立点検を含む。改訂後の全依存の独立査読、専門家査読・形式証明・新規性確認は未了。
- [検算](../code/verify_one_step_action.py) を `python3 -B code/verify_one_step_action.py` で実行。$\mathbb F_{1009}$ 上の24組で $m=16$、一文字の階数32、部分積48、二文字の積16、核成分との組48、最高次の核成分16、前後それぞれの係数行列の階数80を確認した。この検算は楕円例の無限列の存在や一般の全被覆を検査するものではない。

## 片側有限作用と比較先を動かす族

- [fa-main、fa-quantum、fa-points](../papers/sections/finite-action.tex) で二重複体の左右、有限次元右加群で最終Torが非零となる理由、上隅の生存、幅の異なる三つの生成条件、右作用を復元した後の全射性とホモトピーの次数を点検。fa-weyl、fa-outside で共通左分母、斜体の定数項、周期によらない同一視、二次双対の随伴次数、旗への積定理の仮定を確認。fa-size、fa-twist で補助空間の同一視と位数、初項イデアルと有限指数の誘導を照合した。
- [cc-step、cc-compact、cc-order、cc-torus](../papers/sections/compact-comparisons.tex) では群の積順、接空間と軌道の閉性、均衡代表の同ノルム条件、可構成集合での通常閉包、反転した複体に使う基底、最高次のブロック行列式と曲線上の特殊化を点検した。正の重みの変形まで含む閉包の主張はコンパクトな場合に限る。以上には他のAIによる独立点検を含む。第三者の専門家査読・形式証明・新規性の確定と一般の正則点への適用は未了。
- Python 3.12.14 で [検算](../code/verify_finite_action.py) を `python3 -B code/verify_finite_action.py` により実行。重み $1,2,3$ を長さ $2$ から $6$ まで並べた1,089通りで、シフト $(0,0,1,3)$ の商と積の級数・巡回商の上界の算術を確認。根の位数1から120までの周期三の継ぎ目を単項行列の指数で照合。位数16から8への二面体群の中心拡大について長さ四の全4,096語の切断と、積が単位元の512語の巡回・右作用を検査。一般の証明、認証域の消去や全ての比較の構成を代替しない。

v0.106はルートで `latexmk papers/as-decidability.tex` により987頁に組版。PDFの4–5、587–595頁の表示、SyncTeX、261 TeXファイル・2024ラベルと参照、変更Markdownのローカルリンクを確認した。最終ログに欠字、未解決参照・引用、重複ラベル、overfull、LaTeXエラーなし。旧式フォント命令の警告は残る。

## 旗の極限と最高次の比較

- [fl-main、fl-grade](../papers/sections/flag-limits.tex) で、対角Torの交叉、移動先の相対射影性、二次の像の次元の比較、最初の核と巡回部分加群の極位数を確認。[fl-product、fl-gap](../papers/sections/flag-products.tex) では二色の次元差、低い濾過の補正が縮約後に消えること、三次元への制限の微分、部分代数上の自由性、任意の巡回商の一次部分を点検した。点加群は集合として扱う。
- [mt-main、mt-ci、mt-size、mt-pi](../papers/sections/matrix-transfer.tex) では末尾の全射性、部分転置の積順、双対の関係、Clifford自由加群の極小分解、無限小安定化、反復表示での行列恒等式を照合した。[mb-main、mb-uniform](../papers/sections/clifford-bounds.tex) では偶部分の作用、無限次元の最小最終次元、位置ごとの局所化と一般階数の区別を点検。De Laet の一次資料を確認した。以上の論理点検には他のAIによる独立検討を含む。専門家の査読、形式検証、比較先の全被覆は未了。
- [検算](../code/verify_matrix_transfer.py) を NumPy 2.3.5 で `python3 -B code/verify_matrix_transfer.py` により実行した。$\mathbb F_{1009}$ 上の三変数8組で、幅三の交叉と幅四の消滅、16次の反交換行列、48次の一文字の同型、最高次での順逆の作用を検算した。$5\le n\le100$、$0\le a\le20$ で巡回商の範囲などの整数式も照合。一般次元の証明や最小の行列サイズの計算を代替しない。

v0.105はルートで `latexmk papers/as-decidability.tex` により979頁に組版。PDFの4–5、521–526、582–587頁の表示、SyncTeX、259 TeXファイル・2010ラベルと参照、変更Markdownのローカルリンクを確認した。最終ログに欠字、未解決参照・引用、重複ラベル、overfull、LaTeXエラーなし。旧式フォント命令の警告は残る。

## 特異化する曲線と標点

- [fost-edge](../papers/sections/fo-stability.tex) で二つの評価を分離する零点、テータ関数の因子の相殺、有限群の商、安定化群の位数と中山自己同型を照合した。[foa-height](../papers/sections/fo-annulus.tex) の一周期の全零点、一次補間と微小変形、[foc-growth](../papers/sections/fo-cusp.tex) の転倒対の符号と語ごとの規格化、[fore-no、fore-main](../papers/sections/fo-reduction.tex) の二つの行列式の双対の向き、全始点の比較と有限探索を点検した。別のAIによる独立点検を含む。$n\tau=O$ では安定性を使わず行列式点を扱う。
- `python3 -B code/verify_elliptic_cusp.py` を実行。[整数検算](../code/verify_elliptic_cusp.py) は $3\le n\le100$ の互いに素な3042組で最高次の指数幅を照合し、各 $n$ で混合項の指数、幅 $2n+4$ までの経路の次数と符号を検査した。$3\le n\le9$ の26組で全置換の極値と長さ9までの各文字数の極値を再帰計算し、長さ四の全語の隣接交換も確認した。解析的な零点の議論、全幅での増大、停止探索の実行とは区別する。

v0.104はルートの `latexmk papers/as-decidability.tex` で968頁に組版。PDFの4–5、535–542頁の表示、SyncTeX、255 TeXファイル・1991ラベルと参照、変更Markdownのローカルリンクを確認。最終ログに欠字、未解決参照・引用、重複ラベル、overfull、LaTeXエラーなし。旧式フォント命令の警告は残る。

## 標点から最高次直線への射の次数

- [fodeg-main、fodeg-quotient、fodeg-frame](../papers/sections/fo-degree.tex) の二つの子への共通の引き戻し、テータ関数の準周期の倍率、捩れ点での片側交叉と二射影、層ごとの直線束の符号、二項分布での和と剰余の置換の最初の帰還を点検した。別のAIによる独立点検を含む。CKS18 Prop.3.22、Thm.4.3、Cor.5.2 の範囲、射影不変式による有限射、定義式の引き戻しと行列の正則化に用いる因子を確認した。商の正規化を得たが、符号と捩れによる同一視の後の一般次数の決定は残る。
- `python3 -B code/verify_elliptic_degrees.py` で [整数検算](../code/verify_elliptic_degrees.py) を実行。$2\le n\le100$ の互いに素な3043組で各層の階数と二つの移動から次数を再帰的に計算し、全成分で置換による公式とFrobenius対称性を確認した。$Q_{4,1}$、$Q_{5,2}$ の最高次の次数は16、25。共通の不変式次数の探索自体は実行していない。

v0.103はルートの `latexmk papers/as-decidability.tex` で962頁に組版。PDFの4–5、532–535頁の表示、SyncTeX、251 TeXファイル・1979ラベルと参照、変更Markdownのローカルリンクを確認。最終ログに欠字、未解決参照・引用、重複ラベル、overfull、LaTeXエラーなし。旧式フォント命令の警告は残る。

## 軌道の同時特殊化と捩った族の全境界

- [psep-main](../papers/sections/path-separation.tex) の射影グラフの次数、分枝での極、有限幅での完全性、整数差分と不変式のスカラーを点検した。[psep-proper、fose-main](../papers/sections/fo-separation.tex) は CKSR Lemma 5.1、§5.4.1 の行列の正則延長と一定階数、位相と平行移動が与える均衡、曲線ごとの閉包の順序を確認した。特異曲線への延長は残る。
- [fts-order、fts-fixed、fts-main](../papers/sections/flag-specialization.tex) では各位置の射影の極、最高次の二因子の交差項、非自明な指標成分の消去、捩りを外した後の共役と群作用の移送を点検。[fta-reduce、fta-seam、fta-all](../papers/sections/flag-abelian.tex)、[tu-all](../papers/sections/twist-universal.tex) では位数に依存しない吸収、斉次性、最高次の継ぎ目、台の群と有限軌道性を確認した。別のAIによる点検を含む。巡回後を巡回前で割る係数比を明記して向きを訂正した。
- `python3 -B code/verify_specialization.py` で [整数検算](../code/verify_specialization.py) を実行。$d=1,\ldots,33$ の行列式の漸化式・共通根・整数差分、$d=2,\ldots,8$ の各一例の全置換語の巡回比、$m=2,\ldots,6$ の $(\mathbb Z/m)^2$ の全三文字の次数調整を確認。下記の旗と楕円代数の検算も再実行した。各定理で与えた停止探索の数値実行や全候補の認識とは区別する。

v0.102はルートの `latexmk papers/as-decidability.tex` で959頁に組版。PDFの4、121–124、531–532、559–567頁の表示、SyncTeX、250 TeXファイル・1974ラベルと参照、変更Markdownのローカルリンクを確認した。最終ログに欠字、未解決参照・引用、重複ラベル、overfull、LaTeXエラーなし。旧式フォント命令の警告は残る。

## 行列の旗を要する成分と有界巡回商

- [ft-transfer、ft-example、ft-minimal、ft-all](../papers/sections/flag-twist.tex) の逆の捩りの符号、最終次元が最小の部分加群と平行移動した和の直和性、有限生成性、臨界性、四平方による全次元への移送を点検した。[ft-shift、ft-component](../papers/sections/flag-component.tex) の二つの濾過、始点依存の変形の消滅、非共鳴性、有限群平均と安定化群は別のAIによる点検を含む。[ft-boundary](../papers/sections/flag-boundary.tex) では多安定点の極限と二次双対の幅 $d+1$ で残る語を照合。閉軌道が候補空間を外れる場合は残る。
- `python3 -B code/verify_flag_twist.py` で [整数・有限体検算](../code/verify_flag_twist.py) を実行。$m=3,5,7,9$ で行列積、共役、二元集合の軌道と三文字の選択を確認。$m=3,5$ で共鳴候補1080個、83400個を排除。$d=9$ の一辺で法1009の基底変換と四つの係数の微分の階数は順に160、追加後164。$160000\le d<1000000$ の奇数平方分解に使う整数不等式を確認。全接空間の計算や形式証明、新規性確認とは区別する。

v0.101はルートの `latexmk papers/as-decidability.tex` で947頁に組版。PDFの4、546–555頁の表示、SyncTeX、245 TeXファイル・1957ラベルと参照、変更Markdownのローカルリンクを確認した。最終ログに欠字、未解決参照・引用、重複ラベル、overfull、LaTeXエラーなし。旧式フォント命令の警告は残る。

## 動く旗と楕円代数の全点認識

- [fr-cubic、fr-binomial、fr-effective、fr-scalar](../papers/sections/flag-recognition.tex) の交叉による帰納、次数三での両辺の和、頂点付きの切断、閉集合の反復、座標射影による特殊化を点検した。全候補での旗の存在は仮定していない。
- [fot-one、fot-split](../papers/sections/fo-theta.tex) と [foge-rank～foge-certificate](../papers/sections/fo-general.tex) は CKS の原典で定数ベクトル、第一変数と末尾の準周期、恒等式の添字と係数、片側評価の零点、位数2の衝突を含む範囲を確認。三次交叉の下界は正則行列の階数が全点で落ちないと仮定せずに延長した。先頭1の繰返しと一文字の端、[fop-layers、fop-main](../papers/sections/fo-pairing.tex) の可換な移動と最高層への積、[fom-moduli](../papers/sections/fo-moduli.tex) の向き・偶数の二重零点・最高次直線も点検した。別のAIによる独立の点検を含む。先取性、専門家による独立査読、形式証明は未確認。
- [fof-quadratic](../papers/sections/fo-flags.tex)、[fos-layers](../papers/sections/fo-socle.tex)、[fod-main](../papers/sections/fo-determinant.tex)、[fos-semistable](../papers/sections/fo-semistan.tex)、[fog-linear、fog-ideal](../papers/sections/fo-geometric.tex) は二つの平行移動、関係束の次数と半安定性、有限被覆の不変部分、点加群を使う束複体と商の核の濾過を照合した。
- ルートで `python3 -B code/verify_elliptic_flags.py` を実行。[整数検算](../code/verify_elliptic_flags.py) は $2\le n\le150$ の互いに素な 6857 組の主小行列式、先頭の1の除去、二つの子の添字、三文字の交代化、$2\le k\le41$ の商の分解と有限差分に合格した。テータ恒等式自体の検証や同型類の消去の実行とは区別する。
- [cyd-lift、cyd-history、cyd-smooth](../papers/sections/cyclic-decision.tex) の重複語、最短語の移送、受理計算の一意性、自然数外での単射、自由核の階数を再点検した。`python3 -B code/verify_cyclic_decision.py`、`python3 -B code/verify_cyclic_bounds.py` を再実行し、有理数上の幅四までの次元、3072個の相異なる符号、9800組の不等式を確認した。原典未取得の範囲は [文献](LITERATURE.md) に記載。関連研究での既存の利用を照合し、共有範囲は変更していない。

v0.100 はルートの `latexmk papers/as-decidability.tex` で939頁に組版。PDFの4、357–358、511–512、514、517–528、531、534、538、541–542、545–546頁の表示、SyncTeXの圧縮整合性、242 TeXファイル・1942ラベルと参照、変更Markdownのローカルリンクを確認。最終ログに欠字、参照・引用の未解決、重複ラベル、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。

## 巡回商と有界性

- [bp-closed、bp-uniform](../papers/sections/bounded-points.tex) は二次関係の族、切断の延長、相対閉性、正則点に会う成分での非可算性、最大の無限次元商の取り方を点検した。[ctai-linear〜ctai-recursion](../papers/sections/constant-tails.tex) の左加群の有限生成性、最高対合での転置、右端より一つ先の検査を使う段、切断商の一意延長は独立のAI点検も行った。
- [pb-pure〜pb-small](../papers/sections/pure-bound.tex) は二重Extの辺写像、層別化、超積の体と係数、最高位と次位の係数、有限段の部分加群と極限の比較を確認。[ub-tree、ub-root](../papers/sections/unbounded-branches.tex) の二つの移動、分母、四変数環での部分商、周期への移送を点検した。全正則点での有界巡回商、形式証明、新規性は未確定。

v0.99をルートの `latexmk papers/as-decidability.tex` で901頁に組版。PDFの4、469〜479頁の表示、SyncTeX、組版対象の232 TeXファイル・1869ラベルと参照、変更Markdownのローカルリンク先を確認した。最終ログに欠字、未解決参照・引用、重複ラベル、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。

## 右正則加群の再帰と初回幅での補正

- [rc-equal〜rc-regular](../papers/sections/recursive-chains.tex) は相対閉性、移動付きの再出で現れる極位数、部分商と無限降鎖の順序、非Noetherの場合の無限集合の分割を点検した。[psr-main、psr-short](../papers/sections/projective-recursion.tex) は初回幅の添字、移動量零の矢、切断の始点、馬蹄分解と可縮対の生成次数、隣接する余核の級数の和による逆向き、一定階数と中心変数の基底定理を照合した。構想の独立なAI点検も用いた。
- [rt-count〜rt-stable](../papers/sections/recursive-transfer.tex) は $a>r$ の境界、一頂点での制限と誘導の向き、切断で補う単純層、正移動の追加射影と始点成分の取り方、初回幅での標準値を点検した。[整数検算](../code/verify_endpoint_series.py) をルートで `python3 -B code/verify_endpoint_series.py` により実行し、$3\le d\le200$ の各欠損を個別に与えて psr-short の上二段と rt-count の二通りの係数を確認した。全正則点での再帰の存在やTorの上界、全候補での有効停止、形式証明、新規性の確定は未達。

v0.98をルートの `latexmk papers/as-decidability.tex` で891頁に組版。PDFの4、458〜469頁の表示、SyncTeXの生成と圧縮整合性、228 TeXファイル・1851ラベルの重複と参照、変更Markdownのローカルリンク先を確認した。最終ログに欠字、未解決参照・引用、重複ラベル、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。

## 生成の再帰と一般の切断による障害

- [ti-end〜ti-prime](../papers/sections/thin-ideal.tex) の左線型な自己準同型の有限次元性、組成列での三角化、指数増大を与える階数、半素環での帰納を点検した。[bep-delta、bep-algebra](../papers/sections/balanced-endpoints.tex) は $a\ge d-2>m$、$p+q\ge a$ の境界、$X_d,Y_d$ からの重複項とEuler標数を照合した。
- [mr-data〜mr-critical](../papers/sections/module-recursion.tex) は移動量零、頂点ごとの関係、臨界濾過と可構成な被覆の有限化を点検した。[orc-invariant〜orc-main、orc-positive、orc-restrict](../papers/sections/ore-recursion.tex) では七点での重複度、多項式環上の零化イデアル、補空間の基底、錐での移動と作用の制限を照合した。低増大、両端の余核、生成の再帰と orc-main までの反例には独立のAIによる点検も用いた。[整数検算](../code/verify_endpoint_series.py) をルートで `python3 -B code/verify_endpoint_series.py` により実行し、超過の係数と境界を $3\le d\le200$、錐と cor-width の級数を $4\le d\le30$ の各幅 $2d$ まで確認した。計算の対象は数式である。全被覆、一様打切りの有効計算、形式証明、新規性の確定は未達。

v0.97をルートの `latexmk papers/as-decidability.tex` で881頁に組版。PDFの4、444〜447、454〜462頁の表示、SyncTeXの生成と圧縮整合性、225 TeXファイル・1836ラベルの重複と参照、変更Markdownのローカルリンク先を確認した。最終ログに欠字、未解決参照・引用、重複ラベル、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。

## 初回幅と区間の制限

- [fd-top、fd-derive、fd-free](../papers/sections/first-derivation.tex) の初回幅より前の消滅、外因子の幅、反転後の符号と内導分、左加群射の切断幅、自由閉路に必要な積の仮定を照合した。[fx-test、fx-strand、fx-socle](../papers/sections/first-extension.tex) は局所化後の随伴素点、最高段の単射、可縮対の寄与、余核の一次のExtと双対のコホモロジーの対応を点検した。
- [rcu-compare〜rcu-delta](../papers/sections/retained-cuts.tex) は切れ目の集合での交叉、比較同型の範囲、周期を保つ平行移動、一頂点への帰着と次数移動、Euler標数の符号を照合した。比較と帰着には独立したAIによる点検も用いた。ルートで `python3 -B code/verify_retained_cuts.py` を実行し、[四窓の有理数検算](../code/verify_retained_cuts.py) で幅四の全始点と全7配置を調べた。標準値は一つの切れ目で順に45、65、45、二つで15、35、15、三つで1。$t=36107/31164$ での差は各始点で順に $(-1,-1,-1,1,1,1,0)$、$t=1/2$ で全て零。
- [twf-main、twf-grade、twf-top、twf-diagonal](../papers/sections/twisted-fractions.tex) は局所化の左右、任意直和と有限長の使用、対角複体の反転と符号、成分ごとの最高段と隅の非消滅を点検した。全候補での生成幅上界と停止性、形式証明、新規性の確認は未達。

v0.96をルートの `latexmk papers/as-decidability.tex` で869頁に組版。PDFの4、441〜456頁の表示、SyncTeXの生成と圧縮整合性、221 TeXファイル・1817ラベルの重複と参照、変更Markdownのローカルリンク先を確認した。最終ログに欠字、未解決参照・引用、重複ラベル、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。

## 両側イデアルによる検出と左右の持上げ

- [id-acc、id-growth](../papers/sections/ideal-detection.tex) の中心変数の次数と幅、誘導濾過からの持上げ、Krullの交叉、核と余核の次元の和を点検した。[if-corner、if-flat、if-main](../papers/sections/ideal-filter.tex) は非零交叉の極大な族の積、双部分商とその両端、正の列への左作用、流入と流出の方向、非零像を検出する層を照合した。半素性を課す環と相対完全性の使用箇所を区別した。
- [sd-top、sd-depth、sd-five](../papers/sections/saturation-depth.tex) で最高幅の原始元の掃き出し、共通左零化イデアルの冪、分数環の各角の作用、飽和の負幅の排除と一次のExt、Euler標数を点検した。両側イデアルの検出と最高幅の議論は独立のAIによる点検も使った。[cl-first、cl-cutoff](../papers/sections/common-lift.tex) は左右のテンソル、第一失敗幅での同型、共通商の核の和、局所化、開部分の閉点での仮定を検討した。一般の生成幅上界、全対象の有限認識、形式証明、新規性の確認は未達。

v0.95をルートの `latexmk papers/as-decidability.tex` で854頁に組版。PDFの4、431〜441頁の表示、SyncTeXの生成と圧縮整合性、217 TeXファイル・1789ラベルの重複と参照、変更Markdownのローカルリンク先を確認した。最終ログに欠字、未解決参照・引用、重複ラベル、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。

## 片側の生成元と正則列による切断

- [正則列](../papers/sections/parameter-socle.tex)、[最高段の射影](../papers/sections/top-projection.tex)、[高次の障害](../papers/sections/higher-cuts.tex)の外積次数による濾過と作用の側、局所化の単射性、最高対合により得る右イデアル、総幅を制限した対角分解を点検した。三元以上では印の二重削除を条件付きの和に適用する箇所、三角形の境界の符号、後からの右乗、三分割での相殺、有限長濾過から剰余体への還元を点検した。独立したAIによる点検も用いた。曲線のテンソルのスペクトル系列は左右と低段の微分を点検し、三角形の両側線型な分裂を用いないことを確認した。
- [第五点の検算](../code/verify_klein_cube.py)では既存の二つの入力から、幅四の挿入行列と導関数、両側の二文字で区切る係数行列と線型汎関数を構成した。再現コマンドはルートで `python3 -B code/verify_klein_cube.py`。作業用ファイルで数体上の検算を実行し、二乗のトレースが $-272317384912/141499521$、三乗を両側から文字00で挟んだ値が $222353719286442357743072/473856708489763437$ になることを確認した。核の基底に依存する数値と全冪の非消滅の区別は本文に記した。幅八は相対完全性の失敗の上界である。初回の確定値ではない。
- リポジトリに収録した第五点のコードを作業用ファイルと比較して同一性を確認し、再実行でも上記の二値を得た。[符号付きの和](../code/verify_normal_annihilator.py) も再実行し、ブロック数三まで外側の位置ごとに二つの印を持つ辺の和を三角形の境界から再構成した。連続する群への全分割の符号はブロック数十二まで確認した。一般のホモロジー類の消滅を有限計算したものではない。
- [frg-main、frg-local、frg-initial、frg-corner、frg-path、frg-thick](../papers/sections/fraction-growth.tex) では、相対分解を仮定しないときの第一段への全射、両側の作用、局所化した切断のスペクトル系列の隅、正則元の核と余核、全成分の共通分母、生成元の和からの下界を点検した。独立したAIの検討も用いた。多項式上界の下で劣線型を排除する証明と、各幅での対数を含む下界の証明は別である。全対象の有効化、形式証明、新規性の確定は未達。

v0.94をルートの `latexmk papers/as-decidability.tex` で845頁に組版。PDFの4、420〜431頁の表示とSyncTeXの生成・圧縮整合性を確認。213 TeXファイル・1773ラベルの重複と参照、変更Markdownのローカルリンク先を検査した。最終ログに未解決参照・引用、重複ラベル、欠字、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。

## 導来商と半素性

- [na-main、na-cut、na-dvr、na-open、na-one](../papers/sections/normal-annihilator.tex) はシフトの符号、捩りを左に移すときの右線型性、第二Torと零化イデアルの対応、相対対角分解に必要な平坦性を点検した。離散付値環では全幅の最小の正の指数と閉点への像を区別し、欠損一では各極小素点と正規化した曲線上での単射性を確認した。
- na-faces、na-pair、na-surface では挿入に使う隙間、二重削除、両側barから相対barへの射影、全幅の随伴素点を避ける切断と一般階数の保存を点検。ルートで `python3 -B code/verify_normal_annihilator.py` により[整数計算](../code/verify_normal_annihilator.py)を再現した。長さ一〜六で台の個数は1、3、19、205、3363、77931。全ての削除と係数和一を確認。印は切上げ、切れ目は切捨てにして、ブロック数一〜三で位置の不等式と各隣接積の相殺を非可換な文字の位置を保って確認した。三元以上への拡張は未確認。
- na-weight は端での移動から係数の捩りを求め、微分則、第一変数の内部次数切断、軌道の線型包による帰納を確認。既存の [平方根](../code/verify_weight_square_root.py) と [面](../code/verify_weight_face.py) の検算も再実行した。この二つは導来商の証明の検証を代行しない。新しい論証には独立したAIによる点検も用いた。全候補での半素性や相対完全性、全依存の再監査、形式証明、新規性の確認は未達。

v0.93をルートの `latexmk papers/as-decidability.tex` で833頁に組版。PDFの3、16、414〜420頁の表示とSyncTeXの生成・圧縮整合性を確認。209 TeXファイルの1754ラベルの重複と参照、変更Markdownのローカルリンク先を検査した。最終ログに未解決参照・引用、重複ラベル、欠字、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。

## 候補複体の持上げとBetti数

- [lv-compute、lv-free、lv-gap、lv-high](../papers/sections/lifted-classes.tex) の商写像、内部次数による最小分解の基底変換、最大欠損の終点の巡回、境界の係数と段、第三段からの判定、離散付値環での二段の移動を点検。二次性がなくても使える範囲と巡回頂点を使う箇所を区別した。独立したAIでも論証と本文を点検した。
- ルートの `python3 -B code/verify_lifted_classes.py` で[二変数の有理数計算](../code/verify_lifted_classes.py)を再現できる。幅二〜六でコバールの分割と最初のブロックを残す写像が微分と可換なことを確認。サイクルの像と境界を同時に消去すると、幅三で第二段の二次元全てが持ち上がり、幅六で第四段の一次元が持ち上がらない。この範囲の他の正のホモロジーは零。一変数の検算も再実行した。二次の例ではない。
- lv-betti、lv-recurrence、lv-test は符号付きEuler標数と段の次数の区別、頂点ごとの係数と無限個の矢を許す箇所、偶数の閉路の極と通常のBetti数の比、閉包での下界を点検した。補助検算として $3\le d\le12$、一つのループの幅 $d,2d$、欠損 $1,2$ の形式的なデータで、$p=w-j$ として $\sum_{k=0}^{\lfloor n/p\rfloor}[t^{n-kp}]A_i$ と $[t^n](c+D_i)$ を $0\le n\le100$ の4040係数で照合。これは各データの候補の実在を主張するものではない。全候補の有効化、形式証明、全依存の再監査、新規性の確定は未実施。

v0.92をルートの `latexmk papers/as-decidability.tex` で827頁に組版。PDF、SyncTeX、3、410〜414頁の表示を確認した。最終ログに未解決参照・引用、重複ラベル、欠字、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。208 TeXファイル・1744ラベルの参照と重複、変更Markdownのローカルリンク先を検査した。

## 片側の消滅区間と相対開性

- [og-main、og-split、og-finite、og-linear、og-one](../papers/sections/one-gap.tex) では、単純の分解の内部次数上界、右加群の切断と直和因子、評価の自然性、局所コホモロジーへの持上げ、二つの次数に関する部分商と射の向きを点検。独立したAIの検討も用いた。最大の欠損を実現する幅の上界は得ていない。
- [cfp-local、cfp-persistence、cfp-curve、cfp-cutoff、og-open](../papers/sections/central-fp-test.tex) と [wfd-main](../papers/sections/weight-face-descent.tex) で片側への変更を点検した。$C$ の左の分解で $\operatorname{Tor}^A(S,C)$ すなわち右候補複体を扱い、右の分解なら左候補複体を扱う。相対完全性を仮定する側との一致は不要。相対coherent性の全対象での証明、生成次数の有効化は未完。
- ルートで `python3 -B code/verify_one_gap.py` を実行し、[三次切断多項式環のbar](../code/verify_one_gap.py) の幅零〜十五を全列挙して単元を支点に消去した。幅 $3j,3j+1$ のホモロジーはそれぞれ段 $2j,2j+1$ に一次元、幅 $3j+2$ にはなく、最大欠損は下界に等しい。二次の場合の例ではない。[重みの検算](../code/verify_weight_face.py) と [四窓の余核の有理数計算](../code/verify_cokernel_recognition.py) も同じ方法で再実行し従前の値を確認。形式証明、全依存監査、先行研究との新規性の確定は未実施。

v0.91をルートの `latexmk papers/as-decidability.tex` で823頁に組版。PDF、SyncTeX、403〜408、410、412頁の表示を確認。最終ログに未解決参照・引用、重複ラベル、欠字、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。207 TeXファイル・1736ラベルの参照と重複、変更Markdownのローカルリンク先を検査した。

## 分解の有限性、計算履歴、逆Hilbert行列の符号

- [cyd-dimension、cyd-history、cyd-smooth、cyd-sign](../papers/sections/cyclic-decision.tex) は、自由基底と追加関係の両立、生成元の次数、内部次数とホモロジー次数の符号、片側分裂と最上段のExt、受理計算と語の一対一対応、言語外の負の値の単射性、有限性の算術的階層、Hilbert行列の左右と頂点を点検した。論証の各段と統合本文を独立したAIにも点検させた。計算履歴による証明はDPRMの証人の個数に依存しない。二次関係が一次以下でも、無限次元側の各幅が平坦とはしていない。
- `python3 -B code/verify_cyclic_bounds.py` で [二つの整数計算](../code/verify_cyclic_bounds.py) を再現できる。三進の非零桁で長さ一〜六、$M=81$、$0\le n\le m$、誤差は $1,2,3^m,\lfloor(M^m-1)/C\rfloor$ とし、3072通りの符号が異なることを確認。符号の補償に使う二項係数の狭義不等式を $2\le d\le50$、$1\le s\le200$ の9800組で検算した。普遍機械の遷移行列や判定不能性の文字数閾値は具体的に算出していない。十八文字の検算も再実行した。形式証明、全依存監査、先行研究との新規性の確定は未実施。

v0.90をルートの `latexmk papers/as-decidability.tex` で820頁に組版。PDF、SyncTeX、360〜364頁の表示を確認した。最終ログに未解決参照・引用、重複ラベル、欠字、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。206 TeXファイル・1729ラベルの参照と重複、変更Markdownのローカルリンク先を検査した。

## 三次の巡回テンソルと判定不能性

- [cyd-words、cyd-lift](../papers/sections/cyclic-decision.tex) の語順、二種類の重複、末尾に残る $s_0$、接頭語で数える逆級数、新旧の先頭語の分離、巡回恒等式による重複の消去、三次・四次の交叉、完全対合、最高微分の単射性、初回幅のTorの位置を検証した。構成の各部分と統合後の命題を独立したAIにも点検させ、単元の支点、微分の向き、特殊化後の核であることを明記した。
- cyd-main、cyd-boundary、cyd-kernel、cyd-padding ではDPRMの適用、非負値域への変換、自然数入力で $y=1$ が必要なこと、各語での一次式、帰納的可算性と判定可能性の差、任意の最高幅への移送を確認。固定した関係行列の核は、追加の生成元の自由性を正規語で、尽くすことを級数で検査した。文字数を一増やす際は $ab$ に重複がなく、二増やす際は移送前の自由な文字一つを使う。非二項係数型であり、主予想は未解決。
- [十八文字の例の検算](../code/verify_cyclic_decision.py) はルートから `python3 -B code/verify_cyclic_decision.py` で実行。巡回微分を再構成し、各幅の全位置での関係行列を整数の分数なし消去により有理数上で検査した。幅零〜三は $1,18,306,5185$。幅四は $1$ で $87841$、$2,-1$ で $87840$ となった。停止問題の固定多項式の展開やその族の実数値計算を行ったわけではない。外部入力は [LITERATURE](LITERATURE.md) 参照。全依存の監査、形式証明、先行研究との新規性比較は未完。

v0.89をルートの `latexmk papers/as-decidability.tex` で816頁に組版し、PDF、SyncTeX、355〜360頁の表示を確認。最終ログに未解決参照・引用、重複ラベル、欠字、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。206 TeXファイル・1724ラベルに参照欠落と重複なし。変更したMarkdownのローカルリンク先を確認した。

## 余核と随伴素点

- [cor-width、cor-source](../papers/sections/cokernel-recognition.tex) の左右の複体、余核の双対、内部次数の重複度、頂点ごとの行列積、増大を含む漸化式、初回非線型段と最初の超過の一段の差を点検した。独立したAIによる点検でも次数のずれを確認した。初回幅と初回段は別々に最小化する。
- [有理数上の検算](../code/verify_cokernel_recognition.py) をルートから `python3 -B code/verify_cokernel_recognition.py` で実行。既存の四窓 $t_*=36107/31164$ の関係から有理数上で右複体の微分の階数を求め、二種類の余核の合計次元を幅一〜四で $16,88,272,632$ と $60,196,444,840$ と再現した。幅四の予測値は $628,836$ で超過はどちらも $4$。内部幅六までの行列と $L_3$ の幅七に必要な $A_3$ だけを使った。一般定理の証明や全幅の判定はこの有限計算に依存しない。
- [cor-ass、cor-torsion、cor-sharp](../papers/sections/cokernel-recognition.tex) の初回失敗成分の生成点、最小複体と切断の順、深さ零と正の場合、最高次数に残るsocle、随伴素点の局所化、被約性が要る箇所を独立したAIを含めて点検した。因子数の下限は五頂点の幅四の表示を列行列に直接還元した。二項係数型での下限は未証明。全対象の有効停止、全依存の再監査、形式証明、新規性の確定は未実施。

v0.88をルートの `latexmk papers/as-decidability.tex` で810頁に組版し、PDF、SyncTeX、350〜354頁の表示を確認。最終ログに未解決参照・引用、重複ラベル、欠字、overfull、LaTeXエラーなし。既存の旧式フォント命令の警告は残る。205 TeXファイル・1716ラベルに参照欠落と重複なし。変更したMarkdownのローカルリンク先を確認した。

## 係数の分解と打切り

- [cfp-local、cfp-persistence、cfp-curve、cfp-cutoff](../papers/sections/central-fp-test.tex) の特異局所環での有限自由分解と深さ、分解の左右、全内部次数の有限次元性、相補幅の双対、socleの本質性と延長、$d=1$、零化イデアルでの二段のずれ、$U_b$ 自身の閉点と全点の区別、台の等式を独立したAIによる確認を含めて点検した。一般の多頂点で左右のEuler標数の成分の和が同じという仮定は置いていない。全対象の生成幅の算法、依存全体の再監査、形式証明、新規性の確定はしていない。

- [cfp-ms](../papers/sections/central-fp-test.tex) の一次資料と仮定、双対の反交換の符号、両側単射、第二段の台、追加変数での全幅の分解を点検した。独立したAIの指摘を受け、係数上の自由性を必要としない逆写像と符号付き恒等写像を明示し、Hilbert級数の名称を訂正した。二項係数型の反例ではない。

## 任意次元の剛性

- [cr-rigidity、cr-open](../papers/sections/cobar-rigidity.tex) は独立した複数のAIによる論証の点検を含む。bc-balance のうち両側完全な対象の比較にcoherent性を使わないこと、左右の候補複体と有限半自由分解の対応を確認した。$I$ の二つの双対における左作用、右完全性による評価、導来テンソルの下端、切断の射の零化、随伴の符号、相対係数の基底変換、開性の帰納を照合した。wfd-main の各色への適用では二次性とNoether性の仮定は不要である。全正則点での両側coherent性、有限判定の有効性、全依存の監査、形式証明、新規性の確定を含まない。

## 両端の微分と正の段

- [te-edge](../papers/sections/tor-endpoints.tex) の対角分解の二乗の同側・交差の符号、幅零への射、半自由性、両端での閾値、原始元の内部の一意性、頂点別の係数の移送を独立したAIの確認も含めて点検した。固定した内部次数で元を選び直すので、次数を越えた代表の両立性は不要である。
- 同節の te-euler、te-main、te-dual、te-flat の正の切断と零行、加法関数と各行・列の最終多項式、左零化イデアルの両側有限表示、値域の切断で最高欠損と最後の最大増大列が異なる場合、双対の左右と評価、正の切断の双対の最高段と随伴の単位、相対コバールからの二つの擬同型を独立したAIによる点検も含めて確認した。wfd-main と wfd-recognize には各因子の二次性を前提とせずに適用した。形式証明、人間による査読、全依存の監査、新規性確定はしていない。

## 単独の有限欠損と任意個の重み

- [bc-finite、bc-balance、bc-prime、bc-growth](../papers/sections/bounded-cobar.tex) について単純加群の両分解の微分とシフトの符号、内部次数の切断と両側の作用、導来評価、局所化の平坦性、二重双対の隅、負のExtの矛盾、零化イデアルの有限表示を点検した。独立したAIによる確認も含む。右加群の自己準同型の表記を訂正し、通常の連接とコバール積の符号の比較を次節に明記した。
- [wfd-edge、wfd-main、wfd-recognize](../papers/sections/weight-face-descent.tex) の最初の色の条件、縮約、純色商への射影と末尾の余作用、反対側での重みと基底、昇順対を直す方向、加群の核の有限生成性を独立したAIの検討も含めて照合した。最後の有限判定は正則点の二次双対の環論的仮定と四次元入力に依存する。
- python3 -B code/verify_weight_face.py を実行しPASS。五重み $(-3,-1,0,1,2)$、重複度 $(1,1,2,1,1)$ の双方向補正を含む例で、法1009、幅五以下の積の結合性と重み、商加群のbarの階数を検算した。各色で調べた商加群の鎖空間の合計次元は順に56308、50165、39816、35472、31602。正の重みは全て消滅、重み零はホモロジー次数・内部次数別に因子のbarと一致。これは独立の有限検算であり、全次数の証明、全依存の監査、人間の査読、形式証明、新規性確定とは区別する。

## 導来切断と全非対角列

- [vn-euler、vn-main、vn-fiber、vn-open](../papers/sections/vertical-nilpotence.tex) の半自由分解の上限、係数の捩れのとき頂点ごとの交代和が零になる箇所、$J$ の作用によるSerre商での加法性、台による帰納、全幅同時の一般直線、平方零イデアルの有限表示性を点検した。独立したAIによる点検も行い、非可算性と冪指数の範囲を明記した。
- vn-orbit、vn-support、vn-drop についても独立した二つのAIの点検を含む。最高次係数の規格化、周期列の差分、最大非零段の左完全性、切断濾過と左作用、最大隅の生存を照合した。vn-path の各頂点の単純性、経路の合成と冪の商を確認した。低成長層での反復、相対仮定の自動性、全依存の再監査、人間の査読、形式証明、新規性の確定は未了。

## 平方根による次元帰納と一頂点化の障害

- [wsr-main、wsr-effective、wsr-two、wsr-obstruction](../papers/sections/weight-square-root.tex) の微分の位置と符号、奇部分の消去、二次性と全対角核、完全対合、第二コピーの位置、奇置換の重なり・縮約階数・点対の後続を点検した。二つの独立したAIの点検を含む。追加の wsr-unfold では $\gamma$ による基底の輸送、二行列が互いに逆となること、元の複体との各有限区間での比較を確認した。
- `python3 -B code/verify_weight_square_root.py` を実行。$m=3,4,5,6$ の元の重なりは順に35、56、84、120個、二頂点の各始点では20、35、56、84個。補正係数 $c$ の整数係数多項式での両端からの還元、二次関係の直交性と階数、$c=1$ の相補対合を検算し全てPASS。全 $m$ の証明と平方根の不存在は本文の議論による。二頂点全体の有限認識、全依存の監査、人間の査読、形式証明、新規性の確定は未実施。

## 重み零環による正則性の認識

- [wzr-reconstruct、wzr-main、wzr-first](../papers/sections/weight-zero-reduction.tex) は有限周期の全頂点を合わせた指標、左右の自由基底、頂点移動とねじり、$R'f_j$ への作用、複体の零重みと非零重み、写像錐の初回次数を照合した。独立した二つのAIによる点検も行った。最上段の左頂点が $p+d$、最初のTorの対応が $h\mapsto n-h+2$ になることを確認した。$T$ の単射性を仮定する環の埋込みを用いていない。
- wzr-negative の逆級数の符号、非負係数、収束半径での有界性と再展開、劣指数増大が必要になる箇所を点検した。$R$ の劣指数増大や全Torの帯の有限検査は証明していない。
- 既存の python3 -B code/verify_weight_end_descent.py --max-degree 5 --prime 1009 の全項目を再実行してPASS。これは端加群と既存の有限例の検算であり、重み零環の定理の証明は上記の論証による。全依存の再監査、人間の査読、形式証明、新規性の確定は未実施。

## 素性による降下と欠損の持続

- `weight-end-descent.tex` の `wed-ann-free`、`wed-prime`、`wed-separated-ideals`、`wed-induced` を通常graded版・有限周期版で直接証明し、別のAIが独立に点検した。全頂点和Hilbert級数の周期係数、反対代数の中央因子、正負の零化イデアル、$(AN)(KA)=0$、折り畳んだ単位的環についての素性を確認した。prime帰結はFrobenius対合の追加なしで成立し、両側イデアル自身の正負分離と逆積の零性にはFrobenius対合を使う。
- $T_X\subset A$ の分裂、$C=A/(ZA)$ の左 $D^!$ 作用、$N=B\otimes_S T_X=B\otimes_{D^!}C$ の左右・頂点・重みを照合した。$D^!\subset A$ や $B$ の自由性は仮定していない。非零 $\lambda_p$ の選択と語の書換えの停止は、PBW基底の独立性を要求せず確認した。
- `wed-defect-persistence` は最小分解で最大シフトを持つ項の最高次数成分から直接証明した。`wed-end-finite` は一変数道代数上の有限生成から $B$ の有限次元性を得て持続性と矛盾させる。これは右 $A$ 上有限生成という条件ではない。無限に続く多項式増大の障害の不存在は未証明。
- 文献はKWZのDefinition 0.9 / Question 5.15、Avramov–Peeva Corollary 3、Jørgensen・Dong–Wu・Wu–Yiの正確な仮定、Reyes–Rogalski §5末、Chen–LiuのNoether仮定を比較した。APは検索索引に収録された一次本文の読解でありPDF画像照合ではない。詳細は [LITERATURE](LITERATURE.md)。
- 追加二次作用条件が既存の $J^\perp$ へ戻ることを、`wfb-defect-r`、`wfb-defect-q` の二つの合同式から帰納的に照合し、NOTESに停止理由を整理した。今回の新結果は証明の読解・独立点検によるもので、新しい反例の計算や形式証明は行っていない。新規性の確定、無条件のKoszul降下、一般次元の全候補認識も未解決である。

## 端加群による降下、自己準同型環、因子の除外

- [weight-end-descent.tex](../papers/sections/weight-end-descent.tex) の通常graded版・有限周期indexed版を全文読解し、別のAIによる独立点検も行った。左中央因子上の自由性・射影性、両側bar分解、重みの異なる行間での高次微分の消滅、双対加群 $A/(ZA)$ の左右、$U_q$ の頂点移動を確認した。周期分解の左中央線型化や中央移動の関係保存は使わない。`wed-band` の短完全列からの全Tor欠損幅一とEuler等式、零化イデアルの重み・初出次数も独立に照合した。
- `wed-noether` の既存 `is-path` への適用を点検した。二項係数型FrobeniusとKoszul性からAS性を得て、明示した双側indexed Noether仮定の下で合成可能な経路の積を非零とする。`is-path` の本文と適用仮定を確認したが、その半素性・局所双対の全依存を今回一から再監査したわけではない。Noether性の自動性・有限認証は未実施。
- [weight-endomorphism-obstruction.tex](../papers/sections/weight-endomorphism-obstruction.tex) の自己準同型環の分解、非零中央補正による一次生成の失敗、零補正での両側イデアル化と商へのKoszul降下を読解した。Polishchuk Theorem 1.2の左右を原論文で確認し、反対代数へ適用することを明示した。NOTESの正規性・安定自己準同型・正Ext・高次積の次数制約も読解した。Yoneda積や全derived Endの形式性は同定していない。
- [weight-factor-obstructions.tex](../papers/sections/weight-factor-obstructions.tex) の第一切断と一次乗法の階数の一致、四例の除外、始点別Torからの最小周期四を読解した。周期の最大公約数には選んだ移動同型の可換性は不要である。既存四例は全ての総幅で因子にならず、六文字の相殺計算への入力としての利用は停止する。別因子を仮定した八文字の流入寸法は存在主張ではない。
- `python3 -B code/verify_weight_end_descent.py --max-degree 5 --prime 1009` を実行して全項目PASSを確認した。有理係数の四文字補正例で左右の $x$ 乗法の階数8、端商上の右作用の階数1、自己準同型環の内部次数別次元 $(1,2,3,1)$、正Extの移動前次元 $(1,2,2,1)$ を厳密計算した。六文字の既知Koszul例では $\mathbb F_{1009}$ 上で $L_Z$ と $R_X$ の次数一〜四の核が零であることを確認した。除外四例では各点の三次小行列式80個が全て零、指定した二次小行列式が $1,1,25,25$ と確認した。全次数の乗法単射性や未知の拡大の存在を計算で確認したものではない。
- BGS §2.14とReyes–Rogalskiの一般syzygy基準を一次資料で比較し、既知手法と本稿の端両側加群による中央Torの抽出を区別した。証明支援はAIによる読解・独立点検であり、形式証明、人間による査読、新規性の確定、全候補の有限cutoffは未実施である。

## 現行主稿の組版・参照

v0.87の主稿全体をルートからLuaLaTeX・latexmkで806頁に組版し、PDFとSyncTeXを確認した。最終ログに未解決参照・引用、重複ラベル、欠字、overfull、LaTeXエラーなし。既存の旧式フォント命令 \rm の警告は残る。389〜393頁を画像で確認した。204 TeXファイル・1710ラベルで参照欠落・重複のないことと、変更Markdownのローカルリンク先を静的に照合した。完備したLuaLaTeX環境での再現コマンドは `latexmk papers/as-decidability.tex`。

## 初回相殺の圧縮と二方向補正

- [weight-transgression.tex](../papers/sections/weight-transgression.tex) の全証明を読解し、独立したAIによる全文点検も行った。二次関係の交叉と対角Tor、前二段からの核再帰、初回障害への総流入階数、線型Koszul部分の次数の一段のずれ、摂動の符号、次微分の核を用いたSchur補元を確認した。初回次数を指定する定理であり、一様cutoffは得ていない。
- [weight-feedback.tex](../papers/sections/weight-feedback.tex) の一般係数族と全重複度への拡張を読解し、独立したAIも欠陥公式・通常tensor積・全階数の開性・有限位数の系を点検した。正規語、Frobenius対合、色濾過によるKoszul性、量子点から全位置階数の開性、有限位数の中央移動を確認した。良い開集合の具体的な補集合や、特定の非零有理パラメータでの全切断階数を計算したものではない。
- `python3 -B code/verify_weight_feedback.py` は $\mathbb Q[u,v,b,c]/(v^2-u^2+bc)$ 上で全27曖昧性、次数列 $(1,4,6,4,1,0)$、対合行列式 $1,u^3v^3,-u^6v^6,u^3v^3,1$ を厳密に確認した。三次還元を含むため、二次Gröbner基底の検証とはしない。
- `python3 -B code/verify_weight_diagonal.py --max-degree 7 --prime 1009` は通常gradedな六文字の既知Koszul例で、内部次数2〜7の全対角重みを厳密有限体計算した。総次元は21、56、126、252、462、792。七次の重み零は928行680列、核200である。二次核の再帰と前段の指標数値は別のAIも独立に照合した。この正例の中央因子はKoszulであり、実相殺の構成ではない。
- $\operatorname{Tor}_{6,7}$ の6次元障害を持つ中央因子に関する $200\le\kappa\le206$ は、別の切断階数・二周期適合因子を仮定した数値目標である。既存四例は不適合と確定した。別の拡大の存在、各核次元の実現可能性、全 $Q_d$ の停止性、形式証明、新規性の確定は未実施である。

## 重み商、初回障害、四文字共鳴

- [weight-quotient-recognition.tex](../papers/sections/weight-quotient-recognition.tex) の全証明を読解し、独立したAIによる論理点検も行った。純色商の二次性、初回の混合成分の対角集中、重みによる純色位置の分離、商への濾過bar写像の自然性、全有限次数の同値、四の因子だけで同じ $N_4$ を使える点を確認した。混合流入の次元上界は実際の微分階数ではない。
- [weight-quotient-examples.tex](../papers/sections/weight-quotient-examples.tex) と [weight-quotient-obstruction.tex](../papers/sections/weight-quotient-obstruction.tex) の一般 $m$ の証明を読解した。PBW、Frobenius、全位置切断階数の開性による移送、indexed非分裂、点対応からのトーラスの制約、端除去商のsocle、SL退化を確認した。トーラスの主張は別のAIが独立に点検した。通常gradedな埋込みの不存在を任意のindexed埋込みへ外挿していない。
- `python3 -B code/verify_weight_quotient_examples.py` を実行し、$m=4,d=6$ の非分裂商族について形式パラメータ $t$ のまま56個の三文字critical overlapと最高次対合の64行を確認した。縮約階数、非分裂、トーラスの全主張を計算で確認したという意味ではない。
- [four-block-neighborhoods.tex](../papers/sections/four-block-neighborhoods.tex) の一般共鳴計算と小次元開性の移送を独立にも点検した。`python3 -B code/verify_four_block_resonances.py` で $(s,m)=(1,3),(1,4),(2,2),(4,0)$ の候補重み357、644、1710、12840個を全列挙し、共鳴12、12、24、48個、格子階数3、3、6、12、全共通倍率1を確認。最小例は独立の有理数演算でも一致した。一般次元の定理は本文の証明による。
- $N_4$ の数値探索、全既存証明の再監査、全旧計算の再実行、形式証明、人間による査読、新規性の確定は未実施。四次元外部入力と上流幾何学的被覆の確認範囲は下記の通り。


## 四次元入力、軌道閉包、有限安定化群

- [small-block-recognition.tex](../papers/sections/small-block-recognition.tex) の `sbr-block` は低次元入力の所在、全順序の積、純色の周期表示、有限bar条件の比較を点検した。`sbr-open` では相対内部と `cd-test`、`sbr-saturation` では閉軌道に同じサイズの積の代表が残る段を確認した。四次元入力と半安定性入力を分離している。上流の幾何学的依存を全て再監査したわけではない。
- [orbit-closure-certificates.tex](../papers/sections/orbit-closure-certificates.tex) は独立のAIによる全文の論理点検を実施。射影軌道写像の次数上界、外点分離、核と評価行の階数条件の向き、同じ閉包から同じ軌道を得る段、認証族への退化の健全性と冪等性を確認した。全入射関係の閉包を固定始点の閉包としていない。
- [finite-orbit-bounds.tex](../papers/sections/finite-orbit-bounds.tex) は森ごとの微分の階数、独立な方程式の選択、多重斉次Bézoutの係数、無限位置別スカラーの除去を点検した。一般の全族における同型入射の固有性は主張しない。
- `python3 code/verify_orbit_closure_kernel.py` を実行し、2×2行列の160個の非零対象について次数二の軌道閉包の核による判定と行列階数を照合した。次数一では不十分な例も検出した。巡回交叉数を独立な整数展開で照合し、$B_3=739162$、$B_4=4854133484555664$ を得た。これは一般定理の計算的証明でも、AS認識次数の計算でもない。
- $N_4$ と $N_*$ の数値探索、全旧計算の再実行、全既存証明の再監査、形式証明、新規性の確定は行っていない。NOTESの有限欠損幅の観察は演算の入力数を制限する標準次数計算であり、相対有限生成を証明していない。

## 全候補での高い段の微分と移動する直線の例

- [ns-main](../papers/sections/np-socle.tex) では $j=2,d,d+1$ の両端、左右の分割の位置、$w_p$ と $w_{p+1}$ のそれぞれで使う上端の完全対、全微分の符号を照合。最上段には入る境界がなく、左次数最小の項で単射がある。$d=3$ では第2頁まで残り、$d=4$ では第3頁まで残る。正則性や右作用の可逆性を前提にしていない。始点ごとの非消滅を一つの微分の全射性とはしていない。
- [nl-main](../papers/sections/np-lines.tex) は構成の独立点検を含む。三交点の移動、次数六の切断、非自明な次数零の束、三文字・四文字の評価の始点、変数の並進と係数変換、共通零因子の移動を点検した。$K_i/gK_i$ は $S_i/gS_i$ の部分加群とは限らず、核 $gS_i/gK_i$ と商の両方を用いた。二種類の点を分離する切断と乗法による一次元対二次元の矛盾を確認した。別の証明を NOTES に記載した。この列が隣接条件を満たさないことから、同じ正則点の他の列まで排除していない。
- v0.76 はルートから latexmk で729頁に組版した。最終ログに未解決参照、重複ラベル、欠字、overfull なし。356〜358頁、366〜370頁の画像を確認。全依存の再監査、形式証明、人間の査読は未実施。

## 中心元の安定核に必要な二種類の点列

- [nk-points、nk-tail](../papers/sections/np-kernel.tex) は、文字の作用が零の因子と点列の区別、有限被覆上の飽和した旗、引戻しと係数変換で Ext の消滅および全点の共通核の消滅を戻す段を点検した。単に一般点で生成されたことから各閉点での単射を仮定していない。
- nk-project、nk-main は安定した行の空間から左加群へ移す段、射影の像と周期加群の包含の向き、内部次数を位置に揃える左乗法、二つの濾過の比較、$g$ を逆にした環で付値非負なら元の環に戻ることを点検。隣接条件の評価前に残り $n-2$ 文字で分母を消す。独立のAIによる論証の点検も実施した。両条件が同時に成立する作用の存在や、これが全被覆に十分なことは示していない。
- v0.75 は日本語TeXの探索先を設定してルートから latexmk で725頁に組版した。最終ログで未解決参照、重複ラベル、欠字、overfull なし。363〜366頁の画像を確認。全依存の再監査、形式証明、人間の査読は未実施。

## 非周期の列での中心元

- [nc-slopes、nc-translation、nc-powers](../papers/sections/np-central.tex) では草案を分担して独立に論理点検し、本文で再確認した。閉路の分母上界、冪零時の旗、左からの正規化と二つのグラフの収縮、逆行列との可換性、重みの小数部分と剰余での並進幅、台の包含から等号への移行、$b\lambda,bc/3$ の整数条件を確認。最小の $\lambda/(1-c)$ を使うことで分母を払う前の全成分に共通の付値下界がある。両端だけを固定精度で近似し、同じ重みの部分から射影比を取る。格子の剰余で最初の次元和が正となることと停滞後の安定性も点検した。
- nc-limit と nc-obstruction では指定元が順極限に残ること、隣接条件が一つの $D_i$ しか使わないこと、有限区間の両端の正規化と線型系の延長、拡大体から周期解を戻す箇所を点検。多項式拡大には包含・射影後の三文字に対してのみ適用する。係数変換を伴う表示の存在と、任意に与えた表示の性質を区別した。
- v0.74 はルートから latexmk で721頁に組版した。最終ログに未解決参照、重複ラベル、欠字、overfull なし。357〜362頁の画像を確認。全依存の再監査、形式証明、人間による査読ではない。非周期方式の被覆の成否は未確定。

## 低成長の昇鎖条件と非対角の二次下界

- [vg-sections、vg-chain、vg-one、vg-lower](../papers/sections/vertical-growth.tex) について、一次の Ext の制限の単射、隣接二次数での切断加群の表示、尾の閉包の安定化、最高次数による順極限への単射、商での片側有限表示性を確認した。安定化から全ての幅へ移す論証と次数二での最大化は独立にも点検した。
- [vf-width、vf-open、vg-cut、vg-strip、vg-thin](../papers/sections/vg-faithful.tex) について、幅の多項式と累積次元の階乗の差、全次数に共通の正則パラメータ、各頂点での左加群の長さ二以上、頂点対の特定を点検した。基底切断と始点別の評価も独立に確認した。形式証明、次数の有効上界、全候補での仮定の検証は行っていない。

- v0.73 はルートから latexmk で715頁に組版した。最終ログで未解決参照、重複ラベル、欠字、overfull なし。308〜310頁、316〜319頁の画像を確認した。以下の旧検証の頁数は各検証時点のもの。NOTES に残した非周期の点の台の議論と最小の片側イデアルの案は未検証である。

## 両側有限表示のイデアルと平坦性

- [vf-ideal、vf-length、vf-faithful](../papers/sections/vg-faithful.tex) で双対を左右両側から計算する箇所、零化イデアルの作用、最小化の順序、Tor と二重双対の作用の向き、頂点ごとの Euler 標数を点検した。二段目の Serre 商の有限長性は第一の商の有限長性から従う。二段目に最高次係数を直接降ろしていない。
- vf-adjunction、vf-generator、vf-socle でテンソルと右随伴が有限表示性を保つこと、低成長の核と余核への適用、Harada–Sai の合成の長さとシフト、単純部分対象を消せないことを確認した。
- vf-product、vf-width、vf-finite、vf-open で極大部分対象の交わりにある単純部分対象の持上げ、左右の頂点への切断、片側の増大が落ちる元のイデアル、幅ごとの多項式の一次の係数、Galois 降下と可算個の条件の一つの閉点への移行を確認した。NOTES の点因子の拡大については、第一支持と第二支持を固定する関係、持上げを次段で変更したときの項を点検した。条件の全対象での成立、上界計算の実装、形式証明は未確認である。

- v0.72 はルートで latexmk が成功し712頁。最終ログに未解決参照、重複ラベル、欠字、overfull なし。311、313、314、315、316頁を画像で確認した。

## 周期解の反例と非周期の有限判定

- [aux-ranks、aux-local](../papers/sections/aux-local.tex) の誘導写像の向きと旗での評価を点検した。[aux-local.py](../code/aux-local.py) を実行し、二つの行列式35、14次小行列式、切断と移動の係数恒等式、両端の階数18を有理数上で確認した。別の解の延長の否定には使っていない。
- [pm-square](../papers/sections/projection-module.tex) は最後に階数が増えない段を選ぶため、作用の次元 $h$ は $r+1$ 以下である。階数の一致で一文字と二文字の右作用、幅零と一の生成関係、長さ $h$ での指定元の非消滅を確認した。
- [pme-bounded、pme-generated、pme-socle、pme-obstruction、pme-polynomial、pme-zero](../papers/sections/pm-elliptic.tex) では中心元で割った分解の行列式、全次数付き加群への延長、有限長層の台の並進、飽和後の次数と共通核、$x_{-1}$ による階数二の束の同型、延長の正則性を点検。多項式拡大の巡回符号と射影の制限も確認した。
- [po-extension、po-main、po-skew](../papers/sections/periodic-obstruction.tex) は任意の有限補助次元と周期について点商の延長、部分束と商束の符号、中心元による三段移動、反対代数での作用の順序、第一因子からの二項の相殺を点検。反例は局所有限な設定であり、無周期列への排除には使わない。
- [np-path、np-rank](../papers/sections/nonperiodic-projection.tex) では最小閉部分を選ぶ際に合成回数の上界を動かすこと、支配的な対応の合成、主開集合の列挙、切断位置ごとの行空間の作用と全始点での共有を確認した。差分零点定理の仮定は [LITERATURE](LITERATURE.md) 参照。これらは数学的な論証の検査であり、形式化や一般の消去算法の実装ではない。

- v0.71 はルートで latexmk が成功し706頁。最終ログに未解決参照、重複ラベル、欠字、overfull なし。324、335、341、344、346頁を画像で確認した。

## 先頭への射影と有限次元商

- [cb-main、cb-first](../papers/sections/compat-basis.tex) で交叉複体の符号、真部分族の同時適合性、右Koszul複体と分配則の核・境界、長完全列の次数移動、一つの射影で各濃度の欠損が零になることと二項係数を点検した。幅一、二と空和を含む。
- [pm-identity、pm-detect、pm-rank、pm-cover](../papers/sections/projection-module.tex) で、縮約の零化空間、隣接位置の零化空間を取る母空間、周期積の非零固有値を残す商と斉次性による正規化、Hankel行列の右作用、可算体上の有限可解性と全候補被覆の区別を確認した。pm-sweep の二項の和と境界での積順、pm-top の非分裂性と左右の縮約、pm-resolution の双対微分と端での切断も点検した。
- [verify_projection_sweep.py](../code/verify_projection_sweep.py) を Python 3 で実行。添字 $a>b$ で $ab=(a+1)(b+1)ba$ の模型について $2\le d\le4$、幅2–6の全6,669語で有理数上の両側の三文字条件と射影の恒等性・値域・各挿入空間の保存を検算した。$2\le d\le100$ の重複度の正値性と末端の数値も照合した。一般証明は本文にあり、この計算は全正則点での有限次元商の存在を保証しない。
- v0.70 はルートで latexmk が成功し695頁。最終ログに未解決参照、重複ラベル、欠字、overfull なし。329、332、334、335頁を画像で確認した。

## 全幅のトレースとスカラーの反例

- [tc-interval](../papers/sections/tc-period.tex) の可算体の埋込みと消去による停止を点検。さらに NOTES で $2d+1$ 辺の指定解を用いる場合に、挿入の向き、二色の最高次の三つの始点、共有位置と最後の交換までの使用範囲を点検した。最短性は主張しない。[tc-trace、tc-finite](../papers/sections/tc-trace.tex) では再帰の切断位置、先頭の逆行列と残りの挿入の可換性、巡回した最高次の係数、逆向きのトレース、位置ごとのスカラー補正が行列式で揃うことを点検した。共通スカラーによる有限位数化は仮定しない。[verify_three_cert.py](../code/verify_three_cert.py) は従来の検査に加え16例と非組紐例で全幅の主小行列式の和を計算し、階乗を掛けたトレース式を整数で確認した。
- [tc-partial、tc-partial-example](../papers/sections/tc-partial.tex) で二方向の部分トレース、軌道微分の転置、トレース零の商と射影の倍率を点検。[verify_partial_trace.py](../code/verify_partial_trace.py) は $S(1,2,3)$ の軌道微分の法五での階数25と、指定した五式から作った30次行列式 $-2^{60}3^{14}7^6 13^4 19^4$ を確認した。これは $q=1$ の独立な排除である。
- [tc-zero-rank、tc-zero-growth、tc-zero-elliptic、tc-zero-simple](../papers/sections/tc-zero.tex) で双対の合成順、支持が二次元なら行列式が零となる縮約を選び階数一・二を分けること、最終の矛盾、部分と商への圧縮を点検した。
- [ss-obstruction、ss-uniform](../papers/sections/sklyanin-slide.tex) で点列の右作用と切断環、共通零化ベクトルの排除、八次元の同型、中心元の核と像、Picard群での符号、長さ二の層の構成と並進のグラフへの降下を点検。中心元の一般階数一の場合は $t=-6$、階数零で一点に二つの直和の場合は $9\eta=0$ の計算を確認した。WWYの照合は [LITERATURE](LITERATURE.md) を参照。[verify_elliptic_reduction.py](../code/verify_elliptic_reduction.py) で有理例の変換と二つの還元を再検算。例外の捩れ位数の一様上界について停止証明までで、数値は未算出。全行列による認証の否定はしていない。

- v0.69 はルートで latexmk が成功し685頁。最終ログに未解決参照、重複ラベル、欠字、overfull なし。延長と新規四節のラベル31個、参照先37個を照合し、317、319、322、324、327頁の表示を確認した。全依存の再監査、形式証明、人間の査読、網羅的な新規性確認は行っていない。

## 三文字の条件の整数位置への延長

- [tc-period、tc-unfold](../papers/sections/tc-period.tex) について、逆向きの移動、往復で最高次より一つ長い交わりが零になる箇所、二色整列の両側の関係、末尾の対合による分離、共役の向き、符号の一様性、境界を含む有限系と消去を点検した。非零スカラーを仮定する。無限安定化群の下での有限周期性は主張しない。
- [verify_three_cert.py](../code/verify_three_cert.py) を再実行。下記の検算に加え、$2\le d\le5$ と $q=-2,-1,1,2$ の16例と五文字の非組紐例で、最高次テンソルの全係数上で移動・往復と共役の式を整数計算で確認した。全ての例で元の作用は一周期であり、非周期解の存在を検証する試験ではない。

- v0.68 はルートの latexmk で675頁。最終ログに未解決参照、重複ラベル、欠字、overfull なし。315–317頁の表示を確認。形式証明、人間の査読、網羅的な新規性確認は行っていない。

## 片側の有限性、特殊ファイバーと三文字の縮約

- [fo-flat、fo-open](../papers/sections/flat-one.tex) で劣指数増大を用いる分母の左右の交換、有限長加群の双対Torと次数別逆極限、有限分解を作ってからの完備化、捩りの特殊ファイバーへの降下を点検。fo-quotient、fo-path は形式直線での次数別階数、商に残る累積次元と閉路の単射性を確認。後者は二項係数型で非可算な剰余体を使う。
- [vg-chain、vg-ann、vg-lower、vg-end](../papers/sections/vertical-growth.tex) は socle の有限次元性、両側の有限表示性と自己準同型への評価、二重双対の端での微分、Euler標数の最高次係数を点検した。正の基底次元での必要条件であり、両側次数付きcoherent性だけからの平坦性は未証明。
- [tc-main、tc-spectrum、tc-point、tc-universal、tc-rank、tc-edge](../papers/sections/three-cert.tex) は再帰での行列積の順序、縮約の両端、一次変化と共役の向き、固有値の消去、三文字の交わりによる商、tp-inject を二度用いる一意性を点検。任意の正則点での存在、一様な補助次元や周期は未証明。
- [verify_three_cert.py](../code/verify_three_cert.py) をPython 3標準ライブラリで実行。tc-not-braid の全125語で組紐差を検算。可換三文字の例で $Q=\operatorname{diag}(1,-1)$ と非可換な作用の三条件を確認し、内部次数1から8までの全1,664基底ベクトルで $dH+Hd=[N]_Q$ と挿入先の交代性を整数演算で確認した。補助次元一、$Q=1$、交換写像の次の辺の線型系を可換点で有理数消去し、$d=2,\ldots,6$ の階数3、18、60、150、315を得た。verify_tensor_test.py も再実行した。

- v0.67 はルートで latexmk が成功し673頁。未解決参照、重複ラベル、欠字、overfull なし。304、308、310、314頁の表示を確認した。形式証明、人間の査読、網羅的な新規性確認は未実施。

## 初回障害・相対平坦性・重複する重み

- [tt-depth、tt-first、tt-component](../papers/sections/tensor-test.tex) は二つのスペクトル系列の端、最小複体の長さ、bar障害と右Koszulホモロジーで一段ずれる添字を点検。tt-segre の有限表示は関係を切断の両側と境界に分け、平坦性を使わない。tt-central では根基と無限交叉の順を区別した。
- Python 3、SymPy 1.14.0 で [verify_tensor_test.py](../code/verify_tensor_test.py) を実行。tt-unbounded の始点0終点3の全経路の表示について $0\le k\le12$ で $\mathbb Q[u]$ 上のSmith標準形、接尾語の単元小行列式と商写像を検査。二項複体の $1\le q\le8$ 乗で共通係数を外した微分の符号、合成零、階数を確認した。一般の指数は本文の証明による。
- [rc-base](../papers/sections/relative-cobar.tex) の分割の符号、写像錐の幅零部分、左右の比較と帰納の向きを確認。[rf-flat、rf-open](../papers/sections/relative-flatness.tex) は頂点単純の両側の分解、完備化と各次数での極限、単射包での冪零性、素商での局所化と二重双対の端、頂点ごとのEuler標数、パラメータによる逐次降下、被約閉部分族への帰納を点検した。一般の開性や有効な次数上界を得たとはしない。
- [wb-simple、wb-factor、wb-ordered、wb-three、wb-retract](../papers/sections/weight-blocks.tex) で、最低重みの語の存在、部分積の独立性、純色の関係の濾過、三次元の全スライスの階数、二次性を使う箇所を確認。既存の verify_cyclic_trace.py も再実行した。中間の大きな色での無条件の逆向きは未証明。
- v0.66 はルートで latexmk が成功し660頁。未解決参照、重複ラベル、欠字、overfull なし。228、231、294、297、300、302頁を画像で確認した。人間による査読、形式証明、全結果の新規性調査は未実施。

## 巡回行列式の剛性、重みの一致、平方補正

- [cy-trace、cy-rigid](../papers/sections/cyclic-rigidity.tex) は Fourier 展開での行列積の順、第二極での補間係数 $\rho$、積分路を回したときの $-\sin(\phi/2)/\pi$ の符号を独立に再計算。最初の差の次数を $k$ とし、$k$ から $2k-1$ までの各次数で始点平均を消し、$2k$ の差の幅一が消えることを点検した。cy-exterior の凸性の向きと最低項の非相殺、cy-order の一方向の整列、純色への制限による極の上界、cy-bound の有限段階での同値を照合した。
- [verify_cyclic_trace.py](../code/verify_cyclic_trace.py) を Python 3 標準ライブラリで実行。$3\le d\le9$ で幅 $2,\ldots,d-1$ の各始点平均零の全空間に対し級数を直接展開し、最初の $d$ 個の係数から補間した二次形式の負定値性を整数演算で検査した。最大は56次行列。各行列要素で次の係数の予測値も直接計算と一致。幅一から $d$ までの線型項の検査も実施。これは Fourier 分解・留数計算から独立の有限検算である。
- [cy-jump、cy-profile、cy-second](../papers/sections/positive-jump.tex) では全行幅一定の置換の一意性、より低い正の増分の除外、相補区間の添字、二つの積の単射、跳びが部分的に零の場合の第二位置の選び方を点検した。上記スクリプトで $2\le d\le8$ の対角の二通りも含む全ての行列式の項を調べ、各位置の被覆数、区間内順位、超過が一の項の互換と跳びの位置を確認した。
- [cy-square](../papers/sections/square-limit.tex) は帰納法で使用可能な交換を小さい添字に限定し、平方を置き換えて小さな重複を得る箇所、右と左の零化空間、最高幅での二乗和の増加、極限での二次性の再確認を点検した。量子点への退化と元の点の量子点への同型は区別する。
- v0.65 はルートで latexmk が成功し646頁に組版。未解決参照、重複ラベル、欠字、overfull なし。220–227頁の表示を確認した。人間の査読、形式証明、全旧計算の再実行、網羅的な新規性確認は未実施。

## 色の積分解の強制と一辺での判定

- [cf-top、cf-pole、cf-product](../papers/sections/color-forcing.tex) の片側の延長、各部分集合の最高次の行列式の符号を絶対値で比較する箇所、完全対合に使う始点、最小周期での逆行列と整列した語による上界、二周期での幅二の係数を照合。cho-mean は指標分解の検査だけで使えることを確認した。cf-edge は $U_{d,d}$ における一辺への射影の有限指数性と、$B$ 上の跳びの一致が必要な次元を点検。cf-lie はトレースの規格化と指数写像のスカラー性から整数重みへ戻る論証を点検した。
- [cf-perfect、cf-coherent](../papers/sections/color-perfect.tex) の二重bar複体の次数のずれ、右から先にホモロジーを取ったときの高次微分、最終射影項が全頂点を覆うこと、片側の核の生成元が第二次数の最小部分に降りることを照合。正則点での主張であり、片側coherent性を一般の対象について証明したものではない。
- SymPy 1.14.0 の整数多項式で二周期の幅二係数 $b_0+b_1-m^2$ を確認。巡回行列 $S$ の大きさ $1\le h\le8$、$1\le m\le12$ で $\sum_k\binom m k(-t)^k S^k=(I-tS)^m$ を展開比較し、$\det(I-tS)=1-t^h$ を確認。$2\le d\le12$、$1\le m<d$ の66分割で $2\le k\le d$ の $\sum_j j\binom m j\binom{d-m}{k-j}=m\binom{d-1}{k-1}$ を検算した。
- cf-lie では $2\le d\le7$、$M=I+\sum_{i=1}^{d-1} i E_{i,i+1}$、$R=(I\otimes M)\bigwedge^2\mathbb C^d$（交代テンソル）で $R$ から商への線型条件の階数が全変数でも $Y$ だけでも $d^2-1$ であることを有理数上で確認。全ての $a+b=d$（正）について $X=\operatorname{diag}(bI_a,-aI_b)$、$Y=MXM^{-1}$ を代入し、線型条件、二次式と $\operatorname{rank}(X+aI)=a$ を検算した。いずれも一般証明は本文に置く。
- v0.64 主稿はルートの latexmk で638頁に組版。未解決参照、ラベル重複、欠字、overfull なし。214–220頁の表示を確認。人間の査読、形式証明、全旧計算の再実行、網羅的な新規性確認は未実施。

## 閉軌道での認識・積の極限・三位置の障害

- [fc-profile、fc-four](../papers/sections/four-closure.tex) の等号図形と同重み内での基底の選択、幅二の随伴次数から全幅の書換え、三重のときの flag-equality と BP94 適用の向き、Smith標準形での共通極限を確認。全正則点への適用は nc-p3 の thm:all-as-semistable の仮定と結論を再照合し使用した。外部証明の全依存を再監査していない。
- [pc-product、pc-small](../papers/sections/product-closure.tex) で純色の各始点の最高次、行列式の巡回積、幅二の下界、幅 $m_c+1$ の消滅と右からの補元による単射を独立に点検。cy-product では各巡回語で高々一色が分離すること、二つの群での外積の下界、補幅一の特異値調整を確認。cl-transfer、cl-incidence は商に入れる閉集合、有限段階の包含の向き、像同士が包含するときの元の添字を照合した。
- fr-zero の最小傾き商と圧縮上界、tr-classical の影の下界と Weyl 行列の安定化群、tr-gap の二つの射影を点検。bp-parabola は共役による列の階数と等号部分空間の議論、bp-multiplicity、bp-purity は単純因子の内積、長い交わりの最小点の比較と両係数を独立に照合した。
- [verify_limits.py](../code/verify_limits.py) を Python と SymPy 1.14.0 で実行。非対称で対角外が偶数の図形11個（転置を除く）、$d=7,8,9$ の fr-single の全差、$5\le d\le64$ の三種類の影、五次元の切断階数 $10,10,5$ と二次元商の階数3、三位置の部分トレース、5から31までの素数で反射と位相の三乗を整数・有理数で検査。一般式の根拠は本文に置く。
- ルートの latexmk 成功、633頁。未解決参照、ラベル重複、欠字、overfull なし。182、185、189、206、208、211、213頁の画像を確認。人間の査読、形式証明、新規性の網羅的な確認は未実施。

## 最小周期、残り二位置と一切断の等号

- §22 の br-last、br-period、bp-edge、bp-count は二位置での重み、同型を両側に反復する際のユニタリ性、Weyl行列の共役の二因子、剰余類の冪と基底置換の両方向、indexed類と移動軌道の個数を点検した。bq-equality、bq-last は先頭からの部分トレースの二式、等号を接条件とともに移す過程、二次性を仮定する前の階数の下界と軌道への逆構成を確認。漸化式の係数は SymPy でも恒等式として照合した。
- [整数検算](../code/verify_braid_windows.py) を拡張して全体を再実行。$4\le d\le64$ で bp-edge の条件に合う全1,215組の基底置換を全添字対で検査し、冪零の場合の辺の同型条件による計数・初回の再現と公式が一致した。複素基底変更の不存在は本文の証明による。
- ルートから latexmk 成功、614頁。未解決参照、ラベル重複、欠字、overfull なし。176〜180頁を画像で確認した。人間の査読、形式検証、既存の周期例との網羅的な比較は未実施。

## 組紐関係と半安定な延長

- §22 の bn-mixed、bn-regular、sb-rigid は部分トレースの向きとブロックの直交性、積の随伴性、結合子のイデアル、交わりの一次持上げから固有値変化の四次上界、内微分と接空間を点検した。sb-window、bn-open では末尾二辺を復元する順序、巡回する対、各内部次数でのbar比較、非ユニタリの場合に片側だけの部分トレースを使う箇所を確認した。
- [検算](../code/verify_braid_windows.py) を NumPy 2.3.5、SymPy 1.14.0 で実行。bn-cycle の d=4〜8 で対合、ブロック直交性、組紐関係、射影安定化群のLie代数の次元一を確認。bc-class は d=4〜20 の許容される100組について積の添字と零条件、安定な次辺が存在するときの組紐関係、冪零性との一致を整数検算。一般の行列環判定器の実装や、右側不安定な全延長の排除は含まない。
- br-moment の帰納式と二つの跡、br-bound の平均と二乗平均、br-transfer の商と双対の向き、br-half の添字を確認。別に SymPy で分散の上界からの有理式と閾値、bc-class の組紐関係の行列差の全成分の整除性を恒等式として検算した。
- ルートから latexmk 成功、610頁。未解決参照、ラベル重複、欠字、overfull なし。165、168、170、173、175頁を画像で確認した。形式証明、外部査読、文献での優先性の確認はしていない。

## 相補切断・色の復元・射影後の重なり

- §22 の cc-orbit で最大外冪の両因子の有界性、射影安定化群からの持上げ、閉包の両包含を確認。cc-four の表は非増加な四行（各 0 から 4）の全70通りから、各閾値以上で真部分図形が閾値未満のものを抽出し、転置を含めて順に 2,4,6,6,4,2 個と一致。cc-product は平均の係数と色語の射影の仮定を確認。
- cu-product、cu-period で片側縮約の欠損、混合核が直線の場合の幅二の核、三次の二通りの交換、基準辺を固定した倍率補正を点検。po-bound、po-three はせん断での境界の割当、部分トレースの規格化、濾過の傾きの総和と定数を確認。補助的に $7\le d\le144$ で小領域の全格子点の移り先を整数検算した。
- ルートから latexmk 成功、599頁。未解決参照、ラベル重複、欠字、overfull なし。175、177、179、182頁を画像で確認した。外部定理の全依存の再監査、形式検証、査読はしていない。

## 量子点の近傍・三次判定・一辺の障害

- §22 の qn-trace、qn-quantum では交換の圧縮の三つのトレース、部分転置のスペクトル、射影商のトーラス固定点と捩りを確認。qn-open の中山の補題、sw-pair の開像から一つの隣接条件で延長する手順、qi-components の交叉の逆像と閉包、qi-orbit、qi-model の軌道と消去の順序を点検した。
- pp-plane から pp-single は移動の次数、外積作用による自由性、最高次での両側零化域、超平面による中心化と共役退化を確認。pp-cubic の両方向とJacobi式、sf-extension の可換な冪零作用の濾過、pp-edge-limit の次元と安定化群も確認した。これらと三次重なり・成分の対応はAIによる独立点検も行った。se-extension は独立点検で全交代化を用いた零化域の推論の誤りを検出し、末尾の対称化の核を直接評価する証明に修正。境界 $2a=d-1$ の先頭項の重複も再点検した。修正後の独立再監査、形式証明、人間の査読、新規性調査は未了。
- `python3 code/hyperplane_edge.py` を SymPy 1.14.0 で実行。第二位置だけを有理数で基底変更し、$[e_1,e_2]=e_1$ と、さらに $[e_2,e_3]=e_2$ を加えた例を比較した。$d=4,5,6,7$ で同一視を復元し、三次の交わりは前者で 4,10,20,35、後者で 3,9,19,34。両例とも中心文字を法とすると外積で、純テンソル関係はなく、中心文字の座標が零なら外積の式、非零なら中心性で点対は比例する。スクリプト自体は超平面・純テンソル・点射影の仮定を自動検証しない。
- ルートから latexmk 成功、589頁。未解決参照、ラベル重複、欠字、overfull なし。159、163、169、171、174頁を画像で確認した。

## 一辺の捩りと素商での双対

- §11 の qe-twist、qe-single、qe-rank は周期を跨ぐ倍率、位置ごとの持上げの変更、bar微分、最大トーラスと隣接二表現を点検した。qe-count は重みの一致式の線型包、二文字の重複度の二乗和、固定した辺上と階数条件を課した全体での既約部分の数え分けを確認。これらはAIによる独立点検も行った。
- §22 の prp-resolution、prp-comparison は有限表示性、変環の両側の仮定、次数付き単射包を、prp-local、prp-concentration は片側分母を払う方向、増大と局所化、集中と平坦次元を確認。osp-growth は頂点ごとの整数性、osp-test、osp-path は検出時の左右と素商のコヒーレンスの継承を確認。片側条件と分母の議論について別のAIによる点検も行った。片側Noetherだけの場合は未解決。
- ルートから latexmk 成功、575頁。未解決参照、ラベル重複、欠字、overfull なし。73、76、137、142頁を画像で確認した。形式証明、人間の査読、新規性確認は行っていない。

## 周期表示の半素性、安定性、同型の復元

- §22 の is-duality、is-goldie、is-local、is-concentration は左右の局所コホモロジーの比較の自然性、単射包による分数環、局所化の側と二重Extの端項、is-semiprime、is-path は零化イデアルの選択、周期列の差分と整数値の加法性を点検した。通常の連結次数付きの場合の外部定理を折り畳みに直接適用していない。
- es-bound、es-pencil、es-product と edge-extend、edge-quotient、edge-example は鉛筆の最大小行列式、斉次経路の分数、両方向の一変数復元、可逆な交換、重みの符号と商の平坦性、二つの非分裂拡大を点検。ここまでの二組の証明はAIによる独立の論理点検も行った。es-detect は零積集合の可構成性と可算被覆を利用。実際の探索上限を算出していない。
- ed-transport、ed-line、ed-strict、ed-four の幅と対合、行列式の指数、乗法像からの復元で使う次点の存在、二次元と余次元二の区別を点検。二項係数の交代和と隣接階数の和は $3\le d\le80$ でも検算。四次元への外部入力は固定版の主張と直接の証明を確認。分岐排除等の長い依存全体の再監査や人間の査読、形式証明はしていない。
- edge-minors の行数、可逆な核直線の復元、各式の次数と安定化群の上界を確認。SymPy 1.14.0 で `python3 -B code/edge_isomorphism.py` を実行し、$d=3,4,5,6$ の置換語の係数 $(-q)^{\mathrm{inv}}$（$q=1,2$）で八つの既知同型を有理数上で復元し、指定を変えた六例で延長不能を確認。全テンソルの係数を最後に照合した。`verify_periodic_bounds.py`、`verify_local_rank.py` も再実行。Makefileの登録確認のみで一括検算は未実施。
- ルートで `latexmk` 成功。最終564頁とSyncTeXを生成し、未定義参照・引用、重複ラベル、欠字、overfullなし。追加節の130、132、143、145頁、同型判定追加後の147、148頁を画像で確認した。VS CodeのUI操作は未実施。

## 二辺への射影、商の表示、中心商と局所反例

- §11 の sw-pair は小拡大の前後での幅四の共通部分、障害の値域と符号、左右の完全性、被約化を点検した。sw-atlas は特異な底での切片の持上げ、飽和開部分の被覆、分離性の閉包検査、有限エタール層の構成を確認。sw-branches、sw-generic-count は正規化の自己交叉、同一成分の反復、幾何生成点から複素点への移行、枠の自由度を確認した。これらは算法の証明であり、任意次元の消去計算を実行したものではない。
- §22 の ct-growth、ct-semiprime で望遠和の間隔、右Noether性の持上げ、有限自由分解の跡、一様右イデアルの単射包と加法性を点検。lr-local では上界と下界を分け、法1009での主列の持上げと全幅での矛盾を確認した。`python3 -B code/verify_local_rank.py` は階数 6,18,6,10,36,54、小行列式の評価階数 15,15,21,28,21,20 を再現。`make -n verify` で登録を確認。一括検算は未実施。
- ルートで `latexmk` 成功。551頁とSyncTeXを生成、未定義参照・引用、重複ラベル、欠字、overfullなし。69、70、72、126、135頁を画像で確認。人による査読、形式証明、全依存の再監査、網羅的な先行研究確認、VS CodeのUI操作は未実施。

## 基底を指定した商、旗の等号と正規直線

- §22 の ft-jumps、ft-sharp、ft-rank の両端からの順序、第二位置での交換、幅三での行列式、任意の色語での語空間からの全射を点検した。ft-extend、ft-quotient は境界の曲線の始点での階数条件、Reynolds平均で得るイデアル、飽和開集合、sw-finite の接空間と不変関数を係数に持つイデアルの縮約を点検した。幾何学的商を構成する算法の停止を示した。一般入力での商環の計算自体は行っていない。
- 同節 nl-search、nl-central、nl-obstruction の部分同型の反復、中心化、二つの反導分の符号、三次の交わり、巡回表示に戻した直線の周期、移動像の三文字の零積を点検した。上の二ファイルは独立したAIによる論理点検を受けた。非零純テンソル関係のない仮定を除去していない。1999年のDerksen原論文の全文は未取得で、著者らの2007年の原稿の該当箇所と書誌を照合した。全依存の独立再検証、人間の査読、形式検証、網羅的な新規性確認は未実施。
- `python3 -B code/verify_periodic_bounds.py` を更新して再実行し成功。各 $3\le d\le10$ で連続区間を伸ばす全順序と周期的な跳びの基底を列挙し、$3\le d\le32$ で中心化後の三次元数を整数で確認した。ルートで `latexmk` が正常終了し542頁とSyncTeXを生成。未定義参照・引用、重複ラベル、欠字、overfullなし。119、120、124、126頁の表示を画像で確認した。全コードの一括再実行、VS Code UI検査は未実施。

## 一辺の有限復元・周期表示・境界の次数

- §11 の sw-window、sw-finite、sw-count、sw-profile で幅 $d$ のbar条件、関係の和の核を生成する二項間の差、三次重なりを保つ変形と双対側の総次数 $d$ のKoszul複体、自由な基底変更と成分数の比較、周期点が属する連結成分の数え方を点検した。有限復元は一意性も延長の正則性も与えない。
- §18 の col-polynomial-cutoff と §28 の fb-polynomial で $b_2=-V_2$、位置別に尺度を合わせた余因子の極の上界、全始点の和、平方数上の補間と端点、多色分割への適用を点検した。五次上界を全候補のKoszul判定には用いていない。
- §22 の pl-finite から pl-stable まで、ブロック数 $k=d/h$、巡回補正の向き、可換な冪零対数と補正の可逆性、閉軌道・有限加群、有限位数化の指数と格子の選択を確認。安定な場合の元の格子への延長と、多安定な場合の一般繊維を保つ格子の取り直しを区別した。flag-equality、flag-kernel の対合・有限差分・核と最初の失敗次数、st-mixed-limit の半単純部分と一次核がある場合を点検した。一般の正規一次族の正則性は未解決。
- 新規六節は担当を分けたAIによる独立の論理点検も行い、適用する剰余体、被約構造、成分の最小個数等を明記した。既存の全依存定理の再監査、人間の査読、形式証明、網羅的な新規性調査はしていない。
- `python3 -B code/verify_periodic_bounds.py` で $2\le d\le32$ の有理数補間と次元式、長さ2から10の全二色語、二次元の二つの記号的な巡回補正を検算。`python3 -B code/verify_closed_boundary_examples.py` も実行し両方成功。`make -n verify` で登録を確認し、一括の `make verify` は未実行。
- 編集終了後にルートで `latexmk` を実行して成功。537頁のPDFとSyncTeXを生成し、未定義参照・重複ラベル・欠字・overfullなし。PDFの66、97、119、122頁を画像で確認した。VS CodeのUI操作は未実施。

## 色付き積の閉性・良い還元・濾過の有限エタール性

- 主稿 §18 の col-specialization、col-product-closed の全証明を書き、純色bar直和因子、全次数の純色経路の自由性、比較格子の両包含と付値の符号、色語によるKoszul複体の濾過、非対角の極を許すトーション計算、交換回数 $O(N^2)$、全始点のEuler等式、$V_1=V_d=0$ と生成函数の次数比較、多色帰納を点検した。独立した二つのAI担当も同じ論証を検討し、現在の仮定で欠落を指摘していない。有限次元の実験から一般定理を推測したものではなく、任意次元の本文証明による。形式証明ではない。 col-boundary-certificate は有効な閉境界の有限個の既約成分に cr-generic を適用して得る。停止保証付き探索の証明と具体的な次数の算出を区別し、後者は未実行。
- §22 の ccr-product、§28 の fb-no-boundary、fb-finite-etale について、最小成分の族の $Q_d$ への所属、特殊点から一般点への各有限bar条件の移行、閉包の境界の固有像、固有エタール射の有限性、不変開集合と軌道閉包上の次数の一致を点検した。次数零を含むこと、$U_s$ が全 $K_d$ を含むとはしていないことを確認した。$U_s$ の有限消去による構成は算法として証明したが、一般dの入力で実際に消去を走らせたわけではない。
- Jara–López Peña–Ştefan と Conner–Goetz の指定箇所、Stacks Tags 02LS・02K9 の一次本文を確認した。刊行版とarXiv版の定理番号の違いをLITERATUREと書誌に明記した。新しい閉性定理の新規性は未確定。
- 主稿 §22 の `ccr-multisection`、`ccr-valuative`、`ccr-closure`、`ccr-colored` について、有限体拡大での曲線選択、不変式の整性、Reynolds射影による $B^N=\mathcal O$、元の一般軌道への復帰、GLからSLへのスカラー調整、固定幅の色指標と直和因子を論理点検した。Bate–Geranios–Martin と Stacks の適用箇所は [LITERATURE](LITERATURE.md) に明記。独立したAIによる確認でも新しい論証の欠落は見つかっていない。
- §28 の `fb-minimum`、`fb-block-ranks`、`fb-frobenius-test` について、重みの符号、最小ノルム代表での個数の期待値、縮約ブロックの階数とVandermonde等式、純色bar部分、両順序の最高次積、相対Frobeniusによる位置の延長、重なり合う四位置の $H_B$、混合交換の線型な閉条件を点検した。新規の依存連鎖を相互に検討したが、既存の `kun-clopen`、`mix-chart`、外部入力 $H_B$ の全証明の独立な再検証ではない。
- 純色の完全対合は、色付き積からのKoszul特殊化と多安定Koszul濾過境界では証明した。色付き点すべての積分解、全正則点の多安定性、非正則な閉軌道へ退化する正則点での境界排除、全候補被覆、一様有効認識は結論していない。人間の査読・形式証明・網羅的な新規性確認は未実施。
- §29 の `rg-kill`、`rg-pbw`、`rg-two` の係数規格化・両側列・三次検査の伝播と周期移動を追加点検した。一次輸送列同士の積の非消滅をNOTESへ抽出したが、一次・二次の零積の排除には延長していない。`rg-low` は維持した。
- `python3 -B code/verify_closed_boundary_examples.py` を実行し終了コード0。$F_q$ の全4三次重なりを $\mathbb Z[q]$ 上で解消し、基底 $1,x,y,xy$、64基底三重積、最高次対合の行列式 $-q$ と $q=0$ での階数1を確認。二行二列の共役恒等式と非零平方零の特殊点も $\mathbb Q(t)$ 上で検算した。これらは仮定の必要性・推論の限界を確認する例であり、AS境界の構成ではない。
- `python3 -B code/verify_single_pbw.py` を再実行し終了コード0。混合一次行列式 $-27,27L$、定数補正の階数 $3,2,3$、八組の拡大行列の階数を再確認した。全既存コードの一括再実行はしていない。
- v0.51 の主稿をLuaLaTeX・latexmkで525頁に組版し、PDFとSyncTeXを build/ に生成した。終了コード0。最終ログに未解決参照・引用、重複ラベル、欠落文字、overfull box、エラーはない。93・143・144頁の表示を確認した。日本語TeXの探索パスとformatは実行環境で一時的に補い、latexmk・VS Codeの既存設定を保持した。VS Code UIの操作は未実施。PDFはGitで追跡しない。

## 濾過の有限選択、周期、最大位数の族の全交叉

- §§28–30。二つの列の同時分裂、純色の交換の階数、半安定性と巡回窓、無限小固定と滑らかな切片、境界での商の積、次数の計算、生成点と連結成分の降下を論理点検した。二周期への降下では規格化の一意性、一位置の三次検査の伝播、二つの補正の積の順序、移動作用の六乗と色倍率の両立を点検した。§30の中心上の自由性、内部倍率に掛かる固有値、異なる記号の両立条件と次元式を点検した。いずれもAIによる証明の検討であり、人間の査読・形式証明ではない。
- `python3 -B code/verify_single_pbw.py`で混合項の四組の恒等式と八組の係数行列・拡大行列の階数を厳密に確認。`python3 -B code/verify_binary_ci.py`で m=3,…,8 の全873列に対する中心重みの相異性と三つの指数配置の記号の分離、m=3,4 および s=1,2,3 の各組について順序対の多重集合の列挙と総数公式の一致を確認。特に m=3 で s=1,2,3 の系列の既約成分数は 30,1125,22780。d=7,…,16 の末尾の表はこの系列の二つの式の評価である。
- `verify_block_rigidity.py`、`verify_residual_components.py`、`count_single_components.py`を python3 -B で再実行し、`make -n verify`で実行項目を確認した。無関係な既存計算を含む全件の一括再実行、VS Code UI の実操作はしていない。新規性は未確定。

## 最大位数の完全交叉と一文字の全成分

- 主稿 §§26–27。二次関係格子の極大指数、向き付き木の等号条件、平方の置換による凸包、幅三の非消滅、符号なし巡回、有限被覆での閉性と添字列の復元を論理点検。`python3 -B code/verify_binary_ci.py`で m=3,…,8 の全873列の部分集合和・二次三次の重み・最高次の禁止語・規格化した集合の個数を確認した。d=7,…,16 の出力の後半は個数式の評価であり、全候補の直接分解ではない。
- `python3 -B code/verify_single_pbw.py`で元の六次式から固有基底への移行、線型補正の行列式、定数補正の階数 3,2,3 と同時持上げを厳密計算。`python3 -B code/count_single_components.py`で s=1,…,10 の軌道数公式を評価した。グラフの極大性・置換による辺の反転・交叉での同時整合・漸近評価は本文の証明による。個別の全グラフを直接列挙したわけではない。人間の査読、形式証明、新規性の確定は未実施。

## 一文字を加えた連結成分

- 主稿 §25 で、正規な一次族の一意性、全始点の随伴次数、中心化後の交換倍率の向き、PBW変形とRees代数の逆対応、次数零導分と線型部分、負次数の捩った二次コホモロジー、平行移動の規格化を点検。正規直線の付加は位相的に扱い、導分の固有空間と四位置の基底を被覆上で選ぶことで閉性を降下させた。商stackの同値や正規直線の付加がスキーム同型であることは主張しない。一周期表示の部分について独立のAIによる検討も受けた。形式証明・人間の査読は未実施。
- `python3 -B code/verify_block_rigidity.py` から更新した `verify_isolated_extension.py` を再実行。Q(i) 上の六次式を法とし、X,Y両方向の二回の交換、各二固有値の固有ベクトルと純色関係を法とする恒等式、四倍率を確認。因子外で他の重みを排除する議論は定理25.5の本文による。
- `python3 -B code/verify_residual_components.py` では s=2 の45記号列について、倍率を入れる二位置の直接列挙と最大値の和による式を全ての二組・三組で照合し、非空な二重交叉240、三重交叉572を得た。これは指定した45成分だけでの計算。全 K_d の成分数や最小cutoffの算出は行っていない。

## 全次元の非連結性と積への退化

- 主稿 §§21–24 の議論を点検。横断変形では二重複体の両端の作用と最初の対角外bar類、局所表示の近傍の選び方、安定性では各位置の最適な旗と直交ブロック、付値では純色の複体の零項・継ぎ目・係数評価、一径数による退化と不変式の比較を確認した。二文字の退化の両向き、三文字の七語の閉性、基準色の変更、トーラスの階数と因子の対の復元、神経の錐の適用範囲を点検。AIによる論証点検で、形式証明や人間の査読ではない。全ての依存の再監査、文献上の新規性の確定は行っていない。
- `python3 -B code/verify_block_rigidity.py` を実行し、下記の固定入力に加え、Bell四数の二乗は標数109で 1,80,100,71、二次式への置換は列数 12,28,28,12 に対し階数 12,20,20,12。標数零への移行は本文の商次元と非零小行列式、明示核による。
- `python3 -B code/verify_residual_components.py` を実行。七語と巡回の合同式、s=1,…,6 で多重集合の列挙により b_s=2,6,10,19,28,44、c_s=12,126,796,3841,15448,54180 を確認。一般の個数の証明は定理24.4にある。全 Q_d の既約分解や各 D(S) の最小数値cutoffの算出は行っていない。今回は変更箇所の検算と `make -n verify` を実施し、全検算の一括再実行はしていない。

## 量子点を含まない成分と三色の変形

**主稿の論証。** 一位置の射影の核、和集合の重複度、始点をずらした色の積、逆順の全射性、他色の最高次との交換、各多重次数でのbarの一段への集中を点検した。色付き一次変形については捩りの左右の倍率、片側の Ext の次数、射影の固有性、Smith標準形による無限列への移行、切片の開写像を点検した。成分移送では量子点での先頭指数、閉条件に残す直線、移送元の他の成分を除いた開部分、同じ大域成分での同時分解、共通点での認識を点検した。一般の因子の重複度は上界にとどまる。

**複数の孤立因子。** `nt-separate` では二文字の関係を共通基底で退化させる議論、他の因子とのスカラー交換、同時に可換にした色トーラス、スカラー重みが位置に依存し得る場合の一位置の忠実性、逆向きの比較を点検した。四次元因子一つの場合と複数の場合の識別について独立のAIによる論証点検も得た。残りの文字がない場合は四次元の開軌道または四色以上の変形を使う。`nt-cross` の閉条件の降下、全小切片成分を使う持上げと適用範囲は本文に即して点検した。残りの因子が小さい交叉にとどまる例は下記の通り。異なる一覧の全交叉は未判定。

**四次元の固定入力。** [文献比較](LITERATURE.md)の nc-p3 固定commitで `split_inverse_windows.tex`、`split_bell_locus.tex`、`isolated_split_component.tex` の適用部分を読み、`python3 -B computations/verify_split_inverse_windows.py` と `python3 -B computations/verify_isolated_split_component.py` を再実行した。二切断のSchur式・勾配、Q(i)上の六次式を法とする移送、標数109で e=17, i=33 の接次元 0,16,28,16,0（計60）を確認した。Bell四数の孤立例について、逆数の一巡回の符号置換と二つの勾配の比較も同じ六次式を法として検算した。前者の置換は (3,0,2,1)、符号は (1,1,−1,−1)、後者は (0,2,3,1)、(1,−1,−1,1)（0始まり、上流検査器の規約）。全パラメータの素成分分解や他のAS4分類の再実行は行っていない。孤立例の構造と閉軌道の証明は出典の結果を利用し、有限体の接計算のみから導いていない。

**五次元での独立な検算。** `python3 -B code/verify_color_example.py` を実行。上の標数109の例で各位置の基底を変え、三つの隣接関係が同じ六次元空間であることを検査した。第三色に一文字 z を加え、xz=zx, yz=2zy としたテンソルで、五つの幅二の階数条件を3125変数について線型化した。核は120次元、位置別基底変換の像は119次元。色の個数が (2,2,1) と異なる部分は双方とも80次元、同じ部分の差の一次元は交換倍率の微分で得られる。同じ検査を q=1,−1 でも行った。接次元は 122,123、軌道次元はともに119で、増えた色別成分を [NOTES](NOTES.md) に記した。全て有限体上の厳密計算で、この計算から標数零の一般点の主張や全次数のKoszul性を推論していない。

**混合関係と残りの成分。** §§16–17 について、交換の向きと位置ごとの規格化、純粋な関係の安定化群、基準色の置換に伴う通常表示の捩り、巡回を直す行列の根と特殊線形群同変性を点検。m=4 の線型包の次元四の場合、可換性の三式、六つの特殊化、二次式による稠密族の形式座標を照合した。共同研究 nc-p3 の該当六つの節の内容が固定版 0e2d26c と一致することを確認した。全ての可換行列の組の成分分解は行っていない。

**付値と横断変形。** §§18–20 について、全始点の行列式の級数と次数評価、PBWトーション、周期の継ぎ目、色順の反転、積の閉軌道、二次双対の重なりの一次持上げ、非零重みの消滅、中心変数を加えたときの安定化群を点検した。正則特殊化の閉性には m=0 の開性と m=1 の最大軌道次元を別々に使用。全ての正則窓が多安定という仮定は使っていない。

**検算。** `python3 -B code/verify_block_rigidity.py` を実行。内部で `verify_isolated_extension.py` を実行し、六パターンの三辺の関係、両方向の交換写像の成分の並べ替えの可逆性、変形と書換えの両立を Q(i) 上の六次式を法として検査した。標数109での還元と既存の六関係が一致し、二次・三次の商次元は 10,20。二色それぞれで左右の積の階数 4,4,6,8,6、混合関係の縮約と色変更の階数 4,8 を確認した。補題20.1の標数零での単射性には次元の一致と非零小行列式を使う。`verify_color_example.py` と `verify_cyclic_slice.py` も再実行した。

**組版。** LuaLaTeX・latexmkで主稿514頁を再生成し、最終ログに未解決参照・警告・行のはみ出しがないこと、変更した節のPDF抽出テキストとSyncTeXの圧縮ファイルを確認した。環境のTeX探索パスは一時的に補った。

**検査範囲。** 合成数次元の周期の証明案に関する四辺の追加制約を `python3 code/verify_prime_period.py` に統合し、整数と有理数で全配置を再検査した。主稿に合成数次元の全面的な拡張は含めていない。今回の計算に一般の既約分解の実行、全交叉の分類、形式証明器による検証は含まれない。

## 一般次元の成分認識と量子成分

**行列式点・周期・指標。** `rr-block` の色語の濾過、上昇位置の縮約、`rr-quantum` の始点と小さい代数の周期、`rr-period` の代表変更と移動の固有値を点検した。`dp-main` では冪零元を含む基底での階数条件と自由性、Euler項、Jacobiの二次式と形式量子化による逆写像、`dp-global` の完備化の枝・接錐の台・軌道飽和、`dp-product` のレトラクトを点検した。`cho-factor` の円分特殊化、平均の三角系、`cho-quantum` の閉路からの指数増大と円周上の交換も点検した。指標だけで排除できる候補の実在、全候補の一周期性、任意の行列式点での共通Koszul開性は示していない。

**二種類の有限計算。** `python3 -B code/verify_cyclic_slice.py` を実行。標数 1000000007、d=3,4,5 で幅二の接条件の核は順に 27,91,223 次元、符号付き巡回条件を加えると 11,46,127 次元（スカラー込み）。一次交換子のEuler項を法とした階数はどちらも 10,45,126。これは一次の検算のみ。`python3 code/verify_prime_period.py` の整数・有理数計算は `pp-prime` の証明の一部である。三辺の配置 216 通り、連続四辺の制限 10000 通りで最大公約数の値は 0 から 18 と 20,25。零となる 59 通りで隣接比と端点値を検査し、離れた二辺の非零誤差の素因数が全て 19 以下と確認した。p冪部分への射影と有理交代行列の階数の議論は本文による。両コードを Makefile に登録。Python 3.9 以上、assert を有効にした標準ライブラリで実行する。

`cr-generic` から `cr-specialization` について、生成点と複素点、閉包の非包含性、有限交叉、全域木と負の分離、数体上の水平閉包を論理点検した。全点認識や任意の生成点での一様停止は未証明。既約成分全体の分解や未知のbar次数の計算は実行していない。

`qc-chart` の二つの交換経路、基底変更、Artin小拡大の誤差の相殺とétale性、`qc-global` の文字空間、枝の次元および安定化トーラスによる大域相異性を点検した。`python3 code/verify_quantum_components.py` は素数 1000000007 上で、非共鳴・平方・異文字積の各テンソルについて、隣接二因子flatteningの左右核から接条件を直接作る。d=4 の接次元は 61,64,64、d=5 は 123,124,124 で理論値と一致した。この有限体計算は全次元の証明、完備局所環や標数零の全枝の認証を代替しない。

**重みと大域成分。** `qc-cone-lemma` と `qc-pointed` の横断切片、重みが半群外の座標の一括消去、E 側の係数の符号とPBW順序、`qc-bidirectional` の外積による排除を点検した。`qc-identification` の étale 切片から大域成分への対応、剰余類と置換による識別、`qc-interference` の混合項の符号と小拡大、`qc-many` の階数・共鳴・偶数長区間の条件と下界を論理点検した。文字を分離しない場合の置換判定や、一般の非分離支持での全局所方程式は主張していない。

**計算。** `python3 code/verify_resonance_paths.py` を実行した。d=6 で文字の外積の階数6、強制共鳴2。q₃₄=±1、他の上三角成分1、t=u=1 において、各符号で相異なる降順三文字20組を全て二方向から還元し、421 の混合係数 2,0 を確認した。これらの特殊点での全共鳴を2個と仮定していない。d=10 の二種の道について、各16部分集合の階数公式、全体の階数25、強制共鳴4、文字の分離を検算した。部分集合の置換型はそれぞれ7,13。これは有限例での検算であり、道による一般下界は本文で証明する。`python3 code/verify_quantum_components.py` も再実行し上記六点の値と一致した。両検算を Makefile に登録した。

追加箇所を含む主稿を LuaLaTeX・latexmk で組版した。今回の環境では標準のTeX探索パスに日本語パッケージ・formatが不足し、一時的にTeX探索パスを補って既存レシピを実行した。設定の変更やエディタUIの操作は行っていない。以下の既存結果の検証範囲を保持する。全旧計算の再実行、全依存の独立査読、形式証明、網羅的新規性確認は未実施。

## 四超平面のindexed判定と最適内部次数七

正本は`ihp-section`。四次対合、零制限と幅一単射からの双対自由分解、商への全射で三次像が途中消滅しないこと、C と A の一周期化の仮定の違いを点検した。非幾何学的な階数一切片では、捩れ巡回により p²=0 でも τ(p,−,p)=0 が自動ではない。本文は α と γ の独立性を確認してからこの消滅を使う。非二次の場合の bar カップ平方、P9 の中心拡大への帰着での t の消去範囲、三式の正則列、指数増大商も点検。BP94 と Iyudu–Shkarin の参照範囲は LITERATURE に示す。独立査読・形式証明・新規性の確定は未実施。

`python3 code/verify_indexed_hyperplane.py` を実行し PASS。五変数整数多項式上で支点を ±1 に限定し、次数2〜7の行階数 3,20,86,308,1009,3156、保留零。鋭さの例は中心関係を含む別の四文字表示から有理数上で計算し、A の次元 1,4,10,20,35,56,84,124、E の14641、対合行列式 1,−1,1、四次制限の81成分の零、旗の不存在、E の右Koszul複体の全微分階数を確認した。内部七次の第五項のみホモロジー次元4。境界 a=0,b=1 の六次元数90と、一般五変数有理係数多項式上で左A複体の d₃ の階数4,15,36,70,120、d₄ の階数1,4,10,20を定数支点で検算した。追加の四文字照合点 (2,−1,1,1,2) でも全微分階数が一致した。超平面復元の核、P9 の一段限りの zB₁=B₁y、同型のスカラー正規化、三乗根の作用は本文を論理点検した。七次より高次の計算や全 `make verify` の再実行はしていない。

## 四本以上の交換子関係の全認識

原稿の`ccir-main`〜`ccir-four-commutators`が正本。四次対合による五次消滅、旗の消滅式と指数増大商、外積二方向の三場合、重根の中心独立・純外積の区別、包含直線での θ=0,δ≠0 を含む中心切断とPBW商、超平面W³の生存と左右自由性を執筆時に点検した。最適bar判定次数の証明では、重根で b²≠0 のClifford特殊化、U²=0 の I/I² での八依存と可換商での下界、包含直線の二境界を分けた。全称命題の論証と個々の有限計算を区別する。別担当者の査読・人間の点検・形式証明・優先権の確定は未実施。

`python3 code/verify_commutative_ci.py` を実行しPASS。δ=0, θμ=0 の二つの102×121行列は残りの係数を未特殊化のまま多項式消去して各rank85。照合用にD′の中心性も関係三本として残す全288×256行列を別の順序・FLINT多変数整数係数多項式で直接消去し、各rank220、δ=0 で θ,μ も変数のままならrank221。確認用の重複実装は保持せず、上界に必要な前者の縮約計算を正本とする。重根反例は E の十式から関係行列rank10,60,255、三対合の行列式 −1/8,−1/64,−1/8、A₄次元38。六関係側の入力でも `python3 code/recognize_commutative_ci.py <入力JSON> --flags` で四次の欠損3と旗chart(0,1)を確認した。入力は検算の `neg`。基底反転、中心交叉・二根・重根・包含・共通因子の正負例で旗判定と dim A₄ 判定を比較した。既存 `verify_clifford_flag_recognition.py` も再実行した。全既存コード・他研究の全分類の再検証は行っていない。

## 分類に依存しない構造研究の確認範囲

v0.35では、相対strong Noetherian開性、曲線基底での通常Noetherian版、Koszul点での局所自由性とstalkのNoether性、Clifford切断の全正階数への拡張、四直線cycleへの全通常graded持上げの四次認識を原稿へ統合した。原稿の存在、以下のAIによる論理点検・有限計算、組版、GitHub反映、新規性の確定は別の状態として扱う。形式証明・人間の独立査読は行っていない。

rootは `strong-noetherian-openness.tex` と `koszul-homology-openness.tex` の一般平坦層別化、coherent性の中心的商への降下、有限ホモロジー生成の適用、barからのKoszul点の全次数局所自由性を読解した。相対stalkのNoether性は、誘導m進フィルトレーションの有限初項生成元を持ち上げ、各内部次数の有限加群にKrull intersectionを適用する。共通のZariski近傍が得られたとはしていない。執筆担当とは独立の担当も一般原理の依存関係を点検した。

Artin–Small–Zhang Theorem0.1/Proposition2.2/Lemma3.3、Stacks Tag00IP、McCullough–Seceleanu Theorem5.1の一次本文を確認した。MS係数族の次数二基底と四つの残存三次単項式の消滅をrootも直接照合した。一曲線族の二次性を保証する非零多項式gは有限rank条件による存在までで、具体値の計算はしていない。

`rcc-clifford-central-line` の一般化は、非decomposable二形式の三次像の次元4+rank(q)>4、二平面と根基の交叉次元が一または二の場合、ノルムが零なら最高次数対合が退化する場合分けをrootが再読した。四直線cycleの中心独立層の三trace場合、中心切断域への同補題の適用、任意可換(2,2)完全交叉のClifford表示とHilbert級数の比較もrootが読解した。個別量子外積代数の既知性と、全候補からの構造強制の新規性を分ける。

14641型DVR障害について `python3 code/verify_klein_early_obstruction.py` を今回実行しPASS。内部六次までのA寸法1,4,10,20,36,68,132、Eの146410、全四始点で最初のH₂が内部四次に一次元で現れることを再現した。相対四次strandの完全性は既存の単純torsion命題とDVR上の分裂・Smith標準形による証明であり、全次数の相対完全性の計算ではない。

`python3 code/verify_clifford_flag_recognition.py` はrootと独立検証担当が実行しPASS。独立な交互語還元で48本のtrace式を処理し、対角×対角のLaurent単元pivot13、反射×対角のpivot13と残余(β+1)C₁,(β+1)C₂、両反射のpivot14を保持した。Schur補行列と中心minor、反射域のQ²C₁⁴/Q²C₂⁴小行列式と両根基、中心二行の比例、量子外積20重なり、最高対合det(1,qr,−q²r²,qr,1)、4×4表現の基底行列式h⁸s⁸を確認した。一般対称行列BのCliffordノルムと三次像は別の外積作用模型で検算した。有限恒等式の検算を全称証明や形式証明の代替としない。

99個のTeXファイル、1068個の一意なlabel、内部参照と87個の一意なBibキーに欠落・重複がないことを確認した。組版の最終状態は下記の組版欄へ記す。

## 関連研究への反映の確認

超平面と五係数分類の固定出典は 1ccdd4e0ba67988498566c46b37008170c92aa25。四交換子判定の固定出典はas-decidability 8e44f39f3420f3ac858567163126c5c392fb6467。四超平面の本文を遠隔から読み戻し、定理ラベルと利用側の仮定を照合した。nc-p3/main 7a6a99b5d529f2376693e043f58a1d3904f04ae3の独立入力ノートv14・閲覧module v15と、as4/main d9a26090df1de427a66adc8f0466747412bb153bの独立入力ノートv3・READMEを保存し、各二文書の遠隔全文一致を確認した。

nc-p3では `python3 scripts/check_project.py` と `python3 scripts/check_research_structure.py` が正常。両repoで差分検査・外部ノートの相対リンクを確認し、nc-p3の大域被覆の設定とas4の一定縮約階数の命題・CY三交換子の中心型との適用関係を照合した。γ=1/2 の H の三偏微分は記号計算でも照合した。両者の数学版本体・STATE・キュー・本文・計算を変更せず、対象の全依存監査・全計算・再組版はしていない。

## 研究方針評価で確認した範囲

現行PLAN・README・NOTES・原稿の該当節と一次資料を読み、一般の全対象被覆、特殊な商を持つ全候補の認識、公表候補の新規性を区別して優先順位を再評価した。`elliptic-obstruction.tex`の一頂点のann対応、有限filtrationからの周期点、全二平面とcolonによる無限filtrationをrootと独立担当が読解した。`ea-nontorsion`の還元5・17による非捩れ性の証明もrootが再読した。これは形式証明や全369頁の再監査ではない。

Piontkovski03 Definition 4 / Question 7.3と、2005年公刊ロシア語版Question 6.3（p.59）、公刊書誌を一次資料で確認した。英訳本文は未取得。後続解決の検索は限定的で、既出性・優先権の確定はしていない。BNTW26の可換の非存在例と有限探索の限界、HM24の中心正則列の入力、CS06の中心拡大に対する有限次数認識も比較した。既存の認識・分類結果に新しい定理を加えたものではない。

既存NOTESの他repoの定理ラベルは固定出典付き外部参照であり、内部ラベルとは区別する。現行の参照整合と組版の確認状態は以下に記す。

as4のmain f8965aec456812f369e91eef566f478e5fbd5087について、通常graded標準14641型の有限atlasの主定理、Chevalleyによる可構成性の系と所属判定式、Koszul開性・一様cutoffの存在の証明を再読した。全終端・全閉係数の依存を再監査したわけではない。独立担当はnc-p3のmain e54301bc2e9a5ed5049f5cb33cb2050f7b16cb9dで全indexedの可構成性が未証明であること、周期1像への移植条件、被覆証明書と可構成性の区別を確認した。この範囲の訂正で数学の証明・数値cutoff・検算実行の状態は変更しない。

## 数学的点検

`ribbon-nonzero-center.tex`の中心像階数制限をrootと執筆から独立したAIが全文読解した。四次切断のNakayama自己同型が中心を固定すること、平方の欠陥が二次元Fに入ることからU成分のW混合を排除する偏極、φの向き付き直交共変性、ν=(A,det A)への持上げを確認した。全六trace標準形の解空間・一様非零minorはr=1を含み、r=−1を別処理する。中心二行の独立性Δ≠0またはAC≠0と、全rankが8または≤5、あるいは5または7となる矛盾を確認した。正規性・Koszul性・E₅=0・有限性を途中で追加仮定していない。

`ribbon-nonzero-cut.tex`をrootと執筆から独立したAIが全文読解した。C₁と局所化したClifford一次部分を区別し、二次・三次成分の一致、純粋項・混合項の全分岐、κ=d²/4の例外、等方的混合項の三次零化元、全ての正則正規二次元との同値を確認した。正の二族では最高次数対合を直接確認し、純粋項のQ=P/(f)の三正規形、σ(f)=f・δ(f)=0によるOre降下、有限W濾過による完全対合の持上げを点検した。次数5の消滅・全次数有限性は入力でなく帰結である。混合例の六つのprimal関係と一次中心零も確認した。七係数の`rnc-coefficient-criterion`もrootと別AIが独立に展開し、純粋項のe²−eb+ar、混合項の四つの線型等式とg²−cℓ、純粋項にκ制限がないことを確認した。

`ribbon-central-cut.tex` と `ribbon-frobenius-center.tex` の二節をrootと執筆から独立したAIが全文読解した。第一中心平方h=Y²を殺す枝では、非monic切断からΛ(ε)[W;−]への全射による各正次数の次元下界2、monic第二切断の左右正則性、三次元数4からの正規性、da=db=dc=ar−bq+cp=0という全係数条件、20重なりと最高次数対合を点検した。他の中心線s−κhでは、Clifford二形式の三次乗法から二平面性を強制する論理、階数3の根基を含む場合、normが零なら最高次数対合が退化する論理、中心正則切断に続く正則正規切断とKoszul降下を確認した。初めから切断の正規性・E₅=0・有限次元性を仮定する証明ではない。

中心像階数2の排除では、四次切断E≤4のNakayama自己同型が中心を固定すること、独立なh,sからO(3)×{±1}へ帰着すること、半単純形と符号付きregular unipotent形の完全性を点検した。全12場合の48本のtrace方程式の全解、r≠0,−1を覆う極大小行列式、r=−1の例外、二次積行列の各ブロックの階数を独立に照合した。例外根基F=⟨YW,(CX−BZ)W⟩では、元の二次代数がk[W]へ全射するのでW⁴≠0である一方、ν(W)=−Wがλ(W⁴)=0を強制し、一次元E₄と矛盾する。このため認識の入力は次数0〜4の14641と全最高次数対合だけで足り、E₅=0は結論となる。幅4の最小性は確認していない。

`rfc-degenerate-pairing-example` のE=D₀/(s−h,XZ+h)について、表示されたE₂・E₃・E₄の基底を厳密計算と照合した。XZ=−h、ZX=0、Xh=Zh=h²=0からZE₃=0となる手計算も独立担当が確認した。四次までの次元14641だけではAS判定にならず、対合の階数が(1,3,4,3,1)となる反例である。この差分零の証明に加え、非零差分の全切断を後述の新二節で認識した。任意indexed候補には適用していない。有効局所閉性は、関係挿入行列12×16・16×64の階数8・15と、階数一定の商束上の完全対合の開条件から得る。

以下の既存部分の点検記録と証明書は有効な確認範囲として保持する。新二節の作業で既存全証明・全計算を一括再点検したとは扱わない。いずれもAIによる論理点検・厳密計算であり、形式証明・人間の全稿確認・新規性の確定ではない。

二重二次曲線の`ribbon-dual-presentation.tex`と`ribbon-dual-obstruction.tex`をrootと執筆から独立したAIが全文読解した。split/Picard群とČech符号、任意λ列の二積、双対の八関係と12重なり、移動するY²の交換子、標準持上げの44三角関係と4残差による次元20/16、有限双対の外積代数濾過と完全対合、w²,qの中心正則列を点検した。標準持上げの停止順序は(語長、x/y/z個数、辞書式)であり、単純辞書式ではない。rootは別の短い還元計算で四残差を再計算して一致を確認した。

一定差分の双対では、中心上自由16基底、Ωの恒等式、中心分数体上のClifford変換、明示4×4行列と16積の独立性、単純性の降下、素性、全中心C[Y²,W²]を点検した。普通の正規冪零元の全次数不在とd=0のindexed一次族を区別し、平方零二矢の積・XYの右零化子の失敗・切断後の外積代数例を確認した。BE95 Theorem 1.2/Proposition 4.1、LS93 §2 p.727、CV10 Theorem 4.2とCV14の訂正版を一次資料で照合した。既知のribbon幾何と斉次化sl₂を新成果としていない。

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

高次数m≥3では、K₂商・超曲面型Hilbert級数・二項係数型双対を仮定し、mが偶数またはm≥dのKoszul持上げを本文 `hne-section`に証明した。Frobenius性を追加するとmが偶数または2m>dまで強化でき、AS認識とindexed版もこの範囲で得られる。通常gradedの議論を複数のAIが独立に読解し、CS08 §6の別々の左右長完全列、uの正規性、対角部分の同定、欠損のEuler等式、m=dの非冪零性による境界処理、安定torsion核のHilbert多項式の整除性とFrobenius完全対による矛盾を点検した。indexed版でも右乗法と左乗法の端点を区別し、始点別Hilbert級数の一致、各行の非冪零性、u乗法の始点移動、標準d周期表示とp周期証明書（d|p）の対応を独立に確認した。商の全次数のK₂性・Hilbert式の有限認証や全対象被覆は、持上げ定理そのものの結論ではない。独立した商の証明書は下記の第13節で扱う。

`tic-section` では、安定したu-torsion核の両側イデアル性、通常gradedの(1+t^m)整除性、indexedのh_K(t)∈(I+t^mP)Z[t]^p、Grassmann多様体上の有限不存在条件と有効開性を証明した。AIによる独立の読解で、左イデアル性の正規作用素の使用、Euler等式の始域・終域の始点置換、d=2m境界のactive m-orbitと乗法rankによる排除を確認した。境界のrank条件の自動性や、存在した候補イデアルの実際のtorsionへの実現は未確認である。

`sec:finite-k2-certificates` では、有限な代数・像の加群Gröbner基底、全Hilbert有理関数、自己同型で輸送される周期行列を用いる独立したK₂証明書を証明した。複数のAIが独立に読み、完全性を調べる範囲1≤n≤N+q−1、CS行列を調べる範囲3≤n≤N+qの違い、半線型輸送、固定型の有効可構成性を確認した。Phanのessential条件から二次coverのPBW性が従う証明も点検した。必要な像が有限加群Gröbner基底を持つことや、全商でのこの型の存在は証明していない。

可換超曲面についてTate分解の完全性を有限濾過で証明し、明示chain map X_i,Uのaugmentationが全Yoneda双対基底を与えることを、数式と多項式行列の両方で確認した。量子版はFerraro–Mooreの一次資料に基づき、colorの群・正規性・最小性・Ext生成の仮定を照合した。この部分は既知理論の明示化であり、周期1やPBW coverを越える一般被覆とは扱わない。

外積代数6変数の例について、左右乗法の階数と、環変換スペクトル系列による商のTor₃の内部次数5が14次元という論証を独立に点検した。非捩れ楕円商の固定因子による正規元不存在、および通常gradedのSklyaninへの適用も確認した。indexed同型後の任意の正規族の不存在は主張していない。Le Bruyn–Smith–Van den Bergh、Cassidy–Shelton、Ardizzoni–Saracco–Ştefan、Lu–Palmieri–Wu–Zhangとの比較を行ったが、同形の先行定理の不存在や新規性の確定を意味しない。

第14・16節には中心模型の同型認証と直接AS判定、非PBW Clifford族、有限高次ホモトピー、任意次元の二次CIからの曲率構成を記した。AIの独立読解で、固定順序の語加群基底の無限反鎖、全admissible順序のPBWから一次元商への帰結、λ付き中心性と双方向写像、Koszul性とg正則性の独立認証、濾過の完全性、周期開始の次数を点検した。任意次元の構成ではSの自由性、右加群の転置規約、曲率係数と次数を点検した。形式証明や人間による独立確認とは区別する。

`ihh-finite-construction` には、独立に認証済みの有限Koszul分解と正則正規元から、商の全最小分解を有限高次ホモトピーで構成する定理を証明した。AIによる独立読解で、ag=gσ(a)に対する右加群twist T(M)=M^{σ⁻¹}(-m)、自然変換λ(v)=vg、h_j:T^jK_r→K_{r+2j−1}、障害のchain map性、最上段の単射性、求解幅L=2+⌊(d+1)/2⌋(m−2)、二段のホモロジーを消す濾過、twistを伴う周期開始を確認した。K₂生成性はU:P[2]→TPの反復と対角Extから示し、twistされた次数二の類を中心元や同じ正規化の元と同一視しない。有限頂点の始点・終点も確認し、折り畳み側のe_(i+r+mq)C(-r-mq)と、unfold側の追加shiftを持たないe_(i+r+mq)Bを区別した。中心性、中心上の有限性、σの有限位数を仮定しないが、ambientのKoszul性とgの全正則性をこの幅で認識する定理ではない。一般indexed対象の全被覆は結論していない。最小周期4の独立な入力は以下の中心証明書で認証した。

`ea-nontorsion` の有理Sklyanin点(1:2:3)の無限位数性は、明示的Weierstrass変換と二つの良い還元、prime-to-p torsionの単射性を用いる証明である。`ea-centers` のZ(A)=C[g]、Z(A/(g))=Cは、Sklyanin点曲線・三次中心元に関する既知結果と函数体上の並進の議論から導く。有限回の有理点の軌道や低次数の中心の計算だけから、無限位数性や全中心を推論していない。具体的な有限行列の完全性・K₂性には、先に独立認証したambient分解とgの正則性を使う。

固定Hesse族の中心上有限な点の非可構成性、固定中心模型型の支持が有限になること、中心変数添加での上昇・降下、一様な高次ホモトピー方程式の存在もAIが独立に読解した。有限個の係数チャート上の解の存在を主張し、大域的に正則な解の選択やAS locusの非可構成性は主張しない。非可構成性の現象自体は量子平面にもあることを本文に明記した。

有限中心商からの模型構成、有限頂点のKoszul直接認識、固定中心次数・商cutoffの有効可構成性を本文に追加し、AIが独立に読解した。全短道の形式基底、全列の関係閉包、cyclic vectorによる相互逆、普遍Noether係数環上の特殊化を確認した。層化では各項と各微分のcokernelのHilbert級数からfiber homologyを計算し、核・homologyの基底変更や全次数平坦性を先取りしていない。

中心自由性の幅max{s+r,max e_j}、空語への中心作用だけで十分な点、二つの中心正則元によるHom/Ext¹消滅、Frobenius自己双対とEuler式による4D Koszul完全性、有限双対のDVR自由性からの良い還元持上げも独立点検した。新しい周期4入力のAS証明は一般点のAS性に依存しない。最小周期の証明ではENの長さ20・DVR平坦性を確認し、P(Mat₄)の特異極限を点配置で排除する。純粋な量子交換関係の三次Diamond条件と対角一周期化も本文の計算を点検した。

`cfo-section` の中心を選んだ開認証について、有限barの下からの単元分裂によるA≤14の局所自由性、Euler式、中心商の上界と形式自由加群の次元による挟み撃ち、相対中心自由性、終端11–14への形式変数の冪による核移動を、複数のAIが独立に読解した。中心選択の忘却はrank一定のスキーム層上で行い、全空間上の開性を仮定していない。

同節の点配置の開性では、rank3の6×4行列を局所的に三方程式へ変形し、被約零次元fiberからJacobianの可逆性を得ることを確認した。一つの被約fiberから任意の有限射の平坦性を推論していない。全番号付けの有限エタール被覆、P(Mat₄)上の全置換incidence、特異rank1–3の排除、固有像の閉性を点検した。使用するStacks Projectの五つのTagは一次資料本文を確認した。

具体的一変数族では、Q(t)とt=2の低次数商の次元一致からDVR上の自由性を得て中心恒等式を正則近傍へ延長する点、全巡回縮約とFrobenius双対から既存のtensor-orbit対応を適用する点、最大軌道の境界次元から各同型類の有限逆像を得る点を独立読解した。四係数比そのもののGL不変性は主張せず、基点での対数微分のconormal性を使う。最小周期4を保証するΔの有限構成手順と非空性は証明したが、その係数展開と全周期低下locusは未決定である。全AS locusについては、別に下記の判定多項式を完全に出力した。

楕円認識節の一般点からのHilbert下界、中心商による上下界一致、相対中心自由性、PID上の中心格子の飽和、局所整域での一般rankと閉fiber次元の一致による自由性、有限体の点から不可約因子への一般化を複数のAIで独立読解した。二次商の自由性から関係格子を直和因子とし、二次双対の形成と基底変更を可換にする点、中心のrank一致で核を持ち上げる点、一般AS点を独立入力とする非循環性を点検した。全域双対の対角化とA≤5の開被覆は以下に記す別の有限計算であり、任意次数や中心核全体のSmith標準形を計算したものではない。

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

非零差分の中心像検算`python3 code/verify_ribbon_nonzero_center.py --certificate-json build/ribbon-nonzero-center-certificate.json`を執筆担当・独立担当・rootが実行しPASSした。canonical SHA256は`d0fdb7f2c5eed709becd22fef3473793c30e8d93b105171117c349e6d39d79bb`。六つのtrace全解、極大小行列式、ブロック行列式、例外三核ベクトルを不定元上で確認する。

非零差分の中心直線切断検算`python3 code/verify_ribbon_nonzero_cut.py --certificate-json build/ribbon-nonzero-cut-certificate.json`も執筆担当・独立担当・rootが実行しPASSした。canonical SHA256は`593b45042eb61e23504c7029014891beafce1b66244f6b33ebbff39550c362e3`。二つの混合chartの一様minorとSchur剰余、等方例外の三次rank3、混合ノルム・正規化作用・全最高次数対合、κ=1/4の四次元数4、純粋三正規形の対合、混合primalの直交関係と一次中心rank4を記号式で確認する。

認識CLIは`--difference`を加えて全一定差分へ拡張し、厳密有理入力、全I₃/I₄挿入行列、商座標、次数0〜4の全対合を独立読解した。独立担当は非零差分の11例をCLIプロセスで実行した。h,sの正例、混合κ=1の正例、混合κ=1/4の14644、純Pのノルム零の14641・対合rank(1,3,4,3,1)、κ=1/4でも純Pノルム非零の正例、d=2,−1,1/2への係数変更、d=2の退化値κ=1、等方混合の対合退化と14654を確認した。7種類の不正な差分と4種類の不正・従属cutをexit2・空標準出力で拒否した。rootもd=0,1の標準正例、非零dの混合正例・退化値・純Pノルム零・d=2への係数変更の6例を再実行し一致を確認した。これらの算術実行は同じPBW還元器を共有し、独立実装・形式証明ではない。

差分零とh切断の中心切断・中心像排除の二検算を執筆担当、独立監査担当、rootが実行し、全てPASSして同じcanonical証明書を得た。中心切断の検算は全20重なり、正規性欠損、三次次元の全場合、良いlocus上の全対合行列式±1、二形式のPfaffianとClifford normの恒等式を確認する。中心像排除の検算は全12のNakayama標準形と48×16方程式、各全解の完全性を保証する非零小行列式、二次積のブロック恒等式、例外根基と2λ(W⁴)=0を確認する。後者はrを不定元としてr≠0,−1を扱い、r=−1を別計算する。有限個の標本や浮動小数点近似から一般母数へ外挿していない。

| 再現コマンド | canonical証明書SHA256 |
| --- | --- |
| `python3 code/verify_ribbon_central_cut.py --certificate-json build/ribbon-central-cut-certificate.json` | `a5b469b2dac155e6cf56ca5fc48b25802d87909d2bc1731ba7b7992142811797` |
| `python3 code/verify_ribbon_frobenius_center.py --certificate-json build/ribbon-frobenius-center-certificate.json` | `aa7a0e2c5dd513a02a06a03decbfd144d849e512905607518d6d3a61f8a01d81` |

両コードは`verify_ribbon_dual_presentation.py`の語還元器を再利用する。独立担当の直近実行は中心切断約0.09秒、中心像排除約1.00秒だった。独立実行は別実装や形式証明を意味しない。

認識CLI `code/recognize_commutative_ribbon_lift.py` は、執筆担当と独立担当が全文を読解し、Fractionによる正確な入力、全DₐFDᵦの挿入行列、転置RREFによる商座標と関係の消滅、全次数0〜4の対合判定を点検した。執筆担当の例示検査に加えて、独立担当はd=0の次の6例をCLIプロセスとして実行し、全て期待する判定を確認した。rootも標準正例(h,s)と対合退化例(s−h,XZ+h)を再実行して一致を確認した。

| 二切断 | 次元列0〜4 | 全最高次数対合の階数 | 判定 |
| --- | --- | --- | --- |
| h, s | 1,4,6,4,1 | 1,4,6,4,1 | AS |
| h, s+XY | 1,4,6,4,1 | 1,4,6,4,1 | AS |
| h, s+XW | 1,4,6,4,1 | 1,4,6,4,1 | AS |
| h, s+XW+YZ | 1,4,6,3,0 | E₄が一次元でないためscalar対合は計算しない | nonAS |
| s−h, XY+YZ | 1,4,6,4,1 | 1,4,6,4,1 | AS |
| s−h, XZ+h | 1,4,6,4,1 | 1,3,4,3,1 | nonAS |

独立担当は全6例で切断基底を(f,g)から(2f+g,f+g)へ変え、判定、次元、関係階数、商単項式基底、全対合の階数と行列式が一致することを確認した。従属した切断は終了コード2で数学的判定を返さず、nonASと区別する。分数・有限小数の厳密な読込みも独立確認した。執筆担当はJSON保存先と標準出力の一致も確認した。CLIのnonASは四次元二項係数型への非所属を意味し、他の型のAS正則性まで否定するものではない。コードが計算する範囲は次数4までであり、全次数の結論は`rfc-all-graded-lifts-recognition`に依存する。

以下の既存検算の証明書は保持し、新二検算・CLIの検証を既存全コードの再実行とは扱わない。

二重二次曲線の双対表示・障害の2本はrootと独立担当が実行し、双方PASSした。表示の検算は切断積の行列式1、二次直交性、独立係数上の12重なり、中心恒等式、標準持上げの4残差とminor 4(dᵢ₊₁−dᵢ)⁴、有限双対の20重なりと全最高次数対合の行列式±1を確認する。障害の検算はClifford変換、行列表現の16元独立性（行列式の絶対値65536）、平方零二次曲線上の積、右零化子の例、外積商での乗法rank(1,2,1,0,0)を確認する。語還元器は2本で共有しており、独立実行を別実装による検証と混同しない。

| 再現コマンド | canonical証明書SHA256 |
| --- | --- |
| `python3 code/verify_ribbon_dual_presentation.py --certificate-json build/ribbon-dual-presentation-certificate.json` | `5b8e319a628e1659c273baa4294849572dea60e4cf55d5ee7cd276c8adeffb92` |
| `python3 code/verify_ribbon_dual_obstruction.py --certificate-json build/ribbon-dual-obstruction-certificate.json` | `940dce24ef603c27c223b52f2145086ed493dc9d18be4ed999aaeebe5b231521` |

全束列の幾何的分類、全次数のPBW性・素性・AS性、正規一次対の尽くし上げは本文の証明による。有限係数恒等式から任意の六関係持上げへ外挿しない。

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

再生成は、LuaTeX-jaとHaranoAjiフォントを含む整合したTeX Live/MacTeX環境で、repoルートから `latexmk` を実行する。.latexmkrcとVS Code設定は保持している。PDF・SyncTeX・中間ファイルはbuild/に出力しGitで追跡しない。環境固有のformat・cache・ラッパーは研究ソースに含めない。

現行主稿を日本語LuaLaTeXとlatexmkで組版し、最終ログの警告・引用・相互参照・欠落文字、PDFとSyncTeXを確認した。全頁の目視確認、全 `make verify`、エディタUI、形式証明器での検証は行っていない。

## 未実施・未解決

一般次元での共通開近傍と必要な相対有限性、有効可構成な証明書の全対象被覆、dを入力する一様な停止算法が主たる未解決問題である。以下の低次元の残余は到達範囲を示すために保持するもので、独立の着手予定ではない。新規追究はPLANの一般命題への接続・有限検証・停止条件に従う。

- 全一定差分の二重二次曲線S_dへの通常graded六関係持上げは、双対次数0〜4の14641と全最高次数対合で認識し、全差分・全切断を動かしたAS locusの有効局所閉性を証明した。任意indexed・非定常候補、標識を忘れた同型分類、混合正例と既知AS4族の全照合、幅4の最小性は未解決である。非定常双対の全中心・高次数正規族も残る。普遍双対の正規冪零障害をAS認識の決定不能性とは扱わない。

- 四重直線の全候補では、正規性不要の有限Frobenius認識、純二変数関係と三次次元による認識、局所閉性、AS持上げ存在iffδ一定、全AS持上げの一周期化と逐次Ore表示が証明済みである。一導分の全曲率軌道、全indexed剛性と表示間の重複を決定し、商を忘れた全持上げの同型分類を完成した。一般四次元候補への有限認識の拡張、判定幅の最適性、各同型類での指定商のfiber・退化・moduli stackは未解決である。正式な形式証明と新規性の確定は未実施である。

- 同補完曲線と二変数族の全AS locus、二変数族の右Koszul最適cutoff7、二つのAS基本開上の任意基底変更後の分解、非AS locus全域の指数増大は証明済み。共通数値類の下では全二次完全交叉の曲線型を非被約も含めて一様に認証し、次数保存も有限条件化した。逐次正規二族・必要な捩り・被約枝の次数保存が全ambient候補で存在すること、次数不保存の束列でKoszulとなる範囲の特徴付け、最小周期4枝の高次認識、全同型分離は未解決。全代数的パラメータでの中心有限性・全中心表示・一般の非PI性、一般次元の全対象被覆も残る。一般incidence算法の全実装、新規性の最終確認、人間による独立査読、形式証明は未実施。

本ファイルは検証の現在地を記す。main反映とresearch-hub更新の成否は、それぞれ実際のリモート内容で確認する。
