.PHONY: help dev up down

.DEFAULT_GOAL := help

help: ## Show targets
	@grep -E '^[a-zA-Z_-]+:.*?##' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf " %-12s %s\n", $$1, $$2}'

dev: ## Preview redirect page locally
	python3 -m http.server 8080 --directory public

up: dev
down:
	@true
