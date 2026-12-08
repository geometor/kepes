GEOMETOR • kepes
================

**Visit the Online Archive:** https://geometor.github.io/kepes/

**100% copyright-clean mathematical catalog, exact symbolic visual-grammar lab, and Vision + Value concordance honoring György Kepes (1906–2001)**

Mission & Copyright Discipline
------------------------------

``geometor/kepes`` is part of the `GEOMETOR Digital Library <https://geometor.com>`_.
Honoring **György Kepes** (*Language of Vision*, 1944; *The New Landscape in Art and
Science*, 1956; *Vision + Value* series, 1965–1966; *Arts of the Environment*, 1972;
MIT CAVS, 1967), this repository maintains **strict 100% copyright-clean discipline**:
zero verbatim quotations, zero copied prose, and zero scanned plates from any Kepes
work or contributor essay. Every theorem, matrix group, cellular growth rule, rational
moiré proof, Chladni eigenfunction, and five-layer ``.euclid-graphic`` SVG is an
original exact ``SymPy`` formalization paired with essay-level bibliographic
concordances and verified institutional archive links.

Catalog & Symbolic Engines
--------------------------

- `Language of Vision and Modular Structure <https://geometor.github.io/kepes/catalog/>`_ — Eight-entry ``:layout: book`` mathematical catalog (``docsrc/catalog/``):
  1. **Dynamic Visual Equilibrium** — Gestalt optical centroids, quadrance tension :math:`T(\mathbf{p})`, Huygens–Steiner identity, and exact symbolic counterbalance solving (``geometor.kepes.equilibrium``).
  2. **Modular Proportion Lattices** — Richard Paul Lohse cyclic grids, Ernő Lendvai golden axes, and Jay Hambidge root rectangles in ``geometor.model``.
  3. **Symmetry & Loeb Valency** — All 7 frieze groups, all 17 wallpaper groups over :math:`\mathbb{Q}` and :math:`\mathbb{Q}(\sqrt{3})`, and Arthur L. Loeb's topological valency proofs (``geometor.kepes.symmetry``).
  4. **Ulam Cellular Growth** — Stanislaw Ulam's 1966 recursive single-parent growth on :math:`\mathbb{Z}^2` (:math:`D_{4h}`) and :math:`\mathbb{Z}[\omega]` (:math:`D_{6h}`) (``geometor.kepes.growth``).
  5. **Rational Moiré & Chladni Fields** — Pythagorean-triple :math:`SO(2, \mathbb{Q})` moiré beat quadrance :math:`Q_{\text{beat}} = \frac{c}{2(c - a)}` and Chladni eigenmodes linking to Hans Kayser's Lambdoma (``geometor.kepes.interference``).
  6. **The New Landscape (1956)** — Optical morphology bridge uniting Haeckel, Thompson, Kayser, and Turing.
  7. **Vision + Value Concordance** — Structured seven-volume (1965–1972) bibliographic and thematic concordance.
  8. **MIT CAVS & Visual Grammar** — MIT CAVS (1967) archival holdings and mapping to GEOMETOR's 5-layer ``--geom-*`` SVG standard.

Local Build & Verification
--------------------------

.. code-block:: bash

   kepes --verify
   kepes --figures
   pytest tests/
   ruff check src tests demos
   publish build --clean
   publish audit-book

Part of the GEOMETOR Digital Library
------------------------------------

Explore all **Digital Editions** and **Catalogs** at https://geometor.com/books/.
