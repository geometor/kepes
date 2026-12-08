r"""Exact symbolic Pythagorean rational-angle moiré and Chladni nodal fields.

Implements two exact interference engines uniting György Kepes's *The New
Landscape in Art and Science* (1956) and *Module, Proportion, Symmetry, Rhythm*
(1966) with Rational Trigonometry (``geometor/wildberger``) and Hans Kayser's
Lambdoma (``geometor/kayser``):

1. **Pythagorean-Triple Rational-Angle Moiré Beat Loci**:
   For any primitive Pythagorean triple :math:`(a, b, c)` with
   :math:`a^2 + b^2 = c^2`, constructs the exact rational rotation matrix
   :math:`R = \frac{1}{c}\begin{pmatrix} a & -b \\ b & a \end{pmatrix}
   \in SO(2, \mathbb{Q})`, derives the exact coincidence site lattice (CSL)
   of index :math:`\Sigma = c`, and proves the exact rational moiré beat
   quadrance :math:`Q_{\text{beat}} = \frac{c}{2(c - a)} \in \mathbb{Q}^+`
   with zero floating-point trigonometry.
2. **Chladni Integer-Mode :math:`(m, n)` Nodal Fields**:
   Constructs exact symbolic standing-wave eigenfunctions
   :math:`u_{m,n}^{\pm}(x, y) = \cos(m\pi x)\cos(n\pi y) \pm
   \cos(n\pi x)\cos(m\pi y)` on :math:`[0, 1]^2`, proves the exact
   Laplacian eigenvalue :math:`-\pi^2(m^2 + n^2)` and Neumann boundary
   conditions, verifies exact nodal diagonals and universal rational nodal
   crossings, and links :math:`m / n \in \mathbb{Q}^+` directly to Hans
   Kayser's Lambdoma :math:`L(m, n)`.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import sympy as sp

from geometor.kepes.catalog import assert_no_floats

__all__ = [
    "CANONICAL_PYTHAGOREAN_TRIPLES",
    "ChladniDegeneracy",
    "ChladniModeSpec",
    "RationalMoireSpec",
    "chladni_mode",
    "find_chladni_degeneracies",
    "pythagorean_rotation_matrix",
    "rational_moire_analysis",
]

CANONICAL_PYTHAGOREAN_TRIPLES: tuple[tuple[int, int, int], ...] = (
    (3, 4, 5),
    (4, 3, 5),
    (5, 12, 13),
    (12, 5, 13),
    (8, 15, 17),
    (15, 8, 17),
    (7, 24, 25),
    (24, 7, 25),
)


def _validate_primitive_triple(a: int, b: int, c: int) -> None:
    """Validate that ``(a, b, c)`` is a positive primitive Pythagorean triple."""
    for val in (a, b, c):
        assert_no_floats(val)
        if not isinstance(val, int) or val <= 0:
            msg = f"Pythagorean triple entries must be positive ints, got {(a, b, c)!r}"
            raise ValueError(msg)
    if a * a + b * b != c * c:
        msg = f"Not a Pythagorean triple: {a}^2 + {b}^2 != {c}^2"
        raise ValueError(msg)
    if math.gcd(math.gcd(a, b), c) != 1:
        msg = f"Triple {(a, b, c)} is not primitive (gcd != 1)"
        raise ValueError(msg)


def pythagorean_rotation_matrix(a: int, b: int, c: int) -> sp.Matrix:
    r"""Construct exact :math:`SO(2, \mathbb{Q})` rotation from triple ``(a, b, c)``.

    .. math::

       R = \frac{1}{c} \begin{pmatrix} a & -b \\ b & a \end{pmatrix}

    Args:
        a: Adjacent integer leg (:math:`\cos\theta = a / c`).
        b: Opposite integer leg (:math:`\sin\theta = b / c`).
        c: Integer hypotenuse (:math:`a^2 + b^2 = c^2`).

    Returns:
        Exact :math:`2 \times 2` rational SymPy rotation matrix.
    """
    _validate_primitive_triple(a, b, c)
    return sp.Matrix(
        [
            [sp.Rational(a, c), sp.Rational(-b, c)],
            [sp.Rational(b, c), sp.Rational(a, c)],
        ]
    )


@dataclass(frozen=True, slots=True)
class RationalMoireSpec:
    """Exact Pythagorean rational-angle moiré and coincidence superlattice record."""

    triple: tuple[int, int, int]
    rotation_matrix: sp.Matrix
    spread: sp.Rational
    beat_wavevector: tuple[sp.Rational, sp.Rational]
    beat_quadrance: sp.Rational
    beat_basis: tuple[tuple[sp.Rational, sp.Rational], tuple[sp.Rational, sp.Rational]]
    csl_index: int
    csl_basis: tuple[tuple[int, int], tuple[int, int]]
    proved: bool


def rational_moire_analysis(a: int, b: int, c: int) -> RationalMoireSpec:
    r"""Prove exact moiré beat quadrance and CSL superlattice for triple ``(a, b, c)``.

    Args:
        a: Integer cosine numerator (:math:`\cos\theta = a / c`).
        b: Integer sine numerator (:math:`\sin\theta = b / c`).
        c: Primitive integer hypotenuse (:math:`a^2 + b^2 = c^2`).

    Returns:
        Verified :class:`RationalMoireSpec` over :math:`\mathbb{Q}`.
    """
    rot = pythagorean_rotation_matrix(a, b, c)
    spread = sp.Rational(b * b, c * c)

    dk = (sp.Rational(a - c, c), sp.Rational(b, c))
    dk_quad = sp.simplify(dk[0] ** 2 + dk[1] ** 2)
    q_beat_formula = sp.Rational(c, 2 * (c - a))
    q_beat_from_dk = sp.simplify(sp.Integer(1) / dk_quad)

    # Real-space moire superlattice basis = columns of (R - I)^(-1)
    beat_mat = sp.simplify((rot - sp.eye(2)).inv())
    b1 = (sp.Rational(beat_mat[0, 0]), sp.Rational(beat_mat[1, 0]))
    b2 = (sp.Rational(beat_mat[0, 1]), sp.Rational(beat_mat[1, 1]))

    # Primitive coincidence site lattice basis: Z^2 intersect R(Z^2)
    # Using Euclid's exact factorization: c +/- odd_leg = 2*p^2, 2*q^2
    if a % 2 == 1:
        p = math.isqrt((c + a) // 2)
        q = math.isqrt((c - a) // 2)
        w1 = (p, q)
    else:
        p = math.isqrt((c + b) // 2)
        q = math.isqrt((c - b) // 2)
        w1 = (q, p)
    w2 = (-w1[1], w1[0])

    # Symbolic proofs
    ortho_ok = (rot.T * rot == sp.eye(2)) and (rot.det() == 1)
    beat_ok = (
        sp.simplify(q_beat_formula - q_beat_from_dk) == 0
        and sp.simplify(b1[0] ** 2 + b1[1] ** 2 - q_beat_formula) == 0
        and sp.simplify(b2[0] ** 2 + b2[1] ** 2 - q_beat_formula) == 0
        and sp.simplify(b1[0] * b2[0] + b1[1] * b2[1]) == 0
    )

    rot_inv = rot.T
    pre1 = rot_inv * sp.Matrix(w1)
    pre2 = rot_inv * sp.Matrix(w2)
    csl_ok = (
        all(entry.is_integer for entry in pre1)
        and all(entry.is_integer for entry in pre2)
        and (w1[0] ** 2 + w1[1] ** 2 == c)
        and (w2[0] ** 2 + w2[1] ** 2 == c)
        and (w1[0] * w2[1] - w1[1] * w2[0] == c)
    )

    return RationalMoireSpec(
        triple=(a, b, c),
        rotation_matrix=rot,
        spread=spread,
        beat_wavevector=dk,
        beat_quadrance=q_beat_formula,
        beat_basis=(b1, b2),
        csl_index=c,
        csl_basis=(w1, w2),
        proved=ortho_ok and beat_ok and csl_ok,
    )


@dataclass(frozen=True, slots=True)
class ChladniModeSpec:
    """Exact symbolic Chladni standing-wave eigenmode on the unit square :math:`[0, 1]^2`."""

    m: int
    n: int
    sign: int
    expression: sp.Expr
    eigenvalue: sp.Expr
    spectral_index: int
    lambdoma_ratio: sp.Rational
    laplacian_verified: bool
    neumann_verified: bool
    diagonal_nodal: bool
    antidiagonal_nodal: bool
    universal_nodal_points: tuple[tuple[sp.Rational, sp.Rational], ...]
    proved: bool


def chladni_mode(m: int, n: int, *, sign: int = -1) -> ChladniModeSpec:
    r"""Construct and prove exact Chladni eigenmode :math:`u_{m,n}^{\pm}(x, y)`.

    .. math::

       u_{m,n}^{\pm}(x, y) = \cos(m\pi x)\cos(n\pi y) \pm \cos(n\pi x)\cos(m\pi y)

    Args:
        m: First positive integer mode number.
        n: Second positive integer mode number.
        sign: ``+1`` for symmetric mode or ``-1`` for anti-symmetric mode.

    Returns:
        Verified :class:`ChladniModeSpec`.

    Raises:
        ValueError: If ``m < 1``, ``n < 1``, ``sign not in (-1, 1)``, or ``m == n``
            with ``sign == -1`` (identically zero mode).
    """
    assert_no_floats(m)
    assert_no_floats(n)
    if not isinstance(m, int) or not isinstance(n, int) or m < 1 or n < 1:
        msg = f"Chladni mode indices must be positive integers, got ({m!r}, {n!r})"
        raise ValueError(msg)
    if sign not in (-1, 1):
        msg = f"sign must be +1 or -1, got {sign!r}"
        raise ValueError(msg)
    if m == n and sign == -1:
        msg = f"Anti-symmetric Chladni mode ({m}, {n}, sign=-1) is identically zero"
        raise ValueError(msg)

    x, y = sp.symbols("x y", real=True)
    expr = sp.cos(m * sp.pi * x) * sp.cos(n * sp.pi * y) + sp.Integer(sign) * sp.cos(
        n * sp.pi * x
    ) * sp.cos(m * sp.pi * y)
    spectral_idx = m * m + n * n
    eigenvalue = -sp.pi**2 * sp.Integer(spectral_idx)

    laplacian = sp.diff(expr, x, 2) + sp.diff(expr, y, 2)
    lap_ok = sp.simplify(laplacian - eigenvalue * expr) == 0

    du_dx = sp.diff(expr, x)
    du_dy = sp.diff(expr, y)
    neumann_ok = (
        sp.simplify(du_dx.subs(x, 0)) == 0
        and sp.simplify(du_dx.subs(x, 1)) == 0
        and sp.simplify(du_dy.subs(y, 0)) == 0
        and sp.simplify(du_dy.subs(y, 1)) == 0
    )

    diag_nodal = sp.simplify(expr.subs(y, x)) == 0
    antidiag_nodal = sp.simplify(expr.subs(y, 1 - x)) == 0

    # Exact rational nodal grid points where both cosine products vanish simultaneously:
    # ( (2j+1)/(2m), (2k+1)/(2m) ) and ( (2j+1)/(2n), (2k+1)/(2n) )
    pts_set: set[tuple[sp.Rational, sp.Rational]] = set()
    for order in (m, n):
        for j in range(order):
            for k in range(order):
                pts_set.add((sp.Rational(2 * j + 1, 2 * order), sp.Rational(2 * k + 1, 2 * order)))
    universal_pts = tuple(sorted(pts_set))
    pts_ok = all(sp.simplify(expr.subs({x: px, y: py})) == 0 for px, py in universal_pts)

    return ChladniModeSpec(
        m=m,
        n=n,
        sign=sign,
        expression=expr,
        eigenvalue=eigenvalue,
        spectral_index=spectral_idx,
        lambdoma_ratio=sp.Rational(m, n),
        laplacian_verified=lap_ok,
        neumann_verified=neumann_ok,
        diagonal_nodal=diag_nodal,
        antidiagonal_nodal=antidiag_nodal,
        universal_nodal_points=universal_pts,
        proved=lap_ok and neumann_ok and pts_ok,
    )


@dataclass(frozen=True, slots=True)
class ChladniDegeneracy:
    """Accidental eigenvalue degeneracy where distinct pairs share :math:`m^2 + n^2`."""

    spectral_index: int
    mode_pairs: tuple[tuple[int, int], ...]


def find_chladni_degeneracies(max_index: int = 10) -> tuple[ChladniDegeneracy, ...]:
    r"""Find accidental Chladni degeneracies with :math:`1 \le m \le n \le \text{max\_index}`.

    Args:
        max_index: Maximum integer mode index to scan.

    Returns:
        Sorted tuple of :class:`ChladniDegeneracy` records (e.g., :math:`50 = 1^2+7^2 = 5^2+5^2`,
        :math:`65 = 1^2+8^2 = 4^2+7^2`).
    """
    buckets: dict[int, list[tuple[int, int]]] = {}
    for m in range(1, max_index + 1):
        for n in range(m, max_index + 1):
            buckets.setdefault(m * m + n * n, []).append((m, n))
    return tuple(
        ChladniDegeneracy(spectral_index=k, mode_pairs=tuple(pairs))
        for k, pairs in sorted(buckets.items())
        if len(pairs) > 1
    )
