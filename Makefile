.PHONY: install test benchmark lint format clean

install:
	pip install -e .

test:
	pytest --strict-markers

benchmark:
	PYTHONPATH=src python -m benchmarks.benchmark

lint:
	flake8 src/ tests/

format:
	black src/ tests/ examples/
	isort src/ tests/ examples/

clean:
	rm -rf build/ dist/ *.egg-info/ .eggs/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete