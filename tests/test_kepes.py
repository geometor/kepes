"""Comprehensive exact symbolic test suite for ``geometor.kepes``."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import sympy as sp

from geometor.kepes import (
    CANONICAL_PYTHAGOREAN_TRIPLES,
    PHI,
    SQRT2,
    CatalogEntrySpec,
    VisualMass,
    __version__,
    affine_matrix,
    affine_reflection,
    affine_rotation,
    affine_translation,
    assert_no_floats,
    axial_to_cartesian_exact,
    build_root_rectangle_model,
    canonical_equilibrium_composition,
    chladni_mode,
    find_chladni_degeneracies,
    frieze_groups,
    generate_all_figures,
    hambidge_root_rectangle,
    lendvai_golden_axis,
    load_catalog_manifest,
    loeb_valency_invariants,
    lohse_modular_progression,
    prove_platonic_solids,
    prove_regular_tilings,
    pythagorean_rotation_matrix,
    quadrance,
    quadrance_tension,
    rational_moire_analysis,
    render_chladni_nodal_svg,
    render_dynamic_equilibrium_svg,
    render_medallion_svg,
    render_rational_moire_svg,
    render_ulam_growth_svg,
    run,
    simulate_ulam_hexagonal,
    simulate_ulam_square,
    solve_counterbalance,
    solve_counterbalance_weight,
    ulam_square_expected_frontier,
    verify_all_frieze_groups,
    verify_all_wallpaper_groups,
    verify_huygens_steiner_tension,
    visual_centroid,
    wallpaper_groups,
)

_REPO_ROOT = Path(__file__).resolve().parents[1]


def test_version_and_cli() -> None:
    """Verify semantic version, zero-arg CLI, ``--help``, and ``--verify``."""
    assert __version__ == "0.1.0"
    assert run([]) == 0
    assert run(["--verify"]) == 0
    with pytest.raises(SystemExit) as exc_info:
        run(["--help"])
    assert exc_info.value.code == 0


def test_catalog_registries_and_float_guard() -> None:
    """Verify all JSON registries and floating-point prohibition guard."""
    entries = load_catalog_manifest()
    assert len(entries) == 8
    assert all(isinstance(item, CatalogEntrySpec) for item in entries)
    assert all(item.status == "verified" for item in entries)
    assert [item.id for item in entries] == [f"KEPES-0{i}" for i in range(1, 9)]

    concordance = json.loads(
        (_REPO_ROOT / "resources" / "concordance.json").read_text(encoding="utf-8")
    )
    assert len(concordance["works_concordance"]) == 9
    assert len(concordance["mappings"]) == 8

    persons = json.loads((_REPO_ROOT / "resources" / "persons.json").read_text(encoding="utf-8"))
    assert len(persons["persons"]) == 14

    citations = json.loads(
        (_REPO_ROOT / "resources" / "citations.json").read_text(encoding="utf-8")
    )
    assert len(citations["citations"]) >= 16

    glossary = json.loads((_REPO_ROOT / "resources" / "glossary.json").read_text(encoding="utf-8"))
    assert len(glossary["terms"]) == 12

    assert_no_floats(42)
    assert_no_floats(PHI)
    with pytest.raises(TypeError):
        assert_no_floats(1.618)
    with pytest.raises(TypeError):
        assert_no_floats(sp.Float("1.618"))


def test_lohse_lendvai_and_hambidge_modular_lattices() -> None:
    """Verify exact Lohse cyclic grids, Lendvai golden axes, and Hambidge root rectangles."""
    for kind, step in (
        ("arithmetic", sp.Rational(1, 2)),
        ("geometric", PHI),
        ("geometric", SQRT2),
        ("harmonic", sp.Integer(1)),
    ):
        prog = lohse_modular_progression(kind, count=5, base=sp.Integer(1), step=step)
        assert prog.balanced is True
        assert len(prog.grid) == 5
        for term in prog.terms:
            assert_no_floats(term)

    axis = lendvai_golden_axis(span=sp.Integer(13), n_fibonacci=12)
    assert axis.cassini_verified is True
    assert axis.geometric_mean_verified is True
    assert sp.simplify(axis.major + axis.minor - sp.Integer(13)) == 0
    assert_no_floats(axis.major)
    assert_no_floats(axis.minor)

    for n in (1, 2, 3, 4, 5):
        rect = hambidge_root_rectangle(n)
        assert rect.reciprocal_verified is True
        assert rect.diagonal_quadrance == sp.Integer(1 + n)
        assert_no_floats(rect.width)
        assert_no_floats(rect.reciprocal_width)

    golden = hambidge_root_rectangle("phi")
    assert golden.reciprocal_verified is True
    assert sp.simplify(golden.diagonal_quadrance - (PHI + sp.Integer(2))) == 0
    assert golden.field_label == "Q(phi)"

    model = build_root_rectangle_model("phi")
    assert len(model.points) == 7
    eye = model.get_element_by_ID("O")
    assert sp.simplify(eye.x - sp.sqrt(5) / sp.Integer(5)) == 0
    assert sp.simplify(eye.y - (sp.Rational(1, 2) - sp.sqrt(5) / sp.Integer(10))) == 0


def test_gestalt_dynamic_equilibrium_and_counterbalance() -> None:
    """Verify exact polygonal centroids, Huygens-Steiner tension, and counterbalance solvers."""
    tri = VisualMass.from_polygon(
        "Tri",
        [(0, 0), (3, 0), (0, 6)],
        weight=sp.Rational(2, 3),
    )
    assert tri.area == sp.Integer(9)
    assert tri.centroid == (sp.Integer(1), sp.Integer(2))
    assert tri.moment == sp.Integer(6)

    comp = canonical_equilibrium_composition()
    assert comp.solution.proved is True
    assert comp.solution.combined_centroid == (sp.Integer(5), sp.Integer(3))
    for coord in comp.solution.compensating_mass.centroid:
        assert_no_floats(coord)

    # Huygens-Steiner parallel-axis identity at arbitrary exact test points
    for pt in ((0, 0), (5, 3), (sp.Rational(7, 3), PHI)):
        lhs, rhs, ok = verify_huygens_steiner_tension(comp.initial_masses, pt)
        assert ok is True
        assert_no_floats(lhs)
        assert_no_floats(rhs)

    # Verify visual centroid strictly minimizes quadrance tension
    all_masses = (*comp.initial_masses, comp.solution.compensating_mass)
    t_center = quadrance_tension(all_masses, (5, 3))
    t_shifted = quadrance_tension(all_masses, (6, 3))
    total_m = sp.simplify(sum((m.moment for m in all_masses), sp.Integer(0)))
    assert sp.simplify(t_shifted - t_center - total_m * quadrance((5, 3), (6, 3))) == 0

    # Test tonal-weight counterbalance solver on exact collinear ray
    m_left = VisualMass.from_rect("Left", 0, 0, 2, 2, weight=3)
    w_req = solve_counterbalance_weight(
        [m_left],
        target_center=(4, 1),
        candidate_centroid=(7, 1),
        candidate_area=4,
    )
    assert w_req == sp.Integer(3)
    m_right = VisualMass.from_rect("Right", 6, 0, 2, 2, weight=w_req)
    assert visual_centroid([m_left, m_right]) == (sp.Integer(4), sp.Integer(1))

    # Reject floating-point coordinates and weights
    with pytest.raises(TypeError):
        VisualMass.from_rect("Bad", 0.5, 0, 1, 1, weight=1)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        solve_counterbalance([m_left], (4, 1), width=1.5, height=1, weight=1)  # type: ignore[arg-type]


def test_seven_frieze_and_seventeen_wallpaper_groups() -> None:
    """Verify exact matrix generators, lattice preservation, and closure for all 7+17 groups."""
    f_specs = frieze_groups()
    assert len(f_specs) == 7
    assert [s.iuc for s in f_specs] == ["p1", "p11g", "p1m1", "p11m", "p2", "p2mg", "p2mm"]

    f_results = verify_all_frieze_groups()
    assert len(f_results) == 7
    assert all(r.proved for r in f_results)
    assert [r.quotient_order for r in f_results] == [1, 2, 2, 2, 2, 4, 4]

    w_specs = wallpaper_groups()
    assert len(w_specs) == 17
    expected_iuc = [
        "p1",
        "p2",
        "pm",
        "pg",
        "cm",
        "pmm",
        "pmg",
        "pgg",
        "cmm",
        "p4",
        "p4m",
        "p4g",
        "p3",
        "p3m1",
        "p31m",
        "p6",
        "p6m",
    ]
    assert [s.iuc for s in w_specs] == expected_iuc

    w_results = verify_all_wallpaper_groups()
    assert len(w_results) == 17
    assert all(r.proved for r in w_results)
    assert [r.quotient_order for r in w_results] == [
        1,
        2,
        2,
        2,
        2,
        4,
        4,
        4,
        4,
        4,
        8,
        8,
        3,
        6,
        6,
        6,
        12,
    ]

    # Verify exact zero-float entries on every generator matrix
    for spec in (*f_specs, *w_specs):
        for gen in spec.generators:
            for entry in gen:
                assert_no_floats(entry)

    # Confirm exact geometric distinction between p3m1 and p31m on the hexagonal 3-fold center
    # (1/3)(v1 + v2) = (1/2, sqrt(3)/6): p3m1 mirror M_y fixes it mod v1; p31m mirror M_x moves it.
    v1 = sp.Matrix([1, 0])
    c3 = sp.Matrix([sp.Rational(1, 2), sp.sqrt(3) / 6])
    my_lin = affine_reflection("y")[:2, :2]
    mx_lin = affine_reflection("x")[:2, :2]
    assert sp.simplify(my_lin * c3 + v1 - c3) == sp.zeros(2, 1)
    assert sp.simplify(mx_lin * c3 - c3) != sp.zeros(2, 1)

    with pytest.raises(ValueError):
        affine_rotation(5)
    with pytest.raises(TypeError):
        affine_translation(0.5, 0)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        affine_matrix(sp.Matrix([[1.0, 0], [0, 1]]))


def test_arthur_loeb_valency_invariants_tilings_and_solids() -> None:
    """Verify Loeb's reciprocal valency theorem, 3 regular tilings, and 5 Platonic solids."""
    tilings = prove_regular_tilings()
    assert len(tilings) == 3
    assert [(t.face_degree, t.vertex_valency) for t in tilings] == [(3, 6), (4, 4), (6, 3)]
    assert all(t.reciprocal_sum == sp.Rational(1, 2) for t in tilings)

    solids = prove_platonic_solids()
    assert len(solids) == 5
    assert {(s.face_degree, s.vertex_valency) for s in solids} == {
        (3, 3),
        (4, 3),
        (3, 4),
        (5, 3),
        (3, 5),
    }

    # Buckminster Fuller geodesic sphere: trivalent vertices, 12 pentagons + h hexagons
    for h_hex in (0, 20, 80):
        edges = (5 * 12 + 6 * h_hex) // 2
        vertices = (2 * edges) // 3
        report = loeb_valency_invariants(
            {3: vertices},
            {5: 12, 6: h_hex},
            expected_chi=2,
        )
        assert report.proved is True
        assert report.six_face_defect == 12
        assert report.reciprocal_sum == sp.Rational(1, 2) + sp.Rational(1, edges)

    # Periodic square torus tiling (chi = 0): 1/4 + 1/4 = 1/2
    torus_sq = loeb_valency_invariants({4: 16}, {4: 16}, expected_chi=0)
    assert torus_sq.proved is True
    assert torus_sq.reciprocal_sum == sp.Rational(1, 2)
    assert torus_sq.four_valency_defect == 0


def test_stanislaw_ulam_cellular_growth() -> None:
    """Verify Ulam's 1966 recursive growth on Z^2 (D4h) and Z[omega] (D6h)."""
    sq = simulate_ulam_square(steps=8)
    assert sq.all_invariants_verified is True
    assert sq.symmetry_group == "D4h"
    assert [g.frontier_count for g in sq.generations] == [1, 4, 4, 12, 4, 12, 12, 36, 4]
    assert sq.generations[-1].cumulative_count == 89
    for gen in sq.generations:
        assert gen.frontier_count == ulam_square_expected_frontier(gen.step)
        assert gen.parity_invariant_ok is True
        assert gen.symmetry_preserved is True

    hx = simulate_ulam_hexagonal(steps=6)
    assert hx.all_invariants_verified is True
    assert hx.symmetry_group == "D6h"
    assert [g.frontier_count for g in hx.generations] == [1, 6, 6, 18, 6, 18, 30]
    assert hx.generations[-1].cumulative_count == 85
    for q, r in hx.generations[1].frontier:
        cx, cy = axial_to_cartesian_exact(q, r)
        assert_no_floats(cx)
        assert_no_floats(cy)
        assert sp.simplify(cx**2 + cy**2) == sp.Integer(1)


def test_pythagorean_rational_moire_and_chladni_modes() -> None:
    """Verify exact Pythagorean moiré beat quadrance, CSL superlattice, and Chladni PDE."""
    expected_q_beat = {
        (3, 4, 5): sp.Rational(5, 4),
        (4, 3, 5): sp.Rational(5, 2),
        (5, 12, 13): sp.Rational(13, 16),
        (12, 5, 13): sp.Rational(13, 2),
        (8, 15, 17): sp.Rational(17, 18),
        (15, 8, 17): sp.Rational(17, 4),
        (7, 24, 25): sp.Rational(25, 36),
        (24, 7, 25): sp.Rational(25, 2),
    }
    for a, b, c in CANONICAL_PYTHAGOREAN_TRIPLES:
        spec = rational_moire_analysis(a, b, c)
        assert spec.proved is True
        assert spec.beat_quadrance == expected_q_beat[(a, b, c)]
        assert spec.csl_index == c
        assert spec.spread == sp.Rational(b * b, c * c)
        for entry in spec.rotation_matrix:
            assert_no_floats(entry)

    with pytest.raises(ValueError):
        pythagorean_rotation_matrix(6, 8, 10)  # non-primitive
    with pytest.raises(ValueError):
        pythagorean_rotation_matrix(2, 3, 4)  # non-Pythagorean
    with pytest.raises(TypeError):
        pythagorean_rotation_matrix(3.0, 4, 5)  # type: ignore[arg-type]

    # Chladni (3, 5) anti-symmetric & symmetric plates
    cm = chladni_mode(3, 5, sign=-1)
    assert cm.proved is True
    assert cm.eigenvalue == -sp.Integer(34) * sp.pi**2
    assert cm.laplacian_verified is True
    assert cm.neumann_verified is True
    assert cm.diagonal_nodal is True
    assert cm.antidiagonal_nodal is True
    assert cm.lambdoma_ratio == sp.Rational(3, 5)
    assert len(cm.universal_nodal_points) == 33

    cp = chladni_mode(3, 5, sign=1)
    assert cp.proved is True
    assert cp.diagonal_nodal is False
    assert cp.antidiagonal_nodal is False

    # Opposite parity symmetric mode (2, 3)+ has nodal anti-diagonal x + y = 1
    c23p = chladni_mode(2, 3, sign=1)
    assert c23p.proved is True
    assert c23p.antidiagonal_nodal is True

    # Accidental spectral degeneracies
    degs = find_chladni_degeneracies(max_index=8)
    deg_map = {d.spectral_index: d.mode_pairs for d in degs}
    assert deg_map[50] == ((1, 7), (5, 5))
    assert deg_map[65] == ((1, 8), (4, 7))


def test_calibrated_svgs_and_medallion_structure(tmp_path: Path) -> None:
    """Verify all 4 analytic .euclid-graphic SVGs and the Pantheon medallion."""
    analytic_svgs = (
        render_dynamic_equilibrium_svg(),
        render_ulam_growth_svg(),
        render_rational_moire_svg(),
        render_chladni_nodal_svg(),
    )
    ns = "{http://www.w3.org/2000/svg}"
    for svg_text in analytic_svgs:
        assert "<script" not in svg_text.lower()
        assert "--geom-fg" in svg_text
        assert "euclid-graphic" in svg_text
        root = ET.fromstring(svg_text)
        layers = [g.attrib.get("data-layer") for g in root.findall(f"{ns}g")]
        assert layers == ["graphics", "highlights", "elements", "points", "labels"]

    medallion = render_medallion_svg()
    assert "<script" not in medallion.lower()
    assert "<text" not in medallion.lower()
    m_root = ET.fromstring(medallion)
    assert m_root.attrib.get("viewBox") == "0 0 200 200"
    m_layers = [g.attrib.get("data-layer") for g in m_root.findall(f"{ns}g")]
    assert m_layers == ["graphics", "highlights", "elements", "points", "labels"]

    written = generate_all_figures(repo_root=tmp_path)
    assert len(written) == 5
    assert all(p.is_file() and p.stat().st_size > 1000 for p in written)
