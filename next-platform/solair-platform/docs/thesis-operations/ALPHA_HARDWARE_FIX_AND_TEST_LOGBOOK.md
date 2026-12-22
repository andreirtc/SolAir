# Alpha Hardware Quick-Fixes ("Diskarte"), Replacement Sensor Guide & SOP 4 / Wind Test Logbook

**Prepared:** 8 December 2026  
**Scope:** Practical, locally obtainable hardware fixes for every active bench issue + ready-to-fill Alpha Testing (off-vehicle 48 V prototype) and standalone Wind Turbine test logs.

---

## 1. Practical Hardware Fixes for Current Bench Pain Points

### Fix A — Solar PV MC4 → TOMZN Breaker Has No Voltage / Won't Light Up
- **Root cause likelihood:** Hand-crimped MC4 pins commonly suffer incomplete crimps, recessed pins that don't click into the housing lock, or reversed polarity.
- **Best "diskarte" fix (DO THIS):** Buy a **factory-crimped MC4 solar PV extension cable pair** (1 red + 1 black, **4 mm² / 12 AWG** or **6 mm² / 10 AWG**, male + female ends, 1–3 m locally on Shopee/Lazada/solar shops).
  1. Keep panels unplugged and cut the cable pair cleanly to length (keep BOTH factory-crimped MC4 plugs for the solar panels). Strip `~12 mm` on both cut tails.
  2. **TEST #1 (Cut Tails FIRST — before touching the breaker!):** Keep the bare red and black cut ends safely separated apart on a dry surface, plug the factory MC4s into the panels in sunlight, and probe the bare cut ends with DMM (`DCV 200`) → confirm **`+42–48 VDC`** with correct polarity. *(Proves the panels, series jumper, and MC4 cable are 100% alive before involving the breaker!)*
  3. **UNPLUG the factory MC4s** so the wires are dead/safe, land red into TOMZN `TOP IN+` and black into `TOP IN−` (inside the metal cage window, ferrules optional, breaker **OFF**), and tug-test firmly.
  4. **TEST #2 (On the Breaker):** Replug the factory MC4s and probe `TOP IN+`/`IN−` while **OFF** (`+42–48 VDC`); then with MPT-7210A disconnected, flip TOMZN **ON** and verify `BOTTOM OUT+`/`OUT−` reads the same **`+42–48 VDC`**. *(If TOP has voltage and BOTTOM reads `0 V`, the breaker itself is defective!)*

### Fix B — 12 AWG / 10 AWG Wires Pulling Out of TOMZN Breaker & CNLONQ Isolator Terminals
- **Why bare stranded wire pulls out:** Fine copper strands flatten and splay sideways under screw clamps; without a ferrule or cable strain relief, the slightest cable tug slides the strands straight out. *(Never tin stranded wire with solder for screw clamps—solder creeps and loosens over time!)*
- **Best permanent fix (cheap & fast):**
  1. Crimp **long-barrel insulated bootlace wire ferrules** onto every stranded wire entering a DIN breaker, isolator, or MPT screw terminal:
     - **12 AWG (`~3.3–4 mm²`) → `E4012` (4.0 mm², 12 mm metal barrel)**
     - **10 AWG (`~5.3–6 mm²`) → `E6012` (6.0 mm², 12 mm metal barrel)**
     - **18 AWG (`~0.75–1 mm²`) → `E1008` / `E1010` (1.0 mm²)**
     - **22 AWG (`~0.34–0.5 mm²`) → `E0508` (0.5 mm²)**
  2. **Check clamp seating:** On TOMZN/CNLONQ cage clamps, back the screw out until the metal lift-cage drops open, insert the ferrule **inside the metal window** (not behind the back plate!), and tighten firmly.
  3. **Unpowered tug test:** Pull each landed wire firmly by hand with power OFF — it must not shift at all.
  4. **Add strain relief:** Route cables through **PG cable glands** and anchor a zip-tie saddle/mount inside the box within `50–80 mm` of the breaker/isolator so external cable pulls never reach the screw terminals.

### Fix C — Thick 12 AWG / 10 AWG Wires Won't Lock Under 50 A / 75 mV PZEM Shunt Screws
- **Why it fights you:** Wrapping bare 10–12 AWG copper under a shunt bolt pushes strands out as you tighten.
- **Best permanent fix:**
  1. **Measure the shunt's big main bolt diameter** (standard 50 A / 75 mV FL-2 shunts use **M6** or **M8** bolts).
  2. Crimp **tinned copper ring terminals / SC cable lugs** onto the power wires:
     - **12 AWG + M6 bolt → `RV5.5-6` or `SC4-6`** (use `-8` if M8 bolt)
     - **10 AWG + M6 bolt → `RV5.5-6` or `SC6-6`** (use `-8` if M8 bolt)
  3. Stack properly on the big brass block: **shunt brass pad → copper ring lug flat against pad → flat washer → spring lock washer → bolt/nut**. Tighten cleanly—zero loose strands, low contact resistance.
  4. For the **two small inner sense screws (`S+`, `S−`/`VB−`)** carrying 22 AWG wires: crimp **small insulated ring or fork terminals** (`RV1.25-3` / `SV1.25-3` for M3, or `-4` for M4) so the sense wires stay tight and never touch the big main lug!

### Fix D — Choosing a Practical Replacement Current Sensor (ACS758 Retired 24 Nov 2026)
Keep the sparked ACS758 out of powered tests. Any replacement for the **net battery current channel** MUST satisfy four practical gates before buying:
1. **Real mechanical conductor fit (no forced/shaved 12 AWG!):** Either a **through-hole / pass-through Hall aperture** (your intact 12 AWG cable simply passes straight through the sensor hole—ZERO solder joint on the main battery wire!) **or** a carrier with **true M4/M5 screw posts / copper busbar studs** for ring lugs.
2. **Electrical range & polarity:** Bidirectional (`±20 A` to `±50 A` covers Alpha 20 A BMS & has resolution headroom; higher sensitivity like `60–100 mV/A` gives much cleaner readings at `0.3–5 A` than a noisy `±50 A` `40 mV/A` part!).
3. **3.3 V / ADS1115 compatibility & isolation:** Galvanically isolated Hall effect keeps battery-return ground cleanly separated from ESP32/ADS1115 logic ground. Confirm whether output is 0–5 V (needs matched divider to ADS1115) or 0–3.3 V native (even cleaner!).
4. **LOCKED Replacement Current Sensor (8 Dec 2026 — Unified Alpha + BEMAC Beta, Zero Perfboard Redesign):**
   - **Selected Part:** **`YHDC HSTS016L-100A`** Hinged Split-Core Bidirectional DC/AC Hall Current Sensor (`Φ 16 mm` window, `+5 V ±5%` supply `<15 mA`, `2.500 V ± 0.625 V` rated output, linear overload up to `±150 A`, **~₱650–₱1,200** on Shopee/Lazada overseas or AliExpress).
   - **⚠️ Buying Warning:** NEVER buy `YHDC SCT-013` (AC-only transformer — reads `0.0` on DC batteries!). Confirm listing explicitly says **DC/AC Hall effect, `+5 V` supply, `2.5 V ± 0.625 V` (4 wires: Red/Black/Yellow/White)**.
   - **Drop-In Wiring onto Existing CPE Perfboard (ZERO GPIO/Board Redesign):**
     - `Red (+5 V)` → existing `5 V` HCW sensor rail; `Black (0 V)` → existing `Logic GND`; `Yellow (Vout)` → existing `OU1` pad (upstream of your existing `2 × 10 kΩ` divider + `104` cap → `ADS1115 A1`); `White (2.5 V Ref)` → tape/heat-shrink safely.
     - At `0 A`: `OU1 = 2.50 V` → `ADS1115 A1 = 1.25 V`. Even at `+200 A` fault spike (`Vout ≤ 5.0 V`), `A1 ≤ 2.50 V` (100% safe for `3.3 V` ADS1115!).
   - **Why ONE Sensor Works Perfectly in BOTH Phases:**
     - **Alpha (12 AWG, ≤20 A):** Loop insulated 12 AWG battery negative **5 turns** through the 16 mm window → `5 × 6.25 = 31.25 mV/A` (`~8 mA/LSB` on ADS1115!).
     - **Beta (BEMAC 68VM, 5 kW / 325 A cable):** Open hinged clasp & snap **1 turn** non-invasively onto the intact thick BEMAC traction cable (`0` unbolting, `6.25 mV/A`, `~40 mA/LSB` up to `±150 A`).
   - **Zero-Lab-Equipment Calibration ("Ampere-Turns Diskarte"):** See Visual Guide 5 (`05_hsts016l_wiring_and_ampere_turns_cal.png`). Put your own **DT830B (`10A` + `COM` jacks)** in series with a safe `1–2 A` 12 V load (bench resistor or ₱40 12 V car light bulb) and loop that single insulated wire **5× turns** through the 16 mm jaw in both `(+)` and `(−)` directions (`1.50 A × 5 = ±7.50 A` exact reference!).
   - **Validation rule remains unchanged:** Keep `ACS_CALIBRATED = false` until physical zero + DT830B Ampere-turns checks pass alongside PZEM-017.

### Fix E — Easy-to-Buy PH Solar DC Fuses (`10×38 mm 1000 VDC gPV` — No Unicorn Parts!)
- Do **not** use anonymous 250 VAC glass fuses or 32 VDC automotive blade fuses on the 54.6 V battery bus — and **do NOT waste time hunting for hard-to-find axial Littelfuse parts** in PH.
- **Easiest real Shopee/Lazada PH buy (in stock everywhere, ₱130–₱200 per complete 1P set!):**
  - Search **`"10x38 1000V DC fuse holder"`** or **`"Solar DC fuse 1000V 2A 5A 6A"`** (brands like Taxnele, Risin, Geya):
    - **1 × `2 A` (or `3 A`) `10×38 mm 1000 VDC` gPV fuse + 1P holder** → for **PZEM-017 `VB+` sense tap** (`₱130–₱200`)
    - **1 × `5 A` (or `6 A`) `10×38 mm 1000 VDC` gPV fuse + 1P holder** → for **48–75 V → 12 V DC-DC converter `IN+`** (`₱130–₱200`)
  - These are true **1000 VDC** sand-filled solar fuses (far above `60 VDC`), screw right onto 12 AWG with zero soldering, and clip cleanly onto your DIN rail!

### Fix F — Stop 48 V Bench Battery WAGO Sparks Forever (Easy ON/OFF Switch!)
- **Why plugging your 48 V battery wire straight into the WAGO sparks every time:** Empty capacitors inside the `48→12 V` DC-DC converter and MPT-7210A pull an instantaneous inrush surge at `54.6 V` across the air gap, scorching WAGO copper jaws and startling you during testing.
- **Best permanent fix (Visual Guide 6: `06_48v_battery_on_off_breaker_antispark.png`):**
  1. Buy **1 × TOMZN 2-Pole (`2P`) `16 A` or `20 A` `DC 250V/500V` MCB** (**₱160–₱250** on Shopee/Lazada PH).
  2. Wire it directly in series between your `48 V` battery (`+` after `15 A` fuse, and `−`) and WAGOs `W1` / `W2`. Leave all WAGO levers clamped permanently!
  3. Now turning your entire 48 V bench ON or OFF is a **single safe toggle flip** inside a real DC magnetic arc-chute (isolates both `+` and `−` together, zero exposed copper, zero WAGO sparks!). *(Never use a 12 V automotive toggle switch on 54.6 V DC — DC arcs weld 12 V switches shut!)*
  4. **Optional bonus for carrying the pack (`₱90–₱150/pair`):** Put an **`XT90-S` anti-spark connector** (yellow plug with green pre-charge tip) on the battery pack lead — still flip the 2P breaker OFF before unplugging!

---

## 2. Wind Turbine (VAWT) 5-Step Standalone Triage & Empirical Log Sheet

**Safety hold:** Keep the 48 V battery and CPE **completely disconnected** during standalone VAWT checks. Use your DT830B/DT831 multimeter.

| Step | Meter Setting & Setup | What to Do | Healthy / Expected | Fault / Stop Meaning | Recorded Observation |
|---|---|---|---|---|---|
| **1. Mechanical** | Unpowered, disconnected | Spin rotor by hand | Smooth rotation, mild even magnetic cogging, no scraping, intact wires | Binding, rubbing, cracked hub/shaft, nicked lead insulation | `[Record]` |
| **2. Stator Ω & Isolation (0 RPM — NO spin needed!)** | **`Ω 200`** (lowest scale — touch probes together first to confirm `~0.3–0.8 Ω`!), controller disconnected | Firmly probe clean bare metal on `A–B`, `B–C`, `C–A`, and each lead to metal frame; if `1 .` (open), also test `20k Ω` and Diode (`→|`) both ways | All 3 pairs low & equal (e.g., `0.5–15 Ω`); lead-to-frame = `1 .` (open) | **`1 .` (open) on `200 Ω` = broken internal wire/stator/slip-ring (spinning faster CANNOT fix an open circuit!)**; `00.0` on `20k Ω` just means dial was too high! | `Probes shorted: ___ Ω` / `A-B: ___` / `B-C: ___` / `C-A: ___` |
| **3. No-Load 3-Phase AC (Hand / Drill Spin — NO fan needed!)** | **`ACV 200 V`**, controller disconnected | Clip/twist probes onto `A` & `B`, then spin rotor briskly by hand (or gently turn top shaft nut with your power drill at low/medium speed — keep hands/wires clear!) | Balanced AC volts jumping smoothly (`~1–10+ VAC`) across all 3 pairs | `00.0 VAC` even with brisk spin + `1 .` on `200 Ω` = confirmed dead/open generator (seller "spin fast" claim disproved!) | `A-B: ___ V` / `B-C: ___ V` / `C-A: ___ V` |
| **4. Controller Isolation** | `DCV 20` / `200`, 3 phases → controller, **NO 48 V battery** | Spin rotor by hand/drill and check controller DC `+`/`−` | Rising DC output without rotor locking | `0 VDC` or hard braking lock = controller needs battery-sense wake or has shorted MOSFET/rectifier → test with cheap ₱80 standalone 3-phase bridge rectifier (`SQL`/`KBPC`) | `DC out: ___ V` / Braking? `Y/N` |
| **5. Empirical Bench / Natural-Wind Check (No Anemometer Required)** | `DCV` + known resistor load (`R Ω`) | Measure loaded `V` under outdoor breeze or known drill RPM (or document open-circuit hardware failure if Step 2–3 failed), compute `P = V²/R` | Real loaded watts (or documented unit failure / cut-in wind limit) | Low/near-zero output or high cut-in speed in urban Manila wind → **valid empirical negative/limited finding for Chapter 4!** | `Condition: ___` / `V: ___ V` / `R: ___ Ω` / `P: ___ W` |

---

## 3. Compact SOP 4 Alpha Acceptance Logbook (Off-Vehicle 48 V Prototype)

Enter every completed run directly into the SOLAIR app's **CPE Lab → Research / SOP 4** forms so JSON/CSV exports back up Chapter 4.

### Gate 0 — Pre-Alpha CPE Readiness (Must Pass First)
- [ ] `/off-fix/mem` firmware (`2.0.20`) uploaded via USB; GPIO26/27 verified `~0 V` when `DISARMED` and `~3.3 V` during 5 s test before 12 V siren reconnected.
- [ ] Permanent HTTPS backend live (Railway + Supabase) and ESP32 LTE delivers fresh `transport=lte` rows with USB forwarding OFF (zero TLS `-32512` OOM).
- [ ] Replacement current sensor + ADS1115 pass zero + known-current reference checks; PZEM-017 replies cleanly & matches DMM bus voltage.
- [ ] Actual CPE 12 V/5 V power draw measured (`Idle W = ___`, `Alarm W = ___`) to replace the `5 V × 2 A` assumption.

### Protocol 4.1 — Weatherproofing (Limited Dust / Water Exposure — IEC 60529 Reference)
- Box IDs & glands inspected: `CPE (255×200×120)`, `Power (255×200×120)`, `Main Fuse (150×150×70)`
- Exposure test method, duration, spray/dust setup & power-off isolation: `[Record]`
- Interior dry/clean check & post-exposure rail/telemetry pass: `[PASS / FAIL + notes]`

### Protocol 4.2 — Daylight Solar Harvesting (+ Wind Empirical Summary)
- Saved MPT-7210A settings verified: `Vmp 39.38 V`, `Ceiling 54.6 V`, `Cap 2.00 A`, `10 Ah`, `Timer OFF`
- Date / Location (Manila) / Weather / Start–End Time: `[Record]`
- Start Pack V / End Pack V / MPT Output Wh / PZEM Wh / Net Battery Wh / Max Temp: `[Record]`
- Wind standalone finding summary attached (from Section 2 above): `[Record]`

### Protocol 4.3 — Edge Anti-Tamper Classification (Confusion Matrix)
- Mounting state: Rigid perfboard/IMU in mounted box; lid switch enabled (`mount switch: enabled / lid-only`)
- Calibration trial set (used ONLY to set `MOTION_DELTA_MPS2` / `MOTION_GYRO_RAD_S`): `[Record values]`
- **Held-out Evaluation Trial Set** (minimum 10 normal + 10 deliberate tamper trials, fixed thresholds):
  - `TP = ___` | `FN = ___` | `TN = ___` | `FP = ___`
  - `Accuracy = (TP+TN)/N` | `Precision = TP/(TP+FP)` | `Recall = TP/(TP+FN)` | `F1 = ___`
  - Physical 12 V siren activation & app event receipt verified: `[Record]`

### Protocol 4.4 — Predictive Battery Depletion Forecasting (MAE & RMSE)
- Explicit SOC Reference recorded in app: `Capacity = 10 Ah`, `Initial SOC = ___%`, `Basis = ___`, `Reserve = ___%`
- Controlled discharge runs with frozen server TTE predictions (`POST /api/research/:id/predictions`) paired with actual observed reserve endpoint (`min`):
  - Run IDs / Prediction pairs (`n = ___`) / `MAE = ___ min` / `RMSE = ___ min`

### Protocol 4.5 — IoT & Power Resilience (Latency & USB-Free Autonomy)
- **USB-Free Autonomous Uptime:** Battery-only, USB physically unplugged; Start UTC `___` → End UTC `___` → Observed Uptime `___ h ___ m` (Stop reason: `___`; Resets: `___`).
- **End-to-End Alert Latency (30 events):** Clock basis `___`; Send-to-Server `Median = ___ ms`, `p95 = ___ ms`, `Max = ___ ms`, `Failed/Dropped = ___ / 30` (+ SMS if retained by panel).
- **Network Outage Recovery:** Disconnect/restore test duration `___ s`; recovery verified with zero lost event identity: `[PASS / FAIL]`.
