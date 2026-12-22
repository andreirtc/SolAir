# SOLAIR Physical Findings and Measurements Register

**Project:** SOLAIR --- Hybrid Energy Harvesting and Edge-Computed
Anti-Tamper System with IoT Tracking and Monitoring for Commuter
E-Trikes\
**Target vehicle:** BEMAC 68VM passenger e-trike\
**Compilation date:** 9 December 2026\
**Evidence window represented:** Mainly 10--20 October 2026 conversation
records and uploaded attachments\
**Purpose:** Consolidate physical observations, measurements,
consultations, hardware status, and unresolved verification items for
thesis writing and future project handoff.

> **Important status note:** This is a historical register of what was
> reported or visible in the accessible conversation. The last detailed
> project updates were from October 2026. No later completion status has
> been supplied here, so this document does not claim that the listed
> tests or hardware remain in the same state today.

## 1. How to read this register

Every item is classified so that a reported observation is not mistaken
for an independently verified test.

-   **USER-REPORTED MEASUREMENT / TEST:** The team said it physically
    measured or tested this. The raw instrument log or dated test sheet
    may not be available.
-   **PHOTO-SUPPORTED:** A detail is visible in an uploaded image. A
    photo may show the component but does not prove its electrical
    function.
-   **THIRD-PARTY STATEMENT:** Advice or a claim reported from the BEMAC
    technician, seller, researcher, professor, or adviser. It is not
    treated as an approved engineering design unless written approval is
    available.
-   **CALCULATED:** Arithmetic based on reported dimensions or nameplate
    values.
-   **PROPOSED / INFERRED:** A design suggestion or inference, not a
    confirmed physical measurement.
-   **UNRESOLVED / NOT TESTED:** No conclusive result is recorded.

## 2. Executive summary of the strongest physical findings

1.  The team reported measuring the two 200 W solar panels individually
    and in series. Individual DC voltage readings were approximately
    **23.2--26.0 V** in the recorded sunny test session; the series
    readings were **46.5--48.8 V**, with a brief observed movement to
    approximately **49--50 V**.
3.  The BEMAC roof was reported as **2134 mm × 1385 mm**. The roof-lip
    measurements reported were approximately **46--48 mm** for the lip
    thickness/engagement dimension and **69--72 mm** for the underhook
    depth. These values were reported in chat; a measurement photograph
    was not available in the accessible source set.
4.  Two panels, each **1320 × 670 × 30 mm**, were laid out conceptually
    with the 1320 mm dimension across the 1385 mm roof width and the 670
    mm dimension along the roof length. With a 20 mm gap, the pair
    occupies **1360 mm** along the roof, leaving **774 mm** of roof
    length unused in that simple fit calculation.
5.  The team reported purchasing **three 6-foot 4040 aluminum extrusion
    profiles**. A fourth profile was suggested for the proposed frame
    layout but was not purchased because of budget constraints. The roof
    rack, clamps, and final structural mounting were not completed or
    load-tested in the accessible record.
6.  The white lantern/Savonius-style VAWT was assembled with its blades
    attached. It has three generator wires at the bottom. The team
    reported no useful AC-voltage or resistance reading during its
    attempted stationary test. The exact meter range, display state,
    contact quality, and test conditions were not recorded, so this does
    **not** establish that the generator is defective.
7.  Photos show the BEMAC battery compartment, high-current orange
    cables, copper busbar connections, and associated electrical
    hardware. The Google Meet discussion with a BEMAC technician was
    reported by the user; no meeting transcript or recording was
    accessible. The technician reportedly discussed using the battery
    busbars as a separate connection point and used a 10 mm wrench on
    the relevant fastener. The exact electrical protection path and
    authorization for such a connection remain unverified.
8.  The low-voltage CPE breadboard system (ESP32, IMU, switches, LED,
    MOSFET driver, siren, buck converter and 12 V adapter) was reported
    working. The team measured GPIO27 at approximately **0 V when OFF**
    and **3--3.3 V when ON**, indicating active-HIGH control in that
    tested setup.
10. No successful solar charging of the BEMAC traction battery, no
    completed VAWT charging test, and no complete integrated CPE
    acceptance run were established by the accessible physical records.

## 3. BEMAC 68VM vehicle and traction-battery information

### 3.1 Vehicle and battery configuration

  -----------------------------------------------------------------------
  Item                    Reported information    Evidence/status
  ----------------------- ----------------------- -----------------------
  Target vehicle          BEMAC 68VM passenger    User-provided project
                          e-trike                 context

  Battery family          Toshiba SCiB modules    Reported from
                                                  vehicle/module
                                                  information; full
                                                  label/datasheet not
                                                  available in the
                                                  accessible image set

  Module model            AM01202CCA05A           Reported in prior
                                                  project discussion

  Quantity                Four modules            Reported

  Per-module nominal      27.6 V, 40 Ah           Reported from module
  rating                                          information

  Configuration           2S2P (two modules in    Reported configuration
                          series per string, two  
                          strings in parallel)    

  Calculated pack nominal 55.2 V                  27.6 V × 2 in series
  voltage                                         

  Calculated pack         80 Ah                   40 Ah × 2 parallel
  capacity                                        strings

  Calculated nominal      4.416 kWh               55.2 V × 80 Ah
  energy                                          

  BMS identifier          L3000-E2E00             Reported identifier;
                                                  exact BMS
                                                  datasheet/wiring not
                                                  available here

  Contactor identifier    SU80CB-5318             Reported identifier

  Main fuse               325 A                   Reported vehicle
                                                  information; not to be
                                                  confused with the
                                                  separate 15 A SOLAIR
                                                  branch fuse

  OEM charger             Reported as             User-reported technical
                          CAN-controlled          information

  Charger access          Charger settings were   User-reported
                          not accessible to the   
                          team; battery           
                          modules/charging        
                          arrangement were        
                          described as sealed     
                          under the seat and      
                          warranty-sensitive      
  -----------------------------------------------------------------------

### 3.2 Charge-voltage limits: what is and is not established

-   The reported 27.6 V module nominal voltage gives a calculated 55.2 V
    nominal pack.
-   A module upper operating figure of 32.4 V was discussed previously.
    Two modules in series would arithmetically equal 64.8 V.
-   **64.8 V must not be presented as an approved charge setpoint.** The
    accessible record does not establish the BEMAC pack's approved
    full-charge threshold, charge-current limit, cutoff, cell-level
    limits, BMS charging permissions, or the OEM charger's exact control
    profile.
-   No verified battery charging test using the SOLAIR solar system was
    recorded.

### 3.3 Battery-compartment photographs

The following uploaded photographs show the BEMAC battery compartment
and high-current connections:

-   `IMG_1523.jpeg`
-   `IMG_1524.jpeg`
-   `IMG_7650_still.jpeg`

Visible details include large orange insulated conductors, copper
busbar/terminal connections, bolted connections, and nearby electrical
hardware. The photographs support the existence and physical arrangement
of high-current battery connections. They do not, by themselves,
establish the complete circuit topology, BMS sensing path, contactor
control path, or whether an additional charge connection is protected.

## 4. BEMAC technician consultation (Google Meet)

**Source classification: THIRD-PARTY STATEMENT, as recalled by the
user.**

The user reported a Google Meet consultation with a BEMAC technician.
The following points were recorded in the conversation:

1.  The technician discussed a separate connection using the battery's
    copper busbar area rather than modifying the OEM charger.
2.  The technician reportedly used or referred to a **10 mm wrench** for
    the relevant busbar fastener.
3.  The team interpreted the 10 mm hex size as possibly corresponding to
    an M6 fastener and considered an **SC6-6** lug for the 10 AWG cable.
4.  The M6 interpretation is an inference from common metric hex-head
    sizing. The actual thread diameter and pitch were not physically
    measured in the accessible record.
5.  The exact location of the proposed connection relative to the BMS,
    contactors, current sensor, fuse, and cell-protection path was not
    established by a verified BEMAC wiring diagram.
6.  No written BEMAC authorization, official charging-interface
    schematic, charge-controller specification, or completed charging
    test was available here.

**Engineering status:** Treat the technician's suggestion as a
consultation point to be clarified, not as proof that a direct busbar
bypass is approved or safe. A connection on the battery side of
contactors may change which isolation/protection functions remain in the
current path. The precise topology must be verified against the BEMAC
electrical schematic and the responsible engineer's approval before any
battery connection is made.

### 4.1 Separate historical researcher consultation

The user also reported speaking with a researcher associated with a
**2018 TSU e-trike solar project**. The researcher reportedly said their
experimental arrangement used a separate battery connection and a DC-DC
buck/boost unit set around **60 V**, with output below **5 A**, while
avoiding modification of the OEM BMS/VCU because of warranty concerns.

The user further recalled that the researcher's VCU failed within
roughly two years, but no evidence established that the solar charging
arrangement caused the failure.

This is historical anecdotal information, not a validated SOLAIR design
specification. The reported 60 V and below-5 A values must not be
treated as approved BEMAC charging settings.

## 5. Mechanical measurements and physical progress

### 5.1 BEMAC roof measurements

  -------------------------------------------------------------------------
  Measurement                          Reported value Classification
  ---------------------- ---------------------------- ---------------------
  Roof length                                 2134 mm USER-REPORTED
                                                      MEASUREMENT

  Roof width                                  1385 mm USER-REPORTED
                                                      MEASUREMENT

  Roof-lip                    approximately 46--48 mm USER-REPORTED
  thickness/engagement                                MEASUREMENT; exact
  dimension                                           measurement reference
                                                      should be confirmed

  Underhook depth             approximately 69--72 mm USER-REPORTED
                                                      MEASUREMENT
  -------------------------------------------------------------------------

The original measurement photograph or field sketch was not present in
the readable attachments inspected for this register. Retain the numbers
as team-reported measurements until checked against the team's notebook
or CAD dimension source.

### 5.2 Solar-panel fit calculation on the roof

  Item                                                               Value
  --------------------------------- --------------------------------------
  Each panel size                                       1320 × 670 × 30 mm
  Number of panels                                                       2
  Proposed across-roof dimension                                   1320 mm
  Available roof width                                             1385 mm
  Calculated side clearance           (1385 − 1320) ÷ 2 = 32.5 mm per side
  Proposed along-roof arrangement              670 mm + 20 mm gap + 670 mm
  Total pair length                                                1360 mm
  Available roof length                                            2134 mm
  Remaining roof length                               2134 − 1360 = 774 mm

This is a geometric fit calculation only. It does not prove that the
panels clear roof curvature, canopy features, passenger clearance,
wiring routes, or mounting clamps. It does not prove that the roof can
safely carry the panels under vibration, braking, wind uplift, or
impact.

### 5.3 Aluminum frame and mounting progress

-   The team reported purchasing **three 6-foot 4040 aluminum extrusion
    profiles** (approximately 1829 mm each).
-   The team used in their prototype three 4040 aluminum perpendicular to the
    solar panels using L brackets and t nuts under the solar panels and using
    the panels' built in factory holes for mounting the team used 9 L brackets
    and 9 t nuts to secure and bolt the panels in the 4040 aluminum extrusion
    with one one mid clamp at the middle.
-   A fourth 6-foot extrusion was suggested to complete the proposed
    four-member arrangement, but the team said it could not be purchased
    because of budget constraints.
-   The frame was not reported as fully fabricated or installed on the
    BEMAC.
-   Roof-lip clamps were not fabricated or structurally validated. The
    intended clamp must have positive retention and suitable padding; a
    generic clamp should not be treated as a vehicle roof-rack design.
-   No documented clamp pull test, roof strength test, vibration test,
    wind-uplift calculation, or completed load calculation was
    available.
-   The VAWT mast was not selected or fabricated. The team had no
    confirmed pole supplied with the turbine and had not settled on pole
    height or mounting location.
-   The VAWT should have a separate, independently verified structural
    load path; mounting it on the PV extrusion frame was not established
    as an approved design.

### 5.4 Mechanical calculations still missing

The accessible record does not include verified values for:

-   Actual mass of each PV panel and the complete frame.
-   Actual turbine mass and center of gravity.
-   Roof allowable load or structural rating.
-   Clamp material, bolt grade, tightening torque, and pull-out
    capacity.
-   Wind uplift and aerodynamic drag on the PV array and VAWT.
-   Vibration/fatigue loading and roof-panel deflection.
-   Mast diameter, wall thickness, height, base plate, guying, or
    anchorage.
-   Vehicle stability/center-of-gravity effect with the installed
    system.

## 6. Solar-panel physical findings

### 6.1 Panel nameplate information

Two rigid solar panels were reported/purchased with the following
specifications:

  -----------------------------------------------------------------------
  Parameter                           Per panel      Two panels in series
                                                             (calculated)
  ------------------- ------------------------- -------------------------
  Rated maximum power                     200 W                     400 W

  Dimensions                 1320 × 670 × 30 mm     Same panel footprint,
                                                       arranged in series
                                                             electrically

  Vmp                                    19.7 V                    39.4 V

  Voc                                   24.08 V                   48.16 V

  Imp                                   10.21 A                   10.21 A

  Isc                                   10.72 A                   10.72 A
  -----------------------------------------------------------------------

The series figures are arithmetic based on the stated nameplate values
and assume comparable panel conditions. They are not measured operating
power.

### 6.2 Actual voltage readings reported by the team

The team described the measurements as successful solar-panel voltage
tests in sunny weather. The procedure discussed immediately beforehand
was an open-circuit DC-voltage check with the panel disconnected from
loads. The exact meter model, selected range, test timestamps, panel
temperature, and calibrated instrument status were not recorded.

  -----------------------------------------------------------------------
         Test number            Panel 1            Panel 2 Notes
  ------------------ ------------------ ------------------ --------------
                   1             24.8 V             23.8 V Similar
                                                           sunlight as
                                                           observed by
                                                           the team

                   2             25.0 V             24.0 V Similar
                                                           sunlight as
                                                           observed by
                                                           the team

                   3             26.0 V             23.9 V Sunlight
                                                           conditions
                                                           changed over
                                                           the session

                   4             25.6 V             23.2 V Team
                                                           explicitly
                                                           noted that
                                                           sunlight
                                                           dimmed during
                                                           the Panel 2
                                                           reading
  -----------------------------------------------------------------------

**Series readings reported:**

-   46.5 V
-   48.8 V (sunlight brighter)
-   48.3 V
-   47.3 V
-   The display briefly moved to approximately 49--50 V.

An earlier separate late-afternoon observation was recalled as
approximately **19.8 V for one panel** and approximately **40 V for the
series pair**. The exact panel identity, timestamp, sunlight level, and
test setup for that earlier observation were not recorded, so it should
not be merged with the later readings.

### 6.3 What these readings establish---and do not establish

They establish that the team obtained DC voltage readings from each
panel and from the series-connected pair. The series voltage was broadly
in the expected neighborhood of the sum of the individual panel
open-circuit voltages.

They do **not** establish:

-   Rated 400 W output.
-   Current under load.
-   Maximum-power-point performance.
-   MPPT efficiency.
-   Energy yield in Wh.
-   Solar charging of a battery.
-   Safe or successful charging of the BEMAC traction pack.

The team reported using the multimeter probes directly at the MC4
connector openings because MC4-to-meter adapters were unavailable. This
is a record of the method used, not a recommendation to repeat it. Use
proper rated PV test leads/adapters and safe connector handling for
subsequent tests.

## 7. Vertical-axis wind turbine (VAWT) findings

### 7.1 Physical unit and configuration

  ------------------------------------------------------------------------
  Item                    Recorded information     Classification
  ----------------------- ------------------------ -----------------------
  Rotor style             White                    PHOTO-SUPPORTED by
                          lantern/Savonius-style   product image and user
                          vertical-axis rotor      description

  Advertised rating       300 W, 24 V              Seller/product claim;
                                                   not independently
                                                   verified

  Approximate dimensions  About 840 mm high × 590  Product/listing
                          mm diameter              information discussed;
                                                   not a team measurement

  Generator leads         Three wires at the       USER-REPORTED
                          bottom, identified by    
                          the team as A, B, C for  
                          testing                  

  Blades                  Team reported completing USER-REPORTED assembly
                          blade installation       status

  Wind controller         Not attached during the  USER-REPORTED
                          initial diagnostic       
                          described here           

  Pole/mast               No pole was              USER-REPORTED
                          supplied/selected in the 
                          discussion; final height 
                          and mount remained       
                          undecided                
  ------------------------------------------------------------------------

### 7.2 Electrical test attempts

The team reported:

-   No useful AC-voltage reading during the attempted test when the
    rotor was not moving.
-   No resistance reading was obtained across the three-wire
    combinations (A--B, B--C, C--A) during the attempted test.
-   The exact multimeter range, whether the display showed `OL`, a blank
    display, or zero, the probe-contact quality, and whether the test
    was repeated with the generator fully isolated were not recorded.
-   The blades had been attached by the time the team asked what to do
    next.
-   The team discussed testing outdoors, but no recorded wind-speed,
    RPM, loaded voltage, current, or generated-energy result was
    supplied.

A stationary rotor is not expected to produce rotational AC output. A
resistance/continuity test does not require the rotor to spin, so the
reported absence of a resistance reading remains inconclusive without
the exact meter display and test setup. It cannot be used alone to
declare the generator defective.

### 7.3 Seller and comparison statements

-   The seller reportedly said the turbine needs outdoor wind, the
    blades must be installed, and the unit should be connected to a
    battery according to the seller's instructions.
-   The seller reportedly mentioned **900 RPM**. The accessible record
    does not establish whether this is rated generator RPM, rated rotor
    RPM, a cut-in threshold, or a test-bench value.
-   The team saw a YouTube demonstration of a visually similar turbine
    advertised as 400 W that produced a reading when hand-rotated. It
    was not confirmed to be the same model or generator.
-   No reliable wind-controller manual, output curve, cut-in RPM, rated
    RPM, brake/dump-load requirement, or battery charging profile for
    the team's exact turbine was recorded.

### 7.4 Alternator concept raised in consultation

The user reported that the project-management professor suggested
considering an alternator concept that would draw energy from the
battery to help the wind turbine rotate and then return energy. The
explanation was not a complete circuit design, and no component
selection, control method, energy balance, or implementation was
established.

Treat this as an exploratory idea only. It was not a tested SOLAIR
configuration and should not be represented as an energy-generating
solution. Any motor/alternator arrangement that consumes battery power
to turn a rotor must account for conversion losses and cannot create net
energy.

### 7.5 Adviser guidance reported by the team

The user later reported that the adviser allowed a demonstration of the
non-invasive system or progress toward it. For the VAWT, the adviser
reportedly said the team could show that it works or possibly
demonstrate charging something. The team was unsure whether a spare
battery would be available for the demonstration.

This is adviser guidance as recalled by the user, not a written approval
document. No completed VAWT-to-battery charging test is recorded.

This is also before the defense as a suggestion for prototype demonstration.

## 8. CPE hardware and physical test findings

### 8.1 Physically identified boards and modules

  ---------------------------------------------------------------------------------------------------
  Component               Identification/status   Evidence
  ----------------------- ----------------------- ---------------------------------------------------
  ESP32                   ESP32-WROOM-32D, 38-pin User-reported inventory
                          development board with  
                          CP2102 USB interface    
                          was the stated board    

  IMU                     GY-521 board; board     PHOTO-SUPPORTED
                          marking in uploaded     (`IMG_56CF9D5D-5338-4F67-B368-7B79E306A2B8.jpeg`)
                          photo reads `MPU-6050`  

  IMU naming discrepancy  A later wiring table    UNRESOLVED: confirm actual IC marking/datasheet
                          called it MPU6500,      before final manuscript
                          while the photographed  
                          GY-521 board is marked  
                          MPU-6050 and the        
                          earlier firmware        
                          baseline used MPU6050   

  LTE                     SIMCom A7670E module on PHOTO-SUPPORTED (`image(20261011-141422).png`,
                          a green carrier board   `image(20261011-141425).png`)

  LTE carrier features    Micro-USB connector,    PHOTO-SUPPORTED; exact power/logic pinout not
  visible                 SIM slot, external      approved by the photo alone
                          antenna connection,     
                          multipin connector      

  ADS1115                 16-bit I²C ADC in the   User-reported; unresolved test status
                          stated inventory        

  ACS758                  ACS758LCB-050B ±50 A    User-reported inventory
                          Hall current sensor     
                          module                  

  GPS                     NEO-6M / GY-GPS6MV2     User-reported inventory

  RS485                   MAX3485 3.3 V           User-reported selection; actual communications test
                          transceiver selected    not confirmed
                          for ESP32 interface     

  Power output            HW-548 / F5305S MOSFET  User-reported bench setup
                          module, 12 V active     
                          siren, 12 V-to-5 V      
                          buck, 12 V/5 A adapter, 
                          2 A inline fuse         
  ---------------------------------------------------------------------------------------------------

### 8.2 Low-voltage breadboard setup reported working

The user reported that the assembled low-voltage CPE setup was working,
comprising:

-   ESP32 development board.
-   GY-521 IMU.
-   Two KW11-3Z microswitches (lid and mount).
-   Status LED and 330 Ω resistor.
-   HW-548 / F5305S MOSFET driver.
-   12 V active siren.
-   HCW-P715 12 V-to-5 V buck converter.
-   12 V / 5 A adapter.
-   2 A inline fuse in the siren power branch.

This is a user-reported functional breadboard observation. No dated
video, serial log, or test sheet was attached in the accessible evidence
set.

### 8.3 Measured siren-control output

The user reported measuring ESP32 GPIO27:

  Output state          Measured GPIO27 voltage Interpretation
  ------------------- ------------------------- ----------------
  Siren OFF command           approximately 0 V LOW
  Siren ON command       approximately 3--3.3 V HIGH

This supports **active-HIGH control** for the tested GPIO27/MOSFET
setup. The user explicitly said the measurement was taken.
Startup/reset-safe OFF behavior was still unverified in the last
detailed CPE discussion. A GPIO voltage reading alone does not prove the
MOSFET module's complete fail-safe behavior.

### 8.4 CPE pin map recorded in the user's wiring table

The following is the pin map supplied by the user. It is a record of the
intended wiring, not a blanket certification that every connection was
physically tested.

  -----------------------------------------------------------------------
  Module/function         Pin assignment in user  Status note
                          table                   
  ----------------------- ----------------------- -----------------------
  I²C SDA / SCL           GPIO21 / GPIO22         Shared bus

  IMU AD0                 GND, intended address   Confirm actual
                          0x68                    board/chip

  ADS1115 ADDR            GND, intended address   ADS issue unresolved
                          0x48                    

  Lid switch              GPIO25, COM to GND, NO  Intended INPUT_PULLUP;
                          to input                LOW when pressed

  Mount switch            GPIO26, COM to GND, NO  Intended INPUT_PULLUP;
                          to input                LOW when pressed

  Status LED              GPIO19 through 330 Ω    From user table
                          resistor                

  Siren MOSFET signal     GPIO27                  Active-HIGH observed

  ACS758 output           10 kΩ / 10 kΩ divider   Calibration unresolved
                          to GPIO34               

  GPS TX to ESP32 RX      GPIO32                  Proposed; genuine fix
                                                  not confirmed

  A7670E UART             GPIO13 / GPIO14         Proposed in user table;
                                                  carrier logic/pinout
                                                  still needs
                                                  confirmation

  MAX3485 UART            GPIO16 / GPIO17         Proposed; transceiver
                                                  direction-control
                                                  behavior needs
                                                  confirmation
  -----------------------------------------------------------------------

### 8.5 ADS1115 status

-   Intended supply: ESP32 3.3 V.
-   Intended I²C bus: GPIO21/GPIO22.
-   ADDR to GND, intended address `0x48`.
-   A0 intended as the test-reference input; A1--A3 shown tied to GND in
    the user's wiring table.
-   The user reported unresolved ADS issues. No final successful ADC
    validation was established in the accessible record.

### 8.6 PZEM-017 status

-   Selected/purchased configuration described as PZEM-017 with 50 A
    external shunt and USB-RS485 adapter.
-   A seller/listing image showing the PZEM-017, shunt and USB adapter
    was uploaded (`IMG_1606.png`); it is a product image, not proof of a
    completed measurement test.
-   A separate MAX3485 module was selected for ESP32 RS485
    communication.
-   The PZEM loaded-current response and exact delivered board terminal
    mapping remained unresolved in the last detailed CPE discussion.
-   The theoretical 12 V / 100 Ω load result is approximately 0.12 A and
    1.44 W. This is a calculated expectation, not a measured PZEM
    result.

### 8.7 GPS, LTE and integrated CPE status

  -----------------------------------------------------------------------
  Function                            Last recorded status
  ----------------------------------- -----------------------------------
  GPS NEO-6M                          Genuine outdoor
                                      fix/coordinates/satellite count not
                                      confirmed

  A7670E LTE                          Module photographed; full carrier
                                      power, UART levels, network
                                      registration and backend data
                                      delivery not confirmed

  Wi-Fi telemetry                     Full physical end-to-end acceptance
                                      not established by the accessible
                                      physical records

  Backend delivery                    Not established by a complete
                                      physical test record

  Alarm cutoff/reset                  GPIO27 active-HIGH observed;
                                      startup/reset-safe OFF and recovery
                                      still required

  Switch inputs                       Pin map documented; complete
                                      acceptance evidence not available
                                      here

  IMU motion detection                IMU board photographed; final
                                      motion thresholds/orientation and
                                      acceptance evidence not available
                                      here

  60-minute combined run              Not confirmed complete

  ACS + PZEM                          Both required by user; neither
                                      should be declared fully accepted
                                      from the available evidence
  -----------------------------------------------------------------------

A separate user-provided CPE handoff (`cpe-changes-ai-handoff.md`,
prepared 11 October 2026) explicitly warns that software compilation and
fixtures do not prove physical inputs, siren, Wi-Fi, or flash recovery.
It also describes an earlier integrated firmware baseline in which
ADS1115, ACS758, GPS and LTE were not yet integrated. The user's later
CPE conversation reports firmware v2.0.3 uploaded and requires ACS to be
completed; that later code state was not independently inspected for
this register.

## 9. Electrical and mechanical acquisition record

This section records parts discussed as purchased, selected, or ordered.
It does not imply every item was physically received or installed.

  ------------------------------------------------------------------------
  Item                    Specification/quantity   Last known status in
                          discussed                conversation
  ----------------------- ------------------------ -----------------------
  Rigid solar panels      2 × 200 W; 1320 × 670 ×  Purchased; one panel
                          30 mm each               reported internally
                                                   damaged

  MPT-7210A controller    Programmable solar boost Ordered; physical
                          controller; 600 W / 10 A delivery and
                          as discussed             battery-free DC-DC
                                                   behavior not
                                                   established

  TOMZN breaker           2-pole, 16 A DC breaker  Reported received

  CNLONQ isolator         LONQ-40 M20 DC isolator  Reported received

  Anderson connector      SB50 pair                Reported received

  PV wire                 4 mm², 5 m red and 5 m   Purchased/selected per
                          black                    conversation;
                                                   installation not
                                                   verified

  DC cable                10 AWG, 4 m red and 4 m  Purchased/selected per
                          black                    conversation;
                                                   installation not
                                                   verified

  PV connectors           MC4 leads/connectors and Discussed as acquired;
                          panel clamps             exact receipt/quantity
                                                   not independently
                                                   verified

  DC fuse                 Littelfuse               Screenshot states last
                          10EV015.ZXBDP, 15 A, 500 purchased 11 October
                          VDC, bolt-down M5 type   2026

  Cable lugs              SC6-6 and SC6-5 options  Selected/discussed;
                                                   exact physical fit and
                                                   crimp quality not
                                                   verified

  Test resistors          4 × ELETEK RX24 100 Ω /  Selected/ordered per
                          100 W discussed          conversation;
                                                   accessible screenshot
                                                   shows 100 Ω / 100 W
                                                   option but quantity 1
                                                   on that screen;
                                                   physical receipt not
                                                   confirmed

  Resistor mounting       2 × aluminum sheet, 2 mm Selected/purchased per
  plates                  × 150 × 200 mm discussed conversation; no
                                                   physical assembly
                                                   evidence

  Thermal paste           GD900, 3 g               Selected

  Fasteners               M4 and M5 screw sets     User explicitly said
                                                   both sets were
                                                   purchased

  Terminal blocks         2 × covered 4-position,  Selected/purchased per
                          dual-row, 15 A / 600 V   conversation; actual
                          listing                  rating/receipt not
                                                   verified

  Enclosures              CPE IP65 255 × 200 × 120 Reported
                          mm and separate 150 ×    selected/purchased;
                          150 × 70 mm box          installed cable entries
                          discussed                not verified

  PV support stock        3 × 6-foot 4040          Reported purchased; not
                          extrusion profiles       assembled into
                                                   completed roof rack

  Extra extrusion         Fourth 6-foot profile    Not purchased due to
                          suggested                budget

  VAWT controller and     Exact controller and     Not selected/installed
  mast                    pole not confirmed       in the accessible
                                                   record
  ------------------------------------------------------------------------

## 10. Field validation and consultation context (not physical hardware tests)

The user reported the following fieldwork:

-   **16 BEMAC drivers in Manila** were interviewed. The user's
    recollection was that charging expenses were shouldered by their
    TODA, so they did not identify personal charging cost as a problem;
    the user also recalled no battery-theft incidents among these
    respondents.
-   **Two e-trike drivers in Malabon** were interviewed.
-   **One Malabon association president** completed a longer
    key-informant interview.
-   The interview responses/transcriptions had not yet been consolidated
    in the accessible conversation.
-   The LTO inquiry was still awaiting a response in the last reported
    update.

These groups must remain separate. BEMAC/Manila findings should not be
assumed to represent the Malabon vehicles, and the president must not be
counted as a driver respondent.

## 11. Confirmed / proposed / unresolved register

  -----------------------------------------------------------------------
  Topic                   Status                  Record
  ----------------------- ----------------------- -----------------------
  Two 200 W panels        CONFIRMED BY USER       One panel reported with
  acquired                REPORT                  internal cell damage

  Solar panel individual  USER-REPORTED TEST      Exact readings listed
  and series voltage                              in Section 6
  readings                                        

  Solar array power under NOT ESTABLISHED         No verified
  load                                            current/power/Wh data

  BEMAC roof dimensions   USER-REPORTED           2134 × 1385 mm
                          MEASUREMENT             

  Roof lip dimensions     USER-REPORTED           46--48 mm and 69--72
                          MEASUREMENT             mm; exact reference
                                                  should be checked

  Two-panel roof fit      CALCULATED              32.5 mm nominal side
                                                  clearance; 774 mm roof
                                                  length remaining

  Three 4040 extrusion    USER-REPORTED PURCHASE  Not a completed roof
  profiles                                        rack

  BEMAC battery busbar    PHOTO-SUPPORTED         Battery compartment and
  photos                                          high-current
                                                  connections visible

  BEMAC technician busbar THIRD-PARTY STATEMENT   Google Meet
  recommendation                                  recollection; no
                                                  transcript or written
                                                  approval

  M6 fastener from 10 mm  INFERRED                Must physically verify
  wrench                                          thread diameter/pitch

  Direct battery          NOT APPROVED OR TESTED  BMS/contactors/charge
  charging/bypass         IN THIS REGISTER        limits must be verified

  VAWT blades assembled   USER-REPORTED           No measured electrical
                                                  output established

  VAWT A/B/C resistance   INCONCLUSIVE            No readings recorded;
  and AC tests                                    meter display/test
                                                  setup missing

  VAWT 900 RPM            SELLER CLAIM            Meaning and source
                                                  specification not
                                                  verified

  CPE low-voltage         USER-REPORTED WORKING   Not complete integrated
  breadboard                                      CPE acceptance

  GPIO27 active-HIGH      USER-REPORTED           0 V OFF, 3--3.3 V ON
                          MEASUREMENT             

  ADS1115                 UNRESOLVED              User reported issues

  PZEM-017 loaded test    UNRESOLVED              No confirmed physical
                                                  result

  GPS / LTE end-to-end    NOT ESTABLISHED         Board identification
                                                  does not prove
                                                  communication

  Full integrated         NOT ESTABLISHED         No log supplied
  60-minute CPE run                               

  Mechanical frame /      NOT COMPLETE            Design and fabrication
  clamps / mast                                   evidence still needed
  -----------------------------------------------------------------------

## 12. Missing information needed to make this a complete laboratory record

Add the following when the team can retrieve its notebook, photos,
messages, or test logs:

1.  Date, time, location, tester, multimeter make/model, range, and
    probe configuration for each solar reading.
3.  Exact BEMAC technician name/role (if appropriate for the thesis),
    meeting date, exact wording, and any written follow-up or schematic.
    Do not invent quotations from the Google Meet.
4.  Battery module nameplate photos and datasheet; BMS/contactor/fuse
    labels; official BEMAC charging interface and charge limits.
5.  Exact measurement reference for the 46--48 mm roof-lip dimension and
    69--72 mm underhook dimension, with a photograph or dimensioned
    sketch.
6.  Actual weight of the PV panels, extrusion profiles, clamps, VAWT and
    mast.
7.  VAWT nameplate/manual, exact generator wiring, resistance meter
    range/display for each A/B/C pair, actual RPM/wind speed, and any
    controller/battery test records.
9.  ADS1115 diagnostic output and final I²C scan.
10. PZEM board revision and terminal labels, shunt orientation, actual
    loaded voltage/current/power/Wh logs.
11. GPS fix log and LTE network/backend delivery log.
12. CPE firmware v2.0.3 source hash/commit and the actual final
    wiring/acceptance log.
13. Any later status after 20 October 2026, including whether parts
    arrived, whether the frame or VAWT was tested again, and whether the
    October 28 defense occurred as planned.

## 13. Accessible source and attachment inventory

### User-uploaded photographs inspected

  -------------------------------------------------------------------------------------
  File                                              What it supports
  ------------------------------------------------- -----------------------------------
  `IMG_1523.jpeg`                                   BEMAC battery compartment and
                                                    high-current connection area

  `IMG_1524.jpeg`                                   Wider view of BEMAC battery
                                                    compartment and busbar/cable
                                                    arrangement

  `IMG_7650_still.jpeg`                             Closer view of BEMAC
                                                    busbar/high-current connection area

  `IMG_56CF9D5D-5338-4F67-B368-7B79E306A2B8.jpeg`   GY-521 board visibly marked
                                                    MPU-6050

  `image(20261011-141422).png`                      A7670E carrier board and external
                                                    antenna

  `image(20261011-141425).png`                      Reverse side of A7670E carrier
                                                    board and SIM slot

  `image(20261012-054554).png`                      Red lantern-style VAWT product
                                                    image; product photo, not test
                                                    evidence
  -------------------------------------------------------------------------------------

### Product/order screenshots inspected

  -----------------------------------------------------------------------
  File                                What it supports---and limitation
  ----------------------------------- -----------------------------------
  `image(20261012-051751).png`        Littelfuse 10EV015.ZXBDP
                                      product/order page; shows 15 A /
                                      500 VDC bolt-mount description and
                                      last purchased 11 October 2026

  `IMG_1601.png`                      ELETEK 100 W resistor listing with
                                      100 Ω option selected; not proof of
                                      four units received

  `IMG_1606.png`                      PZEM-017 + 50 A shunt + USB-RS485
                                      product image; not a completed
                                      meter test

  `IMG_1607.png`                      EHS-71 aluminum plate/heatsink
                                      listing; product listing, not
                                      physical assembly

  `IMG_1608.png`                      Aluminum sheet listing with 2 mm ×
                                      150 × 200 mm option visible

  `IMG_1609(1).png`                   Covered four-position dual-row
                                      terminal block listing

  `image(20261010-121154).png`        Copper cable-lug specification
                                      table

  `image(20261010-121218).png`        Cable-lug product listing and
                                      selected options

  `IMG_1603.jpeg`                     Enlarged cable-lug specification
                                      table

  `image(20261010-121242).png`,       Fuse product listings considered
  `image(20261010-123652).png`        during selection; not proof of
                                      installed protection
  -----------------------------------------------------------------------

### Text documents inspected

-   `cpe-changes-ai-handoff.md` --- user-uploaded CPE handoff prepared
    11 October 2026. It records the earlier firmware baseline and
    explicitly separates software checks from physical hardware
    acceptance.
-   `4104_PUP Design Project Revision Matrix.docx.md` --- user-uploaded
    revision matrix. It records the October 28, 2026 defense date and
    panel recommendations on field validation, wind feasibility/drag,
    LTO, canopy safety, rooftop loading, and CpE contribution.
-   `solair-progress-report-2026-10-10.md` --- listed as a user-uploaded
    file, but its contents were not readable in this session. It was not
    used as a source for specific claims.

### Sources not available for independent inspection

-   Google Meet recording/transcript with the BEMAC technician.
-   Written BEMAC charging-interface approval or official battery wiring
    schematic.
-   Complete BEMAC battery module/BMS/charger datasheets.
-   Complete PV panel defect inspection report.
-   VAWT manufacturer manual, nameplate photo, output curve and
    controller manual.
-   Complete dated test sheets, raw serial logs, and complete interview
    transcripts.
-   Current GitHub repository source audit. The repository/path and
    firmware v2.0.3 status were supplied by the user in chat, not
    independently inspected for this document.

------------------------------------------------------------------------

**Use this register as a source-of-truth inventory of what the team
reported and what the available images show.** Before inserting a value
into the final manuscript as a measured result, attach the original
dated test sheet or photograph where possible. Keep all unverified
recommendations, calculations, and seller claims labeled as such.
