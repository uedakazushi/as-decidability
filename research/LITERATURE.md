# 一次資料と適用箇所

確認日 2026-12-10 / v0.2。以下は今回の主張に必要な箇所の確認であり、関連文献の網羅的な調査や新規性の確定を意味しない。書誌の正本は[papers/references.bib](../papers/references.bib)。既存の自研究は固定commit・命題・仮定・確認範囲を区別して参照する。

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

## as4：通常graded四次元の有限認識

固定出典は [as4, commit 9197144423f730ba874fda5804a41c6e8bc36a54](https://github.com/uedakazushi/as4/tree/9197144423f730ba874fda5804a41c6e8bc36a54)。現行方針は研究509版・分類本体477・モジュライ31。2026-12-10のrepo APIでpublicを確認した。公開研究草稿であり、全依存の独立監査、人間による数学確認、外部査読の完了を意味しない。

- [research/proofs/GLOBAL_CLASSIFICATION_ATLAS.tex](https://github.com/uedakazushi/as4/blob/9197144423f730ba874fda5804a41c6e8bc36a54/research/proofs/GLOBAL_CLASSIFICATION_ATLAS.tex)、`thm:global-classification-atlas`：有限個の全許容係数族Cと通常自己同型HからC^Hを構成して全対象を覆い、最終関係六平面で全同型を判定する。対象は標数零の通常graded標準14641型。domain・Noether・PBWは追加仮定でない。主定理の証明経路を読んだが、各終端の全閉係数の正則性と全被覆を支える依存全体は今回未監査。
- [papers/sections/as4-consequences.tex](https://github.com/uedakazushi/as4/blob/9197144423f730ba874fda5804a41c6e8bc36a54/papers/sections/as4-consequences.tex)、`cor:constructible-as-relation-locus` と「有限個の代数的存在条件による所属判定」：有限型の係数・自己同型・基底変換の空間の像から可構成性を得る。補助変数を含む多項式可解性も明示され、数値cutoffを知らない直接認識の形となる。この系と証明・所属判定式を確認した。入力は前項の全係数被覆であり、成分総数の定理ではない。
- [research/proofs/MODULI_APOLAR_OPENNESS.tex](https://github.com/uedakazushi/as4/blob/9197144423f730ba874fda5804a41c6e8bc36a54/research/proofs/MODULI_APOLAR_OPENNESS.tex)、`prop:moduli-apolar-open`、`cor:moduli-apolar-cutoff`、`thm:moduli-frobenius-koszul-open`：可構成性と有限bar複体から、一定縮約階数の族の開性、さらにHilbert級数(1+t)^4の通常graded Frobenius族のKoszul開性・有限判定を導く。全文を確認した。cutoffの数値は与えず、分類入力の独立検証を代替しない。
- [research/proofs/CY_ONE_COMMUTATOR_TWO_SQUARES_FINITE_REGULAR.tex](https://github.com/uedakazushi/as4/blob/9197144423f730ba874fda5804a41c6e8bc36a54/research/proofs/CY_ONE_COMMUTATOR_TWO_SQUARES_FINITE_REGULAR.tex)、`thm:cy-two-squares-finite-regular`：全許容係数での13イデアル・12colonを用いる個別認証。定理・証明を読んだが、検証コードは今回再実行していない。[TERMINAL_FAMILY_PRESENTATIONS.tex](https://github.com/uedakazushi/as4/blob/9197144423f730ba874fda5804a41c6e8bc36a54/research/proofs/TERMINAL_FAMILY_PRESENTATIONS.tex) の `prop:cy-ore-terminal-unified`、`prop:cy-central-terminal-unified`、`prop:clifford-ore-terminal-unified` は、Ore・中心拡大・二次完全交叉双対・twistによる別種の証明書を与える。

これらはas-decidabilityの一般原理の既存内部出典・具体的試験例である。本稿の任意次元定理にas4の全分類を無条件の前提として追加せず、通常gradedの認識と全indexedの認識を区別する。

## nc-p3：indexed候補の有限被覆証明書

固定出典は [nc-p3, commit 3d88120200dba79212727e791daddae371c993f9](https://github.com/uedakazushi/nc-p3/tree/3d88120200dba79212727e791daddae371c993f9)、[sections/global_component_coverage.tex](https://github.com/uedakazushi/nc-p3/blob/3d88120200dba79212727e791daddae371c993f9/sections/global_component_coverage.tex)。

- `thm:constructible-cover-finite-certificate`：標準14641型の有限Frobenius候補X、全幾何点でのAS locus K=∩U_N、任意の可構成Dについて、K⊂DとあるNでのU_N⊂Dの同値。Kの可構成性は不要。局所閉分割の一般点を用いる証明を確認した。
- `prop:bar-minor-cover-certificate`：bar微分の小行列式イデアルJ_Nを使い、補集合V(a)∩D(b)の排除をbJ_N⊂√aという根基所属へ変換する。定理と証明を確認した。被覆が真のとき停止する探索であり、偽のときの停止や全AS locusの可構成性を結論しない。
- `cor:period-one-component-finite-certificate` と直後の条件付き移植：周期1 incidence全体の有限排除を扱う。as4由来atlasの全許容幾何点でのAS性と全代数閉拡大体上の被覆を入力すれば、周期1 AS部分が可構成となる。全indexed対象や全成分の周期1接続はこの入力だけでは得られない。

本稿の有限cutoffと証明書被覆の共通部分は、この既存自研究からの抽出・一般化として扱う。nc-p3の全分類・計算資産は今回独立監査していない。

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

## 新規性の未確認点

固定次元のbar複体からの開条件、Noether空間の可構成性と有限停止、非可算体上の可算可構成被覆の有限化は一般原理である。as4の可構成性からの有限認識、nc-p3の構成可能被覆の有限証明書は既存自研究にあるため、本稿はその抽出・任意次元への整理と追加範囲を明記し、共通部分の独立新規性を主張しない。可算の証明書被覆の有効探索と有限記号式によるfiltration認証が外部文献で同じ形に定式化されているかは未確認。楕円Sklyanin双対の無限filtrationと有限filtrationの不存在については本文に証明を与えたが、Piontkovski03 Question 7.3への既出解決の有無を含めた新規性の調査は継続する。検索で既出例を発見できなかったことを、現在の未解決性や本研究の優先権の根拠にはしない。
