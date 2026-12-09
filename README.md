# as-decidability

**AS正則Z代数の有限認識と有効分類** — 2026-12-10 / v0.1

研究の入口は [research/PLAN.md](research/PLAN.md)。複素数体上で、多項式環と同じ二項係数型の線型最小分解を持つAS正則Z代数を、任意の大域次元について有限計算で分類できるかを研究する。正本は本repoのmainである。

## 現在の結論

有限テンソルによる候補の表示とindexed同型類の群軌道表示を明示した。一般次元で残る核心は、候補の**Koszul性を全次数にわたって有限認識できるか**である。この問題は未解決であり、一般次元の分類アルゴリズムを完成したとは主張していない。

| 主張 | 状態と証明先 |
| --- | --- |
| Frobenius双対、d周期性、量子行列式への帰着 | BP94の既知結果を用い、主原稿第2節に規約と証明を明記 |
| 二次性は幅d+1までで認識できる | 主原稿第2節。Koszul性の判定範囲とは異なる |
| 固定有限型族で、Koszul locusの可構成性・開性・一様有限cutoffが同値 | 主原稿第3節に証明。複素閉点版には非可算性を用いる |
| 可算な可構成Koszul証明書の完全な族があれば有限認識できる | 主原稿第3節に証明。有効列挙できればcutoffを探索可能。全二項係数型への証明書の完全性は未証明 |
| 有効可構成な正則locusから全同型類を有限分類 | 主原稿第4節。構成的Rosenlichtを用いる条件付き結論 |
| d=1,2,3の有限分類 | 既知理論の帰結。d=3は全非零sliceのrankが2以上という条件を9個のアフィンチャートの消去に帰着 |
| 有限長候補複体のホモロジー有限生成からのcutoff | 主原稿第5節に証明。全次数での平坦性・必要な有限生成性・効果性は追加仮定 |
| 有限filtrationと、可構成な無限イデアル族の証明書 | 主原稿第6–8節。固定した有限の型・記号式について、存在locusが有効可構成でKoszul性の十分条件となる |
| 楕円Sklyanin双対の有限filtration障害 | 無限位数並進の場合、無限filtrationは存在するが有限filtrationは存在しないことを本文に証明。新規性と後続文献との重複は未確認 |
| filtrationだけでは全対象を覆えない | d≥5の一般の二次完全交叉による既知障害を本対象へ適用。有限・無限いずれのfiltrationも持たないKoszul binomial例がある |

分類は有限個の同型類の列挙ではなく、有限個の代数的パラメータ空間と同型の必要十分条件を意味する。indexed同型、通常graded同型、shift同値、Zhang twistを区別する。全自己同型を含むモジュライstackの同値は主張しない。

## 現行資料

- [研究方針](research/PLAN.md)：到達点、未解決の核心、次に着手する具体的問題、保存・hub運用。
- [主原稿](papers/as-decidability.tex)：本文と証明を備えた日本語LuaLaTeX研究草稿。
- [研究ノート](research/NOTES.md)：方法の障害、未完の計算、証明書の候補。
- [一次資料の確認箇所](research/LITERATURE.md)と[書誌](papers/references.bib)。
- [検証範囲](research/VALIDATION.md)：論理点検、有限計算、組版を区別。
- [厳密計算コード](code/verify_finite_model.py)：有理数演算によるapolar商・二次商・有限bar複体の基準例。
- [Sklyaninの恒等式検証](code/verify_sklyanin_identity.py)：整数係数多項式によるHesse行列式と消滅イデアル対応。

新規性の網羅的な確認と一般次元の認識定理は未完である。公表用原稿の位置を固定しているが、現段階の成果を完成した新規分類論文として扱わない。

## 再現

```sh
make verify
latexmk
```

計算はPython 3標準ライブラリだけを使う。組版にはLuaTeX-jaを含むTeX Live/MacTeX、latexmk、BibTeXが必要。PDFとSyncTeXは`build/`に出力し、Gitで追跡しない。VS Codeでrepo全体を開くとLaTeX Workshopの既定レシピを利用できる。詳細は[papers/README.md](papers/README.md)。GitHub Actionsは使わない。

全体の位置付けは[research-hub](https://github.com/uedakazushi/research-hub)を参照する。as4・nc-p3との関係は研究方針に記し、それらの未監査の分類を本稿の証明の前提にはしない。
