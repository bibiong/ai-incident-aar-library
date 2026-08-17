.PHONY: help install validate test stats reports index clean new

help:
	@echo "install    Install dependencies"
	@echo "validate   Check every review against schema, taxonomy and sourcing rules"
	@echo "test       Run the test suite"
	@echo "stats      One-screen summary of the library"
	@echo "reports    Validate, then regenerate index, figures, reports and data extracts"
	@echo "new        Scaffold a review:  make new TITLE=\"Some incident\""
	@echo "clean      Remove generated artefacts and caches"

install:
	pip install -r requirements.txt

validate:
	PYTHONPATH=src python -m aial.cli validate

test:
	PYTHONPATH=src python -m pytest -q

stats:
	PYTHONPATH=src python -m aial.cli stats

reports:
	PYTHONPATH=src python -m aial.cli run-all

index:
	PYTHONPATH=src python -m aial.cli index

new:
	@test -n "$(TITLE)" || (echo "usage: make new TITLE=\"Incident title\"" && exit 1)
	PYTHONPATH=src python -m aial.cli new "$(TITLE)"

clean:
	rm -rf reports/figures reports/data reports/*.md reports/findings.json
	find . -name __pycache__ -type d -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache
