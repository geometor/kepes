r"""Theme-adaptive ``.euclid-graphic`` SVG figure generators for ``geometor.kepes``.

Produces four calibrated, zero-JavaScript vector diagrams plus the Pantheon
medallion, constructed from exact symbolic models in
:mod:`geometor.kepes.equilibrium`, :mod:`geometor.kepes.growth`, and
:mod:`geometor.kepes.interference`:

1. ``kepes_dynamic_equilibrium.svg`` — Gestalt modular golden/root-2
   composition with exact visual centroid, compensating counterbalance mass,
   and quadrance-tension spokes.
2. ``kepes_ulam_growth.svg`` — Stanislaw Ulam (1966) recursive cellular growth
   pattern on :math:`\mathbb{Z}^2` through generation 8 (89 cells, :math:`D_{4h}`
   symmetry) paired with the exact popcount frontier spectrum.
3. ``kepes_rational_moire.svg`` — Exact Pythagorean :math:`(4,3,5)` and
   :math:`(15,8,17)` rational-angle rotated square grids revealing exact
   coincidence superlattices and rational moiré beat quadrances.
4. ``kepes_chladni_nodal.svg`` — Exact :math:`(m, n) = (3, 5)` anti-symmetric
   and symmetric Chladni nodal contours connecting Kepes's *New Landscape*
   directly to Hans Kayser's Lambdoma :math:`L(5, 3) = 5/3`.
5. ``docsrc/_static/medallion.svg`` — Clean ``emblem_only`` Pantheon medallion
   depicting a Pythagorean rational-angle moiré modular square grid inside a
   calibrated circular badge.
"""

from __future__ import annotations

import math
from pathlib import Path

import sympy as sp

from geometor.kepes.equilibrium import canonical_equilibrium_composition
from geometor.kepes.growth import simulate_ulam_square
from geometor.kepes.interference import chladni_mode, rational_moire_analysis

__all__ = [
    "generate_all_figures",
    "render_chladni_nodal_svg",
    "render_dynamic_equilibrium_svg",
    "render_medallion_svg",
    "render_rational_moire_svg",
    "render_ulam_growth_svg",
]

_REPO_ROOT = Path(__file__).resolve().parents[3]


def _fmt(value: float) -> str:
    """Format a projected SVG coordinate cleanly without trailing noise."""
    if abs(value - round(value)) < 1e-6:
        return str(round(value))
    return f"{value:.2f}"


def _num(expr: sp.Expr) -> float:
    """Evaluate a verified exact SymPy expression solely at SVG serialization."""
    return float(sp.N(sp.re(expr), 20))


def _geom_css_block() -> str:
    """Return shared theme-adaptive ``--geom-*`` CSS rules for analytic figures."""
    return """  <style>
    .kepes-diagram {
      --geom-canvas-bg: transparent;
      --geom-fg: #e2e8f0;
      --geom-muted: #94a3b8;
      --geom-grid: rgba(148, 163, 184, 0.22);
      --geom-axis: #94a3b8;
      --geom-accent: #e8b85a;
      --geom-accent-bg: rgba(232, 184, 90, 0.20);
      --geom-assert: #5ec27e;
      --geom-assert-bg: rgba(94, 194, 126, 0.18);
      --geom-coincide: #38bdf8;
      --geom-coincide-bg: rgba(56, 189, 248, 0.16);
      --geom-rose: #fb7185;
      --geom-rose-bg: rgba(251, 113, 133, 0.16);
      --geom-panel-stroke: rgba(148, 163, 184, 0.30);
      --geom-point-stroke: #0f172a;
      --geom-font-sans: 'Fira Sans Condensed', 'Fira Sans', system-ui, sans-serif;
      --geom-font-mono: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-family: var(--geom-font-sans);
    }
    @media (prefers-color-scheme: light) {
      .kepes-diagram {
        --geom-fg: #18181b;
        --geom-muted: #52525b;
        --geom-grid: rgba(82, 82, 91, 0.18);
        --geom-axis: #52525b;
        --geom-accent: #b07f10;
        --geom-accent-bg: rgba(176, 127, 16, 0.16);
        --geom-assert: #15803d;
        --geom-assert-bg: rgba(21, 128, 61, 0.14);
        --geom-coincide: #0284c7;
        --geom-coincide-bg: rgba(2, 132, 199, 0.14);
        --geom-rose: #be123c;
        --geom-rose-bg: rgba(190, 18, 60, 0.12);
        --geom-panel-stroke: rgba(82, 82, 91, 0.26);
        --geom-point-stroke: #ffffff;
      }
    }
    body.light-mode .kepes-diagram,
    [data-theme="light"] .kepes-diagram,
    [data-geom-theme="light"] .kepes-diagram {
      --geom-fg: #18181b;
      --geom-muted: #52525b;
      --geom-grid: rgba(82, 82, 91, 0.18);
      --geom-axis: #52525b;
      --geom-accent: #b07f10;
      --geom-accent-bg: rgba(176, 127, 16, 0.16);
      --geom-assert: #15803d;
      --geom-assert-bg: rgba(21, 128, 61, 0.14);
      --geom-coincide: #0284c7;
      --geom-coincide-bg: rgba(2, 132, 199, 0.14);
      --geom-rose: #be123c;
      --geom-rose-bg: rgba(190, 18, 60, 0.12);
      --geom-panel-stroke: rgba(82, 82, 91, 0.26);
      --geom-point-stroke: #ffffff;
    }
    .kepes-diagram .title {
      fill: var(--geom-fg);
      font-size: 14px;
      font-weight: 700;
    }
    .kepes-diagram .subtitle {
      fill: var(--geom-muted);
      font-size: 11px;
    }
    .kepes-diagram .tick-label {
      fill: var(--geom-muted);
      font-family: var(--geom-font-mono);
      font-size: 10.5px;
    }
    .kepes-diagram .note-label {
      fill: var(--geom-fg);
      font-family: var(--geom-font-mono);
      font-size: 11px;
      font-weight: 600;
    }
    .kepes-diagram .gold-label {
      fill: var(--geom-accent);
      font-family: var(--geom-font-mono);
      font-size: 11px;
      font-weight: 700;
    }
    .kepes-diagram .green-label {
      fill: var(--geom-assert);
      font-family: var(--geom-font-mono);
      font-size: 11px;
      font-weight: 700;
    }
    .kepes-diagram .cyan-label {
      fill: var(--geom-coincide);
      font-family: var(--geom-font-mono);
      font-size: 11px;
      font-weight: 600;
    }
  </style>"""


def _wrap_svg(
    *,
    width: int,
    height: int,
    graphic_id: str,
    defs_lines: list[str],
    graphics_lines: list[str],
    highlights_lines: list[str],
    elements_lines: list[str],
    points_lines: list[str],
    labels_lines: list[str],
) -> str:
    """Assemble a canonical 5-layer ``.euclid-graphic`` SVG document."""
    defs_block = (
        ["  <defs>", *defs_lines, "  </defs>"] if defs_lines else ["  <defs/>"]
    )
    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" '
            'class="geometor-svg euclid-graphic kepes-diagram" '
            f'data-graphic-id="{graphic_id}">',
            _geom_css_block(),
            *defs_block,
            '  <g data-layer="graphics" id="graphics">',
            *graphics_lines,
            "  </g>",
            '  <g data-layer="highlights" id="highlights">',
            *highlights_lines,
            "  </g>",
            '  <g data-layer="elements" id="elements">',
            *elements_lines,
            "  </g>",
            '  <g data-layer="points" id="points">',
            *points_lines,
            "  </g>",
            '  <g data-layer="labels" id="labels">',
            *labels_lines,
            "  </g>",
            "</svg>\n",
        ]
    )


def render_dynamic_equilibrium_svg() -> str:
    r"""Render Gestalt dynamic equilibrium over :math:`\mathbb{Q}(\phi, \sqrt{2})`.

    Uses :func:`~geometor.kepes.equilibrium.canonical_equilibrium_composition` to
    plot three asymmetric modular visual masses (golden, root-2, and square),
    their unbalanced visual centroid :math:`\bar{\mathbf{x}}_0`, the exact
    solved compensating counterbalance accent restoring :math:`\bar{\mathbf{x}} = (5, 3)`,
    quadrance-tension vectors, and an optical-moment comparison panel.

    Returns:
        Valid 5-layer ``.euclid-graphic`` SVG XML string.
    """
    comp = canonical_equilibrium_composition()
    if not comp.solution.proved:
        msg = "Canonical equilibrium composition failed symbolic verification"
        raise ValueError(msg)

    # Left panel: 10 x 6 modular frame mapped at 52 px/unit
    ox, oy, scale = 48.0, 382.0, 52.0
    fw, fh = 10.0 * scale, 6.0 * scale

    def map_pt(x_val: float, y_val: float) -> tuple[float, float]:
        return (ox + x_val * scale, oy - y_val * scale)

    tcx, tcy = map_pt(_num(comp.target_center[0]), _num(comp.target_center[1]))
    ucx, ucy = map_pt(
        _num(comp.solution.unbalanced_centroid[0]),
        _num(comp.solution.unbalanced_centroid[1]),
    )
    comp_mass = comp.solution.compensating_mass
    ccx, ccy = map_pt(_num(comp_mass.centroid[0]), _num(comp_mass.centroid[1]))

    all_masses = (*comp.initial_masses, comp_mass)
    styles = (
        ("var(--geom-assert-bg)", "var(--geom-assert)", "M1: 2φ×2, w=1/2"),
        ("var(--geom-coincide-bg)", "var(--geom-coincide)", "M2: 3√2/2×3/2, w=1"),
        ("var(--geom-rose-bg)", "var(--geom-rose)", "M3: 6/5×6/5, w=3/2"),
        ("var(--geom-accent-bg)", "var(--geom-accent)", "M4: 3/2×3/2, w=10/3"),
    )

    graphics_lines = [
        f'    <rect x="{_fmt(ox)}" y="{_fmt(oy - fh)}" width="{_fmt(fw)}" '
        f'height="{_fmt(fh)}" rx="4" fill="none" stroke="var(--geom-panel-stroke)" '
        'stroke-width="1.4"/>',
        '    <rect x="600" y="70" width="244" height="312" rx="4" '
        'fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1.2"/>',
    ]

    for mass, (fill_col, stroke_col, _) in zip(all_masses, styles, strict=True):
        pts_str = " ".join(
            f"{_fmt(px)},{_fmt(py)}"
            for px, py in (map_pt(_num(vx), _num(vy)) for vx, vy in mass.vertices)
        )
        graphics_lines.append(
            f'    <polygon points="{pts_str}" fill="{fill_col}" '
            f'stroke="{stroke_col}" stroke-width="2.0"/>'
        )

    highlights_lines = [
        f'    <circle cx="{_fmt(tcx)}" cy="{_fmt(tcy)}" r="15" '
        'fill="var(--geom-accent-bg)" stroke="var(--geom-accent)" stroke-width="1.4"/>',
        f'    <line x1="{_fmt(ucx)}" y1="{_fmt(ucy)}" x2="{_fmt(ccx)}" y2="{_fmt(ccy)}" '
        'stroke="var(--geom-accent)" stroke-width="2.2" stroke-dasharray="6 4"/>',
    ]

    elements_lines: list[str] = []
    # Modular unit grid inside 10 x 6 frame
    for gx in range(1, 10):
        sx, _ = map_pt(float(gx), 0.0)
        sw = "1.3" if gx == 5 else "0.9"
        col = "var(--geom-axis)" if gx == 5 else "var(--geom-grid)"
        elements_lines.append(
            f'    <line x1="{_fmt(sx)}" y1="{_fmt(oy - fh)}" x2="{_fmt(sx)}" '
            f'y2="{_fmt(oy)}" stroke="{col}" stroke-width="{sw}"/>'
        )
    for gy in range(1, 6):
        _, sy = map_pt(0.0, float(gy))
        sw = "1.3" if gy == 3 else "0.9"
        col = "var(--geom-axis)" if gy == 3 else "var(--geom-grid)"
        elements_lines.append(
            f'    <line x1="{_fmt(ox)}" y1="{_fmt(sy)}" x2="{_fmt(ox + fw)}" '
            f'y2="{_fmt(sy)}" stroke="{col}" stroke-width="{sw}"/>'
        )

    # Quadrance-tension spokes from target center (5, 3) to each mass centroid
    for mass, (_, stroke_col, _) in zip(all_masses, styles, strict=True):
        mx, my = map_pt(_num(mass.centroid[0]), _num(mass.centroid[1]))
        elements_lines.append(
            f'    <line x1="{_fmt(tcx)}" y1="{_fmt(tcy)}" x2="{_fmt(mx)}" y2="{_fmt(my)}" '
            f'stroke="{stroke_col}" stroke-width="1.6" stroke-dasharray="3 3" opacity="0.85"/>'
        )

    # Right panel: Optical moment bar chart (M_i = w_i * A_i)
    bar_x0 = 622.0
    bar_max_w = 176.0
    moments = [_num(m.moment) for m in all_masses]
    max_moment = max(moments)
    for idx, (m_val, (fill_col, stroke_col, _)) in enumerate(zip(moments, styles, strict=True)):
        by = 112.0 + idx * 42.0
        bw = (m_val / max_moment) * bar_max_w
        elements_lines.append(
            f'    <rect x="{_fmt(bar_x0)}" y="{_fmt(by)}" width="{_fmt(bw)}" height="18" '
            f'rx="3" fill="{fill_col}" stroke="{stroke_col}" stroke-width="1.4"/>'
        )

    points_lines: list[str] = []
    for mass, (_, stroke_col, _) in zip(all_masses, styles, strict=True):
        mx, my = map_pt(_num(mass.centroid[0]), _num(mass.centroid[1]))
        points_lines.append(
            f'    <circle cx="{_fmt(mx)}" cy="{_fmt(my)}" r="4.5" '
            f'fill="{stroke_col}" stroke="var(--geom-point-stroke)" stroke-width="1.6"/>'
        )
    points_lines.extend(
        [
            f'    <circle cx="{_fmt(ucx)}" cy="{_fmt(ucy)}" r="5.0" '
            'fill="var(--geom-rose)" stroke="var(--geom-point-stroke)" stroke-width="1.8"/>',
            f'    <circle cx="{_fmt(tcx)}" cy="{_fmt(tcy)}" r="6.0" '
            'fill="var(--geom-accent)" stroke="var(--geom-point-stroke)" stroke-width="2.0"/>',
        ]
    )

    t_before = _num(comp.solution.tension_before)
    t_after = _num(comp.solution.tension_after)
    labels_lines = [
        '    <text x="48" y="30" class="title">'
        'Gestalt Dynamic Visual Equilibrium — Golden &amp; Root-2 Composition</text>',
        '    <text x="48" y="48" class="subtitle">'
        'Exact symbolic counterbalance over Q(φ, √2) · Center x* = (5, 3) '
        '· Zero float error</text>',
        '    <text x="618" y="96" class="title">Optical Moments Mᵢ = wᵢ Aᵢ</text>',
        f'    <text x="{_fmt(ucx - 8)}" y="{_fmt(ucy - 11)}" text-anchor="end" '
        'class="note-label">x̄₀ (unbalanced)</text>',
        f'    <text x="{_fmt(tcx + 12)}" y="{_fmt(tcy - 12)}" '
        'class="gold-label">x* = x̄_bal = (5, 3)</text>',
    ]
    short_names = ("M1 (Golden)", "M2 (Root-2)", "M3 (Square)", "M4 (Balance)")
    for mass, short in zip(all_masses, short_names, strict=True):
        mx, my = map_pt(_num(mass.centroid[0]), _num(mass.centroid[1]))
        labels_lines.append(
            f'    <text x="{_fmt(mx)}" y="{_fmt(my + 16)}" text-anchor="middle" '
            f'class="note-label">{short}</text>'
        )

    bar_labels = (
        ("M1 = 2φ ≈ 3.24", "green-label"),
        ("M2 = 9√2/4 ≈ 3.18", "cyan-label"),
        ("M3 = 54/25 = 2.16", "note-label"),
        ("M4 = 15/2 = 7.50", "gold-label"),
    )
    for idx, (blbl, cls) in enumerate(bar_labels):
        by = 107.0 + idx * 42.0
        labels_lines.append(
            f'    <text x="{_fmt(bar_x0)}" y="{_fmt(by)}" class="{cls}">{blbl}</text>'
        )

    labels_lines.extend(
        [
            '    <text x="618" y="294" class="title">Quadrance Tension T(x*)</text>',
            '    <text x="618" y="314" class="tick-label">'
            'T(p) = T(x̄) + M · Q(p, x̄)</text>',
            f'    <text x="618" y="334" class="note-label">'
            f'T₀(x*) ≈ {t_before:.2f} (off-center)</text>',
            f'    <text x="618" y="354" class="gold-label">'
            f'T_bal(x*) ≈ {t_after:.2f} (min at x*)</text>',
            '    <text x="618" y="372" class="green-label">'
            'Lever: M₀(x*−x̄₀) = M₄(c₄−x*)</text>',
            '    <text x="308" y="418" text-anchor="middle" class="note-label">'
            'Asymmetric optical masses balanced by exact high-density accent M4</text>',
        ]
    )

    return _wrap_svg(
        width=880,
        height=440,
        graphic_id="kepes-dynamic-equilibrium",
        defs_lines=[],
        graphics_lines=graphics_lines,
        highlights_lines=highlights_lines,
        elements_lines=elements_lines,
        points_lines=points_lines,
        labels_lines=labels_lines,
    )


def render_ulam_growth_svg() -> str:
    r"""Render Stanislaw Ulam's 1966 square-lattice growth crystal through ``t = 8``.

    Left panel renders all 89 occupied cells on :math:`\mathbb{Z}^2` color-coded
    by exact checkerboard generation parity with :math:`D_{4h}` reflection axes.
    Right panel plots the exact frontier spectrum
    :math:`|F_t| = 4 \cdot 3^{\operatorname{popcount}(t) - 1}`.

    Returns:
        Valid 5-layer ``.euclid-graphic`` SVG XML string.
    """
    hist = simulate_ulam_square(steps=8)
    if not hist.all_invariants_verified:
        msg = "Ulam square growth invariants failed verification"
        raise ValueError(msg)

    # Record birth step for every occupied cell
    birth_step: dict[tuple[int, int], int] = {}
    for gen in hist.generations:
        for cell in gen.frontier:
            birth_step[cell] = gen.step

    # Left panel: [-8, 8]^2 centered at (228, 232), cell size = 18 px
    cx, cy, cell_px = 228.0, 232.0, 18.0
    half_span = 8.5 * cell_px

    graphics_lines = [
        f'    <rect x="{_fmt(cx - half_span - 10)}" y="{_fmt(cy - half_span - 10)}" '
        f'width="{_fmt(2 * (half_span + 10))}" height="{_fmt(2 * (half_span + 10))}" '
        'rx="4" fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1.2"/>',
        '    <rect x="468" y="70" width="368" height="314" rx="4" '
        'fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1.2"/>',
    ]

    highlights_lines = [
        # D4h symmetry axes (horizontal, vertical, and two diagonals)
        f'    <line x1="{_fmt(cx - half_span)}" y1="{_fmt(cy)}" '
        f'x2="{_fmt(cx + half_span)}" y2="{_fmt(cy)}" '
        'stroke="var(--geom-grid)" stroke-width="1.1" stroke-dasharray="4 3"/>',
        f'    <line x1="{_fmt(cx)}" y1="{_fmt(cy - half_span)}" '
        f'x2="{_fmt(cx)}" y2="{_fmt(cy + half_span)}" '
        'stroke="var(--geom-grid)" stroke-width="1.1" stroke-dasharray="4 3"/>',
        f'    <line x1="{_fmt(cx - half_span)}" y1="{_fmt(cy - half_span)}" '
        f'x2="{_fmt(cx + half_span)}" y2="{_fmt(cy + half_span)}" '
        'stroke="var(--geom-grid)" stroke-width="0.9" stroke-dasharray="2 4"/>',
        f'    <line x1="{_fmt(cx - half_span)}" y1="{_fmt(cy + half_span)}" '
        f'x2="{_fmt(cx + half_span)}" y2="{_fmt(cy - half_span)}" '
        'stroke="var(--geom-grid)" stroke-width="0.9" stroke-dasharray="2 4"/>',
    ]

    elements_lines: list[str] = []
    # Subtle lattice grid
    for k in range(-8, 9):
        gx = cx + k * cell_px
        gy = cy - k * cell_px
        elements_lines.append(
            f'    <line x1="{_fmt(gx)}" y1="{_fmt(cy - half_span)}" x2="{_fmt(gx)}" '
            f'y2="{_fmt(cy + half_span)}" stroke="var(--geom-grid)" stroke-width="0.6"/>'
        )
        elements_lines.append(
            f'    <line x1="{_fmt(cx - half_span)}" y1="{_fmt(gy)}" x2="{_fmt(cx + half_span)}" '
            f'y2="{_fmt(gy)}" stroke="var(--geom-grid)" stroke-width="0.6"/>'
        )

    # Occupied Ulam crystal squares
    pad = 1.6
    for (x_i, y_i), step in sorted(birth_step.items()):
        rx = cx + x_i * cell_px - cell_px / 2.0 + pad
        ry = cy - y_i * cell_px - cell_px / 2.0 + pad
        sz = cell_px - 2.0 * pad
        if step == 0:
            fill = "var(--geom-accent)"
            stroke = "var(--geom-accent)"
        elif step % 2 == 1:
            fill = "var(--geom-assert-bg)"
            stroke = "var(--geom-assert)"
        else:
            fill = "var(--geom-coincide-bg)"
            stroke = "var(--geom-coincide)"
        elements_lines.append(
            f'    <rect x="{_fmt(rx)}" y="{_fmt(ry)}" width="{_fmt(sz)}" height="{_fmt(sz)}" '
            f'rx="2" fill="{fill}" stroke="{stroke}" stroke-width="1.35"/>'
        )

    # Right panel: frontier bar chart for t = 0..8
    bx0, by0, bw, bh = 504.0, 94.0, 306.0, 246.0
    max_f = 40.0
    for f_tick in (0, 12, 24, 36):
        ty = by0 + bh - (f_tick / max_f) * bh
        col = "var(--geom-axis)" if f_tick == 0 else "var(--geom-grid)"
        elements_lines.append(
            f'    <line x1="{_fmt(bx0)}" y1="{_fmt(ty)}" x2="{_fmt(bx0 + bw)}" '
            f'y2="{_fmt(ty)}" stroke="{col}" stroke-width="1"/>'
        )

    points_lines: list[str] = [
        f'    <circle cx="{_fmt(cx)}" cy="{_fmt(cy)}" r="3.2" '
        'fill="var(--geom-point-stroke)"/>',
    ]
    labels_lines = [
        '    <text x="52" y="30" class="title">'
        'Stanislaw Ulam (1966) Recursive Cellular Growth on Z²</text>',
        '    <text x="52" y="48" class="subtitle">'
        'Single-parent 4-neighbor exclusion · t = 0…8 (89 cells) · Exact D₄ₕ symmetry</text>',
        '    <text x="468" y="30" class="title">'
        'Exact Frontier Count |Fₜ| = 4 · 3^(popcount(t) − 1)</text>',
        '    <text x="468" y="48" class="subtitle">'
        'Green: odd parity (x+y ≡ 1) · Cyan: even parity (x+y ≡ 0) · Gold: seed t = 0</text>',
    ]

    for f_tick in (0, 12, 24, 36):
        ty = by0 + bh - (f_tick / max_f) * bh
        labels_lines.append(
            f'    <text x="{_fmt(bx0 - 8)}" y="{_fmt(ty + 4)}" text-anchor="end" '
            f'class="tick-label">{f_tick}</text>'
        )

    bar_step = bw / 9.0
    for gen in hist.generations:
        tx = bx0 + (gen.step + 0.5) * bar_step
        bar_h = (gen.frontier_count / max_f) * bh
        bar_top = by0 + bh - bar_h
        if gen.step == 0:
            fill, stroke, lcls = "var(--geom-accent-bg)", "var(--geom-accent)", "gold-label"
        elif gen.step % 2 == 1:
            fill, stroke, lcls = "var(--geom-assert-bg)", "var(--geom-assert)", "green-label"
        else:
            fill, stroke, lcls = "var(--geom-coincide-bg)", "var(--geom-coincide)", "cyan-label"
        elements_lines.append(
            f'    <rect x="{_fmt(tx - 11)}" y="{_fmt(bar_top)}" width="22" '
            f'height="{_fmt(bar_h)}" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
        )
        points_lines.append(
            f'    <circle cx="{_fmt(tx)}" cy="{_fmt(bar_top)}" r="3.6" '
            f'fill="{stroke}" stroke="var(--geom-point-stroke)" stroke-width="1.3"/>'
        )
        labels_lines.append(
            f'    <text x="{_fmt(tx)}" y="{_fmt(bar_top - 8)}" text-anchor="middle" '
            f'class="{lcls}">{gen.frontier_count}</text>'
        )
        labels_lines.append(
            f'    <text x="{_fmt(tx)}" y="{_fmt(by0 + bh + 18)}" text-anchor="middle" '
            f'class="tick-label">{gen.step}</text>'
        )

    labels_lines.extend(
        [
            f'    <text x="{_fmt(bx0 + bw / 2)}" y="{_fmt(by0 + bh + 38)}" '
            'text-anchor="middle" class="note-label">'
            'Generation t (Cumulative |S₈| = 89 cells)</text>',
            f'    <text x="{_fmt(cx)}" y="418" text-anchor="middle" class="note-label">'
            'Parity Law: (x + y) ≡ t (mod 2) · Power-of-2 Bottlenecks |F₂ₖ| = 4</text>',
        ]
    )

    return _wrap_svg(
        width=880,
        height=440,
        graphic_id="kepes-ulam-growth",
        defs_lines=[],
        graphics_lines=graphics_lines,
        highlights_lines=highlights_lines,
        elements_lines=elements_lines,
        points_lines=points_lines,
        labels_lines=labels_lines,
    )


def render_rational_moire_svg() -> str:
    r"""Render Pythagorean ``(4,3,5)`` and ``(15,8,17)`` rational-angle moiré grids.

    Uses :func:`~geometor.kepes.interference.rational_moire_analysis` to draw
    two exact rational-angle superpositions of :math:`\mathbb{Z}^2` and
    :math:`R(\mathbb{Z}^2)`, highlighting the exact coincidence site lattice
    (CSL) fundamental square, coincidence nodes, and rational moiré beat
    quadrance :math:`Q_{\text{beat}} = \frac{c}{2(c - a)}`.

    Returns:
        Valid 5-layer ``.euclid-graphic`` SVG XML string.
    """
    m5 = rational_moire_analysis(4, 3, 5)
    m17 = rational_moire_analysis(15, 8, 17)
    if not (m5.proved and m17.proved):
        msg = "Rational moire symbolic proofs failed"
        raise ValueError(msg)

    panels = (
        (m5, 224.0, 232.0, 146.0, 4.2, "clip-moire-5"),
        (m17, 654.0, 232.0, 146.0, 6.2, "clip-moire-17"),
    )

    defs_lines: list[str] = []
    graphics_lines: list[str] = []
    highlights_lines: list[str] = []
    elements_lines: list[str] = []
    points_lines: list[str] = []

    for spec, cx, cy, half_w, span_units, clip_id in panels:
        defs_lines.append(
            f'    <clipPath id="{clip_id}">'
            f'<rect x="{_fmt(cx - half_w)}" y="{_fmt(cy - half_w)}" '
            f'width="{_fmt(2 * half_w)}" height="{_fmt(2 * half_w)}" rx="4"/>'
            "</clipPath>"
        )
        graphics_lines.append(
            f'    <rect x="{_fmt(cx - half_w)}" y="{_fmt(cy - half_w)}" '
            f'width="{_fmt(2 * half_w)}" height="{_fmt(2 * half_w)}" rx="4" '
            'fill="none" stroke="var(--geom-panel-stroke)" stroke-width="1.4"/>'
        )

        scale = half_w / span_units

        def to_px(
            x_u: float,
            y_u: float,
            _cx: float = cx,
            _cy: float = cy,
            _s: float = scale,
        ) -> tuple[float, float]:
            return (_cx + x_u * _s, _cy - y_u * _s)

        a_i, b_i, c_i = spec.triple
        cos_t = a_i / c_i
        sin_t = b_i / c_i
        line_lim = int(math.ceil(span_units * 1.6))

        # Fundamental CSL square shaded in highlights layer
        w1, w2 = spec.csl_basis
        csl_corners = (
            to_px(0.0, 0.0),
            to_px(float(w1[0]), float(w1[1])),
            to_px(float(w1[0] + w2[0]), float(w1[1] + w2[1])),
            to_px(float(w2[0]), float(w2[1])),
        )
        csl_poly = " ".join(f"{_fmt(px)},{_fmt(py)}" for px, py in csl_corners)
        highlights_lines.append(
            f'    <polygon points="{csl_poly}" clip-path="url(#{clip_id})" '
            'fill="var(--geom-accent-bg)" stroke="var(--geom-accent)" stroke-width="2.0"/>'
        )

        # Clipped base grid Z^2 and rotated grid R(Z^2)
        elements_lines.append(f'    <g clip-path="url(#{clip_id})">')
        for k in range(-line_lim, line_lim + 1):
            # Base grid vertical & horizontal lines
            x1, y1 = to_px(float(k), -span_units * 1.6)
            x2, y2 = to_px(float(k), span_units * 1.6)
            elements_lines.append(
                f'      <line x1="{_fmt(x1)}" y1="{_fmt(y1)}" x2="{_fmt(x2)}" y2="{_fmt(y2)}" '
                'stroke="var(--geom-coincide)" stroke-width="1.05" opacity="0.58"/>'
            )
            x3, y3 = to_px(-span_units * 1.6, float(k))
            x4, y4 = to_px(span_units * 1.6, float(k))
            elements_lines.append(
                f'      <line x1="{_fmt(x3)}" y1="{_fmt(y3)}" x2="{_fmt(x4)}" y2="{_fmt(y4)}" '
                'stroke="var(--geom-coincide)" stroke-width="1.05" opacity="0.58"/>'
            )

            # Rotated grid R(Z^2): lines R*(k, t) and R*(t, k)
            t_max = span_units * 1.8
            rx1, ry1 = to_px(cos_t * k - sin_t * (-t_max), sin_t * k + cos_t * (-t_max))
            rx2, ry2 = to_px(cos_t * k - sin_t * t_max, sin_t * k + cos_t * t_max)
            elements_lines.append(
                f'      <line x1="{_fmt(rx1)}" y1="{_fmt(ry1)}" x2="{_fmt(rx2)}" y2="{_fmt(ry2)}" '
                'stroke="var(--geom-assert)" stroke-width="1.05" opacity="0.72"/>'
            )
            rx3, ry3 = to_px(cos_t * (-t_max) - sin_t * k, sin_t * (-t_max) + cos_t * k)
            rx4, ry4 = to_px(cos_t * t_max - sin_t * k, sin_t * t_max + cos_t * k)
            elements_lines.append(
                f'      <line x1="{_fmt(rx3)}" y1="{_fmt(ry3)}" x2="{_fmt(rx4)}" y2="{_fmt(ry4)}" '
                'stroke="var(--geom-assert)" stroke-width="1.05" opacity="0.72"/>'
            )
        elements_lines.append("    </g>")

        # Coincidence site lattice nodes: exact integer combinations i*w1 + j*w2
        for i_idx in range(-4, 5):
            for j_idx in range(-4, 5):
                vx = i_idx * w1[0] + j_idx * w2[0]
                vy = i_idx * w1[1] + j_idx * w2[1]
                if abs(vx) <= span_units - 0.15 and abs(vy) <= span_units - 0.15:
                    px, py = to_px(float(vx), float(vy))
                    rad = 5.2 if (vx == 0 and vy == 0) else 4.2
                    points_lines.append(
                        f'    <circle cx="{_fmt(px)}" cy="{_fmt(py)}" r="{_fmt(rad)}" '
                        'fill="var(--geom-accent)" stroke="var(--geom-point-stroke)" '
                        'stroke-width="1.5"/>'
                    )

    labels_lines = [
        '    <text x="78" y="30" class="title">'
        'Pythagorean (4, 3, 5) Rational Moiré — Σ = 5</text>',
        '    <text x="78" y="48" class="subtitle">'
        'cos θ = 4/5, sin θ = 3/5 · Q_beat = 5/2 · CSL basis (1, 2), (−2, 1)</text>',
        '    <text x="508" y="30" class="title">'
        'Pythagorean (15, 8, 17) Rational Moiré — Σ = 17</text>',
        '    <text x="508" y="48" class="subtitle">'
        'cos θ = 15/17, sin θ = 8/17 · Q_beat = 17/4 · CSL basis (4, 1), (−1, 4)</text>',
        '    <text x="224" y="408" text-anchor="middle" class="gold-label">'
        'Cyan: Z² · Emerald: R(Z²) · Gold: Exact Coincidence Lattice (Q_CSL = 5)</text>',
        '    <text x="654" y="408" text-anchor="middle" class="gold-label">'
        'Macroscopic Moiré Beat Quadrance Q_beat = c / [2(c − a)] = 17/4 ∈ Q</text>',
    ]

    return _wrap_svg(
        width=880,
        height=436,
        graphic_id="kepes-rational-moire",
        defs_lines=defs_lines,
        graphics_lines=graphics_lines,
        highlights_lines=highlights_lines,
        elements_lines=elements_lines,
        points_lines=points_lines,
        labels_lines=labels_lines,
    )


def _extract_zero_contours(
    m: int,
    n: int,
    sign: int,
    grid_n: int = 84,
) -> list[tuple[tuple[float, float], tuple[float, float]]]:
    """Extract zero-level segments of ``u_{m,n}^sign(x, y) = 0`` via marching squares."""
    vals = [
        [
            math.cos(m * math.pi * (i / grid_n)) * math.cos(n * math.pi * (j / grid_n))
            + sign * math.cos(n * math.pi * (i / grid_n)) * math.cos(m * math.pi * (j / grid_n))
            for j in range(grid_n + 1)
        ]
        for i in range(grid_n + 1)
    ]

    def interp(
        p0: tuple[float, float],
        p1: tuple[float, float],
        v0: float,
        v1: float,
    ) -> tuple[float, float]:
        denom = v1 - v0
        t = 0.5 if abs(denom) < 1e-12 else -v0 / denom
        t = max(0.0, min(1.0, t))
        return (p0[0] + t * (p1[0] - p0[0]), p0[1] + t * (p1[1] - p0[1]))

    segments: list[tuple[tuple[float, float], tuple[float, float]]] = []
    step = 1.0 / grid_n
    for i in range(grid_n):
        x0, x1 = i * step, (i + 1) * step
        for j in range(grid_n):
            y0, y1 = j * step, (j + 1) * step
            v00 = vals[i][j]
            v10 = vals[i + 1][j]
            v11 = vals[i + 1][j + 1]
            v01 = vals[i][j + 1]

            crossings: list[tuple[float, float]] = []
            # Bottom, right, top, left edges
            if (v00 < 0.0) != (v10 < 0.0):
                crossings.append(interp((x0, y0), (x1, y0), v00, v10))
            if (v10 < 0.0) != (v11 < 0.0):
                crossings.append(interp((x1, y0), (x1, y1), v10, v11))
            if (v11 < 0.0) != (v01 < 0.0):
                crossings.append(interp((x1, y1), (x0, y1), v11, v01))
            if (v01 < 0.0) != (v00 < 0.0):
                crossings.append(interp((x0, y1), (x0, y0), v01, v00))

            if len(crossings) == 2:
                segments.append((crossings[0], crossings[1]))
            elif len(crossings) == 4:
                # Saddle disambiguation via cell center sign
                vc = 0.25 * (v00 + v10 + v11 + v01)
                if (vc < 0.0) == (v00 < 0.0):
                    segments.append((crossings[0], crossings[3]))
                    segments.append((crossings[1], crossings[2]))
                else:
                    segments.append((crossings[0], crossings[1]))
                    segments.append((crossings[2], crossings[3]))
    return segments


def render_chladni_nodal_svg() -> str:
    """Render exact ``(3, 5)`` anti-symmetric and symmetric Chladni nodal plates.

    Verifies :func:`~geometor.kepes.interference.chladni_mode` for ``(3, 5)``
    with both signs, plotting zero-level standing-wave nodal contours, exact
    nodal diagonals, and all 33 exact rational universal nodal crossings, while
    linking directly to Hans Kayser's Lambdoma ratio :math:`L(5, 3) = 5/3`.

    Returns:
        Valid 5-layer ``.euclid-graphic`` SVG XML string.
    """
    mode_minus = chladni_mode(3, 5, sign=-1)
    mode_plus = chladni_mode(3, 5, sign=1)
    if not (mode_minus.proved and mode_plus.proved):
        msg = "Chladni (3, 5) symbolic verification failed"
        raise ValueError(msg)

    plate_sz = 296.0
    plates = (
        (mode_minus, 76.0, 82.0, "var(--geom-assert)", "u₃,₅⁻(x, y) = 0 (Anti-symmetric)"),
        (mode_plus, 508.0, 82.0, "var(--geom-coincide)", "u₃,₅⁺(x, y) = 0 (Symmetric)"),
    )

    graphics_lines: list[str] = []
    highlights_lines: list[str] = []
    elements_lines: list[str] = []
    points_lines: list[str] = []

    for mode, px0, py0, stroke_col, _ in plates:
        graphics_lines.append(
            f'    <rect x="{_fmt(px0)}" y="{_fmt(py0)}" width="{_fmt(plate_sz)}" '
            f'height="{_fmt(plate_sz)}" rx="3" fill="none" '
            'stroke="var(--geom-panel-stroke)" stroke-width="1.5"/>'
        )

        # Highlight exact nodal diagonals when proved
        if mode.diagonal_nodal:
            highlights_lines.append(
                f'    <line x1="{_fmt(px0)}" y1="{_fmt(py0 + plate_sz)}" '
                f'x2="{_fmt(px0 + plate_sz)}" y2="{_fmt(py0)}" '
                'stroke="var(--geom-accent)" stroke-width="2.0" opacity="0.65"/>'
            )
        if mode.antidiagonal_nodal:
            highlights_lines.append(
                f'    <line x1="{_fmt(px0)}" y1="{_fmt(py0)}" '
                f'x2="{_fmt(px0 + plate_sz)}" y2="{_fmt(py0 + plate_sz)}" '
                'stroke="var(--geom-accent)" stroke-width="2.0" opacity="0.65"/>'
            )

        # Subtle rational reference grid lines at (2j+1)/(2m) and (2j+1)/(2n)
        for j in range(mode.m):
            frac = (2 * j + 1) / (2 * mode.m)
            gx = px0 + frac * plate_sz
            gy = py0 + (1.0 - frac) * plate_sz
            elements_lines.append(
                f'    <line x1="{_fmt(gx)}" y1="{_fmt(py0)}" x2="{_fmt(gx)}" '
                f'y2="{_fmt(py0 + plate_sz)}" stroke="var(--geom-grid)" stroke-width="0.7"/>'
            )
            elements_lines.append(
                f'    <line x1="{_fmt(px0)}" y1="{_fmt(gy)}" x2="{_fmt(px0 + plate_sz)}" '
                f'y2="{_fmt(gy)}" stroke="var(--geom-grid)" stroke-width="0.7"/>'
            )

        # Marching-squares nodal contours compressed into a single SVG path per plate
        segs = _extract_zero_contours(mode.m, mode.n, mode.sign, grid_n=76)
        path_parts = [
            f"M {_fmt(px0 + p0[0] * plate_sz)} {_fmt(py0 + (1.0 - p0[1]) * plate_sz)} "
            f"L {_fmt(px0 + p1[0] * plate_sz)} {_fmt(py0 + (1.0 - p1[1]) * plate_sz)}"
            for p0, p1 in segs
        ]
        elements_lines.append(
            f'    <path d="{" ".join(path_parts)}" fill="none" '
            f'stroke="{stroke_col}" stroke-width="1.85" stroke-linecap="round"/>'
        )

        # Exact universal rational nodal crossings
        for qx, qy in mode.universal_nodal_points:
            sx = px0 + _num(qx) * plate_sz
            sy = py0 + (1.0 - _num(qy)) * plate_sz
            points_lines.append(
                f'    <circle cx="{_fmt(sx)}" cy="{_fmt(sy)}" r="2.7" '
                'fill="var(--geom-accent)" stroke="var(--geom-point-stroke)" stroke-width="1.0"/>'
            )

    labels_lines = [
        '    <text x="76" y="30" class="title">'
        'Chladni Mode (3, 5)⁻ — Anti-Symmetric Nodal Plate</text>',
        '    <text x="76" y="48" class="subtitle">'
        'u₃,₅⁻ = cos(3πx)cos(5πy) − cos(5πx)cos(3πy) · Exact diagonals x=y, x+y=1</text>',
        '    <text x="508" y="30" class="title">'
        'Chladni Mode (3, 5)⁺ — Symmetric Nodal Plate</text>',
        '    <text x="508" y="48" class="subtitle">'
        'u₃,₅⁺ = cos(3πx)cos(5πy) + cos(5πx)cos(3πy) · Free-edge Neumann plate</text>',
        '    <text x="224" y="408" text-anchor="middle" class="gold-label">'
        'Eigenvalue λ = −π²(3² + 5²) = −34π² · 33 Rational Universal Nodes</text>',
        '    <text x="656" y="408" text-anchor="middle" class="gold-label">'
        'Kayser Lambdoma Link: L(5, 3) = 5/3 (Major Sixth) · L(3, 5) = 3/5</text>',
    ]

    return _wrap_svg(
        width=880,
        height=436,
        graphic_id="kepes-chladni-nodal",
        defs_lines=[],
        graphics_lines=graphics_lines,
        highlights_lines=highlights_lines,
        elements_lines=elements_lines,
        points_lines=points_lines,
        labels_lines=labels_lines,
    )


def render_medallion_svg() -> str:
    """Render the ``emblem_only`` Pantheon medallion for ``geometor/kepes``.

    Depicts an exact Pythagorean :math:`(4, 3, 5)` rational-angle rotated moiré
    modular square grid inside a dark circular badge (``#0e1410``) with emerald
    (``#2e6f40``) and gold (``#d4af37``) strokes and zero text or JavaScript.

    Returns:
        Valid 200x200 5-layer ``.euclid-graphic`` Pantheon medallion SVG XML string.
    """
    spec = rational_moire_analysis(4, 3, 5)
    cx, cy = 100.0, 100.0
    scale = 20.0  # 4 lattice units across radius 80
    cos_t, sin_t = 4.0 / 5.0, 3.0 / 5.0

    def to_px(x_u: float, y_u: float) -> tuple[float, float]:
        return (cx + x_u * scale, cy - y_u * scale)

    # Central CSL fundamental square centered symmetrically around origin:
    # shift by -(w1 + w2)/2 so origin sits in center of the emblem
    w1, w2 = spec.csl_basis  # (1, 2), (-2, 1)
    ox_u = -0.5 * (w1[0] + w2[0])
    oy_u = -0.5 * (w1[1] + w2[1])
    csl_pts = (
        to_px(ox_u, oy_u),
        to_px(ox_u + w1[0], oy_u + w1[1]),
        to_px(ox_u + w1[0] + w2[0], oy_u + w1[1] + w2[1]),
        to_px(ox_u + w2[0], oy_u + w2[1]),
    )
    csl_poly = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in csl_pts)

    grid_lines: list[str] = []
    for k in range(-5, 6):
        # Base grid
        x1, y1 = to_px(float(k), -5.0)
        x2, y2 = to_px(float(k), 5.0)
        grid_lines.append(
            f'      <line x1="{_fmt(x1)}" y1="{_fmt(y1)}" x2="{_fmt(x2)}" y2="{_fmt(y2)}" '
            'stroke="#2e6f40" stroke-width="1.15" opacity="0.88"/>'
        )
        x3, y3 = to_px(-5.0, float(k))
        x4, y4 = to_px(5.0, float(k))
        grid_lines.append(
            f'      <line x1="{_fmt(x3)}" y1="{_fmt(y3)}" x2="{_fmt(x4)}" y2="{_fmt(y4)}" '
            'stroke="#2e6f40" stroke-width="1.15" opacity="0.88"/>'
        )
        # Rotated Pythagorean (4, 3, 5) grid
        rx1, ry1 = to_px(cos_t * k - sin_t * (-5.5), sin_t * k + cos_t * (-5.5))
        rx2, ry2 = to_px(cos_t * k - sin_t * 5.5, sin_t * k + cos_t * 5.5)
        grid_lines.append(
            f'      <line x1="{_fmt(rx1)}" y1="{_fmt(ry1)}" x2="{_fmt(rx2)}" y2="{_fmt(ry2)}" '
            'stroke="#d4af37" stroke-width="1.05" opacity="0.74"/>'
        )
        rx3, ry3 = to_px(cos_t * (-5.5) - sin_t * k, sin_t * (-5.5) + cos_t * k)
        rx4, ry4 = to_px(cos_t * 5.5 - sin_t * k, sin_t * 5.5 + cos_t * k)
        grid_lines.append(
            f'      <line x1="{_fmt(rx3)}" y1="{_fmt(ry3)}" x2="{_fmt(rx4)}" y2="{_fmt(ry4)}" '
            'stroke="#d4af37" stroke-width="1.05" opacity="0.74"/>'
        )

    # Exact coincidence lattice nodes inside r <= 76
    point_lines: list[str] = []
    for i_idx in range(-3, 4):
        for j_idx in range(-3, 4):
            vx = i_idx * w1[0] + j_idx * w2[0]
            vy = i_idx * w1[1] + j_idx * w2[1]
            px, py = to_px(float(vx), float(vy))
            if (px - cx) ** 2 + (py - cy) ** 2 <= 75.0**2:
                rad = 3.2 if (vx == 0 and vy == 0) else 2.2
                point_lines.append(
                    f'    <circle cx="{_fmt(px)}" cy="{_fmt(py)}" r="{_fmt(rad)}" '
                    'fill="#d4af37"/>'
                )

    return "\n".join(
        [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" '
            'width="200" height="200" class="euclid-graphic medallion-coin">',
            "  <defs>",
            '    <clipPath id="kepes-medallion-clip">',
            '      <circle cx="100" cy="100" r="79"/>',
            "    </clipPath>",
            "  </defs>",
            '  <g data-layer="graphics" id="graphics">',
            '    <circle cx="100" cy="100" r="95" fill="#0e1410" '
            'stroke="#d4af37" stroke-width="2.0"/>',
            '    <circle cx="100" cy="100" r="89" fill="none" '
            'stroke="#2e6f40" stroke-width="1.0" opacity="0.85"/>',
            '    <circle cx="100" cy="100" r="79" fill="rgba(46, 111, 64, 0.14)" '
            'stroke="#2e6f40" stroke-width="1.0"/>',
            "  </g>",
            '  <g data-layer="highlights" id="highlights">',
            f'    <polygon points="{csl_poly}" fill="rgba(212, 175, 55, 0.18)" '
            'stroke="#d4af37" stroke-width="1.5"/>',
            '    <circle cx="100" cy="100" r="44.72" fill="none" '
            'stroke="#d4af37" stroke-width="0.9" stroke-dasharray="3 3" opacity="0.72"/>',
            "  </g>",
            '  <g data-layer="elements" id="elements">',
            '    <g clip-path="url(#kepes-medallion-clip)">',
            *grid_lines,
            "    </g>",
            "  </g>",
            '  <g data-layer="points" id="points">',
            *point_lines,
            "  </g>",
            '  <g data-layer="labels" id="labels"/>',
            "</svg>\n",
        ]
    )


def generate_all_figures(repo_root: Path | None = None) -> list[Path]:
    """Write all four catalog SVG figures and the Pantheon medallion to ``docsrc/``.

    Args:
        repo_root: Optional repository root path (defaults to the ``kepes`` repo).

    Returns:
        List of written absolute SVG file paths.
    """
    root = repo_root or _REPO_ROOT
    cat = root / "docsrc" / "catalog"
    outputs: list[tuple[Path, str]] = [
        (
            cat / "01_dynamic_equilibrium" / "kepes_dynamic_equilibrium.svg",
            render_dynamic_equilibrium_svg(),
        ),
        (
            cat / "04_ulam_cellular_growth" / "kepes_ulam_growth.svg",
            render_ulam_growth_svg(),
        ),
        (
            cat / "05_moire_and_chladni" / "kepes_rational_moire.svg",
            render_rational_moire_svg(),
        ),
        (
            cat / "05_moire_and_chladni" / "kepes_chladni_nodal.svg",
            render_chladni_nodal_svg(),
        ),
        (
            root / "docsrc" / "_static" / "medallion.svg",
            render_medallion_svg(),
        ),
    ]
    written: list[Path] = []
    for path, content in outputs:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        written.append(path)
    return written
