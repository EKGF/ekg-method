GRAPHARCH ?= grapharch
OUTPUT_ROOT ?= output/grapharch

.PHONY: all docs-build
all: docs-build

docs-build:
	$(GRAPHARCH) publication build-site --strict=warning \
		--source . --definitions .grapharch/project.ttl \
		--project urn:method --target urn:method:site \
		--output-root "$(OUTPUT_ROOT)"
