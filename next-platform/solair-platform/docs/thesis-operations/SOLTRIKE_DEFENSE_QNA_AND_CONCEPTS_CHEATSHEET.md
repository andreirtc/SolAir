# SOLTRIKE — Bilingual Defense Cheat Sheet (Natural Tagalog + Plain English)

**Official Thesis Title:** *SOLTRIKE: Solar Energy Harvesting with Predictive Battery Analytics and Edge-Computed Anti-Tamper IoT Monitoring for Manila Commuter E-Trikes*  
**Beneficiaries:** 16 Manila BEMAC 68VM e-trike drivers, Manila Central TODA operators, and Manila City Motorpool / commuters.

> **30-Second Elevator Pitch (What We Are Presenting):**  
> *"We built SOLTRIKE for Manila BEMAC e-trike drivers, TODA operators, and the Motorpool. Because the stock 2-bar battery gauge leaves drivers stranded, our live platform uses solar and battery current sensors to predict real remaining operating minutes, classifies tampering locally on the ESP32, and exports clean CSV datasets so we can grade accuracy (MAE, RMSE, Confusion Matrix) and add lightweight Machine Learning refinement once Alpha and Beta field runs are collected."*

---

## 1. Where Do the Numbers for Every Formula Come From?

You do **not** invent or solve these by hand—they come straight from your **sensors and CPE Lab test runs**, and the **SOLTRIKE app computes them automatically**:

| Formula / Metric | Where the Inputs Come From | Who Calculates It |
| :--- | :--- | :--- |
| **Coulomb Counting (`SOC %`)** | • **Starting Charge (`Q₀`):** Known full battery capacity entered once after a full charge (48 V Alpha pack or 80 Ah BEMAC pack).<br>• **Live Current (`+A` / `−A`):** Read automatically every 2 s by the **YHDC HSTS016L-100A clamp sensor → ADS1115 → ESP32**. | **SOLTRIKE Backend** (automatic, live) |
| **Time-to-Empty (`TTE`)** | • **Remaining Usable Ah:** Comes straight from Coulomb Counting above (above safety reserve).<br>• **Live Drain Rate (`A`):** Live negative current (`−A`) right now from the **HSTS016L-100A** clamp sensor. | **SOLTRIKE Backend** (automatic, live) |
| **MAE & RMSE** *(grades TTE)* | Collected during **SOP 4.4 battery discharge tests** in CPE Lab:<br>1. Click **Freeze Forecast** before starting → saves **Predicted minutes**.<br>2. Run battery down to reserve → log **Actual elapsed minutes**.<br>3. Repeat across trials → compare `Predicted − Actual` in minutes. | **CPE Lab / Exported CSV** |
| **Confusion Matrix** *(grades Anti-Tamper)* | Collected during **SOP 4.3 security tests** in CPE Lab:<br>1. Arm ESP32 and run **Normal trials** (e.g., 20 brief bumps/traffic shakes) → count quiet (**TN**) vs. false alarm (**FP**).<br>2. Run **Tamper trials** (e.g., 20 real shakes/prying/lid opens) → count caught (**TP**) vs. missed (**FN**). | **CPE Lab / Exported CSV** |

---

## 2. Analytics & Terms Guide — Labeled Natural Tagalog + Plain English

*(Every concept gives **Natural Tagalog first** to make it effortless to understand, followed by the **Plain English version** you can say directly to the panel!)*

---

### A. Coulomb Counting (`Q(t) = Q₀ + ∫ I(t) dt`)
- **[NATURAL TAGALOG — Para Madaling Ma-gets]**  
  Simpleng **pagbibilang ito ng totoong kuryente na pumapasok at lumalabas sa battery**—hindi lang hula sa boltahe (voltage). Nagsisimula sa alam nating laman ng battery (`Q₀`), tapos **dinadagdagan** kapag nagcha-charge (`+`) at **binabawasan** kapag umaandar (`−`). *Physics formula* ito na ginawang live code; hindi binago ang math, kundi nilagyan ng safety rules para hindi manghula kapag may sira o naputol na sensor.  
  *Halimbawa / Scenario:* Parang **wallet na may ₱1,000**. Ang stock 2-bar gauge ng BEMAC ay parang pagtingin lang sa kapal ng wallet—mukhang puno pa pero biglang ubos na pala! Sa Coulomb Counting, nakalista bawat piso: `+₱100` galing solar, `−₱300` sa biyahe, kaya sigurado kang **₱800** talaga ang natitira.
- **[PLAIN ENGLISH — Ready to Say to Panel]**  
  **Coulomb Counting** is a **physics-based integration formula** implemented as a live server algorithm that tracks real battery charge by starting from a known full capacity (`Q₀`), adding Amp-hours during charging (`+I`), and subtracting Amp-hours during driving (`−I`). Unlike voltage-only bars that freeze at 2 bars right before cutoff, it works like a **flow meter on a water tank**—and our code adds guardrails so it never guesses from voltage alone or extrapolates across sensor disconnects.

---

### B. Time-to-Empty (`TTE`) Forecast
- **[NATURAL TAGALOG — Para Madaling Ma-gets]**  
  Ito ang **tantiya kung ilang minuto na lang ang itatagal ng battery** bago bumagsak sa safety reserve. Dini-divide lang nito ang **natitirang usable charge** sa **lakas ng konsumo ngayon**. Kapag nagcha-charge ang e-trike, hindi ito nagbibigay ng pekeng countdown—nagpapalit ito sa **"Charging Status"**.  
  *Halimbawa / Scenario:* Kung may **10 Ah** pang natitira at **5 A** ang lakas ng gamit ngayon, `10 ÷ 5 = 2 oras` (**120 minuto**) na lang. Bago mag-test (SOP 4.4), fini-freeze natin yung hulang minuto tapos ioorasan ang totoong oras para maikumpara.
- **[PLAIN ENGLISH — Ready to Say to Panel]**  
  **Time-to-Empty (TTE)** is a **live predictive formula** (`Remaining Usable Ah ÷ Active Discharge Current × 60`) that tells drivers how many operating minutes remain before hitting reserve cutoff—just like a vehicle's *"Minutes Remaining"* display. While charging, SOLTRIKE switches to **Charging Status** instead of a fake countdown; during SOP 4.4 testing, we **freeze** the starting prediction and compare it against actual elapsed minutes.

---

### C. MAE & RMSE (Error in Minutes)
- **[NATURAL TAGALOG — Para Madaling Ma-gets]**  
  Pareho itong **pang-grade kung gaano kalayo ang hula nating minuto (TTE) kumpara sa totoong oras**:
  - **MAE** = ang **karaniwang (average) sablay** sa lahat ng tests.
  - **RMSE** = **mas binibigatan ang malalaking sablay** (ini-square muna ang error) para hindi matago kung may isang test na malaki ang palya.  
  *Halimbawa / Scenario:* Sa 3 tests na may sablay na **2 min**, **3 min**, at **10 min**: **MAE = 5.0 min** (average miss), pero **RMSE = 6.1 min** (mas mataas dahil nakita yung isang 10-min miss). Importante pareho para hindi ma-stranded ang driver sa isang biglang malaking sablay.
- **[PLAIN ENGLISH — Ready to Say to Panel]**  
  **MAE (Mean Absolute Error)** and **RMSE (Root Mean Square Error)** are standard **statistical evaluation formulas** (used in engineering and Machine Learning) that grade our TTE forecast error in **minutes**. MAE reports the typical average miss, while RMSE squares errors before averaging so a single dangerous large miss cannot hide behind small ones—for example, misses of 2, 3, and 10 minutes give **MAE = 5.0 min** and **RMSE = 6.1 min**.

---

### D. 3-State Anti-Tamper & Why `200 ms` (`0.2 s`) — Not `1–2 s`?
- **[NATURAL TAGALOG — Para Madaling Ma-gets]**  
  May tatlong malinaw na estado sa ESP32: **(1) `DISARMED`** — gamit ng driver, laging 0 V patay ang siren; **(2) `ARMED`** — naka-park at nagbabantay sa takip (`KW11`) at vibration (`MPU6500`); **(3) `TRIGGERED`** — tutunog ang 5-second local siren kahit walang internet at magpapadala ng GPS alert sa app.  
  **Bakit `200 ms` (`0.2 segundo`) at hindi `1` o `2 segundo`?**  
  - Ang mabilis na **dumaan na jeepney o aksidenteng sagi** ay tumatagal lang ng **0.01–0.08 segundo**—kaya sapat ang `0.2 s` para hindi mag-false alarm.  
  - Pero ang **totoong magnanakaw** na pumupwersa ng battery cover o humihila ng wire ay gumagalaw nang mabilis na **0.3–0.8 segundo** (*hila → tigil → hila*). Kung ginawa nating **1–2 tuloy-tuloy na segundo**, magre-reset lang yung timer sa bawat tigil at **makakalusot ang nakaw**!  
  *Halimbawa / Scenario:* Dumaan ang truck (`0.05 s`) → tahimik lang. May pilit na yumugyog o bumukas ng kahon (`≥0.2 s`) → **ALARM TRIGGERED agad!**
- **[PLAIN ENGLISH — Ready to Say to Panel]**  
  Our ESP32 runs a deterministic **3-state offline edge flow**: `DISARMED` (siren preloaded to 0 V safe), `ARMED` (monitoring the `MPU6500` IMU and `KW11` lid switch), and `TRIGGERED` (5-second local siren + priority LTE GPS alert).  
  **Why `200 ms` (`0.2 s`) instead of `1–2 seconds`?** It is the engineering sweet spot: passing traffic or accidental bumps create brief **10–80 ms** spikes that `200 ms` rejects, whereas real thieves pry or yank covers in short **300–800 ms** bursts—waiting a full 1–2 continuous seconds would cause missed detections (False Negatives). It is also a tunable firmware threshold validated via our Confusion Matrix.

---

### E. Confusion Matrix (`TP, TN, FP, FN, Accuracy, Precision, Recall, F1`)
- **[NATURAL TAGALOG — Para Madaling Ma-gets]**  
  Simpleng **4-na-kahon na scorecard** para sukatin kung gaano kagaling manghuli ng nakaw ang anti-tamper nang walang false alarm: **TP** = totoong nakaw na nahuli; **TN** = normal na yugyog na tahimik lang; **FP** = false alarm; **FN** = totoong nakaw na nakalusot. Mula rito kinukuha ang **Accuracy** (kabuuang tama), **Precision** (pag tumunog, gaano ka-sigurado na totoong nakaw?), **Recall** (ilang % ng totoong nakaw ang nahuli?), at **F1-Score** (balanse ng dalawa).  
  *Halimbawa / Scenario:* Sa testing, gagawa ng 20 normal bumps at 20 tamper tests tapos bibilangin kung ilan ang pumasok sa bawat kahon.
- **[PLAIN ENGLISH — Ready to Say to Panel]**  
  A **Confusion Matrix** is a 4-cell classification scorecard from held-out Normal vs. Tamper bench trials: **TP** (real tamper caught), **TN** (normal bump ignored), **FP** (false alarm), and **FN** (missed tamper). From those four counts we compute **Accuracy**, **Precision** (how trustworthy alerts are), **Recall** (percentage of real tampers caught), and **F1-Score** (harmonic balance of Precision and Recall).

---

### F. Honest Connection to Machine Learning (ML)
- **[NATURAL TAGALOG — Para Madaling Ma-gets]**  
  Sa ngayon, **physics formulas (Coulomb Counting + TTE) at ESP32 edge rules** ang gumagana nang live—sadya ito para ligtas at tumpak mula Day 1 kahit wala pang lumang dataset. Built-in na rin sa CPE Lab ang 1-click **CSV exporter** (voltage, current, solar Wh, vibration, oras, at totoong TTE). Kapag nakaipon na tayo ng Alpha at Beta CSVs, puwedeng mag-train ng **lightweight ML regression** (Linear Regression o Random Forest) para mas bumaba pa ang error (MAE/RMSE) sa rush-hour traffic ng Maynila, habang backup pa rin ang physics formula!  
  *Halimbawa / Scenario:* Pantay ang turing ng physics formula, pero natututo ang ML sa totoong traffic at bigat ng pasahero sa Maynila gamit ang exported CSVs natin.
- **[PLAIN ENGLISH — Ready to Say to Panel]**  
  Today, SOLTRIKE deliberately runs a **physics-based baseline** (Coulomb SOC + TTE) and deterministic **ESP32 edge classification** so the platform is safe and trustworthy from day one with zero training data—paired with a built-in **1-click ground-truth CSV pipeline** inside CPE Lab. Once Alpha and Beta CSV datasets are gathered, a **lightweight supervised regression model** (Linear Regression or Random Forest) can learn residual Manila traffic and load effects to reduce TTE MAE/RMSE further while keeping the physics model as a guaranteed safe fallback.

---

### G. DIP Connection, Why Sensors Beat Camera AI (`3.98` vs. `2.45`), `SVM` Clarification & Chapter 3 Targets
- **[NATURAL TAGALOG — Para Madaling Ma-gets]**  
  Kahit walang camera ang SOLTRIKE, **eksaktong kapareho ng 4 na hakbang sa Digital Image Processing (DIP)** ang proseso natin: *(1) Acquire data → (2) Preprocess / linisin ang noise → (3) Extract features (SVM & Ah) → (4) Decision / alarm o TTE*. Sa Chapter 3 Decision Matrix natin, **nanalo ang sensor-based processing (Design B = `3.98 / 5.00`)** laban sa **Camera AI (Design C = `2.45 / 5.00`)** dahil mas matipid sa kuryente, pasok sa budget, at walang privacy issue sa pampublikong terminal!  
  **Tandaan din:** Ang **`SVM`** sa thesis natin ay **Signal Vector Magnitude** (lakas ng 3-axis yugyog ng IMU)—**HINDI Support Vector Machine**! At ang Chapter 3 targets natin ay: **Accuracy ≥ 90%**, **False Alarms ≤ 5%**, at **MAPE ≤ 10%**.
- **[PLAIN ENGLISH — Ready to Say to Panel]**  
  SOLTRIKE follows the exact same **4-stage DIP processing pipeline** (Acquisition → Preprocessing → Feature Extraction → Decision), applied to **1D electrical and motion signals** instead of 2D camera pixels. Our Chapter 3 Multi-Criteria Decision Matrix evaluated Camera-based AI (**Design C: `2.45 / 5.00`**) and proved **Design B (ESP32 sensor processing: `3.98 / 5.00`)** won on power, cost, and privacy. Note also that **`SVM`** in our manuscript stands for **Signal Vector Magnitude** (not Support Vector Machine), and our Chapter 3 validation targets are **Accuracy ≥ 90%**, **False Alarm Rate ≤ 5%**, and **MAPE ≤ 10%** alongside MAE and RMSE.

---

## 3. Exact Sensor & Hardware Naming Table (English + Tagalog)

| Short Name | Exact Engineering Name (Say to Panel) | Simple Tagalog Paliwanag | Plain English Role |
| :--- | :--- | :--- | :--- |
| **PZEM-017** | **DC Power / Energy Meter (RS-485 Modbus RTU)** | Metro ng V, A, W, at Wh galing sa 2 solar panels. | Measures solar DC voltage, current, power, and cumulative Wh. |
| **50 A Shunt (FL-2)** | **50 A / 75 mV External Current Shunt Resistor** | Bakal na katuwang ng PZEM-017 hanggang 50 A. | Precision shunt enabling PZEM-017 to sense up to 50 A safely. |
| **HSTS016L-100A** | **YHDC Split-Core Hall-Effect Current Sensor (±100 A, 5 V)** | Clamp-on sensor na walang pinuputol—basa ang `+A` at `−A` ng battery. | Non-invasive clamp sensor reading signed battery charge/discharge current. |
| **ADS1115** | **16-Bit I²C Analog-to-Digital Converter (ADC)** | Nagpapalinaw sa reading ng Hall sensor bago ipasa sa ESP32. | High-resolution 16-bit ADC reading analog current/voltage signals cleanly. |
| **MPU6500** | **6-Axis IMU (3-Axis Accelerometer + Gyroscope)** | Vibration at tilt sensor para sa anti-tamper. | Detects physical jolts, prying, and sustained tampering vibrations. |
| **KW11** | **Mechanical Enclosure Lid Microswitch** | Switch sa takip ng kahon—alarm agad pag binuksan. | Detects unauthorized opening of the electronics enclosure lid. |
| **NEO-6M** | **GPS Satellite Receiver Module (UART NMEA)** | Nagbibigay ng lokasyon sa mapa ng Maynila at stops. | Provides Manila coordinates, route track, and theft location pins. |
| **SIMCom A7670E** | **4G LTE Cat-1 Cellular Modem** | Cellular data para sa live upload at remote commands. | Uploads JSON telemetry and receives remote ARM/DISARM/Siren commands. |
| **ESP32-WROOM-32D** | **Dual-Core 32-Bit Edge Microcontroller** | Utak sa loob ng box—gumagana anti-tamper kahit offline. | Polls sensors, runs offline edge anti-tamper, and manages LTE uplink. |
| **MPT-7210A** | **Boost MPPT Solar Charge Controller (24–72 V)** | Nagpapataas ng solar voltage para sa 48 V / 60 V battery. | Boosts 400 Wp solar input to safely trickle-charge 48 V / 60 V packs. |
| **TOMZN 2P MCB** | **2-Pole DC Miniature Circuit Breaker** | Safe ON/OFF switch at proteksyon sa solar at battery. | Manual DC isolation and overcurrent/short-circuit protection. |
| **10×38 1000 VDC** | **Photovoltaic Cylindrical gPV DC Fuse & DIN Holder** | Mabilis na fuse laban sa solar short circuit. | Fast-acting high-voltage DC fuse protecting panels and MPPT. |

---

## 4. Top 12 Panel Questions & Ready Answers (English + Tagalog Reminder)

1. **Q: Who are your exact beneficiaries and why do they need this?**  
   **English:** *"Our primary beneficiaries are Manila commuter e-trike drivers (16 interviewed BEMAC 68VM drivers), Manila Central TODA operators, and the Manila City Motorpool and riders. Drivers deal with a misleading 2-bar gauge that drops suddenly—SOLTRIKE replaces guesswork with real operating minutes and early low-battery alerts."*  
   *(Tagalog reminder: Drivers = iwas stranded; TODA = fleet & theft alerts; Motorpool/Pasahero = walang butas sa unit, mas maaasahang biyahe.)*

2. **Q: Where do the numbers for Coulomb counting, TTE, MAE/RMSE, and Confusion Matrix come from?**  
   **English:** *"Coulomb counting and TTE run live using signed current read every 2 seconds from our YHDC HSTS016L-100A clamp sensor and known starting pack capacity. MAE/RMSE and the Confusion Matrix come directly from physical SOP 4.3 and 4.4 test trials logged inside our CPE Lab and exported to CSV."*  
   *(Tagalog reminder: Live current galing clamp sensor para sa SOC/TTE; actual Alpha/Beta tests sa CPE Lab para sa MAE/RMSE at Confusion Matrix.)*

3. **Q: Why `200 ms` (`0.2 s`) for anti-tamper instead of `1` or `2 seconds`?**  
   **English:** *"Passing traffic or accidental bumps create brief 10–80 ms spikes that 200 ms reliably ignores, while real thieves pry or yank covers in short 300–800 ms bursts—waiting 1–2 continuous seconds would risk missing real tampering. It is a tunable firmware threshold verified in our Confusion Matrix tests."*

4. **Q: Are Coulomb counting and TTE machine learning, or just formulas?**  
   **English:** *"Today they are physics-based predictive algorithms with strict data-quality guardrails so the platform works reliably from day one with zero training data. Once Alpha and Beta CSV runs are collected, lightweight ML regression (Linear or Random Forest) refines TTE predictions on those exported features to lower MAE/RMSE."*

5. **Q: What specific sensor measures solar power, and what measures battery current?**  
   **English:** *"Solar input is measured by a PZEM-017 DC power/energy meter with a 50 A / 75 mV FL-2 shunt over RS-485 Modbus. Signed battery current is measured non-invasively by a YHDC HSTS016L-100A split-core Hall-effect sensor read through a 16-bit ADS1115 ADC."*

6. **Q: Why use a split-core Hall sensor instead of cutting into the BEMAC battery cable?**  
   **English:** *"Cutting a government-owned BEMAC's traction cable creates safety and property-damage risks. The hinged YHDC HSTS016L-100A clips directly around the insulated cable with electrical isolation—reading signed current with zero wire cutting."*

7. **Q: Why does the Energy screen show Wind as 'Not commissioned'?**  
   **English:** *"Based on viability analysis and DP1 feedback, SOLTRIKE is solar-first (400 Wp dual panels) while the 3-phase VAWT is evaluated standalone for empirical findings only. Showing 'Not commissioned' keeps the live UI honest."*

8. **Q: Why didn't you add a second backup battery with automatic switching?**  
   **English:** *"Our whole-thesis budget ceiling is ₱50,000 PHP with ~₱40,000 spent by DP1, leaving under ₱10,000. A second traction pack and heavy DC transfer switch are quantitatively documented as non-feasible due to cost, weight, voltage mismatch, and OEM control-board risks documented in prior TSU BEMAC research."*

9. **Q: Does your anti-tamper system mechanically lock the wheels or steering?**  
   **English:** *"No—our security scope is explicitly bounded to electronic tamper detection, a 5-second local siren deterrent, and instant remote GPS alerting. Mechanical locking is excluded to protect road safety and LTO compliance."*

10. **Q: What if there is no cellular internet signal during a tamper attempt?**  
    **English:** *"Edge detection runs locally on the ESP32, so the 0.2-second IMU check, tamper latch, and 5-second local siren work 100% offline. Events are buffered and uploaded once the SIMCom A7670E reconnects."*

11. **Q: Why does the app have 'Demonstration' mode versus 'Real Hardware' mode?**  
    **English:** *"It is a strict data-integrity barrier so presentation demos never contaminate live study records. All SOP 4 thesis measurements and CSV exports run strictly in Real Hardware mode."*

12. **Q: What is verified today versus what still needs physical testing?**  
    **English:** *"Today, our live web platform (251 passing automated tests), predictive analytics code, compiled ESP32 firmware, 9-page Driver User Manual, and compact B&W thesis diagrams are verified in software. Off-vehicle Alpha bench commissioning (48 V pack, YHDC calibration, full SOP 4.1–4.5 CSV runs) and Manila BEMAC Beta testing + LTO consultation are our next physical milestones."*
