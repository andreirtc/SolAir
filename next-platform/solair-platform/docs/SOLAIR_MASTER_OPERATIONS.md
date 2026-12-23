# SOLTRIKE (formerly SOLAIR) — Master Operations Tracker & Execution Plan

**Last updated:** 9 December 2026  
**Official Locked Title (Group Vote, 9 Dec 2026):** **`SOLTRIKE: Solar Energy Harvesting with Predictive Battery Analytics and Edge-Computed Anti-Tamper IoT Monitoring for Manila Commuter E-Trikes`**  
**Consolidated Source Archive:** `next-platform/solair-platform/docs/thesis-operations/research-handoff/` *(contains `_Revisions (DP1).md`, `SOLAIR_PHYSICAL_FINDINGS_AND_MEASUREMENTS_REGISTER.md`, TSU/UPD BEMAC studies + Engr. Leo Piao's BEMAC 68VM solar charger findings, BEMAC measurements, and source figures).*  
**Authority:** User overseer mandate (`AGENTS.md`, 8–9 Dec 2026). All future sessions read this file + `AGENTS.md` + latest `CLOUD_CONTINUATION.md` / `CPE_VALIDATION.md` before acting.

---

## 1. Operating Principles (Non-Negotiable)

1. **Practical Engineering ("Diskarte") + Real Safety:** Always recommend the smartest, most reliable, locally obtainable real-world hardware/software solution (e.g., cut factory-crimped MC4 cables instead of hand-crimping; use bootlace ferrules in DIN breakers and copper ring lugs on shunt bolts). Never stall in bureaucratic perfectionism—and never bypass real safety (never energize damaged/shorted hardware, never guess DC fuse ratings, never bypass BEMAC BMS/VCU interlocks).
2. **Honest Evidence Boundaries:** Software tests, compilation, I2C detection, and valid frames are **not** physical `PASS`. Keep uncalibrated/unverified channels strictly `null`/unavailable until measured acceptance passes.
3. **Authoritative Codebases & Ownership:**
   - **Web App / Backend / Firmware:** `next-platform/solair-platform` (Node 24). This team owns backend functionality across the entire app (APIs, auth/RLS, DB, telemetry, SOC/TTE, SOP 4, firmware). Preserve the separate team's frontend design, `cpe/` archive, and approved white BEMAC artwork.
   - **Manuscript Automation App:** `/home/ralphandreicastillo326/SolAir-Automation/SOLAIR-project/manuscript-app` (`solair-manuscript-app`, port `4786`, Node 24). Located, updated with the full 8 Dec 2026 DP1 panel follow-up matrix & 1-click revision briefs, built, and verified (126/126 automated tests including desktop & mobile Chromium).
4. **Language & Citations:** Always reply in **English**. All new manuscript literature citations must be **2023 or later** (publication/edition year), except verified original historical first sources.
5. **Visual-First Step-by-Step Instructions & Single Team Ground:** Every physical hardware/assembly/wiring/crimping/bench-testing task MUST include a clear step-by-step procedure, explicit **CORRECT vs. WRONG** inspection checks, and a **real visual illustration**. All team tasks, procedures, visuals, and blueprints live in **`next-platform/solair-platform/public/SOLAIR_OPS_HUB.html`** (openable offline or at `http://localhost:3000/SOLAIR_OPS_HUB.html`).
6. **Confirmed Owned Tools & Hard Equipment Limits (8 Dec 2026):**
   - **Owned:** Regular & long-nose pliers, wire stripper, screwdrivers, soldering iron, lighter, DT830B/DT831 multimeter, digital caliper, wrench/socket set, Allen/hex keys, power drill + bits, heat-shrink/tape, zip ties, measuring tape.
   - **Do NOT have / NEVER suggest:** No school lab borrowing (no lab power supply, no electronic load, no DC clamp meter), no weighing scale, no anemometer; VAWT is too big for a house fan. Calibrate the locked unified **`YHDC HSTS016L-100A`** hinged split-core Hall sensor using the owned DT830B `10A` jack + safe 12 V load + multi-turn Ampere-turns (`N × I`: 5 turns in Alpha, 1 non-invasive clip turn on BEMAC in Beta). Never assume specialty crimpers without offering a cheaper local PH option first (e.g., ₱20–₱50 local auto-shop lug crimp).
7. **Thesis Budget Cap & Easy PH Parts (8 Dec 2026):** Whole-thesis panel ceiling is **₱50,000 PHP** (~₱40,000 spent as of DP1, **≤₱10,000 remaining**; remaining Alpha+Beta kit totals **~₱1,860–₱3,950**). Use widely stocked Shopee/Lazada PH **`10×38 mm 1000 V DC` gPV solar fuse + 1P DIN holders** (`2 A` PZEM VB+, `5 A`/`6 A` DC-DC IN+) instead of hard-to-find axial fuses, and install a **`TOMZN 2P 16 A / 20 A DC MCB`** (+ optional `XT90-S` anti-spark plug) between the 48 V bench battery and WAGOs `W1/W2` to stop live WAGO sparking.

---

## 2. Confirmed Scope Changes & Pending Panel Matrix

| Area | Confirmed Direction (8 Dec 2026) | Pending Input Needed |
|---|---|---|
| **Study Location** | **Manila ONLY** — drop Malabon / NWOW from SOP 1, manuscript, and app map/help references (exact audit in `docs/thesis-operations/TITLE_AND_SCOPE_REVISION.md`). | Confirm with full Oct 28 panel matrix. |
| **Wind Turbine (VAWT)** | **Optional / Empirical Findings-Only** — solar-first primary build; VAWT tested standalone for empirical feasibility (and eliminates the 26 mm BEMAC roof overhang). | Full panel wording on wind findings. |
| **Title & Project Name** | **LOCKED (9 Dec 2026 — Group Vote):** **`SOLTRIKE: Solar Energy Harvesting with Predictive Battery Analytics and Edge-Computed Anti-Tamper IoT Monitoring for Manila Commuter E-Trikes`** (solar-first, Manila-only, no "Non-Invasive" title trap; standalone wind stays inside Ch. 1/3/4). | Adviser final SOP wording sign-off during live `manuscript-app` batch. |
| **LTO Consultation** | Panel requires actual LTO consultation/result; must mount/fit completed prototype on BEMAC before LTO inspection. | Confirm LTO district office / checklist with Manila Motorpool. |
| **Panel Matrix (DP1) & Handoff Archive** | **CONSOLIDATED (9 Dec 2026)** inside `docs/thesis-operations/research-handoff/` (`_Revisions (DP1).md`, physical findings register, TSU/UPD BEMAC papers & Engr. Leo Piao email). All 23 DP1 items mapped in `DP1_PANEL_MATRIX_TRACKER.md`. | Confirm `[TO BE CONFIRMED]` optional USB port & EE consult date. |
| **Manuscript App (`4786`)** | **LOCATED & UPDATED (8 Dec 2026)** at `/home/ralphandreicastillo326/SolAir-Automation/SOLAIR-project/manuscript-app`: Panel Follow-Up updated with all 23 DP1 items + 1-click briefs, rebuilt, 126/126 tests PASS; **Antigravity (`agy`) frontier-model adapter wired as default (23 Dec 2026)** replacing Codex. | Live Google Docs write batch + private image-insertion adapter check + 4-member shared-host sign-in (uses signed-in `agy` frontier models + Google Drive bridge). |

---

## 3. Streamlined Execution Plan (Simple 3-Phase Roadmap)

### Phase 1 — Remote / Distance Work (NOW — No Hardware Required)
- [x] **1.1** Lock overseer memory (`AGENTS.md`), master tracker (`SOLAIR_MASTER_OPERATIONS.md`), and live software baseline (`typecheck` + automated test suite).
- [x] **1.2** Audit all BEMAC 68VM mechanical/electrical measurements and all `Malabon`/`NWOW` references across manuscript PDF (`before.pdf`) & web app code.
- [x] **1.3** Draft new thesis title & acronym proposals + change-impact map (`docs/thesis-operations/TITLE_AND_SCOPE_REVISION.md`).
- [x] **1.4** Draft Beta Governance & Permission Packet (`docs/thesis-operations/BETA_PERMISSIONS_WAIVER_LTO_PACKET.md`): Manila Motorpool/TODA request letter, non-invasive property-damage waiver, and LTO consultation packet.
- [x] **1.5** Draft Hardware Quick-Fix, Terminal Termination, Replacement Current-Sensor Criteria & SOP 4 / Wind Triage Logbook (`docs/thesis-operations/ALPHA_HARDWARE_FIX_AND_TEST_LOGBOOK.md`).
- [x] **1.6** Generate updated editable **BEMAC 68VM Mechanical & Electrical Architecture Diagrams** (orthogonal SVGs + visually verified PNGs in `docs/thesis-operations/diagrams/`).
- [x] **1.7** Ingest full **DP1 Panel Matrix** (`downloads/_Revisions (DP1).md`) → mapped all 23 items in `DP1_PANEL_MATRIX_TRACKER.md`, drafted `DP1_FEASIBILITY_AND_EE_CONSULTATION_BRIEF.md` (backup battery/switching, optional USB port, BEMAC battery/load, anti-tamper boundary, EE checklist, materials source links, study self-check), and implemented Sir Racusa's charging status/time + Sir Cansino's critical battery-level alerts & 2-bar TTE comparison in `solair-platform`.
- [x] **1.8** **Update & Verify Manuscript App** (`/home/ralphandreicastillo326/SolAir-Automation/SOLAIR-project/manuscript-app`): Updated `apps/web/src/panel-follow-up.tsx` with the complete 8 Dec DP1 panel matrix + 1-click revision briefs, built `@solair/web`, and passed **126/126 tests** (desktop & mobile Chromium). *(Live Google Docs revision runs wait on final title vote + host laptop's authenticated Google Drive/ChatGPT session.)*
- [x] **1.9** **Harden `solair-platform` Software, Firmware & User Manual for Alpha & Beta:** Completed SOP 4.5 clock-synced wireless latency (firmware + backend + CSV + UI), Sir Racusa charging status/time indicators, Sir Cansino critical/warning battery alerts + 2-bar `forecast_outcome` validation, Manila-only map/help cleanup, **updated & regenerated 9-page `SOLTRIKE` User Manual PDF** (`public/downloads/SOLAIR-user-manual.pdf` v1.1), updated all **4 `SOLTRIKE` thesis/BEMAC diagrams**, AND fixed real detection/wireless pain points (**USB-hijacks-LTE bug** in `server/cpe-control.ts`, **10 s stale reachability error cache** in `server/lte-destination.ts`, and plain-English **Demo/HTTP-LAN/LTE diagnostic troubleshooter** in `src/Lab.tsx`). *(Permanent `$0` Railway + Supabase HTTPS deployment waits on F2F start.)*

### Phase 2 — Off-Vehicle Alpha Testing (Full Solar + CPE + App on 48 V Pack — No BEMAC)
- [ ] **2.0 48 V Bench Battery ON/OFF Switch (Anti-Spark — Guide 6):** Install **1× TOMZN 2P `16 A`/`20 A` DC MCB** (`250–500 VDC`) (+ optional `XT90-S` anti-spark plug) between the 48 V pack (+ after 15 A fuse, and −) and WAGOs `W1/W2` so live 54.6 V wires are never pushed into WAGO levers again.
- [ ] **2.1 Hardware Wiring Cleanup (Unpowered — Guides 1–3):** Replace hand-crimped PV MC4 leads with **cut factory-crimped MC4 extension cable** (2-point DMM probe on bare cut tails first, then breaker TOP/BOTTOM); install **bootlace ferrules** (`4 mm²`/`6 mm²`, 12 mm) + strain relief on TOMZN/CNLONQ terminals; have local auto-electrical shop crimp **copper ring lugs** (₱20–₱50) on 50 A shunt bolts & small ring/fork lugs on sense screws; install PH **`10×38 mm 1000 V DC` gPV solar fuses + 1P DIN holders** (`2 A` PZEM VB+, `5 A`/`6 A` DC-DC IN+).
- [ ] **2.2 Core CPE Recovery (USB-Only First):** Upload prepared `/off-fix/mem` firmware (`2.0.20`, compiled & host-verified). Verify GPIO26/27 OFF (`~0 V`) & 5s ON (`~3.3 V`) before re-enabling 12 V siren; verify LTE TLS `-32512` OOM is resolved against permanent HTTPS backend (USB forwarding OFF).
- [ ] **2.3 Replacement Current Sensor (`YHDC HSTS016L-100A`) + Metering (Guide 5):** Keep retired ACS758 unpowered. Wire **`YHDC HSTS016L-100A`** (`+5 V`, `GND`, `Vout → OU1` upstream of existing `2×10 kΩ` divider + `104` cap → `ADS1115 A1`) with **5 turns** of 12 AWG in Alpha (`31.25 mV/A`, `±20 A`) + fix ADS1115 stability → pass zero + DT830B `10A` multi-turn Ampere-turns checks (unlocks live SOC/TTE). Verify PZEM-017 RS485 replies + shunt/voltage cross-check.
- [ ] **2.4 Daylight Solar Commissioning:** Wake MPT-7210A (LONQ OFF), save/verify `39.38 V` Vmp / `54.6 V` ceiling / `2.00 A` cap / `10 Ah` / timer OFF → charge partially discharged 48 V pack and log PV vs. MPT vs. PZEM vs. net battery current.
- [ ] **2.5 Wind Turbine Standalone Triage (Guide 4 — Queued F2F):** Run static `200 Ω` coil continuity check (`A-B`, `B-C`, `C-A`, phase-to-frame) + hand/drill spin AC check (no fan/anemometer) for empirical Chapter 4 findings.
- [ ] **2.6 Full Alpha SOP 4 Acceptance & Freeze:** Rigid box mounting, measure real CPE 12 V/5 V wattage, run Protocols **4.1** (dust/water), **4.2** (solar + wind findings), **4.3** (IMU calibration + held-out confusion matrix), **4.4** (frozen TTE → actual endpoint MAE/RMSE), **4.5** (USB-free autonomy + 30-event latency). Freeze single final CPE schematic & BOM.

### Phase 3 — On-Vehicle Beta Testing (BEMAC 68VM Manila) & Final Chapters 4–5
- [ ] **3.1 Approvals:** Signed Manila Motorpool/TODA permission letter, property-damage waiver, and OEM/technician-confirmed BEMAC charging limits/interlock rules.
- [ ] **3.2 Fitment & LTO:** Measure remaining vehicle TBD dimensions on actual BEMAC, dry-fit non-invasive 4040 roof rack (solar-first, no 26 mm VAWT overhang), weigh full assembly, measure total height, and complete **LTO consultation/result**.
- [ ] **3.3 Beta Field Trials & SOP 3:** Run authorized BEMAC energy/anti-tamper/TTE/resilience checks + collect IT-expert & Manila TODA ISO/IEC 25010 acceptability surveys.
- [ ] **3.4 Manuscript Completion:** Write Chapters 4–5 in the manuscript app from verified Alpha/Beta datasets and run final PDF verification.

---

## 4. Quick Reference — Verified BEMAC 68VM & Prototype Measurements

| Item | Confirmed Value | Source / Status |
|---|---|---|
| BEMAC 68VM overall L × W × H | `3,300 × 1,440 × 1,820 mm` (wheelbase `2,450`, tread `1,240`, clearance `170`) | Manufacturer spec (`before.pdf` App. F) |
| BEMAC mass & drivetrain | Net `530 kg`, Gross `915 kg`, `6+D`, `5 kW` AC motor, `50 kph` max, `60 km @ 20 kph` | Manufacturer spec (`before.pdf` App. F) |
| BEMAC traction pack | 4 × Toshiba SCiB `27.6 V / 40 Ah / 1,104 Wh` (12S) in 2S2P = **`55.2 V / 80 Ah / 4,416 Wh`**; main fuse `DC 96 V / 325 A`, contactor `SU80CB-5318` | Manila Motorpool inspection (`before.pdf` p. 47) |
| BEMAC usable canopy footprint | **`2,134 mm (L) × 1,385 mm (W)`** | On-site inspection (`before.pdf` p. 52) |
| Canopy clamp jaw fit | **`70–73 mm`** (all-in-one molded body — **no factory roof bolts to reuse**; underside ledges vary; mount via custom welding-shop 2-piece J-clamp or DIY M8 sandwich clamp, Guide 7) | On-site inspection (`before.pdf` p. 52) + user confirmed 9 Dec |
| 2 × 200 W PV panels (series) | Each `1,320 × 670 × 30 mm` (`10 kg`); side-by-side **`1,320 (W) × 1,340 (L) mm`** (`20 kg`) + `40 mm` air gap *(both panels intact — previously cracked panel replaced with new unit, confirmed 14 Dec 2026)* | Leaves **`~794 mm`** canopy length free without VAWT |
| 3 × 4040 T-slot aluminum rails | `40 × 40 mm`; owned `6 ft (~1,829 mm)`, outer span `~1,380 mm`, rail 1→2 `~700 mm`, box zone `420 mm` | User dry-fit (`dry-fit-basis.json`, 28 Oct) |
| Owned IP65 boxes | CPE `255 × 200 × 120 mm`, Power `255 × 200 × 120 mm`, Main Fuse `150 × 150 × 70 mm` | User inventory (`DP1_PROCUREMENT_STATUS`) |
| Alpha prototype battery (off-vehicle) | 13S Li-ion `48 V / 10 Ah (480 Wh, 54.6 V max)`, `240 × 75 × 70 mm` + ~10 mm BMS | User inventory (Alpha only; not BEMAC traction) |
| Optional VAWT (findings-only) | `~840 mm` wide × `590 mm` high (previously caused `+26 mm` overhang on `2,134 mm` roof) | Standalone empirical testing only |
| **Still TBD on actual BEMAC** | Canopy load rating (kg), exact underseat compartment L×W×H & switch mount, exact pillar cable drop length, total retrofit mass & final height for LTO | Measure on-site during Beta pre-fit |
