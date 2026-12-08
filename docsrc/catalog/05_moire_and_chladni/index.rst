:layout: book
:type: catalog_entry
:order: 5
:title: Pythagorean Rational Moiré and Chladni Nodal Interference Fields
:breadcrumb_title: V. Rational Moiré & Chladni Fields
:excerpt: Exact SO(2, Q) Pythagorean-triple moiré superlattices with rational beat quadrance Q_beat = c / (2(c - a)) paired with exact Chladni (m, n) standing-wave nodal eigenfunctions linking directly to Hans Kayser's Lambdoma.

.. _kepes-05:

==================================================================
Pythagorean Rational Moiré and Chladni Nodal Interference Fields
==================================================================

.. enunciation::

   For every primitive Pythagorean triple :math:`(a, b, c)` (:math:`a^2 + b^2 = c^2`),
   superposing the integer square lattice :math:`\mathbb{Z}^2` with its rational rotation
   :math:`R(\mathbb{Z}^2)`, :math:`R = \frac{1}{c}\begin{pmatrix} a & -b \\ b & a \end{pmatrix} \in SO(2, \mathbb{Q})`,
   creates an exact periodic Coincidence Site Lattice (CSL) of index :math:`\Sigma = c`
   and exact rational moiré beat quadrance :math:`Q_{\text{beat}} = \frac{c}{2(c - a)} \in \mathbb{Q}^+`.
   In parallel, every free-edge square Chladni mode
   :math:`u_{m,n}^{\pm}(x, y) = \cos(m\pi x)\cos(n\pi y) \pm \cos(n\pi x)\cos(m\pi y)`
   satisfies :math:`\nabla^2 u_{m,n}^{\pm} = -\pi^2(m^2 + n^2) u_{m,n}^{\pm}`, vanishes
   identically along exact nodal diagonals and rational universal crossings, and maps
   directly onto Hans Kayser's rational Lambdoma ratio :math:`L(m, n) = m / n`.

.. picture:: kepes_rational_moire.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KEPES-05``
   * - **Conceptual Locus**
     - :ref:`cite-kepes-1956` (*The New Landscape in Art and Science*) · :ref:`cite-kepes-1965-motion` · :ref:`cite-kepes-1966-module`
   * - **Algebraic Field**
     - :math:`\mathbb{Q}` (pure rational arithmetic, zero floating-point trigonometry)
   * - **Exact SymPy Validators**
     - :func:`geometor.kepes.interference.rational_moire_analysis`, :func:`geometor.kepes.interference.chladni_mode`, :func:`geometor.kepes.interference.find_chladni_degeneracies`
   * - **GEOMETOR Concordance**
     - `geometor/wildberger <https://geometor.github.io/wildberger/>`_, `geometor/kayser <https://geometor.github.io/kayser/>`_, `geometor/euclid <https://geometor.github.io/euclid/>`_

Pythagorean Rational-Angle Moiré Superlattices
----------------------------------------------

Optical moiré fringes—celebrated across Kepes's *New Landscape* (:ref:`cite-kepes-1956`)
and *The Nature and Art of Motion* (:ref:`cite-kepes-1965-motion`)—arise when two
periodic grids are superposed at a slight relative rotation. When the rotation angle
satisfies :math:`\cos\theta = a/c` and :math:`\sin\theta = b/c` for a primitive
Pythagorean triple :math:`(a, b, c)`, the rotation matrix

.. math::

   R = \frac{1}{c} \begin{pmatrix} a & -b \\ b & a \end{pmatrix} \in SO(2, \mathbb{Q})

requires **zero transcendental functions**. The fundamental moiré beat wavevector
:math:`\Delta \mathbf{k} = R \mathbf{e}_1 - \mathbf{e}_1 = \left(\frac{a - c}{c},\; \frac{b}{c}\right)`
has exact reciprocal quadrance

.. math::

   |\Delta \mathbf{k}|^2
   = \frac{(a - c)^2 + b^2}{c^2}
   = \frac{a^2 + b^2 + c^2 - 2ac}{c^2}
   = \frac{2(c - a)}{c},

so the real-space :term:`Rational Moiré Beat Quadrance` is strictly rational:

.. math::

   Q_{\text{beat}} = \lambda_{\text{beat}}^2 = \frac{1}{|\Delta \mathbf{k}|^2} = \frac{c}{2(c - a)} \in \mathbb{Q}^+.

Equivalently, the columns of :math:`(R - I)^{-1} \in M_2(\mathbb{Q})` form an orthogonal
real-space beat basis of exact quadrance :math:`Q_{\text{beat}}`. Meanwhile, Euclid's
parametrization of primitive Pythagorean triples (:math:`c = p^2 + q^2`) yields the exact
primitive integer basis :math:`(\mathbf{w}_1, \mathbf{w}_2)` of the
:term:`Coincidence Site Lattice` :math:`\mathbb{Z}^2 \cap R(\mathbb{Z}^2)` with exact
supercell area (index) :math:`\Sigma = c` and basis quadrance :math:`Q(\mathbf{w}_j) = c`:

.. list-table::
   :header-rows: 1
   :widths: 16 14 18 14 20 18

   * - Triple :math:`(a, b, c)`
     - Spread :math:`b^2/c^2`
     - Beat :math:`Q_{\text{beat}}`
     - CSL :math:`\Sigma`
     - CSL Basis :math:`\mathbf{w}_1, \mathbf{w}_2`
     - Exact Angle Scale
   * - ``(3, 4, 5)``
     - :math:`16/25`
     - :math:`5/4`
     - ``5``
     - :math:`(2, 1),\; (-1, 2)`
     - Large-angle beat
   * - ``(4, 3, 5)``
     - :math:`9/25`
     - :math:`5/2`
     - ``5``
     - :math:`(1, 2),\; (-2, 1)`
     - Medium-angle beat
   * - ``(5, 12, 13)``
     - :math:`144/169`
     - :math:`13/16`
     - ``13``
     - :math:`(3, 2),\; (-2, 3)`
     - Dense coincidence
   * - ``(12, 5, 13)``
     - :math:`25/169`
     - :math:`13/2`
     - ``13``
     - :math:`(2, 3),\; (-3, 2)`
     - Wide moiré band
   * - ``(8, 15, 17)``
     - :math:`225/289`
     - :math:`17/18`
     - ``17``
     - :math:`(1, 4),\; (-4, 1)`
     - High-index lattice
   * - ``(15, 8, 17)``
     - :math:`64/289`
     - :math:`17/4`
     - ``17``
     - :math:`(4, 1),\; (-1, 4)`
     - Medium-wide moiré
   * - ``(7, 24, 25)``
     - :math:`576/625`
     - :math:`25/36`
     - ``25``
     - :math:`(4, 3),\; (-3, 4)`
     - Fine lattice
   * - ``(24, 7, 25)``
     - :math:`49/625`
     - :math:`25/2`
     - ``25``
     - :math:`(3, 4),\; (-4, 3)`
     - Broad optical beat

Chladni Standing-Wave Eigenfunctions and the Kayser Lambdoma Bridge
-------------------------------------------------------------------

.. picture:: kepes_chladni_nodal.svg

Among the most celebrated scientific morphologies in *The New Landscape in Art and
Science* (:ref:`cite-kepes-1956`) are Ernst Chladni's acoustic sand figures—visualizing
the stationary nodal curves where a vibrating plate remains at rest. On the normalized
free-edge square plate :math:`[0, 1]^2`, every integer pair :math:`(m, n) \in \mathbb{Z}_{>0}^2`
generates the exact symmetric (:math:`+`) and anti-symmetric (:math:`-`) eigenmodes
verified symbolically by :func:`~geometor.kepes.interference.chladni_mode`:

.. math::

   u_{m,n}^{\pm}(x, y) = \cos(m\pi x)\cos(n\pi y) \pm \cos(n\pi x)\cos(m\pi y),

satisfying exact Neumann free-edge boundary conditions (:math:`\partial u / \partial n = 0`
on all four sides) and the exact Helmholtz–Laplacian eigenvalue equation

.. math::

   \nabla^2 u_{m,n}^{\pm}(x, y) = -\pi^2(m^2 + n^2)\, u_{m,n}^{\pm}(x, y).

Three exact algebraic structures emerge directly from :mod:`geometor.kepes.interference`:

1. **Exact Nodal Diagonals**: For every anti-symmetric mode :math:`u_{m,n}^{-}`, the main
   diagonal :math:`x = y` is identically nodal; whenever :math:`m \equiv n \pmod 2` (as in
   :math:`(3, 5)^{-}` above), the anti-diagonal :math:`x + y = 1` is simultaneously nodal.
   For symmetric modes :math:`u_{m,n}^{+}`, :math:`x + y = 1` is nodal whenever :math:`m + n`
   is odd.
2. **Universal Rational Nodal Crossings**: Regardless of sign (:math:`+` or :math:`-`),
   every point in the rational grid
   :math:`\left\{\left(\tfrac{2j+1}{2m}, \tfrac{2k+1}{2m}\right)\right\} \cup \left\{\left(\tfrac{2j+1}{2n}, \tfrac{2k+1}{2n}\right)\right\}`
   annihilates both cosine terms simultaneously—yielding **33 exact rational nodal
   intersections** on the :math:`(3, 5)` plate (since :math:`3^2 + 5^2 - 1 = 33`, sharing
   the plate center :math:`(\tfrac{1}{2}, \tfrac{1}{2})`).
3. **Direct Bridge to Hans Kayser's Lambdoma (`geometor/kayser`)**: Every integer Chladni
   mode pair :math:`(m, n)` directly indexes a rational coordinate :math:`L(m, n) = m / n`
   in Hans Kayser's Pythagorean Lambdoma (`geometor/kayser <https://geometor.github.io/kayser/>`_)—for
   example, the :math:`(3, 5)` Chladni plate illustrated above corresponds to the exact
   just-intonation major sixth :math:`5/3` (and its reciprocal minor axis :math:`3/5`),
   while accidental spectral degeneracies (:func:`~geometor.kepes.interference.find_chladni_degeneracies`)
   occur precisely where two distinct integer pairs share a sum of squares, such as
   :math:`1^2 + 7^2 = 5^2 + 5^2 = 50` and :math:`1^2 + 8^2 = 4^2 + 7^2 = 65`.
