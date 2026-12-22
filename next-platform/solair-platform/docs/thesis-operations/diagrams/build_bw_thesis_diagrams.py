#!/usr/bin/env python3
"""
Builds 5 crisp, ultra-minimal BLACK & WHITE academic thesis & defense diagrams
(IEEE / PUP print-ready, big clean typography, 60-70% less text, strict orthogonal routing):

  1. BEMAC_68VM_ELECTRICAL_SYSTEM_ARCHITECTURE.svg  (Block Diagram — Minimal B&W)
  2. SOLTRIKE_REVISED_CONCEPTUAL_FRAMEWORK.svg      (IPO Conceptual Framework — Minimal B&W)
  3. SOLTRIKE_REVISED_PROCESS_FLOWCHART.svg         (Process & Edge Anti-Tamper Flowchart — Minimal B&W)
  4. BEMAC_68VM_MECHANICAL_INTEGRATION.svg          (Mechanical Integration Envelope — Minimal B&W)
  5. SOLTRIKE_ML_DIP_PIPELINE_BW.svg                (Predictive Analytics + DIP Fusion Pipeline — Minimal B&W)
"""
from pathlib import Path
from html import escape

DIAG_DIR = Path(__file__).resolve().parent
FONT = "DejaVu Sans, Arial, Helvetica, sans-serif"

BW_DEFS = """
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#111827"/>
    </marker>
    <marker id="arr-s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 10 1 L 1 5 L 10 9 z" fill="#111827"/>
    </marker>
    <marker id="arr-m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#4b5563"/>
    </marker>
    <pattern id="pv-bw" width="18" height="18" patternUnits="userSpaceOnUse">
      <rect width="18" height="18" fill="#ffffff"/>
      <path d="M 18 0 L 0 0 0 18" fill="none" stroke="#9ca3af" stroke-width="1"/>
    </pattern>
  </defs>
"""


def svg_doc(w: int, h: int, body: str) -> str:
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{BW_DEFS}<rect width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>\n'


def title_bar(w: int, title: str, sub: str) -> str:
    return f"""
  <rect x="0" y="0" width="{w}" height="82" fill="#ffffff"/>
  <line x1="36" y1="80" x2="{w-36}" y2="80" stroke="#111827" stroke-width="2.2"/>
  <text x="36" y="40" font-family="{FONT}" font-size="22" font-weight="700" fill="#111827">{escape(title)}</text>
  <text x="36" y="65" font-family="{FONT}" font-size="13.5" font-weight="400" fill="#4b5563">{escape(sub)}</text>
"""


def box(x: float, y: float, w: float, h: float, title: str, lines: list[str] = None,
        fill: str = "#ffffff", dashed: bool = False, rx: float = 4, title_size: float = 13.5, body_size: float = 11.8, stroke_w: float = 2.0) -> str:
    lines = lines or []
    dash = ' stroke-dasharray="7 5"' if dashed else ""
    total = 1 + len(lines)
    lh = 20
    start_y = y + (h - (total - 1) * lh) / 2 + 4
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="#111827" stroke-width="{stroke_w}"{dash}/>']
    out.append(f'<text x="{x+w/2:.1f}" y="{start_y:.1f}" text-anchor="middle" font-family="{FONT}" font-size="{title_size}" font-weight="700" fill="#111827">{escape(title)}</text>')
    for i, ln in enumerate(lines, 1):
        out.append(f'<text x="{x+w/2:.1f}" y="{start_y + i*lh:.1f}" text-anchor="middle" font-family="{FONT}" font-size="{body_size}" font-weight="400" fill="#374151">{escape(ln)}</text>')
    return "\n  ".join(out)


def diamond(cx: float, cy: float, rx: float, ry: float, lines: list[str], fill: str = "#ffffff") -> str:
    pts = f"{cx:.1f},{cy-ry:.1f} {cx+rx:.1f},{cy:.1f} {cx:.1f},{cy+ry:.1f} {cx-rx:.1f},{cy:.1f}"
    lh = 18
    sy = cy - (len(lines) - 1) * lh / 2 + 4
    out = [f'<polygon points="{pts}" fill="{fill}" stroke="#111827" stroke-width="2.0"/>']
    for i, ln in enumerate(lines):
        out.append(f'<text x="{cx:.1f}" y="{sy + i*lh:.1f}" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#111827">{escape(ln)}</text>')
    return "\n  ".join(out)


def arrow(pts: list[tuple[float, float]], dashed: bool = False, both: bool = False, w: float = 2.2) -> str:
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    ms = ' marker-start="url(#arr-s)"' if both else ""
    return f'<polyline points="{p}" fill="none" stroke="#111827" stroke-width="{w}"{dash}{ms} marker-end="url(#arr)"/>'


def pill(x: float, y: float, text: str, w: float = 48, h: float = 22) -> str:
    return (
        f'<rect x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" fill="#ffffff" stroke="#111827" stroke-width="1.4"/>'
        f'<text x="{x:.1f}" y="{y+4:.1f}" text-anchor="middle" font-family="{FONT}" font-size="10.8" font-weight="700" fill="#111827">{escape(text)}</text>'
    )


# =============================================================================
# 1. ELECTRICAL & IOT SYSTEM BLOCK DIAGRAM (MINIMAL B&W)
# =============================================================================
def build_electrical_bw():
    W, H = 1600, 920
    b = [title_bar(W, "SOLTRIKE — SYSTEM BLOCK DIAGRAM (POWER, SENSING, EDGE & CLOUD)",
                   "Clean Black & White Thesis Sheet · Solar-First Harvesting · Standalone Empirical Wind · Predictive Analytics & IoT")]

    # Zone 1: Solar Power Path
    b.append('<rect x="36" y="106" width="1528" height="200" rx="6" fill="#f9fafb" stroke="#9ca3af" stroke-width="1.5"/>')
    b.append(f'<text x="54" y="132" font-family="{FONT}" font-size="13" font-weight="700" fill="#111827">1. PRIMARY SOLAR HARVESTING &amp; PROTECTION PATH</text>')

    b.append(box(58, 154, 210, 120, "Solar PV Array", ["2 × 200 W (Series)", "400 Wp · 39.4 V Vmp"]))
    b.append(box(316, 154, 210, 120, "PV DC Breaker", ["TOMZN 2P 16 A", "500 VDC Isolation"]))
    b.append(box(574, 154, 224, 120, "Boost MPPT", ["MPT-7210A", "54.6 V / 2.0 A Cap"]))
    b.append(box(846, 154, 210, 120, "Output Isolator", ["CNLONQ 40 A", "Manual Cutoff"]))
    b.append(box(1104, 154, 194, 120, "Solar Metering", ["PZEM-017 + Shunt", "50 A / 75 mV"]))
    b.append(box(1346, 154, 196, 120, "Battery Bus", ["Alpha: 48 V 10 Ah", "Beta: BEMAC 55.2 V"], fill="#f3f4f6"))

    for x1, x2 in [(268, 316), (526, 574), (798, 846), (1056, 1104), (1298, 1346)]:
        b.append(arrow([(x1, 214), (x2, 214)]))

    # Zone 2: Standalone Wind (Dashed)
    b.append('<rect x="36" y="328" width="1528" height="114" rx="6" fill="#ffffff" stroke="#9ca3af" stroke-width="1.5" stroke-dasharray="8 5"/>')
    b.append(f'<text x="54" y="354" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#374151">2. OPTIONAL MICRO-VAWT (STANDALONE EMPIRICAL EVALUATION ONLY — NOT CONNECTED TO VEHICLE BATTERY)</text>')
    b.append(box(58, 368, 320, 56, "3-Phase Micro-VAWT", ["Unlabelled Savonius"], dashed=True))
    b.append(box(454, 368, 320, 56, "Rectifier / Bench Load", ["Standalone Triage"], dashed=True))
    b.append(box(850, 368, 320, 56, "Multimeter Logging", ["V, Ω, Loaded Power"], dashed=True))
    b.append(box(1246, 368, 296, 56, "Ch. 4 Feasibility Data", ["Omitted From Roof"], dashed=True, fill="#f9fafb"))
    for x1, x2 in [(378, 454), (774, 850), (1170, 1246)]:
        b.append(arrow([(x1, 396), (x2, 396)], dashed=True))

    # Zone 3: Sensing, Edge MCU, Alarm & Cloud Platform
    b.append('<rect x="36" y="464" width="1528" height="398" rx="6" fill="#f9fafb" stroke="#9ca3af" stroke-width="1.5"/>')
    b.append(f'<text x="54" y="490" font-family="{FONT}" font-size="13" font-weight="700" fill="#111827">3. SENSING, EDGE ANTI-TAMPER MCU, POWER REGULATION &amp; CLOUD PLATFORM</text>')

    # Left column: 4 Inputs
    b.append(box(58, 514, 290, 72, "Solar Meter (RS485)", ["PZEM-017 → MAX3485"]))
    b.append(box(58, 602, 290, 72, "Net Current Sensor", ["YHDC HSTS016L → ADS1115"]))
    b.append(box(58, 690, 290, 72, "Motion & Lid Tamper", ["MPU6500 IMU + KW11"]))
    b.append(box(58, 778, 290, 72, "GPS Receiver", ["NEO-6M (UART RX)"]))

    # Center-top: Regulated Power & Siren
    b.append(box(454, 514, 270, 86, "Fused Power Stage", ["10×38 1000 VDC Fuses", "48 V → 12 V → 5 V Buck"]))
    b.append(box(804, 514, 270, 86, "12 V Alarm Driver", ["MOSFET (Reset-Safe 0 V)", "5 s Bounded Active Siren"]))

    # Center-bottom: ESP32 Core
    b.append(box(454, 646, 330, 198, "ESP32-WROOM-32D",
                 ["Edge Anti-Tamper FSM", "DISARMED / ARMED / TRIGGERED", "Quality-Gated Telemetry", "Offline Event Buffer"],
                 fill="#f3f4f6", title_size=15, stroke_w=2.6))

    # Right side: LTE -> Cloud -> App
    b.append(box(876, 658, 224, 174, "LTE Modem", ["SIMCom A7670E", "PPP + HTTPS TLS", "Clock-Synced TX"]))
    b.append(box(1168, 514, 374, 130, "Cloud Backend & Analytics", ["Node 24 + PostgreSQL", "Coulomb SOC & TTE Forecast", "Critical Alerts & SOP 4 CSV"], fill="#f3f4f6"))
    b.append(box(1168, 686, 374, 146, "SOLTRIKE Web App / PWA", ["Energy & Charging Dashboard", "Manila GPS Map & Alerts", "DIP Module & User Manual"]))

    # Orthogonal wiring for Zone 3
    for y in [550, 638, 726, 814]:
        b.append(arrow([(348, y), (402, y), (402, 745), (454, 745)]))
    # Power -> ESP32 & Power -> Alarm
    b.append(arrow([(589, 600), (589, 646)]))
    b.append(arrow([(724, 557), (804, 557)]))
    # ESP32 -> Alarm Control
    b.append(arrow([(740, 646), (740, 620), (939, 620), (939, 600)]))
    b.append(f'<text x="840" y="613" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="700" fill="#111827">GPIO Control</text>')
    # ESP32 <-> LTE -> Cloud <-> App
    b.append(arrow([(784, 745), (876, 745)], both=True))
    b.append(arrow([(1100, 745), (1134, 745), (1134, 579), (1168, 579)], both=True))
    b.append(pill(1134, 666, "HTTPS", 58, 22))
    b.append(arrow([(1355, 644), (1355, 686)], both=True))

    # Footer legend
    b.append(f'<text x="36" y="895" font-family="{FONT}" font-size="11.5" fill="#4b5563">Solid line = Active power/data path  ·  Dashed line = Isolated / standalone empirical scope  ·  Black &amp; white print-ready thesis figure.</text>')

    (DIAG_DIR / "BEMAC_68VM_ELECTRICAL_SYSTEM_ARCHITECTURE.svg").write_text(svg_doc(W, H, "\n  ".join(b)), encoding="utf-8")


# =============================================================================
# 2. REVISED CONCEPTUAL FRAMEWORK — IPO MODEL (MINIMAL B&W)
# =============================================================================
def build_conceptual_bw():
    W, H = 1600, 820
    b = [title_bar(W, "SOLTRIKE — CONCEPTUAL FRAMEWORK (IPO MODEL)",
                   "Clean Black & White Thesis Sheet · Manila BEMAC 68VM · Solar-First · Predictive Battery Analytics & Anti-Tamper IoT")]

    cols = [
        (46, "INPUT", [
            ("Manila Field Baseline", ["16 BEMAC 68VM drivers", "2-bar gauge & theft gaps"]),
            ("Solar & Sensing Hardware", ["2×200 W PV + MPT-7210A", "PZEM-017 + HSTS016L-100A", "ESP32, IMU, GPS & LTE"]),
            ("Standalone VAWT & Scope", ["Offline wind feasibility", "≤₱50k budget boundary"], True),
            ("Standards & Metrics", ["V-Model · ISO/IEC 25010", "SOP 4.1–4.5 · DIP / ML"])
        ]),
        (580, "PROCESS", [
            ("Architecture & Safety", ["Zero-drill roof clamp", "EE & Motorpool review"]),
            ("Embedded & Cloud Build", ["Edge 3-state tamper FSM", "Coulomb SOC, TTE & alerts", "Clock-synced LTE HTTPS"]),
            ("Two-Stage Testing", ["Alpha: 48 V bench (SOP 4)", "Beta: Manila BEMAC + LTO"]),
            ("Acceptability & QA", ["IT & Manila TODA surveys", "Internal consistency audit"])
        ]),
        (1114, "OUTPUT", [
            ("Solar-First E-Trike Unit", ["400 Wp roof harvest", "Zero overhang · IP65"]),
            ("SOLTRIKE Live Platform", ["Energy & charging status", "SOC %, TTE & GPS alerts", "9-page User Manual"]),
            ("Empirical Findings", ["SOP 4.1–4.5 test results", "TTE vs. 2-bar dash proof", "Standalone VAWT verdict"]),
            ("Regulatory & Paper", ["Signed EE & LTO results", "Final BS CpE manuscript"])
        ])
    ]

    for cx, head, cards in cols:
        b.append(f'<rect x="{cx}" y="108" width="440" height="608" rx="6" fill="#ffffff" stroke="#111827" stroke-width="2.2"/>')
        b.append(f'<rect x="{cx}" y="108" width="440" height="44" rx="4" fill="#111827"/>')
        b.append(f'<text x="{cx+220}" y="136" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="#ffffff">{head}</text>')
        y = 172
        for item in cards:
            title, lines = item[0], item[1]
            dashed = len(item) > 2 and item[2]
            b.append(box(cx + 22, y, 396, 114, title, lines, fill="#f9fafb" if not dashed else "#ffffff", dashed=dashed, title_size=13.5, body_size=12))
            y += 132

    # Clean orthogonal connectors between I -> P -> O
    b.append(arrow([(486, 412), (580, 412)], w=2.8))
    b.append(arrow([(1020, 412), (1114, 412)], w=2.8))

    # Feedback loop along bottom
    b.append(arrow([(1334, 716), (1334, 768), (266, 768), (266, 716)], dashed=True, w=2.2))
    b.append(pill(800, 768, "FEEDBACK: ALPHA / BETA METRICS, EE & LTO REVIEW", w=420, h=30))

    (DIAG_DIR / "SOLAIR_REVISED_CONCEPTUAL_FRAMEWORK.svg").write_text(svg_doc(W, H, "\n  ".join(b)), encoding="utf-8")


# =============================================================================
# 3. REVISED SYSTEM PROCESS & ANTI-TAMPER FLOWCHART (MINIMAL B&W)
# =============================================================================
def build_process_bw():
    W, H = 1600, 880
    b = [title_bar(W, "SOLTRIKE — SYSTEM PROCESS & EDGE ANTI-TAMPER FLOWCHART",
                   "Clean Black & White Thesis Sheet · Starts at 00: DISARMED · Strict Orthogonal Yes/No Routing")]

    # Left Column: Edge Anti-Tamper FSM
    b.append('<rect x="36" y="106" width="746" height="736" rx="6" fill="#ffffff" stroke="#111827" stroke-width="1.8"/>')
    b.append(f'<text x="409" y="136" text-anchor="middle" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#111827">A. LOCAL EDGE ANTI-TAMPER FSM (ESP32)</text>')

    # Start capsule
    b.append(f'<rect x="249" y="156" width="320" height="54" rx="27" fill="#111827"/>')
    b.append(f'<text x="409" y="180" text-anchor="middle" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#ffffff">START · 00: DISARMED</text>')
    b.append(f'<text x="409" y="198" text-anchor="middle" font-family="{FONT}" font-size="11" fill="#e5e7eb">Siren Preloaded LOW (0 V)</text>')

    b.append(diamond(409, 290, 145, 48, ["ARM & ≥10 s", "& Lid Secure?"]))
    b.append(box(244, 386, 330, 74, "01: ARMED (Monitoring)", ["Poll MPU6500 IMU & KW11 Lid"], fill="#f9fafb"))
    b.append(diamond(409, 540, 145, 48, ["Lid Open OR", "IMU ≥200 ms?"]))
    b.append(box(244, 636, 330, 78, "02: TRIGGERED (Latched)", ["5 s Siren + Push LTE Alert"], fill="#f3f4f6", stroke_w=2.5))
    b.append(diamond(409, 780, 130, 42, ["DISARM Cmd?"]))

    # Main vertical spine
    b.append(arrow([(409, 210), (409, 242)]))
    b.append(arrow([(409, 338), (409, 386)]))
    b.append(arrow([(409, 460), (409, 492)]))
    b.append(arrow([(409, 588), (409, 636)]))
    b.append(arrow([(409, 714), (409, 738)]))

    # Left return paths (NO / YES)
    b.append(arrow([(264, 290), (132, 290), (132, 183), (249, 183)]))
    b.append(arrow([(264, 540), (176, 540), (176, 423), (244, 423)]))
    b.append(arrow([(279, 780), (84, 780), (84, 183), (249, 183)]))
    # Right loop (stay latched)
    b.append(arrow([(539, 780), (684, 780), (684, 675), (574, 675)]))

    b.append(pill(442, 360, "YES", 44, 22))
    b.append(pill(442, 610, "YES", 44, 22))
    b.append(pill(196, 290, "NO", 38, 22))
    b.append(pill(216, 540, "NO", 38, 22))
    b.append(pill(160, 780, "YES (Reset)", 84, 22))
    b.append(pill(626, 780, "NO (Keep)", 76, 22))

    # Right Column: Energy, Analytics & Cloud Pipeline
    b.append('<rect x="818" y="106" width="746" height="736" rx="6" fill="#ffffff" stroke="#111827" stroke-width="1.8"/>')
    b.append(f'<text x="1191" y="136" text-anchor="middle" font-family="{FONT}" font-size="14.5" font-weight="700" fill="#111827">B. SOLAR METERING, PREDICTIVE ANALYTICS &amp; IOT</text>')

    b.append(box(956, 162, 470, 78, "1. Sensor Acquisition (2 s Cadence)", ["PZEM-017 · HSTS016L-100A · GPS"], fill="#f9fafb"))
    b.append(diamond(1191, 326, 150, 48, ["Calibrated &", "Valid Data?"]))
    b.append(box(1378, 396, 162, 82, "Withhold", ["Publish NULL", "(No Guess %)"], dashed=True))
    b.append(box(956, 434, 370, 78, "2. Clock-Synced HTTPS Upload", ["SIMCom A7670E + Offline Buffer"]))
    b.append(box(956, 558, 470, 86, "3. Predictive Battery Analytics", ["Coulomb SOC % · Time-to-Empty (TTE)", "Charging Status · SOP 4 CSV"], fill="#f3f4f6", stroke_w=2.4))
    b.append(diamond(1191, 712, 150, 44, ["SOC ≤25/15%", "OR Tamper?"]))
    b.append(box(846, 768, 296, 56, "Push Scoped Alert", ["Driver & Manila TODA"], fill="#f3f4f6"))
    b.append(box(1240, 768, 296, 56, "Update Live Dashboard", ["Charts, Map & Logs"]))

    b.append(arrow([(1191, 240), (1191, 278)]))
    b.append(arrow([(1191, 374), (1191, 434)]))
    b.append(arrow([(1341, 326), (1459, 326), (1459, 396)]))
    b.append(arrow([(1459, 478), (1459, 526), (1191, 526), (1191, 558)]))
    b.append(arrow([(1191, 512), (1191, 558)]))
    b.append(arrow([(1191, 644), (1191, 668)]))
    b.append(arrow([(1041, 712), (994, 712), (994, 768)]))
    b.append(arrow([(1341, 712), (1388, 712), (1388, 768)]))

    # Cross-lane Tamper Trigger Arrow (orthogonal)
    b.append(arrow([(574, 658), (800, 658), (800, 473), (956, 473)], dashed=True))
    b.append(pill(800, 564, "TAMPER", 68, 22))

    b.append(pill(1156, 402, "YES", 44, 22))
    b.append(pill(1408, 326, "NO", 38, 22))
    b.append(pill(1012, 712, "YES", 44, 22))
    b.append(pill(1372, 712, "NO", 38, 22))

    (DIAG_DIR / "SOLAIR_REVISED_PROCESS_FLOWCHART.svg").write_text(svg_doc(W, H, "\n  ".join(b)), encoding="utf-8")


# =============================================================================
# 4. BEMAC 68VM MECHANICAL INTEGRATION ENVELOPE (MINIMAL B&W)
# =============================================================================
def build_mechanical_bw():
    W, H = 1600, 920
    b = [title_bar(W, "SOLTRIKE — BEMAC 68VM MECHANICAL INTEGRATION (SOLAR-FIRST)",
                   "Clean Black & White Thesis Sheet · All-in-One Canopy (Zero Drilling) · Custom J-Clamps · Wind Turbine Omitted From Roof")]

    # Left Top: Top Plan View
    b.append('<rect x="36" y="106" width="996" height="402" rx="6" fill="#ffffff" stroke="#111827" stroke-width="1.8"/>')
    b.append(f'<text x="56" y="136" font-family="{FONT}" font-size="14" font-weight="700" fill="#111827">A. TOP PLAN VIEW — ROOF ENVELOPE (2,134 × 1,385 mm)</text>')

    # Vehicle dashed outline
    b.append('<rect x="76" y="168" width="660" height="288" rx="18" fill="#f9fafb" stroke="#6b7280" stroke-width="1.8" stroke-dasharray="8 5"/>')
    b.append(f'<text x="164" y="308" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#374151">FRONT</text>')
    b.append(f'<text x="164" y="326" text-anchor="middle" font-family="{FONT}" font-size="11" fill="#4b5563">BEMAC 68VM</text>')

    # Usable canopy
    b.append('<rect x="289" y="174" width="427" height="277" rx="4" fill="#ffffff" stroke="#111827" stroke-width="2.4"/>')
    # 3 x 4040 rails
    for ry in [178, 308, 439]:
        b.append(f'<rect x="307" y="{ry}" width="366" height="8" fill="#d1d5db" stroke="#111827" stroke-width="1.2"/>')
    # 2 x 200 W PV Panels
    b.append('<rect x="313" y="180" width="134" height="264" fill="url(#pv-bw)" stroke="#111827" stroke-width="2.2"/>')
    b.append('<rect x="452" y="180" width="134" height="264" fill="url(#pv-bw)" stroke="#111827" stroke-width="2.2"/>')
    b.append(f'<rect x="332" y="286" width="96" height="52" rx="4" fill="#ffffff" stroke="#111827" stroke-width="1.4"/>')
    b.append(f'<text x="380" y="308" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#111827">PV 1 · 200 W</text>')
    b.append(f'<text x="380" y="326" text-anchor="middle" font-family="{FONT}" font-size="10.5" fill="#374151">10 kg</text>')
    b.append(f'<rect x="471" y="286" width="96" height="52" rx="4" fill="#ffffff" stroke="#111827" stroke-width="1.4"/>')
    b.append(f'<text x="519" y="308" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#111827">PV 2 · 200 W</text>')
    b.append(f'<text x="519" y="326" text-anchor="middle" font-family="{FONT}" font-size="10.5" fill="#374151">10 kg</text>')

    # Rear IP65 boxes
    b.append(box(602, 198, 86, 56, "CPE", ["IP65"], title_size=11, body_size=9.8))
    b.append(box(602, 274, 86, 56, "PWR", ["MPPT"], title_size=11, body_size=9.8))
    b.append(box(602, 350, 86, 56, "FUSE", ["DC Box"], title_size=11, body_size=9.8))

    # 6 custom clamps on roof edge
    for cx in [334, 492, 650]:
        b.append(f'<rect x="{cx}" y="168" width="22" height="10" fill="#111827"/>')
        b.append(f'<rect x="{cx}" y="446" width="22" height="10" fill="#111827"/>')

    # Clean dimension callouts right of plan
    b.append(arrow([(754, 174), (754, 451)], both=True, w=1.6))
    b.append(f'<text x="768" y="318" font-family="{FONT}" font-size="12" font-weight="700" fill="#111827">1,385 mm W</text>')
    b.append(arrow([(289, 478), (716, 478)], both=True, w=1.6))
    b.append(f'<text x="502" y="497" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="#111827">Canopy Length: 2,134 mm (Panels 1,340 mm · Rear Free ~794 mm)</text>')
    b.append(box(864, 210, 148, 130, "VAWT Omitted", ["Zero Overhang", "Standalone Only"], dashed=True, title_size=12, body_size=10.5))

    # Left Bottom: Side Elevation
    b.append('<rect x="36" y="530" width="996" height="346" rx="6" fill="#ffffff" stroke="#111827" stroke-width="1.8"/>')
    b.append(f'<text x="56" y="560" font-family="{FONT}" font-size="14" font-weight="700" fill="#111827">B. SIDE ELEVATION — ZERO-DRILL CLAMP &amp; UNDERSEAT BATTERY</text>')

    # Simple crisp vehicle side silhouette
    b.append('<line x1="88" y1="826" x2="960" y2="826" stroke="#111827" stroke-width="1.8"/>')
    b.append('<path d="M 190 792 L 190 720 L 265 696 L 315 612 L 668 612 L 668 792 Z" fill="#f9fafb" stroke="#111827" stroke-width="2.2"/>')
    b.append('<circle cx="268" cy="798" r="28" fill="#ffffff" stroke="#111827" stroke-width="4"/>')
    b.append('<circle cx="606" cy="798" r="28" fill="#ffffff" stroke="#111827" stroke-width="4"/>')
    # Roof rack & panels on top
    b.append('<rect x="326" y="592" width="328" height="12" fill="#111827"/>')
    b.append('<rect x="334" y="604" width="24" height="14" fill="#4b5563"/>')
    b.append('<rect x="618" y="604" width="24" height="14" fill="#4b5563"/>')
    # Underseat battery
    b.append(box(384, 732, 204, 52, "BEMAC 55.2 V / 80 Ah", ["Underseat Pack"], fill="#e5e7eb", title_size=11.5, body_size=10.2))
    # Rear cable drop
    b.append(arrow([(654, 604), (696, 604), (696, 758), (588, 758)], dashed=True))
    b.append(box(726, 636, 274, 92, "Protected Conduit Drop", ["Removable Connector", "No VCU / BMS Bypass"], title_size=12, body_size=11))
    b.append(arrow([(152, 612), (152, 826)], both=True, w=1.6))
    b.append(f'<text x="112" y="724" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#111827">1,820 mm</text>')
    b.append(f'<text x="112" y="740" text-anchor="middle" font-family="{FONT}" font-size="10.5" fill="#4b5563">Stock H</text>')

    # Right Column: Concise Verified Spec Table (Low Text!)
    b.append('<rect x="1056" y="106" width="508" height="770" rx="6" fill="#f9fafb" stroke="#111827" stroke-width="1.8"/>')
    b.append(f'<text x="1080" y="140" font-family="{FONT}" font-size="15" font-weight="700" fill="#111827">C. KEY MECHANICAL SPECIFICATIONS</text>')
    b.append('<line x1="1080" y1="154" x2="1540" y2="154" stroke="#111827" stroke-width="1.5"/>')

    specs = [
        ("BEMAC 68VM Body", ["3,300 × 1,440 × 1,820 mm", "Net 530 kg · Payload 385 kg"]),
        ("Usable Roof Canopy", ["2,134 × 1,385 mm (All-in-One)", "70–73 mm edge · No factory bolts"]),
        ("Solar Array & Rails", ["2 × 200 W (1,340 × 1,320 mm)", "3 × 4040 rails · Zero overhang"]),
        ("Zero-Drill Mounting", ["4–6 custom rubber-lined J-clamps", "Nyloc nuts · No drilling/welding"]),
        ("Estimated Total Mass", ["~31–35 kg (<9.5% of payload)", "Weigh on scale before LTO"]),
        ("Pre-LTO Field Checks", ["Measure final height & mass", "Verify underside ledge depth"])
    ]
    y = 178
    for title, lines in specs:
        b.append(box(1080, y, 460, 96, title, lines, fill="#ffffff", title_size=13, body_size=11.8))
        y += 114

    (DIAG_DIR / "BEMAC_68VM_MECHANICAL_INTEGRATION.svg").write_text(svg_doc(W, H, "\n  ".join(b)), encoding="utf-8")


# =============================================================================
# 5. NEW: PREDICTIVE ANALYTICS & DIP FUSION PIPELINE (MINIMAL B&W FOR SLIDES!)
# =============================================================================
def build_ml_dip_bw():
    W, H = 1600, 740
    b = [title_bar(W, "SOLTRIKE — PREDICTIVE ANALYTICS & DIGITAL IMAGE PROCESSING PIPELINE",
                   "Clean Black & White Architecture · Fuses Existing Energy/Tamper Telemetry With Zero-Hardware DIP & Lightweight ML")]

    # Row 1: Existing Real-Time Telemetry & Predictive Analytics (BUILT)
    b.append('<rect x="36" y="108" width="1528" height="214" rx="6" fill="#f9fafb" stroke="#111827" stroke-width="1.8"/>')
    b.append(f'<text x="56" y="136" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#111827">A. EXISTING ANALYTICAL CORE (LIVE IN SOLTRIKE APP)</text>')

    b.append(box(58, 158, 290, 134, "1. Live Sensor Streams", ["PZEM-017 (Solar W / Wh)", "HSTS016L (Net Current A)", "MPU6500 IMU + Lid Switch"]))
    b.append(box(416, 158, 330, 134, "2. Edge & Cloud Analytics", ["Coulomb SOC: Q₀ + ∫ I dt", "Time-to-Empty (TTE) Forecast", "200 ms IMU Tamper Classifier"], fill="#f3f4f6", stroke_w=2.4))
    b.append(box(814, 158, 330, 134, "3. Actionable Outputs", ["Charging Status & Duration", "Critical Low-SOC Alerts", "Latched Tamper + GPS Pin"]))
    b.append(box(1212, 158, 326, 134, "4. Quantitative Evaluation", ["TTE Accuracy: MAE / RMSE", "Anti-Tamper: Confusion Matrix", "1-Click Research CSV Export"]))

    for x1, x2 in [(348, 416), (746, 814), (1144, 1212)]:
        b.append(arrow([(x1, 225), (x2, 225)]))

    # Row 2: Proposed DIP + ML Fusion Layer (ZERO EXTRA HARDWARE!)
    b.append('<rect x="36" y="366" width="1528" height="284" rx="6" fill="#ffffff" stroke="#111827" stroke-width="2.0" stroke-dasharray="8 5"/>')
    b.append(f'<text x="56" y="394" font-family="{FONT}" font-size="13.5" font-weight="700" fill="#111827">B. PROPOSED DIP &amp; ML FUSION LAYER (₱0 EXTRA HARDWARE · INTEGRATED IN WEB APP)</text>')

    # Sub-track 1: DIP Optical Gauge & Visual Verification
    b.append(box(58, 420, 250, 100, "Phone / Camera Input", ["BEMAC 2-Bar Dash Photo", "or Triggered Box Frame"]))
    b.append(box(360, 420, 270, 100, "DIP Preprocessing", ["ROI Crop · Grayscale", "Gaussian Blur / CLAHE"]))
    b.append(box(682, 420, 286, 100, "Segmentation & Ops", ["HSV / Otsu Threshold", "Morphology · absdiff"]))
    b.append(box(1020, 420, 248, 100, "Feature Extraction", ["Lit Bar Count (0–5)", "Intruder Contour Box"]))
    b.append(box(1320, 420, 218, 100, "Live App Fusion", ["Flags 2-Bar Mismatch", "Cuts False Alarms"], fill="#f3f4f6", stroke_w=2.4))

    for x1, x2 in [(308, 360), (630, 682), (968, 1020), (1268, 1320)]:
        b.append(arrow([(x1, 470), (x2, 470)]))

    # Sub-track 2: Lightweight ML Regression Extension (Bottom bar)
    b.append(box(58, 546, 1480, 78, "ML Extension Path (Trained on Exported SOP 4 CSVs):  Lightweight Regression (Linear / Random Forest) refines Physics TTE across Manila load & traffic",
                 ["Physics Coulomb Baseline (Safe Fallback)  +  Historical Discharge & Solar Harvest Features  →  Lower TTE MAE / RMSE (Minutes)"],
                 fill="#f9fafb", title_size=12.8, body_size=11.5))

    # Vertical fusion connector linking DIP/ML up into Live App Evaluation
    b.append(arrow([(1429, 420), (1429, 292)], dashed=True, w=2.4))
    b.append(pill(1429, 346, "LOGS TO APP", 104, 22))

    b.append(f'<text x="36" y="694" font-family="{FONT}" font-size="11.5" fill="#4b5563">All existing analytics are live in SOLTRIKE today; DIP and ML regression layers plug directly into existing dashboard_bars_observed, Alerts, and CSV pipelines.</text>')

    (DIAG_DIR / "SOLTRIKE_ML_DIP_PIPELINE_BW.svg").write_text(svg_doc(W, H, "\n  ".join(b)), encoding="utf-8")


if __name__ == "__main__":
    build_electrical_bw()
    build_conceptual_bw()
    build_process_bw()
    build_mechanical_bw()
    build_ml_dip_bw()
    print("Built all 5 minimal Black & White thesis/defense SVGs.")
