r"""Exact symbolic modular proportion lattices and Gestalt dynamic equilibrium.

Implements 100% exact SymPy models (zero ``float`` or ``sympy.Float`` atoms)
formalizing mathematical themes in György Kepes's *Language of Vision* (1944)
and *Module, Proportion, Symmetry, Rhythm* (1966):

- **Modular Proportion Lattices** over :math:`\mathbb{Q}`,
  :math:`\mathbb{Q}(\sqrt{2})`, :math:`\mathbb{Q}(\sqrt{3})`, and
  :math:`\mathbb{Q}(\phi)`: Richard Paul Lohse's cyclic modular progressions,
  Ernő Lendvai's Fibonacci–golden axes (:math:`L/\phi + L/\phi^2 = L`), and
  Jay Hambidge's root rectangles (:math:`\sqrt{1}` through :math:`\sqrt{5}`
  and :math:`\phi`) with exact diagonal quadrance :math:`Q = 1 + n`.
- **Gestalt Dynamic Visual Equilibrium**: exact polygonal visual masses with
  shoelace area :math:`A_i`, centroid :math:`\mathbf{c}_i`, and tonal weight
  :math:`w_i \in \mathbb{Q}^+`; area-weighted visual centroid
  :math:`\bar{\mathbf{x}}`; quadrance-tension functional :math:`T(\mathbf{p})`
  and Huygens–Steiner parallel-axis minimization proof; and exact symbolic
  counterbalance solving.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import sympy as sp
from geometor.model import Model

from geometor.kepes.catalog import assert_no_floats

__all__ = [
    "CounterbalanceSolution",
    "EquilibriumComposition",
    "LendvaiGoldenAxis",
    "LohseProgression",
    "PHI",
    "RootRectangle",
    "SQRT2",
    "SQRT3",
    "SQRT5",
    "VisualMass",
    "build_root_rectangle_model",
    "canonical_equilibrium_composition",
    "hambidge_root_rectangle",
    "lendvai_golden_axis",
    "lohse_modular_progression",
    "quadrance",
    "quadrance_tension",
    "solve_counterbalance",
    "solve_counterbalance_weight",
    "verify_huygens_steiner_tension",
    "visual_centroid",
]

PHI: sp.Expr = (sp.Integer(1) + sp.sqrt(5)) / sp.Integer(2)
SQRT2: sp.Expr = sp.sqrt(2)
SQRT3: sp.Expr = sp.sqrt(3)
SQRT5: sp.Expr = sp.sqrt(5)


def _exact(value: int | sp.Expr) -> sp.Expr:
    """Convert an integer or SymPy expression to exact SymPy after rejecting floats."""
    assert_no_floats(value)
    return sp.sympify(value)


def quadrance(
    p: tuple[int | sp.Expr, int | sp.Expr],
    q: tuple[int | sp.Expr, int | sp.Expr],
) -> sp.Expr:
    """Compute exact Rational Trigonometry quadrance :math:`Q(p, q)`.

    Args:
        p: First exact planar point ``(x1, y1)``.
        q: Second exact planar point ``(x2, y2)``.

    Returns:
        Simplified exact squared Euclidean distance ``(x2 - x1)**2 + (y2 - y1)**2``.
    """
    px, py = _exact(p[0]), _exact(p[1])
    qx, qy = _exact(q[0]), _exact(q[1])
    return sp.simplify((qx - px) ** 2 + (qy - py) ** 2)


@dataclass(frozen=True, slots=True)
class LohseProgression:
    """Exact modular progression and cyclic equilibrium matrix (R. P. Lohse, 1966)."""

    kind: str
    terms: tuple[sp.Expr, ...]
    grid: tuple[tuple[sp.Expr, ...], ...]
    row_sums: tuple[sp.Expr, ...]
    col_sums: tuple[sp.Expr, ...]
    balanced: bool


def lohse_modular_progression(
    kind: str,
    count: int,
    base: int | sp.Expr = sp.Integer(1),
    step: int | sp.Expr = sp.Integer(1),
) -> LohseProgression:
    """Construct an exact Richard Paul Lohse modular progression and cyclic grid.

    Args:
        kind: One of ``"arithmetic"`` (:math:`a_k = b + k s`),
            ``"geometric"`` (:math:`a_k = b s^k`), or
            ``"harmonic"`` (:math:`a_k = b / (1 + k s)`).
        count: Number of progression steps (must be at least ``2``).
        base: Exact initial term :math:`b > 0`.
        step: Exact step parameter :math:`s` (ratio for geometric, increment for
            arithmetic/harmonic).

    Returns:
        :class:`LohseProgression` verifying exact row/column weight conservation.

    Raises:
        ValueError: If ``count < 2`` or ``kind`` is unsupported.
    """
    if count < 2:
        msg = f"Progression count must be >= 2, got {count}"
        raise ValueError(msg)
    b = _exact(base)
    s = _exact(step)

    if kind == "arithmetic":
        terms = tuple(sp.simplify(b + sp.Integer(k) * s) for k in range(count))
    elif kind == "geometric":
        terms = tuple(sp.simplify(b * (s**k)) for k in range(count))
    elif kind == "harmonic":
        terms = tuple(sp.simplify(b / (sp.Integer(1) + sp.Integer(k) * s)) for k in range(count))
    else:
        msg = f"Unsupported progression kind {kind!r}; expected arithmetic, geometric, or harmonic"
        raise ValueError(msg)

    grid = tuple(
        tuple(terms[(i + j) % count] for j in range(count))
        for i in range(count)
    )
    total = sp.simplify(sum(terms, sp.Integer(0)))
    row_sums = tuple(sp.simplify(sum(row, sp.Integer(0))) for row in grid)
    col_sums = tuple(
        sp.simplify(sum((grid[i][j] for i in range(count)), sp.Integer(0)))
        for j in range(count)
    )
    balanced = all(sp.simplify(r - total) == 0 for r in row_sums) and all(
        sp.simplify(c - total) == 0 for c in col_sums
    )
    return LohseProgression(
        kind=kind,
        terms=terms,
        grid=grid,
        row_sums=row_sums,
        col_sums=col_sums,
        balanced=balanced,
    )


@dataclass(frozen=True, slots=True)
class LendvaiGoldenAxis:
    """Exact Fibonacci–golden proportional partition (Ernő Lendvai, 1966)."""

    span: sp.Expr
    major: sp.Expr
    minor: sp.Expr
    fibonacci_terms: tuple[sp.Integer, ...]
    cassini_verified: bool
    geometric_mean_verified: bool


def lendvai_golden_axis(
    span: int | sp.Expr = sp.Integer(1),
    n_fibonacci: int = 10,
) -> LendvaiGoldenAxis:
    r"""Compute exact golden-axis division and Fibonacci invariants (Lendvai, 1966).

    Args:
        span: Exact positive span :math:`L` to partition in extreme and mean ratio.
        n_fibonacci: Number of Fibonacci terms :math:`F_1, \dots, F_n` (at least ``3``).

    Returns:
        :class:`LendvaiGoldenAxis` with exact :math:`\mathbb{Q}(\phi)` segments
        and verified Cassini and geometric-mean identities.

    Raises:
        ValueError: If ``n_fibonacci < 3``.
    """
    if n_fibonacci < 3:
        msg = f"n_fibonacci must be >= 3, got {n_fibonacci}"
        raise ValueError(msg)
    length = _exact(span)
    major = sp.simplify(length / PHI)
    minor = sp.simplify(length / (PHI**2))

    fibs: list[sp.Integer] = [sp.Integer(1), sp.Integer(1)]
    for _ in range(2, n_fibonacci):
        fibs.append(sp.Integer(fibs[-1] + fibs[-2]))

    cassini_ok = all(
        sp.simplify(fibs[k - 1] * fibs[k + 1] - fibs[k] ** 2 - (-1) ** (k + 1)) == 0
        for k in range(1, n_fibonacci - 1)
    )
    sum_ok = sp.simplify(major + minor - length) == 0
    mean_ok = sp.simplify(major**2 - length * minor) == 0

    return LendvaiGoldenAxis(
        span=length,
        major=major,
        minor=minor,
        fibonacci_terms=tuple(fibs),
        cassini_verified=cassini_ok,
        geometric_mean_verified=sum_ok and mean_ok,
    )


@dataclass(frozen=True, slots=True)
class RootRectangle:
    """Exact Jay Hambidge dynamic-symmetry root or golden rectangle."""

    name: str
    width: sp.Expr
    height: sp.Expr
    aspect_ratio: sp.Expr
    reciprocal_width: sp.Expr
    diagonal_quadrance: sp.Expr
    vertices: tuple[tuple[sp.Expr, sp.Expr], ...]
    field_label: str
    reciprocal_verified: bool


def hambidge_root_rectangle(kind: int | str) -> RootRectangle:
    r"""Construct an exact Jay Hambidge root-``n`` or golden rectangle.

    Args:
        kind: Integer ``n`` in ``{1, 2, 3, 4, 5}`` for a :math:`\sqrt{n}`
            rectangle, or ``"phi"`` / ``"golden"`` for a :math:`\phi` rectangle.

    Returns:
        :class:`RootRectangle` with exact vertices, reciprocal strip, and
        diagonal quadrance.

    Raises:
        ValueError: If ``kind`` is not a supported positive integer or ``"phi"``/``"golden"``.
    """
    h = sp.Integer(1)
    if isinstance(kind, str):
        if kind.lower() not in {"phi", "golden"}:
            msg = f"Unsupported rectangle kind: {kind!r}"
            raise ValueError(msg)
        w = sp.simplify(PHI)
        name = "golden"
        field_label = "Q(phi)"
    else:
        if not isinstance(kind, int) or kind < 1:
            msg = f"Root-rectangle index must be a positive int, got {kind!r}"
            raise ValueError(msg)
        w = sp.simplify(sp.sqrt(sp.Integer(kind)))
        name = f"root-{kind}"
        field_label = "Q" if w.is_integer else f"Q(sqrt({kind}))"

    recip_w = sp.simplify(h / w)
    diag_q = sp.simplify(w**2 + h**2)
    verts = (
        (sp.Integer(0), sp.Integer(0)),
        (w, sp.Integer(0)),
        (w, h),
        (sp.Integer(0), h),
    )
    # Reciprocal rectangle has height 1 and width 1/w => ratio 1 / (1/w) == w.
    recip_ok = sp.simplify(h / recip_w - w) == 0
    return RootRectangle(
        name=name,
        width=w,
        height=h,
        aspect_ratio=w,
        reciprocal_width=recip_w,
        diagonal_quadrance=diag_q,
        vertices=verts,
        field_label=field_label,
        reciprocal_verified=recip_ok,
    )


def build_root_rectangle_model(kind: int | str = "phi") -> Model:
    """Build an exact ``geometor.model.Model`` of a root or golden rectangle.

    Constructs the outer rectangle and its exact reciprocal subdivision diagonal
    using ``auto_intersect=False`` and zero floating-point coordinates.

    Args:
        kind: Root index ``n`` (e.g. ``2``, ``3``, ``5``) or ``"phi"``.

    Returns:
        Verified :class:`geometor.model.Model` instance with exact coordinates.
    """
    rect = hambidge_root_rectangle(kind)
    w, h = rect.width, rect.height
    model = Model(name=f"kepes_{rect.name}_rectangle", auto_intersect=False)
    p_a = model.set_point(sp.Integer(0), sp.Integer(0), ID="A", classes=["given"])
    p_b = model.set_point(w, sp.Integer(0), ID="B", classes=["given"])
    p_c = model.set_point(w, h, ID="C", classes=["given"])
    p_d = model.set_point(sp.Integer(0), h, ID="D", classes=["given"])
    p_e = model.set_point(rect.reciprocal_width, sp.Integer(0), ID="E")
    p_f = model.set_point(rect.reciprocal_width, h, ID="F")

    model.construct_polygon([p_a, p_b, p_c, p_d], classes=["given"])
    model.construct_segment(p_e, p_f)
    diag_ac = model.construct_line(p_a, p_c)
    recip_de = model.construct_line(p_d, p_e)
    eye = model.intersect(diag_ac, recip_de, ID="O")
    if isinstance(eye, list):
        eye_pt = eye[0]
    else:
        eye_pt = eye
    # Verify orthogonality of main diagonal AC and reciprocal diagonal DE:
    # dot(B - A + D - A, E - D) = w*(1/w) + 1*(-1) = 0 identically!
    model.assert_perpendicular(diag_ac, recip_de)
    model.conclude(
        f"Reciprocal diagonal DE meets main diagonal AC perpendicularly at eye "
        f"O=({eye_pt.x}, {eye_pt.y})."
    )
    return model


@dataclass(frozen=True, slots=True)
class VisualMass:
    """Exact planar polygonal visual mass with symbolic optical weight."""

    label: str
    vertices: tuple[tuple[sp.Expr, sp.Expr], ...]
    weight: sp.Expr
    area: sp.Expr
    centroid: tuple[sp.Expr, sp.Expr]
    moment: sp.Expr

    @classmethod
    def from_polygon(
        cls,
        label: str,
        vertices: Sequence[tuple[int | sp.Expr, int | sp.Expr]],
        weight: int | sp.Expr = sp.Integer(1),
    ) -> VisualMass:
        """Create an exact :class:`VisualMass` from simple polygon vertices.

        Args:
            label: Element identifier.
            vertices: At least 3 exact ``(x, y)`` polygon vertices.
            weight: Exact positive tonal weight :math:`w > 0`.

        Returns:
            Exact :class:`VisualMass` with computed shoelace area and centroid.

        Raises:
            ValueError: If fewer than 3 vertices are given, area is zero, or weight <= 0.
        """
        if len(vertices) < 3:
            msg = f"Polygon requires at least 3 vertices, got {len(vertices)}"
            raise ValueError(msg)
        w = _exact(weight)
        if sp.simplify(w <= 0) == sp.true:
            msg = f"Visual weight must be strictly positive, got {w!r}"
            raise ValueError(msg)

        pts = tuple((_exact(x), _exact(y)) for x, y in vertices)
        n = len(pts)
        signed_double_area = sp.Integer(0)
        cx_num = sp.Integer(0)
        cy_num = sp.Integer(0)
        for i in range(n):
            x0, y0 = pts[i]
            x1, y1 = pts[(i + 1) % n]
            cross_val = x0 * y1 - x1 * y0
            signed_double_area += cross_val
            cx_num += (x0 + x1) * cross_val
            cy_num += (y0 + y1) * cross_val

        signed_double_area = sp.simplify(signed_double_area)
        if signed_double_area == 0:
            msg = f"Degenerate zero-area polygon for VisualMass {label!r}"
            raise ValueError(msg)

        area = sp.simplify(sp.Abs(signed_double_area) / sp.Integer(2))
        cx = sp.simplify(cx_num / (sp.Integer(3) * signed_double_area))
        cy = sp.simplify(cy_num / (sp.Integer(3) * signed_double_area))
        moment = sp.simplify(w * area)
        return cls(
            label=label,
            vertices=pts,
            weight=w,
            area=area,
            centroid=(cx, cy),
            moment=moment,
        )

    @classmethod
    def from_rect(
        cls,
        label: str,
        x: int | sp.Expr,
        y: int | sp.Expr,
        width: int | sp.Expr,
        height: int | sp.Expr,
        weight: int | sp.Expr = sp.Integer(1),
    ) -> VisualMass:
        """Create an axis-aligned rectangular :class:`VisualMass`.

        Args:
            label: Element identifier.
            x: Lower-left ``x`` coordinate.
            y: Lower-left ``y`` coordinate.
            width: Exact positive width.
            height: Exact positive height.
            weight: Exact positive tonal weight.

        Returns:
            Exact rectangular :class:`VisualMass`.
        """
        x0, y0 = _exact(x), _exact(y)
        w_val, h_val = _exact(width), _exact(height)
        if sp.simplify(w_val <= 0) == sp.true or sp.simplify(h_val <= 0) == sp.true:
            msg = f"Rectangle dimensions must be positive, got ({w_val}, {h_val})"
            raise ValueError(msg)
        return cls.from_polygon(
            label=label,
            vertices=(
                (x0, y0),
                (sp.simplify(x0 + w_val), y0),
                (sp.simplify(x0 + w_val), sp.simplify(y0 + h_val)),
                (x0, sp.simplify(y0 + h_val)),
            ),
            weight=weight,
        )


def visual_centroid(masses: Sequence[VisualMass]) -> tuple[sp.Expr, sp.Expr]:
    r"""Compute exact area-weighted Gestalt visual centroid.

    .. math::

       \bar{\mathbf{x}} = \frac{\sum_i w_i A_i \mathbf{c}_i}{\sum_i w_i A_i}

    Args:
        masses: Non-empty sequence of :class:`VisualMass` elements.

    Returns:
        Exact symbolic centroid ``(x_bar, y_bar)``.

    Raises:
        ValueError: If ``masses`` is empty.
    """
    if not masses:
        msg = "At least one VisualMass is required to compute visual_centroid"
        raise ValueError(msg)
    total_m = sp.simplify(sum((m.moment for m in masses), sp.Integer(0)))
    x_num = sp.simplify(sum((m.moment * m.centroid[0] for m in masses), sp.Integer(0)))
    y_num = sp.simplify(sum((m.moment * m.centroid[1] for m in masses), sp.Integer(0)))
    return (sp.simplify(x_num / total_m), sp.simplify(y_num / total_m))


def quadrance_tension(
    masses: Sequence[VisualMass],
    point: tuple[int | sp.Expr, int | sp.Expr],
) -> sp.Expr:
    r"""Evaluate exact quadrance-tension functional :math:`T(\mathbf{p})`.

    .. math::

       T(\mathbf{p}) = \sum_i w_i A_i \, Q(\mathbf{p}, \mathbf{c}_i)

    Args:
        masses: Sequence of :class:`VisualMass` elements.
        point: Exact reference point ``(px, py)``.

    Returns:
        Exact simplified symbolic tension value.
    """
    pt = (_exact(point[0]), _exact(point[1]))
    return sp.simplify(
        sum((m.moment * quadrance(pt, m.centroid) for m in masses), sp.Integer(0))
    )


def verify_huygens_steiner_tension(
    masses: Sequence[VisualMass],
    point: tuple[int | sp.Expr, int | sp.Expr],
) -> tuple[sp.Expr, sp.Expr, bool]:
    r"""Verify the exact parallel-axis visual-tension identity at ``point``.

    Proves symbolically that

    .. math::

       T(\mathbf{p}) = T(\bar{\mathbf{x}}) + M \, Q(\mathbf{p}, \bar{\mathbf{x}}),
       \qquad M = \sum_i w_i A_i,

    certifying that :math:`\bar{\mathbf{x}}` uniquely minimizes quadrance tension.

    Args:
        masses: Non-empty sequence of :class:`VisualMass` elements.
        point: Arbitrary exact test point ``(px, py)``.

    Returns:
        Tuple ``(T(p), T(x_bar) + M * Q(p, x_bar), proved)``.
    """
    center = visual_centroid(masses)
    total_m = sp.simplify(sum((m.moment for m in masses), sp.Integer(0)))
    lhs = quadrance_tension(masses, point)
    rhs = sp.simplify(quadrance_tension(masses, center) + total_m * quadrance(point, center))
    return (lhs, rhs, sp.simplify(lhs - rhs) == 0)


@dataclass(frozen=True, slots=True)
class CounterbalanceSolution:
    """Exact symbolic solution restoring asymmetric visual masses to equilibrium."""

    target_center: tuple[sp.Expr, sp.Expr]
    unbalanced_centroid: tuple[sp.Expr, sp.Expr]
    compensating_mass: VisualMass
    combined_centroid: tuple[sp.Expr, sp.Expr]
    tension_before: sp.Expr
    tension_after: sp.Expr
    proved: bool


def solve_counterbalance(
    masses: Sequence[VisualMass],
    target_center: tuple[int | sp.Expr, int | sp.Expr],
    *,
    width: int | sp.Expr,
    height: int | sp.Expr,
    weight: int | sp.Expr,
    label: str = "Counterbalance",
) -> CounterbalanceSolution:
    r"""Symbolically solve for the compensating rectangular mass restoring equilibrium.

    Given an asymmetric composition ``masses``, a target equilibrium center
    :math:`\mathbf{x}^*`, and a compensating rectangle of exact dimensions
    ``(width, height)`` and tonal weight ``weight``, solves

    .. math::

       \mathbf{c}_c = \mathbf{x}^* + \frac{\sum_i w_i A_i (\mathbf{x}^* - \mathbf{c}_i)}{w_c A_c}

    so that the augmented composition has exact visual centroid :math:`\mathbf{x}^*`.

    Args:
        masses: Initial asymmetric :class:`VisualMass` elements.
        target_center: Exact target center ``(x_star, y_star)``.
        width: Exact positive width of compensating rectangle.
        height: Exact positive height of compensating rectangle.
        weight: Exact positive tonal weight of compensating rectangle.
        label: Label assigned to the compensating mass.

    Returns:
        :class:`CounterbalanceSolution` with exact verification flag.
    """
    tx, ty = _exact(target_center[0]), _exact(target_center[1])
    w_dim, h_dim, wt = _exact(width), _exact(height), _exact(weight)
    if (
        sp.simplify(w_dim <= 0) == sp.true
        or sp.simplify(h_dim <= 0) == sp.true
        or sp.simplify(wt <= 0) == sp.true
    ):
        msg = "Compensating width, height, and weight must be strictly positive"
        raise ValueError(msg)

    m_comp = sp.simplify(wt * w_dim * h_dim)
    unbal = visual_centroid(masses)
    moment_dx = sp.expand(sum((m.moment * (tx - m.centroid[0]) for m in masses), sp.Integer(0)))
    moment_dy = sp.expand(sum((m.moment * (ty - m.centroid[1]) for m in masses), sp.Integer(0)))

    cx = sp.expand(sp.simplify(tx + moment_dx / m_comp))
    cy = sp.expand(sp.simplify(ty + moment_dy / m_comp))
    comp_mass = VisualMass.from_rect(
        label=label,
        x=sp.expand(cx - w_dim / sp.Integer(2)),
        y=sp.expand(cy - h_dim / sp.Integer(2)),
        width=w_dim,
        height=h_dim,
        weight=wt,
    )
    all_masses = (*masses, comp_mass)
    comb = visual_centroid(all_masses)
    proved = sp.simplify(comb[0] - tx) == 0 and sp.simplify(comb[1] - ty) == 0
    return CounterbalanceSolution(
        target_center=(tx, ty),
        unbalanced_centroid=unbal,
        compensating_mass=comp_mass,
        combined_centroid=comb,
        tension_before=quadrance_tension(masses, (tx, ty)),
        tension_after=quadrance_tension(all_masses, (tx, ty)),
        proved=proved,
    )


def solve_counterbalance_weight(
    masses: Sequence[VisualMass],
    target_center: tuple[int | sp.Expr, int | sp.Expr],
    candidate_centroid: tuple[int | sp.Expr, int | sp.Expr],
    candidate_area: int | sp.Expr,
) -> sp.Expr:
    r"""Solve for the exact tonal weight required at a fixed collinear counterbalance locus.

    Args:
        masses: Initial asymmetric :class:`VisualMass` elements.
        target_center: Target equilibrium point :math:`\mathbf{x}^*`.
        candidate_centroid: Fixed centroid :math:`\mathbf{c}_c` on the ray opposite
            the initial centroid through :math:`\mathbf{x}^*`.
        candidate_area: Exact positive area :math:`A_c` of the compensating shape.

    Returns:
        Exact positive tonal weight :math:`w_c` achieving :math:`\bar{\mathbf{x}} = \mathbf{x}^*`.

    Raises:
        ValueError: If ``candidate_centroid`` is not collinear with and opposite
            to the initial visual centroid across ``target_center``.
    """
    tx, ty = _exact(target_center[0]), _exact(target_center[1])
    cx, cy = _exact(candidate_centroid[0]), _exact(candidate_centroid[1])
    area_c = _exact(candidate_area)
    if sp.simplify(area_c <= 0) == sp.true:
        msg = f"candidate_area must be positive, got {area_c!r}"
        raise ValueError(msg)

    unbal = visual_centroid(masses)
    total_m = sp.simplify(sum((m.moment for m in masses), sp.Integer(0)))
    dx_req = sp.simplify(tx - unbal[0])
    dy_req = sp.simplify(ty - unbal[1])
    dx_c = sp.simplify(cx - tx)
    dy_c = sp.simplify(cy - ty)

    if sp.simplify(dx_req * dy_c - dy_req * dx_c) != 0:
        msg = "candidate_centroid is not collinear with initial centroid through target_center"
        raise ValueError(msg)

    if dx_c != 0:
        ratio = sp.simplify(dx_req / dx_c)
    elif dy_c != 0:
        ratio = sp.simplify(dy_req / dy_c)
    else:
        msg = "candidate_centroid cannot coincide with target_center"
        raise ValueError(msg)

    weight_c = sp.simplify(total_m * ratio / area_c)
    if sp.simplify(weight_c <= 0) == sp.true:
        msg = "candidate_centroid must lie on the opposite side of target_center"
        raise ValueError(msg)
    return weight_c


@dataclass(frozen=True, slots=True)
class EquilibriumComposition:
    r"""Canonical Gestalt equilibrium composition over :math:`\mathbb{Q}(\phi, \sqrt{2})`."""

    canvas_width: sp.Expr
    canvas_height: sp.Expr
    target_center: tuple[sp.Expr, sp.Expr]
    initial_masses: tuple[VisualMass, ...]
    solution: CounterbalanceSolution


def canonical_equilibrium_composition() -> EquilibriumComposition:
    r"""Build the canonical golden/root-2 Gestalt equilibrium composition for Catalog I.

    Inside a :math:`10 \times 6` modular field centered at :math:`(5, 3)`,
    places three asymmetric visual masses proportioned in :math:`\mathbb{Q}`,
    :math:`\mathbb{Q}(\sqrt{2})`, and :math:`\mathbb{Q}(\phi)`, then solves
    symbolically for a dense dark-value compensating accent restoring exact
    visual equilibrium at :math:`(5, 3)`.

    Returns:
        Verified :class:`EquilibriumComposition` instance.
    """
    canvas_w = sp.Integer(10)
    canvas_h = sp.Integer(6)
    target = (sp.Integer(5), sp.Integer(3))

    # Mass M1: Golden rectangle (phi x 1) scaled by 2 -> (2*phi x 2), light tonal weight 1/2
    m1 = VisualMass.from_rect(
        label="M1 (Golden Field)",
        x=sp.Rational(3, 5),
        y=sp.Rational(16, 5),
        width=sp.simplify(sp.Integer(2) * PHI),
        height=sp.Integer(2),
        weight=sp.Rational(1, 2),
    )
    # Mass M2: Root-2 rectangle (sqrt(2) x 1) scaled by 3/2, mid tonal weight 1
    m2 = VisualMass.from_rect(
        label="M2 (Root-2 Bar)",
        x=sp.Rational(9, 10),
        y=sp.Rational(4, 5),
        width=sp.simplify(sp.Rational(3, 2) * SQRT2),
        height=sp.Rational(3, 2),
        weight=sp.Integer(1),
    )
    # Mass M3: Rational anchor square (6/5 x 6/5), tonal weight 3/2
    m3 = VisualMass.from_rect(
        label="M3 (Anchor Square)",
        x=sp.Rational(23, 5),
        y=sp.Rational(21, 5),
        width=sp.Rational(6, 5),
        height=sp.Rational(6, 5),
        weight=sp.Rational(3, 2),
    )

    initial = (m1, m2, m3)
    # Compact high-density compensating accent (width = 3/2, height = 3/2, weight = 10/3)
    sol = solve_counterbalance(
        initial,
        target,
        width=sp.Rational(3, 2),
        height=sp.Rational(3, 2),
        weight=sp.Rational(10, 3),
        label="M4 (Counterbalance)",
    )
    return EquilibriumComposition(
        canvas_width=canvas_w,
        canvas_height=canvas_h,
        target_center=target,
        initial_masses=initial,
        solution=sol,
    )
