PYTHON ?= python3

.PHONY: check
check:
	$(PYTHON) --version
	$(PYTHON) -m unittest discover -s src/tests -v

.PHONY: plan probe
plan:
	$(PYTHON) -m src.pipeline

# Explicit network opt-in. Use the clients verified in the G0 source report.
# Body metadata is appended to data/provenance.md. HEAD results go to stdout.
probe:
	$(PYTHON) -m src.probe_sources --coverage --source binance
	$(PYTHON) -m src.probe_sources --coverage --curl --source blockscout --source xatu
