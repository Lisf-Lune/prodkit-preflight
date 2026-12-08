.PHONY: setup preflight test lint clean

setup:
	pip install -e .

preflight:
	bash preflight_check.sh .

test:
	pytest -q

lint:
	python -m compileall -q prodkit

clean:
	rm -rf build dist *.egg-info .pytest_cache report.md
