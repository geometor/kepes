r"""Exact symbolic frieze groups, wallpaper groups, and Arthur Loeb valency proofs.

Implements 100% exact :math:`3 \times 3` homogeneous affine transformation
matrices over :math:`\mathbb{Q}` and :math:`\mathbb{Q}(\sqrt{3})` generating
all **7 frieze groups** and all **17 wallpaper groups**, together with exact
symbolic verification of lattice preservation, quotient-group closure, and
point-group order.

Also implements **Arthur L. Loeb's topological valency and coordination
invariants** (from György Kepes, ed., *Module, Proportion, Symmetry, Rhythm*,
1966), proving the Euler–Loeb reciprocal valency identity on the sphere and
Euclidean plane and classifying all 3 regular plane tilings and all 5 Platonic
solids.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass

import sympy as sp

from geometor.kepes.catalog import assert_no_floats

__all__ = [
    "FriezeGroupSpec",
    "GroupVerification",
    "LoebValencyReport",
    "RegularTilingSpec",
    "WallpaperGroupSpec",
    "affine_matrix",
    "affine_reflection",
    "affine_rotation",
    "affine_translation",
    "frieze_groups",
    "loeb_valency_invariants",
    "prove_platonic_solids",
    "prove_regular_tilings",
    "verify_all_frieze_groups",
    "verify_all_wallpaper_groups",
    "verify_frieze_group",
    "verify_wallpaper_group",
    "wallpaper_groups",
]

_SQRT3: sp.Expr = sp.sqrt(3)
_HALF: sp.Expr = sp.Rational(1, 2)


def _exact(value: int | sp.Expr) -> sp.Expr:
    """Validate and convert an exact scalar."""
    assert_no_floats(value)
    return sp.sympify(value)


def affine_matrix(
    linear: sp.Matrix,
    translation: tuple[int | sp.Expr, int | sp.Expr] = (sp.Integer(0), sp.Integer(0)),
) -> sp.Matrix:
    r"""Build an exact :math:`3 \times 3` homogeneous 2D affine matrix.

    Args:
        linear: Exact :math:`2 \times 2` SymPy matrix.
        translation: Exact translation vector ``(tx, ty)``.

    Returns:
        Exact :math:`3 \times 3` SymPy matrix ``[[L, t], [0, 1]]``.

    Raises:
        ValueError: If ``linear`` is not :math:`2 \times 2`.
    """
    if linear.shape != (2, 2):
        msg = f"Expected 2x2 linear matrix, got {linear.shape}"
        raise ValueError(msg)
    for entry in linear:
        assert_no_floats(entry)
    tx, ty = _exact(translation[0]), _exact(translation[1])
    return sp.Matrix(
        [
            [sp.simplify(linear[0, 0]), sp.simplify(linear[0, 1]), sp.simplify(tx)],
            [sp.simplify(linear[1, 0]), sp.simplify(linear[1, 1]), sp.simplify(ty)],
            [sp.Integer(0), sp.Integer(0), sp.Integer(1)],
        ]
    )


def affine_translation(tx: int | sp.Expr, ty: int | sp.Expr) -> sp.Matrix:
    r"""Return the exact :math:`3 \times 3` translation matrix by ``(tx, ty)``."""
    return affine_matrix(sp.eye(2), (tx, ty))


def affine_rotation(
    order: int,
    translation: tuple[int | sp.Expr, int | sp.Expr] = (sp.Integer(0), sp.Integer(0)),
) -> sp.Matrix:
    r"""Return exact :math:`3 \times 3` crystallographic rotation of order ``n``.

    Args:
        order: Crystallographic rotation order in ``{1, 2, 3, 4, 6}``.
        translation: Optional exact translation component.

    Returns:
        Exact :math:`3 \times 3` affine rotation matrix over :math:`\mathbb{Q}`
        or :math:`\mathbb{Q}(\sqrt{3})`.

    Raises:
        ValueError: If ``order`` violates the crystallographic restriction theorem.
    """
    if order == 1:
        lin = sp.eye(2)
    elif order == 2:
        lin = sp.Matrix([[-1, 0], [0, -1]])
    elif order == 3:
        lin = sp.Matrix([[-_HALF, -_SQRT3 / 2], [_SQRT3 / 2, -_HALF]])
    elif order == 4:
        lin = sp.Matrix([[0, -1], [1, 0]])
    elif order == 6:
        lin = sp.Matrix([[_HALF, -_SQRT3 / 2], [_SQRT3 / 2, _HALF]])
    else:
        msg = f"Non-crystallographic rotation order {order}; allowed: 1, 2, 3, 4, 6"
        raise ValueError(msg)
    return affine_matrix(lin, translation)


def affine_reflection(
    axis: str,
    translation: tuple[int | sp.Expr, int | sp.Expr] = (sp.Integer(0), sp.Integer(0)),
) -> sp.Matrix:
    r"""Return exact :math:`3 \times 3` reflection (or glide reflection) matrix.

    Args:
        axis: Reflection mirror axis: ``"x"`` (:math:`y \mapsto -y`),
            ``"y"`` (:math:`x \mapsto -x`), ``"diag"`` (:math:`y = x`), or
            ``"antidiag"`` (:math:`y = -x`).
        translation: Optional exact translation vector (non-zero along axis gives a glide).

    Returns:
        Exact :math:`3 \times 3` reflection or glide-reflection matrix.

    Raises:
        ValueError: If ``axis`` is unrecognized.
    """
    if axis == "x":
        lin = sp.Matrix([[1, 0], [0, -1]])
    elif axis == "y":
        lin = sp.Matrix([[-1, 0], [0, 1]])
    elif axis == "diag":
        lin = sp.Matrix([[0, 1], [1, 0]])
    elif axis == "antidiag":
        lin = sp.Matrix([[0, -1], [-1, 0]])
    else:
        msg = f"Unsupported reflection axis: {axis!r}"
        raise ValueError(msg)
    return affine_matrix(lin, translation)


def _mod_one(expr: sp.Expr) -> sp.Expr:
    """Reduce an exact real expression modulo ``1`` into ``[0, 1)``."""
    simplified = sp.simplify(expr)
    if simplified.is_Rational:
        p, q = simplified.as_numer_denom()
        return sp.Rational(int(p) % int(q), int(q))
    floor_val = sp.floor(simplified)
    return sp.simplify(simplified - floor_val)


def _canonical_key(mat: sp.Matrix) -> tuple[sp.Expr, ...]:
    r"""Return an exact canonical hashable key for a :math:`3 \times 3` affine matrix."""
    return tuple(sp.expand(sp.simplify(mat[i, j])) for i in range(3) for j in range(3))


@dataclass(frozen=True, slots=True)
class FriezeGroupSpec:
    """Exact specification of one of the 7 Euclidean frieze symmetry groups."""

    code: str
    iuc: str
    conway_name: str
    point_group: str
    point_group_order: int
    translation_vector: tuple[sp.Expr, sp.Expr]
    generators: tuple[sp.Matrix, ...]


@dataclass(frozen=True, slots=True)
class WallpaperGroupSpec:
    """Exact specification of one of the 17 Euclidean wallpaper symmetry groups."""

    iuc: str
    lattice_type: str
    point_group: str
    point_group_order: int
    field_label: str
    basis: tuple[tuple[sp.Expr, sp.Expr], tuple[sp.Expr, sp.Expr]]
    generators: tuple[sp.Matrix, ...]


@dataclass(frozen=True, slots=True)
class GroupVerification:
    """Exact symbolic closure and lattice-invariance proof for a symmetry group."""

    symbol: str
    quotient_order: int
    expected_order: int
    isometries_valid: bool
    lattice_preserved: bool
    closed: bool
    proved: bool


def frieze_groups() -> tuple[FriezeGroupSpec, ...]:
    r"""Return exact :math:`3 \times 3` matrix specifications for all 7 frieze groups."""
    v1 = (sp.Integer(1), sp.Integer(0))
    ident = affine_rotation(1)
    r2 = affine_rotation(2)
    mx = affine_reflection("x")
    my = affine_reflection("y")
    gx = affine_reflection("x", (_HALF, sp.Integer(0)))

    return (
        FriezeGroupSpec("F1", "p1", "hop", "C1", 1, v1, (ident,)),
        FriezeGroupSpec("F2", "p11g", "step", "D1", 2, v1, (gx,)),
        FriezeGroupSpec("F3", "p1m1", "sidle", "D1", 2, v1, (my,)),
        FriezeGroupSpec("F4", "p11m", "jump", "D1", 2, v1, (mx,)),
        FriezeGroupSpec("F5", "p2", "spinning hop", "C2", 2, v1, (r2,)),
        FriezeGroupSpec("F6", "p2mg", "spinning sidle", "D2", 4, v1, (my, gx)),
        FriezeGroupSpec("F7", "p2mm", "spinning jump", "D2", 4, v1, (mx, my)),
    )


def wallpaper_groups() -> tuple[WallpaperGroupSpec, ...]:
    r"""Return exact :math:`3 \times 3` matrix specifications for all 17 wallpaper groups."""
    zero = sp.Integer(0)
    one = sp.Integer(1)

    oblique = ((one, zero), (_HALF, one))
    rect = ((one, zero), (zero, one))
    rhombic = ((_HALF, _HALF), (_HALF, -_HALF))
    square = ((one, zero), (zero, one))
    hexagonal = ((one, zero), (_HALF, _SQRT3 / 2))

    ident = affine_rotation(1)
    r2 = affine_rotation(2)
    r3 = affine_rotation(3)
    r4 = affine_rotation(4)
    r6 = affine_rotation(6)
    mx = affine_reflection("x")
    my = affine_reflection("y")

    gy_half = affine_reflection("y", (zero, _HALF))
    gx_half = affine_reflection("x", (_HALF, zero))
    gx_pgg = affine_reflection("x", (_HALF, _HALF))
    gy_pgg = affine_reflection("y", (_HALF, _HALF))

    return (
        WallpaperGroupSpec("p1", "oblique", "C1", 1, "Q", oblique, (ident,)),
        WallpaperGroupSpec("p2", "oblique", "C2", 2, "Q", oblique, (r2,)),
        WallpaperGroupSpec("pm", "rectangular", "D1", 2, "Q", rect, (my,)),
        WallpaperGroupSpec("pg", "rectangular", "D1", 2, "Q", rect, (gy_half,)),
        WallpaperGroupSpec("cm", "rhombic", "D1", 2, "Q", rhombic, (mx,)),
        WallpaperGroupSpec("pmm", "rectangular", "D2", 4, "Q", rect, (mx, my)),
        WallpaperGroupSpec("pmg", "rectangular", "D2", 4, "Q", rect, (my, gx_half)),
        WallpaperGroupSpec("pgg", "rectangular", "D2", 4, "Q", rect, (gx_pgg, gy_pgg)),
        WallpaperGroupSpec("cmm", "rhombic", "D2", 4, "Q", rhombic, (mx, my)),
        WallpaperGroupSpec("p4", "square", "C4", 4, "Q", square, (r4,)),
        WallpaperGroupSpec("p4m", "square", "D4", 8, "Q", square, (r4, mx)),
        WallpaperGroupSpec("p4g", "square", "D4", 8, "Q", square, (r4, gx_pgg)),
        WallpaperGroupSpec("p3", "hexagonal", "C3", 3, "Q(sqrt(3))", hexagonal, (r3,)),
        WallpaperGroupSpec("p3m1", "hexagonal", "D3", 6, "Q(sqrt(3))", hexagonal, (r3, my)),
        WallpaperGroupSpec("p31m", "hexagonal", "D3", 6, "Q(sqrt(3))", hexagonal, (r3, mx)),
        WallpaperGroupSpec("p6", "hexagonal", "C6", 6, "Q(sqrt(3))", hexagonal, (r6,)),
        WallpaperGroupSpec("p6m", "hexagonal", "D6", 12, "Q(sqrt(3))", hexagonal, (r6, mx)),
    )


def _reduce_frieze(mat: sp.Matrix) -> sp.Matrix:
    """Reduce a frieze matrix translation modulo ``(1, 0)`` in the ``x`` direction."""
    lin = mat[:2, :2]
    tx = _mod_one(mat[0, 2])
    ty = sp.simplify(mat[1, 2])
    return affine_matrix(lin, (tx, ty))


def _reduce_wallpaper(mat: sp.Matrix, basis_mat: sp.Matrix, basis_inv: sp.Matrix) -> sp.Matrix:
    """Reduce a wallpaper matrix translation modulo the primitive lattice ``basis_mat``."""
    lin = mat[:2, :2]
    t_vec = sp.Matrix([mat[0, 2], mat[1, 2]])
    frac = basis_inv * t_vec
    frac_mod = sp.Matrix([_mod_one(frac[0]), _mod_one(frac[1])])
    t_red = basis_mat * frac_mod
    return affine_matrix(lin, (sp.simplify(t_red[0]), sp.simplify(t_red[1])))


def verify_frieze_group(spec: FriezeGroupSpec) -> GroupVerification:
    r"""Prove exact closure, lattice invariance, and point-group order for a frieze group.

    Args:
        spec: Frieze group specification from :func:`frieze_groups`.

    Returns:
        :class:`GroupVerification` proving exact algebraic closure modulo :math:`\mathbb{Z}`.
    """
    gens = [_reduce_frieze(g) for g in spec.generators]
    gens.extend(_reduce_frieze(g.inv()) for g in list(gens))

    ident = affine_rotation(1)
    elements: dict[tuple[sp.Expr, ...], sp.Matrix] = {_canonical_key(ident): ident}
    queue: deque[sp.Matrix] = deque([ident])

    while queue and len(elements) <= 32:
        curr = queue.popleft()
        for g in gens:
            prod = _reduce_frieze(curr * g)
            key = _canonical_key(prod)
            if key not in elements:
                elements[key] = prod
                queue.append(prod)

    v1 = sp.Matrix([spec.translation_vector[0], spec.translation_vector[1]])
    iso_ok = True
    lat_ok = True
    for elem in elements.values():
        lin = elem[:2, :2]
        if (lin.T * lin - sp.eye(2)) != sp.zeros(2):
            iso_ok = False
        mapped = lin * v1
        if mapped != v1 and mapped != -v1:
            lat_ok = False
        if sp.simplify(elem[1, 2]) != 0:
            lat_ok = False

    closed = all(
        _canonical_key(_reduce_frieze(a * b)) in elements
        for a in elements.values()
        for b in elements.values()
    ) and all(_canonical_key(_reduce_frieze(a.inv())) in elements for a in elements.values())

    order_ok = len(elements) == spec.point_group_order
    return GroupVerification(
        symbol=f"{spec.code}/{spec.iuc}",
        quotient_order=len(elements),
        expected_order=spec.point_group_order,
        isometries_valid=iso_ok,
        lattice_preserved=lat_ok,
        closed=closed,
        proved=iso_ok and lat_ok and closed and order_ok,
    )


def verify_wallpaper_group(spec: WallpaperGroupSpec) -> GroupVerification:
    r"""Prove exact closure, lattice invariance, and quotient order for a wallpaper group.

    Args:
        spec: Wallpaper group specification from :func:`wallpaper_groups`.

    Returns:
        :class:`GroupVerification` proving exact closure of :math:`G / L` over
        :math:`\mathbb{Q}` or :math:`\mathbb{Q}(\sqrt{3})`.
    """
    v1, v2 = spec.basis
    basis_mat = sp.Matrix([[v1[0], v2[0]], [v1[1], v2[1]]])
    basis_inv = sp.simplify(basis_mat.inv())

    gens = [_reduce_wallpaper(g, basis_mat, basis_inv) for g in spec.generators]
    gens.extend(_reduce_wallpaper(g.inv(), basis_mat, basis_inv) for g in list(gens))

    ident = affine_rotation(1)
    elements: dict[tuple[sp.Expr, ...], sp.Matrix] = {_canonical_key(ident): ident}
    queue: deque[sp.Matrix] = deque([ident])

    while queue and len(elements) <= 64:
        curr = queue.popleft()
        for g in gens:
            prod = _reduce_wallpaper(curr * g, basis_mat, basis_inv)
            key = _canonical_key(prod)
            if key not in elements:
                elements[key] = prod
                queue.append(prod)

    iso_ok = True
    lat_ok = True
    for elem in elements.values():
        lin = elem[:2, :2]
        if sp.simplify(lin.T * lin - sp.eye(2)) != sp.zeros(2):
            iso_ok = False
        lat_action = sp.simplify(basis_inv * lin * basis_mat)
        if not all(entry.is_integer for entry in lat_action):
            lat_ok = False
        if abs(int(sp.simplify(lat_action.det()))) != 1:
            lat_ok = False

    closed = all(
        _canonical_key(_reduce_wallpaper(a * b, basis_mat, basis_inv)) in elements
        for a in elements.values()
        for b in elements.values()
    ) and all(
        _canonical_key(_reduce_wallpaper(a.inv(), basis_mat, basis_inv)) in elements
        for a in elements.values()
    )

    order_ok = len(elements) == spec.point_group_order
    return GroupVerification(
        symbol=spec.iuc,
        quotient_order=len(elements),
        expected_order=spec.point_group_order,
        isometries_valid=iso_ok,
        lattice_preserved=lat_ok,
        closed=closed,
        proved=iso_ok and lat_ok and closed and order_ok,
    )


def verify_all_frieze_groups() -> tuple[GroupVerification, ...]:
    """Verify all 7 Euclidean frieze groups symbolically."""
    return tuple(verify_frieze_group(spec) for spec in frieze_groups())


def verify_all_wallpaper_groups() -> tuple[GroupVerification, ...]:
    """Verify all 17 Euclidean wallpaper groups symbolically."""
    return tuple(verify_wallpaper_group(spec) for spec in wallpaper_groups())


@dataclass(frozen=True, slots=True)
class LoebValencyReport:
    """Exact Arthur L. Loeb topological valency and coordination invariants."""

    vertices: int
    edges: int
    faces: int
    euler_characteristic: int
    mean_valency: sp.Rational
    mean_face_degree: sp.Rational
    reciprocal_sum: sp.Rational
    expected_reciprocal_sum: sp.Rational
    four_valency_defect: int
    six_vertex_defect: int
    six_face_defect: int
    proved: bool


def loeb_valency_invariants(
    vertex_counts: dict[int, int],
    face_counts: dict[int, int],
    *,
    expected_chi: int = 2,
) -> LoebValencyReport:
    r"""Verify Arthur Loeb's exact Euler–Loeb valency identities for a cellular complex.

    Checks incidence consistency :math:`\sum_r r V_r = \sum_k k F_k = 2E`,
    the exact reciprocal identity :math:`\frac{1}{\bar{k}} + \frac{1}{\bar{v}} =
    \frac{1}{2} + \frac{\chi}{2E}`, and the 4- and 6-valency defect laws.

    Args:
        vertex_counts: Mapping ``{valency r: count V_r}``.
        face_counts: Mapping ``{face sides k: count F_k}``.
        expected_chi: Expected Euler characteristic (``2`` for sphere :math:`S^2`,
            ``0`` for torus / periodic planar tiling :math:`T^2`).

    Returns:
        Verified :class:`LoebValencyReport`.

    Raises:
        ValueError: If vertex/face edge-incidence sums disagree or are odd/zero.
    """
    v_total = sum(vertex_counts.values())
    f_total = sum(face_counts.values())
    two_e_v = sum(r * cnt for r, cnt in vertex_counts.items())
    two_e_f = sum(k * cnt for k, cnt in face_counts.items())
    if two_e_v != two_e_f or two_e_v <= 0 or two_e_v % 2 != 0:
        msg = (
            f"Inconsistent incidence counts: sum(r*V_r)={two_e_v}, "
            f"sum(k*F_k)={two_e_f}"
        )
        raise ValueError(msg)

    e_total = two_e_v // 2
    chi = v_total - e_total + f_total
    v_bar = sp.Rational(two_e_v, v_total)
    k_bar = sp.Rational(two_e_f, f_total)
    recip_sum = sp.Rational(1, 1) / k_bar + sp.Rational(1, 1) / v_bar
    expected_recip = sp.Rational(1, 2) + sp.Rational(chi, 2 * e_total)

    defect_4 = sum((4 - r) * cnt for r, cnt in vertex_counts.items()) + sum(
        (4 - k) * cnt for k, cnt in face_counts.items()
    )
    defect_6v = sum((6 - r) * cnt for r, cnt in vertex_counts.items()) + 2 * sum(
        (3 - k) * cnt for k, cnt in face_counts.items()
    )
    defect_6f = 2 * sum((3 - r) * cnt for r, cnt in vertex_counts.items()) + sum(
        (6 - k) * cnt for k, cnt in face_counts.items()
    )

    proved = (
        chi == expected_chi
        and sp.simplify(recip_sum - expected_recip) == 0
        and defect_4 == 4 * chi
        and defect_6v == 6 * chi
        and defect_6f == 6 * chi
    )
    return LoebValencyReport(
        vertices=v_total,
        edges=e_total,
        faces=f_total,
        euler_characteristic=chi,
        mean_valency=v_bar,
        mean_face_degree=k_bar,
        reciprocal_sum=recip_sum,
        expected_reciprocal_sum=expected_recip,
        four_valency_defect=defect_4,
        six_vertex_defect=defect_6v,
        six_face_defect=defect_6f,
        proved=proved,
    )


@dataclass(frozen=True, slots=True)
class RegularTilingSpec:
    """Exact Schläfli classification record ``{k, v}`` for a regular tiling or solid."""

    name: str
    face_degree: int
    vertex_valency: int
    reciprocal_sum: sp.Rational
    vertices: int | None = None
    edges: int | None = None
    faces: int | None = None


def prove_regular_tilings() -> tuple[RegularTilingSpec, ...]:
    r"""Prove via Loeb's equation that only ``(3,6), (4,4), (6,3)`` tile the plane.

    Solves :math:`\frac{1}{k} + \frac{1}{v} = \frac{1}{2}` equivalently as
    :math:`(k - 2)(v - 2) = 4` over all integers :math:`k, v \ge 3`.

    Returns:
        Exact 3-tuple of :class:`RegularTilingSpec` for triangular, square, and
        hexagonal Euclidean tilings.
    """
    names = {
        (3, 6): "Regular Triangular Tiling",
        (4, 4): "Regular Square Tiling",
        (6, 3): "Regular Hexagonal Tiling",
    }
    solutions: list[RegularTilingSpec] = []
    # (k - 2) must divide 4 positively => k - 2 in {1, 2, 4} => k in {3, 4, 6}
    for d in (1, 2, 4):
        k = d + 2
        v = (4 // d) + 2
        recip = sp.Rational(1, k) + sp.Rational(1, v)
        if recip != sp.Rational(1, 2):
            msg = f"Unexpected reciprocal sum for ({k}, {v}): {recip}"
            raise AssertionError(msg)
        solutions.append(
            RegularTilingSpec(
                name=names[(k, v)],
                face_degree=k,
                vertex_valency=v,
                reciprocal_sum=recip,
            )
        )
    return tuple(solutions)


def prove_platonic_solids() -> tuple[RegularTilingSpec, ...]:
    r"""Prove via Loeb's spherical equation that exactly 5 Platonic solids exist.

    Solves :math:`\frac{1}{k} + \frac{1}{v} > \frac{1}{2}` equivalently as
    :math:`(k - 2)(v - 2) \in \{1, 2, 3\}` over integers :math:`k, v \ge 3`,
    recovering exact :math:`(V, E, F)` from :math:`1/k + 1/v = 1/2 + 1/E`.

    Returns:
        Exact 5-tuple of :class:`RegularTilingSpec` for the five Platonic solids.
    """
    names = {
        (3, 3): "Tetrahedron",
        (4, 3): "Cube",
        (3, 4): "Octahedron",
        (5, 3): "Dodecahedron",
        (3, 5): "Icosahedron",
    }
    solids: list[RegularTilingSpec] = []
    for k in range(3, 6):
        for v in range(3, 6):
            if (k - 2) * (v - 2) < 4:
                recip = sp.Rational(1, k) + sp.Rational(1, v)
                inv_e = recip - sp.Rational(1, 2)
                e_exact = sp.Rational(1, 1) / inv_e
                if not e_exact.is_integer:
                    msg = f"Expected integer edge count for ({k}, {v}), got {e_exact}"
                    raise AssertionError(msg)
                edges = int(e_exact)
                vertices = (2 * edges) // v
                faces = (2 * edges) // k
                report = loeb_valency_invariants({v: vertices}, {k: faces}, expected_chi=2)
                if not report.proved:
                    msg = f"Loeb verification failed for ({k}, {v})"
                    raise AssertionError(msg)
                solids.append(
                    RegularTilingSpec(
                        name=names[(k, v)],
                        face_degree=k,
                        vertex_valency=v,
                        reciprocal_sum=recip,
                        vertices=vertices,
                        edges=edges,
                        faces=faces,
                    )
                )
    return tuple(solids)
