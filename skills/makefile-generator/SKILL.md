---
name: makefile-generator
description: Create Makefiles for project automation. Use when the user needs to set up build automation, define project tasks, or create development workflows.
---

# Makefile Generator

Create Makefiles for build automation and task management.

## General Purpose Makefile

```makefile
.PHONY: help build test lint clean dev install deploy

# Default target
.DEFAULT_GOAL := help

# Variables
PROJECT_NAME := myapp
VERSION := $(shell git describe --tags --always --dirty)
BUILD_TIME := $(shell date -u +"%Y-%m-%dT%H:%M:%SZ")

# Help target
help: ## Show this help message
	@echo "Usage: make [target]"
	@echo ""
	@echo "Targets:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

# Development
dev: ## Start development server
	npm run dev

install: ## Install dependencies
	npm ci

# Build
build: ## Build the project
	npm run build

build-docker: ## Build Docker image
	docker build -t $(PROJECT_NAME):$(VERSION) .

# Quality
test: ## Run tests
	npm test

test-coverage: ## Run tests with coverage
	npm run test:coverage

lint: ## Run linter
	npm run lint

lint-fix: ## Fix linting errors
	npm run lint:fix

# Deployment
deploy-staging: ## Deploy to staging
	./scripts/deploy.sh staging

deploy-prod: ## Deploy to production
	./scripts/deploy.sh production

# Cleanup
clean: ## Clean build artifacts
	rm -rf dist/ node_modules/ coverage/
```

## Go Project Makefile

```makefile
BINARY_NAME := myapp
GO := go
GOFLAGS := -ldflags "-X main.Version=$(VERSION)"

.PHONY: build run test clean

build:
	$(GO) build $(GOFLAGS) -o bin/$(BINARY_NAME) ./cmd/$(BINARY_NAME)

run: build
	./bin/$(BINARY_NAME)

test:
	$(GO) test -v -race ./...

test-coverage:
	$(GO) test -coverprofile=coverage.out ./...
	$(GO) tool cover -html=coverage.out

clean:
	rm -rf bin/ coverage.out

# Cross-compilation
build-linux:
	GOOS=linux GOARCH=amd64 $(GO) build $(GOFLAGS) -o bin/$(BINARY_NAME)-linux-amd64 ./cmd/$(BINARY_NAME)

build-darwin:
	GOOS=darwin GOARCH=amd64 $(GO) build $(GOFLAGS) -o bin/$(BINARY_NAME)-darwin-amd64 ./cmd/$(BINARY_NAME)
```

## Python Project

```makefile
.PHONY: install test lint format

install:
	pip install -e ".[dev]"

test:
	pytest -v

lint:
	ruff check .
	mypy .

format:
	black .
	isort .
```
