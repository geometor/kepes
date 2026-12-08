r"""Exact deterministic symbolic cellular growth models (Stanislaw Ulam, 1966).

Implements Stanislaw Ulam's recursive cellular growth automata discussed in
György Kepes, ed., *Module, Proportion, Symmetry, Rhythm* (1966) on both:

- The **square lattice** :math:`\mathbb{Z}^2` under the 4-neighbor von Neumann
  single-parent exclusion rule (Ulam–Warburton automaton), proving exact
  frontier counts :math:`|F_t| = 4 \cdot 3^{\operatorname{popcount}(t) - 1}`
  for all :math:`t \ge 1`, exact checkerboard parity :math:`x + y \equiv t \pmod 2`,
  and exact :math:`D_{4h}` (order 8) symmetry invariance at every generation.
- The **hexagonal / triangular lattice** :math:`\mathbb{Z}[\omega]` (axial
  coordinates embedded exactly over :math:`\mathbb{Q}(\sqrt{3})`) under the
  6-neighbor single-parent exclusion rule, proving exact 6-fold frontier
  divisibility and exact :math:`D_{6h}` (order 12) symmetry invariance at every
  generation.
"""

from __future__ import annotations

from dataclasses import dataclass

import sympy as sp

__all__ = [
    "GrowthGeneration",
    "UlamGrowthHistory",
    "axial_to_cartesian_exact",
    "d4_symmetry_orbit",
    "d6_axial_symmetry_orbit",
    "simulate_ulam_hexagonal",
    "simulate_ulam_square",
    "ulam_square_expected_frontier",
]

_SQUARE_NEIGHBORS: tuple[tuple[int, int], ...] = (
    (1, 0),
    (-1, 0),
    (0, 1),
    (0, -1),
)

_HEX_NEIGHBORS: tuple[tuple[int, int], ...] = (
    (1, 0),
    (0, 1),
    (-1, 1),
    (-1, 0),
    (0, -1),
    (1, -1),
)

_SQRT3: sp.Expr = sp.sqrt(3)


def d4_symmetry_orbit(cell: tuple[int, int]) -> frozenset[tuple[int, int]]:
    r"""Return the exact :math:`D_4` (order 8) symmetry orbit of ``(x, y)`` on :math:`\mathbb{Z}^2`.

    Args:
        cell: Integer lattice coordinate ``(x, y)``.

    Returns:
        Frozenset of all images under the 8 plane isometries of the square.
    """
    x, y = cell
    return frozenset(
        (
            (x, y),
            (-y, x),
            (-x, -y),
            (y, -x),
            (x, -y),
            (-x, y),
            (y, x),
            (-y, -x),
        )
    )


def d6_axial_symmetry_orbit(cell: tuple[int, int]) -> frozenset[tuple[int, int]]:
    r"""Return exact :math:`D_6` (order 12) orbit of ``(q, r)`` on :math:`\mathbb{Z}[\omega]`.

    Uses the exact integer lattice representations of :math:`R_6(q, r) = (-r, q + r)`
    and :math:`M_x(q, r) = (q + r, -r)` in primitive hexagonal basis
    :math:`\mathbf{e}_1 = (1, 0),\; \mathbf{e}_2 = (1/2, \sqrt{3}/2)`.

    Args:
        cell: Integer axial coordinate ``(q, r)``.

    Returns:
        Frozenset of all images under the 12 plane isometries of the regular hexagon.
    """
    q, r = cell
    rotations = (
        (q, r),
        (-r, q + r),
        (-q - r, q),
        (-q, -r),
        (r, -q - r),
        (q + r, -q),
    )
    reflections = tuple((rq + rr, -rr) for rq, rr in rotations)
    return frozenset(rotations + reflections)


def axial_to_cartesian_exact(q: int, r: int) -> tuple[sp.Expr, sp.Expr]:
    r"""Map exact axial hexagonal coordinates ``(q, r)`` into :math:`\mathbb{Q}(\sqrt{3})^2`.

    Args:
        q: First axial integer coordinate along :math:`\mathbf{e}_1 = (1, 0)`.
        r: Second axial integer coordinate along :math:`\mathbf{e}_2 = (1/2, \sqrt{3}/2)`.

    Returns:
        Exact symbolic Cartesian coordinates ``(q + r/2, r*sqrt(3)/2)``.
    """
    return (
        sp.Rational(2 * q + r, 2),
        sp.Rational(r, 2) * _SQRT3,
    )


def ulam_square_expected_frontier(generation: int) -> int:
    r"""Return the exact theoretical Ulam–Warburton frontier count at step ``generation``.

    For :math:`t = 0`, returns ``1``; for :math:`t \ge 1`, returns
    :math:`4 \cdot 3^{\operatorname{popcount}(t) - 1}`.

    Args:
        generation: Non-negative generation step ``t``.

    Returns:
        Exact integer number of newly activated cells at step ``t``.

    Raises:
        ValueError: If ``generation < 0``.
    """
    if generation < 0:
        msg = f"Generation must be non-negative, got {generation}"
        raise ValueError(msg)
    if generation == 0:
        return 1
    return 4 * (3 ** (generation.bit_count() - 1))


@dataclass(frozen=True, slots=True)
class GrowthGeneration:
    """Exact state and verified invariants of a single Ulam growth generation."""

    step: int
    frontier: frozenset[tuple[int, int]]
    occupied: frozenset[tuple[int, int]]
    frontier_count: int
    cumulative_count: int
    parity_invariant_ok: bool
    symmetry_preserved: bool


@dataclass(frozen=True, slots=True)
class UlamGrowthHistory:
    """Complete deterministic Ulam cellular growth trajectory through step ``T``."""

    lattice: str
    symmetry_group: str
    generations: tuple[GrowthGeneration, ...]
    all_invariants_verified: bool


def _is_d4_invariant(cells: frozenset[tuple[int, int]]) -> bool:
    r"""Check whether a cell set on :math:`\mathbb{Z}^2` is closed under :math:`D_4`."""
    return all(d4_symmetry_orbit(c).issubset(cells) for c in cells)


def _is_d6_invariant(cells: frozenset[tuple[int, int]]) -> bool:
    r"""Check whether an axial set on :math:`\mathbb{Z}[\omega]` is closed under :math:`D_6`."""
    return all(d6_axial_symmetry_orbit(c).issubset(cells) for c in cells)


def simulate_ulam_square(steps: int = 8) -> UlamGrowthHistory:
    r"""Simulate Ulam's 1966 4-neighbor single-parent cellular growth on :math:`\mathbb{Z}^2`.

    Starts from the single seed cell :math:`S_0 = \{(0, 0)\}` and at each step
    :math:`t \to t + 1` activates every vacant lattice site having **exactly one**
    occupied von Neumann neighbor in :math:`S_t`.

    Args:
        steps: Final generation index :math:`T \ge 0`.

    Returns:
        :class:`UlamGrowthHistory` with verified :math:`D_{4h}` symmetry,
        checkerboard parity :math:`(x + y) \equiv t \pmod 2`, and exact
        popcount count :math:`|F_t| = 4 \cdot 3^{\operatorname{popcount}(t)-1}`.

    Raises:
        ValueError: If ``steps < 0``.
    """
    if steps < 0:
        msg = f"steps must be non-negative, got {steps}"
        raise ValueError(msg)

    occupied: set[tuple[int, int]] = {(0, 0)}
    frontier: frozenset[tuple[int, int]] = frozenset({(0, 0)})
    history: list[GrowthGeneration] = [
        GrowthGeneration(
            step=0,
            frontier=frontier,
            occupied=frozenset(occupied),
            frontier_count=1,
            cumulative_count=1,
            parity_invariant_ok=True,
            symmetry_preserved=True,
        )
    ]

    all_ok = True
    for t in range(1, steps + 1):
        candidates: set[tuple[int, int]] = set()
        for x, y in frontier:
            for dx, dy in _SQUARE_NEIGHBORS:
                nb = (x + dx, y + dy)
                if nb not in occupied:
                    candidates.add(nb)

        next_frontier_set: set[tuple[int, int]] = set()
        for cx, cy in candidates:
            occ_neighbors = sum(
                1 for dx, dy in _SQUARE_NEIGHBORS if (cx + dx, cy + dy) in occupied
            )
            if occ_neighbors == 1:
                next_frontier_set.add((cx, cy))

        occupied.update(next_frontier_set)
        frontier = frozenset(next_frontier_set)
        occ_frozen = frozenset(occupied)

        parity_ok = all((x + y) % 2 == (t % 2) for x, y in frontier)
        count_ok = len(frontier) == ulam_square_expected_frontier(t)
        sym_ok = _is_d4_invariant(frontier) and _is_d4_invariant(occ_frozen)
        all_ok = all_ok and parity_ok and count_ok and sym_ok

        history.append(
            GrowthGeneration(
                step=t,
                frontier=frontier,
                occupied=occ_frozen,
                frontier_count=len(frontier),
                cumulative_count=len(occ_frozen),
                parity_invariant_ok=parity_ok and count_ok,
                symmetry_preserved=sym_ok,
            )
        )

    return UlamGrowthHistory(
        lattice="square",
        symmetry_group="D4h",
        generations=tuple(history),
        all_invariants_verified=all_ok,
    )


def simulate_ulam_hexagonal(steps: int = 8) -> UlamGrowthHistory:
    r"""Simulate Ulam's 1966 6-neighbor single-parent cellular growth on :math:`\mathbb{Z}[\omega]`.

    Starts from :math:`S_0 = \{(0, 0)\}` in axial hexagonal coordinates and at
    each step activates every vacant site having **exactly one** occupied neighbor
    among its 6 nearest neighbors.

    Args:
        steps: Final generation index :math:`T \ge 0`.

    Returns:
        :class:`UlamGrowthHistory` verifying exact :math:`D_{6h}` (order 12)
        symmetry preservation and exact 6-fold frontier divisibility
        (:math:`6 \mid |F_t|` for :math:`t \ge 1`).

    Raises:
        ValueError: If ``steps < 0``.
    """
    if steps < 0:
        msg = f"steps must be non-negative, got {steps}"
        raise ValueError(msg)

    occupied: set[tuple[int, int]] = {(0, 0)}
    frontier: frozenset[tuple[int, int]] = frozenset({(0, 0)})
    history: list[GrowthGeneration] = [
        GrowthGeneration(
            step=0,
            frontier=frontier,
            occupied=frozenset(occupied),
            frontier_count=1,
            cumulative_count=1,
            parity_invariant_ok=True,
            symmetry_preserved=True,
        )
    ]

    all_ok = True
    for t in range(1, steps + 1):
        candidates: set[tuple[int, int]] = set()
        for q, r in frontier:
            for dq, dr in _HEX_NEIGHBORS:
                nb = (q + dq, r + dr)
                if nb not in occupied:
                    candidates.add(nb)

        next_frontier_set: set[tuple[int, int]] = set()
        for cq, cr in candidates:
            occ_neighbors = sum(
                1 for dq, dr in _HEX_NEIGHBORS if (cq + dq, cr + dr) in occupied
            )
            if occ_neighbors == 1:
                next_frontier_set.add((cq, cr))

        occupied.update(next_frontier_set)
        frontier = frozenset(next_frontier_set)
        occ_frozen = frozenset(occupied)

        # Every active hexagonal shell t >= 1 partitions into 6-fold / 12-fold orbits.
        div6_ok = (len(frontier) % 6 == 0) and (len(occ_frozen) % 6 == 1)
        sym_ok = _is_d6_invariant(frontier) and _is_d6_invariant(occ_frozen)
        all_ok = all_ok and div6_ok and sym_ok

        history.append(
            GrowthGeneration(
                step=t,
                frontier=frontier,
                occupied=occ_frozen,
                frontier_count=len(frontier),
                cumulative_count=len(occ_frozen),
                parity_invariant_ok=div6_ok,
                symmetry_preserved=sym_ok,
            )
        )

    return UlamGrowthHistory(
        lattice="hexagonal",
        symmetry_group="D6h",
        generations=tuple(history),
        all_invariants_verified=all_ok,
    )
