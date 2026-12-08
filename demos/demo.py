"""Executable exact symbolic demonstration for ``geometor.kepes``."""

from __future__ import annotations

from geometor.kepes import (
    PHI,
    __version__,
    canonical_equilibrium_composition,
    chladni_mode,
    hambidge_root_rectangle,
    lendvai_golden_axis,
    lohse_modular_progression,
    prove_platonic_solids,
    prove_regular_tilings,
    rational_moire_analysis,
    simulate_ulam_hexagonal,
    simulate_ulam_square,
    verify_all_frieze_groups,
    verify_all_wallpaper_groups,
    verify_huygens_steiner_tension,
)


def main() -> int:
    """Run exact symbolic verification highlights across ``geometor.kepes``.

    Returns:
        Exit status code (``0`` on success).
    """
    print(f"geometor.kepes v{__version__} — Language of Vision and Modular Structure")

    comp = canonical_equilibrium_composition()
    _, _, hs_ok = verify_huygens_steiner_tension(comp.initial_masses, comp.target_center)
    print(
        f"  [Equilibrium] target={comp.target_center}, balanced={comp.solution.proved}, "
        f"Huygens-Steiner={hs_ok}"
    )

    lohse = lohse_modular_progression("geometric", 4, 1, PHI)
    lendvai = lendvai_golden_axis(1, 8)
    r2 = hambidge_root_rectangle(2)
    print(
        f"  [Modular] Lohse balanced={lohse.balanced}, Lendvai Cassini={lendvai.cassini_verified}, "
        f"Root-2 Q_diag={r2.diagonal_quadrance}"
    )

    frieze = verify_all_frieze_groups()
    wall = verify_all_wallpaper_groups()
    tilings = prove_regular_tilings()
    solids = prove_platonic_solids()
    print(
        f"  [Symmetry] 7 frieze={all(v.proved for v in frieze)}, "
        f"17 wallpaper={all(v.proved for v in wall)}, "
        f"Loeb tilings={[(t.face_degree, t.vertex_valency) for t in tilings]}, "
        f"Platonic solids={len(solids)}"
    )

    sq = simulate_ulam_square(8)
    hx = simulate_ulam_hexagonal(6)
    print(
        f"  [Ulam Growth] Z^2 t=8 cells={sq.generations[-1].cumulative_count} "
        f"(D4h={sq.all_invariants_verified}), "
        f"Z[w] t=6 cells={hx.generations[-1].cumulative_count} (D6h={hx.all_invariants_verified})"
    )

    m5 = rational_moire_analysis(4, 3, 5)
    m17 = rational_moire_analysis(15, 8, 17)
    ch = chladni_mode(3, 5, sign=-1)
    print(
        f"  [Interference] (4,3,5) Q_beat={m5.beat_quadrance}, "
        f"(15,8,17) Q_beat={m17.beat_quadrance}, "
        f"Chladni (3,5)- lambda={ch.eigenvalue}, Lambdoma={ch.lambdoma_ratio}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
