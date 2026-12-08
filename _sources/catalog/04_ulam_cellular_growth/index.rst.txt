:layout: book
:type: catalog_entry
:order: 4
:title: Stanislaw Ulam's Recursive Cellular Growth Patterns
:breadcrumb_title: IV. Ulam Cellular Growth
:excerpt: Exact deterministic implementation of Stanislaw Ulam's 1966 single-parent exclusion cellular automata on Z^2 (D_4h, exact popcount frontier formula) and Z[omega] (D_6h, 6-fold orbital divisibility).

.. _kepes-04:

===================================================
Stanislaw Ulam's Recursive Cellular Growth Patterns
===================================================

.. enunciation::

   Starting from a single seed cell at the origin under Stanislaw Ulam's 1966
   single-parent exclusion rule—activating a vacant site at generation :math:`t` if and
   only if exactly one nearest neighbor is already occupied—the square-lattice automaton
   on :math:`\mathbb{Z}^2` preserves exact :math:`D_{4h}` symmetry, satisfies exact
   checkerboard parity :math:`(x + y) \equiv t \pmod 2`, and spawns exactly
   :math:`|F_t| = 4 \cdot 3^{\operatorname{popcount}(t) - 1}` new cells for all
   :math:`t \ge 1` (reaching :math:`|S_8| = 89` cells at generation 8). The analogous
   6-neighbor rule on the hexagonal lattice :math:`\mathbb{Z}[\omega]` preserves exact
   :math:`D_{6h}` symmetry and 6-fold frontier divisibility :math:`6 \mid |F_t|`.

.. picture:: kepes_ulam_growth.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KEPES-04``
   * - **Conceptual Locus**
     - :ref:`cite-kepes-1966-module` (*Module, Proportion, Symmetry, Rhythm*, essay by :ref:`person-ulam`)
   * - **Algebraic Fields**
     - :math:`\mathbb{Z}^2` and :math:`\mathbb{Z}[\omega] \subset \mathbb{Q}(\sqrt{3})`
   * - **Exact SymPy / Discrete Validators**
     - :func:`geometor.kepes.growth.simulate_ulam_square`, :func:`geometor.kepes.growth.simulate_ulam_hexagonal`, :func:`geometor.kepes.growth.ulam_square_expected_frontier`
   * - **GEOMETOR Concordance**
     - `geometor/turing <https://geometor.github.io/turing/>`_, `geometor/trees <https://geometor.github.io/trees/>`_, `geometor/kepler <https://geometor.github.io/kepler/>`_

Local Exclusion as Algorithmic Morphogenesis
--------------------------------------------

In *Module, Proportion, Symmetry, Rhythm* (:ref:`cite-kepes-1966-module`),
mathematician :ref:`person-ulam` demonstrated that remarkably intricate coral-like and
snowflake-like geometric morphologies emerge from minimal deterministic rules on discrete
lattices. Whereas Alan Turing's 1952 reaction-diffusion system (`geometor/turing <https://geometor.github.io/turing/>`_)
breaks symmetry through continuous chemical PDEs, Ulam's recursive growth rule preserves
the exact point-group symmetry of the underlying lattice while preventing local crowding
through a **single-parent exclusion condition**.

Square Lattice :math:`\mathbb{Z}^2`: Parity Proof and Exact Popcount Law
------------------------------------------------------------------------

Let :math:`S_0 = \{(0, 0)\} \subset \mathbb{Z}^2` with von Neumann neighborhood
:math:`\mathcal{N}_4(x, y) = \{(x \pm 1, y), (x, y \pm 1)\}`. At step :math:`t \ge 1`:

.. math::

   F_t = \left\{ c \in \mathbb{Z}^2 \setminus S_{t-1} \;\middle|\; \left|\mathcal{N}_4(c) \cap S_{t-1}\right| = 1 \right\},
   \qquad
   S_t = S_{t-1} \cup F_t.

Two structural theorems follow immediately and are verified at every generation by
:func:`~geometor.kepes.growth.simulate_ulam_square`:

1. **Exact Checkerboard Parity Invariant**: Every cell :math:`(x, y) \in F_t` satisfies
   :math:`(x + y) \equiv t \pmod 2`. *Proof*: Suppose :math:`c \in F_t` had its sole
   occupied neighbor :math:`u \in S_{t-2}`. Because :math:`S_{t-2} \subseteq S_{t-1}`,
   :math:`c` would already have possessed exactly one occupied neighbor at step
   :math:`t - 1` and would have been activated earlier—contradicting :math:`c \notin S_{t-1}`.
   Hence :math:`u \in F_{t-1}`, so induction flips the checkerboard parity at every single
   generation!
2. **Exact :math:`D_{4h}` Symmetry and Binary Popcount Bottlenecks**: Because the seed
   :math:`(0, 0)` and neighborhood :math:`\mathcal{N}_4` are invariant under all 8 plane
   isometries of the square (:func:`~geometor.kepes.growth.d4_symmetry_orbit`), every
   frontier :math:`F_t` and cumulative crystal :math:`S_t` is strictly :math:`D_{4h}`-symmetric.
   Moreover, whenever :math:`t = 2^k` is a power of two, lateral branches collide and
   mutually exclude one another, collapsing the frontier back to exactly **4 axial tips**
   :math:`(\pm 2^k, 0), (0, \pm 2^k)`, governed generally by the binary popcount formula

   .. math::

      |F_t| = 4 \cdot 3^{\operatorname{popcount}(t) - 1} \qquad (t \ge 1).

.. list-table::
   :header-rows: 1
   :widths: 12 18 18 18 16 18

   * - Step :math:`t`
     - Binary :math:`t`
     - :math:`\operatorname{popcount}(t)`
     - Frontier :math:`|F_t|`
     - Cumulative :math:`|S_t|`
     - Parity :math:`(x+y) \bmod 2`
   * - ``0``
     - ``0``
     - ``0``
     - ``1``
     - ``1``
     - ``0`` (seed)
   * - ``1``
     - ``1``
     - ``1``
     - ``4``
     - ``5``
     - ``1``
   * - ``2``
     - ``10``
     - ``1``
     - ``4``
     - ``9``
     - ``0``
   * - ``3``
     - ``11``
     - ``2``
     - ``12``
     - ``21``
     - ``1``
   * - ``4``
     - ``100``
     - ``1``
     - ``4``
     - ``25``
     - ``0``
   * - ``5``
     - ``101``
     - ``2``
     - ``12``
     - ``37``
     - ``1``
   * - ``6``
     - ``110``
     - ``2``
     - ``12``
     - ``49``
     - ``0``
   * - ``7``
     - ``111``
     - ``3``
     - ``36``
     - ``85``
     - ``1``
   * - ``8``
     - ``1000``
     - ``1``
     - ``4``
     - ``89``
     - ``0``

Hexagonal Lattice :math:`\mathbb{Z}[\omega]` and :math:`D_{6h}` Snowflake Dendrites
-----------------------------------------------------------------------------------

Replacing :math:`\mathbb{Z}^2` with the hexagonal/triangular lattice :math:`\mathbb{Z}[\omega]`
in exact axial coordinates :math:`(q, r) \mapsto (q + \tfrac{r}{2},\; \tfrac{r\sqrt{3}}{2}) \in \mathbb{Q}(\sqrt{3})^2`
(:func:`~geometor.kepes.growth.axial_to_cartesian_exact`) and applying the 6-neighbor
single-parent exclusion rule (:func:`~geometor.kepes.growth.simulate_ulam_hexagonal`)
generates exact six-fold dendritic snowflakes mirroring Johannes Kepler's *Strena Seu de
Nive Sexangula* (1611, `geometor/kepler <https://geometor.github.io/kepler/>`_).

Through generation :math:`t = 6`, the exact hexagonal frontier counts are
:math:`1, 6, 6, 18, 6, 18, 30` (cumulative :math:`|S_6| = 85` cells). Every shell
:math:`t \ge 1` is strictly invariant under all 12 elements of :math:`D_{6h}`
(:func:`~geometor.kepes.growth.d6_axial_symmetry_orbit`), enforcing exact 6-fold
frontier divisibility :math:`6 \mid |F_t|` and cumulative congruence
:math:`|S_t| \equiv 1 \pmod 6`.
