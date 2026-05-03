install:
	@uv sync

run-api:
	@python -m src.api

run-cli:
	@python -m src.main

pdf:
	@python -m src.main $(file) -o $(output) $(opts)

.PHONY: install run-api run-cli pdf