.PHONY: paper verify

paper:
	latexmk

verify:
	python3 code/verify_finite_model.py

