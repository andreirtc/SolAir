#!/usr/bin/env python3
"""
Builds a native, 100% editable 16:9 Microsoft PowerPoint (.pptx) defense deck
for SOLTRIKE (13 slides):
  - SolAir/SOLTRIKE logo on EVERY slide + Royal Blue (#0A4DA2) & Solar Gold (#F29100)
  - Slide 1: Cover
  - Slide 2: Beneficiaries & 3 Verified Problems Solved
  - Slide 3: System Architecture (Compact B&W Electrical Diagram)
  - Slide 4: Predictive Battery Analytics — TTE Formula Emphasized + Worked Example
  - Slides 5-7: Live App Showcases 1-3 (Overview, Solar Energy, Real Manila Map)
  - Slide 8: Edge Anti-Tamper Logic & Pipeline (Simplified B&W Flowchart + Dual-Sensor Trigger)
  - Slides 9-10: Live App Showcases 4-5 (Security, CPE Lab)
  - Slide 11: Quantitative Evaluation Targets (Visual 2x2 Confusion Matrix + TTE Error Bars)
  - Slide 12: ML Task Alignment & 5-Step CSV-to-ML Upgrade Path (clean, no SVM clutter)
  - Slide 13: Clean, Scannable Verified Progress & Next Milestones + Closing Q&A
"""
from pathlib import Path
from xml.sax.saxutils import escape
import zipfile
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
OUT_PPTX = ROOT / "public" / "downloads" / "SOLTRIKE_Predictive_Analytics_Defense.pptx"
OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)

LOGO = ROOT / "public" / "solair-logo-transparent.png"
SHOT_HOME = ROOT / "public" / "presentation-assets" / "01_live_home_dashboard.png"
SHOT_ENERGY = ROOT / "public" / "presentation-assets" / "02_live_energy_analytics.png"
SHOT_MAP = ROOT / "public" / "presentation-assets" / "03_live_location_map.png"
SHOT_ALERTS = ROOT / "public" / "presentation-assets" / "04_live_alerts_security.png"
SHOT_LAB = ROOT / "public" / "presentation-assets" / "05_live_cpe_lab_sop4.png"
DIAG_ELEC = ROOT / "docs" / "thesis-operations" / "diagrams" / "BEMAC_68VM_ELECTRICAL_SYSTEM_ARCHITECTURE.png"
DIAG_PROC = ROOT / "docs" / "thesis-operations" / "diagrams" / "SOLAIR_REVISED_PROCESS_FLOWCHART.png"

INCH = 914400
SLIDE_W = 12192000  # Exact 16:9 (13.3333")
SLIDE_H = 6858000   # 7.5"

BLUE = "0A4DA2"
BLUE_DARK = "073673"
BLUE_SOFT = "EEF4FC"
BLUE_LINE = "BDD4F4"
GOLD = "F29100"
GOLD_DARK = "9A5B00"
GOLD_SOFT = "FFF7EB"
GOLD_LINE = "F8D296"
INK = "132238"
BODY = "334155"
MUTED = "64748B"
BG_CARD = "F8FAFC"
BORDER = "D8E1EB"
WHITE = "FFFFFF"
GREEN = "15803D"
GREEN_SOFT = "F0FDF4"
GREEN_LINE = "B6F0C8"
RED = "B91C1C"
RED_SOFT = "FEF2F2"
RED_LINE = "FECACA"


def emu(inches: float) -> int:
    return int(round(inches * INCH))


class SlideBuilder:
    def __init__(self, slide_num: int, total: int, media_registry: dict):
        self.slide_num = slide_num
        self.total = total
        self.media_registry = media_registry
        self.rels: list[tuple[str, str, str]] = []
        self.shapes: list[str] = []
        self.next_id = 10
        self.note_text = ""

    def _id(self) -> int:
        self.next_id += 1
        return self.next_id

    def _add_image_rel(self, img_path: Path) -> str:
        key = str(img_path.resolve())
        if key not in self.media_registry:
            ext = img_path.suffix.lower() or ".png"
            self.media_registry[key] = f"image{len(self.media_registry) + 1}{ext}"
        media_name = self.media_registry[key]
        target = f"../media/{media_name}"
        for rid, _, t in self.rels:
            if t == target:
                return rid
        rid = f"rId{len(self.rels) + 2}"
        self.rels.append((rid, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image", target))
        return rid

    def rect(self, x: float, y: float, w: float, h: float, fill: str = WHITE,
             line: str | None = None, line_pt: float = 1.0, radius: float = 0.0):
        sid = self._id()
        prst = "roundRect" if radius > 0 else "rect"
        av = f'<a:avLst><a:gd name="adj" fmla="val {int(radius * 100000)}"/></a:avLst>' if radius > 0 else "<a:avLst/>"
        fill_xml = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else "<a:noFill/>"
        line_xml = (
            f'<a:ln w="{int(line_pt * 12700)}"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>'
            if line else '<a:ln><a:noFill/></a:ln>'
        )
        self.shapes.append(f"""
        <p:sp>
          <p:nvSpPr><p:cNvPr id="{sid}" name="Rect {sid}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
          <p:spPr>
            <a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>
            <a:prstGeom prst="{prst}">{av}</a:prstGeom>
            {fill_xml}{line_xml}
          </p:spPr>
          <p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody>
        </p:sp>""")

    def text_box(self, x: float, y: float, w: float, h: float, paragraphs: list[dict],
                 fill: str | None = None, line: str | None = None, line_pt: float = 1.0,
                 radius: float = 0.0, pad_x: float = 0.12, pad_y: float = 0.10, valign: str = "t"):
        sid = self._id()
        prst = "roundRect" if radius > 0 else "rect"
        av = f'<a:avLst><a:gd name="adj" fmla="val {int(radius * 100000)}"/></a:avLst>' if radius > 0 else "<a:avLst/>"
        fill_xml = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else "<a:noFill/>"
        line_xml = (
            f'<a:ln w="{int(line_pt * 12700)}"><a:solidFill><a:srgbClr val="{line}"/></a:solidFill></a:ln>'
            if line else '<a:ln><a:noFill/></a:ln>'
        )
        p_xmls = []
        for p in paragraphs:
            algn = p.get("align", "l")
            spc = int(p.get("space_after", 5) * 100)
            ppr = f'<a:pPr algn="{algn}"><a:spcAft><a:spcPts val="{spc}"/></a:spcAft><a:lnSpc><a:spcPct val="118000"/></a:lnSpc></a:pPr>'
            runs = p.get("runs") or [{
                "text": p.get("text", ""),
                "size": p.get("size", 15),
                "bold": p.get("bold", False),
                "color": p.get("color", INK),
                "italic": p.get("italic", False),
            }]
            r_xmls = []
            for r in runs:
                sz = int(r.get("size", 15) * 100)
                b_attr = ' b="1"' if r.get("bold") else ""
                i_attr = ' i="1"' if r.get("italic") else ""
                clr = r.get("color", INK)
                r_xmls.append(
                    f'<a:r><a:rPr lang="en-US" sz="{sz}"{b_attr}{i_attr} dirty="0">'
                    f'<a:solidFill><a:srgbClr val="{clr}"/></a:solidFill>'
                    f'<a:latin typeface="Calibri"/><a:cs typeface="Calibri"/>'
                    f'</a:rPr><a:t>{escape(str(r.get("text", "")))}</a:t></a:r>'
                )
            p_xmls.append(f"<a:p>{ppr}{''.join(r_xmls)}</a:p>")

        self.shapes.append(f"""
        <p:sp>
          <p:nvSpPr><p:cNvPr id="{sid}" name="TextBox {sid}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
          <p:spPr>
            <a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>
            <a:prstGeom prst="{prst}">{av}</a:prstGeom>
            {fill_xml}{line_xml}
          </p:spPr>
          <p:txBody>
            <a:bodyPr wrap="square" lIns="{emu(pad_x)}" rIns="{emu(pad_x)}" tIns="{emu(pad_y)}" bIns="{emu(pad_y)}" anchor="{valign}"/>
            <a:lstStyle/>
            {''.join(p_xmls)}
          </p:txBody>
        </p:sp>""")

    def image_fit(self, img_path: Path, box_x: float, box_y: float, box_w: float, box_h: float, border: str | None = BORDER):
        with Image.open(img_path) as im:
            iw, ih = im.size
        scale = min(box_w / iw, box_h / ih)
        dw, dh = iw * scale, ih * scale
        dx = box_x + (box_w - dw) / 2
        dy = box_y + (box_h - dh) / 2
        if border:
            self.rect(dx - 0.04, dy - 0.04, dw + 0.08, dh + 0.08, fill=WHITE, line=border, line_pt=1.0, radius=0.02)
        rid = self._add_image_rel(img_path)
        sid = self._id()
        self.shapes.append(f"""
        <p:pic>
          <p:nvPicPr>
            <p:cNvPr id="{sid}" name="Picture {sid}"/>
            <p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr>
            <p:nvPr/>
          </p:nvPicPr>
          <p:blipFill>
            <a:blip r:embed="{rid}"/>
            <a:stretch><a:fillRect/></a:stretch>
          </p:blipFill>
          <p:spPr>
            <a:xfrm><a:off x="{emu(dx)}" y="{emu(dy)}"/><a:ext cx="{emu(dw)}" cy="{emu(dh)}"/></a:xfrm>
            <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
          </p:spPr>
        </p:pic>""")

    def chrome(self, title: str, section_label: str):
        self.rect(0, 0, 10.0, 0.10, fill=BLUE)
        self.rect(10.0, 0, 3.333, 0.10, fill=GOLD)
        self.rect(0.50, 1.12, 12.33, 0.018, fill=BORDER)
        self.text_box(0.50, 0.20, 9.8, 0.30, [
            {"text": section_label.upper(), "size": 11.5, "bold": True, "color": GOLD}
        ], pad_x=0, pad_y=0)
        self.text_box(0.50, 0.48, 10.2, 0.56, [
            {"text": title, "size": 26, "bold": True, "color": INK}
        ], pad_x=0, pad_y=0)
        self.image_fit(LOGO, 11.40, 0.20, 1.45, 0.84, border=None)
        self.rect(0.50, 7.00, 12.33, 0.015, fill=BORDER)
        self.text_box(0.50, 7.06, 10.0, 0.32, [
            {"text": "SOLTRIKE · Predictive Battery Analytics, Energy Monitoring & Edge Anti-Tamper IoT · Manila BEMAC 68VM", "size": 10.5, "color": MUTED}
        ], pad_x=0, pad_y=0)
        self.text_box(11.40, 7.06, 1.43, 0.32, [
            {"text": f"{self.slide_num:02d} / {self.total:02d}", "size": 11, "bold": True, "color": BLUE, "align": "r"}
        ], pad_x=0, pad_y=0)

    def to_xml(self) -> str:
        return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
       xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
       xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:bg><p:bgPr><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
      {''.join(self.shapes)}
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>"""


def make_slides() -> tuple[list[SlideBuilder], dict]:
    media = {}
    slides: list[SlideBuilder] = []
    TOTAL = 13

    def new_slide(note: str) -> SlideBuilder:
        s = SlideBuilder(len(slides) + 1, TOTAL, media)
        s.note_text = note
        slides.append(s)
        return s

    # =========================================================================
    # SLIDE 1: BRANDED COVER
    # =========================================================================
    s = new_slide(
        "Good day, honorable panelists and professor. We are presenting SOLTRIKE—our solar-assisted IoT platform for Manila BEMAC 68VM commuter e-trikes. "
        "Today we walk through our live platform and focus on its analytical core: Predictive Battery Analytics (Time-to-Empty forecasting), Solar Energy Monitoring, Edge Anti-Tamper Classification, and our CSV-to-ML upgrade path."
    )
    s.rect(0, 0, 0.42, 7.5, fill=BLUE)
    s.rect(0.42, 0, 0.12, 7.5, fill=GOLD)
    s.rect(0.54, 0, 12.793, 0.10, fill=BLUE)
    s.image_fit(LOGO, 0.95, 0.60, 2.95, 1.60, border=None)
    s.text_box(8.3, 0.90, 4.4, 0.45, [
        {"text": "PUP BS COMPUTER ENGINEERING · MANILA", "size": 12.5, "bold": True, "color": BLUE, "align": "r"}
    ], pad_x=0, pad_y=0)
    s.text_box(0.95, 2.30, 11.75, 1.80, [
        {"text": "SOLTRIKE", "size": 52, "bold": True, "color": INK, "space_after": 6},
        {"text": "Solar Energy Harvesting with Predictive Battery Analytics and Edge-Computed Anti-Tamper IoT Monitoring for Manila Commuter E-Trikes", "size": 22, "bold": True, "color": BLUE}
    ], pad_x=0, pad_y=0)
    s.text_box(0.95, 4.25, 11.6, 0.55, [
        {"text": "Live Platform Walkthrough: Predictive Time-to-Empty Forecasting, Energy Telemetry & Edge Signal Classification", "size": 16, "color": BODY}
    ], pad_x=0, pad_y=0)
    pillars = [
        (0.95, "Predictive Battery Analytics", "Coulomb SOC · Time-to-Empty · Alerts", BLUE_SOFT, BLUE_LINE, BLUE),
        (4.92, "Real-Time Energy Monitoring", "400 Wp Solar · PZEM-017 · Clamp Sensor", GOLD_SOFT, GOLD_LINE, GOLD_DARK),
        (8.89, "Edge Anti-Tamper Classifier", "ESP32 · Dual Trigger · Confusion Matrix", BG_CARD, BORDER, INK),
    ]
    for px, pt, ps, pf, pl, pc in pillars:
        s.text_box(px, 5.05, 3.75, 1.12, [
            {"text": pt, "size": 15.5, "bold": True, "color": pc, "space_after": 5},
            {"text": ps, "size": 13, "color": BODY}
        ], fill=pf, line=pl, line_pt=1.5, radius=0.06, pad_x=0.18, pad_y=0.16, valign="ctr")
    s.rect(0.95, 6.42, 11.7, 0.018, fill=BORDER)
    s.text_box(0.95, 6.56, 8.6, 0.45, [
        {"text": "Castillo, Ralph Andrei T.  ·  Esquillo, John Carlo F.  ·  Jacobe, Diana Mae G.  ·  Villalino, Diane Jasmine S.", "size": 13, "bold": True, "color": INK}
    ], pad_x=0, pad_y=0)
    s.text_box(9.6, 6.56, 3.05, 0.45, [
        {"text": "Manila BEMAC 68VM Study", "size": 13, "bold": True, "color": GOLD, "align": "r"}
    ], pad_x=0, pad_y=0)

    # =========================================================================
    # SLIDE 2: BENEFICIARIES & 3 HIGHLIGHTED VERIFIED GAPS
    # =========================================================================
    s = new_slide(
        "Here is who directly benefits from SOLTRIKE in Manila: 16 interviewed BEMAC 68VM drivers, Manila Central TODA operators, and the Manila City Motorpool and daily riders. "
        "Below are the three verified operational gaps we solve—starting with the misleading stock 2-bar gauge that cuts off mid-route."
    )
    s.chrome("Who Benefits & What Problems SOLTRIKE Solves", "Beneficiaries & Operational Gaps")

    bens = [
        (0.50, "Manila E-Trike Drivers", "16 BEMAC 68VM Drivers",
         "See exact minutes left instead of guessing on 2 bars.", BLUE_SOFT, BLUE_LINE, BLUE),
        (4.68, "Manila Central TODA", "Fleet Operators & Dispatchers",
         "Track live energy, GPS routes & tamper alerts in one app.", GOLD_SOFT, GOLD_LINE, GOLD_DARK),
        (8.86, "Motorpool & Commuters", "Public Fleet & Daily Riders",
         "Zero-drill mounting & fewer sudden mid-route stops.", GREEN_SOFT, GREEN_LINE, GREEN),
    ]
    for bx, btitle, bsub, bbody, bfill, bline, bcol in bens:
        s.text_box(bx, 1.32, 3.96, 2.08, [
            {"text": btitle, "size": 19, "bold": True, "color": bcol, "space_after": 3},
            {"text": bsub, "size": 12.5, "bold": True, "color": MUTED, "space_after": 10},
            {"text": bbody, "size": 15.5, "bold": True, "color": INK}
        ], fill=bfill, line=bline, line_pt=1.6, radius=0.06, pad_x=0.22, pad_y=0.18, valign="ctr")

    s.text_box(0.50, 3.62, 12.32, 0.42, [
        {"text": "3 VERIFIED FIELD PROBLEMS → SOLTRIKE ANALYTICS FIX", "size": 13.5, "bold": True, "color": WHITE}
    ], fill=BLUE, radius=0.06, pad_x=0.20, pad_y=0.08, valign="ctr")

    gaps = [
        (0.50, "01", "Misleading 2-Bar Gauge",
         "Stock bars stay at 2 right before battery cutoff, stranding drivers mid-route.",
         "Fix: Live Charge % & Time-to-Empty", BLUE),
        (4.68, "02", "Blind Solar & Charging",
         "Drivers cannot see harvested solar watts, charging time, or real battery drain.",
         "Fix: Live Solar & Battery Charts", GOLD_DARK),
        (8.86, "03", "Terminal Battery Theft",
         "Parked e-trikes in public terminals face overnight battery tampering risks.",
         "Fix: Local Siren & Instant GPS Alert", GREEN),
    ]
    for gx, gnum, gt, gb, gfix, gcol in gaps:
        s.rect(gx, 4.20, 3.96, 2.55, fill=BG_CARD, line=BORDER, line_pt=1.5, radius=0.05)
        s.rect(gx, 4.20, 0.12, 2.55, fill=gcol)
        s.text_box(gx + 0.22, 4.30, 3.60, 2.36, [
            {"runs": [
                {"text": f"{gnum}  ", "size": 20, "bold": True, "color": gcol},
                {"text": gt, "size": 16.5, "bold": True, "color": INK},
            ], "space_after": 10},
            {"text": gb, "size": 14, "color": BODY, "align": "just", "space_after": 12},
            {"text": gfix, "size": 14.5, "bold": True, "color": gcol}
        ], pad_x=0.06, pad_y=0.04, valign="ctr")

    # =========================================================================
    # SLIDE 3: SYSTEM ARCHITECTURE (SINGLE B&W DIAGRAM + BIG POINTS)
    # =========================================================================
    s = new_slide(
        "Here is our end-to-end SOLTRIKE architecture. Solar power is measured by the PZEM-017 meter, while battery current is clamped non-invasively by the YHDC HSTS016L-100A Hall sensor into a 16-bit ADS1115 ADC. "
        "The ESP32 handles offline anti-tamper detection and sends telemetry over 4G LTE to our cloud analytics platform."
    )
    s.chrome("System Architecture: Solar, Sensors & Cloud Analytics", "Architecture Overview")
    s.image_fit(DIAG_ELEC, 0.50, 1.28, 8.35, 5.52, border=BORDER)
    s.text_box(9.08, 1.28, 3.74, 1.72, [
        {"text": "1. Dual Power Sensing", "size": 16.5, "bold": True, "color": GOLD_DARK, "space_after": 6},
        {"text": "PZEM-017 measures solar; HSTS016L clamp reads battery current without cutting wires.", "size": 14, "color": BODY}
    ], fill=GOLD_SOFT, line=GOLD_LINE, line_pt=1.5, radius=0.05, pad_x=0.18, pad_y=0.14, valign="ctr")
    s.text_box(9.08, 3.18, 3.74, 1.72, [
        {"text": "2. Edge Brain (ESP32)", "size": 16.5, "bold": True, "color": BLUE, "space_after": 6},
        {"text": "Runs offline anti-tamper, blocks bad readings & saves data if LTE drops.", "size": 14, "color": BODY}
    ], fill=BLUE_SOFT, line=BLUE_LINE, line_pt=1.5, radius=0.05, pad_x=0.18, pad_y=0.14, valign="ctr")
    s.text_box(9.08, 5.08, 3.74, 1.72, [
        {"text": "3. Predictive Cloud App", "size": 16.5, "bold": True, "color": INK, "space_after": 6},
        {"text": "Computes live Charge %, Time-to-Empty, low alerts & clean CSV logs.", "size": 14, "color": BODY}
    ], fill=BG_CARD, line=BORDER, line_pt=1.5, radius=0.05, pad_x=0.18, pad_y=0.14, valign="ctr")

    # =========================================================================
    # SLIDE 4: HOW SOLTRIKE PREDICTS REMAINING BATTERY TIME (4 STEPS + TTE FORMULA!)
    # =========================================================================
    s = new_slide(
        "Here is how SOLTRIKE predicts remaining battery time in 4 clear steps—bringing our clamp sensor, Coulomb counting, and the Time-to-Empty formula together. "
        "Step 1: measure solar charging (+) and driving drain (−) every 2 seconds. "
        "Step 2: count real charge left like a water meter instead of guessing from voltage bars. "
        "Step 3: apply the Time-to-Empty formula highlighted right below—remaining Amp-hours divided by net discharge current (load minus solar). For example, 60% of 60 Ah is 36 Ah; at 20 A load minus 5 A solar (15 A net), that predicts 2.4 hours or 144 minutes left. "
        "Step 4: warn drivers early at 25% and 15% and grade accuracy using MAE, RMSE, and MAPE."
    )
    s.chrome("How SOLTRIKE Predicts Remaining Battery Time", "Predictive Analytics Core")

    # Top: All 4 BIGGER, BOLDER color-coded steps coming together into TTE
    steps = [
        (0.50, "STEP 1", "Measure Power\nIn & Out",
         "Clamp sensor reads solar (+) and driving drain (−) every 2 seconds.", BLUE_SOFT, BLUE_LINE, BLUE),
        (3.66, "STEP 2", "Count Real\nCharge Left",
         "Adds power in, subtracts power out (Q₀ + ∫ I dt)—not voltage bars.", BG_CARD, BORDER, INK),
        (6.82, "STEP 3 · TTE", "Predict\nMinutes Left",
         "Applies the TTE formula below: usable Ah ÷ active net drain.", GOLD_SOFT, GOLD_LINE, GOLD_DARK),
        (9.98, "STEP 4", "Warn Early\n& Grade Error",
         "Alerts at 25% & 15% SOC; grades TTE via MAE, RMSE & MAPE.", GREEN_SOFT, GREEN_LINE, GREEN),
    ]
    for sx, stag, stitle, sbody, sfill, sline, scol in steps:
        s.text_box(sx, 1.28, 2.86, 2.58, [
            {"text": stag, "size": 13, "bold": True, "color": scol, "space_after": 6},
            {"text": stitle, "size": 19, "bold": True, "color": INK, "space_after": 10},
            {"text": sbody, "size": 14.5, "color": BODY}
        ], fill=sfill, line=sline, line_pt=1.8, radius=0.06, pad_x=0.18, pad_y=0.16, valign="ctr")

    # Center Hero Box: EMPHASIZED TTE FORMULA!
    s.text_box(0.50, 4.02, 12.32, 1.18, [
        {"text": "TIME-TO-EMPTY (TTE) FORECAST FORMULA", "size": 12, "bold": True, "color": GOLD, "align": "ctr", "space_after": 4},
        {"text": "TTE (hours)  =  (SOC × Capacity Ah)  ÷  (Average Load A  −  Solar Harvest A)", "size": 19, "bold": True, "color": WHITE, "align": "ctr", "space_after": 4},
        {"text": "Multiply by 60 for minutes left   ·   Switches to 'Charging Status' whenever net discharge ≤ 0", "size": 12.5, "color": "CBD5E1", "align": "ctr"}
    ], fill=INK, radius=0.06, pad_x=0.20, pad_y=0.10, valign="ctr")

    # Worked Example Strip (Gold Highlight)
    s.text_box(0.50, 5.34, 12.32, 0.72, [
        {"runs": [
            {"text": "Worked TTE Example:  ", "size": 14.5, "bold": True, "color": GOLD_DARK},
            {"text": "(60% × 60 Ah) = ", "size": 14.5, "color": BODY},
            {"text": "36 Ah", "size": 14.5, "bold": True, "color": INK},
            {"text": "  ÷  (20 A load − 5 A solar = ", "size": 14.5, "color": BODY},
            {"text": "15 A net", "size": 14.5, "bold": True, "color": INK},
            {"text": ")  =  ", "size": 14.5, "color": BODY},
            {"text": "2.4 hours (144 min) left", "size": 15.5, "bold": True, "color": BLUE},
        ], "align": "ctr"}
    ], fill=GOLD_SOFT, line=GOLD_LINE, line_pt=1.5, radius=0.06, pad_x=0.18, pad_y=0.06, valign="ctr")

    # Bottom Safety Rules Strip
    s.text_box(0.50, 6.20, 12.32, 0.62, [
        {"text": "Built-In Safety Rules:  ✓ Never guesses from voltage alone   ✓ Pauses TTE on sensor gaps   ✓ Freezes forecast before SOP 4.4 tests", "size": 13.5, "bold": True, "color": WHITE, "align": "ctr"}
    ], fill=BLUE, radius=0.06, pad_x=0.16, pad_y=0.06, valign="ctr")

    # =========================================================================
    # SLIDES 5–7: LIVE APP SHOWCASES 1–3
    # =========================================================================
    s = new_slide(
        "Now let us walk through our live application one screen at a time. "
        "First is the Fleet Overview for Manila Central TODA. Notice the top banner separating Demonstration mode from Real Hardware mode so practice demos never mix with thesis records."
    )
    s.chrome("Live App: Fleet Overview & Safe Mode Isolation", "Live App Showcase · 1 of 5")
    s.text_box(0.50, 1.30, 3.70, 5.48, [
        {"text": "Key Highlights", "size": 18, "bold": True, "color": BLUE, "space_after": 14},
        {"text": "Strict Mode Separation", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Separates Demo previews from Real Hardware data at all times.", "size": 14, "color": BODY, "space_after": 18},
        {"text": "Live Fleet Health", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Tracks online status, battery, GPS & security independently.", "size": 14, "color": BODY, "space_after": 18},
        {"text": "Role-Based Views", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Separate access for Drivers, Manila TODA & Engineers.", "size": 14, "color": BODY}
    ], fill=BG_CARD, line=BORDER, line_pt=1.5, radius=0.05, pad_x=0.22, pad_y=0.22, valign="ctr")
    s.image_fit(SHOT_HOME, 4.42, 1.28, 8.40, 5.52, border=BORDER)

    s = new_slide(
        "Second is the Energy page, showing live solar voltage, current, and power trends alongside harvested watt-hours. "
        "Notice Wind honestly displays 'Not commissioned' because SOLTRIKE is solar-first while the wind turbine stays standalone for empirical findings."
    )
    s.chrome("Live App: Solar Energy Monitoring & Trends", "Live App Showcase · 2 of 5")
    s.text_box(0.50, 1.30, 3.70, 5.48, [
        {"text": "Live Energy View", "size": 18, "bold": True, "color": GOLD_DARK, "space_after": 14},
        {"text": "Real-Time Solar Charts", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Plots PV voltage (V), current (A), power (W) & energy (Wh).", "size": 14, "color": BODY, "space_after": 18},
        {"text": "Honest Source Labels", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Solar is primary; Wind stays honestly marked 'Not commissioned'.", "size": 14, "color": BODY, "space_after": 18},
        {"text": "Predictive Battery Feed", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Feeds live solar gain directly into SOC % & TTE Minutes.", "size": 14, "color": BODY}
    ], fill=GOLD_SOFT, line=GOLD_LINE, line_pt=1.5, radius=0.05, pad_x=0.22, pad_y=0.22, valign="ctr")
    s.image_fit(SHOT_ENERGY, 4.42, 1.28, 8.40, 5.52, border=BORDER)

    s = new_slide(
        "Third is our Live Fleet Map centered right in Manila City with real OpenStreetMap streets. "
        "Operators view live BEMAC positions, recorded routes, and automatic 1-to-10-minute stop markers—plus instant location context whenever a tamper alert triggers."
    )
    s.chrome("Live App: Manila GPS Tracking & Route Analytics", "Live App Showcase · 3 of 5")
    s.text_box(0.50, 1.30, 3.70, 5.48, [
        {"text": "Manila Route Tracking", "size": 18, "bold": True, "color": BLUE, "space_after": 14},
        {"text": "Manila-Only Study Scope", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Focused strictly on Manila BEMAC 68VM commuter fleets.", "size": 14, "color": BODY, "space_after": 18},
        {"text": "Auto Stop Detection", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Flags 1, 2, 5 & 10-min stops and totals valid trip distance.", "size": 14, "color": BODY, "space_after": 18},
        {"text": "Theft Response Ready", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Links every tamper alert with the last valid Manila GPS pin.", "size": 14, "color": BODY}
    ], fill=BLUE_SOFT, line=BLUE_LINE, line_pt=1.5, radius=0.05, pad_x=0.22, pad_y=0.22, valign="ctr")
    s.image_fit(SHOT_MAP, 4.42, 1.28, 8.40, 5.52, border=BORDER)

    # =========================================================================
    # SLIDE 8: EDGE ANTI-TAMPER FLOW (REPLACED 0.2s CARD WITH DUAL-SENSOR TRIGGER!)
    # =========================================================================
    s = new_slide(
        "Here is our simplified anti-tamper and analytics flow. On the left, the ESP32 uses 3 clear states: DISARMED with the siren safely at 0 volts, ARMED watching both the enclosure lid switch and vibration sensor, and ALARM TRIGGERED. "
        "Dual-sensor verification catches both lid prying and sustained shaking while ignoring brief traffic bumps—and the 5-second local siren works 100% offline even without LTE signal."
    )
    s.chrome("Edge Anti-Tamper Logic & Analytics Pipeline", "Edge Signal Classification")
    s.image_fit(DIAG_PROC, 0.50, 1.28, 8.35, 5.52, border=BORDER)
    s.text_box(9.08, 1.28, 3.74, 1.72, [
        {"text": "3 Clear Edge States", "size": 16.5, "bold": True, "color": BLUE, "space_after": 6},
        {"text": "DISARMED (0 V safe) → ARMED (watching) → TRIGGERED (5 s siren).", "size": 14, "color": BODY}
    ], fill=BLUE_SOFT, line=BLUE_LINE, line_pt=1.5, radius=0.05, pad_x=0.18, pad_y=0.14, valign="ctr")
    s.text_box(9.08, 3.18, 3.74, 1.72, [
        {"text": "Dual-Sensor Trigger", "size": 16.5, "bold": True, "color": GOLD_DARK, "space_after": 6},
        {"text": "Combines lid switch (KW11) & sustained vibration (MPU6500) to avoid false alarms.", "size": 14, "color": BODY}
    ], fill=GOLD_SOFT, line=GOLD_LINE, line_pt=1.5, radius=0.05, pad_x=0.18, pad_y=0.14, valign="ctr")
    s.text_box(9.08, 5.08, 3.74, 1.72, [
        {"text": "100% Offline First", "size": 16.5, "bold": True, "color": GREEN, "space_after": 6},
        {"text": "Siren triggers with zero LTE signal; alerts upload when online.", "size": 14, "color": BODY}
    ], fill=GREEN_SOFT, line=GREEN_LINE, line_pt=1.5, radius=0.05, pad_x=0.18, pad_y=0.14, valign="ctr")

    # =========================================================================
    # SLIDES 9–10: LIVE APP SHOWCASES 4–5
    # =========================================================================
    s = new_slide(
        "Fourth is the live Security screen. Authorized operators can arm, disarm, or run a 5-second siren test over 4G LTE, monitor enclosure lid and vibration states, and formally acknowledge incidents."
    )
    s.chrome("Live App: Security Controls & Incident Alerts", "Live App Showcase · 4 of 5")
    s.text_box(0.50, 1.30, 3.70, 5.48, [
        {"text": "Security Workflow", "size": 18, "bold": True, "color": BLUE, "space_after": 14},
        {"text": "Remote LTE Commands", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "ARM, DISARM, or 5 s Siren Test directly from the web app.", "size": 14, "color": BODY, "space_after": 18},
        {"text": "Clear Scope Boundary", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Electronic tamper detection & alerts—no mechanical wheel lock.", "size": 14, "color": BODY, "space_after": 18},
        {"text": "Built-In User Manual", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "9-page downloadable Driver & TODA Manual PDF inside Help.", "size": 14, "color": BODY}
    ], fill=BG_CARD, line=BORDER, line_pt=1.5, radius=0.05, pad_x=0.22, pad_y=0.22, valign="ctr")
    s.image_fit(SHOT_ALERTS, 4.42, 1.28, 8.40, 5.52, border=BORDER)

    s = new_slide(
        "Fifth is our CPE Engineering Lab in Real Hardware mode. Engineers connect via USB or 4G LTE, freeze TTE forecasts before discharge runs, log labeled Normal vs. Tamper trials, and export 1-click CSV datasets."
    )
    s.chrome("Live App: CPE Lab & ML-Ready CSV Export", "Live App Showcase · 5 of 5")
    s.text_box(0.50, 1.30, 3.70, 5.48, [
        {"text": "Validation Workspace", "size": 18, "bold": True, "color": BLUE, "space_after": 14},
        {"text": "USB + 4G LTE Live Bench", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Debugs live hardware with plain-English connection hints.", "size": 14, "color": BODY, "space_after": 18},
        {"text": "Frozen Forecast Testing", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Compares starting TTE vs. actual runtime & 2-bar gauge.", "size": 14, "color": BODY, "space_after": 18},
        {"text": "1-Click CSV Datasets", "size": 15.5, "bold": True, "color": INK, "space_after": 4},
        {"text": "Exports clean V, A, Wh, IMU & latency logs for ML training.", "size": 14, "color": BODY}
    ], fill=BLUE_SOFT, line=BLUE_LINE, line_pt=1.5, radius=0.05, pad_x=0.22, pad_y=0.22, valign="ctr")
    s.image_fit(SHOT_LAB, 4.42, 1.28, 8.40, 5.52, border=BORDER)

    # =========================================================================
    # SLIDE 11: VISUAL CONFUSION MATRIX & FORECAST TARGETS
    # =========================================================================
    s = new_slide(
        "Here are our exact quantitative validation targets from Chapter 3. "
        "On the left, Anti-Tamper is evaluated across 100 controlled trials—50 normal bumps and 50 simulated tampers—targeting at least 90% accuracy and at most 5% false alarms. "
        "On the right, Battery Time-to-Empty forecasting compares frozen predictions against actual runtime, targeting at most 10% MAPE alongside MAE and RMSE in minutes."
    )
    s.chrome("How We Grade Accuracy: Confusion Matrix & TTE Error", "Quantitative Evaluation Targets")

    s.rect(0.50, 1.32, 6.00, 4.82, fill=BG_CARD, line=BORDER, line_pt=1.5, radius=0.06)
    s.text_box(0.72, 1.44, 5.56, 0.56, [
        {"text": "Anti-Tamper Classification (SOP 4.3)", "size": 17, "bold": True, "color": BLUE, "space_after": 2},
        {"text": "100 controlled trials: 50 Normal + 50 Tamper", "size": 12.5, "color": MUTED}
    ], pad_x=0, pad_y=0)
    s.text_box(1.92, 2.08, 2.10, 0.34, [{"text": "Pred: TAMPER", "size": 12, "bold": True, "color": INK, "align": "ctr"}], pad_x=0, pad_y=0)
    s.text_box(4.12, 2.08, 2.10, 0.34, [{"text": "Pred: NORMAL", "size": 12, "bold": True, "color": INK, "align": "ctr"}], pad_x=0, pad_y=0)
    s.text_box(0.66, 2.66, 1.20, 0.65, [{"text": "Actual\nTamper", "size": 12, "bold": True, "color": INK, "align": "r"}], pad_x=0, pad_y=0, valign="ctr")
    s.text_box(0.66, 3.84, 1.20, 0.65, [{"text": "Actual\nNormal", "size": 12, "bold": True, "color": INK, "align": "r"}], pad_x=0, pad_y=0, valign="ctr")
    s.text_box(1.92, 2.44, 2.10, 1.08, [{"text": "TP", "size": 21, "bold": True, "color": GREEN, "align": "ctr", "space_after": 2}, {"text": "Caught Theft", "size": 13, "bold": True, "color": INK, "align": "ctr"}], fill=GREEN_SOFT, line=GREEN_LINE, line_pt=1.5, radius=0.05, valign="ctr")
    s.text_box(4.12, 2.44, 2.10, 1.08, [{"text": "FN", "size": 21, "bold": True, "color": RED, "align": "ctr", "space_after": 2}, {"text": "Missed Theft", "size": 13, "bold": True, "color": INK, "align": "ctr"}], fill=RED_SOFT, line=RED_LINE, line_pt=1.5, radius=0.05, valign="ctr")
    s.text_box(1.92, 3.62, 2.10, 1.08, [{"text": "FP", "size": 21, "bold": True, "color": RED, "align": "ctr", "space_after": 2}, {"text": "False Alarm", "size": 13, "bold": True, "color": INK, "align": "ctr"}], fill=RED_SOFT, line=RED_LINE, line_pt=1.5, radius=0.05, valign="ctr")
    s.text_box(4.12, 3.62, 2.10, 1.08, [{"text": "TN", "size": 21, "bold": True, "color": GREEN, "align": "ctr", "space_after": 2}, {"text": "Ignored Bump", "size": 13, "bold": True, "color": INK, "align": "ctr"}], fill=GREEN_SOFT, line=GREEN_LINE, line_pt=1.5, radius=0.05, valign="ctr")
    s.text_box(0.72, 4.90, 5.56, 1.06, [
        {"text": "Target Accuracy ≥ 90%    ·    False Alarms ≤ 5%", "size": 15, "bold": True, "color": BLUE, "align": "ctr", "space_after": 5},
        {"text": "Also reports Precision, Recall & F1-Score from CPE Lab CSV", "size": 12.5, "color": BODY, "align": "ctr"}
    ], fill=BLUE_SOFT, line=BLUE_LINE, line_pt=1.2, radius=0.06, valign="ctr")

    s.rect(6.82, 1.32, 6.00, 4.82, fill=BG_CARD, line=BORDER, line_pt=1.5, radius=0.06)
    s.text_box(7.06, 1.44, 5.52, 0.56, [
        {"text": "Battery Runtime Forecast (SOP 4.4)", "size": 17, "bold": True, "color": GOLD_DARK, "space_after": 2},
        {"text": "Compares frozen TTE forecast vs. actual cutoff time", "size": 12.5, "color": MUTED}
    ], pad_x=0, pad_y=0)
    s.text_box(7.06, 2.14, 5.52, 0.34, [{"text": "Actual Remaining Time:  2.0 hours (120 min)", "size": 13.5, "bold": True, "color": INK}], pad_x=0, pad_y=0)
    s.rect(7.06, 2.50, 5.20, 0.42, fill=BLUE, radius=0.08)
    s.text_box(7.06, 3.06, 5.52, 0.34, [{"text": "Forecast Remaining Time:  1.8 hours (108 min)", "size": 13.5, "bold": True, "color": INK}], pad_x=0, pad_y=0)
    s.rect(7.06, 3.42, 5.20 * 0.90, 0.42, fill=GOLD, radius=0.08)
    s.text_box(7.06, 3.96, 5.52, 0.68, [
        {"text": "Illustrative Error:  12 min absolute miss  (10% MAPE)", "size": 14, "bold": True, "color": INK, "space_after": 3},
        {"text": "MAE = average miss (min)  ·  RMSE = flags large misses", "size": 12.5, "color": BODY}
    ], pad_x=0, pad_y=0)
    s.text_box(7.06, 4.90, 5.52, 1.06, [
        {"text": "Target Forecast Error:  MAPE ≤ 10%", "size": 15.5, "bold": True, "color": GOLD_DARK, "align": "ctr", "space_after": 5},
        {"text": "Graded alongside MAE & RMSE (minutes) + stock 2-bar check", "size": 12.5, "color": BODY, "align": "ctr"}
    ], fill=GOLD_SOFT, line=GOLD_LINE, line_pt=1.2, radius=0.06, valign="ctr")

    s.text_box(0.50, 6.26, 12.32, 0.56, [
        {"text": "Honesty Note: Above metrics are Chapter 3 validation targets & illustrative checks — physical Alpha/Beta counts come from upcoming CPE Lab runs.", "size": 13, "bold": True, "color": WHITE, "align": "ctr"}
    ], fill=INK, radius=0.06, pad_x=0.16, pad_y=0.08, valign="ctr")

    # =========================================================================
    # SLIDE 12: CLEAN, READABLE ML ALIGNMENT & 5-STEP PATH (NO SVM CLUTTER!)
    # =========================================================================
    s = new_slide(
        "Here is how SOLTRIKE aligns with Machine Learning cleanly and honestly. "
        "Today we solve two classic ML tasks—Binary Classification for theft detection and Time-Series Forecasting for Time-to-Empty—using reliable physics and edge rules so the app works from day one. "
        "Below is our 5-step upgrade path: once Alpha and Beta CSVs are exported, we train a lightweight regression or tree model and deploy it only if it beats our physics baseline."
    )
    s.chrome("ML Task Alignment & Lightweight CSV-to-ML Path", "Machine Learning Perspective")

    m_cols = [("ML Problem Type", 2.85), ("How SOLTRIKE Solves It Today", 4.75), ("Technical Category", 4.72)]
    cx = 0.50
    for mh, mw in m_cols:
        s.text_box(cx, 1.32, mw, 0.54, [{"text": mh, "size": 15, "bold": True, "color": WHITE}], fill=BLUE, pad_x=0.16, pad_y=0.08, valign="ctr")
        cx += mw

    m_rows = [
        ("Binary Classification", "MPU6500 vibration + KW11 lid switch on ESP32", "Rule-based edge classifier"),
        ("Time-Series Forecast", "Coulomb Counting + live Time-to-Empty (TTE) formula", "Physics-based predictive model"),
        ("Ground-Truth Pipeline", "1-click labeled CSV export from CPE Lab trials", "Ready for lightweight ML training"),
    ]
    ry = 1.86
    for idx, r in enumerate(m_rows):
        rf = WHITE if idx % 2 == 0 else BG_CARD
        cx = 0.50
        for ci, (val, (_, mw)) in enumerate(zip(r, m_cols)):
            s.text_box(cx, ry, mw, 0.74, [
                {"text": val, "size": 15, "bold": (ci != 1), "color": BLUE if ci == 2 else INK if ci == 0 else BODY}
            ], fill=rf, line=BORDER, line_pt=0.9, pad_x=0.16, pad_y=0.08, valign="ctr")
            cx += mw
        ry += 0.74

    # Gold Anchor Banner (eliminates empty middle gap cleanly!)
    s.text_box(0.50, 4.24, 12.32, 0.44, [
        {"text": "5-STEP LIGHTWEIGHT ML UPGRADE PATH  ·  USING EXISTING EXPORTED CSVs (ZERO NEW HARDWARE)", "size": 13.5, "bold": True, "color": GOLD_DARK}
    ], fill=GOLD_SOFT, line=GOLD_LINE, line_pt=1.3, radius=0.06, pad_x=0.18, pad_y=0.06, valign="ctr")

    ml_steps = [
        ("01", "Collect CSV", "Log Alpha & Beta V, A, Wh, IMU & TTE runs"),
        ("02", "Extract", "Compute rolling drain, solar gain & variance"),
        ("03", "Train", "Fit Linear Regression / Random Forest"),
        ("04", "Evaluate", "Compare MAE, RMSE & F1 vs. baseline"),
        ("05", "Deploy", "Use only if better; physics stays fallback"),
    ]
    mx = 0.50
    for num, mt, md in ml_steps:
        s.text_box(mx, 4.82, 2.34, 2.02, [
            {"text": num, "size": 20, "bold": True, "color": BLUE, "space_after": 6},
            {"text": mt, "size": 17.5, "bold": True, "color": INK, "space_after": 8},
            {"text": md, "size": 14, "color": BODY}
        ], fill=BLUE_SOFT, line=BLUE_LINE, line_pt=1.5, radius=0.06, pad_x=0.16, pad_y=0.16, valign="ctr")
        mx += 2.495

    # =========================================================================
    # SLIDE 13: ULTRA-CLEAN, SCANNABLE SUMMARY & NEXT MILESTONES + Q&A
    # =========================================================================
    s = new_slide(
        "To summarize clearly: on the left is everything built and verified today—our live web platform with 251 passing tests, our predictive TTE engine, compiled ESP32 firmware, and Manila-scoped documentation. "
        "On the right are our next field milestones: Alpha bench calibration, SOP 4 CSV data runs, Manila BEMAC Beta testing with LTO consultation, and benchmarking lightweight ML. Thank you—we welcome your questions."
    )
    s.chrome("Current Verified Progress & Next Milestones", "Summary & Next Steps")

    # Left Card: Clean Structured Verified Milestones
    s.rect(0.50, 1.32, 5.96, 4.38, fill=GREEN_SOFT, line=GREEN_LINE, line_pt=1.6, radius=0.06)
    s.text_box(0.76, 1.48, 5.44, 0.44, [
        {"text": "Verified Today (Software & Design)", "size": 19, "bold": True, "color": GREEN}
    ], pad_x=0, pad_y=0)
    done_items = [
        ("Live Web Platform", "251 automated tests passing (Next.js + Node 24)"),
        ("Predictive TTE Engine", "Live Charge %, Time-to-Empty & low-SOC alerts"),
        ("Compiled ESP32 Firmware", "Safe 0 V siren boot + dual-sensor anti-tamper"),
        ("Manila Documentation", "9-page User Manual PDF & 4 B&W thesis diagrams"),
    ]
    dy = 2.02
    for dt, ds in done_items:
        s.text_box(0.76, dy, 5.44, 0.80, [
            {"text": f"✓  {dt}", "size": 15.5, "bold": True, "color": INK, "space_after": 2},
            {"text": f"     {ds}", "size": 13.5, "color": BODY}
        ], fill=WHITE, line=GREEN_LINE, line_pt=1.0, radius=0.06, pad_x=0.14, pad_y=0.08, valign="ctr")
        dy += 0.90

    # Right Card: Clean Structured Next Field Milestones
    s.rect(6.86, 1.32, 5.96, 4.38, fill=BLUE_SOFT, line=BLUE_LINE, line_pt=1.6, radius=0.06)
    s.text_box(7.12, 1.48, 5.44, 0.44, [
        {"text": "Next Field Milestones (Alpha → Beta)", "size": 19, "bold": True, "color": BLUE}
    ], pad_x=0, pad_y=0)
    next_items = [
        ("1. Alpha Bench (48 V Pack)", "Install 2P breaker, MC4, solar fuses & calibrate Hall sensor"),
        ("2. SOP 4 Data Collection", "Run daylight solar, VAWT triage & frozen TTE CSV trials"),
        ("3. Manila BEMAC Beta", "Licensed EE review, waiver, zero-drill J-clamps & LTO"),
        ("4. Lightweight ML Check", "Compare ML TTE regression against physics baseline"),
    ]
    ny = 2.02
    for nt, ns in next_items:
        s.text_box(7.12, ny, 5.44, 0.80, [
            {"text": nt, "size": 15.5, "bold": True, "color": BLUE, "space_after": 2},
            {"text": f"    {ns}", "size": 13.5, "color": BODY}
        ], fill=WHITE, line=BLUE_LINE, line_pt=1.0, radius=0.06, pad_x=0.14, pad_y=0.08, valign="ctr")
        ny += 0.90

    s.text_box(0.50, 5.90, 12.32, 0.88, [
        {"text": "Thank You — Questions & Panel Feedback Welcome", "size": 21, "bold": True, "color": WHITE, "align": "ctr"}
    ], fill=BLUE, radius=0.08, pad_x=0.2, pad_y=0.14, valign="ctr")

    return slides, media


def write_pptx(slides: list[SlideBuilder], media: dict, out_path: Path):
    n = len(slides)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        overrides = [
            '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
            '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>',
            '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
            '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
            '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
            '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
            '<Override PartName="/ppt/notesMasters/notesMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesMaster+xml"/>',
            '<Override PartName="/ppt/presProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presProps+xml"/>',
            '<Override PartName="/ppt/viewProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.viewProps+xml"/>',
            '<Override PartName="/ppt/tableStyles.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.tableStyles+xml"/>',
        ]
        for i in range(1, n + 1):
            overrides.append(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>')
            overrides.append(f'<Override PartName="/ppt/notesSlides/notesSlide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"/>')

        z.writestr("[Content_Types].xml", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Default Extension="jpg" ContentType="image/jpeg"/>
  {''.join(overrides)}
</Types>""")

        z.writestr("_rels/.rels", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>""")

        z.writestr("docProps/core.xml", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
                   xmlns:dc="http://purl.org/dc/elements/1.1/"
                   xmlns:dcterms="http://purl.org/dc/terms/"
                   xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>SOLTRIKE: Predictive Battery Analytics, Energy Monitoring &amp; Edge Anti-Tamper IoT</dc:title>
  <dc:creator>SOLTRIKE Thesis Team (PUP Manila BS CpE)</dc:creator>
  <cp:lastModifiedBy>SOLTRIKE Thesis Team</cp:lastModifiedBy>
</cp:coreProperties>""")

        z.writestr("docProps/app.xml", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">
  <Application>SOLTRIKE Presentation Builder</Application>
  <Slides>{n}</Slides>
  <Notes>{n}</Notes>
  <PresentationFormat>Widescreen</PresentationFormat>
</Properties>""")

        sld_ids = "".join(f'<p:sldId id="{255+i}" r:id="rId{i+5}"/>' for i in range(1, n + 1))
        z.writestr("ppt/presentation.xml", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
                xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
                xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
                saveSubsetFonts="1">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>
  <p:notesMasterIdLst><p:notesMasterId r:id="rId2"/></p:notesMasterIdLst>
  <p:sldIdLst>{sld_ids}</p:sldIdLst>
  <p:sldSz cx="{SLIDE_W}" cy="{SLIDE_H}"/>
  <p:notesSz cx="6858000" cy="9144000"/>
  <p:defaultTextStyle/>
</p:presentation>""")

        pres_rels = [
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>',
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesMaster" Target="notesMasters/notesMaster1.xml"/>',
            '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/presProps" Target="presProps.xml"/>',
            '<Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/viewProps" Target="viewProps.xml"/>',
            '<Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/tableStyles" Target="tableStyles.xml"/>',
        ]
        for i in range(1, n + 1):
            pres_rels.append(f'<Relationship Id="rId{i+5}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>')
        z.writestr("ppt/_rels/presentation.xml.rels", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{''.join(pres_rels)}</Relationships>""")

        z.writestr("ppt/presProps.xml", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentationPr xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
                  xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
                  xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"/>""")
        z.writestr("ppt/viewProps.xml", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:viewPr xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
          xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
          xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" lastView="sldView">
  <p:normalViewPr><p:restoredLeft sz="15620"/><p:restoredTop sz="94660"/></p:normalViewPr>
  <p:slideViewPr><p:cSldViewPr><p:cViewPr varScale="1"><p:scale><a:sx n="100" d="100"/><a:sy n="100" d="100"/></p:scale><p:origin x="0" y="0"/></p:cViewPr></p:cSldViewPr></p:slideViewPr>
</p:viewPr>""")
        z.writestr("ppt/tableStyles.xml", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:tblStyleLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" def="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}"/>""")

        z.writestr("ppt/theme/theme1.xml", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="SOLTRIKE">
  <a:themeElements>
    <a:clrScheme name="SOLTRIKE">
      <a:dk1><a:srgbClr val="132238"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1>
      <a:dk2><a:srgbClr val="0A4DA2"/></a:dk2><a:lt2><a:srgbClr val="EEF4FC"/></a:lt2>
      <a:accent1><a:srgbClr val="0A4DA2"/></a:accent1><a:accent2><a:srgbClr val="F29100"/></a:accent2>
      <a:accent3><a:srgbClr val="15803D"/></a:accent3><a:accent4><a:srgbClr val="334155"/></a:accent4>
      <a:accent5><a:srgbClr val="64748B"/></a:accent5><a:accent6><a:srgbClr val="073673"/></a:accent6>
      <a:hlink><a:srgbClr val="0A4DA2"/></a:hlink><a:folHlink><a:srgbClr val="64748B"/></a:folHlink>
    </a:clrScheme>
    <a:fontScheme name="SOLTRIKE">
      <a:majorFont><a:latin typeface="Calibri"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont>
      <a:minorFont><a:latin typeface="Calibri"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont>
    </a:fontScheme>
    <a:fmtScheme name="SOLTRIKE">
      <a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>
      <a:lnStyleLst><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst>
      <a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>
      <a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst>
    </a:fmtScheme>
  </a:themeElements>
</a:theme>""")

        grp_xfrm = '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
        z.writestr("ppt/slideMasters/slideMaster1.xml", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg>
    <p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>{grp_xfrm}</p:spTree>
  </p:cSld>
  <p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
  <p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
  <p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles>
</p:sldMaster>""")
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>""")

        z.writestr("ppt/slideLayouts/slideLayout1.xml", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank" preserve="1">
  <p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>{grp_xfrm}</p:spTree></p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>""")
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>
</Relationships>""")

        z.writestr("ppt/notesMasters/notesMaster1.xml", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:notesMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>{grp_xfrm}</p:spTree></p:cSld>
  <p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
  <p:notesStyle/>
</p:notesMaster>""")
        z.writestr("ppt/notesMasters/_rels/notesMaster1.xml.rels", """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>""")

        for src_path, media_name in media.items():
            z.write(src_path, f"ppt/media/{media_name}")

        for i, sb in enumerate(slides, 1):
            z.writestr(f"ppt/slides/slide{i}.xml", sb.to_xml())
            note_rid = f"rId{len(sb.rels) + 2}"
            s_rels = [
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>',
                f'<Relationship Id="{note_rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide" Target="../notesSlides/notesSlide{i}.xml"/>',
            ]
            for rid, rtype, target in sb.rels:
                s_rels.append(f'<Relationship Id="{rid}" Type="{rtype}" Target="{target}"/>')
            z.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{''.join(s_rels)}</Relationships>""")

            z.writestr(f"ppt/notesSlides/notesSlide{i}.xml", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:notes xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:spTree>
    <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
    {grp_xfrm}
    <p:sp>
      <p:nvSpPr><p:cNvPr id="2" name="Slide Image Placeholder"/><p:cNvSpPr><a:spLocks noGrp="1" noRot="1" noChangeAspect="1"/></p:cNvSpPr><p:nvPr><p:ph type="sldImg"/></p:nvPr></p:nvSpPr>
      <p:spPr/>
    </p:sp>
    <p:sp>
      <p:nvSpPr><p:cNvPr id="3" name="Notes Placeholder"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="body" idx="1"/></p:nvPr></p:nvSpPr>
      <p:spPr/>
      <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1200"/><a:t>{escape(sb.note_text)}</a:t></a:r></a:p></p:txBody>
    </p:sp>
  </p:spTree></p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:notes>""")
            z.writestr(f"ppt/notesSlides/_rels/notesSlide{i}.xml.rels", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesMaster" Target="../notesMasters/notesMaster1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="../slides/slide{i}.xml"/>
</Relationships>""")


if __name__ == "__main__":
    slides, media = make_slides()
    write_pptx(slides, media, OUT_PPTX)
    print(f"Wrote refined 13-slide PowerPoint -> {OUT_PPTX} ({OUT_PPTX.stat().st_size:,} bytes)")
