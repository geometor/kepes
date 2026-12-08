:navigation: header
:order: 20
:nav_title: About

=====
About
=====

.. rubric:: Copyright-Clean Exact Symbolic Visual Grammar & Cross-Corpus Concordance

About This Catalog
------------------

``geometor/kepes`` honors **György Kepes** (1906–2001) through an original, 100% exact
symbolic laboratory and essay-level bibliographic concordance structured under
:ref:`kepes-catalog`, with scholarly registries in :ref:`persons`, :ref:`sources`,
:ref:`bibliography`, and :ref:`glossary`.

Copyright Discipline (Non-Negotiable)
-------------------------------------

Kepes's *Vision + Value* volumes (1965–1966) and *Arts of the Environment* (1972)
remain in copyright through 2060–2067 (US) and 2072–2093+ (EU), while *Language of
Vision* (1944) and *The New Landscape in Art and Science* (1956) are composite works
with third-party copyrights. Accordingly, this repository contains:

- **Zero verbatim quotations** from Kepes or any contributor essay.
- **Zero copied prose** or paraphrased chapters.
- **Zero scanned photographic plates** or reproduced illustrations.

Every theorem, matrix generator, cellular simulation, rational moiré proof, Chladni
eigenfunction, and five-layer ``.euclid-graphic`` SVG in this repository is independently
derived in exact ``SymPy`` algebra and linked directly to authoritative institutional
archives (:ref:`source-mit-cavs-archives`, :ref:`source-smithsonian-aaa-kepes`).

Repository Architecture
-----------------------

- **Exact Symbolic Engine**: ``src/geometor/kepes/`` (Python 3.13, zero ``float`` / ``sympy.Float`` in mathematical models)
- **Mathematical Catalog**: ``docsrc/catalog/`` (8 standalone ``:layout: book`` entries)
- **Registries & Concordance**: ``resources/catalog_manifest.json``, ``resources/concordance.json``, ``resources/persons.json``, ``resources/citations.json``, ``resources/glossary.json``
- **Automated Verification**: ``tests/test_kepes.py`` (``pytest`` + ``ruff``) and ``publish build`` / ``publish audit-book``
