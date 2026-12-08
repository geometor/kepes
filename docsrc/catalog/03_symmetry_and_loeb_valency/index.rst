:layout: book
:type: catalog_entry
:order: 3
:title: 7 Frieze Groups, 17 Wallpaper Groups, and Arthur Loeb Valency Proofs
:breadcrumb_title: III. Symmetry & Loeb Valency
:excerpt: Exact 3x3 affine matrix generators over Q and Q(sqrt(3)) proving closure for all 7 frieze and 17 wallpaper groups, alongside Arthur L. Loeb's Euler-valency proofs of regular tilings and Platonic solids.

.. _kepes-03:

====================================================================
7 Frieze Groups, 17 Wallpaper Groups, and Arthur Loeb Valency Proofs
====================================================================

.. enunciation::

   Every discrete periodic ornament on the Euclidean strip belongs to exactly one of the
   7 frieze groups (represented over :math:`\mathbb{Q}`), and every doubly periodic planar
   pattern belongs to exactly one of the 17 crystallographic wallpaper groups (represented
   as exact :math:`3 \times 3` affine isometries over :math:`\mathbb{Q}` and
   :math:`\mathbb{Q}(\sqrt{3})`). Concurrently, Arthur L. Loeb's topological valency
   equation :math:`\frac{1}{\bar{k}} + \frac{1}{\bar{v}} = \frac{1}{2} + \frac{\chi}{2E}`
   proves exhaustively that only :math:`(3, 6), (4, 4), (6, 3)` regularly tile the
   Euclidean plane (:math:`\chi = 0`) and only the five Platonic solids close the sphere
   (:math:`\chi = 2`).

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KEPES-03``
   * - **Conceptual Locus**
     - :ref:`cite-kepes-1966-module` (:ref:`person-loeb`) · :ref:`cite-kepes-1965-structure` (:ref:`person-smith`, :ref:`person-fuller`)
   * - **Algebraic Fields**
     - :math:`\mathbb{Q}` and :math:`\mathbb{Q}(\sqrt{3})`
   * - **Exact SymPy Validators**
     - :func:`geometor.kepes.symmetry.verify_all_frieze_groups`, :func:`geometor.kepes.symmetry.verify_all_wallpaper_groups`, :func:`geometor.kepes.symmetry.loeb_valency_invariants`, :func:`geometor.kepes.symmetry.prove_regular_tilings`, :func:`geometor.kepes.symmetry.prove_platonic_solids`
   * - **GEOMETOR Concordance**
     - `geometor/kepler <https://geometor.github.io/kepler/>`_, `geometor/polyhedra <https://geometor.github.io/polyhedra/>`_, `geometor/haeckel <https://geometor.github.io/haeckel/>`_, `geometor/thompson <https://geometor.github.io/thompson/>`_

Exact :math:`3 \times 3` Affine Matrix Representation
-----------------------------------------------------

Represent any planar Euclidean isometry :math:`\mathbf{x} \mapsto M\mathbf{x} + \mathbf{t}`
by the exact homogeneous :math:`3 \times 3` matrix
:math:`\begin{pmatrix} M & \mathbf{t} \\ \mathbf{0}^T & 1 \end{pmatrix}` with orthogonal
linear part :math:`M^T M = I` (:math:`\det M = \pm 1`). By the crystallographic
restriction theorem, any rotational symmetry preserving a discrete two-dimensional lattice
has trace :math:`\operatorname{tr}(M) = 2\cos\theta \in \mathbb{Z}`, restricting rotation
orders strictly to :math:`n \in \{1, 2, 3, 4, 6\}`. Because
:math:`\cos(\pi/3) = 1/2` and :math:`\sin(\pi/3) = \sqrt{3}/2`, **every** frieze and
wallpaper group admits an exact matrix representation over :math:`\mathbb{Q}` or
:math:`\mathbb{Q}(\sqrt{3})`—never requiring floating-point trigonometry.

For any crystallographic space group :math:`G` with primitive translation lattice
:math:`L = \mathbb{Z}\mathbf{v}_1 + \mathbb{Z}\mathbf{v}_2` (or :math:`\mathbb{Z}\mathbf{v}_1`
for frieze strips), :func:`~geometor.kepes.symmetry.verify_frieze_group` and
:func:`~geometor.kepes.symmetry.verify_wallpaper_group` explicitly prove three algebraic
certificates:

1. **Exact Isometry**: :math:`M^T M = I_2` for every generated quotient element.
2. **Exact Lattice Preservation**: :math:`B^{-1} M B \in GL(2, \mathbb{Z})` for the
   primitive basis matrix :math:`B = [\mathbf{v}_1 \mid \mathbf{v}_2]`.
3. **Exact Finite Quotient Closure**: Reducing translations modulo :math:`L` produces a
   closed finite group :math:`G / L` whose exact cardinality matches the point-group
   order :math:`|P|`.

All 7 Frieze Groups (:math:`\mathbb{Q}`)
----------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 12 14 20 14 14 26

   * - Code
     - IUC Symbol
     - Descriptive Name
     - Point Group
     - :math:`|G / L|`
     - Exact Generators (mod :math:`T_x`)
   * - ``F1``
     - ``p1``
     - Hop
     - :math:`C_1`
     - ``1``
     - :math:`I`
   * - ``F2``
     - ``p11g``
     - Step
     - :math:`D_1`
     - ``2``
     - Glide :math:`(x + \tfrac{1}{2}, -y)`
   * - ``F3``
     - ``p1m1``
     - Sidle
     - :math:`D_1`
     - ``2``
     - Vertical mirror :math:`(-x, y)`
   * - ``F4``
     - ``p11m``
     - Jump
     - :math:`D_1`
     - ``2``
     - Horizontal mirror :math:`(x, -y)`
   * - ``F5``
     - ``p2``
     - Spinning hop
     - :math:`C_2`
     - ``2``
     - Half-turn :math:`(-x, -y)`
   * - ``F6``
     - ``p2mg``
     - Spinning sidle
     - :math:`D_2`
     - ``4``
     - Vertical mirror + glide :math:`(x + \tfrac{1}{2}, -y)`
   * - ``F7``
     - ``p2mm``
     - Spinning jump
     - :math:`D_2`
     - ``4``
     - Horizontal mirror + vertical mirror

All 17 Wallpaper Groups (:math:`\mathbb{Q}` and :math:`\mathbb{Q}(\sqrt{3})`)
-----------------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 12 18 14 12 16 28

   * - IUC
     - Bravais Lattice
     - Point Group
     - :math:`|G / L|`
     - Field
     - Exact Generators (mod primitive :math:`L`)
   * - ``p1``
     - Oblique
     - :math:`C_1`
     - ``1``
     - :math:`\mathbb{Q}`
     - :math:`I`
   * - ``p2``
     - Oblique
     - :math:`C_2`
     - ``2``
     - :math:`\mathbb{Q}`
     - :math:`R_2`
   * - ``pm``
     - Rectangular
     - :math:`D_1`
     - ``2``
     - :math:`\mathbb{Q}`
     - :math:`M_y`
   * - ``pg``
     - Rectangular
     - :math:`D_1`
     - ``2``
     - :math:`\mathbb{Q}`
     - Glide :math:`(-x, y + \tfrac{1}{2})`
   * - ``cm``
     - Rhombic (centered)
     - :math:`D_1`
     - ``2``
     - :math:`\mathbb{Q}`
     - :math:`M_x` on :math:`(\tfrac{1}{2}, \pm\tfrac{1}{2})`
   * - ``pmm``
     - Rectangular
     - :math:`D_2`
     - ``4``
     - :math:`\mathbb{Q}`
     - :math:`M_x, M_y`
   * - ``pmg``
     - Rectangular
     - :math:`D_2`
     - ``4``
     - :math:`\mathbb{Q}`
     - :math:`M_y`, glide :math:`(x + \tfrac{1}{2}, -y)`
   * - ``pgg``
     - Rectangular
     - :math:`D_2`
     - ``4``
     - :math:`\mathbb{Q}`
     - Glides :math:`(x+\tfrac{1}{2}, -y+\tfrac{1}{2})`, :math:`(-x+\tfrac{1}{2}, y+\tfrac{1}{2})`
   * - ``cmm``
     - Rhombic (centered)
     - :math:`D_2`
     - ``4``
     - :math:`\mathbb{Q}`
     - :math:`M_x, M_y` on :math:`(\tfrac{1}{2}, \pm\tfrac{1}{2})`
   * - ``p4``
     - Square
     - :math:`C_4`
     - ``4``
     - :math:`\mathbb{Q}`
     - :math:`R_4`
   * - ``p4m``
     - Square
     - :math:`D_4`
     - ``8``
     - :math:`\mathbb{Q}`
     - :math:`R_4, M_x`
   * - ``p4g``
     - Square
     - :math:`D_4`
     - ``8``
     - :math:`\mathbb{Q}`
     - :math:`R_4`, glide :math:`(x+\tfrac{1}{2}, -y+\tfrac{1}{2})`
   * - ``p3``
     - Hexagonal
     - :math:`C_3`
     - ``3``
     - :math:`\mathbb{Q}(\sqrt{3})`
     - :math:`R_3` on :math:`(1,0), (\tfrac{1}{2}, \tfrac{\sqrt{3}}{2})`
   * - ``p3m1``
     - Hexagonal
     - :math:`D_3`
     - ``6``
     - :math:`\mathbb{Q}(\sqrt{3})`
     - :math:`R_3, M_y` (mirrors through all 3-fold centers)
   * - ``p31m``
     - Hexagonal
     - :math:`D_3`
     - ``6``
     - :math:`\mathbb{Q}(\sqrt{3})`
     - :math:`R_3, M_x` (mirrors along lattice axes)
   * - ``p6``
     - Hexagonal
     - :math:`C_6`
     - ``6``
     - :math:`\mathbb{Q}(\sqrt{3})`
     - :math:`R_6`
   * - ``p6m``
     - Hexagonal
     - :math:`D_6`
     - ``12``
     - :math:`\mathbb{Q}(\sqrt{3})`
     - :math:`R_6, M_x`

Arthur L. Loeb's Topological Valency and Coordination Proofs
------------------------------------------------------------

In *Module, Proportion, Symmetry, Rhythm* (:ref:`cite-kepes-1966-module`), crystallographer
:ref:`person-loeb` demonstrated how purely topological incidence counts tightly constrain
planar tilings, foams, crystals, and spherical shells. Let :math:`V_r` count vertices of
valency :math:`r` and :math:`F_k` count :math:`k`-gonal faces on a cellular complex with
Euler characteristic :math:`\chi = V - E + F`. Because every edge joins two vertices and
bounds two faces, :math:`\sum_r r V_r = \sum_k k F_k = 2E`. Defining the exact mean
vertex valency :math:`\bar{v} = 2E / V` and mean face degree :math:`\bar{k} = 2E / F`
immediately yields the **Euler–Loeb reciprocal identity**:

.. math::

   \frac{1}{\bar{k}} + \frac{1}{\bar{v}}
   = \frac{F}{2E} + \frac{V}{2E}
   = \frac{E + \chi}{2E}
   = \frac{1}{2} + \frac{\chi}{2E}.

- **On the Sphere (:math:`S^2, \chi = 2`)**: :math:`\frac{1}{\bar{k}} + \frac{1}{\bar{v}} = \frac{1}{2} + \frac{1}{E}`.
- **On the Euclidean Plane / Torus (:math:`\mathbb{E}^2, \chi = 0`)**: :math:`\frac{1}{\bar{k}} + \frac{1}{\bar{v}} = \frac{1}{2}`.

Multiplying :math:`V - E + F = \chi` by :math:`4` and :math:`6` produces Loeb's exact
valency-defect conservation laws (:func:`~geometor.kepes.symmetry.loeb_valency_invariants`):

.. math::

   \sum_r (4 - r) V_r + \sum_k (4 - k) F_k = 4\chi,
   \qquad
   2\sum_r (3 - r) V_r + \sum_k (6 - k) F_k = 6\chi.

For any trivalent spherical polyhedron or foam (:math:`V_r = 0` for :math:`r \neq 3`), the
second law collapses to :math:`\sum_k (6 - k) F_k = 12`—proving why every :ref:`person-fuller`
geodesic dome, fullerene carbon cage, and hexagonal Ernst Haeckel radiolarian
(`geometor/haeckel <https://geometor.github.io/haeckel/>`_) composed purely of pentagons
and hexagons must contain **exact twelve pentagons** regardless of how many hexagons are added!

Exhaustive Classification of Regular Tilings and Platonic Solids
----------------------------------------------------------------

Setting :math:`\bar{k} = k \ge 3` and :math:`\bar{v} = v \ge 3` turns Loeb's equation
into the integer Diophantine constraint:

.. math::

   \frac{1}{k} + \frac{1}{v} = \frac{1}{2} \iff (k - 2)(v - 2) = 4,
   \qquad
   \frac{1}{k} + \frac{1}{v} > \frac{1}{2} \iff (k - 2)(v - 2) \in \{1, 2, 3\}.

- **Euclidean Regular Tilings** (:func:`~geometor.kepes.symmetry.prove_regular_tilings`):
  The positive divisors of :math:`4` are strictly :math:`1, 2, 4`, proving that **only**
  :math:`(3, 6)` (triangular), :math:`(4, 4)` (square), and :math:`(6, 3)` (hexagonal)
  tile the Euclidean plane—confirming Johannes Kepler's *Harmonices Mundi* Book II
  (`geometor/kepler <https://geometor.github.io/kepler/>`_).
- **Platonic Solids** (:func:`~geometor.kepes.symmetry.prove_platonic_solids`):
  The five integer solutions with :math:`(k - 2)(v - 2) < 4` uniquely recover all five
  Platonic solids via :math:`E = \frac{2kv}{2k + 2v - kv}`: Tetrahedron :math:`\{3,3\}`,
  Cube :math:`\{4,3\}`, Octahedron :math:`\{3,4\}`, Dodecahedron :math:`\{5,3\}`, and
  Icosahedron :math:`\{3,5\}` (`geometor/polyhedra <https://geometor.github.io/polyhedra/>`_).
