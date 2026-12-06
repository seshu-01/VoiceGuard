.PHONY: run test evaluate benchmark
run:
	docker build -t voiceguard-yubi .
	mkdir -p output
	docker run --rm -v "$(CURDIR)/output:/app/output" voiceguard-yubi audit --input data/sample_calls.json --output-dir output
test:
	python -m pytest -q
evaluate:
	python -m voiceguard.cli evaluate --input data/evaluation_calls.json
benchmark:
	python -m voiceguard.cli benchmark --calls 10000
