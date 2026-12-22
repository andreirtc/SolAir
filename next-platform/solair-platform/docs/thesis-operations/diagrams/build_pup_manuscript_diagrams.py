#!/usr/bin/env python3
"""
Builds 4 compact, manuscript-proportioned (PUP A4 border-safe ~4:3), crisp Black & White
thesis diagrams — zero stretched boxes, zero baked-in outer banners, exact PUP IPO format:

  1. SOLAIR_REVISED_CONCEPTUAL_FRAMEWORK.svg (Exact PUP IPO format matching before.pdf Fig. 7)
  2. BEMAC_68VM_ELECTRICAL_SYSTEM_ARCHITECTURE.svg (Compact 4:3 B&W Block Diagram)
  3. SOLAIR_REVISED_PROCESS_FLOWCHART.svg (Compact 4:3 B&W Flowchart, 00: DISARMED start)
  4. BEMAC_68VM_MECHANICAL_INTEGRATION.svg (Compact 4:3 B&W Mechanical Layout)
"""
from pathlib import Path
from html import escape

DIAG_DIR = Path(__file__).resolve().parent
FONT = "Arial, DejaVu Sans, Helvetica, sans-serif"

DEFS = """
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#111827"/>
    </marker>
    <marker id="arr-s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 10 1 L 1 5 L 10 9 z" fill="#111827"/>
    </marker>
    <pattern id="pv-bw" width="16" height="16" patternUnits="userSpaceOnUse">
      <rect width="16" height="16" fill="#ffffff"/>
      <path d="M 16 0 L 0 0 0 16" fill="none" stroke="#9ca3af" stroke-width="0.9"/>
    </pattern>
  </defs>
"""


def svg_doc(w: int, h: int, body: str) -> str:
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}<rect width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>\n'


def box(x: float, y: float, w: float, h: float, title: str, lines: list[str] = None,
        fill: str = "#ffffff", dashed: bool = False, rx: float = 5, ts: float = 13, bs: float = 11.5, sw: float = 1.8) -> str:
    lines = lines or []
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    lh = 18
    sy = y + (h - len(lines) * lh) / 2 + 4
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="#111827" stroke-width="{sw}"{dash}/>']
    out.append(f'<text x="{x+w/2:.1f}" y="{sy:.1f}" text-anchor="middle" font-family="{FONT}" font-size="{ts}" font-weight="700" fill="#111827">{escape(title)}</text>')
    for i, ln in enumerate(lines, 1):
        out.append(f'<text x="{x+w/2:.1f}" y="{sy + i*lh:.1f}" text-anchor="middle" font-family="{FONT}" font-size="{bs}" fill="#1f2937">{escape(ln)}</text>')
    return "\n  ".join(out)


def diamond(cx: float, cy: float, rx: float, ry: float, lines: list[str]) -> str:
    pts = f"{cx:.1f},{cy-ry:.1f} {cx+rx:.1f},{cy:.1f} {cx:.1f},{cy+ry:.1f} {cx-rx:.1f},{cy:.1f}"
    lh = 17
    sy = cy - (len(lines) - 1) * lh / 2 + 4
    out = [f'<polygon points="{pts}" fill="#ffffff" stroke="#111827" stroke-width="1.8"/>']
    for i, ln in enumerate(lines):
        out.append(f'<text x="{cx:.1f}" y="{sy + i*lh:.1f}" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#111827">{escape(ln)}</text>')
    return "\n  ".join(out)


def arrow(pts: list[tuple[float, float]], dashed: bool = False, both: bool = False, w: float = 1.9) -> str:
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    ms = ' marker-start="url(#arr-s)"' if both else ""
    return f'<polyline points="{p}" fill="none" stroke="#111827" stroke-width="{w}"{dash}{ms} marker-end="url(#arr)"/>'


def pill(x: float, y: float, text: str, w: float = 44, h: float = 20) -> str:
    return (
        f'<rect x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="#ffffff" stroke="#111827" stroke-width="1.2"/>'
        f'<text x="{x:.1f}" y="{y+4:.1f}" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#111827">{escape(text)}</text>'
    )


def bullet_block(x: float, y: float, heading: str, items: list[str], lh: float = 20) -> tuple[str, float]:
    """Draws a crisp PUP-style bold subheading + short left-aligned bullets, returning (svg, next_y)."""
    out = [f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="13" font-weight="700" fill="#111827">{escape(heading)}</text>']
    cy = y + 22
    for item in items:
        if item.startswith("  "):
            out.append(f'<text x="{x+14:.1f}" y="{cy:.1f}" font-family="{FONT}" font-size="12.2" fill="#1f2937">{escape(item.strip())}</text>')
        else:
            out.append(f'<text x="{x+4:.1f}" y="{cy:.1f}" font-family="{FONT}" font-size="12.2" fill="#1f2937">•  {escape(item)}</text>')
        cy += lh
    return "\n  ".join(out), cy + 12


# =============================================================================
# 1. EXACT PUP-STANDARD IPO CONCEPTUAL FRAMEWORK (1160 x 820 — COMPACT 4:3)
# =============================================================================
def build_pup_ipo():
    W, H = 1160, 820
    b = []

    # Three tall, balanced white rounded rectangles matching before.pdf Fig. 7
    col_w = 326
    col_y = 58
    col_h = 594
    xs = [34, 417, 800]
    labels = ["INPUT", "PROCESS", "OUTPUT"]

    for x, lbl in zip(xs, labels):
        b.append(f'<text x="{x + col_w/2:.1f}" y="38" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="#111827">{lbl}</text>')
        b.append(f'<rect x="{x}" y="{col_y}" width="{col_w}" height="{col_h}" rx="10" fill="#ffffff" stroke="#111827" stroke-width="1.8"/>')

    # Hollow block arrows between INPUT -> PROCESS -> OUTPUT (exact PUP style!)
    for ax in [366, 749]:
        b.append(f'<polygon points="{ax},342 {ax+28},342 {ax+28},329 {ax+45},355 {ax+28},381 {ax+28},368 {ax},368" fill="#ffffff" stroke="#111827" stroke-width="1.8"/>')

    # INPUT content (concise, updated, zero clutter!)
    y = 92
    s, y = bullet_block(54, y, "Knowledge Requirements:", [
        "Manila BEMAC 68VM field baseline",
        "  (16 Manila drivers & key informant)",
        "Solar MPPT & DC fusing standards",
        "Coulomb SOC & TTE analytics",
        "Edge IMU anti-tamper & IoT",
        "ISO/IEC 25010, EE & LTO rules"
    ])
    b.append(s)
    s, y = bullet_block(54, y + 6, "Hardware Requirements:", [
        "2× 200 W PV + MPT-7210A MPPT",
        "PZEM-017 + 50 A FL-2 shunt",
        "YHDC HSTS016L-100A Hall sensor",
        "ESP32, ADS1115, MPU6500, KW11",
        "NEO-6M GPS, A7670E LTE, Siren",
        "4040 rack, custom J-clamps, IP65",
        "Micro-VAWT (standalone test only)"
    ])
    b.append(s)
    s, y = bullet_block(54, y + 6, "Software Requirements:", [
        "ESP32 C++ non-blocking 3-state FSM",
        "Next.js 16 + Node 24 + PostgreSQL",
        "Predictive SOC/TTE & alert engine",
        "Role-scoped PWA & User Manual"
    ])
    b.append(s)

    # PROCESS content
    y = 92
    s, y = bullet_block(437, y, "Design & Co-Development:", [
        "Solar-first architecture (≤₱50k cap)",
        "Zero-drill BEMAC clamp fitment",
        "Edge anti-tamper FSM & offline log",
        "Coulomb SOC, TTE & low-SOC alerts",
        "Clock-synced LTE HTTPS ingestion",
        "Licensed EE & Motorpool review"
    ])
    b.append(s)
    s, y = bullet_block(437, y + 10, "Technical Testing (SOP 4.1–4.5):", [
        "4.1 Weatherproofing (IP65 check)",
        "4.2 Solar harvest & standalone VAWT",
        "4.3 Anti-tamper confusion matrix",
        "4.4 TTE MAE/RMSE vs. 2-bar dash",
        "4.5 LTE latency & offline uptime"
    ])
    b.append(s)
    s, y = bullet_block(437, y + 10, "System Evaluation (SOP 3):", [
        "Alpha 48 V bench → Beta BEMAC",
        "LTO consultation after dry-fit",
        "IT-expert & Manila TODA surveys",
        "  (ISO/IEC 25010 acceptability)"
    ])
    b.append(s)

    # OUTPUT content
    b.append(f'<text x="963" y="96" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#111827">SOLTRIKE: Solar Energy</text>')
    b.append(f'<text x="963" y="116" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#111827">Harvesting with Predictive</text>')
    b.append(f'<text x="963" y="136" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#111827">Battery Analytics and Edge</text>')
    b.append(f'<text x="963" y="156" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#111827">Anti-Tamper IoT Monitoring</text>')
    b.append(f'<text x="963" y="176" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#111827">for Manila Commuter E-Trikes</text>')
    b.append('<line x1="824" y1="194" x2="1102" y2="194" stroke="#9ca3af" stroke-width="1.2"/>')

    y = 224
    s, y = bullet_block(820, y, "Verified Deliverables:", [
        "Solar-first 400 Wp roof assembly",
        "  (zero overhang, reversible clamps)",
        "Calibrated charging status & Wh",
        "Predictive SOC %, TTE & low-SOC",
        "  alerts (vs. stock 2-bar dash)",
        "Edge anti-tamper siren & GPS alerts",
        "Deployed SOLTRIKE PWA & Manual",
        "Standalone micro-VAWT findings",
        "Backup-battery feasibility proof",
        "Signed EE & LTO consultation docs",
        "ISO/IEC 25010 & SOP 4 findings"
    ], lh=24)
    b.append(s)

    # BOTTOM FEEDBACK BOX & 3 HOLLOW ARROWS (EXACT PUP FORMAT!)
    b.append('<rect x="466" y="726" width="228" height="58" rx="8" fill="#ffffff" stroke="#111827" stroke-width="1.8"/>')
    b.append(f'<text x="580" y="761" text-anchor="middle" font-family="{FONT}" font-size="17" font-weight="700" fill="#111827">Feedback</text>')

    # Center hollow arrow UP from Feedback -> PROCESS
    b.append('<polygon points="572,718 572,684 559,684 580,661 601,684 588,684 588,718" fill="#ffffff" stroke="#111827" stroke-width="1.8"/>')

    # Left L-shaped hollow arrow: Feedback -> UP into INPUT
    b.append('<path d="M 454 764 L 312 764 Q 290 764 290 742 L 290 692 L 276 692 L 298 666 L 320 692 L 306 692 L 306 738 Q 306 748 316 748 L 454 748 Z" fill="#ffffff" stroke="#111827" stroke-width="1.8"/>')

    # Right L-shaped hollow arrow: OUTPUT -> DOWN & LEFT into Feedback
    b.append('<path d="M 854 666 L 870 666 L 870 742 Q 870 764 848 764 L 732 764 L 732 778 L 706 756 L 732 734 L 732 748 L 844 748 Q 854 748 854 738 Z" fill="#ffffff" stroke="#111827" stroke-width="1.8"/>')

    (DIAG_DIR / "SOLAIR_REVISED_CONCEPTUAL_FRAMEWORK.svg").write_text(svg_doc(W, H, "\n  ".join(b)), encoding="utf-8")


# =============================================================================
# 2. COMPACT 4:3 B&W SYSTEM BLOCK DIAGRAM (1200 x 880 — NO STRETCHED BOXES!)
# =============================================================================
def build_compact_electrical():
    W, H = 1200, 880
    b = []

    # Zone 1: Solar Harvesting Path (2 clean rows or compact 5-box chain — square/balanced boxes!)
    b.append('<rect x="26" y="24" width="1148" height="170" rx="6" fill="#f9fafb" stroke="#6b7280" stroke-width="1.4"/>')
    b.append(f'<text x="44" y="50" font-family="{FONT}" font-size="13" font-weight="700" fill="#111827">1. SOLAR HARVESTING &amp; DC PROTECTION PATH</text>')

    b.append(box(44, 68, 152, 104, "Solar PV", ["2× 200 W", "39.4 V Vmp"]))
    b.append(box(232, 68, 152, 104, "PV Breaker", ["TOMZN 16 A", "500 VDC"]))
    b.append(box(420, 68, 166, 104, "Boost MPPT", ["MPT-7210A", "54.6 V / 2 A"]))
    b.append(box(622, 68, 152, 104, "DC Isolator", ["CNLONQ", "40 A Cutoff"]))
    b.append(box(810, 68, 154, 104, "Solar Meter", ["PZEM-017", "50 A Shunt"]))
    b.append(box(1000, 68, 156, 104, "Battery Bus", ["48 V / 55.2 V", "15 A Fuse"], fill="#f3f4f6"))

    for x1, x2 in [(196, 232), (384, 420), (586, 622), (774, 810), (964, 1000)]:
        b.append(arrow([(x1, 120), (x2, 120)]))

    # Zone 2: Standalone Wind (Compact dashed strip)
    b.append('<rect x="26" y="214" width="1148" height="106" rx="6" fill="#ffffff" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="7 5"/>')
    b.append(f'<text x="44" y="238" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#374151">2. MICRO-VAWT (STANDALONE EMPIRICAL TEST ONLY — ISOLATED FROM VEHICLE BATTERY)</text>')
    b.append(box(44, 252, 236, 52, "3-Phase VAWT", ["Standalone Unit"], dashed=True))
    b.append(box(336, 252, 236, 52, "Rectifier & Load", ["Bench Triage"], dashed=True))
    b.append(box(628, 252, 236, 52, "DMM Logging", ["Ω, VAC, Watts"], dashed=True))
    b.append(box(920, 252, 236, 52, "Ch. 4 Findings", ["Omitted on Roof"], dashed=True, fill="#f9fafb"))
    for x1, x2 in [(280, 336), (572, 628), (864, 920)]:
        b.append(arrow([(x1, 278), (x2, 278)], dashed=True))

    # Zone 3: Sensing, Edge MCU, Alarm & Cloud (Balanced square-ish boxes!)
    b.append('<rect x="26" y="340" width="1148" height="492" rx="6" fill="#f9fafb" stroke="#6b7280" stroke-width="1.4"/>')
    b.append(f'<text x="44" y="366" font-family="{FONT}" font-size="13" font-weight="700" fill="#111827">3. SENSING, EDGE ANTI-TAMPER MCU, POWER &amp; CLOUD ANALYTICS</text>')

    # Left column: 4 Inputs (compact 220x84)
    b.append(box(44, 390, 224, 86, "Solar Metering", ["PZEM-017 → MAX3485", "UART1 (RS485)"]))
    b.append(box(44, 496, 224, 86, "Net Current", ["YHDC HSTS016L-100A", "Divider → ADS1115"]))
    b.append(box(44, 602, 224, 86, "Tamper Sensors", ["MPU6500 (I2C)", "KW11 Lid Switch"]))
    b.append(box(44, 708, 224, 86, "GPS Receiver", ["NEO-6M Module", "Soft-UART RX"]))

    # Center-top: Power & Alarm
    b.append(box(344, 390, 224, 96, "Fused Power", ["10×38 1000 VDC", "48 V → 12 V → 5 V"]))
    b.append(box(616, 390, 224, 96, "12 V Alarm", ["MOSFET (0 V OFF)", "5 s Active Siren"]))

    # Center-bottom: ESP32 Core (compact 260x210)
    b.append(box(344, 558, 250, 236, "ESP32-WROOM-32D",
                 ["Edge Anti-Tamper FSM", "00 / 01 / 02 States", "200 ms IMU Window", "Offline Event Buffer"],
                 fill="#f3f4f6", ts=14.5, sw=2.4))

    # Mid-right: LTE Modem
    b.append(box(656, 594, 184, 164, "LTE Modem", ["SIMCom A7670E", "PPP + HTTPS", "Clock-Synced"]))

    # Far-right: Cloud Backend & Live Web App
    b.append(box(904, 390, 250, 170, "Cloud Analytics", ["Node 24 + PostgreSQL", "Coulomb SOC & TTE", "Low-SOC Alerts", "SOP 4 CSV Export"], fill="#f3f4f6"))
    b.append(box(904, 616, 250, 178, "SOLTRIKE Web App", ["Energy & Charging UI", "Manila GPS Map", "Tamper Alert Feed", "User Manual PDF"]))

    # Clean orthogonal routing
    for y in [433, 539, 645, 751]:
        b.append(arrow([(268, y), (306, y), (306, 676), (344, 676)]))
    b.append(arrow([(456, 486), (456, 558)]))
    b.append(arrow([(568, 438), (616, 438)]))
    b.append(arrow([(544, 558), (544, 522), (728, 522), (728, 486)]))
    b.append(pill(636, 522, "GPIO", 48, 20))
    b.append(arrow([(594, 676), (656, 676)], both=True))
    b.append(arrow([(840, 676), (872, 676), (872, 475), (904, 475)], both=True))
    b.append(pill(872, 574, "HTTPS", 56, 20))
    b.append(arrow([(1029, 560), (1029, 616)], both=True))

    b.append(f'<text x="26" y="860" font-family="{FONT}" font-size="11.5" fill="#4b5563">Solid line = Active power/data flow  ·  Dashed line = Isolated / standalone empirical scope  ·  A4 manuscript proportion.</text>')

    (DIAG_DIR / "BEMAC_68VM_ELECTRICAL_SYSTEM_ARCHITECTURE.svg").write_text(svg_doc(W, H, "\n  ".join(b)), encoding="utf-8")


# =============================================================================
# 3. COMPACT 4:3 B&W PROCESS FLOWCHART (1200 x 880 — NO STRETCHED BOXES!)
# =============================================================================
def build_compact_process():
    W, H = 1200, 880
    b = []

    # Left lane: Anti-Tamper Edge Flow (Simple, Crystal-Clear 3-State Logic)
    b.append('<rect x="24" y="24" width="554" height="828" rx="6" fill="#ffffff" stroke="#111827" stroke-width="1.6"/>')
    b.append(f'<text x="301" y="54" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="#111827">A. ANTI-TAMPER FLOW (ESP32 EDGE)</text>')

    b.append('<rect x="166" y="76" width="270" height="58" rx="29" fill="#111827"/>')
    b.append(f'<text x="301" y="101" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#ffffff">START · DISARMED (Safe)</text>')
    b.append(f'<text x="301" y="119" text-anchor="middle" font-family="{FONT}" font-size="11" fill="#e5e7eb">Siren OFF (0 V) · Lid Closed</text>')

    b.append(diamond(301, 214, 122, 46, ["Driver Armed", "System?"]))
    b.append(box(166, 314, 270, 74, "ARMED (Watching)", ["Reads Vibration & Lid Switch"], fill="#f9fafb", ts=13.5, bs=11.5))
    b.append(diamond(301, 474, 132, 50, ["Lid Opened OR", "Shaking ≥ 0.2 s?"]))
    b.append(f'<text x="448" y="470" font-family="{FONT}" font-size="10.2" font-style="italic" fill="#4b5563">0.2 s ignores</text>')
    b.append(f'<text x="448" y="484" font-family="{FONT}" font-size="10.2" font-style="italic" fill="#4b5563">brief bumps</text>')
    b.append(box(166, 578, 270, 82, "ALARM TRIGGERED", ["5 s Local Siren + Latch", "Send Priority LTE Alert"], fill="#f3f4f6", sw=2.2, ts=13.5, bs=11.5))
    b.append(diamond(301, 744, 114, 42, ["Driver Disarms?"]))

    # Main vertical downward arrows
    b.append(arrow([(301, 134), (301, 168)]))
    b.append(arrow([(301, 260), (301, 314)]))
    b.append(arrow([(301, 388), (301, 424)]))
    b.append(arrow([(301, 524), (301, 578)]))
    b.append(arrow([(301, 660), (301, 702)]))

    # Distinct, non-overlapping return arrows (each with its OWN clear entry arrowhead!)
    # 1. Not armed yet -> loops directly back to lower-left of START (DISARMED)
    b.append(arrow([(179, 214), (108, 214), (108, 118), (171, 118)]))
    # 2. Normal traffic bump / no tamper -> loops directly back to ARMED
    b.append(arrow([(169, 474), (118, 474), (118, 351), (166, 351)]))
    # 3. Driver disarms after trigger -> outer left lane enters upper-left of START (DISARMED)
    b.append(arrow([(187, 744), (54, 744), (54, 92), (171, 92)]))
    # 4. Not disarmed yet -> loops back to ALARM TRIGGERED on the right
    b.append(arrow([(415, 744), (522, 744), (522, 619), (436, 619)]))

    b.append(pill(334, 286, "YES", 42, 20))
    b.append(pill(334, 548, "YES", 42, 20))
    b.append(pill(144, 214, "NO", 36, 20))
    b.append(pill(144, 474, "NO", 36, 20))
    b.append(pill(116, 744, "YES", 42, 20))
    b.append(pill(468, 744, "NO", 36, 20))

    # Right lane: Energy & Predictive Battery Analytics
    b.append('<rect x="622" y="24" width="554" height="828" rx="6" fill="#ffffff" stroke="#111827" stroke-width="1.6"/>')
    b.append(f'<text x="899" y="54" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="#111827">B. ENERGY &amp; PREDICTIVE BATTERY PIPELINE</text>')

    b.append(box(744, 78, 310, 78, "1. Read Sensors (Every 2 s)", ["Solar (PZEM) · Battery (Hall) · GPS"], fill="#f9fafb", ts=13, bs=11))
    b.append(diamond(899, 246, 118, 46, ["Sensors Valid", "& Calibrated?"]))
    b.append(box(1024, 326, 132, 78, "Pause TTE", ["Never Guesses", "(Safe NULL)"], dashed=True, ts=12, bs=10.5))
    b.append(box(720, 360, 274, 78, "2. Upload via 4G LTE", ["SIMCom A7670E HTTPS", "Saves Offline if No Signal"], ts=13, bs=11))
    b.append(box(729, 496, 340, 92, "3. Predict Battery Runtime", ["Count Real Charge (SOC %)", "Predict Minutes Left (TTE) + CSV"], fill="#f3f4f6", sw=2.2, ts=13, bs=11))
    b.append(diamond(899, 672, 124, 46, ["Low SOC (≤25%)", "OR Tamper?"]))
    b.append(box(646, 756, 228, 68, "Send Instant Alert", ["Driver & Manila TODA"], fill="#f3f4f6", ts=12.5, bs=11))
    b.append(box(924, 756, 228, 68, "Update Live App", ["Charts, Map & Reports"], ts=12.5, bs=11))

    b.append(arrow([(899, 156), (899, 200)]))
    b.append(arrow([(899, 292), (899, 360)]))
    b.append(arrow([(1017, 246), (1090, 246), (1090, 326)]))
    b.append(arrow([(1090, 404), (1090, 464), (899, 464), (899, 496)]))
    b.append(arrow([(899, 438), (899, 496)]))
    b.append(arrow([(899, 588), (899, 626)]))
    b.append(arrow([(775, 672), (760, 672), (760, 756)]))
    b.append(arrow([(1023, 672), (1038, 672), (1038, 756)]))

    # Cross-lane Tamper Arrow
    b.append(arrow([(436, 598), (600, 598), (600, 399), (720, 399)], dashed=True))
    b.append(pill(600, 498, "TAMPER", 64, 20))

    b.append(pill(866, 326, "YES", 42, 20))
    b.append(pill(1056, 246, "NO", 36, 20))
    b.append(pill(760, 712, "YES", 42, 20))
    b.append(pill(1038, 712, "NO", 36, 20))

    (DIAG_DIR / "SOLAIR_REVISED_PROCESS_FLOWCHART.svg").write_text(svg_doc(W, H, "\n  ".join(b)), encoding="utf-8")


# =============================================================================
# 4. COMPACT 4:3 B&W MECHANICAL LAYOUT (1200 x 880 — NO STRETCHED BOXES!)
# =============================================================================
def build_compact_mechanical():
    W, H = 1200, 880
    b = []

    # Top: Top Plan View
    b.append('<rect x="24" y="24" width="760" height="420" rx="6" fill="#ffffff" stroke="#111827" stroke-width="1.6"/>')
    b.append(f'<text x="44" y="52" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#111827">A. TOP PLAN VIEW — ROOF CANOPY (2,134 × 1,385 mm)</text>')

    b.append('<rect x="52" y="88" width="560" height="270" rx="16" fill="#f9fafb" stroke="#6b7280" stroke-width="1.6" stroke-dasharray="7 5"/>')
    b.append(f'<text x="122" y="218" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#374151">FRONT</text>')
    b.append(f'<text x="122" y="234" text-anchor="middle" font-family="{FONT}" font-size="10.5" fill="#4b5563">BEMAC 68VM</text>')

    # Usable canopy
    b.append('<rect x="218" y="96" width="376" height="254" rx="4" fill="#ffffff" stroke="#111827" stroke-width="2.2"/>')
    for ry in [102, 219, 336]:
        b.append(f'<rect x="234" y="{ry}" width="322" height="7" fill="#d1d5db" stroke="#111827" stroke-width="1"/>')
    b.append('<rect x="240" y="106" width="118" height="234" fill="url(#pv-bw)" stroke="#111827" stroke-width="2"/>')
    b.append('<rect x="364" y="106" width="118" height="234" fill="url(#pv-bw)" stroke="#111827" stroke-width="2"/>')
    b.append(box(254, 198, 90, 48, "PV 1", ["200 W"], ts=11, bs=10))
    b.append(box(378, 198, 90, 48, "PV 2", ["200 W"], ts=11, bs=10))

    b.append(box(498, 120, 78, 52, "CPE", ["IP65"], ts=10.5, bs=9.5))
    b.append(box(498, 194, 78, 52, "PWR", ["MPPT"], ts=10.5, bs=9.5))
    b.append(box(498, 268, 78, 52, "FUSE", ["Box"], ts=10.5, bs=9.5))

    for cx in [260, 400, 536]:
        b.append(f'<rect x="{cx}" y="90" width="20" height="8" fill="#111827"/>')
        b.append(f'<rect x="{cx}" y="348" width="20" height="8" fill="#111827"/>')

    b.append(arrow([(644, 96), (644, 350)], both=True, w=1.5))
    b.append(f'<text x="656" y="228" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#111827">1,385 mm W</text>')
    b.append(arrow([(218, 384), (594, 384)], both=True, w=1.5))
    b.append(f'<text x="406" y="405" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#111827">Canopy: 2,134 mm (Panels 1,340 mm · Rear Free ~794 mm)</text>')
    b.append(f'<text x="406" y="426" text-anchor="middle" font-family="{FONT}" font-size="10.8" fill="#4b5563">Black bars = 6 custom rubber-lined J-clamps · Micro-VAWT omitted from roof</text>')

    # Bottom: Side Elevation
    b.append('<rect x="24" y="466" width="760" height="388" rx="6" fill="#ffffff" stroke="#111827" stroke-width="1.6"/>')
    b.append(f'<text x="44" y="496" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#111827">B. SIDE ELEVATION — ZERO-DRILL MOUNT &amp; BATTERY BAY</text>')

    b.append('<line x1="68" y1="800" x2="740" y2="800" stroke="#111827" stroke-width="1.8"/>')
    b.append('<path d="M 150 766 L 150 698 L 216 674 L 260 590 L 548 590 L 548 766 Z" fill="#f9fafb" stroke="#111827" stroke-width="2"/>')
    b.append('<circle cx="220" cy="772" r="26" fill="#ffffff" stroke="#111827" stroke-width="3.6"/>')
    b.append('<circle cx="496" cy="772" r="26" fill="#ffffff" stroke="#111827" stroke-width="3.6"/>')
    b.append('<rect x="272" y="572" width="264" height="11" fill="#111827"/>')
    b.append(box(306, 706, 174, 52, "BEMAC 55.2 V", ["80 Ah SCiB Pack"], fill="#e5e7eb", ts=11, bs=10))
    b.append(arrow([(536, 583), (576, 583), (576, 732), (480, 732)], dashed=True))
    b.append(box(594, 616, 168, 86, "Conduit Drop", ["Removable Plug", "No VCU Bypass"], ts=11.5, bs=10.5))
    b.append(arrow([(116, 590), (116, 800)], both=True, w=1.5))
    b.append(f'<text x="80" y="698" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="#111827">1,820 mm</text>')

    # Right Column: Compact Spec Stack
    b.append('<rect x="806" y="24" width="370" height="830" rx="6" fill="#f9fafb" stroke="#111827" stroke-width="1.6"/>')
    b.append(f'<text x="828" y="54" font-family="{FONT}" font-size="14" font-weight="700" fill="#111827">C. VERIFIED DIMENSIONS</text>')
    b.append('<line x1="828" y1="68" x2="1154" y2="68" stroke="#111827" stroke-width="1.4"/>')

    specs = [
        ("BEMAC 68VM Body", ["3,300 × 1,440 × 1,820 mm", "Net 530 kg · Payload 385 kg"]),
        ("All-in-One Canopy", ["2,134 × 1,385 mm footprint", "70–73 mm edge · No bolts"]),
        ("Solar Array & Frame", ["2 × 200 W (1,340 × 1,320 mm)", "3 × 4040 rails · Zero overhang"]),
        ("Zero-Drill Clamps", ["4–6 custom steel J-clamps", "Rubber pads + M8 nyloc nuts"]),
        ("Estimated Total Mass", ["~31–35 kg (<9.5% payload)", "Weigh on scale before LTO"]),
        ("Pre-LTO Field Checks", ["Measure final height & mass", "Verify underside ledge depth"])
    ]
    y = 90
    for title, lines in specs:
        b.append(box(828, y, 326, 108, title, lines, fill="#ffffff", ts=12.5, bs=11.5))
        y += 126

    (DIAG_DIR / "BEMAC_68VM_MECHANICAL_INTEGRATION.svg").write_text(svg_doc(W, H, "\n  ".join(b)), encoding="utf-8")


if __name__ == "__main__":
    build_pup_ipo()
    build_compact_electrical()
    build_compact_process()
    build_compact_mechanical()
    print("Built all 4 compact A4-proportioned PUP B&W manuscript diagrams.")
