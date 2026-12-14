PYTHON ?= $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)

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

# Offline, after the collection steps in reports/g2-coverage.md.
.PHONY: g2-verify
g2-verify:
	.venv/bin/python -m src.g2_coverage --controls-only
	.venv/bin/python -m src.g2_coverage
	.venv/bin/python -m src.g2_execution
	.venv/bin/python -m src.g2_audit
