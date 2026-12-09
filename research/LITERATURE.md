# 一次資料と適用箇所

確認日 2026-12-10 / v0.1。以下は今回の主張に必要な箇所の確認であり、関連文献の網羅的な調査や新規性の確定を意味しない。書誌の正本は[papers/references.bib](../papers/references.bib)。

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

Remark 9.4は通常graded四次元の正則関係空間について可構成性が分かっていないことを明記し、そのZariski閉包の既約成分を扱う。§14(4)は正則locusの開性と有限次数のKoszul検査を問題として挙げる。本稿ではこの問題設定の確認にのみ使い、個々の分類族や計算証明書の正しさを独立検証済みとはしない。

## Piontkovski (2003)：Koszul filtration

Dmitri Piontkovski, *Noncommutative Koszul filtrations*, [arXiv:math/0301233v1](https://arxiv.org/abs/math/0301233)。Definition 4とProposition 2.1が非可換の線型生成右イデアル族とTorの二重帰納による十分条件。定義に有限性はない。Question 7.3は無限filtrationから有限filtrationへの移行を問題とする。本稿の半単純次数零・projective版と楕円障害は本文で証明したが、同問題の後続研究との重複は未確認。PDF再生成の日付とarXiv投稿年を混同しない。

## Conca–Rossi–Valla (2001)：filtrationを持たない二次完全交叉

Aldo Conca, Maria Evelina Rossi, Giuseppe Valla, *Gröbner Flags and Gorenstein Algebras*, Compositio Math. 129(1), 95–121, [DOI:10.1023/A:1013160203998](https://doi.org/10.1023/A:1013160203998)。

p.101は、5変数の一般の二次完全交叉がKoszulだがKoszul filtrationを持たないことを、関係空間に可約二次式がないことから説明する。明示5二次式も同頁にある。著者Concaの[2007年名古屋講義原稿](https://www.math.nagoya-u.ac.jp/~hasimoto/proc-crt07/16-Conca2.pdf)のExample 2.5にも再掲されている。今回の本文はこの既知障害をd≥5とindexed対象へ適用するもので、反例の新規性を主張しない。

## Walton–Wang–Yakimov (2018年改訂)：Sklyaninの点曲線

Chelsea Walton, Xingting Wang, Milen Yakimov, *Poisson geometry of PI 3-dimensional Sklyanin algebras*, [arXiv:1704.04975v3](https://arxiv.org/abs/1704.04975v3)。

Definition 2.12、Definition–Lemma 2.13、式(2.14)–(2.15)を確認した。三次元Sklyaninの関係式、Hesse点曲線、原点[1:-1:0]と点[a:b:c]による並進を用いる。この二つの定義・補題には有限位数の仮定がない。§2.3の別の個別結果には有限位数仮定があり、論文後半全体の常設仮定はHypothesis 3.1で置かれる。本稿は非捩れの例に前記の幾何を適用する。

元の出典はArtin–Tate–Van den Bergh, *Some algebras associated to automorphisms of elliptic curves*, The Grothendieck Festschrift I, Progress in Math.86 (1990), 33–85, (1.6)–(1.7)。書誌とWWYでの引用は確認したが、ATV原典本文の該当箇所は今回未取得。WWY以外の原典確認は今後の課題。

## 認証手法の比較に使う補助資料

- Dmitri Piontkovski, *Linear equations over noncommutative graded rings*, [arXiv:math/0404419v2](https://arxiv.org/abs/math/0404419v2), Theorem 1.3 / Corollary 3.17および直後の注意。strongly Noetherian性から生成次数関数の存在を与えるが、一般の評価取得は別問題である。本文の有限ホモロジー生成補題と混同しない。
- Natalia Iyudu and Stanislav Shkarin, *Three dimensional Sklyanin algebras and Gröbner bases*, J. Algebra 470 (2017), 379–419, [DOI:10.1016/j.jalgebra.2016.08.023](https://doi.org/10.1016/j.jalgebra.2016.08.023)、[著者機関公開原稿](https://pureadmin.qub.ac.uk/ws/portalfiles/portal/117643825/skly3.pdf)。Theorems 1.1–1.2のKoszul性と通常graded PBW性の判定を比較した。indexed基底変更下のPBW性とは区別する。

## 新規性の未確認点

固定次元のbar複体からの開条件、Noether空間の可構成性と有限停止、非可算体上の可算可構成被覆の有限化は一般原理である。証明書被覆の有効探索原理と、有限記号式によるfiltration認証が既存文献で同じ形に定式化されているかは未確認。楕円Sklyanin双対の無限filtrationと有限filtrationの不存在については本文に証明を与えたが、Piontkovski03 Question 7.3への既出解決の有無を含めた新規性の調査は継続する。検索で既出例を発見できなかったことを、現在の未解決性や本研究の優先権の根拠にはしない。
