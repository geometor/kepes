:layout: book
:type: catalog_entry
:order: 2
:title: Modular Proportion Lattices: Lohse, Lendvai, and Hambidge
:breadcrumb_title: II. Modular Proportion Lattices
:excerpt: Exact algebraic synthesis of Richard Paul Lohse's cyclic modular progressions, Ernő Lendvai's Fibonacci-golden axes, and Jay Hambidge's root rectangles over Q, Q(sqrt(2)), Q(sqrt(3)), and Q(phi).

.. _kepes-02:

===========================================================
Modular Proportion Lattices: Lohse, Lendvai, and Hambidge
===========================================================

.. enunciation::

   Three canonical modular proportion frameworks highlighted in *Module, Proportion,
   Symmetry, Rhythm* (1966) share exact closed-form invariants over quadratic fields:
   (1) Richard Paul Lohse's :math:`n \times n` cyclic progression grids conserve identical
   exact weight across every row and column; (2) Ernő Lendvai's golden partition
   :math:`L = L/\phi + L/\phi^2` satisfies the geometric-mean law
   :math:`(L/\phi)^2 = L(L/\phi^2)` and Cassini determinant
   :math:`F_{k-1} F_{k+1} - F_k^2 = (-1)^k`; and (3) Jay Hambidge's :math:`\sqrt{n}`
   root rectangles possess exact integer diagonal quadrance :math:`Q = 1 + n` and a
   perpendicular reciprocal diagonal (:math:`AC \perp DE`).

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KEPES-02``
   * - **Conceptual Locus**
     - :ref:`cite-kepes-1966-module` (*Module, Proportion, Symmetry, Rhythm*, Vol. 4) · :ref:`person-lohse` · :ref:`person-lendvai` · :ref:`person-hambidge`
   * - **Algebraic Fields**
     - :math:`\mathbb{Q}`, :math:`\mathbb{Q}(\sqrt{2})`, :math:`\mathbb{Q}(\sqrt{3})`, :math:`\mathbb{Q}(\phi)`
   * - **Exact SymPy Validators**
     - :func:`geometor.kepes.equilibrium.lohse_modular_progression`, :func:`geometor.kepes.equilibrium.lendvai_golden_axis`, :func:`geometor.kepes.equilibrium.hambidge_root_rectangle`, :func:`geometor.kepes.equilibrium.build_root_rectangle_model`
   * - **GEOMETOR Concordance**
     - `geometor/hambidge <https://geometor.github.io/hambidge/>`_, `geometor/pacioli <https://geometor.github.io/pacioli/>`_, `geometor/phyllotaxis <https://geometor.github.io/phyllotaxis/>`_, `geometor/durer <https://geometor.github.io/durer/>`_

Richard Paul Lohse's Cyclic Modular Progressions
------------------------------------------------

In his contribution to *Module, Proportion, Symmetry, Rhythm* (:ref:`cite-kepes-1966-module`),
Swiss Constructivist :ref:`person-lohse` formulated systematic pictorial grids built from
standardized structural modules stepped in serial progressions. Given an initial module
magnitude :math:`b > 0` and exact step parameter :math:`s`,
:func:`~geometor.kepes.equilibrium.lohse_modular_progression` constructs three exact
families of length :math:`n`:

- **Arithmetic series**: :math:`a_k = b + k s` (:math:`0 \le k < n`).
- **Geometric series**: :math:`a_k = b s^k` (including exact golden powers
  :math:`s = \phi` in :math:`\mathbb{Q}(\phi)` and root-2 scales :math:`s = \sqrt{2}`
  in :math:`\mathbb{Q}(\sqrt{2})`).
- **Harmonic series**: :math:`a_k = \frac{b}{1 + k s}` (directly connecting visual
  division grids to Hans Kayser's *Teilungskanon* in `geometor/kayser <https://geometor.github.io/kayser/>`_).

Arranging the sequence :math:`(a_0, \dots, a_{n-1})` into the :math:`n \times n`
circulant Latin matrix :math:`G_{i,j} = a_{(i + j) \bmod n}` guarantees that every
horizontal row and every vertical column is a bijection onto the same multiset of
magnitudes, conserving identical exact row and column weight
:math:`\sum_{j=0}^{n-1} G_{i,j} = \sum_{i=0}^{n-1} G_{i,j} = \sum_{k=0}^{n-1} a_k`.
This yields an algebraic proof of what Lohse called *modular vertical–horizontal
equilibrium* without needing visual trial and error.

Ernő Lendvai's Fibonacci–Golden Axes
------------------------------------

Hungarian musicologist :ref:`person-lendvai` contributed an influential proportional
study of Béla Bartók's formal architecture to :ref:`cite-kepes-1966-module`, contrasting
diatonic/acoustic symmetry with Fibonacci–golden-section partitioning. For any exact span
:math:`L > 0`, :func:`~geometor.kepes.equilibrium.lendvai_golden_axis` partitions
:math:`[0, L]` over :math:`\mathbb{Q}(\phi)` into its positive (major) and negative
(minor) golden sections:

.. math::

   L_+ = \frac{L}{\phi} = L(\phi - 1),
   \qquad
   L_- = \frac{L}{\phi^2} = L(2 - \phi),

verifying symbolically both the additive closure :math:`L_+ + L_- = L` and the exact
Euclidean geometric-mean proportion :math:`L_+^2 = L \cdot L_-` (linking directly to
Luca Pacioli's *Divina Proportione*, `geometor/pacioli <https://geometor.github.io/pacioli/>`_).
In discrete musical semitone and measure counts, successive Fibonacci integers
:math:`1, 1, 2, 3, 5, 8, 13, 21, 34, 55` approximate :math:`\phi` through optimal
rational convergents obeying Cassini's unimodular determinant identity:

.. math::

   F_{k-1} F_{k+1} - F_k^2 = (-1)^k \qquad (k \ge 2).

Jay Hambidge's Root Rectangles and Exact ``geometor.model`` Proof
-----------------------------------------------------------------

Public-domain theorist :ref:`person-hambidge` (:ref:`cite-hambidge-1920`,
`geometor/hambidge <https://geometor.github.io/hambidge/>`_) classified dynamic-symmetry
frames by the square-root rectangles :math:`\sqrt{1}, \sqrt{2}, \sqrt{3}, \sqrt{4}, \sqrt{5}`
and the golden rectangle :math:`\phi`. For any :math:`w \in \{\sqrt{1}, \sqrt{2}, \sqrt{3}, \sqrt{4}, \sqrt{5}, \phi\}`
with unit height :math:`h = 1`, :func:`~geometor.kepes.equilibrium.hambidge_root_rectangle`
and :func:`~geometor.kepes.equilibrium.build_root_rectangle_model` prove in exact
``geometor.model`` algebra that:

.. list-table::
   :header-rows: 1
   :widths: 16 18 20 22 24

   * - Rectangle
     - Aspect :math:`w / h`
     - Reciprocal :math:`1 / w`
     - Diagonal Quadrance :math:`Q`
     - Number Field
   * - Root-1 (Square)
     - :math:`1`
     - :math:`1`
     - :math:`2`
     - :math:`\mathbb{Q}`
   * - Root-2 (ISO Paper)
     - :math:`\sqrt{2}`
     - :math:`\frac{\sqrt{2}}{2}`
     - :math:`3`
     - :math:`\mathbb{Q}(\sqrt{2})`
   * - Root-3 (Hexagonal)
     - :math:`\sqrt{3}`
     - :math:`\frac{\sqrt{3}}{3}`
     - :math:`4`
     - :math:`\mathbb{Q}(\sqrt{3})`
   * - Root-4 (Double Square)
     - :math:`2`
     - :math:`\frac{1}{2}`
     - :math:`5`
     - :math:`\mathbb{Q}`
   * - Root-5
     - :math:`\sqrt{5}`
     - :math:`\frac{\sqrt{5}}{5}`
     - :math:`6`
     - :math:`\mathbb{Q}(\sqrt{5})`
   * - Golden (:math:`\phi`)
     - :math:`\frac{1 + \sqrt{5}}{2}`
     - :math:`\frac{\sqrt{5} - 1}{2}`
     - :math:`\phi + 2 = \frac{5 + \sqrt{5}}{2}`
     - :math:`\mathbb{Q}(\phi)`

Crucially, connecting the main diagonal :math:`AC` from :math:`(0, 0)` to :math:`(w, 1)`
with the reciprocal diagonal :math:`DE` from :math:`(0, 1)` to :math:`(1/w, 0)` yields
exact inner product :math:`(w, 1) \cdot (1/w, -1) = 1 - 1 = 0`, proving exact
perpendicularity (:math:`AC \perp DE`) across every root and golden rectangle in
:func:`~geometor.kepes.equilibrium.build_root_rectangle_model`—for the golden rectangle,
their perpendicular intersection *eye* lies at exact coordinate
:math:`O = \left(\frac{\sqrt{5}}{5},\; \frac{1}{2} - \frac{\sqrt{5}}{10}\right) \in \mathbb{Q}(\phi)^2`.
