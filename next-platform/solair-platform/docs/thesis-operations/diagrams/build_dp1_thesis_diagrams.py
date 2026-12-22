#!/usr/bin/env python3
"""Generate publication-ready, strictly orthogonal DP1 revised thesis diagrams:
1. SOLAIR_REVISED_CONCEPTUAL_FRAMEWORK.svg (IPO Model — Manila BEMAC, Solar-First + Empirical VAWT)
2. SOLAIR_REVISED_PROCESS_FLOWCHART.svg (System Process & Security FSM — 00: DISARMED, Yes/No Orthogonal)
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = Path(__file__).resolve().parent
PUB_DIR = ROOT / "public" / "ops-visuals"
PUB_DIR.mkdir(parents=True, exist_ok=True)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def txt(x: float, y: float, s: str, size: float = 13, fill: str = "#0f172a",
        weight: str = "400", anchor: str = "middle") -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
        f'font-family="DejaVu Sans, Arial, Helvetica, sans-serif" '
        f'font-size="{size:.1f}" font-weight="{weight}" fill="{fill}">{esc(s)}</text>'
    )


def mtxt(x: float, y: float, lines: list[str], size: float = 12, fill: str = "#0f172a",
         weight: str = "400", anchor: str = "middle", lh: float = 18.0, bold_first: bool = False) -> str:
    sy = y - ((len(lines) - 1) * lh) / 2.0 + size * 0.35
    out = []
    for i, line in enumerate(lines):
        wt = "700" if (bold_first and i == 0) else weight
        out.append(
            f'<text x="{x:.1f}" y="{sy + i*lh:.1f}" text-anchor="{anchor}" '
            f'font-family="DejaVu Sans, Arial, Helvetica, sans-serif" '
            f'font-size="{size:.1f}" font-weight="{wt}" fill="{fill}">{esc(line)}</text>'
        )
    return "".join(out)


def rect_box(x: float, y: float, w: float, h: float, lines: list[str], fill: str = "#ffffff",
             stroke: str = "#0f172a", text_fill: str = "#0f172a", size: float = 11.8,
             lh: float = 17.0, bold_first: bool = True, rx: float = 4, dashed: bool = False) -> str:
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.8"{dash}/>'
        + mtxt(x + w / 2.0, y + h / 2.0, lines, size=size, fill=text_fill, lh=lh, bold_first=bold_first)
    )


def diamond(cx: float, cy: float, hw: float, hh: float, lines: list[str],
            fill: str = "#fffbeb", stroke: str = "#b45309", text_fill: str = "#78350f", size: float = 11.2) -> str:
    pts = f"{cx:.1f},{cy-hh:.1f} {cx+hw:.1f},{cy:.1f} {cx:.1f},{cy+hh:.1f} {cx-hw:.1f},{cy:.1f}"
    return (
        f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
        + mtxt(cx, cy, lines, size=size, fill=text_fill, weight="700", lh=15.0)
    )


def line_orth(pts: list[tuple[float, float]], color: str = "#334155", width: float = 2.2,
              arrow: str = "arr-dark", dashed: bool = False) -> str:
    pstr = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    me = f' marker-end="url(#{arrow})"' if arrow else ""
    return f'<polyline points="{pstr}" fill="none" stroke="{color}" stroke-width="{width}"{dash}{me}/>'


DEFS = '''
  <defs>
    <marker id="arr-dark" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#334155"/>
    </marker>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#1d4ed8"/>
    </marker>
    <marker id="arr-green" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#15803d"/>
    </marker>
    <marker id="arr-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#b91c1c"/>
    </marker>
  </defs>
'''


def build_conceptual_framework() -> str:
    W, H = 1600, 920
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  {DEFS}
  <rect width="{W}" height="{H}" fill="#ffffff"/>

  <!-- Header -->
  <rect x="0" y="0" width="{W}" height="82" fill="#0f172a"/>
  {txt(36, 37, "SOLTRIKE — REVISED CONCEPTUAL FRAMEWORK (IPO MODEL · DP1 PANEL ALIGNED)", size=21, fill="#ffffff", weight="700", anchor="start")}
  {txt(36, 63, "Manila BEMAC 68VM Only (Malabon Removed) · Solar-First Active Harvesting · Standalone Micro-VAWT Feasibility · Budget-Bounded (≤ ₱50,000)", size=12.8, fill="#cbd5e1", anchor="start")}

  <!-- COLUMN 1: INPUT -->
  <rect x="34" y="108" width="466" height="682" rx="8" fill="#f8fafc" stroke="#1e40af" stroke-width="2"/>
  <rect x="34" y="108" width="466" height="44" rx="8" fill="#1e40af"/>
  {txt(267, 136, "INPUT", size=16, fill="#ffffff", weight="700")}

  {rect_box(54, 170, 426, 126, [
      "1. Manila Operational Baseline (SOP 1)",
      "• Manila BEMAC 68VM drivers (n=16) & key informant",
      "• Documented battery depletion, 2-bar gauge gap & theft",
      "• BEMAC specs: 55.2 V / 80 Ah SCiB, 2,134×1,385 canopy",
      "• Malabon/NWOW excluded (Manila-only scope)"
  ], fill="#ffffff", stroke="#93c5fd", size=11.5, lh=18)}

  {rect_box(54, 314, 426, 152, [
      "2. Solar-First Hardware & Sensing Stack",
      "• 2× 200 W PV (400 Wp series) + MPT-7210A Boost MPPT",
      "• DC Protection: TOMZN 16 A MCB, CNLONQ, ≥60 VDC fuses",
      "• Metering: PZEM-017 + YHDC HSTS016L-100A Split-Core",
      "• Edge IoT: ESP32, ADS1115, MPU6500, KW11, GPS, A7670E",
      "• Non-invasive 4040 rack + IP65 enclosures (≤ ₱50k cap)"
  ], fill="#ffffff", stroke="#93c5fd", size=11.5, lh=18)}

  {rect_box(54, 484, 426, 136, [
      "3. Standalone Empirical Wind & Feasibility Inputs",
      "• Purchased 3-phase micro-VAWT evaluated offline only",
      "• Backup battery & switching feasibility criteria",
      "• Optional 5 V USB port safety/cost assessment",
      "• Licensed EE & post-fitment LTO consultation inputs"
  ], fill="#fff7ed", stroke="#fb923c", text_fill="#7c2d12", size=11.5, lh=18, dashed=True)}

  {rect_box(54, 638, 426, 132, [
      "4. Software, Standards & Evaluation Inputs",
      "• V-Model SDLC & Next.js 16 / Node 24 / PostgreSQL",
      "• Coulomb-counting SOC/TTE & alert threshold model",
      "• ISO/IEC 25010 quality criteria (IT experts + TODA)",
      "• SOP 4.1–4.5 physical acceptance protocols"
  ], fill="#ffffff", stroke="#93c5fd", size=11.5, lh=18)}

  <!-- Arrow INPUT -> PROCESS -->
  {line_orth([(500, 449), (566, 449)], color="#1d4ed8", width=3.2, arrow="arr-blue")}

  <!-- COLUMN 2: PROCESS -->
  <rect x="566" y="108" width="468" height="682" rx="8" fill="#f8fafc" stroke="#047857" stroke-width="2"/>
  <rect x="566" y="108" width="468" height="44" rx="8" fill="#047857"/>
  {txt(800, 136, "PROCESS (V-MODEL SDLC)", size=16, fill="#ffffff", weight="700")}

  {rect_box(586, 170, 428, 128, [
      "1. System Architecture, Safety & EE Review",
      "• Non-invasive roof-load & BEMAC SCiB compatibility check",
      "• Anti-tamper (electronic) vs. mechanical lock boundary",
      "• Quantitative backup-battery & switching non-feasibility",
      "• Licensed EE solar/fusing review & Motorpool waiver"
  ], fill="#ffffff", stroke="#6ee7b7", size=11.5, lh=18)}

  {rect_box(586, 316, 428, 144, [
      "2. Edge Firmware & Cloud Platform Integration",
      "• Local 3-state FSM (DISARMED / ARMED / TRIGGERED)",
      "• Calibrated HSTS016L + PZEM → Coulomb SOC & TTE",
      "• Charging status/time indicator & low-battery alerts",
      "• Clock-synced LTE/Wi-Fi HTTPS telemetry + CSV/JSON",
      "• Role-scoped Manila TODA dashboard & User Manual"
  ], fill="#ffffff", stroke="#6ee7b7", size=11.5, lh=18)}

  {rect_box(586, 478, 428, 144, [
      "3. Two-Stage Verification: Alpha → Beta",
      "• Alpha (Off-Vehicle 48 V Pack): SOP 4.1 IP65 ingress,",
      "  4.2 daylight solar + standalone VAWT, 4.3 confusion",
      "  matrix, 4.4 TTE MAE/RMSE, 4.5 latency & autonomy",
      "• Beta (On-Vehicle Manila BEMAC): dry-fit weigh/height,",
      "  LTO consultation, supervised trials & 2-bar TTE check"
  ], fill="#ecfdf5", stroke="#10b981", text_fill="#064e3b", size=11.5, lh=18)}

  {rect_box(586, 640, 428, 130, [
      "4. Acceptability & Internal Study Self-Check",
      "• ISO/IEC 25010 surveys (IT experts & Manila TODA)",
      "• Separate Alpha bench vs. Beta on-vehicle datasets",
      "• Consistency self-check across Title, SOPs, BOM & App",
      "• 2023+ literature synthesis & PUP manuscript audit"
  ], fill="#ffffff", stroke="#6ee7b7", size=11.5, lh=18)}

  <!-- Arrow PROCESS -> OUTPUT -->
  {line_orth([(1034, 449), (1100, 449)], color="#15803d", width=3.2, arrow="arr-green")}

  <!-- COLUMN 3: OUTPUT -->
  <rect x="1100" y="108" width="466" height="682" rx="8" fill="#f8fafc" stroke="#b45309" stroke-width="2"/>
  <rect x="1100" y="108" width="466" height="44" rx="8" fill="#b45309"/>
  {txt(1333, 136, "OUTPUT", size=16, fill="#ffffff", weight="700")}

  {rect_box(1120, 170, 426, 138, [
      "1. Non-Invasive Solar-First E-Trike Retrofit",
      "• Verified 400 Wp solar harvesting & charging indicator",
      "• Zero roof overhang (~31–35 kg, <9.5% BEMAC payload)",
      "• Weatherproof IP65 enclosures & DC-rated protection",
      "• Documented standalone VAWT empirical findings"
  ], fill="#ffffff", stroke="#fcd34d", size=11.5, lh=18)}

  {rect_box(1120, 326, 426, 146, [
      "2. Edge Anti-Tamper & Predictive IoT Platform",
      "• Deployed HTTPS SOLTRIKE PWA + User Manual (Manila)",
      "• Real-time GPS tracking, tamper siren & alert feed",
      "• Calibrated battery %, TTE & critical low-SOC warnings",
      "• Exportable SOP 4 CSV/JSON research evidence"
  ], fill="#ffffff", stroke="#fcd34d", size=11.5, lh=18)}

  {rect_box(1120, 490, 426, 136, [
      "3. Verified Technical & Acceptability Findings",
      "• SOP 4.1–4.5 Alpha & Beta quantitative performance",
      "• Empirical comparison of SOLTRIKE TTE vs. 2-bar dash",
      "• Separate IT-expert & Manila TODA ISO/IEC 25010 scores",
      "• Backup-battery & switching feasibility proof (≤₱50k)"
  ], fill="#fffbeb", stroke="#f59e0b", text_fill="#78350f", size=11.5, lh=18)}

  {rect_box(1120, 644, 426, 126, [
      "4. Governance & Regulatory Documentation",
      "• Signed Manila Motorpool permission & damage waiver",
      "• Licensed EE consultation remarks & traceable BOM",
      "• Official post-fitment LTO consultation result",
      "• Complete PUP-compliant BS CpE thesis manuscript"
  ], fill="#ffffff", stroke="#fcd34d", size=11.5, lh=18)}

  <!-- FEEDBACK LOOP AT BOTTOM (Orthogonal, Zero Crossing!) -->
  {line_orth([(1333, 790), (1333, 868), (267, 868), (267, 790)], color="#334155", width=2.4, arrow="arr-dark", dashed=True)}
  <rect x="520" y="850" width="560" height="34" rx="17" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>
  {txt(800, 872, "CONTINUOUS FEEDBACK: Alpha/Beta Metrics, EE Review, LTO & Panel Revisions", size=12, fill="#0f172a", weight="700")}
</svg>'''


def build_process_flowchart() -> str:
    W, H = 1600, 980
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  {DEFS}
  <rect width="{W}" height="{H}" fill="#ffffff"/>

  <!-- Header -->
  <rect x="0" y="0" width="{W}" height="82" fill="#0f172a"/>
  {txt(36, 37, "SOLTRIKE — REVISED SYSTEM PROCESS & EDGE ANTI-TAMPER FLOWCHART", size=21, fill="#ffffff", weight="700", anchor="start")}
  {txt(36, 63, "Strict Orthogonal Routing · Starts at 00: DISARMED (Reset-Safe OFF) · Parallel Solar/SOC/Alert Pipeline + Local 3-State Security FSM", size=12.8, fill="#cbd5e1", anchor="start")}

  <!-- LANE 1 (LEFT): EDGE SECURITY & ANTI-TAMPER FSM -->
  <rect x="34" y="104" width="750" height="842" rx="8" fill="#fef2f2" fill-opacity="0.35" stroke="#fca5a5" stroke-width="1.8"/>
  {txt(409, 134, "A. LOCAL EDGE SECURITY & ANTI-TAMPER FSM (ESP32 — NON-BLOCKING)", size=13.5, fill="#991b1b", weight="700")}

  <!-- Start Pill: 00: DISARMED -->
  <rect x="269" y="156" width="280" height="54" rx="27" fill="#0f172a"/>
  {mtxt(409, 183, ["START · 00: DISARMED", "Siren GPIO Preloaded LOW (0 V)"], size=11.8, fill="#ffffff", weight="700", lh=16)}

  {line_orth([(409, 210), (409, 250)], color="#334155", width=2.2)}

  <!-- Decision 1: ARM Command & Guards -->
  {diamond(409, 306, 148, 56, ["ARM Command &", "≥10 s + Lid Secure?"])}

  <!-- NO branch left loop back to DISARMED -->
  {line_orth([(261, 306), (120, 306), (120, 183), (269, 183)], color="#475569", width=2.0)}
  <rect x="150" y="290" width="44" height="22" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2"/>
  {txt(172, 305, "NO", size=10.5, fill="#475569", weight="700")}
  <rect x="132" y="226" width="84" height="34" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.1"/>
  {mtxt(174, 243, ["Reject ARM", "Stay 00"], size=10, fill="#475569", weight="700", lh=13)}

  <!-- YES branch down to 01: ARMED -->
  {line_orth([(409, 362), (409, 412)], color="#15803d", width=2.4, arrow="arr-green")}
  <rect x="420" y="374" width="46" height="22" rx="4" fill="#dcfce7" stroke="#16a34a" stroke-width="1.2"/>
  {txt(443, 389, "YES", size=10.5, fill="#15803d", weight="700")}

  {rect_box(249, 412, 320, 66, [
      "01: ARMED (Monitoring Active)",
      "Poll KW11 Lid Switch + MPU6500 IMU",
      "Check DISARM command (USB / Opt-In LTE)"
  ], fill="#dbeafe", stroke="#1d4ed8", text_fill="#1e3a8a", size=11.5, lh=16.5)}

  {line_orth([(409, 478), (409, 520)], color="#334155", width=2.2)}

  <!-- Decision 2: Lid Open or 200ms Motion? -->
  {diamond(409, 578, 162, 58, ["Lid Open OR", "IMU > Thresh ≥200 ms?"])}

  <!-- NO branch left back to 01: ARMED (or DISARM check) -->
  {line_orth([(247, 578), (156, 578), (156, 445), (249, 445)], color="#1d4ed8", width=2.0, arrow="arr-blue")}
  <rect x="172" y="562" width="44" height="22" rx="4" fill="#ffffff" stroke="#93c5fd" stroke-width="1.2"/>
  {txt(194, 577, "NO", size=10.5, fill="#1d4ed8", weight="700")}
  {mtxt(102, 512, ["Continue", "Polling"], size=10, fill="#1d4ed8", weight="700", lh=13)}

  <!-- YES branch down to 02: TRIGGERED -->
  {line_orth([(409, 636), (409, 686)], color="#b91c1c", width=2.6, arrow="arr-red")}
  <rect x="420" y="648" width="46" height="22" rx="4" fill="#fee2e2" stroke="#dc2626" stroke-width="1.2"/>
  {txt(443, 663, "YES", size=10.5, fill="#b91c1c", weight="700")}

  {rect_box(229, 686, 360, 82, [
      "02: TRIGGERED (Latched Tamper State)",
      "• Activate 12 V Siren via F5305S (5 s Cutoff Timer)",
      "• Enqueue Event ID + GPS + Reason into NVS Spool",
      "• Stamp Send Time & Push Priority LTE Alert"
  ], fill="#fee2e2", stroke="#b91c1c", text_fill="#7f1d1d", size=11.4, lh=16.5)}

  {line_orth([(409, 768), (409, 814)], color="#b91c1c", width=2.2, arrow="arr-red")}

  <!-- Decision 3: DISARM Received? -->
  {diamond(409, 864, 146, 50, ["Explicit DISARM", "Received?"])}

  <!-- NO stays latched (siren auto-cuts off after 5 s) -->
  {line_orth([(555, 864), (710, 864), (710, 727), (589, 727)], color="#b91c1c", width=2.0, arrow="arr-red")}
  <rect x="598" y="848" width="44" height="22" rx="4" fill="#ffffff" stroke="#fca5a5" stroke-width="1.2"/>
  {txt(620, 863, "NO", size=10.5, fill="#b91c1c", weight="700")}
  {mtxt(650, 796, ["Siren off at 5 s", "Latch Retained"], size=10, fill="#991b1b", weight="700", lh=13)}

  <!-- YES returns cleanly to 00: DISARMED along far-left outer track (ZERO crossings!) -->
  {line_orth([(263, 864), (66, 864), (66, 183), (269, 183)], color="#15803d", width=2.2, arrow="arr-green")}
  <rect x="132" y="848" width="46" height="22" rx="4" fill="#dcfce7" stroke="#16a34a" stroke-width="1.2"/>
  {txt(155, 863, "YES", size=10.5, fill="#15803d", weight="700")}
  <rect x="78" y="692" width="84" height="34" rx="6" fill="#ffffff" stroke="#86efac" stroke-width="1.1"/>
  {mtxt(120, 709, ["Clear Latch", "Siren 0 V"], size=10, fill="#15803d", weight="700", lh=13)}

  <!-- LANE 2 (RIGHT): SOLAR ENERGY, COULOMB SOC/TTE, CHARGING STATUS & CLOUD IOT -->
  <rect x="816" y="104" width="750" height="842" rx="8" fill="#eff6ff" fill-opacity="0.38" stroke="#93c5fd" stroke-width="1.8"/>
  {txt(1191, 134, "B. SOLAR HARVESTING, CHARGING STATUS, SOC/TTE & IOT PIPELINE", size=13.5, fill="#1e3a8a", weight="700")}

  {rect_box(876, 156, 630, 74, [
      "1. Solar Harvesting & Dual-Sensor Acquisition (2 s Cadence)",
      "• 2×200 W PV → TOMZN MCB → MPT-7210A → CNLONQ → Battery Bus",
      "• Read PZEM-017 (RS485), YHDC HSTS016L-100A (ADS1115 A1), NEO-6M GPS"
  ], fill="#ffffff", stroke="#1d4ed8", text_fill="#0f172a", size=11.4, lh=17)}

  {line_orth([(1191, 230), (1191, 272)], color="#1d4ed8", width=2.2, arrow="arr-blue")}

  <!-- Decision 4: Calibrated & Valid? -->
  {diamond(1191, 326, 154, 54, ["Sensors Valid &", "Calibrated Flag OK?"])}

  <!-- NO branch right: Publish NULL -->
  {line_orth([(1345, 326), (1446, 326), (1446, 446)], color="#b45309", width=2.0)}
  <rect x="1364" y="310" width="44" height="22" rx="4" fill="#ffffff" stroke="#f59e0b" stroke-width="1.2"/>
  {txt(1386, 325, "NO", size=10.5, fill="#b45309", weight="700")}
  {rect_box(1344, 446, 202, 74, [
      "Withhold Channels",
      "Publish NULL (Never",
      "Guess % from Volts!)"
  ], fill="#fffbeb", stroke="#b45309", text_fill="#78350f", size=11, lh=16)}

  <!-- YES branch down: Authenticated LTE/Wi-Fi Upload -->
  {line_orth([(1191, 380), (1191, 446)], color="#15803d", width=2.2, arrow="arr-green")}
  <rect x="1202" y="398" width="46" height="22" rx="4" fill="#dcfce7" stroke="#16a34a" stroke-width="1.2"/>
  {txt(1225, 413, "YES", size=10.5, fill="#15803d", weight="700")}

  {rect_box(856, 446, 456, 74, [
      "2. Clock-Synced HTTPS Upload (SIMCom A7670E PPP / Wi-Fi)",
      "• Stamp send_started_at (UTC ms) & clock_synced flag",
      "• Offline outages retain event spool until link recovers"
  ], fill="#ecfdf5", stroke="#047857", text_fill="#064e3b", size=11.4, lh=17)}

  <!-- Both branches converge into Cloud Processing -->
  {line_orth([(1446, 520), (1446, 562), (1191, 562), (1191, 586)], color="#334155", width=2.0)}
  {line_orth([(1084, 520), (1084, 562), (1191, 562)], color="#047857", width=2.2, arrow="")}

  <!-- Priority Alert cross-bridge from Lane A TRIGGERED cleanly into Lane B Upload! -->
  {line_orth([(589, 710), (798, 710), (798, 483), (856, 483)], color="#b91c1c", width=2.2, arrow="arr-red", dashed=True)}
  <rect x="738" y="576" width="120" height="26" rx="13" fill="#fee2e2" stroke="#dc2626" stroke-width="1.3"/>
  {txt(798, 593, "TAMPER EVENT", size=10, fill="#991b1b", weight="700")}

  {rect_box(876, 586, 630, 84, [
      "3. Cloud Backend Analytics (Railway Node 24 + Supabase Postgres)",
      "• Coulomb-Counted SOC (%) & Time-to-Empty (TTE to Reserve)",
      "• Charging Status Indicator (Charging / Discharging / Idle + Minutes)",
      "• Automatic SOP 4.5 Observed Wireless Latency & Research CSV/JSON"
  ], fill="#ffffff", stroke="#047857", text_fill="#0f172a", size=11.4, lh=17)}

  {line_orth([(1191, 670), (1191, 714)], color="#047857", width=2.2, arrow="arr-green")}

  <!-- Decision 5: Critical / Warning SOC or Tamper? -->
  {diamond(1191, 768, 168, 54, ["SOC ≤ 25% / 15% OR", "Tamper Event Active?"])}

  <!-- YES -> Critical Alert Notification -->
  {line_orth([(1023, 768), (944, 768), (944, 844)], color="#b91c1c", width=2.2, arrow="arr-red")}
  <rect x="962" y="752" width="46" height="22" rx="4" fill="#fee2e2" stroke="#dc2626" stroke-width="1.2"/>
  {txt(985, 767, "YES", size=10.5, fill="#b91c1c", weight="700")}

  {rect_box(836, 844, 330, 78, [
      "Push Scoped Driver & TODA Alert",
      "• Critical / Low-Battery Warning Banner",
      "• Tamper Alert + Live GPS Map Pin"
  ], fill="#fee2e2", stroke="#b91c1c", text_fill="#7f1d1d", size=11.3, lh=16.5)}

  <!-- NO -> Normal Dashboard Update -->
  {line_orth([(1359, 768), (1440, 768), (1440, 844)], color="#15803d", width=2.2, arrow="arr-green")}
  <rect x="1376" y="752" width="44" height="22" rx="4" fill="#dcfce7" stroke="#16a34a" stroke-width="1.2"/>
  {txt(1398, 767, "NO", size=10.5, fill="#15803d", weight="700")}

  {rect_box(1210, 844, 336, 78, [
      "Update Live SOLTRIKE PWA Dashboard",
      "• Manila Fleet Map, Charging Status & Wh",
      "• Store Verified SOP 4.1–4.5 Evidence"
  ], fill="#ecfdf5", stroke="#047857", text_fill="#064e3b", size=11.3, lh=16.5)}
</svg>'''


def main() -> None:
    cf = OUT_DIR / "SOLAIR_REVISED_CONCEPTUAL_FRAMEWORK.svg"
    pf = OUT_DIR / "SOLAIR_REVISED_PROCESS_FLOWCHART.svg"
    cf.write_text(build_conceptual_framework(), encoding="utf-8")
    pf.write_text(build_process_flowchart(), encoding="utf-8")
    print(f"Wrote {cf}")
    print(f"Wrote {pf}")


if __name__ == "__main__":
    main()
