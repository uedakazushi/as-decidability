# 原稿と組版

2026-12-10 / v0.8

主原稿は **as-decidability.tex**。日本語LuaLaTeXの研究草稿で、一般次元の全対象の有限認識の解決を主張していない。本文はsections/の有限テンソル模型、有限認識・軌道分類、低次元と有限生成、filtration証明書、楕円障害、記号式によるfiltration、正規拡大、indexed正規族と周期制約、高次数のK₂商と反標準切断の認識、双対イデアルの不存在証明書、商の周期的分解とTate証明書へ分け、同一論文として読む。証明の所在は主原稿の定理・節を参照する。高次数の持上げは商のK₂性と全Hilbert級数を独立の入力とし、そのための有限証明書と適用制限も本文に記す。

repoルートで `latexmk`、または `latexmk papers/as-decidability.tex` を実行する。LuaTeX-jaを含むTeX Live/MacTeX、latexmk、BibTeXが必要。出力は `build/as-decidability.pdf`、SyncTeXは同じbuild/。PDFと中間物は追跡しない。

VS Codeではrepo全体を開き、LaTeX Workshopの既定レシピを使う。分割原稿には `% !TeX root = ../as-decidability.tex` を置く。エンジンを迂回するprogram指定は置かない。テンプレートと設定はresearch-hubの2026-11-20版を参考にした。

引用・書誌はreferences.bib、一次資料確認箇所はresearch/LITERATURE.md、実際の確認範囲はresearch/VALIDATION.mdへ置く。AIによる調査・執筆・計算支援を本文に明記する。

第14節は中心上の有限模型、第15節は任意次元・有限周期indexedの高次ホモトピー、第16節は非PBWなClifford例と二次完全交叉の切断、第17節は中心上有限でないSklyanin例、有限体還元、三次商の実際の行列、中心模型の有限型被覆の障害を扱う。完全性を保証する理論証明と、個別の有理係数行列の厳密計算は区別する。


第18節は有限中心商からの模型構成と有限周期indexedの直接認識、第19節は中心自由性の有限幅、良い還元による持上げ、最小周期4の具体入力の独立認証、量子交換関係の一周期化を扱う。中心商と低次数の単なる一致ではなく、全次数へ進む論証を本文に含む。具体的indexed商の高次ホモトピー行列はまだ計算していない。
