# Roadmap — `geometor/kepes`

## Phase 1 — Scaffold & Baseline (`v0.1.0`)

- [x] Initialize `catalog` repository via `clerk init` on Python 3.13.
- [x] Establish baseline `pytest`, `ruff`, and `publish build` verification gates.

## Phase 2 — Atomic Inventory & Cross-Corpus Concordance

- [x] Catalog 8 copyright-clean atomic entries in `resources/catalog_manifest.json`.
- [x] Build complete *Vision + Value* (1965–1966) and *Arts of the Environment* (1972) essay-level bibliographic concordance in `resources/concordance.json`, `persons.json`, `citations.json`, and `glossary.json`.

## Phase 3 — Exact Symbolic Models & Euclid-Graphic Plates

- [x] Implement 100% exact `SymPy` / `geometor.model` engines (`equilibrium`, `symmetry`, `growth`, `interference`) with zero floating-point approximations (`assert_no_floats`).
- [x] Render four calibrated 5-layer `.euclid-graphic` SVGs plus the Pantheon medallion and compile the 8-entry `:layout: book` catalog in `docsrc/catalog/`.
