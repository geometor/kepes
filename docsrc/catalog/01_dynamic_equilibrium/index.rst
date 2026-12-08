:layout: book
:type: catalog_entry
:order: 1
:title: Gestalt Dynamic Visual Equilibrium and Quadrance Tension
:breadcrumb_title: I. Dynamic Visual Equilibrium
:excerpt: Exact symbolic formulation of Gestalt visual balance via area-weighted optical centroids, quadrance-tension minimization (Huygens-Steiner identity), and symbolic counterbalance solving over Q(phi, sqrt(2)).

.. _kepes-01:

========================================================
Gestalt Dynamic Visual Equilibrium and Quadrance Tension
========================================================

.. enunciation::

   Given planar polygonal visual masses :math:`M_1, \dots, M_n` with exact shoelace
   areas :math:`A_i`, geometric centroids :math:`\mathbf{c}_i`, and positive tonal
   weights :math:`w_i \in \mathbb{Q}^+`, the quadrance-tension functional
   :math:`T(\mathbf{p}) = \sum_i w_i A_i Q(\mathbf{p}, \mathbf{c}_i)` attains its
   unique global minimum at the exact optical centroid
   :math:`\bar{\mathbf{x}} = \frac{\sum_i w_i A_i \mathbf{c}_i}{\sum_i w_i A_i}`,
   satisfying :math:`T(\mathbf{p}) = T(\bar{\mathbf{x}}) + M Q(\mathbf{p}, \bar{\mathbf{x}})`.
   Any asymmetric composition is restored to exact equilibrium at a target center
   :math:`\mathbf{x}^*` by a compensating visual mass centered at
   :math:`\mathbf{c}_c = \mathbf{x}^* + \frac{\sum_i w_i A_i (\mathbf{x}^* - \mathbf{c}_i)}{w_c A_c}`.

.. picture:: kepes_dynamic_equilibrium.svg

Catalog Provenance
------------------

.. list-table::
   :widths: 26 74

   * - **Catalog ID**
     - ``KEPES-01``
   * - **Conceptual Locus**
     - :ref:`cite-kepes-1944` (*Language of Vision*) · :ref:`person-arnheim` (:ref:`cite-kepes-1965-education`) · :ref:`source-smithsonian-aaa-kepes`
   * - **Algebraic Field**
     - :math:`\mathbb{Q}(\phi, \sqrt{2})` (100% exact ``SymPy``)
   * - **Exact SymPy Validator**
     - :func:`geometor.kepes.equilibrium.canonical_equilibrium_composition`, :func:`geometor.kepes.equilibrium.verify_huygens_steiner_tension`
   * - **GEOMETOR Concordance**
     - `geometor/wildberger <https://geometor.github.io/wildberger/>`_, `geometor/divine <https://geometor.github.io/divine/>`_, `geometor/hambidge <https://geometor.github.io/hambidge/>`_

Polygonal Optical Mass and Visual Centroid
------------------------------------------

In *Language of Vision* (:ref:`cite-kepes-1944`), :ref:`person-kepes` treated the
picture plane as an active force field in which visual balance arises not solely from
bilateral symmetry, but from the dynamic counterpoise of unequal shapes, sizes, tonal
densities, and positional levers. To model this perceptual balance without numerical
approximation, represent each compositional element as an exact counter-clockwise simple
polygon :math:`P_i = (\mathbf{v}_{i,0}, \dots, \mathbf{v}_{i,m-1})` with positive tonal
weight :math:`w_i \in \mathbb{Q}^+` (:class:`~geometor.kepes.equilibrium.VisualMass`).

Using the exact shoelace cross terms :math:`\gamma_k = x_k y_{k+1} - x_{k+1} y_k`, the
exact area and geometric centroid of element :math:`P_i` are rational functions of its
vertices:

.. math::

   A_i = \frac{1}{2} \left| \sum_{k=0}^{m-1} \gamma_k \right|,
   \qquad
   \mathbf{c}_i = \frac{1}{6 A_i} \sum_{k=0}^{m-1} (\mathbf{v}_k + \mathbf{v}_{k+1}) \gamma_k.

Defining the optical moment :math:`M_i = w_i A_i` and total optical mass
:math:`M = \sum_{i=1}^n M_i`, the exact :term:`Dynamic Visual Equilibrium` locus is the
area-weighted optical centroid (:func:`~geometor.kepes.equilibrium.visual_centroid`):

.. math::

   \bar{\mathbf{x}} = \frac{1}{M} \sum_{i=1}^n w_i A_i \mathbf{c}_i.

Quadrance-Tension Minimization (Huygens–Steiner Theorem)
--------------------------------------------------------

Rather than introducing Euclidean square-root distances, measure the separation between
any candidate focal center :math:`\mathbf{p}` and element centroid :math:`\mathbf{c}_i`
through Rational Trigonometry quadrance
:math:`Q(\mathbf{p}, \mathbf{c}_i) = (p_x - c_{ix})^2 + (p_y - c_{iy})^2`. The total
:term:`Quadrance Tension` across the composition is

.. math::

   T(\mathbf{p}) = \sum_{i=1}^n M_i \, Q(\mathbf{p}, \mathbf{c}_i).

Expanding :math:`\mathbf{p} - \mathbf{c}_i = (\mathbf{p} - \bar{\mathbf{x}}) + (\bar{\mathbf{x}} - \mathbf{c}_i)`
causes the cross term :math:`2(\mathbf{p} - \bar{\mathbf{x}}) \cdot \sum_i M_i (\bar{\mathbf{x}} - \mathbf{c}_i)`
to vanish identically by definition of :math:`\bar{\mathbf{x}}`, yielding the exact
algebraic identity verified by :func:`~geometor.kepes.equilibrium.verify_huygens_steiner_tension`:

.. math::

   T(\mathbf{p}) = T(\bar{\mathbf{x}}) + M \, Q(\mathbf{p}, \bar{\mathbf{x}}).

Because :math:`M > 0` and :math:`Q(\mathbf{p}, \bar{\mathbf{x}}) \ge 0` with equality
if and only if :math:`\mathbf{p} = \bar{\mathbf{x}}`, the optical centroid is the
unique global minimizer of visual quadrance tension. Any displacement of :math:`\bar{\mathbf{x}}`
away from the frame center :math:`\mathbf{x}^*` injects an exact excess structural
tension :math:`\Delta T = M \, Q(\mathbf{x}^*, \bar{\mathbf{x}})`.

Exact Symbolic Counterbalance Synthesis
---------------------------------------

To restore an asymmetric set of masses :math:`\{M_1, \dots, M_n\}` to exact equilibrium
at a target center :math:`\mathbf{x}^*`, introduce a compensating visual mass
:math:`M_c = w_c A_c > 0`. Enforcing
:math:`\sum_{i=1}^n M_i (\mathbf{c}_i - \mathbf{x}^*) + M_c (\mathbf{c}_c - \mathbf{x}^*) = \mathbf{0}`
yields two complementary exact solvers:

1. **Position Solver** (:func:`~geometor.kepes.equilibrium.solve_counterbalance`): Given
   a compensating shape of dimensions :math:`(W_c, H_c)` and tonal weight :math:`w_c`,
   its required centroid is the exact closed-form expression

   .. math::

      \mathbf{c}_c = \mathbf{x}^* + \frac{1}{w_c W_c H_c} \sum_{i=1}^n w_i A_i (\mathbf{x}^* - \mathbf{c}_i).

2. **Tonal-Weight Solver** (:func:`~geometor.kepes.equilibrium.solve_counterbalance_weight`):
   Given a fixed compensating shape centered on the opposing lever ray through
   :math:`\mathbf{x}^*`, its exact balancing tonal density is
   :math:`w_c = \frac{M}{A_c} \frac{\|\mathbf{x}^* - \bar{\mathbf{x}}\|}{\|\mathbf{c}_c - \mathbf{x}^*\|}`
   computed purely by exact rational ratio without square roots.

Canonical Golden and Root-2 Composition
---------------------------------------

The diagram above renders :func:`~geometor.kepes.equilibrium.canonical_equilibrium_composition`
inside a :math:`10 \times 6` modular field centered at :math:`\mathbf{x}^* = (5, 3)`.
Three asymmetric elements—a golden field (:math:`2\phi \times 2`, :math:`w_1 = 1/2`), a
root-2 bar (:math:`\tfrac{3}{2}\sqrt{2} \times \tfrac{3}{2}`, :math:`w_2 = 1`), and an
anchor square (:math:`\tfrac{6}{5} \times \tfrac{6}{5}`, :math:`w_3 = 3/2`)—pull the
unbalanced centroid :math:`\bar{\mathbf{x}}_0` into the upper-left quadrant. Solving
symbolically for a compact dark accent :math:`M_4` (:math:`\tfrac{3}{2} \times \tfrac{3}{2}`,
:math:`w_4 = 10/3`, :math:`M_4 = 15/2`) places its exact centroid in :math:`\mathbb{Q}(\phi, \sqrt{2})`
at

.. math::

   \mathbf{c}_4 = \left(
     \frac{34\sqrt{5}}{75} + \frac{123\sqrt{2}}{100} + \frac{35093}{7500},\;
     -\frac{4\sqrt{5}}{25} + \frac{87\sqrt{2}}{200} + \frac{1451}{625}
   \right),

bringing the combined four-element optical centroid back to :math:`(5, 3)` with exact
zero algebraic residual.
