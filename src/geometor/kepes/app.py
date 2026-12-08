"""Command-line interface for ``geometor.kepes``."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from .equilibrium import (
    canonical_equilibrium_composition,
    hambidge_root_rectangle,
    lendvai_golden_axis,
    lohse_modular_progression,
    verify_huygens_steiner_tension,
)
from .figures import generate_all_figures
from .growth import simulate_ulam_hexagonal, simulate_ulam_square
from .interference import (
    CANONICAL_PYTHAGOREAN_TRIPLES,
    chladni_mode,
    rational_moire_analysis,
)
from .symmetry import (
    prove_platonic_solids,
    prove_regular_tilings,
    verify_all_frieze_groups,
    verify_all_wallpaper_groups,
)

__all__ = [
    "build_parser",
    "main",
    "run",
]


def build_parser() -> argparse.ArgumentParser:
    """Construct the command-line argument parser.

    Returns:
        Configured :class:`argparse.ArgumentParser` instance.
    """
    parser = argparse.ArgumentParser(
        prog="kepes",
        description=(
            "Exact symbolic modular proportion grids, dynamic visual equilibrium, "
            "7 frieze and 17 wallpaper symmetry groups, Ulam cellular growth "
            "DAGs, rational moire and Chladni interference fields, and Vision + "
            "Value concordance honoring Gy\u00f6rgy Kepes (1906-2001)"
        ),
    )
    parser.add_argument(
        "--figures",
        action="store_true",
        help="Regenerate all four calibrated .euclid-graphic SVGs and the medallion.",
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="Run exact symbolic verification across all geometor.kepes engines.",
    )
    return parser


def _verify_all() -> bool:
    """Run every exact symbolic proof across equilibrium, symmetry, growth, and interference."""
    comp = canonical_equilibrium_composition()
    _, _, hs_ok = verify_huygens_steiner_tension(comp.initial_masses, comp.target_center)
    lohse_ok = lohse_modular_progression("geometric", 4, 1, 2).balanced
    lendvai = lendvai_golden_axis(1, 10)
    hambidge_ok = all(
        hambidge_root_rectangle(k).reciprocal_verified for k in (1, 2, 3, 4, 5, "phi")
    )

    frieze_ok = all(v.proved for v in verify_all_frieze_groups())
    wall_ok = all(v.proved for v in verify_all_wallpaper_groups())
    loeb_ok = len(prove_regular_tilings()) == 3 and len(prove_platonic_solids()) == 5

    ulam_sq_ok = simulate_ulam_square(8).all_invariants_verified
    ulam_hx_ok = simulate_ulam_hexagonal(6).all_invariants_verified

    moire_ok = all(
        rational_moire_analysis(a, b, c).proved for a, b, c in CANONICAL_PYTHAGOREAN_TRIPLES
    )
    chladni_ok = chladni_mode(3, 5, sign=-1).proved and chladni_mode(3, 5, sign=1).proved

    return all(
        (
            comp.solution.proved,
            hs_ok,
            lohse_ok,
            lendvai.cassini_verified,
            lendvai.geometric_mean_verified,
            hambidge_ok,
            frieze_ok,
            wall_ok,
            loeb_ok,
            ulam_sq_ok,
            ulam_hx_ok,
            moire_ok,
            chladni_ok,
        )
    )


def run(argv: Sequence[str] | None = None) -> int:
    """Execute the command-line workflow.

    Args:
        argv: Optional sequence of CLI arguments (defaults to empty list when ``None``).

    Returns:
        Exit code (``0`` on success, ``1`` if symbolic verification fails).
    """
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else [])

    if args.figures:
        written = generate_all_figures()
        for path in written:
            print(f"Wrote {path}")

    if args.verify:
        if not _verify_all():
            return 1
        print("All geometor.kepes exact symbolic invariants verified.")

    return 0


def main() -> None:
    """Console-script entry point."""
    raise SystemExit(run())
