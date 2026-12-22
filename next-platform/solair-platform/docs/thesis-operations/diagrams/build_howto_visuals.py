#!/usr/bin/env python3
"""Generate 4 IKEA-clean, airy, low-text hardware instructional illustrations (SVG -> 2x PNG)."""
from pathlib import Path
import math

ROOT = Path(__file__).resolve().parents[3]  # next-platform/solair-platform
OUT_DIR = ROOT / "public" / "ops-visuals"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def txt(x: float, y: float, s: str, size: float = 14, fill: str = "#0f172a",
        weight: str = "400", anchor: str = "middle") -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
        f'font-family="DejaVu Sans, Arial, Helvetica, sans-serif" '
        f'font-size="{size:.1f}" font-weight="{weight}" fill="{fill}">{esc(s)}</text>'
    )


def mtxt(x: float, y: float, lines: list[str], size: float = 13, fill: str = "#0f172a",
         weight: str = "400", anchor: str = "middle", lh: float = 19.0) -> str:
    sy = y - ((len(lines) - 1) * lh) / 2.0 + size * 0.35
    out = [
        f'<text x="{x:.1f}" y="{sy:.1f}" text-anchor="{anchor}" '
        f'font-family="DejaVu Sans, Arial, Helvetica, sans-serif" '
        f'font-size="{size:.1f}" font-weight="{weight}" fill="{fill}">'
    ]
    for i, line in enumerate(lines):
        dy = "0" if i == 0 else f"{lh:.1f}"
        out.append(f'<tspan x="{x:.1f}" dy="{dy}">{esc(line)}</tspan>')
    out.append("</text>")
    return "".join(out)


COMMON_DEFS = '''
  <defs>
    <linearGradient id="g-metal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#94a3b8"/>
      <stop offset="35%" stop-color="#f8fafc"/>
      <stop offset="70%" stop-color="#cbd5e1"/>
      <stop offset="100%" stop-color="#64748b"/>
    </linearGradient>
    <linearGradient id="g-metal-v" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#94a3b8"/>
      <stop offset="35%" stop-color="#f8fafc"/>
      <stop offset="70%" stop-color="#cbd5e1"/>
      <stop offset="100%" stop-color="#475569"/>
    </linearGradient>
    <linearGradient id="g-copper" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#9a3412"/>
      <stop offset="35%" stop-color="#fb923c"/>
      <stop offset="70%" stop-color="#ea580c"/>
      <stop offset="100%" stop-color="#7c2d12"/>
    </linearGradient>
    <linearGradient id="g-brass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#a16207"/>
      <stop offset="30%" stop-color="#fde047"/>
      <stop offset="70%" stop-color="#eab308"/>
      <stop offset="100%" stop-color="#854d0e"/>
    </linearGradient>
    <linearGradient id="g-red" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#991b1b"/>
      <stop offset="35%" stop-color="#ef4444"/>
      <stop offset="100%" stop-color="#7f1d1d"/>
    </linearGradient>
    <linearGradient id="g-blk" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1e293b"/>
      <stop offset="35%" stop-color="#475569"/>
      <stop offset="100%" stop-color="#020617"/>
    </linearGradient>
    <linearGradient id="g-dmm" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#facc15"/>
      <stop offset="100%" stop-color="#eab308"/>
    </linearGradient>
    <linearGradient id="g-breaker" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#e2e8f0"/>
      <stop offset="20%" stop-color="#ffffff"/>
      <stop offset="85%" stop-color="#f1f5f9"/>
      <stop offset="100%" stop-color="#cbd5e1"/>
    </linearGradient>
    <filter id="sh" x="-10%" y="-10%" width="125%" height="125%">
      <feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.12"/>
    </filter>
    <marker id="arr-dark" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#475569"/>
    </marker>
    <marker id="arr-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#15803d"/>
    </marker>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#2563eb"/>
    </marker>
  </defs>
'''


def draw_dmm(x: float, y: float, w: float, h: float, reading: str, dial_label: str, dial_angle: float = -45) -> str:
    cx = x + w / 2.0
    dy = y + h * 0.56
    r = w * 0.25
    rad = math.radians(dial_angle)
    px = cx + math.cos(rad) * (r - 5)
    py = dy + math.sin(rad) * (r - 5)
    return f'''
    <g filter="url(#sh)">
      <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="12" fill="url(#g-dmm)" stroke="#a16207" stroke-width="2"/>
      <rect x="{x+10:.1f}" y="{y+12:.1f}" width="{w-20:.1f}" height="{h*0.26:.1f}" rx="5" fill="#d9e7cb" stroke="#475569" stroke-width="1.8"/>
      <text x="{cx:.1f}" y="{y+12+h*0.18:.1f}" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" font-size="21" font-weight="700" fill="#0f172a">{esc(reading)}</text>
      <circle cx="{cx:.1f}" cy="{dy:.1f}" r="{r:.1f}" fill="#fef08a" stroke="#713f12" stroke-width="1.8"/>
      <circle cx="{cx:.1f}" cy="{dy:.1f}" r="{r*0.72:.1f}" fill="#ca8a04" stroke="#713f12" stroke-width="1.4"/>
      <line x1="{cx:.1f}" y1="{dy:.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="#0f172a" stroke-width="4" stroke-linecap="round"/>
      <text x="{cx:.1f}" y="{dy+r+16:.1f}" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="11.5" font-weight="700" fill="#713f12">{esc(dial_label)}</text>
      <circle cx="{x+w*0.28:.1f}" cy="{y+h-18:.1f}" r="7" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>
      <circle cx="{x+w*0.56:.1f}" cy="{y+h-18:.1f}" r="7" fill="#dc2626" stroke="#7f1d1d" stroke-width="1.5"/>
      <circle cx="{x+w*0.80:.1f}" cy="{y+h-18:.1f}" r="7" fill="#334155" stroke="#0f172a" stroke-width="1.5"/>
      <text x="{x+w*0.28:.1f}" y="{y+h-29:.1f}" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="8.5" font-weight="700" fill="#0f172a">COM</text>
      <text x="{x+w*0.56:.1f}" y="{y+h-29:.1f}" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="8.5" font-weight="700" fill="#991b1b">VΩmA</text>
      <text x="{x+w*0.80:.1f}" y="{y+h-29:.1f}" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="8.5" font-weight="700" fill="#334155">10A</text>
    </g>'''


def draw_mc4_plug(x: float, y: float, angle: float = 0) -> str:
    return f'''
    <g transform="translate({x:.1f},{y:.1f}) rotate({angle:.1f})">
      <rect x="-44" y="-11" width="22" height="22" rx="3" fill="#1e293b" stroke="#020617" stroke-width="1.5"/>
      <rect x="-22" y="-14" width="38" height="28" rx="4" fill="#334155" stroke="#020617" stroke-width="1.6"/>
      <rect x="16" y="-9" width="26" height="18" rx="2" fill="#0f172a" stroke="#020617" stroke-width="1.4"/>
      <line x1="-14" y1="-14" x2="-14" y2="14" stroke="#64748b" stroke-width="1.5"/>
      <line x1="6" y1="-14" x2="6" y2="14" stroke="#64748b" stroke-width="1.5"/>
      <rect x="20" y="-13" width="12" height="4" rx="1" fill="#475569"/>
      <rect x="20" y="9" width="12" height="4" rx="1" fill="#475569"/>
    </g>'''


def header_band(W: int, num: str, title: str, subtitle: str) -> str:
    return f'''
  <rect width="{W}" height="82" fill="#ffffff"/>
  <line x1="0" y1="82" x2="{W}" y2="82" stroke="#e2e8f0" stroke-width="2"/>
  <rect x="34" y="22" width="38" height="38" rx="10" fill="#0f172a"/>
  {txt(53, 47, num, size=18, fill="#ffffff", weight="700")}
  {txt(88, 41, title, size=22, fill="#0f172a", weight="700", anchor="start")}
  {txt(88, 65, subtitle, size=13.5, fill="#64748b", anchor="start")}'''


def build_01_mc4() -> str:
    W, H = 1600, 700
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  {COMMON_DEFS}
  <rect width="{W}" height="{H}" fill="#ffffff"/>
  {header_band(W, "1", "FACTORY MC4 CABLE → 2-POINT TEST → TOMZN BREAKER", "No manual MC4 crimping — always test the bare cut tails FIRST before wiring into the breaker.")}

  <!-- Card 1: Buy & Cut Ready-Made MC4 -->
  <rect x="34" y="106" width="354" height="560" rx="14" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(211, 144, "1 · Buy & Cut MC4 Cable", size=16, fill="#0f172a", weight="700")}

  <rect x="54" y="178" width="142" height="30" rx="15" fill="#dcfce7"/>
  {txt(125, 198, "KEEP FOR PANELS", size=11, fill="#15803d", weight="700")}
  <rect x="234" y="178" width="134" height="30" rx="15" fill="#dbeafe"/>
  {txt(301, 198, "STRIP 12 mm", size=11, fill="#1d4ed8", weight="700")}

  {draw_mc4_plug(106, 294, 180)}
  <rect x="148" y="287" width="66" height="14" rx="2" fill="url(#g-red)"/>
  <rect x="246" y="287" width="114" height="14" rx="2" fill="url(#g-red)"/>
  <circle cx="214" cy="294" r="4.5" fill="#fb923c"/><circle cx="246" cy="294" r="4.5" fill="#fb923c"/>
  {txt(106, 260, "+ RED", size=12, fill="#b91c1c", weight="700")}

  {draw_mc4_plug(106, 408, 180)}
  <rect x="148" y="401" width="66" height="14" rx="2" fill="url(#g-blk)"/>
  <rect x="246" y="401" width="114" height="14" rx="2" fill="url(#g-blk)"/>
  <circle cx="214" cy="408" r="4.5" fill="#fb923c"/><circle cx="246" cy="408" r="4.5" fill="#fb923c"/>
  {txt(106, 452, "− BLACK", size=12, fill="#0f172a", weight="700")}

  <line x1="230" y1="224" x2="230" y2="478" stroke="#dc2626" stroke-width="2.6" stroke-dasharray="8 6"/>
  <rect x="182" y="476" width="96" height="28" rx="14" fill="#fee2e2"/>
  {txt(230, 495, "CUT HERE", size=11.5, fill="#b91c1c", weight="700")}

  <rect x="56" y="544" width="310" height="96" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.6"/>
  {mtxt(211, 592, ["Buy 4 mm² (12 AWG) or 6 mm² (10 AWG)", "Cut while UNPLUGGED from panels", "Strip 12 mm copper on both cut tails"], size=12.8, fill="#334155", weight="700", lh=21)}

  <line x1="393" y1="360" x2="421" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- Card 2: TEST #1 — Probe Bare Cut Tails BEFORE Breaker! -->
  <rect x="426" y="106" width="354" height="560" rx="14" fill="#fefce8" stroke="#facc15" stroke-width="2.2"/>
  <rect x="448" y="122" width="72" height="24" rx="12" fill="#ca8a04"/>
  {txt(484, 138, "TEST #1", size=11, fill="#ffffff", weight="700")}
  {txt(644, 139, "Probe Cut Tails FIRST!", size=15.5, fill="#854d0e", weight="700")}

  <!-- Factory MC4 plugged to sun/panels on left, bare tails separated -->
  <rect x="448" y="174" width="310" height="32" rx="8" fill="#fef3c7" stroke="#f59e0b" stroke-width="1.3"/>
  {txt(603, 195, "Keep red & black bare tips APART!", size=12.5, fill="#92400e", weight="700")}

  <!-- Red cut tail with bare copper -->
  <rect x="446" y="254" width="96" height="16" rx="3" fill="url(#g-red)"/>
  <rect x="542" y="257" width="32" height="10" rx="2" fill="url(#g-copper)"/>
  {txt(450, 242, "FROM + PV", size=11, fill="#b91c1c", weight="700", anchor="start")}

  <!-- Black cut tail well separated below -->
  <rect x="446" y="394" width="96" height="16" rx="3" fill="url(#g-blk)"/>
  <rect x="542" y="397" width="32" height="10" rx="2" fill="url(#g-copper)"/>
  {txt(450, 430, "FROM − PV", size=11, fill="#0f172a", weight="700", anchor="start")}

  <!-- Separation badge (cleanly left of probe wires) -->
  <line x1="510" y1="276" x2="510" y2="388" stroke="#d97706" stroke-width="1.8" stroke-dasharray="5 4"/>
  <rect x="454" y="318" width="112" height="26" rx="13" fill="#ffffff" stroke="#f59e0b" stroke-width="1.4"/>
  {txt(510, 335, "KEEP APART", size=10.5, fill="#b45309", weight="700")}

  <!-- DMM on right of Card 2 -->
  {draw_dmm(632, 232, 130, 212, "+45.2", "DCV 200", -125)}
  <!-- Red probe from DMM VΩmA to red bare copper -->
  <path d="M 705 426 C 705 486 604 486 604 262 L 574 262" fill="none" stroke="#dc2626" stroke-width="3.2"/>
  <circle cx="568" cy="262" r="5" fill="#dc2626" stroke="#ffffff" stroke-width="1.5"/>
  <!-- Black probe from DMM COM to black bare copper -->
  <path d="M 668 426 C 668 466 592 466 592 402 L 574 402" fill="none" stroke="#0f172a" stroke-width="3.2"/>
  <circle cx="568" cy="402" r="5" fill="#0f172a" stroke="#ffffff" stroke-width="1.5"/>

  <rect x="448" y="544" width="310" height="96" rx="10" fill="#ffffff" stroke="#fde047" stroke-width="1.8"/>
  {mtxt(603, 592, ["✓ Expect +42 to +48 VDC here FIRST", "Proves panels + MC4 cable work!", "0 V here? Fix panels before breaker"], size=12.8, fill="#713f12", weight="700", lh=21)}

  <line x1="785" y1="360" x2="813" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- Card 3: Unplug MC4 -> Land Into OFF Breaker -->
  <rect x="818" y="106" width="354" height="560" rx="14" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(995, 144, "3 · Unplug → Wire Breaker", size=16, fill="#0f172a", weight="700")}

  <rect x="842" y="174" width="306" height="32" rx="8" fill="#fee2e2" stroke="#fca5a5" stroke-width="1.4"/>
  {txt(995, 195, "UNPLUG MC4 FIRST · BREAKER OFF", size=11.5, fill="#991b1b", weight="700")}

  <!-- Red & Black wires landing neatly into TOP IN+ / IN- -->
  <rect x="954" y="226" width="16" height="62" rx="2" fill="url(#g-red)"/>
  <rect x="1020" y="226" width="16" height="62" rx="2" fill="url(#g-blk)"/>
  {txt(928, 256, "IN+", size=13.5, fill="#b91c1c", weight="700")}
  {txt(1064, 256, "IN−", size=13.5, fill="#0f172a", weight="700")}

  <g filter="url(#sh)">
    <rect x="928" y="288" width="134" height="222" rx="7" fill="url(#g-breaker)" stroke="#475569" stroke-width="2"/>
    <line x1="995" y1="288" x2="995" y2="510" stroke="#94a3b8" stroke-width="1.4"/>
    <circle cx="962" cy="312" r="11" fill="url(#g-metal)" stroke="#334155" stroke-width="1.6"/>
    <circle cx="1028" cy="312" r="11" fill="url(#g-metal)" stroke="#334155" stroke-width="1.6"/>
    <rect x="947" y="356" width="30" height="14" rx="2" fill="#16a34a"/>
    <rect x="1013" y="356" width="30" height="14" rx="2" fill="#16a34a"/>
    <rect x="938" y="390" width="114" height="36" rx="5" fill="#1e293b"/>
    {txt(995, 413, "OFF (DOWN)", size=12, fill="#ffffff", weight="700")}
    <circle cx="962" cy="484" r="11" fill="url(#g-metal)" stroke="#334155" stroke-width="1.6"/>
    <circle cx="1028" cy="484" r="11" fill="url(#g-metal)" stroke="#334155" stroke-width="1.6"/>
  </g>
  {txt(995, 528, "Leave BOTTOM empty for Test #2", size=11.5, fill="#64748b", weight="700")}

  <rect x="840" y="544" width="310" height="96" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.6"/>
  {mtxt(995, 592, ["Open screw first → inside metal cage", "Ferrule optional (E4012 / E6012)", "Tighten hard + firm tug test"], size=12.8, fill="#334155", weight="700", lh=21)}

  <line x1="1177" y1="360" x2="1205" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- Card 4: TEST #2 — Replug & Probe Breaker (TOP OFF, then BOTTOM ON) -->
  <rect x="1210" y="106" width="356" height="560" rx="14" fill="#f0fdf4" stroke="#86efac" stroke-width="2.2"/>
  <rect x="1230" y="122" width="74" height="24" rx="12" fill="#15803d"/>
  {txt(1267, 138, "TEST #2", size=11, fill="#ffffff", weight="700")}
  {txt(1432, 139, "Replug & Test Breaker", size=15.5, fill="#15803d", weight="700")}

  <rect x="1264" y="176" width="14" height="74" rx="2" fill="#dc2626"/>
  <rect x="1326" y="176" width="14" height="74" rx="2" fill="#1e293b"/>
  {txt(1248, 210, "+", size=18, fill="#b91c1c", weight="700")}
  {txt(1358, 210, "−", size=18, fill="#0f172a", weight="700")}

  <g filter="url(#sh)">
    <rect x="1238" y="250" width="128" height="232" rx="6" fill="url(#g-breaker)" stroke="#475569" stroke-width="2"/>
    <line x1="1302" y1="250" x2="1302" y2="482" stroke="#94a3b8" stroke-width="1.4"/>
    <circle cx="1271" cy="274" r="11" fill="url(#g-metal)" stroke="#334155" stroke-width="1.6"/>
    <circle cx="1333" cy="274" r="11" fill="url(#g-metal)" stroke="#334155" stroke-width="1.6"/>
    <rect x="1256" y="322" width="30" height="14" rx="2" fill="#16a34a"/>
    <rect x="1318" y="322" width="30" height="14" rx="2" fill="#16a34a"/>
    <rect x="1248" y="358" width="108" height="36" rx="5" fill="#1e293b"/>
    {txt(1302, 381, "OFF → ON", size=12, fill="#ffffff", weight="700")}
    <circle cx="1271" cy="458" r="11" fill="url(#g-metal)" stroke="#334155" stroke-width="1.6"/>
    <circle cx="1333" cy="458" r="11" fill="url(#g-metal)" stroke="#334155" stroke-width="1.6"/>
  </g>

  <!-- Point A badge at TOP, Point B badge at BOTTOM -->
  <rect x="1218" y="262" width="22" height="22" rx="11" fill="#15803d"/>
  {txt(1229, 277, "A", size=12, fill="#ffffff", weight="700")}
  <rect x="1218" y="447" width="22" height="22" rx="11" fill="#2563eb"/>
  {txt(1229, 462, "B", size=12, fill="#ffffff", weight="700")}

  {draw_dmm(1414, 246, 134, 218, "+45.2", "DCV 200", -125)}
  <!-- Probes to TOP (A) -->
  <path d="M 1489 446 C 1489 514 1400 514 1400 294 C 1400 222 1280 222 1271 262" fill="none" stroke="#dc2626" stroke-width="3.2"/>
  <circle cx="1271" cy="274" r="5" fill="#dc2626" stroke="#ffffff" stroke-width="1.5"/>
  <path d="M 1451 446 C 1451 498 1388 498 1388 274 L 1344 274" fill="none" stroke="#0f172a" stroke-width="3.2"/>
  <circle cx="1333" cy="274" r="5" fill="#0f172a" stroke="#ffffff" stroke-width="1.5"/>
  <!-- Dashed hint to BOTTOM (B) when ON -->
  <path d="M 1388 458 L 1344 458" fill="none" stroke="#2563eb" stroke-width="2.4" stroke-dasharray="5 4"/>
  <circle cx="1333" cy="458" r="4.5" fill="#2563eb" stroke="#ffffff" stroke-width="1.3"/>

  <rect x="1232" y="544" width="312" height="96" rx="10" fill="#ffffff" stroke="#86efac" stroke-width="1.8"/>
  {mtxt(1388, 592, ["A · OFF → probe TOP = +42–48 V", "B · Flip ON (no MPT) → BOTTOM = +42–48 V", "TOP OK but BOTTOM 0 V = bad breaker!"], size=12.4, fill="#14532d", weight="700", lh=21)}
</svg>'''


def build_02_ferrule() -> str:
    W, H = 1600, 820
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  {COMMON_DEFS}
  <rect width="{W}" height="{H}" fill="#ffffff"/>
  {header_band(W, "2", "WHY BREAKER WIRES PULL OUT — AND HOW TO LOCK THEM IN", "Always open the screw first so the wire goes INSIDE the metal cage window (never behind the plate).")}

  <!-- TOP ROW: 3 ULTRA-CLEAN STEPS (y=104..304) -->
  <rect x="34" y="104" width="486" height="196" rx="12" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(277, 136, "1 · Strip 12 mm Straight", size=15, fill="#0f172a", weight="700")}
  <g filter="url(#sh)">
    <rect x="78" y="182" width="194" height="32" rx="4" fill="url(#g-red)"/>
    <rect x="272" y="187" width="160" height="22" rx="2" fill="url(#g-copper)"/>
  </g>
  <line x1="272" y1="164" x2="432" y2="164" stroke="#2563eb" stroke-width="1.8"/>
  {txt(352, 156, "12 mm", size=12.5, fill="#2563eb", weight="700")}
  {txt(277, 266, "Zero nicked strands · Never solder-tin", size=13, fill="#64748b", weight="700")}

  <line x1="525" y1="202" x2="551" y2="202" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <rect x="557" y="104" width="486" height="196" rx="12" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(800, 136, "2 · Slide Into Ferrule Collar", size=15, fill="#0f172a", weight="700")}
  <g filter="url(#sh)">
    <rect x="606" y="182" width="138" height="32" rx="4" fill="url(#g-red)"/>
    <path d="M 744 176 L 800 180 L 800 218 L 744 222 Z" fill="#dc2626"/>
    <rect x="800" y="184" width="156" height="28" rx="2" fill="url(#g-metal-v)" stroke="#475569" stroke-width="1.5"/>
    <rect x="952" y="188" width="6" height="20" fill="#ea580c"/>
  </g>
  {txt(800, 266, "Copper flush at tip · Zero whiskers behind collar", size=13, fill="#64748b", weight="700")}

  <line x1="1048" y1="202" x2="1074" y2="202" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <rect x="1080" y="104" width="486" height="196" rx="12" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(1323, 136, "3 · Crimp & Tug Hard", size=15, fill="#0f172a", weight="700")}
  <g filter="url(#sh)">
    <rect x="1136" y="182" width="130" height="32" rx="4" fill="url(#g-red)"/>
    <path d="M 1266 176 L 1320 180 L 1320 218 L 1266 222 Z" fill="#dc2626"/>
    <rect x="1320" y="185" width="152" height="26" rx="2" fill="url(#g-metal-v)" stroke="#334155" stroke-width="1.6"/>
    <rect x="1340" y="186" width="10" height="24" fill="#64748b" fill-opacity="0.4"/>
    <rect x="1370" y="186" width="10" height="24" fill="#64748b" fill-opacity="0.4"/>
    <rect x="1400" y="186" width="10" height="24" fill="#64748b" fill-opacity="0.4"/>
    <rect x="1430" y="186" width="10" height="24" fill="#64748b" fill-opacity="0.4"/>
  </g>
  <line x1="1215" y1="162" x2="1150" y2="162" stroke="#15803d" stroke-width="2.8" marker-end="url(#arr-green)"/>
  <line x1="1385" y1="162" x2="1454" y2="162" stroke="#15803d" stroke-width="2.8" marker-end="url(#arr-green)"/>
  {txt(1323, 266, "Pull firmly — ferrule must NOT slide off", size=13, fill="#15803d", weight="700")}

  <!-- BOTTOM ROW: LARGE CRYSTAL-CLEAR CUTAWAY CORRECT vs WRONG -->
  <rect x="34" y="324" width="756" height="466" rx="14" fill="#f0fdf4" stroke="#22c55e" stroke-width="2.5"/>
  {txt(412, 362, "✓ CORRECT — INSIDE MOVING CAGE + ZIP-TIE STRAIN RELIEF", size=15.5, fill="#15803d", weight="700")}

  <g filter="url(#sh)">
    <rect x="116" y="402" width="318" height="312" rx="10" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>
    <rect x="144" y="438" width="220" height="226" rx="6" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>
    <rect x="362" y="542" width="74" height="58" fill="#ffffff"/>
    <line x1="364" y1="542" x2="434" y2="542" stroke="#475569" stroke-width="2"/>
    <line x1="364" y1="600" x2="434" y2="600" stroke="#475569" stroke-width="2"/>
    <!-- Screw -->
    <rect x="212" y="392" width="84" height="22" rx="4" fill="url(#g-metal)" stroke="#334155" stroke-width="1.8"/>
    <rect x="238" y="414" width="32" height="88" fill="url(#g-metal)" stroke="#334155" stroke-width="1.6"/>
    <!-- Brass Busbar -->
    <rect x="158" y="590" width="198" height="20" rx="2" fill="url(#g-brass)" stroke="#854d0e" stroke-width="1.6"/>
    <!-- Moving Cage -->
    <path d="M 180 502 L 332 502 L 332 630 L 180 630 L 180 502 Z M 198 538 L 198 612 L 314 612 L 314 538 Z" fill="url(#g-metal)" stroke="#0f172a" stroke-width="2" fill-rule="evenodd"/>
    <!-- Ferrule inside cage -->
    <rect x="208" y="560" width="166" height="28" rx="2" fill="url(#g-metal-v)" stroke="#1e293b" stroke-width="1.8"/>
    <path d="M 374 550 L 430 546 L 430 600 L 374 596 Z" fill="#dc2626"/>
    <rect x="430" y="556" width="318" height="34" rx="4" fill="url(#g-red)"/>
    <!-- Zip tie strain relief -->
    <rect x="614" y="546" width="18" height="56" rx="3" fill="#0f172a"/>
    <rect x="594" y="602" width="58" height="22" rx="4" fill="#64748b"/>
  </g>
  <line x1="332" y1="514" x2="500" y2="454" stroke="#15803d" stroke-width="1.8"/>
  {txt(508, 458, "INSIDE metal cage!", size=14, fill="#14532d", weight="700", anchor="start")}
  <line x1="623" y1="624" x2="623" y2="668" stroke="#2563eb" stroke-width="1.8"/>
  {txt(623, 688, "Zip-tie strain relief", size=13.5, fill="#1d4ed8", weight="700")}
  {txt(412, 756, "Back screw open → Insert INSIDE cage → Tighten → Tug hard!", size=13.5, fill="#14532d", weight="700")}

  <!-- RIGHT: 3 ULTRA-CLEAN WRONG PANELS -->
  <rect x="810" y="324" width="756" height="466" rx="14" fill="#fef2f2" stroke="#ef4444" stroke-width="2.5"/>
  {txt(1188, 362, "✗ WRONG — WHY WIRES SLIP OUT", size=15.5, fill="#b91c1c", weight="700")}

  <!-- Wrong A -->
  <rect x="836" y="388" width="704" height="114" rx="10" fill="#ffffff" stroke="#fecaca" stroke-width="1.8"/>
  <rect x="860" y="408" width="114" height="72" rx="4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/>
  <rect x="886" y="416" width="60" height="30" fill="url(#g-metal)" stroke="#0f172a" stroke-width="1.6"/>
  <rect x="900" y="454" width="106" height="15" fill="url(#g-metal-v)" stroke="#dc2626" stroke-width="2"/>
  <rect x="1006" y="450" width="68" height="23" fill="url(#g-red)"/>
  {mtxt(1312, 445, ["A · Slipped BEHIND Clamp Plate", "Screw wasn't opened first → clamps empty air!"], size=14, fill="#991b1b", weight="700", lh=22)}

  <!-- Wrong B -->
  <rect x="836" y="516" width="704" height="114" rx="10" fill="#ffffff" stroke="#fecaca" stroke-width="1.8"/>
  <rect x="860" y="536" width="114" height="72" rx="4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/>
  <rect x="990" y="560" width="84" height="22" fill="url(#g-red)"/>
  <path d="M 990 564 L 914 548 M 990 568 L 906 562 M 990 572 L 904 576 M 990 576 L 912 588 M 990 580 L 932 598" fill="none" stroke="#ea580c" stroke-width="2.5"/>
  {mtxt(1312, 573, ["B · Bare Splayed Strands", "Soft copper flattens sideways & pulls loose"], size=14, fill="#991b1b", weight="700", lh=22)}

  <!-- Wrong C -->
  <rect x="836" y="644" width="704" height="114" rx="10" fill="#ffffff" stroke="#fecaca" stroke-width="1.8"/>
  <rect x="860" y="664" width="114" height="72" rx="4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/>
  <rect x="990" y="688" width="84" height="22" fill="url(#g-red)"/>
  <path d="M 990 688 Q 952 682 914 690 Q 902 700 914 710 Q 954 716 990 710 Z" fill="#cbd5e1" stroke="#475569" stroke-width="1.8"/>
  <line x1="904" y1="672" x2="974" y2="728" stroke="#dc2626" stroke-width="4"/>
  <line x1="974" y1="672" x2="904" y2="728" stroke="#dc2626" stroke-width="4"/>
  {mtxt(1312, 701, ["C · Never Solder-Tin Tips!", "Solder slowly flattens & loosens under pressure"], size=14, fill="#991b1b", weight="700", lh=22)}
</svg>'''


def build_03_shunt() -> str:
    """Completely redesigned IKEA-simple TOP-DOWN real-world shunt guide + budget diskarte tip!"""
    W, H = 1600, 820
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  {COMMON_DEFS}
  <rect width="{W}" height="{H}" fill="#ffffff"/>
  {header_band(W, "3", "HOW TO CONNECT WIRES TO YOUR 50 A SHUNT (TOP-DOWN VIEW)", "Big outer bolts = 2 thick power wires (with ring eye) · Tiny inner screws = 2 thin PZEM meter wires.")}

  <!-- LEFT BIG PANEL: CRYSTAL-CLEAR TOP-DOWN VIEW OF THE REAL SHUNT ON YOUR TABLE -->
  <rect x="34" y="104" width="996" height="584" rx="14" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(532, 142, "LOOKING STRAIGHT DOWN AT YOUR 50 A SHUNT", size=15.5, fill="#0f172a", weight="700")}

  <!-- Left Thick Power Wire (FROM MPT / SOLAR -) with Copper Ring Eye on LEFT Big Bolt -->
  <g filter="url(#sh)">
    <!-- Shunt Black Base -->
    <rect x="242" y="256" width="580" height="220" rx="14" fill="#1e293b" stroke="#020617" stroke-width="2.5"/>
    <!-- Left Brass Block (SOURCE) -->
    <rect x="266" y="280" width="166" height="172" rx="6" fill="url(#g-brass)" stroke="#854d0e" stroke-width="2.2"/>
    <!-- Right Brass Block (LOAD) -->
    <rect x="632" y="280" width="166" height="172" rx="6" fill="url(#g-brass)" stroke="#854d0e" stroke-width="2.2"/>
    <!-- 3 Center Resistor Blades -->
    <rect x="432" y="302" width="200" height="26" fill="url(#g-copper)" stroke="#7c2d12" stroke-width="1.6"/>
    <rect x="432" y="352" width="200" height="26" fill="url(#g-copper)" stroke="#7c2d12" stroke-width="1.6"/>
    <rect x="432" y="402" width="200" height="26" fill="url(#g-copper)" stroke="#7c2d12" stroke-width="1.6"/>

    <!-- LEFT THICK CABLE + RING EYE bolted under Left Big Bolt (x=330, y=366) -->
    <rect x="60" y="346" width="160" height="40" rx="4" fill="url(#g-blk)" stroke="#020617" stroke-width="2"/>
    <!-- Heat-shrink neck + metal lug barrel -->
    <rect x="206" y="341" width="44" height="50" rx="4" fill="#334155"/>
    <rect x="250" y="347" width="44" height="38" fill="url(#g-metal-v)" stroke="#475569" stroke-width="1.8"/>
    <!-- Flat metal ring eye sitting cleanly on left brass block -->
    <circle cx="330" cy="366" r="42" fill="url(#g-metal)" stroke="#15803d" stroke-width="3"/>
    <!-- Big Hex Bolt head tightened on top of ring eye -->
    <polygon points="330,342 351,354 351,378 330,390 309,378 309,354" fill="url(#g-metal)" stroke="#334155" stroke-width="2.2"/>

    <!-- RIGHT THICK CABLE + RING EYE bolted under Right Big Bolt (x=734, y=366) -->
    <rect x="844" y="346" width="160" height="40" rx="4" fill="url(#g-blk)" stroke="#020617" stroke-width="2"/>
    <rect x="814" y="341" width="44" height="50" rx="4" fill="#334155"/>
    <rect x="770" y="347" width="44" height="38" fill="url(#g-metal-v)" stroke="#475569" stroke-width="1.8"/>
    <circle cx="734" cy="366" r="42" fill="url(#g-metal)" stroke="#15803d" stroke-width="3"/>
    <polygon points="734,342 755,354 755,378 734,390 713,378 713,354" fill="url(#g-metal)" stroke="#334155" stroke-width="2.2"/>

    <!-- TWO TINY INNER SENSE SCREWS + THIN 22 AWG PZEM WIRES -->
    <!-- Left tiny screw (x=408, y=366) -->
    <circle cx="408" cy="366" r="14" fill="url(#g-metal)" stroke="#2563eb" stroke-width="2.4"/>
    <line x1="401" y1="366" x2="415" y2="366" stroke="#334155" stroke-width="2"/>
    <line x1="408" y1="359" x2="408" y2="373" stroke="#334155" stroke-width="2"/>
    <path d="M 408 380 L 408 552" fill="none" stroke="#2563eb" stroke-width="5"/>

    <!-- Right tiny screw (x=656, y=366) -->
    <circle cx="656" cy="366" r="14" fill="url(#g-metal)" stroke="#dc2626" stroke-width="2.4"/>
    <line x1="649" y1="366" x2="663" y2="366" stroke="#334155" stroke-width="2"/>
    <line x1="656" y1="359" x2="656" y2="373" stroke="#334155" stroke-width="2"/>
    <path d="M 656 380 L 656 552" fill="none" stroke="#dc2626" stroke-width="5"/>
  </g>

  <!-- SUPER CLEAR CALLOUT PILLS (ZERO CONFUSION!) -->
  <!-- Left Big Wire Label -->
  <rect x="64" y="176" width="290" height="58" rx="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
  {mtxt(209, 205, ["BIG BOLT 1 · THICK WIRE", "From MPT / Solar Negative (−)"], size=13.5, fill="#0f172a", weight="700", lh=20)}
  <line x1="330" y1="234" x2="330" y2="320" stroke="#0f172a" stroke-width="2" stroke-dasharray="5 4"/>

  <!-- Right Big Wire Label -->
  <rect x="708" y="176" width="296" height="58" rx="10" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>
  {mtxt(856, 205, ["BIG BOLT 2 · THICK WIRE", "To Battery / WAGO Negative (−)"], size=13.5, fill="#0f172a", weight="700", lh=20)}
  <line x1="734" y1="234" x2="734" y2="320" stroke="#0f172a" stroke-width="2" stroke-dasharray="5 4"/>

  <!-- Bottom Tiny Screw Labels -->
  <rect x="220" y="552" width="276" height="62" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="1.8"/>
  {mtxt(358, 583, ["TINY SCREW 1 (22 AWG)", "Thin wires → PZEM S− & VB−"], size=13, fill="#1e3a8a", weight="700", lh=20)}

  <rect x="568" y="552" width="276" height="62" rx="10" fill="#fef2f2" stroke="#dc2626" stroke-width="1.8"/>
  {mtxt(706, 583, ["TINY SCREW 2 (22 AWG)", "Thin wire → PZEM S+ (Top)"], size=13, fill="#991b1b", weight="700", lh=20)}

  <!-- RIGHT PANEL: 2 DEAD-SIMPLE SIDE-BY-SIDE CHECKS (RIGHT vs WRONG) -->
  <!-- TOP: CORRECT SIDE VIEW -->
  <rect x="1054" y="104" width="512" height="282" rx="14" fill="#f0fdf4" stroke="#22c55e" stroke-width="2.5"/>
  {txt(1310, 140, "✓ RIGHT — RING EYE FLAT ON BRASS", size=15, fill="#15803d", weight="700")}

  <!-- Clean, crystal-clear assembled side view of bolt tightening ring eye onto brass! -->
  <g filter="url(#sh)">
    <!-- Solid brass shunt block -->
    <rect x="1146" y="260" width="218" height="44" rx="4" fill="url(#g-brass)" stroke="#854d0e" stroke-width="2"/>
    {txt(1255, 287, "BRASS SHUNT BLOCK", size=11.5, fill="#713f12", weight="700")}
    <!-- Copper Ring Lug lying FLAT directly on top of brass -->
    <rect x="1074" y="236" width="76" height="24" rx="3" fill="url(#g-blk)"/>
    <rect x="1146" y="242" width="150" height="18" rx="2" fill="url(#g-metal-v)" stroke="#15803d" stroke-width="2.2"/>
    <!-- Flat + lock washer sitting ON TOP of lug -->
    <rect x="1214" y="228" width="82" height="14" rx="2" fill="#cbd5e1" stroke="#334155" stroke-width="1.6"/>
    <!-- Bolt head on very top -->
    <rect x="1230" y="198" width="50" height="30" rx="3" fill="url(#g-metal)" stroke="#334155" stroke-width="2"/>
  </g>
  <line x1="1296" y1="251" x2="1380" y2="238" stroke="#15803d" stroke-width="1.8"/>
  {txt(1386, 242, "Ring flat on brass", size=12.5, fill="#14532d", weight="700", anchor="start")}
  <line x1="1280" y1="212" x2="1380" y2="196" stroke="#15803d" stroke-width="1.8"/>
  {txt(1386, 200, "Bolt + washers ON TOP", size=12.5, fill="#14532d", weight="700", anchor="start")}
  {txt(1310, 348, "Zero loose strands · Never slips · Stays cool", size=13.5, fill="#14532d", weight="700")}

  <!-- BOTTOM: WRONG -->
  <rect x="1054" y="406" width="512" height="282" rx="14" fill="#fef2f2" stroke="#ef4444" stroke-width="2.5"/>
  {txt(1310, 442, "✗ WRONG — BARE WIRE UNDER BOLT", size=15, fill="#b91c1c", weight="700")}

  <rect x="1202" y="510" width="216" height="84" rx="6" fill="url(#g-brass)" stroke="#854d0e" stroke-width="2"/>
  <circle cx="1284" cy="552" r="24" fill="url(#g-metal)" stroke="#334155" stroke-width="2"/>
  <rect x="1096" y="574" width="94" height="26" rx="3" fill="url(#g-blk)" transform="rotate(-18 1143 587)"/>
  <path d="M 1188 564 C 1220 526 1270 518 1326 534 M 1192 568 C 1236 538 1286 530 1344 548 M 1196 574 L 1364 560 M 1192 580 L 1330 584" fill="none" stroke="#ea580c" stroke-width="3.2"/>
  <circle cx="1384" cy="552" r="11" fill="url(#g-metal)" stroke="#dc2626" stroke-width="2"/>
  {mtxt(1310, 642, ["Strands squeeze out when you tighten", "and fray toward the tiny PZEM sense screw!"], size=13.5, fill="#991b1b", weight="700", lh=20)}

  <!-- BOTTOM DISKARTE BUDGET BAR (ZERO EXPENSIVE CRIMPER NEEDED!) -->
  <rect x="34" y="710" width="1532" height="82" rx="12" fill="#fffbeb" stroke="#f59e0b" stroke-width="2"/>
  {mtxt(800, 751, [
      "BUDGET DISKARTE — NO HEAVY LUG CRIMPER NEEDED FOR JUST 2 WIRES!",
      "Bring your 2 cut power wires + shunt to any local car-battery / auto-electrical shop: they will crimp 2 copper ring lugs for ₱20–₱50 in 2 minutes!"
  ], size=14.5, fill="#78350f", weight="700", lh=24)}
</svg>'''


def draw_vawt_mini(cx: float, cy: float, spin: bool = False) -> str:
    spin_arrows = ""
    if spin:
        spin_arrows = f'''
        <path d="M {cx-52:.1f} {cy-54:.1f} A 58 20 0 0 1 {cx+52:.1f} {cy-54:.1f}" fill="none" stroke="#2563eb" stroke-width="2.6" marker-end="url(#arr-blue)"/>
        <path d="M {cx+52:.1f} {cy+40:.1f} A 58 20 0 0 1 {cx-52:.1f} {cy+40:.1f}" fill="none" stroke="#2563eb" stroke-width="2.6" marker-end="url(#arr-blue)"/>
        '''
    return f'''
    <g filter="url(#sh)">
      <rect x="{cx-6:.1f}" y="{cy-54:.1f}" width="12" height="102" fill="url(#g-metal)" stroke="#475569" stroke-width="1.5"/>
      <rect x="{cx-26:.1f}" y="{cy+42:.1f}" width="52" height="32" rx="5" fill="#475569" stroke="#0f172a" stroke-width="1.8"/>
      <path d="M {cx:.1f} {cy-50:.1f} C {cx-50:.1f} {cy-30:.1f} {cx-50:.1f} {cy+18:.1f} {cx:.1f} {cy+40:.1f}" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linecap="round"/>
      <path d="M {cx:.1f} {cy-50:.1f} C {cx+50:.1f} {cy-30:.1f} {cx+50:.1f} {cy+18:.1f} {cx:.1f} {cy+40:.1f}" fill="none" stroke="#cbd5e1" stroke-width="9" stroke-linecap="round"/>
      <path d="M {cx:.1f} {cy-50:.1f} C {cx-26:.1f} {cy-24:.1f} {cx-26:.1f} {cy+14:.1f} {cx:.1f} {cy+40:.1f}" fill="none" stroke="#e2e8f0" stroke-width="8" stroke-linecap="round"/>
      <path d="M {cx:.1f} {cy-50:.1f} C {cx+26:.1f} {cy-24:.1f} {cx+26:.1f} {cy+14:.1f} {cx:.1f} {cy+40:.1f}" fill="none" stroke="#f8fafc" stroke-width="8" stroke-linecap="round"/>
      <circle cx="{cx:.1f}" cy="{cy-50:.1f}" r="8" fill="#334155"/>
    </g>
    {spin_arrows}
    <path d="M {cx-12:.1f} {cy+74:.1f} L {cx-12:.1f} {cy+102:.1f} L {cx+40:.1f} {cy+102:.1f}" fill="none" stroke="#1e293b" stroke-width="3.5"/>
    <path d="M {cx:.1f} {cy+74:.1f} L {cx:.1f} {cy+120:.1f} L {cx+40:.1f} {cy+120:.1f}" fill="none" stroke="#2563eb" stroke-width="3.5"/>
    <path d="M {cx+12:.1f} {cy+74:.1f} L {cx+12:.1f} {cy+138:.1f} L {cx+40:.1f} {cy+138:.1f}" fill="none" stroke="#d97706" stroke-width="3.5"/>
    {txt(cx+52, cy+106, "A", size=12, fill="#0f172a", weight="700")}
    {txt(cx+52, cy+124, "B", size=12, fill="#1d4ed8", weight="700")}
    {txt(cx+52, cy+142, "C", size=12, fill="#b45309", weight="700")}'''


def build_04_vawt() -> str:
    W, H = 1600, 860
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  {COMMON_DEFS}
  <rect width="{W}" height="{H}" fill="#ffffff"/>
  {header_band(W, "4", "STANDALONE WIND TURBINE (VAWT) — 4-STEP BENCH CHECK", "Keep 48 V battery DISCONNECTED. Test the 3 wires (A, B, C) step by step to find if it works or has a fault.")}

  <!-- Panel 1 -->
  <rect x="34" y="106" width="754" height="352" rx="14" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(411, 142, "1 · Check 3-Phase Ohms on 200 Ω (0 RPM · No Spin!)", size=15, fill="#0f172a", weight="700")}
  {draw_vawt_mini(152, 234, spin=False)}
  {draw_dmm(310, 174, 134, 210, "1.8 Ω", "Ω · 200", 135)}
  <path d="M 385 366 C 385 408 238 408 216 336" fill="none" stroke="#dc2626" stroke-width="2.8"/>
  <path d="M 347 366 C 347 422 246 422 216 354" fill="none" stroke="#0f172a" stroke-width="2.8"/>
  <circle cx="216" cy="336" r="4.5" fill="#dc2626"/><circle cx="216" cy="354" r="4.5" fill="#0f172a"/>
  <rect x="474" y="182" width="290" height="234" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.6"/>
  {mtxt(619, 299, [
      "Touch probes first (~0.5 Ω)",
      "✓ GOOD: A–B, B–C, C–A all read",
      "   low & equal (0.5–15 Ω)",
      "",
      "✗ FAULT: '1 .' (open) on 200 Ω",
      "   = broken wire/coil (spin won't fix!)"
  ], size=13, fill="#1e293b", weight="700", lh=24)}

  <!-- Panel 2 -->
  <rect x="812" y="106" width="754" height="352" rx="14" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(1189, 142, "2 · Hand / Drill Spin → ACV 200 (No Fan Needed)", size=15, fill="#0f172a", weight="700")}
  {draw_vawt_mini(930, 234, spin=True)}
  {draw_dmm(1088, 174, 134, 210, "6.4 V~", "ACV 200", -55)}
  <path d="M 1163 366 C 1163 408 1016 408 994 336" fill="none" stroke="#dc2626" stroke-width="2.8"/>
  <path d="M 1125 366 C 1125 422 1024 422 994 354" fill="none" stroke="#0f172a" stroke-width="2.8"/>
  <circle cx="994" cy="336" r="4.5" fill="#dc2626"/><circle cx="994" cy="354" r="4.5" fill="#0f172a"/>
  <rect x="1252" y="182" width="290" height="234" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.6"/>
  {mtxt(1397, 299, [
      "Dial MUST be on ACV 200!",
      "Spin fast by hand or low-speed drill",
      "",
      "✓ GOOD: Jumps to 1–10+ VAC",
      "✗ FAULT: 00.0 VAC + '1 .' Ω",
      "   = dead/open generator unit"
  ], size=13, fill="#1e293b", weight="700", lh=24)}

  <!-- Panel 3 -->
  <rect x="34" y="482" width="754" height="352" rx="14" fill="#fffbeb" stroke="#fde68a" stroke-width="2"/>
  {txt(411, 518, "3 · Test Controller / Bridge (NO 48 V Battery!)", size=15, fill="#92400e", weight="700")}
  {draw_vawt_mini(130, 616, spin=True)}
  <rect x="210" y="694" width="118" height="78" rx="8" fill="#ffffff" stroke="#475569" stroke-width="2"/>
  {mtxt(269, 733, ["Controller /", "3-Ph Bridge"], size=12.5, fill="#0f172a", weight="700", lh=17)}
  <line x1="328" y1="718" x2="386" y2="718" stroke="#dc2626" stroke-width="4"/>
  <line x1="328" y1="748" x2="386" y2="748" stroke="#0f172a" stroke-width="4"/>
  <rect x="210" y="556" width="218" height="38" rx="8" fill="#fee2e2" stroke="#dc2626" stroke-width="1.8"/>
  {txt(319, 580, "✗ NO 48 V BATTERY!", size=12.5, fill="#991b1b", weight="700")}
  {draw_dmm(404, 594, 126, 198, "+8.1 V", "DCV 20", -125)}
  <path d="M 474 774 C 474 812 386 812 386 718" fill="none" stroke="#dc2626" stroke-width="2.6"/>
  <path d="M 439 774 C 439 800 386 800 386 748" fill="none" stroke="#0f172a" stroke-width="2.6"/>
  <rect x="548" y="556" width="218" height="252" rx="10" fill="#ffffff" stroke="#fde68a" stroke-width="1.6"/>
  {mtxt(657, 682, [
      "If Step 2 worked",
      "but DC = 0 V or",
      "rotor locks hard:",
      "",
      "Controller is dead",
      "or needs 12V wake.",
      "→ Use cheap ₱80",
      "3-phase bridge!"
  ], size=13, fill="#78350f", weight="700", lh=22)}

  <!-- Panel 4 -->
  <rect x="812" y="482" width="754" height="352" rx="14" fill="#f0fdf4" stroke="#86efac" stroke-width="2"/>
  {txt(1189, 518, "4 · Loaded Bench Test (No Fan / Anemometer Needed)", size=15, fill="#15803d", weight="700")}
  <rect x="836" y="574" width="106" height="82" rx="10" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.8"/>
  {mtxt(889, 615, ["HAND /", "DRILL SPIN", "(or Breeze)"], size=11.5, fill="#1d4ed8", weight="700", lh=17)}
  <line x1="946" y1="615" x2="968" y2="615" stroke="#2563eb" stroke-width="2.6" marker-end="url(#arr-blue)"/>
  {draw_vawt_mini(1024, 616, spin=True)}
  <rect x="1084" y="704" width="76" height="64" rx="6" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>
  {mtxt(1122, 736, ["3-Ph", "Bridge"], size=11, fill="#0f172a", weight="700", lh=15)}
  <line x1="1160" y1="722" x2="1194" y2="722" stroke="#dc2626" stroke-width="3.2"/>
  <line x1="1160" y1="748" x2="1194" y2="748" stroke="#0f172a" stroke-width="3.2"/>
  <rect x="1194" y="710" width="70" height="50" rx="6" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
  {mtxt(1229, 735, ["LOAD", "R (Ω)"], size=11.5, fill="#92400e", weight="700", lh=15)}
  <rect x="1198" y="644" width="62" height="36" rx="6" fill="#facc15" stroke="#a16207" stroke-width="1.8"/>
  {txt(1229, 667, "DMM V", size=11, fill="#0f172a", weight="700")}
  <line x1="1212" y1="680" x2="1212" y2="710" stroke="#dc2626" stroke-width="2.2"/>
  <line x1="1246" y1="680" x2="1246" y2="710" stroke="#0f172a" stroke-width="2.2"/>

  <rect x="1286" y="556" width="258" height="252" rx="10" fill="#ffffff" stroke="#86efac" stroke-width="1.6"/>
  {mtxt(1415, 682, [
      "Compute Real Watts:",
      "P = V² / R",
      "",
      "Low output or open",
      "unit failure are BOTH",
      "valid Ch. 4 empirical",
      "findings!"
  ], size=13.5, fill="#14532d", weight="700", lh=24)}
</svg>'''


def build_05_hsts016l() -> str:
    W, H = 1600, 740
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  {COMMON_DEFS}
  <rect width="{W}" height="{H}" fill="#ffffff"/>
  {header_band(W, "5", "YHDC HSTS016L-100A — ZERO-SOLDER ALPHA + BETA CURRENT SENSOR", "One hinged split-core DC Hall clamp works for BOTH Alpha (5-turn 12 AWG) and BEMAC Beta (1-turn clip) on your existing 2×10 kΩ ADS1115 input.")}

  <!-- Card 1: Drop-In 4-Wire Connection to Existing Perfboard -->
  <rect x="34" y="106" width="354" height="596" rx="14" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(211, 144, "1 · Drop-In 4 Wires (Same Board!)", size=15.5, fill="#0f172a", weight="700")}

  <!-- Split-core sensor body -->
  <g filter="url(#sh)">
    <rect x="74" y="176" width="108" height="114" rx="10" fill="#1e293b" stroke="#0f172a" stroke-width="2"/>
    <circle cx="128" cy="233" r="30" fill="#ffffff" stroke="#64748b" stroke-width="2.5"/>
    <line x1="74" y1="212" x2="182" y2="212" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/>
    {txt(128, 237, "16 mm", size=11, fill="#0f172a", weight="700")}
    {txt(128, 198, "HSTS016L", size=10.5, fill="#f8fafc", weight="700")}
    {txt(128, 281, "100A · 5V", size=10, fill="#38bdf8", weight="700")}
  </g>

  <!-- 4 Colored Signal Wires going right into clean target badges -->
  <line x1="182" y1="200" x2="218" y2="200" stroke="#dc2626" stroke-width="3.5"/>
  <rect x="218" y="184" width="150" height="32" rx="6" fill="#fee2e2" stroke="#fca5a5" stroke-width="1.3"/>
  {txt(293, 204, "RED → +5V (HCW)", size=11.5, fill="#991b1b", weight="700")}

  <line x1="182" y1="238" x2="218" y2="238" stroke="#0f172a" stroke-width="3.5"/>
  <rect x="218" y="222" width="150" height="32" rx="6" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.3"/>
  {txt(293, 242, "BLK → Logic GND", size=11.5, fill="#0f172a", weight="700")}

  <line x1="182" y1="276" x2="218" y2="276" stroke="#eab308" stroke-width="3.5"/>
  <rect x="218" y="260" width="150" height="32" rx="6" fill="#fef9c3" stroke="#eab308" stroke-width="1.3"/>
  {txt(293, 280, "YEL → OU1 (2×10kΩ)", size=11.5, fill="#854d0e", weight="700")}

  <line x1="182" y1="314" x2="218" y2="314" stroke="#94a3b8" stroke-width="3.5" stroke-dasharray="4 3"/>
  <rect x="218" y="298" width="150" height="32" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.3"/>
  {txt(293, 318, "WHT → Tape (2.5V Ref)", size=11, fill="#475569", weight="700")}
  <path d="M 150 290 L 150 314 L 182 314" fill="none" stroke="#94a3b8" stroke-width="3" stroke-dasharray="4 3"/>

  <!-- Existing 2x10k divider box -->
  <rect x="58" y="358" width="306" height="156" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6"/>
  {txt(211, 384, "EXISTING CPE DIVIDER (UNCHANGED!)", size=11.5, fill="#1d4ed8", weight="700")}
  <rect x="76" y="406" width="60" height="28" rx="5" fill="#fef9c3" stroke="#ca8a04" stroke-width="1.4"/>
  {txt(106, 424, "OU1", size=11.5, fill="#854d0e", weight="700")}
  <line x1="136" y1="420" x2="156" y2="420" stroke="#475569" stroke-width="2.2"/>
  <rect x="156" y="408" width="52" height="24" rx="4" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.4"/>
  {txt(182, 424, "10 kΩ", size=11, fill="#0369a1", weight="700")}
  <line x1="208" y1="420" x2="262" y2="420" stroke="#475569" stroke-width="2.2"/>
  <circle cx="234" cy="420" r="4" fill="#1d4ed8"/>
  <line x1="234" y1="420" x2="234" y2="448" stroke="#475569" stroke-width="2.2"/>
  <rect x="208" y="448" width="52" height="24" rx="4" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.4"/>
  {txt(234, 464, "10 kΩ", size=11, fill="#0369a1", weight="700")}
  <line x1="234" y1="472" x2="234" y2="494" stroke="#475569" stroke-width="2.2"/>
  {txt(234, 507, "GND (+104 cap)", size=10.5, fill="#475569", weight="700")}
  <rect x="262" y="402" width="88" height="36" rx="6" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/>
  {mtxt(306, 420, ["ADS1115", "Pin A1"], size=11, fill="#1e3a8a", weight="700", lh=14)}

  <rect x="56" y="540" width="310" height="136" rx="10" fill="#f0fdf4" stroke="#86efac" stroke-width="1.6"/>
  {mtxt(211, 608, [
      "✓ Zero PCB / GPIO redesign!",
      "At 0 A: OU1 = 2.50 V → A1 = 1.25 V",
      "Even at 200 A spike: A1 ≤ 2.50 V",
      "(100% safe for 3.3 V ADS1115!)"
  ], size=12.2, fill="#14532d", weight="700", lh=23)}

  <line x1="393" y1="390" x2="421" y2="390" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- Card 2: Alpha 5-Turn vs Beta 1-Turn Clip -->
  <rect x="426" y="106" width="354" height="596" rx="14" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(603, 144, "2 · Alpha (5 Turns) vs. Beta (1 Clip)", size=15.5, fill="#0f172a", weight="700")}

  <!-- Top sub-box: Alpha 5 turns -->
  <rect x="448" y="172" width="310" height="236" rx="10" fill="#ffffff" stroke="#93c5fd" stroke-width="1.8"/>
  <rect x="462" y="184" width="166" height="24" rx="12" fill="#dbeafe"/>
  {txt(545, 200, "ALPHA · 48 V / 12 AWG", size=11, fill="#1d4ed8", weight="700")}
  <!-- Sensor block + 5 loops of black 12 AWG wire -->
  <rect x="556" y="232" width="94" height="90" rx="8" fill="#1e293b"/>
  <circle cx="603" cy="277" r="24" fill="#ffffff"/>
  <!-- 5 wire loops passing through center -->
  <ellipse cx="603" cy="277" rx="58" ry="18" fill="none" stroke="#1e293b" stroke-width="4"/>
  <ellipse cx="603" cy="277" rx="68" ry="26" fill="none" stroke="#334155" stroke-width="3.5"/>
  <ellipse cx="603" cy="277" rx="78" ry="34" fill="none" stroke="#475569" stroke-width="3"/>
  <rect x="580" y="266" width="46" height="22" rx="11" fill="#dbeafe" stroke="#2563eb" stroke-width="1.4"/>
  {txt(603, 281, "5×", size=12.5, fill="#1d4ed8", weight="700")}
  {mtxt(603, 366, ["Loop insulated 12 AWG 5 TIMES", "5× sharper! 31.25 mV/A · ±20 A", "Zero cutting · Zero soldering!"], size=12.2, fill="#1e3a8a", weight="700", lh=20)}

  <!-- Bottom sub-box: Beta 1 turn clip -->
  <rect x="448" y="424" width="310" height="252" rx="10" fill="#ffffff" stroke="#86efac" stroke-width="1.8"/>
  <rect x="462" y="436" width="188" height="24" rx="12" fill="#dcfce7"/>
  {txt(556, 452, "BETA · BEMAC TRACTION BUS", size=11, fill="#15803d", weight="700")}
  <!-- Hinged open/shut split core around thick BEMAC cable -->
  <rect x="556" y="484" width="94" height="90" rx="8" fill="#1e293b"/>
  <line x1="556" y1="514" x2="650" y2="514" stroke="#4ade80" stroke-width="2.5" stroke-dasharray="5 3"/>
  <circle cx="603" cy="529" r="24" fill="#ffffff"/>
  <rect x="478" y="517" width="250" height="24" rx="6" fill="url(#g-blk)"/>
  {txt(603, 533, "BEMAC CABLE (1×)", size=10, fill="#ffffff", weight="700")}
  {mtxt(603, 626, ["Open hinged clasp & SNAP around", "intact thick BEMAC battery cable!", "1× turn = 6.25 mV/A · Up to ±150 A"], size=12.2, fill="#14532d", weight="700", lh=20)}

  <line x1="785" y1="390" x2="813" y2="390" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- Card 3: Zero-Lab-Gear Calibration (DT830B 10A + Ampere-Turns) -->
  <rect x="818" y="106" width="354" height="596" rx="14" fill="#fefce8" stroke="#facc15" stroke-width="2.2"/>
  {txt(995, 144, "3 · Calibrate w/ YOUR DT830B!", size=15.5, fill="#854d0e", weight="700")}

  <rect x="840" y="172" width="310" height="32" rx="8" fill="#fef3c7" stroke="#f59e0b" stroke-width="1.3"/>
  {txt(995, 193, "NO school lab gear · NO clamp meter!", size=12, fill="#92400e", weight="700")}

  <!-- 12 V supply -> Load -> DT830B 10A -> 5 loops through sensor -->
  <rect x="844" y="230" width="92" height="56" rx="8" fill="#ffffff" stroke="#475569" stroke-width="1.8"/>
  {mtxt(890, 258, ["12 V Supply", "(Safe Bench)"], size=11, fill="#0f172a", weight="700", lh=15)}

  <rect x="844" y="328" width="92" height="56" rx="8" fill="#ffedd5" stroke="#ea580c" stroke-width="1.8"/>
  {mtxt(890, 356, ["1–2 A Load", "(Bulb / R)"], size=11, fill="#9a3412", weight="700", lh=15)}

  {draw_dmm(1022, 224, 128, 206, "1.50 A", "10A DC", -90)}

  <!-- Wire loop from 12V -> Load -> DMM 10A -> Sensor (5 loops) -> 12V -->
  <path d="M 890 286 L 890 328" fill="none" stroke="#dc2626" stroke-width="3.2"/>
  <path d="M 936 356 L 990 356 L 990 456 L 1124 456 L 1124 412" fill="none" stroke="#dc2626" stroke-width="3"/>
  <path d="M 1058 412 L 1058 486 L 966 486" fill="none" stroke="#0f172a" stroke-width="3"/>

  <!-- Sensor with 5 loops at bottom of Card 3 -->
  <rect x="874" y="446" width="84" height="72" rx="8" fill="#1e293b"/>
  <circle cx="916" cy="482" r="20" fill="#ffffff"/>
  {txt(916, 486, "5×", size=12, fill="#1d4ed8", weight="700")}
  <path d="M 874 482 L 832 482 L 832 258 L 844 258" fill="none" stroke="#0f172a" stroke-width="3"/>

  <rect x="840" y="540" width="310" height="136" rx="10" fill="#ffffff" stroke="#fde047" stroke-width="1.8"/>
  {mtxt(995, 608, [
      "Ampere-Turns Trick: I_eff = N × I_dmm",
      "• 1.50 A × 5 turns = +7.50 A ref!",
      "• Flip wire direction = −7.50 A ref!",
      "Record 0 A, +I, −I in CPE Lab"
  ], size=12.2, fill="#713f12", weight="700", lh=23)}

  <line x1="1177" y1="390" x2="1205" y2="390" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- Card 4: Buying & Clasp Check (CORRECT vs WRONG) -->
  <rect x="1210" y="106" width="356" height="596" rx="14" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(1388, 144, "4 · Buy & Inspect Check", size=15.5, fill="#0f172a", weight="700")}

  <!-- CORRECT box -->
  <rect x="1232" y="174" width="312" height="238" rx="12" fill="#f0fdf4" stroke="#22c55e" stroke-width="2.2"/>
  {txt(1388, 206, "✓ CORRECT TO BUY & INSTALL", size=13.5, fill="#15803d", weight="700")}
  {mtxt(1388, 306, [
      "• Exact model: YHDC HSTS016L-100A",
      "• Must say: DC/AC Hall · +5 V supply",
      "• Output: 2.5 V ± 0.625 V (4 wires)",
      "• Split-core hinge snaps FLUSH shut",
      "• Arrow on body matches (+) charge",
      "• Est. price: ₱650 – ₱1,200"
  ], size=12.2, fill="#14532d", weight="700", lh=25)}

  <!-- WRONG box -->
  <rect x="1232" y="432" width="312" height="244" rx="12" fill="#fef2f2" stroke="#ef4444" stroke-width="2.2"/>
  {txt(1388, 464, "✗ DO NOT BUY / STOP IF SEEN", size=13.5, fill="#b91c1c", weight="700")}
  {mtxt(1388, 566, [
      "• NEVER buy YHDC SCT-013 (AC ONLY!",
      "  reads 0.0 on DC batteries!)",
      "• NEVER leave hinged core half-open",
      "• NEVER skip the 2×10 kΩ divider",
      "• NEVER pass BOTH (+) and (−) wires",
      "  together (fields cancel to 0 A!)"
  ], size=12.2, fill="#991b1b", weight="700", lh=25)}
</svg>'''


def build_06_battery_switch() -> str:
    W, H = 1600, 700
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  {COMMON_DEFS}
  <rect width="{W}" height="{H}" fill="#ffffff"/>
  {header_band(W, "6", "48 V BENCH BATTERY ON/OFF SWITCH — STOP WAGO SPARKS FOREVER", "Never plug a live 48–54.6 V wire straight into a WAGO lever clamp! Put a 2-pole DC breaker (₱160–₱250) in front of W1/W2.")}

  <!-- Card 1: WRONG — Live Wire Into WAGO Sparks! -->
  <rect x="34" y="106" width="354" height="556" rx="14" fill="#fef2f2" stroke="#ef4444" stroke-width="2.2"/>
  {txt(211, 144, "1 · STOP: Live Wire → WAGO", size=15.5, fill="#b91c1c", weight="700")}

  <!-- 48V pack on left -->
  <g filter="url(#sh)">
    <rect x="54" y="250" width="96" height="128" rx="8" fill="#1e293b" stroke="#0f172a" stroke-width="2"/>
    {mtxt(102, 314, ["48 V", "10 Ah", "54.6 V"], size=13, fill="#f8fafc", weight="700", lh=19)}
  </g>
  <!-- Red wire heading to WAGO with SPARK! -->
  <rect x="150" y="282" width="76" height="14" rx="2" fill="url(#g-red)"/>
  <rect x="150" y="336" width="118" height="14" rx="2" fill="url(#g-blk)"/>
  <!-- WAGO lever block -->
  <g filter="url(#sh)">
    <rect x="268" y="256" width="94" height="114" rx="8" fill="#94a3b8" stroke="#334155" stroke-width="2"/>
    <rect x="282" y="268" width="24" height="24" rx="3" fill="#f97316"/>
    <rect x="318" y="268" width="24" height="24" rx="3" fill="#f97316"/>
    {txt(315, 344, "WAGO", size=12, fill="#ffffff", weight="700")}
  </g>
  <!-- Bright yellow/orange spark star right at the WAGO entry -->
  <polygon points="248,262 254,280 272,276 258,290 270,306 252,298 242,316 240,296 222,298 236,284 228,268 244,278" fill="#facc15" stroke="#dc2626" stroke-width="2"/>
  {txt(248, 246, "SPARK!", size=13, fill="#dc2626", weight="700")}

  <rect x="56" y="454" width="310" height="184" rx="10" fill="#ffffff" stroke="#fca5a5" stroke-width="1.6"/>
  {mtxt(211, 546, [
      "Why it sparks every single time:",
      "• Empty DC-DC & MPT capacitors",
      "  pull a huge surge at 54.6 V",
      "• Burns WAGO copper contacts",
      "• Risky exposed live copper",
      "→ Leave WAGO clamped forever!"
  ], size=12.4, fill="#7f1d1d", weight="700", lh=23)}

  <line x1="393" y1="360" x2="421" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- Card 2: BEST FIX — 2P 16A/20A DC Breaker -->
  <rect x="426" y="106" width="354" height="556" rx="14" fill="#f0fdf4" stroke="#22c55e" stroke-width="2.2"/>
  {txt(603, 144, "2 · Add 2P DC ON/OFF Breaker", size=15.5, fill="#15803d", weight="700")}

  <rect x="456" y="172" width="294" height="28" rx="14" fill="#dcfce7"/>
  {txt(603, 190, "TOMZN 2P 16 A or 20 A · ₱160–₱250", size=11.5, fill="#15803d", weight="700")}

  <!-- Vertical clean path: Battery -> 15A Fuse -> 2P DC MCB -> WAGO W1/W2 -->
  <rect x="524" y="214" width="158" height="44" rx="8" fill="#1e293b"/>
  {txt(603, 241, "48 V Pack (+ / −)", size=12, fill="#ffffff", weight="700")}
  <line x1="566" y1="258" x2="566" y2="294" stroke="#dc2626" stroke-width="4"/>
  <line x1="640" y1="258" x2="640" y2="294" stroke="#1e293b" stroke-width="4"/>
  <rect x="536" y="266" width="60" height="20" rx="4" fill="#fef3c7" stroke="#d97706" stroke-width="1.4"/>
  {txt(566, 280, "15A Fuse", size=9.5, fill="#92400e", weight="700")}

  <!-- 2P DC Breaker -->
  <g filter="url(#sh)">
    <rect x="536" y="294" width="134" height="122" rx="7" fill="url(#g-breaker)" stroke="#15803d" stroke-width="2.2"/>
    <line x1="603" y1="294" x2="603" y2="416" stroke="#94a3b8" stroke-width="1.3"/>
    <circle cx="566" cy="312" r="8" fill="url(#g-metal)" stroke="#334155" stroke-width="1.4"/>
    <circle cx="640" cy="312" r="8" fill="url(#g-metal)" stroke="#334155" stroke-width="1.4"/>
    <rect x="550" y="340" width="106" height="32" rx="5" fill="#15803d"/>
    {txt(603, 360, "ON / OFF", size=12, fill="#ffffff", weight="700")}
    <circle cx="566" cy="398" r="8" fill="url(#g-metal)" stroke="#334155" stroke-width="1.4"/>
    <circle cx="640" cy="398" r="8" fill="url(#g-metal)" stroke="#334155" stroke-width="1.4"/>
  </g>
  <line x1="566" y1="416" x2="566" y2="454" stroke="#dc2626" stroke-width="4"/>
  <line x1="640" y1="416" x2="640" y2="454" stroke="#1e293b" stroke-width="4"/>

  <rect x="518" y="454" width="170" height="44" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/>
  {txt(603, 480, "W1 (+) / W2 (−) WAGOs", size=11.5, fill="#1e3a8a", weight="700")}

  <rect x="448" y="518" width="310" height="120" rx="10" fill="#ffffff" stroke="#86efac" stroke-width="1.6"/>
  {mtxt(603, 578, [
      "✓ Real DC magnetic arc-chute inside",
      "✓ Isolates BOTH (+) and (−) together",
      "✓ WAGO wires never unplugged again!",
      "✓ 1-finger flip ON/OFF while testing"
  ], size=12.4, fill="#14532d", weight="700", lh=23)}

  <line x1="785" y1="360" x2="813" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- Card 3: Optional XT90-S Anti-Spark Removable Plug -->
  <rect x="818" y="106" width="354" height="556" rx="14" fill="#f8fafc" stroke="#e2e8f0" stroke-width="2"/>
  {txt(995, 144, "3 · Bonus: XT90-S Anti-Spark", size=15.5, fill="#0f172a", weight="700")}

  <rect x="854" y="172" width="282" height="28" rx="14" fill="#fef9c3"/>
  {txt(995, 190, "Optional · ₱90–₱150/pair (Shopee)", size=11.5, fill="#854d0e", weight="700")}

  <!-- XT90-S yellow plug with green anti-spark tip -->
  <g filter="url(#sh)">
    <rect x="844" y="294" width="58" height="14" rx="2" fill="url(#g-red)"/>
    <rect x="844" y="330" width="58" height="14" rx="2" fill="url(#g-blk)"/>
    <rect x="902" y="280" width="70" height="78" rx="8" fill="#eab308" stroke="#854d0e" stroke-width="2"/>
    {txt(937, 324, "XT90", size=12.5, fill="#0f172a", weight="700")}
    <!-- Green anti-spark pre-charge collar -->
    <rect x="972" y="288" width="22" height="62" rx="4" fill="#16a34a" stroke="#14532d" stroke-width="1.8"/>
    <rect x="1024" y="280" width="70" height="78" rx="8" fill="#eab308" stroke="#854d0e" stroke-width="2"/>
    {txt(1059, 324, "PLUG", size=12.5, fill="#0f172a", weight="700")}
    <rect x="1094" y="294" width="54" height="14" rx="2" fill="url(#g-red)"/>
    <rect x="1094" y="330" width="54" height="14" rx="2" fill="url(#g-blk)"/>
  </g>
  <line x1="983" y1="288" x2="983" y2="252" stroke="#15803d" stroke-width="2"/>
  <rect x="886" y="220" width="218" height="30" rx="8" fill="#dcfce7" stroke="#22c55e" stroke-width="1.3"/>
  {txt(995, 240, "Green Tip = Built-in Pre-Charge R", size=11, fill="#14532d", weight="700")}

  <rect x="840" y="454" width="310" height="184" rx="10" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.6"/>
  {mtxt(995, 546, [
      "Best if you carry the 48 V pack:",
      "• Green tip touches first through",
      "  an internal resistor → soft-charges",
      "  capacitors with ZERO spark!",
      "• Still turn 2P Breaker OFF first",
      "  before unplugging the pack!"
  ], size=12.4, fill="#334155", weight="700", lh=23)}

  <line x1="1177" y1="360" x2="1205" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- Card 4: Safe Bench Power-Up Routine -->
  <rect x="1210" y="106" width="356" height="556" rx="14" fill="#eff6ff" stroke="#93c5fd" stroke-width="2.2"/>
  {txt(1388, 144, "4 · Safe Daily Bench Routine", size=15.5, fill="#1e3a8a", weight="700")}

  <rect x="1232" y="182" width="312" height="92" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6"/>
  {mtxt(1388, 228, ["STEP A · WIRING / CHANGES", "Flip 48 V Breaker OFF + PV Breaker OFF", "Unplug USB before touching wires"], size=12, fill="#0f172a", weight="700", lh=22)}

  <rect x="1232" y="294" width="312" height="92" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.6"/>
  {mtxt(1388, 340, ["STEP B · USB UPLOAD ONLY", "Keep 48 V Breaker OFF (or remove", "HCW 5V jumper — NEVER join 5V!)"], size=12, fill="#0f172a", weight="700", lh=22)}

  <rect x="1232" y="406" width="312" height="92" rx="10" fill="#f0fdf4" stroke="#86efac" stroke-width="1.8"/>
  {mtxt(1388, 452, ["STEP C · LIVE BATTERY TEST", "Unplug USB → Flip 48 V Breaker ON!", "Clean click inside breaker · Zero sparks"], size=12, fill="#14532d", weight="700", lh=22)}

  <rect x="1232" y="520" width="312" height="118" rx="10" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.6"/>
  {mtxt(1388, 579, ["✗ NEVER DO THIS:", "• Never flip ON while USB + HCW 5V", "  are both connected at once", "• Never use a 12V car toggle switch!"], size=12, fill="#991b1b", weight="700", lh=22)}
</svg>'''


def main() -> None:
    files = {
        "01_mc4_factory_cut_to_breaker.svg": build_01_mc4(),
        "02_ferrule_crimp_and_breaker_seating.svg": build_02_ferrule(),
        "03_shunt_ring_lug_and_sense_stack.svg": build_03_shunt(),
        "04_vawt_standalone_multimeter_triage.svg": build_04_vawt(),
        "05_hsts016l_wiring_and_ampere_turns_cal.svg": build_05_hsts016l(),
        "06_48v_battery_on_off_breaker_antispark.svg": build_06_battery_switch(),
    }
    for name, content in files.items():
        p = OUT_DIR / name
        p.write_text(content, encoding="utf-8")
        print(f"Wrote {p}")


if __name__ == "__main__":
    main()
