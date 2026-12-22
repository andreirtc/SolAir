# SOLAIR — DP1 Panel Feasibility Studies, EE Consultation Brief, Materials Sources & Self-Check Matrix

**Prepared:** 8 December 2026  
**Addresses DP1 Panel Recommendations:** Sir Cansino & Sir Lorico (Backup Battery Feasibility), Sir Teña (Switching Arrangements, EE Consultation, Materials Source Links, Study Self-Check), Sir Lorico (Optional Phone Charging Port), Sir Racusa (BEMAC Battery Compatibility, Vehicle Load Evaluation, Anti-Tamper vs. Mechanical Locking).

---

## 1. Fallback / Backup Battery & Switching Arrangements — Quantitative Non-Feasibility Proof
*(Addresses: Sir Cansino & Sir Lorico — `[FOR FEASIBILITY STUDY]`; Sir Teña — "consider switching" & EE consultation)*

### 1A. Why a Second Traction Battery + Switching Hardware Is NOT Feasible for This Thesis
Under the panel-mandated **₱50,000 total thesis budget ceiling** (with **~₱40,000 already invested as of DP1**, leaving **≤₱10,000** for Alpha completion and BEMAC Beta deployment), adding a secondary traction/fallback battery and DC transfer switchgear fails four independent engineering and economic criteria:

| Feasibility Criterion | Requirement for 2nd Battery + Switching | Actual Thesis / BEMAC 68VM Constraint | Verdict |
|---|---|---|---|
| **1. Thesis Budget Ceiling (₱50,000)** | Extra `48–55 V` battery (`₱12,000–₱35,000+`) + high-current DC break-before-make transfer switch / contactors (`₱3,500–₱10,000`) = **`₱15,500–₱45,000+`** | Only **≤₱10,000** remains under the strict ₱50,000 cap (exceeds ceiling by **55%–350%**) | **NOT FEASIBLE** |
| **2. Electrical / Chemistry Compatibility** | Parallel or switched pack must match BEMAC's `24S` Toshiba SCiB LTO voltage curve (`55.2 V` nom., `~64.8 V` full, `325 A` fuse) | Standard `13S` `48 V` Li-ion (`54.6 V` max) has incompatible voltage/chemistry; direct paralleling causes dangerous surge currents and BMS trip | **UNSAFE / INCOMPATIBLE** |
| **3. Vehicle Mass & Underseat Space** | Second traction bank + enclosure + heavy cabling adds **`+25 to +45 kg`** and requires major compartment modification | BEMAC underseat bay is already filled by the 4× Toshiba SCiB factory pack; study rule is **strictly non-invasive** (zero structural modification) | **NOT FEASIBLE** |
| **4. OEM Safety & LTO Compliance** | Cutting into BEMAC's `325 A` main traction bus to insert manual switching voids OEM safety interlocks and risks LTO rejection | Beta requires **zero factory harness cuts** and signed Manila Motorpool property-damage waiver | **UNACCEPTABLE RISK** |

### 1B. Technical Comparison of Switching / Battery Architectures (Documented for Panel & EE Review)

| Option | How It Works | Estimated Added Cost | Engineering / Safety Verdict |
|---|---|---|---|
| **Option 1 — Future-Work Recommendation: Dedicated Small `12 V` CPE Auxiliary Backup (`7–12 Ah`)** | Isolated `12 V` LiFePO4/SLA keeps ONLY ESP32 + LTE + GPS + siren alive if traction battery dies (`~1.5–2.5 kg`) | `~₱1,200–₱2,500` (recommended for **future commercial iteration**, omitted from current build to protect remaining budget) | **Technically viable future enhancement** (safe, isolated from SCiB pack) |
| **Option 2 — Manual Break-Before-Make SPDT Transfer Switch (`1–0–2`) Between Two 48–55 V Packs** | Switches solar MPT output (`≤10 A`) or traction load (`≥100 A`) through an `OFF` center position | `₱15,500–₱45,000+` (2nd pack + DC arc-rated switchgear) | **Rejected for thesis build** (violates ₱50k cap, space, and non-invasive rules) |
| **Option 3 — Direct Parallel Connection of 48 V Li-ion onto BEMAC 55.2 V SCiB Pack** | Hard-wires dissimilar packs together | N/A | **REJECTED — ELECTRICAL HAZARD** (voltage/chemistry mismatch) |

### 1C. Remaining Alpha + Beta Budget Plan (Strict ≤₱10,000 Cap Enforcement)
With ~₱40,000 spent through DP1, all remaining Alpha + Beta hardware purchases are bounded strictly below **₱3,600** (keeping total installed project spend safely below the **₱50,000** ceiling with >₱6,400 contingency reserve):

| Remaining Item | Purpose | Est. PH Cost (PHP) |
|---|---|---|
| **YHDC `HSTS016L-100A` Split-Core DC Hall Sensor** (`2.5 V ± 0.625 V`, `Φ 16 mm`, `+5 V`) | Unified Alpha (5-turn) + BEMAC Beta (1-turn non-invasive) current sensor | **₱650 – ₱1,200** |
| **Ready-Made Factory-Crimped MC4 PV Cable Pair** (`4–6 mm²`, 2–3 m, cut in half) | Eliminates faulty hand-crimped MC4 joints permanently | **₱250 – ₱450** |
| **2 × `10×38 mm 1000 VDC` Solar PV gPV Fuse + 1P DIN Holder Sets** (`2 A` PZEM VB+, `5 A` or `6 A` DC-DC IN+; Shopee/Lazada PH) | True 1000 VDC solar fuses (widely stocked in PH, replaces unsafe glass/auto fuses!) | **₱260 – ₱400** |
| **Bootlace Ferrules (`E4012`/`E6012`) + Local Auto-Shop Copper Ring Lug Crimping (2 lugs)** | Eliminates breaker pull-outs & shunt bolt loose strands (no heavy crimper bought!) | **₱150 – ₱450** |
| **1 × TOMZN 2P `16 A` / `20 A` DC MCB (`250–500 VDC`) + optional `XT90-S` anti-spark plug** | Dedicated safe 48 V bench battery ON/OFF switch (stops WAGO inrush sparks permanently!) | **₱160 – ₱400** |
| **Minor Alpha/Beta Hardware** (PG cable glands, M3/M4 sense lugs, spare rubber pads, optional ₱80 3-ph bridge if VAWT tested) | Clean weatherproofing & non-invasive BEMAC mounting | **₱350 – ₱600** |
| **Optional 5 V Fused USB Port** *(ONLY if adviser/panel mandates physical install)* | Driver phone charging off 12 V rail (`0` if kept feasibility-only) | **₱0 (or ₱250)** |
| **TOTAL REMAINING HARDWARE SPEND** | **Alpha Completion + BEMAC Beta Ready** | **~₱1,860 – ₱3,950** *(well under ₱10,000 remaining!)* |

*(BOM Presentation Note for Chapter 3 / Appendix: Present the **Final Installed Solar-First Production System BOM** cleanly separated from **Retired R&D / Standalone Empirical Evaluation Items** such as the retired ACS758 breakout and standalone VAWT test unit, so total installed system cost stays transparent, honest, and cleanly below ₱50,000.)*

---

## 2. Optional 5 V USB Phone / Device Charging Port Feasibility
*(Addresses: Sir Lorico — `[OPTIONAL / TO BE CONFIRMED]`)*

* **Intended Use:** Driver convenience (keeping the driver's phone running the SOLAIR web app charged during long Manila shifts).
* **Safe Electrical Implementation (if approved by adviser/EE):**
  * Tap **after** the verified fused `12 V` auxiliary rail (protected by a dedicated **`2 A` or `3 A` blade/inline fuse**), feeding a weatherproof panel-mount **12 V → 5 V / 2.4 A automotive USB buck socket** (with built-in overcurrent/short-circuit protection and rubber IP65 dust cap).
  * **Never** power a phone directly off the ESP32's `5 V` logic regulator (`HCW-M201`) — a phone surge or faulty USB cable would brown out the ESP32/SIM7600 anti-tamper controller!
* **Power Impact:** One phone charging at `5 V × 1.5 A ≈ 7.5 W` draws `~0.65 A` from the 12 V rail (`~7.5 Wh/hr`), negligible relative to `400 Wp` daytime solar input (`~150–280 W` real Manila harvest) and well within the `4,416 Wh` BEMAC pack.
* **Recommendation:** Safe, low-cost (`~₱150–₱250`), electrically isolated from ESP32 logic, and easy to include as an **optional driver utility port** once confirmed by the panel/adviser.

---

## 3. BEMAC 68VM Battery Compatibility & Vehicle Load Evaluation
*(Addresses: Sir Racusa — battery type/compatibility & e-trike rooftop/load safety)*

### 3A. Battery Chemistry & Charging Compatibility (Alpha Pack vs. BEMAC 68VM Traction Pack)
* **Alpha Prototype Pack (Off-Vehicle Bench Only):** 13S Lithium-Ion `48 V` nominal / `10 Ah` (`480 Wh`), `54.6 V` max charge ceiling, `20 A` BMS. **MPT-7210A bench settings:** `Vmp 39.38 V`, `54.60 V` ceiling, `2.00 A` cap.
* **BEMAC 68VM Traction Pack (Manila Motorpool Verified):** 4 × Toshiba SCiB `27.6 V / 40 Ah / 1,104 Wh` (12S Lithium Titanate Oxide — **LTO** chemistry) wired in **2S2P** = **`55.2 V` nominal / `80 Ah` (`4,416 Wh`)**, protected by a `DC 96 V / 325 A` main fuse and `SU80CB-5318` main contactor.
* **Critical Compatibility Rules:**
  1. **Chemistry & Voltage Ceiling:** 24S Toshiba SCiB LTO cells have a nominal voltage of `2.3 V/cell` (`55.2 V`) and typical full charge voltage around `~2.7 V/cell` (`~64.8 V` — exact OEM BMS cutoff **must be verified with BEMAC/Manila Motorpool technician & EE before any live BEMAC charging connection!**).
  2. **Why Stock Dashboard Bars Mislead (Sir Cansino's Row 15):** Both Li-ion and LTO batteries exhibit a relatively flat voltage plateau across mid-to-low SOC and sag sharply near empty; a simple voltage-threshold bar display can still show **2 bars** shortly before cutoff. SOLAIR addresses this via **signed coulomb-counting (`Q0 + ∫ I dt`)** with explicit `warning` (`≤25%`) and `critical` (`≤15%`) alerts — validated against actual discharge endpoints (SOP 4.4) with optional `dashboard_bars_observed` logging.
  3. **No BMS/VCU Bypass & Prior Local BEMAC Risk Evidence (TSU Correspondence):** MPT-7210A boost output (`72 V` max capable) MUST NEVER connect directly to the BEMAC traction pack bypassing the OEM BMS/interlock or without verified technician charge-ceiling & charge-while-parked/driving approval. Notably, archived correspondence from Tarlac State University's BEMAC 68VM solar-charger team (Engr. Leo P. Piao, archived in `docs/thesis-operations/research-handoff/evidence/Performance-Evaluation-of-ETrike-FinalPaper.docx (1).md`) reported trickle charging at `60 V` / `< 5 A` (`83.33%–93.42%` converter efficiency, `112–142 Wh/hr` standstill) and explicitly warned that long-term solar-charger integration may cause interference with the EV control board (found defective after 3 years of use) — strongly reinforcing SOLTRIKE's low-current fusing, electrical isolation, and supervised Beta safety boundary.

### 3B. Rooftop & Vehicle Payload Loading Estimate (Solar-First Build — VAWT Removed!)
* **BEMAC 68VM Capacity:** Net curb weight = `530 kg`; Gross vehicle weight = `915 kg` → **Available Payload = `385 kg`** (driver + 6 passengers + cargo).
* **Estimated Solar-First Roof Retrofit Mass (To be confirmed on physical scale before LTO):**
  * 2 × 200 W monocrystalline panels (`1,320 × 670 × 30 mm`, `10 kg` each): **`20.0 kg`**
  * 3 × 4040 T-slot aluminum rails + 4 × stainless/aluminum non-invasive perimeter clamps + rubber isolation pads + M8 hardware: **`~7.0 – 9.0 kg`**
  * 3 × IP65 enclosures (CPE, Power, Main Fuse) + MPT-7210A + breakers + 12/10 AWG wiring/conduit: **`~4.0 – 6.0 kg`**
  * **Estimated Total Solar-First Assembly Mass:** **`~31 – 35 kg`** (**`< 9.5%`** of the `385 kg` payload margin — and removes both the VAWT mass and its previous `+26 mm` roof overhang and aerodynamic drag!).
  * **Roof Footprint Margin:** Panels occupy `1,320 (W) × 1,340 (L) mm` centered inside the verified `1,385 (W) × 2,134 (L) mm` usable canopy, leaving **`~794 mm` of rear canopy clearance** for low-profile IP65 boxes.

---

## 4. Anti-Tamper Detection vs. Mechanical Locking Boundary
*(Addresses: Sir Racusa — "Clarify anti-tamper versus mechanical locking")*

* **What SOLAIR Anti-Tamper DOES:** Electronic **detection, local deterrence, and remote alerting** — specifically:
  1. Enclosure lid-opening reed/limit switch (`LID_PIN`) and optional mount-tamper switch;
  2. Edge-computed 6-axis IMU (`MPU-6050`/`MPU-6500`) vibration/tilt/shock classification with `200 ms` hold window;
  3. Local `12 V` siren activation (`5 s` bounded timer, reset-safe OFF default);
  4. Real-time IoT alert logging (`DISARMED` / `ARMED` / `TRIGGERED` FSM) with GPS coordinates and timestamped operator/driver notifications in the SOLAIR web app.
* **What SOLAIR Anti-Tamper DOES NOT Claim:** It is **not** a mechanical steering lock, wheel immobilizer, or drivetrain cutoff. Physical immobilization remains the vehicle's OEM key/ignition lock and driver mechanical locks; SOLAIR provides rapid electronic tamper detection and localization without intruding on BEMAC's safety-critical propulsion/braking circuits.

---

## 5. Licensed Electrical Engineer (EE) Consultation Checklist
*(Addresses: Sir Teña & Sir Lorico — "Consult EE on solar" & switching/battery review)*

Bring this 1-page checklist + `BEMAC_68VM_ELECTRICAL_SYSTEM_ARCHITECTURE.png` to your licensed REE/PEE consultation and record their signed remarks for Chapter 3/4:
1. **Solar Array & Protection:** Confirm `2 × 200 W` series string (`Voc ≈ 42–48 V`, `Isc ≈ 10–11 A`), `DC 500 V / 16 A` 2-pole TOMZN PV breaker, `CNLONQ` DC isolator, `12 AWG / 10 AWG` PV cable sizing (`< 3%` voltage drop), and bootlace ferrule / copper ring lug terminations.
2. **Branch Fusing (`1000 VDC` Solar gPV):** Confirm `10×38 mm 1000 VDC` gPV solar fuses + 1P DIN holders (`5 A` or `6 A` on the `48–60 V → 12 V` DC-DC converter `IN+`; `2 A` on the PZEM-017 `VB+` sense tap).
3. **BEMAC Traction Pack Interface & EV Control-Board Risk:** Review Toshiba SCiB `55.2 V / 80 Ah` charge ceiling, BMS/contactor rules, the `10 mm` hex busbar fastener note (verify actual M6 vs. M8 thread before lug selection), TSU Engr. Piao's reported 3-year EV control-board interference caution, and whether Beta connects to the BEMAC pack or operates on an isolated battery bank during vehicle trials.
4. **Current Sensor & Galvanic Isolation:** Confirm **`YHDC HSTS016L-100A`** (`2.5 V ± 0.625 V`, `Φ 16 mm` hinged split-core DC/AC Hall clamp, `+5 V` supply, `Yellow Vout` → existing `2 × 10 kΩ` divider + `104` cap → `ADS1115 A1`) keeping ESP32 logic ground 100% isolated from traction return (`5 turns` of 12 AWG in Alpha = `31.25 mV/A`; `1 turn` non-invasive clip on BEMAC cable in Beta = `6.25 mV/A`, linear to `±150 A`).
5. **Backup Battery & Switching:** Record EE sign-off confirming that a 2nd traction pack + heavy DC transfer switch is **non-feasible** under BEMAC's chemistry/space limits and the ₱50,000 thesis budget cap (retaining an isolated 12 V CPE auxiliary pack strictly as a future-work recommendation).

---

## 6. Materials, Specifications & Traceable Source Reference Table
*(Addresses: Sir Teña — "Add source link of materials requirement")*

| Subsystem | Component / Model | Key Rating / Spec | Reference Datasheet / Local PH Source Category |
|---|---|---|---|
| **Solar Harvesting** | 2 × 200 W Monocrystalline PV Panels (series) | `1,320 × 670 × 30 mm`, `10 kg` ea., `Vmp ~19.7 V` (`39.38 V` series) | Manufacturer PV spec sheet (Appendix BOM) + PH Solar Shop (Shopee/Lazada) |
| **Solar MPPT** | MPT-7210A Boost MPPT Solar Charge Controller | Input `12–60 VDC`, Output `15–90 VDC` (set `54.6 V / 2.0 A` Alpha), Max `10 A` | MPT-7210A English user manual (`docs/DP1_ELECTRICAL_AUDIT_2026-10-24.md`) |
| **PV Protection** | TOMZN 2P DC MCB (`16 A`, `500 VDC`) + CNLONQ DC Isolator | Non-polarized DC arc-chute isolation; `4–6 mm²` factory MC4 leads | TOMZN DZ47-63Z / TOB1Z-63 DC MCB datasheet; PH solar supply |
| **DC Metering** | Peacefair PZEM-017 + `50 A / 75 mV` FL-2 Shunt + RS485 TTL | `0.05–300 VDC`, `0.02–50 A`, Modbus-RTU `9600-8N2` | Peacefair PZEM-017 official manual (`protocol.h` verified) |
| **Net Battery Current** | **`YHDC HSTS016L-100A`** Hinged Split-Core DC/AC Hall Sensor (`Φ 16 mm` window, 4-core shielded cable) | `+5 V ±5%` (`<15 mA`), `2.500 V ± 0.625 V` out, linear to `±150 A`, `1%` acc.; existing `2×10 kΩ` → `ADS1115 A1` *(5-turn Alpha / 1-turn Beta; replaces retired ACS758)* | YHDC official `HSTS016L` datasheet (`yhdc.com` / `poweruc.com`) |
| **ADC & Edge MCU** | ESP32 DevKit (`ESP32-WROOM-32`) + ADS1115 16-bit I2C ADC | Dual-core 240 MHz, Wi-Fi/UART/I2C; ADS1115 `±4.096 V` (`0.125 mV/LSB`) | Espressif ESP32 datasheet (`espressif.com`); TI `ADS1115` datasheet (`ti.com`) |
| **Anti-Tamper** | MPU-6050 / MPU-6500 6-axis IMU + NC Reed/Limit Switch + 12 V Siren + MOSFET/Relay Driver | I2C `0x68`; `200 ms` sustained motion hold; `5 s` hardware-timer cutoff | InvenSense MPU-6050/6500 register map (`invensense.tdk.com`) |
| **IoT & GPS** | SIMCom A7670E / SIM7600 LTE Cat-1 Module + NEO-6M/8M GPS | PPP + ESP32 mbedTLS HTTPS TLS 1.2 + NTP/HTTP Date UTC sync; NMEA GPS | SIMCom A76XX AT Command Manual; u-blox NEO-6/M8 datasheet |
| **Power Regulation & Fuses** | Isolated `48–72 V → 12 V` DC-DC + `HCW-M201` (`12 V → 5 V`) + `10×38 mm 1000 VDC` gPV Solar Fuses + 1P DIN Holders | True 1000 VDC solar branch protection (`2 A` PZEM VB+, `5 A`/`6 A` DC-DC IN+) | IEC 60269-6 gPV `10×38 mm 1000 VDC` solar fuse specs; Shopee/Lazada PH solar shops |
| **Enclosures & Rack** | IP65 ABS Boxes (`255×200×120` ×2, `150×150×70`) + PG Cable Glands + `4040` T-Slot Aluminum Rails + Custom Rubber-Lined Clamps (All-in-One Body) | IEC 60529 IP65 rated enclosures; `70–73 mm` molded canopy lip (no factory bolts); local welding-shop J-clamp or DIY M8 sandwich clamp (Guide 7) | Local PH hardware / welding shops / industrial enclosure suppliers |
| **Optional VAWT (Empirical)** | Standalone 3-Phase Micro-VAWT (`~840 × 590 mm`) | Evaluated offline only; omitted from BEMAC canopy | Seller listing + standalone bench triage sheet (`04_vawt_standalone_multimeter_triage.png`) |
| **Target E-Trike** | BEMAC 68VM Electric Tricycle (Manila Motorpool) | `3,300×1,440×1,820 mm`, `5 kW` AC motor, `55.2 V / 80 Ah` Toshiba SCiB | BEMAC 68VM specification sheet (`before.pdf` Appendix F) & Toshiba SCiB datasheet |

---

## 7. Internal Study Self-Check Consistency Matrix
*(Addresses: Sir Teña — "Conduct a self-check of the study")*

Use this final verification gate before locking Chapters 1–3 and submitting for Beta / Final Defense:

- [ ] **Title ↔ Scope Alignment:** Selected final thesis title explicitly states solar-first harvesting, empirical/standalone wind feasibility, predictive battery depletion (SOC/TTE), edge anti-tamper IoT, and **Manila City** only.
- [ ] **Location Consistency (Zero Malabon Leftovers):** All 8 audited baseline PDF pages (`18, 28, 34, 35, 40, 50, 80, 113`), interview denominators (16 Manila BEMAC drivers + Manila key informant), app map defaults, and user manual reference **Manila City / BEMAC** only.
- [ ] **Diagrams ↔ Hardware Parity:** Block diagram, electrical schematic, mechanical roof layout, process flowchart (`00: DISARMED` fixed, orthogonal arrows), research flowchart, and conceptual framework all agree on: solar-only roof mount, standalone VAWT evaluation, exact current-sensor model & ESP32 pins, and IP65 boxes.
- [ ] **SOP 1–4 ↔ Instruments & App Parity:** Every metric in SOP 4.1–4.5 maps 1:1 to a live exported table/metric in `solair-platform` (4.1 Ingress logs, 4.2 Solar/Wind/Battery Wh, 4.3 Confusion matrix, 4.4 Frozen TTE MAE/RMSE + stock 2-bar comparison, 4.5 Clock-synced wireless latency + battery-only autonomy) and Sir Racusa/Sir Cansino's charging status & critical battery alerts.
- [ ] **Literature Recency Rule:** Every newly added Chapter 2/3 reference is published **2023 or later** (except verified original first historical sources) and has an active verifiable link/DOI.
- [ ] **Evidence Honesty Check:** Zero software fixtures, compile logs, or uncalibrated sensor readings are reported as physical hardware `PASS`. Alpha (off-vehicle 48 V) and Beta (on-vehicle BEMAC + LTO result) datasets stay strictly separated.
- [ ] **PUP Format & Print QA:** `THESIS LAYOUT` template untouched; 14-pt Arial inverted-pyramid title; figures readable at print size with zero clipped labels.
