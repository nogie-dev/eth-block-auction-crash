PYTHON ?= python3

.PHONY: check
check:
	$(PYTHON) --version
	$(PYTHON) -m unittest discover -s src/tests -v

.PHONY: plan probe
plan:
	$(PYTHON) -m src.pipeline

# Explicit network opt-in. Appends response metadata to data/provenance.md.
probe:
	$(PYTHON) -m src.probe_sources --coverage
