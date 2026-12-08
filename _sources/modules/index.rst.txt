:navigation: footer
:order: 60
:nav_title: Modules

=======
Modules
=======

Exact symbolic Python 3.13 API summary for ``geometor.kepes`` (zero ``float`` or
``sympy.Float`` in mathematical computations):

- :mod:`geometor.kepes` — Public package interface exporting ``__version__`` and all symbolic constructors, verifiers, and figure generators.
- :mod:`geometor.kepes.equilibrium` — Exact modular proportion lattices (Lohse progressions, Lendvai golden axes, Hambidge root rectangles + ``geometor.model``), Gestalt visual masses, area-weighted visual centroid, quadrance-tension Huygens–Steiner verifier, and exact counterbalance solver.
- :mod:`geometor.kepes.symmetry` — Exact :math:`3 \times 3` affine matrices over :math:`\mathbb{Q}` and :math:`\mathbb{Q}(\sqrt{3})` for all 7 frieze groups and all 17 wallpaper groups with quotient-closure verification, plus Arthur L. Loeb's topological valency invariants, 3 regular plane tilings, and 5 Platonic solids proofs.
- :mod:`geometor.kepes.growth` — Stanislaw Ulam's 1966 deterministic single-parent cellular growth automata on :math:`\mathbb{Z}^2` (:math:`D_{4h}`, exact popcount frontier formula, checkerboard parity) and :math:`\mathbb{Z}[\omega]` (:math:`D_{6h}`, 6-fold orbital divisibility).
- :mod:`geometor.kepes.interference` — Pythagorean-triple rational-angle moiré rotation :math:`SO(2, \mathbb{Q})`, exact coincidence site lattice (:math:`\Sigma = c`), rational beat quadrance :math:`Q_{\text{beat}} = \frac{c}{2(c - a)}`, and exact symbolic Chladni :math:`(m, n)` standing-wave eigenmodes linking to Hans Kayser's Lambdoma.
- :mod:`geometor.kepes.figures` — Calibrated five-layer theme-adaptive ``.euclid-graphic`` SVG generators and ``emblem_only`` Pantheon medallion renderer.
- :mod:`geometor.kepes.catalog` — Typed catalog manifest descriptor (:class:`~geometor.kepes.catalog.CatalogEntrySpec`), loader (:func:`~geometor.kepes.catalog.load_catalog_manifest`), and floating-point prohibition guard (:func:`~geometor.kepes.catalog.assert_no_floats`).
- :mod:`geometor.kepes.app` — Command-line interface supporting ``--verify`` and ``--figures``.
