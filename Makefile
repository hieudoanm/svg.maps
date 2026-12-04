SHELL := /bin/bash

.PHONY: help install lint test build clean

help: ## Show this help
	@grep -E '^[a-zA-Z0-9_-]+:.*## ' $(MAKEFILE_LIST) | \
		awk -F'## ' '{name=$$1; sub(/: *$$/,"",name); printf "  %-14s %s\n", name, $$2}'

install: ## Install JS workspace dependencies
	pnpm install

lint: ## Lint all packages
	pnpm lint

test: ## Run all test suites
	pnpm test

build: ## Build all packages (landing static export)
	pnpm build

clean: ## Remove build artifacts
	rm -rf packages/landing/.next packages/landing/out
	find . -type d \( -name __pycache__ -o -name .pytest_cache \) -prune -exec rm -rf {} +
