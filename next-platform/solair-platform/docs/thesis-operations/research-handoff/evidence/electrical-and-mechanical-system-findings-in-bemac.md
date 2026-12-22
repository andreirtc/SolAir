This reference document consolidates technical specifications, actual measurements, technician estimates, and verification items for **SOLAIR**. Use these standardized tables and guidelines for preparing the wiring diagram, Chapter 3, SOP 4, and DP1 documentation.

# **Table 1\. SOLAIR electrical specifications and technical evaluation**

| Category | Component / Parameter | Specifications & Findings | Status / Important Notes |
| ----- | ----- | ----- | ----- |
| **BEMAC Battery** | Vehicle | BEMAC 68VM commuter e-trike | Actual vehicle accessible for testing |
| **Battery** | Battery module model | Toshiba AM01202CCA05A | Identified module |
| **Battery** | Individual module rating | 27.6 V, 40 Ah, 1,104 Wh | Four modules |
| **Battery** | Pack arrangement | 2 series × 2 parallel (2S2P) | Confirmed pack configuration |
| **Battery** | Nominal pack voltage | 55.2 V DC | Calculated from 2S |
| **Battery** | Total capacity | 80 Ah | Not 160 Ah |
| **Battery** | Nominal stored energy | 4,416 Wh / 4.416 kWh | Calculated from module ratings |
| **Battery** | Estimated upper voltage | Approximately 60–64 V | Technician estimate; not an OEM-approved charging setpoint |
| **Battery** | Estimated low-voltage region | Approximately 42–45 V | Technician estimate; cutoff not verified |
| **Battery** | BMS model | L3000-E2E00 | BMS limits/charging logic still to verify |
| **Battery** | Main contactors | SU80CB-5318 | Actual isolation/control behavior must be checked |
| **Battery** | Existing main fuse | 325 A / 96 V | Does not replace SOLAIR's smaller charging-lead fuse |
| **Battery** | Proposed charging interface | External charging connection through battery positive/negative copper bus bars | Proposed, not yet approved for energized connection |
| **Original Charger** | Charger model | HK-H-H99-25V | Identified from charger |
| **Charger** | Label rating | 99 V / 25 A | Equipment label; not proof of the actual voltage applied to the BEMAC pack |
| **DC/DC Converter** | Converter model | RJSD300 48/14.4R | Factory-installed auxiliary converter |
| **DC/DC Converter** | Input | 36–65 V DC | Traction-side input rating |
| **DC/DC Converter** | Output | 14.4 V DC, 20 A | Auxiliary charging/power output |
| **Auxiliary System** | Auxiliary battery | 12 V, 5 Ah | Separate from traction battery |
| **CPE Power** | CPE supply route | 12 V auxiliary → 12 V-to-5 V buck → ESP32/CPE | Planned vehicle arrangement |
| **CPE Power** | Bench supply | 12 V adapter → 12 V-to-5 V buck | Bench buck operation already tested |
| **CPE Power** | Siren | 12 V active siren, MOSFET-switched | Separate 12 V branch |
| **CPE Power** | ESP32 logic | 3.3 V GPIO logic, USB-C programming | ESP32 connection/COM-port issue already resolved |
| **CPE Power** | Buck input consideration | Must tolerate the vehicle's auxiliary supply, potentially around 14.4 V while charging | Verify actual buck input rating and regulation |
| **Solar PV** | Panel quantity | 2 × 200 W rigid solar panels | Delivered |
| **Solar PV** | Combined rated power | 400 W | STC nominal |
| **Solar PV** | Individual Vmp | 19.7 V | Panel specification |
| **Solar PV** | Individual Voc | 24.08 V | Panel specification |
| **Solar PV** | Individual Imp | 10.21 A | Panel specification |
| **Solar PV** | Individual Isc | 10.72 A | Panel specification |
| **Solar PV** | Connection arrangement | Two panels in series | Intended arrangement |
| **Solar PV** | Series Vmp | 39.4 V | Calculated |
| **Solar PV** | Series Voc | 48.16 V | Calculated STC rating |
| **Solar PV** | Series Imp | 10.21 A | Same current as one panel |
| **Solar PV** | Series Isc | 10.72 A | Same current as one panel |
| **Solar PV** | Actual measured panel Voc | Approximately 19.8 V per panel during late-afternoon testing | Actual multimeter observation |
| **Solar PV** | Actual measured series Voc | Approximately 40–41 V | Actual unloaded measurement |
| **Solar PV** | Panel condition | One panel has suspected cracked/chipped cells beneath intact front glass | Needs loaded-performance/hotspot assessment |
| **MPPT Controller** | Selected model | MPT-7210A boost MPPT | Ordered; arrival originally estimated Oct 12–14 |
| **MPPT Controller** | Rated maximum power | 600 W advertised | Verify received unit specifications |
| **MPPT Controller** | Input | 12–60 V DC advertised | Solar PV side |
| **MPPT Controller** | Output voltage | 15–90 V DC adjustable | Must be set to verified battery charge parameters |
| **MPPT Controller** | Output current | 0–10 A adjustable | Verify actual CC/CV behavior |
| **MPPT Controller** | Input current | Approximately 15 A advertised for some versions | Confirm exact delivered variant |
| **MPPT Controller** | Conversion | Boost DC/DC with MPPT control | Raises \~39.4 V PV operating voltage toward battery charge voltage |
| **MPPT Controller** | Operating features | LCD, fan cooling, adjustable voltage/current | Controller must remain ventilated |
| **Solar Wiring** | PV cable | 4 mm² H1Z2Z2-K, 5 m red \+ 5 m black | Already purchased |
| **Solar Wiring** | PV connectors | MC4 connector set and factory panel connectors | Already purchased |
| **Solar Wiring** | Series connection | Panel 1 (+) → Panel 2 (−); remaining (+) and (−) go to MPPT through PV isolator | No Y-splitter needed |
| **Solar Protection** | PV-side switching | Proposed TOMZN TOB1Z-63, 2P 16 A DC | Selected candidate; purchase not confirmed |
| **Solar Protection** | Output-side disconnect | Proposed CNLONQ LONQ-40.M20, DC load-break isolator | Selected candidate; purchase not confirmed |
| **Solar Wiring** | MPPT-to-BEMAC cable | 10 AWG, \~5.26 mm² pure copper, 4 m red \+ 4 m black planned | Shopee 600 V / 200°C option at ₱916; purchase not confirmed |
| **Solar Wiring** | Rejected local wire | DEECO \#10 automotive cable rated 60 V | Not selected for traction-side charging |
| **Charging Interface** | Removable connector | Anderson SB50, housing part 992 | Planned |
| **Charging Interface** | Connector contacts | Anderson 5915, 10–12 AWG contacts | Planned |
| **Charging Interface** | Battery bus-bar lugs | SC6-10, \~6 mm² barrel, M10 hole | Proposed; verify fit and crimp compatibility |
| **Charging Interface** | Bolt-down fuse lugs | SC6-5, \~6 mm² barrel, M5 hole | Only for matching M5 bolt-down fuse |
| **Solar Protection** | Battery-side fuse | 15 A high-interrupting-capacity DC fuse proposed | Final fuse/holder selection still unresolved |
| **Solar Protection** | Fuse location | Positive charging cable, close to BEMAC positive battery tap | Intended protection arrangement |
| **Solar Protection** | Fuse enclosure | Separate small insulated enclosure near battery | Not the CPE enclosure |
| **Solar Protection** | Complete output sequence | MPT → DC output disconnect → Anderson SB50 → battery-side fuse → BEMAC | Conceptual topology; requires approved battery interface |
| **Wind System** | Existing generator | 300 W advertised, 24 V nominal, three-phase permanent-magnet VAWT | Delivered |
| **Wind System** | Turbine design | Lantern/Savonius-style vertical-axis, five nylon-fiber blades | As purchased |
| **Wind System** | Rated wind speed | 12 m/s advertised | Rating condition, not typical rooftop output |
| **Wind System** | Startup speed | 2 m/s advertised | Not independently verified |
| **Wind System** | Existing controller | Included three-phase wind rectification/braking controller | Its proper output and charging behavior remain unverified |
| **Wind System** | Initial hand-spin result | Less than 1 V DC measured at controller output | Inconclusive; not proof generator is defective |
| **Wind System** | Battery compatibility | Existing nominal 24 V wind controller not established as suitable for 55–64 V BEMAC traction system | Separate compatible wind charging stage needed |
| **Wind System** | Proposed DP2 electrical integration | Independent wind charging branch with its own regulation, isolation and fuse | Solar hardware remains reusable |
| **CPE Sensing** | Microcontroller | ESP32-WROOM-32D, 38-pin, USB-C, CP2102 | USB/programming working |
| **CPE Sensing** | Motion sensor | MPU6050 accelerometer/gyroscope | I²C, proposed GPIO21/22 |
| **CPE Sensing** | Tamper switches | 2 × KW11 microswitches | Proposed GPIO25/26 |
| **CPE Sensing** | Alarm switching | 3.3 V-trigger-compatible MOSFET module | Proposed GPIO27, verify exact module |
| **CPE Sensing** | Analog ADC | ADS1115 | For conditioned analog measurements |
| **CPE Sensing** | Current sensors | 2 × ACS758LCB-050B, ±50 A | Sensors available; signal conditioning/calibration pending |
| **CPE Communications** | GPS | NEO-6M | GPS acquisition testing |
| **CPE Communications** | Cellular | SIMCom A7670E LTE module | Carrier-board power and UART logic compatibility must be confirmed |
| **SOP 4.1** | Environmental protection | IEC 60529 / IP65 reference | Enclosure/weather-resistance evaluation; don't claim certification without actual testing |
| **SOP 4.2** | Energy-harvesting performance | Measure voltage (V), current (A), power (W), energy (Wh), net energy contribution | Solar and wind measured separately, then combined when appropriate |
| **SOP 4.3** | Edge anti-tamper detection | Confusion matrix; accuracy, precision, recall, F1-score, false positives/negatives | Requires labeled normal and tamper tests |
| **SOP 4.4** | Battery depletion prediction | Forecast remaining operating time, report MAE and RMSE in minutes | Requires real operating/discharge data for final validation |
| **SOP 4.5** | IoT communication | Transmission latency and autonomous system uptime | Measure on real system with timestamped logs |

## **Table 2\. Actual mechanical dimensions and physical findings**

| Category | Measurement / Finding | Value | Status / Engineering Implication |
| ----- | ----- | ----- | ----- |
| **BEMAC Roof** | Roof overall dimensions | 2,134 mm × 1,385 mm | Actual on-site measurement |
| **Roof Mounting** | Clamp / mounting jaw dimension | Approximately 70–73 mm | Actual measured jaw/fit dimension; not a circular pipe diameter |
| **Roof Mounting** | Underside ledge / lip | Varies across mounting locations | Bracket must accommodate variation |
| **Frame** | Aluminum extrusion | 4040 profile (40 × 40 mm) | Already purchased |
| **Frame** | Profile quantity | 3 pieces × 6 ft | Previously purchased |
| **Frame** | Roof frame fitting | Dry-fit of 4040 profiles, brackets, T-nuts and clamps | Already tested and confirmed |
| **Frame** | Corner gussets | 12 pieces | Previously purchased |
| **Frame** | End clamps | 4 pieces | Previously purchased |
| **Frame** | Mid clamps | 2 pieces | Previously purchased |
| **Frame** | Fasteners | M8 T-nuts and relevant frame hardware | Previously acquired |
| **Solar Panels** | Individual panel size | Approximately 1,320 × 670 × 30 mm | Physical/product dimensions |
| **Solar Panels** | Individual weight | Approximately 10 kg | Two panels roughly 20 kg, excluding frame |
| **Solar Panel Layout** | Two-panel footprint, side by side | Approximately 1,320 × 1,340 mm before clearances | Calculated possible arrangement |
| **Solar Panel Layout** | Roof width remaining in that orientation | 45 mm total | Dimensionally tight; mounting clamps and edge clearances must be checked |
| **Wind Turbine** | Assembled turbine width | Approximately 840 mm | Physically observed |
| **Wind Turbine** | Assembled turbine height | Approximately 590 mm | Physically observed |
| **Wind Turbine** | Rotor/blades | Five nylon-fiber blades | As assembled |
| **Wind Mounting** | Rooftop suitability | Current turbine is bulky for the combined PV \+ wind installation | Significant design constraint |
| **Wind Redesign** | Adviser's suggestion | Smaller “wind cyclone”, rather than the present large turbine | Exact intended form still needs clarification |
| **CPE Housing** | Purchased enclosure | Approximately 255 × 200 × 120 mm, IP65 | Already purchased |
| **CPE Assembly** | Installation approach | Prototype breadboard → tested modules → perfboard / secured enclosure assembly | Development plan |
| **Battery Fuse Housing** | Separate fuse enclosure | Roughly 150 × 150 × 70 mm candidate | Must be mounted near the battery connection; purchase/selection unresolved |
| **Electrical Mounting** | MPPT installation | Fan-cooled unit requires ventilation | Do not fully seal the fan-cooled controller in an airtight box |
| **Mechanical Verification** | Roof and bracket compatibility | Bracket, 4040 and clamp fitting have already been checked | No need to repeat as an uncompleted task |
| **Mechanical Verification** | Final rooftop wind loads | Not yet calculated/tested | Still required before road use |

## **Important distinctions for your DP1 manuscript**

**1\. Confirmed Facts**

• The BEMAC battery configuration and identified equipment ratings

• Roof dimensions and PV nameplate specifications

**Roof facts:** measured roof 2134 mm long × 1385 mm wide; roof-lip thickness ~46–48 mm; underhook 69–72 mm. Two panels 1320×670×30mm, arrangement across roof with two along length; three 6ft 4040 extrusion pieces purchased; optional fourth piece unpurchased. Roof-lip clamps not fabricated; no validated pole; no verified wind-load structural calculation. The proposed rack is not approved for passenger/public-road use.

• Already purchased hardware, 4040 fitment, and 12 V-to-5 V buck bench test

**2\. Preliminary Empirical Findings**

• Approximately 19.8 V open-circuit per solar panel and 40–41 V in series during late-afternoon testing

• Inconclusive low-voltage wind hand-spin result (\<1 V DC output)

**3\. Not Yet Verified as Safe Operating Limits**

• BEMAC maximum charging voltage/current and actual low-voltage cutoff

• MPPT-to-BMS compatibility and safe direct bus-bar charging

• Battery-side fault protection and combined operation of solar and wind charging branches

**Evaluation Plan Notes (SOP 4):**

• **SOP 4.2:** The 400 W solar and 300 W wind ratings are nominal equipment specifications, not demonstrated harvested power. Actual power must be derived from measured voltage and current under load, with energy integrated over time.

• **SOP 4.4:** Forecast remaining e-trike operating time before reaching the verified low-battery threshold rather than estimating percentage depletion. Report prediction errors in minutes (MAE and RMSE) against observed operation.

