#!/usr/bin/env python3
"""
Builds/updates 5 crisp, IKEA-style, low-text 1600x700 hardware visual guides:
  - 03_shunt_ring_lug_and_sense_stack.svg      (FIXED: 2 BIG SCREWS + 2 SMALL SCREWS, not hex bolts!)
  - 08_diy_crimping_all_items_with_pliers.svg  (NEW: DIY plier crimping for Ring Lugs, Ferrules, Fork Lugs)
  - 09_xt90s_antispark_soldering_guide.svg     (NEW: XT90-S soldering — NOT crimping! + Female-on-Battery rule)
  - 10_esp32_usb_upload_5v_jumper_gpio_check.svg (NEW: Safe USB upload, remove HCW 5V jumper, GPIO26/27 0V check)
  - 11_mpt7210a_daylight_setup_and_10x38_fuses.svg (NEW: 10x38 1000VDC fuse holders + MPT-7210A daylight setup)
"""
from pathlib import Path
from html import escape

OUT_DIR = Path(__file__).resolve().parents[3] / "public" / "ops-visuals"
OUT_DIR.mkdir(parents=True, exist_ok=True)

COMMON_DEFS = """
  <defs>
    <linearGradient id="g-metal" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#94a3b8"/>
      <stop offset="35%" stop-color="#f8fafc"/>
      <stop offset="70%" stop-color="#cbd5e1"/>
      <stop offset="100%" stop-color="#64748b"/>
    </linearGradient>
    <linearGradient id="g-brass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#a16207"/>
      <stop offset="30%" stop-color="#fde047"/>
      <stop offset="70%" stop-color="#eab308"/>
      <stop offset="100%" stop-color="#854d0e"/>
    </linearGradient>
    <linearGradient id="g-copper" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#9a3412"/>
      <stop offset="35%" stop-color="#fb923c"/>
      <stop offset="70%" stop-color="#ea580c"/>
      <stop offset="100%" stop-color="#7c2d12"/>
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
    <linearGradient id="g-xt" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#facc15"/>
      <stop offset="60%" stop-color="#eab308"/>
      <stop offset="100%" stop-color="#ca8a04"/>
    </linearGradient>
    <linearGradient id="g-dmm" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fde047"/>
      <stop offset="100%" stop-color="#eab308"/>
    </linearGradient>
    <filter id="sh" x="-10%" y="-10%" width="125%" height="125%">
      <feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#0f172a" flood-opacity="0.12"/>
    </filter>
    <marker id="arr-dark" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#475569"/>
    </marker>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#2563eb"/>
    </marker>
    <marker id="arr-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#15803d"/>
    </marker>
  </defs>
"""

FONT = "DejaVu Sans, Arial, Helvetica, sans-serif"


def header(num: str, title: str, sub: str) -> str:
    return f"""
  <rect width="1600" height="700" fill="#ffffff"/>
  <rect width="1600" height="82" fill="#ffffff"/>
  <line x1="0" y1="82" x2="1600" y2="82" stroke="#e2e8f0" stroke-width="2"/>
  <rect x="34" y="22" width="42" height="38" rx="10" fill="#0f172a"/>
  <text x="55" y="47" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="700" fill="#ffffff">{escape(num)}</text>
  <text x="92" y="41" text-anchor="start" font-family="{FONT}" font-size="21.5" font-weight="700" fill="#0f172a">{escape(title)}</text>
  <text x="92" y="65" text-anchor="start" font-family="{FONT}" font-size="13.5" font-weight="400" fill="#64748b">{escape(sub)}</text>
"""


def phillips_screw(cx: float, cy: float, r: float, stroke_w: float = 2.0) -> str:
    """Draws a realistic round Phillips/slotted pan-head screw from top view."""
    arm = r * 0.56
    return f"""
    <circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#g-metal)" stroke="#334155" stroke-width="1.8"/>
    <circle cx="{cx}" cy="{cy}" r="{r*0.76:.1f}" fill="none" stroke="#94a3b8" stroke-width="1"/>
    <line x1="{cx-arm:.1f}" y1="{cy}" x2="{cx+arm:.1f}" y2="{cy}" stroke="#334155" stroke-width="{stroke_w}" stroke-linecap="round"/>
    <line x1="{cx}" y1="{cy-arm:.1f}" x2="{cx}" y2="{cy+arm:.1f}" stroke="#334155" stroke-width="{stroke_w}" stroke-linecap="round"/>
"""


def svg_wrap(body: str) -> str:
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="700" viewBox="0 0 1600 700">{COMMON_DEFS}{body}</svg>\n'


# =============================================================================
# GUIDE 3 (FIXED): 50 A SHUNT WITH 2 BIG SCREWS + 2 SMALL SCREWS (NOT BOLTS!)
# =============================================================================
def build_guide_03():
    body = header(
        "3",
        "50 A SHUNT WIRING — 2 BIG SCREWS (THICK) + 2 SMALL SCREWS (THIN PZEM)",
        "Updated for your actual FL-2 shunt: 2 BIG Phillips screws on outer brass blocks + 2 SMALL inner sense screws (no hex bolts)."
    )
    body += f"""
  <!-- CARD 1: TOP-DOWN REAL SHUNT DIAGRAM (2 BIG SCREWS + 2 SMALL SCREWS) -->
  <rect x="34" y="106" width="546" height="556" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2.2"/>
  <text x="307" y="144" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="#0f172a">1 · Top View of Your 50 A Shunt</text>
  <rect x="112" y="162" width="390" height="28" rx="14" fill="#e2e8f0"/>
  <text x="307" y="180" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#334155">2 Outer BIG Screws (Power) · 2 Inner SMALL Screws (PZEM)</text>

  <!-- Black base plate -->
  <g filter="url(#sh)">
    <rect x="74" y="250" width="466" height="128" rx="10" fill="#1e293b" stroke="#0f172a" stroke-width="2"/>
    <!-- Left brass block -->
    <rect x="94" y="268" width="144" height="92" rx="5" fill="url(#g-brass)" stroke="#854d0e" stroke-width="1.8"/>
    <!-- Right brass block -->
    <rect x="376" y="268" width="144" height="92" rx="5" fill="url(#g-brass)" stroke="#854d0e" stroke-width="1.8"/>
    <!-- Manganin copper-alloy bars across center -->
    <rect x="238" y="280" width="138" height="16" rx="2" fill="url(#g-copper)" stroke="#7c2d12" stroke-width="1.2"/>
    <rect x="238" y="306" width="138" height="16" rx="2" fill="url(#g-copper)" stroke="#7c2d12" stroke-width="1.2"/>
    <rect x="238" y="332" width="138" height="16" rx="2" fill="url(#g-copper)" stroke="#7c2d12" stroke-width="1.2"/>
  </g>

  <!-- Left Thick Wire + Ring Lug under BIG SCREW 1 -->
  <rect x="44" y="304" width="76" height="20" rx="3" fill="url(#g-blk)"/>
  <circle cx="144" cy="314" r="28" fill="url(#g-copper)" stroke="#7c2d12" stroke-width="1.8"/>
  {phillips_screw(144, 314, 18, 3.0)}

  <!-- Right Thick Wire + Ring Lug under BIG SCREW 2 -->
  <rect x="494" y="304" width="76" height="20" rx="3" fill="url(#g-blk)"/>
  <circle cx="470" cy="314" r="28" fill="url(#g-copper)" stroke="#7c2d12" stroke-width="1.8"/>
  {phillips_screw(470, 314, 18, 3.0)}

  <!-- 2 Inner SMALL Screws -->
  {phillips_screw(214, 314, 9.5, 1.8)}
  {phillips_screw(400, 314, 9.5, 1.8)}

  <!-- Thin PZEM Sense Wires dropping cleanly from the 2 small screws -->
  <line x1="214" y1="324" x2="214" y2="412" stroke="#1e293b" stroke-width="3.2"/>
  <line x1="214" y1="324" x2="202" y2="412" stroke="#2563eb" stroke-width="2.6"/>
  <line x1="400" y1="324" x2="400" y2="412" stroke="#dc2626" stroke-width="3.2"/>

  <!-- Callouts above Big Screws -->
  <text x="144" y="218" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#0f172a">BIG SCREW 1</text>
  <text x="144" y="234" text-anchor="middle" font-family="{FONT}" font-size="10.2" fill="#475569">Thick Solar/MPT (−)</text>
  <text x="470" y="218" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#0f172a">BIG SCREW 2</text>
  <text x="470" y="234" text-anchor="middle" font-family="{FONT}" font-size="10.2" fill="#475569">Thick Battery/WAGO (−)</text>

  <!-- Callouts below Small Screws -->
  <rect x="116" y="414" width="166" height="44" rx="8" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.4"/>
  <text x="199" y="432" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#1d4ed8">SMALL SCREW 1</text>
  <text x="199" y="448" text-anchor="middle" font-family="{FONT}" font-size="9.8" fill="#1e40af">Thin PZEM S− &amp; VB−</text>

  <rect x="330" y="414" width="144" height="44" rx="8" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.4"/>
  <text x="402" y="432" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#b91c1c">SMALL SCREW 2</text>
  <text x="402" y="448" text-anchor="middle" font-family="{FONT}" font-size="9.8" fill="#991b1b">Thin PZEM S+ (22 AWG)</text>

  <!-- Bottom note -->
  <rect x="58" y="482" width="498" height="156" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="307" y="516" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#0f172a">
    <tspan x="307" dy="0">Why bare thick wires kept slipping off your big screws:</tspan>
    <tspan x="307" dy="25" font-weight="400" fill="#334155">• 10–12 AWG stranded wire splays outward as the round screw head turns.</tspan>
    <tspan x="307" dy="22" font-weight="400" fill="#334155">• A flat Copper Ring Lug traps ALL strands in a solid closed eye!</tspan>
    <tspan x="307" dy="25" fill="#15803d">• No crimper? Local auto-shop crimps 2 lugs for ₱20–₱50 — OR see</tspan>
    <tspan x="307" dy="20" fill="#1d4ed8">  Visual Guide #8 for how to crimp it yourself with regular pliers!</tspan>
  </text>

  <line x1="586" y1="360" x2="612" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- CARD 2: SIDE STACK ORDER UNDER BIG SCREW -->
  <rect x="618" y="106" width="456" height="556" rx="14" fill="#f0fdf4" stroke="#22c55e" stroke-width="2.2"/>
  <text x="846" y="144" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="#15803d">2 · Exact Screw Stack (Side View)</text>
  <rect x="688" y="162" width="316" height="28" rx="14" fill="#dcfce7"/>
  <text x="846" y="180" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#15803d">Ring Lug FLAT Directly on Brass!</text>

  <!-- Big Phillips Screw Head (Side Profile) -->
  <g filter="url(#sh)">
    <!-- Pan head dome -->
    <path d="M 790 250 Q 790 226 822 226 Q 854 226 854 250 Z" fill="url(#g-metal)" stroke="#334155" stroke-width="2"/>
    <rect x="816" y="226" width="12" height="10" fill="#475569"/>
    <!-- Screw shaft -->
    <rect x="811" y="250" width="22" height="132" fill="url(#g-metal)" stroke="#334155" stroke-width="1.6"/>
  </g>
  <!-- Spring washer + Flat washer ABOVE lug -->
  <rect x="784" y="256" width="76" height="10" rx="2" fill="#94a3b8" stroke="#334155" stroke-width="1.4"/>
  <!-- Copper Ring Lug sitting directly on brass -->
  <rect x="772" y="272" width="100" height="14" rx="2" fill="url(#g-copper)" stroke="#7c2d12" stroke-width="1.8"/>
  <rect x="650" y="271" width="126" height="16" rx="3" fill="url(#g-blk)"/>
  <rect x="742" y="269" width="34" height="20" rx="3" fill="#dc2626"/>
  <!-- Brass Shunt Block below -->
  <rect x="720" y="288" width="204" height="72" rx="5" fill="url(#g-brass)" stroke="#854d0e" stroke-width="2"/>
  <text x="822" y="330" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#713f12">BRASS SHUNT BLOCK</text>
  <!-- Black insulator base -->
  <rect x="706" y="360" width="232" height="32" rx="5" fill="#1e293b"/>

  <!-- Labels with leader arrows -->
  <text x="888" y="242" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#0f172a">1. Big Screw Head</text>
  <text x="888" y="264" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#475569">2. Washer (ON TOP)</text>
  <text x="888" y="284" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#c2410c">3. Ring Lug (FLAT)</text>
  <text x="934" y="328" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#854d0e">4. Brass Base</text>

  <!-- Step box -->
  <rect x="642" y="424" width="408" height="214" rx="10" fill="#ffffff" stroke="#86efac" stroke-width="1.6"/>
  <text x="846" y="458" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#14532d">
    <tspan x="846" dy="0">Step-by-Step Assembly:</tspan>
    <tspan x="846" dy="27" font-weight="400" fill="#1e293b">1. Measure the Big Screw thread with caliper</tspan>
    <tspan x="846" dy="20" font-weight="400" fill="#1e293b">   (usually M6 = 6 mm or M8 = 8 mm) before buying lugs.</tspan>
    <tspan x="846" dy="25" font-weight="400" fill="#1e293b">2. Remove big screw + washer completely.</tspan>
    <tspan x="846" dy="25" font-weight="400" fill="#1e293b">3. Place Ring Lug FLAT directly onto the brass block.</tspan>
    <tspan x="846" dy="25" font-weight="400" fill="#1e293b">4. Put washer + Big Screw ON TOP and tighten solid</tspan>
    <tspan x="846" dy="20" font-weight="400" fill="#1e293b">   with a properly sized Phillips #2/#3 screwdriver.</tspan>
  </text>

  <line x1="1080" y1="360" x2="1106" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- CARD 3: CORRECT vs WRONG -->
  <rect x="1112" y="106" width="454" height="556" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2.2"/>
  <text x="1339" y="144" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="#0f172a">3 · Inspect Before Powering On</text>

  <rect x="1136" y="172" width="406" height="224" rx="12" fill="#f0fdf4" stroke="#4ade80" stroke-width="2"/>
  <text x="1339" y="206" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="#15803d">✓ CORRECT</text>
  <text x="1339" y="238" text-anchor="middle" font-family="{FONT}" font-size="12.2" font-weight="600" fill="#14532d">
    <tspan x="1339" dy="0">• Thick wires in closed copper ring lugs</tspan>
    <tspan x="1339" dy="28">• Ring eye flat on brass (washer ON TOP)</tspan>
    <tspan x="1339" dy="28">• Big screws tight — zero wobble on tug</tspan>
    <tspan x="1339" dy="28">• Thin 22 AWG PZEM wires in small lugs</tspan>
    <tspan x="1339" dy="28">  neatly under the 2 small inner screws</tspan>
    <tspan x="1339" dy="28">• Zero stray copper strands near center</tspan>
  </text>

  <rect x="1136" y="416" width="406" height="222" rx="12" fill="#fef2f2" stroke="#f87171" stroke-width="2"/>
  <text x="1339" y="450" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="#b91c1c">✗ WRONG (Fix Immediately!)</text>
  <text x="1339" y="482" text-anchor="middle" font-family="{FONT}" font-size="12.2" font-weight="600" fill="#7f1d1d">
    <tspan x="1339" dy="0">• Bare stranded wire looped under screw</tspan>
    <tspan x="1339" dy="28">• Putting a steel washer UNDER the lug</tspan>
    <tspan x="1339" dy="28">  (raises resistance and heats up!)</tspan>
    <tspan x="1339" dy="28">• Landing thin PZEM wires on big screws</tspan>
    <tspan x="1339" dy="28">• Stripped wire touching both small screws</tspan>
    <tspan x="1339" dy="28">• Using a tiny screwdriver that strips head</tspan>
  </text>
"""
    (OUT_DIR / "03_shunt_ring_lug_and_sense_stack.svg").write_text(svg_wrap(body), encoding="utf-8")


# =============================================================================
# GUIDE 8 (NEW): DIY CRIMPING EVERY ITEM USING ONLY OWNED PLIERS + IRON
# =============================================================================
def build_guide_08():
    body = header(
        "8",
        "DIY CRIMPING WITH YOUR OWN PLIERS — EVERY TERMINATION TYPE",
        "No specialty crimper? Use your owned regular pliers, long-nose pliers, soldering iron & lighter cleanly for every crimp part."
    )
    body += f"""
  <!-- CARD 1: HEAVY COPPER RING LUG (10-12 AWG) -->
  <rect x="34" y="106" width="354" height="556" rx="14" fill="#fffbeb" stroke="#f59e0b" stroke-width="2.2"/>
  <text x="211" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#92400e">1 · Copper Ring Lug (Shunt)</text>
  <rect x="66" y="164" width="290" height="28" rx="14" fill="#fef3c7"/>
  <text x="211" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#92400e">10–12 AWG · SC4 / SC6 Copper Lug</text>

  <!-- Illustration: Ring lug + 2 indent bites + solder peek + heat-shrink -->
  <g filter="url(#sh)">
    <!-- Wire -->
    <rect x="58" y="264" width="84" height="24" rx="3" fill="url(#g-blk)"/>
    <!-- Heat-shrink collar -->
    <rect x="132" y="261" width="34" height="30" rx="3" fill="#dc2626" opacity="0.88"/>
    <!-- Copper lug barrel -->
    <rect x="164" y="263" width="86" height="26" rx="3" fill="url(#g-copper)" stroke="#7c2d12" stroke-width="1.8"/>
    <!-- Two deep crimp indents -->
    <rect x="182" y="263" width="14" height="26" fill="#7c2d12" opacity="0.55"/>
    <rect x="212" y="263" width="14" height="26" fill="#7c2d12" opacity="0.55"/>
    <!-- Inspection peek window -->
    <circle cx="242" cy="276" r="4.5" fill="#94a3b8" stroke="#475569" stroke-width="1"/>
    <!-- Ring eye -->
    <circle cx="294" cy="276" r="34" fill="url(#g-copper)" stroke="#7c2d12" stroke-width="1.8"/>
    <circle cx="294" cy="276" r="14" fill="#fffbeb" stroke="#7c2d12" stroke-width="1.8"/>
  </g>
  <!-- Plier squeeze arrows -->
  <line x1="189" y1="226" x2="189" y2="258" stroke="#b45309" stroke-width="2.4" marker-end="url(#arr-dark)"/>
  <line x1="219" y1="226" x2="219" y2="258" stroke="#b45309" stroke-width="2.4" marker-end="url(#arr-dark)"/>
  <text x="204" y="218" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#92400e">2 Firm Plier Crushes</text>

  <line x1="242" y1="316" x2="242" y2="286" stroke="#2563eb" stroke-width="2" marker-end="url(#arr-blue)"/>
  <text x="266" y="330" text-anchor="middle" font-family="{FONT}" font-size="10.0" font-weight="700" fill="#1d4ed8">Optional: flow solder</text>
  <text x="266" y="344" text-anchor="middle" font-family="{FONT}" font-size="9.4" fill="#1e40af">in peek hole after crimp</text>

  <text x="112" y="330" text-anchor="middle" font-family="{FONT}" font-size="10.0" font-weight="700" fill="#b91c1c">Heat-shrink</text>
  <text x="112" y="344" text-anchor="middle" font-family="{FONT}" font-size="9.4" fill="#7f1d1d">(seal w/ lighter)</text>

  <rect x="56" y="378" width="310" height="260" rx="10" fill="#ffffff" stroke="#fcd34d" stroke-width="1.6"/>
  <text x="211" y="408" text-anchor="middle" font-family="{FONT}" font-size="11.8" font-weight="700" fill="#78350f">
    <tspan x="211" dy="0">Step-by-Step (Regular Pliers + Iron):</tspan>
    <tspan x="211" dy="25" font-weight="400" fill="#1e293b">1. Slide heat-shrink onto wire FIRST.</tspan>
    <tspan x="211" dy="22" font-weight="400" fill="#1e293b">2. Strip 11 mm clean copper; push in</tspan>
    <tspan x="211" dy="18" font-weight="400" fill="#1e293b">   until copper shows at peek hole.</tspan>
    <tspan x="211" dy="22" font-weight="400" fill="#1e293b">3. Use regular pliers' inner serrated</tspan>
    <tspan x="211" dy="18" font-weight="400" fill="#1e293b">   grip (or flat screwdriver + tap)</tspan>
    <tspan x="211" dy="18" font-weight="400" fill="#1e293b">   to crush barrel hard in 2 spots.</tspan>
    <tspan x="211" dy="22" font-weight="400" fill="#1e293b">4. Optional extra lock: touch hot iron</tspan>
    <tspan x="211" dy="18" font-weight="400" fill="#1e293b">   + solder to peek hole (keep ring</tspan>
    <tspan x="211" dy="18" font-weight="400" fill="#1e293b">   face clean!), then shrink sleeve.</tspan>
    <tspan x="211" dy="24" fill="#15803d">5. Tug hard! Zero slip = PASS.</tspan>
  </text>

  <!-- CARD 2: BOOTLACE FERRULES (BREAKER & ISOLATOR) -->
  <rect x="426" y="106" width="354" height="556" rx="14" fill="#eff6ff" stroke="#3b82f6" stroke-width="2.2"/>
  <text x="603" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#1d4ed8">2 · Bootlace Ferrule (Breaker)</text>
  <rect x="458" y="164" width="290" height="28" rx="14" fill="#dbeafe"/>
  <text x="603" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#1e40af">E4012 / E6012 · NEVER Solder-Tin!</text>

  <!-- Illustration: Ferrule side view + 2-axis squeeze cross section -->
  <g filter="url(#sh)">
    <rect x="452" y="256" width="84" height="22" rx="3" fill="url(#g-red)"/>
    <!-- Plastic funnel collar -->
    <polygon points="534,250 568,255 568,279 534,284" fill="#2563eb" stroke="#1e3a8a" stroke-width="1.6"/>
    <!-- Tinned copper ferrule tube -->
    <rect x="568" y="258" width="96" height="18" rx="2" fill="url(#g-metal)" stroke="#475569" stroke-width="1.6"/>
    <!-- Copper flush at tip -->
    <rect x="664" y="260" width="4" height="14" fill="url(#g-copper)"/>
  </g>
  <!-- Cross-section square squeeze diagram -->
  <rect x="698" y="246" width="46" height="46" rx="8" fill="#ffffff" stroke="#93c5fd" stroke-width="1.6"/>
  <rect x="711" y="259" width="20" height="20" rx="3" fill="url(#g-metal)" stroke="#1d4ed8" stroke-width="1.8"/>
  <line x1="721" y1="234" x2="721" y2="254" stroke="#1d4ed8" stroke-width="2" marker-end="url(#arr-blue)"/>
  <line x1="756" y1="269" x2="736" y2="269" stroke="#1d4ed8" stroke-width="2" marker-end="url(#arr-blue)"/>
  <text x="721" y="308" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#1d4ed8">Squeeze 2 sides</text>
  <text x="721" y="320" text-anchor="middle" font-family="{FONT}" font-size="9.2" fill="#1e40af">(compact square!)</text>

  <text x="580" y="236" text-anchor="middle" font-family="{FONT}" font-size="10.2" font-weight="700" fill="#1e3a8a">12 mm strip · copper flush at tip</text>
  <rect x="462" y="330" width="280" height="26" rx="6" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.2"/>
  <text x="602" y="347" text-anchor="middle" font-family="{FONT}" font-size="10.2" font-weight="700" fill="#b91c1c">NEVER put solder inside a breaker ferrule!</text>

  <rect x="448" y="378" width="310" height="260" rx="10" fill="#ffffff" stroke="#93c5fd" stroke-width="1.6"/>
  <text x="603" y="408" text-anchor="middle" font-family="{FONT}" font-size="11.8" font-weight="700" fill="#1e3a8a">
    <tspan x="603" dy="0">Step-by-Step (Long-Nose Pliers):</tspan>
    <tspan x="603" dy="25" font-weight="400" fill="#1e293b">1. Strip 12 mm straight (do NOT twist</tspan>
    <tspan x="603" dy="18" font-weight="400" fill="#1e293b">   copper strands into a fat ball).</tspan>
    <tspan x="603" dy="22" font-weight="400" fill="#1e293b">2. Slide ferrule on until jacket seats</tspan>
    <tspan x="603" dy="18" font-weight="400" fill="#1e293b">   inside collar &amp; copper reaches tip.</tspan>
    <tspan x="603" dy="22" font-weight="400" fill="#1e293b">3. Use flat long-nose jaws to squeeze</tspan>
    <tspan x="603" dy="18" font-weight="400" fill="#1e293b">   top-to-bottom, then rotate 90° and</tspan>
    <tspan x="603" dy="18" font-weight="400" fill="#1e293b">   squeeze left-to-right (stays compact!).</tspan>
    <tspan x="603" dy="22" font-weight="400" fill="#1e293b">4. Tug plastic collar → zero slip.</tspan>
    <tspan x="603" dy="22" fill="#15803d">5. Breaker cage finishes final clamp!</tspan>
  </text>

  <!-- CARD 3: SMALL FORK / RING LUGS (22 AWG PZEM SENSE) -->
  <rect x="818" y="106" width="354" height="556" rx="14" fill="#f0fdf4" stroke="#22c55e" stroke-width="2.2"/>
  <text x="995" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#15803d">3 · Small Lug (22 AWG PZEM)</text>
  <rect x="850" y="164" width="290" height="28" rx="14" fill="#dcfce7"/>
  <text x="995" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#166534">Red Insulated Fork/Ring · Fold Copper!</text>

  <!-- Fold-in-half trick illustration -->
  <rect x="854" y="210" width="282" height="54" rx="8" fill="#ffffff" stroke="#86efac" stroke-width="1.4"/>
  <text x="995" y="228" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#15803d">22 AWG Diskarte: Strip 10 mm &amp; Fold Back 2×</text>
  <rect x="876" y="240" width="76" height="10" rx="2" fill="#2563eb"/>
  <path d="M 952 243 L 998 243 Q 1004 245 998 248 L 960 248" fill="none" stroke="#ea580c" stroke-width="4" stroke-linecap="round"/>
  <text x="1068" y="249" text-anchor="middle" font-family="{FONT}" font-size="9.8" font-weight="700" fill="#c2410c">Doubled = Tight Grip!</text>

  <!-- Red insulated fork lug -->
  <g filter="url(#sh)">
    <rect x="860" y="298" width="78" height="10" rx="2" fill="#2563eb"/>
    <rect x="936" y="291" width="66" height="24" rx="5" fill="#ef4444" stroke="#991b1b" stroke-width="1.6"/>
    <!-- Two crush marks on red barrel -->
    <rect x="954" y="291" width="10" height="24" fill="#991b1b" opacity="0.5"/>
    <rect x="974" y="291" width="10" height="24" fill="#991b1b" opacity="0.5"/>
    <!-- Fork spade end -->
    <path d="M 1002 296 L 1034 296 Q 1044 282 1068 282 L 1084 282 L 1084 294 L 1054 294 Q 1048 303 1054 312 L 1084 312 L 1084 324 L 1068 324 Q 1044 324 1034 310 L 1002 310 Z"
          fill="url(#g-metal)" stroke="#475569" stroke-width="1.6"/>
  </g>
  <text x="969" y="340" text-anchor="middle" font-family="{FONT}" font-size="10.2" font-weight="700" fill="#b91c1c">Crush metal barrel ONLY</text>
  <text x="969" y="354" text-anchor="middle" font-family="{FONT}" font-size="9.6" fill="#475569">(Use flat jaw, NOT cutter blade!)</text>

  <rect x="840" y="378" width="310" height="260" rx="10" fill="#ffffff" stroke="#86efac" stroke-width="1.6"/>
  <text x="995" y="408" text-anchor="middle" font-family="{FONT}" font-size="11.8" font-weight="700" fill="#14532d">
    <tspan x="995" dy="0">Step-by-Step (Thin Sense Wires):</tspan>
    <tspan x="995" dy="25" font-weight="400" fill="#1e293b">1. Strip 10 mm of thin 22 AWG wire</tspan>
    <tspan x="995" dy="18" font-weight="400" fill="#1e293b">   and fold copper in half (2× thick!).</tspan>
    <tspan x="995" dy="22" font-weight="400" fill="#1e293b">2. Push doubled copper all the way</tspan>
    <tspan x="995" dy="18" font-weight="400" fill="#1e293b">   into the red metal inner barrel.</tspan>
    <tspan x="995" dy="22" font-weight="400" fill="#1e293b">3. Squeeze firmly twice with flat</tspan>
    <tspan x="995" dy="18" font-weight="400" fill="#1e293b">   plier jaws (avoid the cutter notch!).</tspan>
    <tspan x="995" dy="22" font-weight="400" fill="#1e293b">4. Pull hard on wire — must not budge.</tspan>
    <tspan x="995" dy="22" fill="#15803d">5. Slip fork under shunt Small Screw</tspan>
    <tspan x="995" dy="18" fill="#15803d">   and tighten snug!</tspan>
  </text>

  <!-- CARD 4: PASS / FAIL INSPECTION -->
  <rect x="1210" y="106" width="356" height="556" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2.2"/>
  <text x="1388" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#0f172a">4 · Plier-Crimp Pass / Fail</text>

  <rect x="1234" y="170" width="308" height="218" rx="10" fill="#f0fdf4" stroke="#4ade80" stroke-width="1.8"/>
  <text x="1388" y="200" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#15803d">
    <tspan x="1388" dy="0">✓ GOOD DIY CRIMP</tspan>
    <tspan x="1388" dy="27" font-size="11.6" fill="#14532d">• Passes hard 2-hand tug test</tspan>
    <tspan x="1388" dy="24" font-size="11.6" fill="#14532d">• Copper reaches tip / peek hole</tspan>
    <tspan x="1388" dy="24" font-size="11.6" fill="#14532d">• Zero loose stray strands outside</tspan>
    <tspan x="1388" dy="24" font-size="11.6" fill="#14532d">• Barrel intact (not sliced open)</tspan>
    <tspan x="1388" dy="24" font-size="11.6" fill="#14532d">• Heat-shrink sealed over ring collar</tspan>
    <tspan x="1388" dy="24" font-size="11.6" fill="#14532d">• Ferrules kept 100% solder-free</tspan>
  </text>

  <rect x="1234" y="406" width="308" height="232" rx="10" fill="#fef2f2" stroke="#f87171" stroke-width="1.8"/>
  <text x="1388" y="436" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#b91c1c">
    <tspan x="1388" dy="0">✗ BAD CRIMP (Cut &amp; Redo!)</tspan>
    <tspan x="1388" dy="27" font-size="11.6" fill="#7f1d1d">• Wire slides even 1 mm on tug</tspan>
    <tspan x="1388" dy="24" font-size="11.6" fill="#7f1d1d">• Crimped onto plastic jacket instead</tspan>
    <tspan x="1388" dy="20" font-size="11.6" fill="#7f1d1d">  of bare copper wire</tspan>
    <tspan x="1388" dy="24" font-size="11.6" fill="#7f1d1d">• Plier cutter blade nicked the barrel</tspan>
    <tspan x="1388" dy="24" font-size="11.6" fill="#7f1d1d">• Ferrule flattened too wide to fit</tspan>
    <tspan x="1388" dy="24" font-size="11.6" fill="#7f1d1d">• Solder blob on flat ring contact</tspan>
  </text>
"""
    (OUT_DIR / "08_diy_crimping_all_items_with_pliers.svg").write_text(svg_wrap(body), encoding="utf-8")


# =============================================================================
# GUIDE 9 (NEW): XT90-S ANTI-SPARK SOLDERING GUIDE (NEVER CRIMP XT90!)
# =============================================================================
def build_guide_09():
    body = header(
        "9",
        "XT90-S ANTI-SPARK PLUG — SOLDERING GUIDE (NEVER CRIMP AN XT90!)",
        "XT90-S connectors use solid brass SOLDER CUPS (not crimp barrels). You already own the soldering iron, heat-shrink & lighter!"
    )
    body += f"""
  <!-- CARD 1: POLARITY & SAFETY RULE -->
  <rect x="34" y="106" width="354" height="556" rx="14" fill="#fef2f2" stroke="#ef4444" stroke-width="2.2"/>
  <text x="211" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#b91c1c">1 · STOP: Solder Only + Polarity</text>
  <rect x="64" y="164" width="294" height="28" rx="14" fill="#fee2e2"/>
  <text x="211" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#991b1b">FEMALE on Battery · MALE on System</text>

  <!-- Battery Side (FEMALE - Safe Recessed Holes) -->
  <g filter="url(#sh)">
    <rect x="58" y="220" width="128" height="74" rx="10" fill="url(#g-xt)" stroke="#a16207" stroke-width="2"/>
    <circle cx="96" cy="257" r="14" fill="#1e293b" stroke="#854d0e" stroke-width="2"/>
    <circle cx="148" cy="257" r="14" fill="#1e293b" stroke="#854d0e" stroke-width="2"/>
    <text x="96" y="261" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#ef4444">+</text>
    <text x="148" y="261" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#f8fafc">−</text>
  </g>
  <text x="122" y="314" text-anchor="middle" font-family="{FONT}" font-size="10.8" font-weight="700" fill="#15803d">FEMALE (Recessed)</text>
  <text x="122" y="328" text-anchor="middle" font-family="{FONT}" font-size="9.8" fill="#166534">→ 48 V BATTERY SIDE</text>

  <!-- Load/Breaker Side (MALE - Green Anti-Spark Tip) -->
  <g filter="url(#sh)">
    <rect x="234" y="220" width="118" height="74" rx="10" fill="url(#g-xt)" stroke="#a16207" stroke-width="2"/>
    <rect x="214" y="224" width="22" height="66" rx="4" fill="#16a34a" stroke="#14532d" stroke-width="1.8"/>
    <text x="293" y="261" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#713f12">XT90-S</text>
  </g>
  <text x="284" y="314" text-anchor="middle" font-family="{FONT}" font-size="10.8" font-weight="700" fill="#1d4ed8">MALE (Green Tip)</text>
  <text x="284" y="328" text-anchor="middle" font-family="{FONT}" font-size="9.8" fill="#1e40af">→ BREAKER / WAGO SIDE</text>

  <rect x="56" y="362" width="310" height="276" rx="10" fill="#ffffff" stroke="#fca5a5" stroke-width="1.6"/>
  <text x="211" y="394" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#7f1d1d">
    <tspan x="211" dy="0">3 Rules Before Heating Iron:</tspan>
    <tspan x="211" dy="27" font-weight="400" fill="#1e293b">1. NEVER crimp XT90 cups with pliers!</tspan>
    <tspan x="211" dy="19" font-weight="400" fill="#1e293b">   Crushing ruins alignment &amp; overheats.</tspan>
    <tspan x="211" dy="25" font-weight="400" fill="#1e293b">2. ALWAYS put FEMALE (covered holes)</tspan>
    <tspan x="211" dy="19" font-weight="400" fill="#1e293b">   on the 48 V Battery so live pins</tspan>
    <tspan x="211" dy="19" font-weight="400" fill="#1e293b">   can never touch metal and short!</tspan>
    <tspan x="211" dy="25" font-weight="400" fill="#1e293b">3. Check molded (+) &amp; (−) on housing:</tspan>
    <tspan x="211" dy="19" font-weight="400" fill="#1e293b">   Flat edge = (+) RED</tspan>
    <tspan x="211" dy="19" font-weight="400" fill="#1e293b">   Pointed/beveled edge = (−) BLACK</tspan>
    <tspan x="211" dy="25" fill="#b91c1c">4. Slide heat-shrink on wire FIRST!</tspan>
  </text>

  <line x1="393" y1="360" x2="421" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- CARD 2: PREP, MATE HEAT-SINK & PRE-TIN -->
  <rect x="426" y="106" width="354" height="556" rx="14" fill="#eff6ff" stroke="#3b82f6" stroke-width="2.2"/>
  <text x="603" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#1d4ed8">2 · Prep &amp; Pre-Tin Wire + Cup</text>
  <rect x="458" y="164" width="290" height="28" rx="14" fill="#dbeafe"/>
  <text x="603" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#1e40af">Pro Diskarte: Plug Mate In While Hot!</text>

  <!-- Spare mated XT90 + brass solder cup exposed -->
  <g filter="url(#sh)">
    <!-- Spare plug on left (heat sink) -->
    <rect x="452" y="232" width="70" height="66" rx="8" fill="#cbd5e1" stroke="#64748b" stroke-width="1.8" stroke-dasharray="4 3"/>
    <text x="487" y="262" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#334155">Mated</text>
    <text x="487" y="276" text-anchor="middle" font-family="{FONT}" font-size="9.5" fill="#475569">Helper</text>
    <!-- Active yellow XT90 body -->
    <rect x="522" y="230" width="84" height="70" rx="8" fill="url(#g-xt)" stroke="#a16207" stroke-width="2"/>
    <text x="564" y="269" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#713f12">+  /  −</text>
    <!-- Two exposed half-moon brass solder cups -->
    <path d="M 606 238 L 650 238 Q 656 247 650 256 L 606 256 Z" fill="url(#g-brass)" stroke="#854d0e" stroke-width="1.6"/>
    <rect x="614" y="242" width="32" height="10" rx="3" fill="#cbd5e1"/>
    <path d="M 606 274 L 650 274 Q 656 283 650 292 L 606 292 Z" fill="url(#g-brass)" stroke="#854d0e" stroke-width="1.6"/>
    <rect x="614" y="278" width="32" height="10" rx="3" fill="#cbd5e1"/>
  </g>
  <!-- Pre-tinned red & black wires approaching -->
  <rect x="688" y="239" width="72" height="16" rx="3" fill="url(#g-red)"/>
  <rect x="670" y="241" width="20" height="12" rx="2" fill="url(#g-metal)" stroke="#475569" stroke-width="1"/>
  <rect x="688" y="275" width="72" height="16" rx="3" fill="url(#g-blk)"/>
  <rect x="670" y="277" width="20" height="12" rx="2" fill="url(#g-metal)" stroke="#475569" stroke-width="1"/>

  <text x="679" y="224" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="#1d4ed8">Strip 6–7 mm &amp; Pre-Tin</text>
  <text x="630" y="324" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="#854d0e">Half-fill brass cups with solder</text>

  <rect x="448" y="362" width="310" height="276" rx="10" fill="#ffffff" stroke="#93c5fd" stroke-width="1.6"/>
  <text x="603" y="394" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#1e3a8a">
    <tspan x="603" dy="0">Prep Steps (Before Joining):</tspan>
    <tspan x="603" dy="27" font-weight="400" fill="#1e293b">1. Plug the mating XT90 into the one</tspan>
    <tspan x="603" dy="19" font-weight="400" fill="#1e293b">   you're soldering so hot pins NEVER</tspan>
    <tspan x="603" dy="19" font-weight="400" fill="#1e293b">   melt crooked inside the yellow body!</tspan>
    <tspan x="603" dy="25" font-weight="400" fill="#1e293b">2. Slide rear snap-cap + 25 mm heat-</tspan>
    <tspan x="603" dy="19" font-weight="400" fill="#1e293b">   shrink tube onto BOTH wires NOW.</tspan>
    <tspan x="603" dy="25" font-weight="400" fill="#1e293b">3. Strip 6–7 mm copper (exact cup</tspan>
    <tspan x="603" dy="19" font-weight="400" fill="#1e293b">   length) &amp; pre-tin until glossy silver.</tspan>
    <tspan x="603" dy="25" font-weight="400" fill="#1e293b">4. Heat cup 3–5 s &amp; half-fill with</tspan>
    <tspan x="603" dy="19" font-weight="400" fill="#1e293b">   rosin-core solder (60/40 or 63/37).</tspan>
  </text>

  <line x1="785" y1="360" x2="813" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- CARD 3: JOIN, COOL & HEAT-SHRINK SEAL -->
  <rect x="818" y="106" width="354" height="556" rx="14" fill="#f0fdf4" stroke="#22c55e" stroke-width="2.2"/>
  <text x="995" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#15803d">3 · Fuse Wire Into Cup &amp; Seal</text>
  <rect x="850" y="164" width="290" height="28" rx="14" fill="#dcfce7"/>
  <text x="995" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#166534">Hold Still 5 Sec · Cover 100% of Brass</text>

  <!-- Finished sealed XT90-S -->
  <g filter="url(#sh)">
    <rect x="854" y="232" width="90" height="70" rx="8" fill="url(#g-xt)" stroke="#a16207" stroke-width="2"/>
    <text x="899" y="272" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#713f12">XT90-S</text>
    <!-- Red heat shrink tightly over + cup -->
    <rect x="942" y="237" width="60" height="22" rx="4" fill="#dc2626" stroke="#991b1b" stroke-width="1.6"/>
    <rect x="1002" y="240" width="132" height="16" rx="3" fill="url(#g-red)"/>
    <!-- Black heat shrink tightly over - cup -->
    <rect x="942" y="274" width="60" height="22" rx="4" fill="#0f172a" stroke="#020617" stroke-width="1.6"/>
    <rect x="1002" y="277" width="132" height="16" rx="3" fill="url(#g-blk)"/>
  </g>
  <text x="954" y="218" text-anchor="middle" font-family="{FONT}" font-size="10.2" font-weight="700" fill="#15803d">Heat-shrink flush to body!</text>
  <text x="1096" y="232" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="#b91c1c">(+) RED</text>
  <text x="1096" y="314" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="#1e293b">(−) BLACK</text>

  <rect x="840" y="362" width="310" height="276" rx="10" fill="#ffffff" stroke="#86efac" stroke-width="1.6"/>
  <text x="995" y="394" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#14532d">
    <tspan x="995" dy="0">Joining &amp; Sealing Steps:</tspan>
    <tspan x="995" dy="27" font-weight="400" fill="#1e293b">1. Touch hot iron tip to the OUTSIDE</tspan>
    <tspan x="995" dy="19" font-weight="400" fill="#1e293b">   of the (+) cup until solder melts.</tspan>
    <tspan x="995" dy="25" font-weight="400" fill="#1e293b">2. Press pre-tinned RED wire cleanly</tspan>
    <tspan x="995" dy="19" font-weight="400" fill="#1e293b">   into cup; lift iron &amp; hold STILL 5 s.</tspan>
    <tspan x="995" dy="25" font-weight="400" fill="#1e293b">3. Repeat for (−) BLACK wire. Let cool</tspan>
    <tspan x="995" dy="19" font-weight="400" fill="#1e293b">   30 s so nylon stays rock-solid.</tspan>
    <tspan x="995" dy="25" font-weight="400" fill="#1e293b">4. Slide heat-shrink right up against</tspan>
    <tspan x="995" dy="19" font-weight="400" fill="#1e293b">   yellow housing &amp; shrink with lighter.</tspan>
    <tspan x="995" dy="25" fill="#15803d">5. Snap rear cap shut (if included)!</tspan>
  </text>

  <line x1="1177" y1="360" x2="1205" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- CARD 4: DMM POLARITY CHECK + PASS/FAIL -->
  <rect x="1210" y="106" width="356" height="556" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2.2"/>
  <text x="1388" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#0f172a">4 · DMM Check Before Mating</text>

  <rect x="1234" y="170" width="308" height="218" rx="10" fill="#f0fdf4" stroke="#4ade80" stroke-width="1.8"/>
  <text x="1388" y="200" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#15803d">
    <tspan x="1388" dy="0">✓ READY TO PLUG IN</tspan>
    <tspan x="1388" dy="26" font-size="11.5" fill="#14532d">• Smooth shiny solder fillet in cup</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">• Zero exposed brass or bare copper</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">• Female on 48 V Battery; Male on load</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">• DMM (DCV 200) on Female (+) &amp; (−)</tspan>
    <tspan x="1388" dy="20" font-size="11.5" fill="#14532d">  reads POSITIVE +48 to +54.6 V!</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">• 2P DC Breaker is OFF before mating</tspan>
  </text>

  <rect x="1234" y="406" width="308" height="232" rx="10" fill="#fef2f2" stroke="#f87171" stroke-width="1.8"/>
  <text x="1388" y="436" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#b91c1c">
    <tspan x="1388" dy="0">✗ STOP — DO NOT PLUG IN!</tspan>
    <tspan x="1388" dy="26" font-size="11.5" fill="#7f1d1d">• DMM shows NEGATIVE (−54.6 V)!</tspan>
    <tspan x="1388" dy="20" font-size="11.5" fill="#7f1d1d">  (Reversed wires will fry converters!)</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#7f1d1d">• Crushed cup with pliers (loose fit)</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#7f1d1d">• Dull/cracked cold solder joint</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#7f1d1d">• Forgot heat-shrink or exposed pins</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#7f1d1d">  on live 48 V battery side</tspan>
  </text>
"""
    (OUT_DIR / "09_xt90s_antispark_soldering_guide.svg").write_text(svg_wrap(body), encoding="utf-8")


# =============================================================================
# GUIDE 10 (NEW): SAFE ESP32 USB UPLOAD, 5V JUMPER & GPIO26/27 0V CHECK (P2-4)
# =============================================================================
def build_guide_10():
    body = header(
        "10",
        "SAFE ESP32 UPLOAD (/off-fix/mem) — 5 V JUMPER & GPIO26/27 0 V CHECK",
        "Never connect USB 5 V and HCW 5 V at the same time! Always verify GPIO26/27 = 0.0 V OFF with your DT830B before re-attaching the 12 V siren."
    )
    body += f"""
  <!-- CARD 1: UNPLUG SIREN + PULL 5V JUMPER FIRST -->
  <rect x="34" y="106" width="354" height="556" rx="14" fill="#fef2f2" stroke="#ef4444" stroke-width="2.2"/>
  <text x="211" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#b91c1c">1 · Pull 2 Things BEFORE USB</text>
  <rect x="64" y="164" width="294" height="28" rx="14" fill="#fee2e2"/>
  <text x="211" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#991b1b">NEVER Join USB 5 V + HCW 5 V!</text>

  <!-- Simple visual schematic of 2 pulls -->
  <g filter="url(#sh)">
    <rect x="62" y="218" width="124" height="54" rx="8" fill="#1e293b"/>
    <text x="124" y="242" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#ffffff">HCW 5 V Buck</text>
    <text x="124" y="258" text-anchor="middle" font-family="{FONT}" font-size="9.5" fill="#cbd5e1">(48 V Breaker OFF)</text>

    <rect x="236" y="218" width="124" height="54" rx="8" fill="#2563eb"/>
    <text x="298" y="242" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#ffffff">ESP32 VIN 5V</text>
    <text x="298" y="258" text-anchor="middle" font-family="{FONT}" font-size="9.5" fill="#dbeafe">(USB Powered)</text>
  </g>
  <!-- Open gap with red X -->
  <line x1="186" y1="245" x2="202" y2="245" stroke="#dc2626" stroke-width="3.5"/>
  <line x1="220" y1="245" x2="236" y2="245" stroke="#dc2626" stroke-width="3.5"/>
  <text x="211" y="236" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#dc2626">PULL!</text>
  <text x="211" y="294" text-anchor="middle" font-family="{FONT}" font-size="10.2" font-weight="700" fill="#b91c1c">1. Remove HCW → ESP32 5 V Jumper</text>

  <g filter="url(#sh)">
    <rect x="92" y="316" width="238" height="44" rx="8" fill="#fffbeb" stroke="#f59e0b" stroke-width="1.8"/>
    <text x="211" y="343" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#92400e">2. Unplug 12 V Siren Lead!</text>
  </g>

  <rect x="56" y="384" width="310" height="254" rx="10" fill="#ffffff" stroke="#fca5a5" stroke-width="1.6"/>
  <text x="211" y="416" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#7f1d1d">
    <tspan x="211" dy="0">Pre-Upload Safety Checklist:</tspan>
    <tspan x="211" dy="27" font-weight="400" fill="#1e293b">1. Flip 48 V Battery 2P Breaker OFF.</tspan>
    <tspan x="211" dy="24" font-weight="400" fill="#1e293b">2. Pull the HCW 5 V → ESP32 jumper</tspan>
    <tspan x="211" dy="19" font-weight="400" fill="#1e293b">   so laptop USB never fights the buck.</tspan>
    <tspan x="211" dy="24" font-weight="400" fill="#1e293b">3. Unplug the 12 V siren wire until</tspan>
    <tspan x="211" dy="19" font-weight="400" fill="#1e293b">   GPIO26/27 reads 0.0 V OFF.</tspan>
    <tspan x="211" dy="24" font-weight="400" fill="#1e293b">4. Plug CP2102 USB into laptop.</tspan>
    <tspan x="211" dy="26" fill="#15803d">→ Board is now 100% safe to flash!</tspan>
  </text>

  <line x1="393" y1="360" x2="421" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- CARD 2: FLASH /off-fix/mem FIRMWARE -->
  <rect x="426" y="106" width="354" height="556" rx="14" fill="#eff6ff" stroke="#3b82f6" stroke-width="2.2"/>
  <text x="603" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#1d4ed8">2 · Upload /off-fix/mem Sketch</text>
  <rect x="458" y="164" width="290" height="28" rx="14" fill="#dbeafe"/>
  <text x="603" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#1e40af">Arduino IDE · Keep solair_config.h</text>

  <!-- Arduino IDE mini card graphic -->
  <g filter="url(#sh)">
    <rect x="462" y="214" width="282" height="146" rx="10" fill="#0f172a" stroke="#334155" stroke-width="2"/>
    <rect x="462" y="214" width="282" height="26" rx="8" fill="#1e293b"/>
    <circle cx="480" cy="227" r="4.5" fill="#ef4444"/>
    <circle cx="494" cy="227" r="4.5" fill="#f59e0b"/>
    <circle cx="508" cy="227" r="4.5" fill="#22c55e"/>
    <text x="608" y="231" text-anchor="middle" font-family="monospace" font-size="10.2" fill="#e2e8f0">solair_cpe.ino</text>
    <text x="478" y="266" font-family="monospace" font-size="10.5" fill="#93c5fd">Board: ESP32 Dev Module</text>
    <text x="478" y="286" font-family="monospace" font-size="10.5" fill="#86efac">Port:  CP2102 USB UART</text>
    <text x="478" y="306" font-family="monospace" font-size="10.5" fill="#fde047">Build: 2.0.20/off-fix/mem</text>
    <text x="478" y="328" font-family="monospace" font-size="10.5" fill="#cbd5e1">Baud:  115200 (Close IDE monitor</text>
    <text x="478" y="344" font-family="monospace" font-size="10.5" fill="#cbd5e1">       before opening CPE Lab!)</text>
  </g>

  <rect x="448" y="384" width="310" height="254" rx="10" fill="#ffffff" stroke="#93c5fd" stroke-width="1.6"/>
  <text x="603" y="416" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#1e3a8a">
    <tspan x="603" dy="0">What This Build Fixes:</tspan>
    <tspan x="603" dy="27" font-weight="400" fill="#1e293b">• Preloads alarm GPIO LOW (0.0 V)</tspan>
    <tspan x="603" dy="19" font-weight="400" fill="#1e293b">  at boot &amp; DISARMED state.</tspan>
    <tspan x="603" dy="24" font-weight="400" fill="#1e293b">• Cuts HTTPS TLS RAM to stop the</tspan>
    <tspan x="603" dy="19" font-weight="400" fill="#1e293b">  -32512 memory allocation crash.</tspan>
    <tspan x="603" dy="24" font-weight="400" fill="#1e293b">• Stamps send_started_at UTC ms</tspan>
    <tspan x="603" dy="19" font-weight="400" fill="#1e293b">  for SOP 4.5 wireless latency.</tspan>
    <tspan x="603" dy="26" fill="#b45309">Tip: Close Arduino Serial Monitor</tspan>
    <tspan x="603" dy="19" fill="#b45309">before connecting in Chrome CPE Lab!</tspan>
  </text>

  <line x1="785" y1="360" x2="813" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- CARD 3: DT830B GPIO26/27 0.0V CHECK -->
  <rect x="818" y="106" width="354" height="556" rx="14" fill="#f0fdf4" stroke="#22c55e" stroke-width="2.2"/>
  <text x="995" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#15803d">3 · Probe GPIO26/27 (DT830B)</text>
  <rect x="850" y="164" width="290" height="28" rx="14" fill="#dcfce7"/>
  <text x="995" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#166534">Dial: DCV 20 · Black→GND · Red→Pin</text>

  <!-- Mini DT830B multimeter showing 0.00 V -->
  <g filter="url(#sh)">
    <rect x="856" y="214" width="118" height="146" rx="12" fill="url(#g-dmm)" stroke="#a16207" stroke-width="2"/>
    <rect x="870" y="228" width="90" height="36" rx="4" fill="#d9f99d" stroke="#3f6212" stroke-width="1.5"/>
    <text x="915" y="253" text-anchor="middle" font-family="monospace" font-size="17" font-weight="700" fill="#14532d">0.00 V</text>
    <circle cx="915" cy="304" r="24" fill="#1e293b"/>
    <line x1="915" y1="304" x2="899" y2="290" stroke="#facc15" stroke-width="3" stroke-linecap="round"/>
    <text x="915" y="348" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#713f12">DCV 20</text>
  </g>
  <!-- Reading boxes next to meter -->
  <rect x="992" y="218" width="154" height="62" rx="8" fill="#ffffff" stroke="#4ade80" stroke-width="1.6"/>
  <text x="1069" y="242" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#15803d">When DISARMED:</text>
  <text x="1069" y="264" text-anchor="middle" font-family="monospace" font-size="15" font-weight="700" fill="#14532d">0.00 V (PASS)</text>

  <rect x="992" y="294" width="154" height="64" rx="8" fill="#ffffff" stroke="#60a5fa" stroke-width="1.6"/>
  <text x="1069" y="317" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#1d4ed8">5s Siren Test:</text>
  <text x="1069" y="338" text-anchor="middle" font-family="monospace" font-size="13" font-weight="700" fill="#1e3a8a">3.3 V → 0.0 V</text>

  <rect x="840" y="384" width="310" height="254" rx="10" fill="#ffffff" stroke="#86efac" stroke-width="1.6"/>
  <text x="995" y="416" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#14532d">
    <tspan x="995" dy="0">Pin Verification Routine:</tspan>
    <tspan x="995" dy="27" font-weight="400" fill="#1e293b">1. Open CPE Lab (Real Hardware mode)</tspan>
    <tspan x="995" dy="19" font-weight="400" fill="#1e293b">   and click Connect ESP32.</tspan>
    <tspan x="995" dy="24" font-weight="400" fill="#1e293b">2. Send DISARM. Probe GPIO26 &amp; GPIO27</tspan>
    <tspan x="995" dy="19" font-weight="400" fill="#1e293b">   to GND → MUST read ~0.00 V.</tspan>
    <tspan x="995" dy="24" font-weight="400" fill="#1e293b">3. Trigger 5 s test pulse → jumps to</tspan>
    <tspan x="995" dy="19" font-weight="400" fill="#1e293b">   ~3.3 V then drops back to 0.00 V!</tspan>
    <tspan x="995" dy="26" fill="#b91c1c">STOP if pin stays 3.3 V when DISARMED!</tspan>
    <tspan x="995" dy="19" fill="#7f1d1d">(Check perfboard solder bridge/short)</tspan>
  </text>

  <line x1="1177" y1="360" x2="1205" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- CARD 4: START LTE STREAMING -->
  <rect x="1210" y="106" width="356" height="556" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2.2"/>
  <text x="1388" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#0f172a">4 · Point LTE to Permanent HTTPS</text>

  <rect x="1234" y="170" width="308" height="218" rx="10" fill="#f0fdf4" stroke="#4ade80" stroke-width="1.8"/>
  <text x="1388" y="200" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#15803d">
    <tspan x="1388" dy="0">✓ EXACT CPE LAB ORDER</tspan>
    <tspan x="1388" dy="27" font-size="11.5" fill="#14532d">1. Switch top bar to REAL HARDWARE</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">2. Click Update LTE address (wait saved)</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">3. Click Start LTE streaming (auto-saves)</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">4. Unplug USB, put HCW 5 V jumper</tspan>
    <tspan x="1388" dy="20" font-size="11.5" fill="#14532d">   back in, then flip 48 V Breaker ON</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">5. Confirm fresh LTE rows &amp; 0 -32512!</tspan>
  </text>

  <rect x="1234" y="406" width="308" height="232" rx="10" fill="#fef2f2" stroke="#f87171" stroke-width="1.8"/>
  <text x="1388" y="436" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#b91c1c">
    <tspan x="1388" dy="0">✗ NEVER DO THIS</tspan>
    <tspan x="1388" dy="27" font-size="11.5" fill="#7f1d1d">• Plug USB while HCW 5 V jumper is ON</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#7f1d1d">• Leave Arduino Monitor open (blocks</tspan>
    <tspan x="1388" dy="20" font-size="11.5" fill="#7f1d1d">  Chrome Web Serial COM port!)</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#7f1d1d">• Leave app in DEMO mode &amp; think</tspan>
    <tspan x="1388" dy="20" font-size="11.5" fill="#7f1d1d">  device is not detected</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#7f1d1d">• Re-attach 12 V siren before 0 V check</tspan>
  </text>
"""
    (OUT_DIR / "10_esp32_usb_upload_5v_jumper_gpio_check.svg").write_text(svg_wrap(body), encoding="utf-8")


# =============================================================================
# GUIDE 11 (NEW): 10x38 1000VDC SOLAR FUSES & MPT-7210A DAYLIGHT SETUP (P2-6)
# =============================================================================
def build_guide_11():
    body = header(
        "11",
        "10×38 1000 VDC SOLAR FUSES & MPT-7210A DAYLIGHT CHARGING SETUP",
        "Easy PH solar-shop fuse installation (2 A PZEM VB+ & 5 A/6 A DC-DC IN+) + exact safe MPT-7210A PV-wake startup sequence."
    )
    body += f"""
  <!-- CARD 1: 10x38 1000VDC SOLAR FUSE HOLDERS -->
  <rect x="34" y="106" width="354" height="556" rx="14" fill="#eff6ff" stroke="#3b82f6" stroke-width="2.2"/>
  <text x="211" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#1d4ed8">1 · Install 10×38 1000 VDC Fuses</text>
  <rect x="64" y="164" width="294" height="28" rx="14" fill="#dbeafe"/>
  <text x="211" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#1e40af">Easy PH Solar Stock · ₱130–₱200/set</text>

  <!-- 2 DIN 1P Fuse Holder Drawings -->
  <g filter="url(#sh)">
    <!-- Holder 1: 2A PZEM VB+ -->
    <rect x="64" y="216" width="128" height="126" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
    <text x="128" y="240" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#1e3a8a">FUSE 1 (PZEM)</text>
    <rect x="92" y="252" width="72" height="54" rx="5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>
    <rect x="116" y="258" width="24" height="42" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>
    <rect x="116" y="258" width="24" height="9" rx="2" fill="url(#g-metal)"/>
    <rect x="116" y="291" width="24" height="9" rx="2" fill="url(#g-metal)"/>
    <text x="128" y="283" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#1d4ed8">2 A</text>
    <text x="128" y="328" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#475569">W1(+) → VB+</text>

    <!-- Holder 2: 5A/6A DC-DC IN+ -->
    <rect x="228" y="216" width="128" height="126" rx="8" fill="#ffffff" stroke="#3b82f6" stroke-width="2"/>
    <text x="292" y="240" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#1e3a8a">FUSE 2 (BUCK)</text>
    <rect x="256" y="252" width="72" height="54" rx="5" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>
    <rect x="274" y="258" width="36" height="42" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>
    <rect x="274" y="258" width="36" height="9" rx="2" fill="url(#g-metal)"/>
    <rect x="274" y="291" width="36" height="9" rx="2" fill="url(#g-metal)"/>
    <text x="292" y="283" text-anchor="middle" font-family="{FONT}" font-size="8.6" font-weight="700" fill="#1d4ed8">5A/6A</text>
    <text x="292" y="328" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#475569">W1(+) → IN+</text>
  </g>

  <rect x="56" y="370" width="310" height="268" rx="10" fill="#ffffff" stroke="#93c5fd" stroke-width="1.6"/>
  <text x="211" y="400" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#1e3a8a">
    <tspan x="211" dy="0">Why 10×38 1000 VDC gPV Fuses:</tspan>
    <tspan x="211" dy="26" font-weight="400" fill="#1e293b">• Ceramic sand-filled tube stops DC</tspan>
    <tspan x="211" dy="19" font-weight="400" fill="#1e293b">  arcs cleanly at 54.6 V (rated 1000 V!).</tspan>
    <tspan x="211" dy="24" font-weight="400" fill="#1e293b">• Pop drawer open → snap fuse in →</tspan>
    <tspan x="211" dy="19" font-weight="400" fill="#1e293b">  close drawer only after wiring done.</tspan>
    <tspan x="211" dy="24" font-weight="400" fill="#1e293b">• Wire BOTH on (+) branch right after</tspan>
    <tspan x="211" dy="19" font-weight="400" fill="#1e293b">  WAGO W1 (+); never fuse (−) GND!</tspan>
    <tspan x="211" dy="26" fill="#b91c1c">✗ Never use 250 VAC glass fuses!</tspan>
  </text>

  <line x1="393" y1="360" x2="421" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- CARD 2: PV-WAKE MPT WITH OUTPUT ISOLATOR OFF -->
  <rect x="426" y="106" width="354" height="556" rx="14" fill="#fffbeb" stroke="#f59e0b" stroke-width="2.2"/>
  <text x="603" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#92400e">2 · Wake MPT (CNLONQ OFF!)</text>
  <rect x="458" y="164" width="290" height="28" rx="14" fill="#fef3c7"/>
  <text x="603" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#92400e">Set Voltage BEFORE Battery Connects</text>

  <!-- Sequence diagram: PV ON -> MPT Screen -> CNLONQ OFF -->
  <g filter="url(#sh)">
    <rect x="458" y="218" width="90" height="54" rx="8" fill="#15803d"/>
    <text x="503" y="241" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#ffffff">TOMZN PV</text>
    <text x="503" y="257" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#dcfce7">ON</text>

    <rect x="568" y="212" width="110" height="66" rx="8" fill="#0f172a" stroke="#334155" stroke-width="2"/>
    <rect x="578" y="222" width="90" height="32" rx="4" fill="#1e3a8a"/>
    <text x="623" y="236" text-anchor="middle" font-family="monospace" font-size="9.5" font-weight="700" fill="#93c5fd">MPT-7210A</text>
    <text x="623" y="249" text-anchor="middle" font-family="monospace" font-size="9.5" font-weight="700" fill="#4ade80">54.6V 2.0A</text>
    <text x="623" y="270" text-anchor="middle" font-family="{FONT}" font-size="8.5" fill="#cbd5e1">SAVE SETTINGS</text>

    <rect x="698" y="218" width="66" height="54" rx="8" fill="#dc2626"/>
    <text x="731" y="241" text-anchor="middle" font-family="{FONT}" font-size="9.5" font-weight="700" fill="#ffffff">CNLONQ</text>
    <text x="731" y="257" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#fee2e2">OFF</text>
  </g>
  <line x1="548" y1="245" x2="564" y2="245" stroke="#15803d" stroke-width="2.5" marker-end="url(#arr-green)"/>
  <line x1="678" y1="245" x2="694" y2="245" stroke="#94a3b8" stroke-width="2.5"/>

  <!-- Locked Alpha Setpoint Table -->
  <rect x="448" y="302" width="310" height="336" rx="10" fill="#ffffff" stroke="#fcd34d" stroke-width="1.6"/>
  <text x="603" y="330" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#78350f">Exact Alpha 48 V Setpoints</text>
  <line x1="468" y1="344" x2="738" y2="344" stroke="#fde68a" stroke-width="1.4"/>
  <text x="472" y="372" font-family="{FONT}" font-size="11.8" font-weight="700" fill="#334155">PV Vmp Reference:</text>
  <text x="734" y="372" text-anchor="end" font-family="monospace" font-size="12.5" font-weight="700" fill="#1d4ed8">39.38 V</text>

  <text x="472" y="406" font-family="{FONT}" font-size="11.8" font-weight="700" fill="#334155">Max Charge Voltage:</text>
  <text x="734" y="406" text-anchor="end" font-family="monospace" font-size="12.5" font-weight="700" fill="#15803d">54.60 V</text>

  <text x="472" y="440" font-family="{FONT}" font-size="11.8" font-weight="700" fill="#334155">Max Charge Current:</text>
  <text x="734" y="440" text-anchor="end" font-family="monospace" font-size="12.5" font-weight="700" fill="#15803d">2.00 A</text>

  <text x="472" y="474" font-family="{FONT}" font-size="11.8" font-weight="700" fill="#334155">Pack Capacity / Mode:</text>
  <text x="734" y="474" text-anchor="end" font-family="monospace" font-size="12" font-weight="700" fill="#334155">10 Ah · MPPT</text>

  <text x="472" y="508" font-family="{FONT}" font-size="11.8" font-weight="700" fill="#334155">Auto-Cutoff Timer:</text>
  <text x="734" y="508" text-anchor="end" font-family="monospace" font-size="12" font-weight="700" fill="#b45309">OFF (00:00)</text>

  <line x1="468" y1="530" x2="738" y2="530" stroke="#fde68a" stroke-width="1.4"/>
  <text x="603" y="558" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#92400e">
    <tspan x="603" dy="0">Confirm MPT Output terminals read</tspan>
    <tspan x="603" dy="20">≤ 54.60 V on DT830B BEFORE closing</tspan>
    <tspan x="603" dy="20">CNLONQ onto your 48 V pack!</tspan>
  </text>

  <line x1="785" y1="360" x2="813" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- CARD 3: CHARGE & LOG ALL 4 METERS -->
  <rect x="818" y="106" width="354" height="556" rx="14" fill="#f0fdf4" stroke="#22c55e" stroke-width="2.2"/>
  <text x="995" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#15803d">3 · Close CNLONQ &amp; Cross-Check</text>
  <rect x="850" y="164" width="290" height="28" rx="14" fill="#dcfce7"/>
  <text x="995" y="182" text-anchor="middle" font-family="{FONT}" font-size="11.2" font-weight="700" fill="#166534">Use Pack &lt; 52 V (Partially Discharged)</text>

  <!-- 4 live meter comparison pills -->
  <rect x="844" y="214" width="302" height="44" rx="8" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
  <text x="862" y="241" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#0f172a">1. PV Input (MPT IN):</text>
  <text x="1130" y="241" text-anchor="end" font-family="monospace" font-size="11.5" font-weight="700" fill="#1d4ed8">~36–44 V</text>

  <rect x="844" y="268" width="302" height="44" rx="8" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
  <text x="862" y="295" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#0f172a">2. MPT Output:</text>
  <text x="1130" y="295" text-anchor="end" font-family="monospace" font-size="11.5" font-weight="700" fill="#15803d">≤54.6 V · ≤2 A</text>

  <rect x="844" y="322" width="302" height="44" rx="8" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
  <text x="862" y="349" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#0f172a">3. PZEM-017 (Solar):</text>
  <text x="1130" y="349" text-anchor="end" font-family="monospace" font-size="11.5" font-weight="700" fill="#15803d">Matches MPT!</text>

  <rect x="844" y="376" width="302" height="44" rx="8" fill="#ffffff" stroke="#86efac" stroke-width="1.5"/>
  <text x="862" y="403" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#0f172a">4. HSTS016L (Net):</text>
  <text x="1130" y="403" text-anchor="end" font-family="monospace" font-size="11.5" font-weight="700" fill="#15803d">+A Charging</text>

  <rect x="840" y="440" width="310" height="198" rx="10" fill="#ffffff" stroke="#86efac" stroke-width="1.6"/>
  <text x="995" y="472" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#14532d">
    <tspan x="995" dy="0">Why Pack Must Be &lt; 52 V:</tspan>
    <tspan x="995" dy="25" font-weight="400" fill="#1e293b">• A full 54.6 V pack draws ~0.0 A</tspan>
    <tspan x="995" dy="19" font-weight="400" fill="#1e293b">  even in blazing midday sun!</tspan>
    <tspan x="995" dy="24" font-weight="400" fill="#1e293b">• Keep MPT fan unblocked for cooling.</tspan>
    <tspan x="995" dy="24" font-weight="400" fill="#1e293b">• Confirm SOLTRIKE app shows</tspan>
    <tspan x="995" dy="19" font-weight="400" fill="#1e293b">  "Charging" status + rising Wh!</tspan>
  </text>

  <line x1="1177" y1="360" x2="1205" y2="360" stroke="#94a3b8" stroke-width="3" marker-end="url(#arr-dark)"/>

  <!-- CARD 4: SAFE SHUTDOWN & STOP CRITERIA -->
  <rect x="1210" y="106" width="356" height="556" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2.2"/>
  <text x="1388" y="144" text-anchor="middle" font-family="{FONT}" font-size="15.2" font-weight="700" fill="#0f172a">4 · Safe Shutdown &amp; Stop Rules</text>

  <rect x="1234" y="170" width="308" height="218" rx="10" fill="#f0fdf4" stroke="#4ade80" stroke-width="1.8"/>
  <text x="1388" y="200" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#15803d">
    <tspan x="1388" dy="0">✓ SAFE SHUTDOWN ORDER</tspan>
    <tspan x="1388" dy="27" font-size="11.5" fill="#14532d">1. Turn CNLONQ output isolator OFF</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">2. Flip TOMZN PV breaker OFF</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">3. Flip 48 V Battery 2P breaker OFF</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">4. Export CSV from History &amp; Reports</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#14532d">5. Never pull MC4s while breaker ON!</tspan>
  </text>

  <rect x="1234" y="406" width="308" height="232" rx="10" fill="#fef2f2" stroke="#f87171" stroke-width="1.8"/>
  <text x="1388" y="436" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="#b91c1c">
    <tspan x="1388" dy="0">✗ STOP IMMEDIATELY IF:</tspan>
    <tspan x="1388" dy="27" font-size="11.5" fill="#7f1d1d">• Pack voltage rises above 54.6 V</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#7f1d1d">• Battery or MPT smells hot/burning</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#7f1d1d">• Current jumps past 2.5 A unexpectedly</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#7f1d1d">• Someone raises voltage &gt;54.6 V to</tspan>
    <tspan x="1388" dy="20" font-size="11.5" fill="#7f1d1d">  "force" current into a full battery</tspan>
    <tspan x="1388" dy="24" font-size="11.5" fill="#7f1d1d">• MPT is sealed inside an airtight box</tspan>
  </text>
"""
    (OUT_DIR / "11_mpt7210a_daylight_setup_and_10x38_fuses.svg").write_text(svg_wrap(body), encoding="utf-8")


if __name__ == "__main__":
    build_guide_03()
    build_guide_08()
    build_guide_09()
    build_guide_10()
    build_guide_11()
    print("Wrote 5 SVGs: 03 (fixed), 08, 09, 10, 11.")
