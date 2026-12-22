#!/usr/bin/env python3
"""Generate editable orthogonal SVG diagrams for BEMAC 68VM mechanical and electrical integration."""
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def multiline(x: float, y: float, lines: list[str], size: float = 13, fill: str = "#0f172a",
              weight: str = "400", anchor: str = "middle", line_h: float = 17.0) -> str:
    start_y = y - ((len(lines) - 1) * line_h) / 2.0 + size * 0.35
    parts = [
        f'<text x="{x:.1f}" y="{start_y:.1f}" text-anchor="{anchor}" '
        f'font-family="DejaVu Sans, Arial, Helvetica, sans-serif" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">'
    ]
    for i, line in enumerate(lines):
        dy = "0" if i == 0 else f"{line_h:.1f}"
        parts.append(f'<tspan x="{x:.1f}" dy="{dy}">{esc(line)}</tspan>')
    parts.append("</text>")
    return "".join(parts)


def left_list(x: float, top_y: float, lines: list[str], size: float = 11.2,
              fill: str = "#0f172a", line_h: float = 17.0, first_bold: bool = False) -> str:
    parts = []
    for i, line in enumerate(lines):
        wt = "700" if (first_bold and i == 0) else "400"
        parts.append(
            f'<text x="{x:.1f}" y="{top_y + i * line_h:.1f}" text-anchor="start" '
            f'font-family="DejaVu Sans, Arial, Helvetica, sans-serif" font-size="{size}" '
            f'font-weight="{wt}" fill="{fill}">{esc(line)}</text>'
        )
    return "".join(parts)


def dim_h(x1: float, x2: float, y: float, label: str, color: str = "#1d4ed8",
          tick: float = 7.0, label_dy: float = -7.0, size: float = 11.5) -> str:
    mx = (x1 + x2) / 2.0
    m_s = "arr-amber-s" if color == "#b45309" else ("arr-green-s" if color in ("#0f766e", "#047857") else "arr-dim-s")
    m_e = "arr-amber-e" if color == "#b45309" else ("arr-green-e" if color in ("#0f766e", "#047857") else "arr-dim-e")
    return (
        f'<g stroke="{color}" stroke-width="1.5" fill="none">'
        f'<line x1="{x1:.1f}" y1="{y-tick:.1f}" x2="{x1:.1f}" y2="{y+tick:.1f}"/>'
        f'<line x1="{x2:.1f}" y1="{y-tick:.1f}" x2="{x2:.1f}" y2="{y+tick:.1f}"/>'
        f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" marker-start="url(#{m_s})" marker-end="url(#{m_e})"/>'
        f'</g>'
        f'<text x="{mx:.1f}" y="{y+label_dy:.1f}" text-anchor="middle" '
        f'font-family="DejaVu Sans, Arial, sans-serif" font-size="{size}" font-weight="700" fill="{color}">{esc(label)}</text>'
    )


def dim_v(x: float, y1: float, y2: float, lines: list[str], color: str = "#1d4ed8",
          tick: float = 7.0, label_dx: float = 9.0, anchor: str = "start", size: float = 11.0) -> str:
    my = (y1 + y2) / 2.0
    m_s = "arr-amber-s" if color == "#b45309" else "arr-dim-s"
    m_e = "arr-amber-e" if color == "#b45309" else "arr-dim-e"
    return (
        f'<g stroke="{color}" stroke-width="1.5" fill="none">'
        f'<line x1="{x-tick:.1f}" y1="{y1:.1f}" x2="{x+tick:.1f}" y2="{y1:.1f}"/>'
        f'<line x1="{x-tick:.1f}" y1="{y2:.1f}" x2="{x+tick:.1f}" y2="{y2:.1f}"/>'
        f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" marker-start="url(#{m_s})" marker-end="url(#{m_e})"/>'
        f'</g>'
        + multiline(x + label_dx, my, lines, size=size, fill=color, weight="700", anchor=anchor, line_h=14.0)
    )


def build_mechanical_svg() -> str:
    W, H = 1600, 1120
    # Exact scale: 1 mm = 0.20 px -> 3300 mm = 660 px, 1440 mm = 288 px
    s = 0.20
    vx0, vy0 = 76.0, 182.0
    vw, vh = 3300 * s, 1440 * s  # 660 x 288
    cw, ch = 2134 * s, 1385 * s  # 426.8 x 277.0
    cx0 = vx0 + vw - cw - 20.0
    cy0 = vy0 + (vh - ch) / 2.0

    # 3 x 4040 rails (1829 mm long, outer span 1380 mm, 40 mm wide)
    rw, rh = 1829 * s, 40 * s  # 365.8 x 8.0
    rx0 = cx0 + 18.0
    r_top_y = cy0 + 2.0
    r_mid_y = cy0 + 700 * s - rh / 2.0
    r_bot_y = cy0 + 1380 * s - rh

    # 2 x 200 W PV panels side-by-side: 1340 along (2 x 670), 1320 across
    pw_single = 670 * s  # 134.0 px
    ph_panel = 1320 * s  # 264.0 px
    px1 = rx0 + 30 * s
    px2 = px1 + pw_single + 4.0
    py0 = cy0 + (ch - ph_panel) / 2.0

    # Rear enclosures (scaled to 1 mm = 0.20 px)
    box_x = px2 + pw_single + 12.0
    bw_255, bh_200 = 255 * s, 200 * s  # 51.0 x 40.0
    bw_150, bh_150 = 150 * s, 150 * s  # 30.0 x 30.0

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <marker id="arr-dim-e" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#1d4ed8"/>
    </marker>
    <marker id="arr-dim-s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 10 1.5 L 1 5 L 10 8.5 z" fill="#1d4ed8"/>
    </marker>
    <marker id="arr-green-e" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#047857"/>
    </marker>
    <marker id="arr-green-s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 10 1.5 L 1 5 L 10 8.5 z" fill="#047857"/>
    </marker>
    <marker id="arr-amber-e" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#b45309"/>
    </marker>
    <marker id="arr-amber-s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 10 1.5 L 1 5 L 10 8.5 z" fill="#b45309"/>
    </marker>
    <pattern id="pv-grid" width="16" height="16" patternUnits="userSpaceOnUse">
      <rect width="16" height="16" fill="#1e3a5f"/>
      <path d="M 16 0 L 0 0 0 16" fill="none" stroke="#3b6ea5" stroke-width="0.9"/>
    </pattern>
  </defs>

  <rect width="{W}" height="{H}" fill="#ffffff"/>

  <!-- Header -->
  <rect x="0" y="0" width="{W}" height="82" fill="#0f172a"/>
  <text x="36" y="37" font-family="DejaVu Sans, Arial, sans-serif" font-size="22" font-weight="700" fill="#ffffff">SOLTRIKE — BEMAC 68VM MECHANICAL INTEGRATION &amp; DIMENSIONAL ENVELOPE</text>
  <text x="36" y="63" font-family="DejaVu Sans, Arial, sans-serif" font-size="13" fill="#cbd5e1">Solar-First 4040 Roof-Rack Layout (Wind Turbine Standalone / Findings-Only) · Rev Dec 2026 · Scale Plan &amp; Side Elevation (Not a Drilling Template)</text>

  <!-- PANEL A: TOP PLAN VIEW -->
  <rect x="28" y="98" width="960" height="486" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="46" y="124" font-family="DejaVu Sans, Arial, sans-serif" font-size="14.5" font-weight="700" fill="#0f172a">A. TOP PLAN VIEW — ROOF CANOPY &amp; SOLAR-FIRST RACK LAYOUT (EXACT SCALE: 1 mm = 0.20 px)</text>

  <!-- Overall BEMAC 68VM chassis outline (3300 x 1440 mm) -->
  <rect x="{vx0:.1f}" y="{vy0:.1f}" width="{vw:.1f}" height="{vh:.1f}" rx="16" fill="#f1f5f9" stroke="#64748b" stroke-width="2" stroke-dasharray="8 5"/>
  <polygon points="{vx0+18:.1f},{vy0+vh/2:.1f} {vx0+40:.1f},{vy0+vh/2-12:.1f} {vx0+40:.1f},{vy0+vh/2+12:.1f}" fill="#475569"/>
  {multiline(vx0+114, vy0+vh/2, ["FRONT", "Driver / Steering", "(Stock BEMAC 68VM)"], size=11, fill="#475569", weight="700", line_h=15)}

  <!-- Usable canopy footprint (2134 x 1385 mm) -->
  <rect x="{cx0:.1f}" y="{cy0:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="4" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>

  <!-- 3 x 4040 rails -->
  <rect x="{rx0:.1f}" y="{r_top_y:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="#cbd5e1" stroke="#475569" stroke-width="1.2"/>
  <rect x="{rx0:.1f}" y="{r_mid_y:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="#cbd5e1" stroke="#475569" stroke-width="1.2"/>
  <rect x="{rx0:.1f}" y="{r_bot_y:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="#cbd5e1" stroke="#475569" stroke-width="1.2"/>

  <!-- 4 x Perimeter Clamps -->
  <rect x="{rx0+12:.1f}" y="{cy0-8:.1f}" width="24" height="12" fill="#059669" stroke="#065f46" stroke-width="1.2"/>
  <rect x="{rx0+rw-36:.1f}" y="{cy0-8:.1f}" width="24" height="12" fill="#059669" stroke="#065f46" stroke-width="1.2"/>
  <rect x="{rx0+12:.1f}" y="{cy0+ch-4:.1f}" width="24" height="12" fill="#059669" stroke="#065f46" stroke-width="1.2"/>
  <rect x="{rx0+rw-36:.1f}" y="{cy0+ch-4:.1f}" width="24" height="12" fill="#059669" stroke="#065f46" stroke-width="1.2"/>

  <!-- 2 x 200 W PV Panels -->
  <rect x="{px1:.1f}" y="{py0:.1f}" width="{pw_single:.1f}" height="{ph_panel:.1f}" fill="url(#pv-grid)" stroke="#0f172a" stroke-width="2"/>
  <rect x="{px2:.1f}" y="{py0:.1f}" width="{pw_single:.1f}" height="{ph_panel:.1f}" fill="url(#pv-grid)" stroke="#0f172a" stroke-width="2"/>
  <rect x="{px1+7:.1f}" y="{py0+ph_panel/2-28:.1f}" width="{pw_single-14:.1f}" height="56" rx="4" fill="#ffffff" fill-opacity="0.94" stroke="#0f172a" stroke-width="1"/>
  {multiline(px1+pw_single/2, py0+ph_panel/2, ["PV Panel 1 (200 W)", "1,320×670×30 mm", "10 kg · Series"], size=9.6, fill="#0f172a", weight="700", line_h=14)}
  <rect x="{px2+7:.1f}" y="{py0+ph_panel/2-28:.1f}" width="{pw_single-14:.1f}" height="56" rx="4" fill="#ffffff" fill-opacity="0.94" stroke="#0f172a" stroke-width="1"/>
  {multiline(px2+pw_single/2, py0+ph_panel/2, ["PV Panel 2 (200 W)", "1,320×670×30 mm", "10 kg · Series"], size=9.6, fill="#0f172a", weight="700", line_h=14)}

  <!-- Rear Free Canopy Zone & Enclosures -->
  <rect x="{px2+pw_single+4:.1f}" y="{cy0+4:.1f}" width="{cx0+cw-(px2+pw_single+8):.1f}" height="{ch-8:.1f}" fill="#ecfdf5" fill-opacity="0.5" stroke="#10b981" stroke-width="1.2" stroke-dasharray="5 4"/>

  <rect x="{box_x:.1f}" y="{cy0+22:.1f}" width="{bw_255:.1f}" height="{bh_200:.1f}" rx="3" fill="#dbeafe" stroke="#1e40af" stroke-width="1.8"/>
  {multiline(box_x+bw_255/2, cy0+22+bh_200/2, ["CPE", "255×200"], size=9.5, fill="#1e3a8a", weight="700", line_h=12)}

  <rect x="{box_x:.1f}" y="{r_mid_y-bh_200/2+4:.1f}" width="{bw_255:.1f}" height="{bh_200:.1f}" rx="3" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
  {multiline(box_x+bw_255/2, r_mid_y+4, ["PWR", "255×200"], size=9.5, fill="#92400e", weight="700", line_h=12)}

  <rect x="{box_x+bw_255+6:.1f}" y="{r_mid_y-11:.1f}" width="26" height="22" rx="2" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.5"/>
  <text x="{box_x+bw_255+19:.1f}" y="{r_mid_y+4:.1f}" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="8.5" font-weight="700" fill="#991b1b">ISO</text>

  <rect x="{box_x+8:.1f}" y="{r_bot_y-bh_150-12:.1f}" width="{bw_150:.1f}" height="{bh_150:.1f}" rx="3" fill="#fce7f3" stroke="#9d174d" stroke-width="1.5"/>
  {multiline(box_x+8+bw_150/2, r_bot_y-bh_150/2-12, ["FUSE", "150²"], size=8.2, fill="#831843", weight="700", line_h=10)}

  <polyline points="{box_x+bw_255/2:.1f},{cy0+22+bh_200:.1f} {box_x+bw_255/2:.1f},{r_mid_y-bh_200/2+4:.1f}" fill="none" stroke="#1e40af" stroke-width="1.8" stroke-dasharray="4 3"/>

  <!-- Top Plan Dimensions (zero overlaps!) -->
  {dim_h(cx0, cx0+cw, vy0-20, "Usable Canopy Length: 2,134 mm (Inspected)", color="#1d4ed8", label_dy=-8, size=11.5)}
  {dim_h(px1, px2+pw_single, vy0+vh+16, "2×200 W Panels: 1,340 mm", color="#047857", label_dy=15, size=10.5)}
  {dim_h(px2+pw_single+4, cx0+cw, vy0+vh+16, "Rear Zone: ~794 mm", color="#047857", label_dy=15, size=10.5)}
  {dim_h(vx0, vx0+vw, vy0+vh+48, "Overall BEMAC 68VM Length: 3,300 mm (Published)", color="#475569", label_dy=16, size=11)}
  {dim_v(vx0+vw+18, vy0, vy0+vh, ["1,440 mm", "Vehicle W"], color="#475569", label_dx=9, size=10.5)}
  {dim_v(vx0+vw+110, cy0, cy0+ch, ["1,385 mm", "Canopy W"], color="#1d4ed8", label_dx=9, size=10.5)}

  <!-- VAWT Omitted Callout Box neatly tucked bottom-right of Panel A -->
  <rect x="760" y="454" width="214" height="114" rx="4" fill="#fff7ed" stroke="#c2410c" stroke-width="1.5" stroke-dasharray="5 3"/>
  {multiline(867, 511, ["VAWT OMITTED FROM ROOF", "(~840 × 590 mm, unlabelled)", "Standalone bench findings only.", "Eliminates +26 mm overhang", "and cuts height/drag penalty."], size=10.2, fill="#9a3412", weight="700", line_h=15)}

  <!-- Top-view Legend Strip -->
  <rect x="46" y="544" width="700" height="28" rx="4" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>
  <rect x="56" y="553" width="13" height="10" fill="#059669"/><text x="74" y="562" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.2" fill="#0f172a">4× Clamps (70–73 mm jaw, no drilling)</text>
  <rect x="292" y="553" width="13" height="10" fill="#cbd5e1" stroke="#475569"/><text x="310" y="562" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.2" fill="#0f172a">3× 4040 Rails (~1,829 mm; span ~1,380)</text>
  <rect x="556" y="553" width="13" height="10" fill="#dbeafe" stroke="#1e40af"/><text x="574" y="562" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.2" fill="#0f172a">IP65 Boxes (CPE/PWR/Fuse)</text>

  <!-- PANEL B: SIDE ELEVATION VIEW -->
  <rect x="28" y="600" width="960" height="494" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="46" y="626" font-family="DejaVu Sans, Arial, sans-serif" font-size="14.5" font-weight="700" fill="#0f172a">B. SIDE ELEVATION — NON-INVASIVE CLAMP STACK, CABLE DROP &amp; UNDERSEAT BATTERY BOUNDARY</text>

  <!-- Ground Datum -->
  <line x1="60" y1="1014" x2="948" y2="1014" stroke="#334155" stroke-width="2.5"/>
  <text x="150" y="1032" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.5" fill="#64748b">Road / Ground Datum</text>

  <!-- BEMAC Silhouette shifted right for comfortable left dimension margin -->
  <circle cx="242" cy="976" r="38" fill="#334155" stroke="#0f172a" stroke-width="2.5"/>
  <circle cx="242" cy="976" r="16" fill="#cbd5e1"/>
  <circle cx="692" cy="976" r="38" fill="#334155" stroke="#0f172a" stroke-width="2.5"/>
  <circle cx="692" cy="976" r="16" fill="#cbd5e1"/>

  <path d="M 182 970 L 182 889 L 254 829 L 298 829 L 298 970 L 764 970 L 764 872 L 738 872 L 738 970 Z" fill="#e2e8f0" stroke="#334155" stroke-width="2"/>
  <rect x="298" y="872" width="440" height="98" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>

  <!-- Underseat Traction Battery -->
  <rect x="434" y="892" width="242" height="64" rx="4" fill="#fef9c3" stroke="#a16207" stroke-width="2"/>
  {multiline(555, 924, ["BEMAC Traction Pack (Underseat)", "4× Toshiba SCiB 27.6V/40Ah (2S2P)", "55.2 V · 80 Ah · 4,416 Wh · 325 A Fuse"], size=10.2, fill="#713f12", weight="700", line_h=14)}

  <!-- Canopy Pillars & Roof (stock roof top y=732) -->
  <line x1="306" y1="872" x2="334" y2="740" stroke="#475569" stroke-width="6"/>
  <line x1="528" y1="872" x2="528" y2="740" stroke="#475569" stroke-width="5"/>
  <line x1="730" y1="872" x2="730" y2="740" stroke="#475569" stroke-width="6"/>
  <rect x="326" y="730" width="414" height="14" rx="3" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/>

  <!-- Lid Tamper Switch (drawn above cabin open space, zero pillar crossing!) -->
  <rect x="418" y="886" width="16" height="12" fill="#dc2626" stroke="#7f1d1d" stroke-width="1.2"/>
  <polyline points="426,886 426,834" fill="none" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4 3"/>
  <rect x="342" y="790" width="168" height="44" rx="3" fill="#fef2f2" stroke="#dc2626" stroke-width="1.3"/>
  {multiline(426, 812, ["KW11-3Z Lid Switch", "(Bracket coords: TBD)"], size=10, fill="#991b1b", weight="700", line_h=14)}

  <!-- Clamps + 4040 Rail + Panels + Rear IP65 Box -->
  <rect x="348" y="722" width="22" height="22" fill="#059669" stroke="#065f46" stroke-width="1.4"/>
  <rect x="694" y="722" width="22" height="22" fill="#059669" stroke="#065f46" stroke-width="1.4"/>
  <rect x="342" y="710" width="380" height="12" fill="#94a3b8" stroke="#334155" stroke-width="1.5"/>
  <rect x="352" y="699" width="260" height="11" fill="#1e3a5f" stroke="#0f172a" stroke-width="1.6"/>
  <rect x="622" y="676" width="90" height="34" rx="2" fill="#dbeafe" stroke="#1e40af" stroke-width="1.8"/>
  {multiline(667, 693, ["CPE / PWR", "120 mm H"], size=9.5, fill="#1e3a8a", weight="700", line_h=12)}

  <!-- Orthogonal Protected Pillar Conduit Drop -->
  <polyline points="712,693 748,693 748,924 676,924" fill="none" stroke="#b45309" stroke-width="2.4" stroke-dasharray="6 3"/>
  <rect x="764" y="786" width="208" height="76" rx="4" fill="#fffbeb" stroke="#b45309" stroke-width="1.4"/>
  {multiline(868, 824, ["Protected Pillar Conduit Drop", "Charge + Sense + Switch Loom", "Removable Conn. (No VCU Bypass)", "Exact Drop Length: TBD on BEMAC"], size=9.8, fill="#92400e", weight="700", line_h=15)}

  <!-- Side Elevation Dimensions (all cleanly inside Panel B!) -->
  {dim_v(144, 730, 1014, ["1,820 mm", "Stock H"], color="#475569", label_dx=-10, anchor="end", size=10.5)}
  {dim_v(818, 676, 730, ["+Rack / Box", "Measure for LTO"], color="#b45309", label_dx=10, anchor="start", size=10.2)}
  {dim_h(242, 692, 1058, "Wheelbase: 2,450 mm (Published) · Ground Clearance: 170 mm", color="#475569", label_dy=-8, size=11)}

  <!-- Clamp / Air Gap Callout -->
  <polyline points="359,722 359,668 256,668" fill="none" stroke="#059669" stroke-width="1.5"/>
  <rect x="46" y="648" width="210" height="42" rx="3" fill="#ecfdf5" stroke="#059669" stroke-width="1.3"/>
  {multiline(151, 669, ["Perimeter Clamp (70–73 mm)", "+ 4040 Rail (40 mm Air Gap)"], size=10.2, fill="#065f46", weight="700", line_h=14)}

  <!-- PANEL C: RIGHT COLUMN REGISTER (EXACT TOP-DOWN SPACING — ZERO OVERLAPS!) -->
  <rect x="1006" y="98" width="566" height="996" rx="6" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
  <rect x="1006" y="98" width="566" height="40" rx="6" fill="#0f172a"/>
  <text x="1024" y="123" font-family="DejaVu Sans, Arial, sans-serif" font-size="14" font-weight="700" fill="#ffffff">C. VERIFIED MEASUREMENTS, MASS &amp; LTO PRE-FIT REGISTER</text>

  <!-- Section 1 -->
  <rect x="1022" y="152" width="534" height="26" fill="#e0f2fe"/>
  <text x="1032" y="170" font-family="DejaVu Sans, Arial, sans-serif" font-size="11.8" font-weight="700" fill="#0369a1">1. BEMAC 68VM — PUBLISHED &amp; INSPECTED (CONFIRMED)</text>
  {left_list(1032, 196, [
      "• Overall L × W × H:  3,300 × 1,440 × 1,820 mm",
      "• Wheelbase / Tread / Clearance:  2,450 / 1,240 / 170 mm",
      "• Stock Weight / Capacity:  530 kg net · 915 kg gross · 6+D",
      "• Motor / Range:  5 kW AC · 50 kph max · 60 km @ 20 kph",
      "• Usable Canopy Footprint:  2,134 mm (L) × 1,385 mm (W)",
      "• Perimeter Clamp-Fit Jaw:  70–73 mm (all-in-one body; custom J-clamp)",
      "• Traction Pack (Inspected):  4× Toshiba SCiB 27.6V/40Ah",
      "  (2S2P = 55.2 V · 80 Ah · 4,416 Wh; 325 A main fuse)"
  ], size=11.2, line_h=17.5)}

  <!-- Section 2 -->
  <rect x="1022" y="344" width="534" height="26" fill="#dcfce7"/>
  <text x="1032" y="362" font-family="DejaVu Sans, Arial, sans-serif" font-size="11.8" font-weight="700" fill="#15803d">2. SOLAR-FIRST HARDWARE ENVELOPE (OWNED / DRY-FIT)</text>
  {left_list(1032, 388, [
      "• 2× 200 W PV Panels (Series):  1,320 × 670 × 30 mm each",
      "  Combined side-by-side:  1,320 (W) × 1,340 (L) mm · 20 kg",
      "• Remaining Canopy Length (No VAWT):  ~794 mm free rear",
      "• 3× 4040 T-Slot Rails:  40 × 40 mm · 1,829 mm (6 ft) owned",
      "  Outer span ~1,380 mm · Rail 1→2 ~700 mm · Box zone 420 mm",
      "• CPE IP65 Box:  255 × 200 × 120 mm (left rail, GPS sky-up)",
      "• Power IP65 Box:  255 × 200 × 120 mm (middle rail)",
      "• Main Fuse Box:  150 × 150 × 70 mm · CNLONQ external",
      "• Alpha Test Battery (Off-Vehicle Only):  48 V / 10 Ah 13S",
      "  (240 × 75 × 70 mm + ~10 mm DALY BMS; not BEMAC pack)"
  ], size=11.2, line_h=17.2)}

  <!-- Section 3 -->
  <rect x="1022" y="572" width="534" height="26" fill="#ffedd5"/>
  <text x="1032" y="590" font-family="DejaVu Sans, Arial, sans-serif" font-size="11.8" font-weight="700" fill="#c2410c">3. MICRO-VAWT STATUS (OPTIONAL / FINDINGS-ONLY)</text>
  {left_list(1032, 616, [
      "• Reported size: ~840 mm wide × 590 mm high (unlabelled).",
      "• End-to-end roof fit required 2,160 mm (+26 mm overhang).",
      "• Omitting rooftop VAWT removes overhang, lowers height &",
      "  aerodynamic drag, and keeps wind as standalone Ch. 4 data."
  ], size=11.2, fill="#7c2d12", line_h=17.5)}

  <!-- Section 4 -->
  <rect x="1022" y="694" width="534" height="26" fill="#fef3c7"/>
  <text x="1032" y="712" font-family="DejaVu Sans, Arial, sans-serif" font-size="11.8" font-weight="700" fill="#92400e">4. MEASURE ON ACTUAL BEMAC BEFORE BETA &amp; LTO FILING</text>
  {left_list(1032, 738, [
      "□ Exact total retrofitted mass on scale (panels + rails +",
      "  clamps + boxes + wiring) vs. canopy load rating (kg).",
      "□ Exact overall installed height (1,820 mm + clamp/rail +",
      "  highest rear enclosure lip) for LTO compliance check.",
      "□ Exact underside flange depth at all 4 clamp stations.",
      "□ Exact underseat battery compartment L × W × H (mm) and",
      "  KW11-3Z lid tamper switch bracket mounting point.",
      "□ Exact rear-pillar cable drop route & harness length (mm).",
      "□ Panel edge thickness recheck (30 mm spec vs. 27 mm).",
      "□ OEM / Motorpool technician sign-off on charging interface."
  ], size=11.0, fill="#78350f", line_h=17.0)}

  <!-- Footer Box -->
  <rect x="1022" y="924" width="534" height="154" rx="4" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.2"/>
  {left_list(1034, 946, [
      "ENGINEERING & GOVERNANCE BOUNDARIES:",
      "• Zero drilling, zero welding, zero factory-harness cuts.",
      "• Alpha Testing uses the isolated 48 V / 10 Ah pack off-vehicle.",
      "• Beta Testing requires signed Manila Motorpool permission,",
      "  property-damage waiver, and approved BEMAC charge limits.",
      "• LTO consultation follows physical BEMAC dry-fit measurement.",
      "• Sources: before.pdf (pp. 47, 52, 145–148, 156–158) & dry-fit-basis.json."
  ], size=10.8, fill="#334155", line_h=18.0, first_bold=True)}
</svg>'''


def box(x: float, y: float, w: float, h: float, lines: list[str], fill: str = "#ffffff",
        stroke: str = "#0f172a", text_fill: str = "#0f172a", title_lines: int = 1,
        dashed: bool = False, size: float = 11.5) -> str:
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    parts = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.8"{dash}/>']
    line_h = 15.5
    start_y = y + h / 2.0 - ((len(lines) - 1) * line_h) / 2.0 + 4.0
    for i, line in enumerate(lines):
        wt = "700" if i < title_lines else "400"
        sz = size if i < title_lines else size - 1.0
        parts.append(
            f'<text x="{x+w/2:.1f}" y="{start_y + i*line_h:.1f}" text-anchor="middle" '
            f'font-family="DejaVu Sans, Arial, sans-serif" font-size="{sz:.1f}" font-weight="{wt}" fill="{text_fill}">{esc(line)}</text>'
        )
    return "".join(parts)


def wire(pts: list[tuple[float, float]], color: str = "#0f172a", width: float = 2.2,
         dashed: bool = False, end_arrow: str = "", start_arrow: str = "") -> str:
    pstr = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    me = f' marker-end="url(#{end_arrow})"' if end_arrow else ""
    ms = f' marker-start="url(#{start_arrow})"' if start_arrow else ""
    return f'<polyline points="{pstr}" fill="none" stroke="{color}" stroke-width="{width}"{dash}{ms}{me}/>'


def build_electrical_svg() -> str:
    W, H = 1600, 1060
    parts = [f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <marker id="arr-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#b91c1c"/>
    </marker>
    <marker id="arr-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#b45309"/>
    </marker>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#1d4ed8"/>
    </marker>
    <marker id="arr-blue-s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 10 1.5 L 1 5 L 10 8.5 z" fill="#1d4ed8"/>
    </marker>
    <marker id="arr-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#047857"/>
    </marker>
    <marker id="arr-green-s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 10 1.5 L 1 5 L 10 8.5 z" fill="#047857"/>
    </marker>
    <marker id="arr-slate" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#475569"/>
    </marker>
  </defs>

  <rect width="{W}" height="{H}" fill="#ffffff"/>

  <!-- Header -->
  <rect x="0" y="0" width="{W}" height="82" fill="#0f172a"/>
  <text x="36" y="37" font-family="DejaVu Sans, Arial, sans-serif" font-size="22" font-weight="700" fill="#ffffff">SOLTRIKE — UPDATED ELECTRICAL, PROTECTION, SENSING &amp; IOT ARCHITECTURE (BEMAC / ALPHA)</text>
  <text x="36" y="63" font-family="DejaVu Sans, Arial, sans-serif" font-size="13" fill="#cbd5e1">Left-to-Right Orthogonal System Block Diagram · Solar-First Active Path · Wind Isolated (Findings-Only) · YHDC HSTS016L-100A Split-Core DC Hall Sensor</text>

  <!-- ZONE 1 -->
  <rect x="28" y="98" width="1544" height="202" rx="6" fill="#fef2f2" fill-opacity="0.45" stroke="#fca5a5" stroke-width="1.5"/>
  <text x="44" y="122" font-family="DejaVu Sans, Arial, sans-serif" font-size="13" font-weight="700" fill="#991b1b">1. PRIMARY ACTIVE SOLAR HARVESTING &amp; PROTECTED BATTERY CHARGING PATH (HIGH-VOLTAGE DC BUS: 48–60 VDC)</text>
''']

    y1, h1 = 142, 114
    parts.append(box(44, y1, 200, h1, [
        "2× 200 W PV Panels",
        "Series: 400 Wp Nameplate",
        "Vmp 39.38 V · Voc 48.16 V",
        "Isc 10.72 A · Factory MC4"
    ], fill="#ffffff", stroke="#b91c1c"))

    parts.append(box(282, y1, 185, h1, [
        "PV DC Protection",
        "TOMZN 16 A / 500 VDC",
        "Cut Factory MC4 Cable",
        "+ 12 mm Bootlace Ferrules"
    ], fill="#ffffff", stroke="#b91c1c"))

    parts.append(box(505, y1, 210, h1, [
        "MPT-7210A Boost MPPT",
        "Alpha: 54.6 V / 2.0 A Cap",
        "Beta: OEM-Approved Limit",
        "PV-Wake Setup, Output OFF"
    ], fill="#ffffff", stroke="#b91c1c"))

    parts.append(box(753, y1, 185, h1, [
        "Output Isolation",
        "CNLONQ 40 A Isolator",
        "10–12 AWG Ferruled",
        "External Manual Cutoff"
    ], fill="#ffffff", stroke="#b91c1c"))

    parts.append(box(976, y1, 222, h1, [
        "Solar Branch Metering",
        "50 A / 75 mV Shunt (Ring Lugs)",
        "PZEM-017 (≥60 VDC Fused VB+)",
        "Sense M3/M4 Lugs (22 AWG)"
    ], fill="#ffffff", stroke="#b91c1c"))

    parts.append(box(1236, y1, 318, h1, [
        "Protected Battery Bus & Main Fuse",
        "Alpha: 13S 48 V / 10 Ah (480 Wh) + 15 A Fuse",
        "Beta: BEMAC 55.2 V / 80 Ah (4,416 Wh) SCiB",
        "OEM/BMS-Supervised Only · No VCU Bypass"
    ], fill="#fffbeb", stroke="#b45309", text_fill="#78350f"))

    ym1 = y1 + h1 / 2.0
    parts.append(wire([(244, ym1), (282, ym1)], color="#b91c1c", width=2.6, end_arrow="arr-red"))
    parts.append(wire([(467, ym1), (505, ym1)], color="#b91c1c", width=2.6, end_arrow="arr-red"))
    parts.append(wire([(715, ym1), (753, ym1)], color="#b91c1c", width=2.6, end_arrow="arr-red"))
    parts.append(wire([(938, ym1), (976, ym1)], color="#b91c1c", width=2.6, end_arrow="arr-red"))
    parts.append(wire([(1198, ym1), (1236, ym1)], color="#b91c1c", width=2.6, end_arrow="arr-red"))

    parts.append('<text x="44" y="284" font-family="DejaVu Sans, Arial, sans-serif" font-size="11" fill="#7f1d1d">Note: Replaces old Slide 33 mislabelled solar protection box. Removable charging connector (XT60/SB50) isolates load/source before disconnecting.</text>')

    # Continuation tag [BUS-A]
    parts.append(wire([(1395, y1 + h1), (1395, 266)], color="#b45309", width=2.4))
    parts.append('<rect x="1322" y="266" width="146" height="24" rx="12" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>')
    parts.append('<text x="1395" y="282" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#92400e">TO CPE BUS [BUS-A]</text>')

    # ZONE 2
    parts.append('''
  <rect x="28" y="314" width="1544" height="118" rx="6" fill="#fff7ed" stroke="#fb923c" stroke-width="1.5" stroke-dasharray="7 4"/>
  <text x="44" y="338" font-family="DejaVu Sans, Arial, sans-serif" font-size="13" font-weight="700" fill="#9a3412">2. OPTIONAL MICRO-WIND BRANCH — ISOLATED FROM VEHICLE BATTERY (STANDALONE EMPIRICAL FINDINGS ONLY)</text>
''')
    y2, h2 = 350, 68
    ym2 = y2 + h2 / 2.0
    parts.append(box(44, y2, 260, h2, [
        "Purchased 3-Phase Micro-VAWT",
        "Unlabelled 12/24 V (Listed 300/400 W)"
    ], fill="#ffffff", stroke="#c2410c", text_fill="#7c2d12", dashed=True))
    parts.append(box(360, y2, 300, h2, [
        "Standalone Triage & Rectification",
        "Stator Ω → No-Load AC → 3-Ph Bridge / Ctrl"
    ], fill="#ffffff", stroke="#c2410c", text_fill="#7c2d12", dashed=True))
    parts.append(box(716, y2, 310, h2, [
        "Standalone Bench Load Evaluation",
        "Measured Loaded V, R, P = V²/R (No 48 V Pack)"
    ], fill="#ffffff", stroke="#c2410c", text_fill="#7c2d12", dashed=True))
    parts.append(box(1082, y2, 472, h2, [
        "NO DIRECT CONNECTION TO 48 V / 55.2 V BUS",
        "Ch. 4 Empirical Feasibility + Drag Penalty Analysis Only"
    ], fill="#ffedd5", stroke="#c2410c", text_fill="#9a3412", dashed=True))
    parts.append(wire([(304, ym2), (360, ym2)], color="#475569", width=2.0, dashed=True, end_arrow="arr-slate"))
    parts.append(wire([(660, ym2), (716, ym2)], color="#475569", width=2.0, dashed=True, end_arrow="arr-slate"))
    parts.append(wire([(1026, ym2), (1082, ym2)], color="#475569", width=2.0, dashed=True, end_arrow="arr-slate"))

    # ZONE 3 (shifted slightly taller to give spacious top rail for zero-crossing 12 V branch!)
    parts.append('''
  <rect x="28" y="446" width="1544" height="528" rx="6" fill="#eff6ff" fill-opacity="0.45" stroke="#93c5fd" stroke-width="1.5"/>
  <text x="44" y="470" font-family="DejaVu Sans, Arial, sans-serif" font-size="13" font-weight="700" fill="#1e3a8a">3. CPE POWER DISTRIBUTION, CONDITIONED SENSING, EDGE ANTI-TAMPER FSM &amp; PERMANENT CLOUD IOT</text>
''')

    # Power row sits at y=508, h=86 -> clean corridor above it at y=490 for 12 V branch to Alarm (ZERO wire crossings!)
    y3p, h3p = 508, 86
    ym3p = y3p + h3p / 2.0
    parts.append('<rect x="44" y="538" width="144" height="26" rx="13" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>')
    parts.append('<text x="116" y="555" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#92400e">FROM [BUS-A]</text>')

    parts.append(box(224, y3p, 214, h3p, [
        "CPE Supply Stage",
        "≥60 VDC Branch Fuse (F1)",
        "48–75 V → 12.0 V Buck",
        "+ 5 A 12 V Fuse (W3/W4)"
    ], fill="#fffbeb", stroke="#b45309", text_fill="#78350f"))

    parts.append(box(488, y3p, 224, h3p, [
        "5 V Logic Supply & Excl.",
        "HCW-P715 (12 V → 5.0 V)",
        "Removable USB-vs-HCW",
        "Jumper (Never Join 5 V)"
    ], fill="#fffbeb", stroke="#b45309", text_fill="#78350f"))

    parts.append(box(768, y3p, 240, h3p, [
        "12 V Alarm Branch (Fused)",
        "2 A Fuse → F5305S MOSFET",
        "GPIO27 (Temp GPIO26)",
        "Reset-Safe OFF Verified"
    ], fill="#fef2f2", stroke="#b91c1c", text_fill="#7f1d1d"))

    parts.append(box(1064, y3p, 200, h3p, [
        "12 V Active Siren",
        "5 s Bounded Pulse",
        "Local Audio Warning"
    ], fill="#fef2f2", stroke="#b91c1c", text_fill="#7f1d1d"))

    parts.append(box(1312, y3p, 242, h3p, [
        "2nd Battery / USB Port Scope",
        "2nd Pack: Non-Feasible (₱50k Cap)",
        "12 V Aux / 5 V USB: Feasibility Only",
        "Documented for DP1 Panel & EE"
    ], fill="#f8fafc", stroke="#64748b", text_fill="#334155", dashed=True))

    # Zero-crossing power wires in Row 1!
    parts.append(wire([(188, ym3p), (224, ym3p)], color="#b45309", width=2.4, end_arrow="arr-amber"))
    parts.append(wire([(438, ym3p), (488, ym3p)], color="#b45309", width=2.4, end_arrow="arr-amber"))
    # Branch UP over HCW-P715 at y=490 -> straight down into top of 12 V Alarm Branch (ZERO crossings!)
    parts.append(wire([(463, ym3p), (463, 490), (888, 490), (888, y3p)], color="#b45309", width=2.2, end_arrow="arr-amber"))
    parts.append('<circle cx="463" cy="551" r="4" fill="#b45309"/>')
    parts.append('<text x="676" y="485" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="10" font-weight="700" fill="#92400e">12 V Protected Feed (W3/W4)</text>')
    parts.append(wire([(1008, ym3p), (1064, ym3p)], color="#b91c1c", width=2.4, end_arrow="arr-red"))

    # Lower Block: Sensors (left), ESP32 (center), LTE -> Cloud -> PWA (right)
    sx, sw = 44, 336
    parts.append(box(sx, 636, sw, 68, [
        "Solar Metering: PZEM-017 → MAX3485",
        "RS485 UART1 (GPIO16 RX / GPIO17 TX · 5 V Comm)"
    ], fill="#ffffff", stroke="#1d4ed8", text_fill="#1e3a8a"))

    parts.append(box(sx, 718, sw, 78, [
        "Net Battery Current: YHDC HSTS016L-100A",
        "Φ16mm Split-Core (+5V, 2.5±0.625V) → 2×10kΩ → A1",
        "I²C (GPIO21/22) · 5-Turn Alpha / 1-Turn BEMAC"
    ], fill="#f0fdf4", stroke="#15803d", text_fill="#14532d"))

    parts.append(box(sx, 810, sw, 68, [
        "Motion + Tamper: MPU6500 (0x68/0x70) + KW11",
        "I²C (GPIO21/22) + Switches (GPIO25 Lid / GPIO26 Mnt)"
    ], fill="#ffffff", stroke="#1d4ed8", text_fill="#1e3a8a"))

    parts.append(box(sx, 892, sw, 64, [
        "Location: NEO-6M GPS Receiver",
        "9600-baud Soft-RX (GPIO32) · Sky-Facing Enclosure"
    ], fill="#ffffff", stroke="#1d4ed8", text_fill="#1e3a8a"))

    ex, ey, ew, eh = 462, 656, 282, 276
    parts.append(box(ex, ey, ew, eh, [
        "ESP32-WROOM-32D (CPE Core)",
        "Firmware 2.0.20 (/off-fix/mem)",
        "──────────────────────────",
        "• Non-Blocking Local 3-State FSM:",
        "  DISARMED / ARMED / TRIGGERED",
        "• Quality-Gated Telemetry (Boot ID,",
        "  Monotonic Seq, Device/Receipt Time)",
        "• Uncalibrated Channels Stay NULL",
        "• Local Offline Buffer & Watchdog",
        "• USB Service Console (115200 baud)"
    ], fill="#dbeafe", stroke="#1e40af", text_fill="#0f172a", title_lines=2, size=12))

    # 5 V Logic Power vertical drop cleanly into ESP32 top (ZERO crossings!)
    parts.append(wire([(600, y3p + h3p), (600, ey)], color="#b45309", width=2.2, end_arrow="arr-amber"))
    parts.append('<text x="610" y="630" font-family="DejaVu Sans, Arial, sans-serif" font-size="10" font-weight="700" fill="#92400e">5 V Selected</text>')

    # ALARM CTRL cleanly from ESP32 top-right up to F5305S MOSFET bottom (ZERO crossings!)
    parts.append(wire([(706, ey), (706, 626), (888, 626), (888, y3p + h3p)], color="#1d4ed8", width=2.0, end_arrow="arr-blue"))
    parts.append('<text x="798" y="620" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="10" font-weight="700" fill="#1d4ed8">ALARM CTRL (GPIO27/26)</text>')

    # Sensor orthogonal wires into ESP32 left
    parts.append(wire([(sx + sw, 670), (438, 670), (438, 700), (ex, 700)], color="#1d4ed8", width=2.0, end_arrow="arr-blue"))
    parts.append(wire([(sx + sw, 757), (424, 757), (424, 762), (ex, 762)], color="#1d4ed8", width=2.0, end_arrow="arr-blue"))
    parts.append(wire([(sx + sw, 844), (424, 844), (424, 836), (ex, 836)], color="#1d4ed8", width=2.0, end_arrow="arr-blue"))
    parts.append(wire([(sx + sw, 924), (438, 924), (438, 896), (ex, 896)], color="#1d4ed8", width=2.0, end_arrow="arr-blue"))

    # LTE -> Cloud -> PWA
    parts.append(box(806, 706, 212, 168, [
        "SIMCom A7670E LTE",
        "(CAT1 V1.02 Carrier)",
        "UART2 (GPIO13/14)",
        "PPP / Verified HTTPS TLS",
        "Upstream Telemetry +",
        "Opt-In Command Downlink"
    ], fill="#ffffff", stroke="#047857", text_fill="#065f46", title_lines=2))

    parts.append(box(1072, 692, 218, 196, [
        "Permanent Cloud Backend",
        "Railway (Node 24 / Express)",
        "+ Supabase PostgreSQL/RLS",
        "─────────────────────",
        "• Auth / Role / TODA Scope",
        "• Coulomb SOC, TTE & Charge Status",
        "• Critical Low-Battery Alerts",
        "• SOP 4.1–4.5 & Clock-Synced Latency",
        "• Signed Command Queue"
    ], fill="#ecfdf5", stroke="#047857", text_fill="#064e3b", title_lines=2))

    parts.append(box(1344, 692, 210, 196, [
        "SOLTRIKE Web App / PWA",
        "(Next.js 16 / React 19)",
        "─────────────────────",
        "• Manila Driver Dashboard",
        "• Manila TODA Fleet Map",
        "• Engineer CPE Lab & Logs",
        "• Remote ARM/DISARM/Siren",
        "• Validated vs. Raw Badges"
    ], fill="#ffffff", stroke="#047857", text_fill="#065f46", title_lines=2))

    parts.append(wire([(ex + ew, 790), (806, 790)], color="#1d4ed8", width=2.2, start_arrow="arr-blue-s", end_arrow="arr-blue"))
    parts.append(wire([(1018, 790), (1072, 790)], color="#047857", width=2.4, start_arrow="arr-green-s", end_arrow="arr-green"))
    parts.append(wire([(1290, 790), (1344, 790)], color="#047857", width=2.4, start_arrow="arr-green-s", end_arrow="arr-green"))
    parts.append('<text x="1045" y="776" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="9.5" font-weight="700" fill="#047857">HTTPS</text>')
    parts.append('<text x="1317" y="776" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="9.5" font-weight="700" fill="#047857">API/SSE</text>')

    # Legend Bar (clean spacing, zero collision!)
    parts.append('''
  <rect x="28" y="986" width="1544" height="58" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="46" y="1008" font-family="DejaVu Sans, Arial, sans-serif" font-size="11.2" font-weight="700" fill="#0f172a">LEGEND &amp; SAFETY BOUNDARIES:</text>
  <line x1="274" y1="1004" x2="310" y2="1004" stroke="#b91c1c" stroke-width="2.6"/><text x="318" y="1008" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.8" fill="#0f172a">High-Voltage DC Power (48–60 V)</text>
  <line x1="530" y1="1004" x2="566" y2="1004" stroke="#b45309" stroke-width="2.4"/><text x="574" y="1008" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.8" fill="#0f172a">Regulated 12 V / 5 V Power</text>
  <line x1="752" y1="1004" x2="788" y2="1004" stroke="#1d4ed8" stroke-width="2.2"/><text x="796" y="1008" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.8" fill="#0f172a">Digital / Analog Signals &amp; Control</text>
  <line x1="1014" y1="1004" x2="1050" y2="1004" stroke="#047857" stroke-width="2.4"/><text x="1058" y="1008" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.8" fill="#0f172a">Authenticated LTE / HTTPS / PWA</text>
  <line x1="1282" y1="1004" x2="1318" y2="1004" stroke="#64748b" stroke-width="2" stroke-dasharray="6 4"/><text x="1326" y="1008" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.8" fill="#0f172a">Isolated / Pending Verification</text>
  <text x="46" y="1030" font-family="DejaVu Sans, Arial, sans-serif" font-size="10.5" fill="#475569">Functional architecture diagram only — does not substitute for final conductor/fuse sizing, KiCad ERC/DRC, or physical calibration acceptance. PZEM comm 5 V stays isolated from shunt measurement returns.</text>
</svg>''')
    return "".join(parts)


def main() -> None:
    mech_svg = OUT_DIR / "BEMAC_68VM_MECHANICAL_INTEGRATION.svg"
    elec_svg = OUT_DIR / "BEMAC_68VM_ELECTRICAL_SYSTEM_ARCHITECTURE.svg"
    mech_svg.write_text(build_mechanical_svg(), encoding="utf-8")
    elec_svg.write_text(build_electrical_svg(), encoding="utf-8")
    print(f"Wrote {mech_svg}")
    print(f"Wrote {elec_svg}")


if __name__ == "__main__":
    main()
