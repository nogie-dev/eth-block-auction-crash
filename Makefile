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

# Q3 replication and QA on the frozen local files. No downloads.
.PHONY: g2-bids-verify
g2-bids-verify:
	.venv/bin/python -m src.g2_bulk verify
	.venv/bin/python -m src.g2_bids
	.venv/bin/python -m src.g2_bid_qa

# Offline G3 calculation. Additional inputs: .venv/bin/python -m src.g3_inputs --collect
.PHONY: g3-metrics g3-verify
g3-metrics:
	$(PYTHON) -m src.g3_metrics

g3-verify:
	$(PYTHON) -m src.g3_inputs
	$(PYTHON) -m src.g3_metrics --verify

# Optional reconstruction from the archived G1 ZIPs and Xatu execution files. No network.
.PHONY: g3-supplement g3-supplement-verify
g3-supplement:
	$(PYTHON) -m src.g3_supplement

g3-supplement-verify:
	$(PYTHON) -m src.g3_supplement --verify

# G3 phase 2. Use the checked-in CSVs. macOS Swift renders the PNGs.
.PHONY: g3-results g3-results-verify
g3-results:
	$(PYTHON) -m src.g3_results

g3-results-verify:
	$(PYTHON) -m src.g3_results --verify

# G3 extension. Offline only. The evidence step reads the archived execution partitions.
.PHONY: ext-evidence ext-evidence-verify
ext-evidence:
	$(PYTHON) -m src.ext_evidence

ext-evidence-verify:
	$(PYTHON) -m src.ext_evidence --verify

# Address-level tables and reports require only the tracked CSVs.
.PHONY: ext-market ext-market-verify
ext-market:
	$(PYTHON) -m src.ext_market

ext-market-verify:
	$(PYTHON) -m src.ext_market --verify

.PHONY: ext-auction ext-auction-verify
ext-auction:
	$(PYTHON) -m src.ext_auction

ext-auction-verify:
	$(PYTHON) -m src.ext_auction --verify

# Offline attribution of the frozen FR outflows using transaction call trees.
.PHONY: ext-outflows ext-outflows-verify
ext-outflows:
	$(PYTHON) -m src.ext_outflows

ext-outflows-verify:
	$(PYTHON) -m src.ext_outflows --verify

.PHONY: ext-economics ext-economics-verify
ext-economics:
	$(PYTHON) -m src.ext_economics

ext-economics-verify:
	$(PYTHON) -m src.ext_economics --verify

# Static charts from checked-in evidence. Requires macOS Swift and PyArrow.
.PHONY: ext-figures ext-figures-verify
ext-figures:
	$(PYTHON) -m src.ext_figures

ext-figures-verify:
	$(PYTHON) -m src.ext_figures --verify

# Local reconciliation only. Never submit SQL during make or the test suite.
.PHONY: ext-dune ext-dune-verify ext-dune-regression ext-dune-regression-verify
ext-dune:
	$(PYTHON) -m src.ext_dune_check

ext-dune-verify:
	$(PYTHON) -m src.ext_dune_check --verify

ext-dune-regression:
	$(PYTHON) -m src.ext_dune_regression

ext-dune-regression-verify:
	$(PYTHON) -m src.ext_dune_regression --verify
