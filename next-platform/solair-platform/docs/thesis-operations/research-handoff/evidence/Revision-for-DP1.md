# **SOLAIR Manuscript — Complete Revision Checklist**

For the October 17, 2026 submission | Chapters 1–3, appendices, technical design, and panelist recommendations

This checklist is based on the SOLAIR manuscript, the defense transcript, the group's panelist-deliverables document, and the previously prepared revision matrices. It distinguishes panelist-requested changes from additional technical and methodological corrections.

Priority guide: P0 — Critical: resolve before submission. P1 — High: revise before submission wherever possible. P2 — Follow-up: document as planned work if verification cannot be completed before the deadline.

## **A. Highest-priority corrections**

These are the issues most likely to affect the manuscript's credibility, feasibility, and consistency.

* P0 — Finalize one official project title. The panel questioned the phrase “IoT-based Hybrid Energy Harvesting” because IoT monitoring and actual harvesting control are different functions. Use the adviser-approved Computer Engineering-focused title consistently.  
* P0 — Correct the research location. Identify the Manila City Government Motorpool as the primary BEMAC 68VM site, with Malabon interview findings identified separately as supplementary context.  
* P0 — Update the problem statement using actual evidence. Distinguish verified charging problems, electricity costs, theft/tampering concerns, and operating practices from assumptions based only on related literature.  
* P0 — Correct the battery charging architecture. The proposed direct traction-battery bus-bar connection is not yet established as safe or compatible with BMS/VCU protection. (but no approved yet or precedence we can find because we are the first one that will do this in bemac e trike)  
* P0 — Remove 55.2 V as an assumed full-charge cutoff. Nominal battery voltage must not be treated as the verified charging termination voltage. (see the electrical and mechanical md file)  
* P0 — Reconcile the wind-charging design. The manuscript describes a common higher-voltage traction-battery bus, while the later adviser-directed configuration proposes wind charging into the existing 12 V auxiliary battery. These are materially different architectures; the final intended design requires the best path possible with dp1 priority.  
* P0 — Correct unsupported mechanical safety claims. The roof clamp, fourth extrusion, VAWT mast, rooftop loading and LTO compliance remain unverified.  
* P0 — Separate proposed features from tested features. Do not describe simulations, CAD drawings, calculated performance or future tests as completed implementation.  
* P0 — Align the SOP, Scope and Limitations, system diagrams, methodology, and testing procedures. They must describe the same system.  
* P0 — Complete the APA and reference audit. The previously prepared revision register identified this as unfinished.  
* P0 — Update the panelist revision matrix accurately. Mark revisions as completed only when the corresponding manuscript changes have actually been made.

The panelist records particularly emphasize the title and CpE contribution, field-based problem validation, charging-cost justification, wind feasibility, LTO compliance, revised RRL, and consistent methodology.

4104\_Deliverables.pdf

## **B. Panelist recommendations — complete checklist**

The panelist revision records contain 20 consolidated recommendations (R01–R20). Some already have corresponding manuscript sections, but several remain only partially addressed. The last four also include items from the group's deliverables record; their individual speaker attribution should be confirmed against the original defense transcript.

SOLAIR\_Revised\_Matrix\_With\_Deliverables.pdf

4104\_Deliverables.pdf

### **B1. Project title and Computer Engineering contribution**

* R01 — P0: Finalize the title to accurately reflect hybrid harvesting, edge computing, anti-tamper detection, and IoT tracking. Avoid describing harvesting itself as IoT-controlled unless that control exists.  
* R02 — P0: Strengthen the Computer Engineering contribution beyond hardware assembly and alarms. Explain the actual roles of sensor processing, data acquisition, embedded algorithms, communications, and software.  
* R16 — P1: Clarify the anti-tamper system's capabilities. Distinguish an audible alarm and remote notifications from physical battery locking or immobilization.

Panelist emphasis: Dr. Marasigan, Dr. Casuat, and Engr. Teña raised concerns about the project's title and its Computer Engineering focus.

### **B2. Problem validation and research justification**

* R04 — P0: Provide real evidence of battery theft, tampering, parking circumstances, charging practices, and operational problems.  
* R05 — P0: Reframe the energy problem around verified charging expenses and operational costs, rather than assuming experienced drivers suffer primarily from range anxiety.  
* R08 — P1: Connect each identified problem in the Statement of the Problem to the corresponding SOLAIR feature and measurable evaluation method.  
* R19 — P0: Organize and include available verified interview transcripts or evidence summaries, subject to consent and privacy requirements.

### **B3. Introduction, conceptual framework, and scope**

* R12 — P1: Ensure the Introduction follows the inverted-pyramid structure: broad context → local problem → existing approaches → research gap → proposed SOLAIR solution.  
* R17 — P1: Revise the Conceptual Framework to reflect actual validated problems, inputs, processes, and expected outputs.  
* R18 — P0: Update Scope and Limitations to reflect the real research site, selected respondents, realistic technical feasibility, and DP1/DP2 boundaries.

### **B4. Technical diagrams, calculations, and literature**

* R03 — P0: Clearly show voltage sensors, current sensors, charge controllers, ESP32, battery interfaces, and IoT connections in the system diagrams.  
* R10 — P1: Expand the RRL with BEMAC 68VM architecture, actual component locations, and mounting diagrams.  
* R11 — P1: Add traceable solar/wind sizing calculations, relevant technical standards, and comparable studies.

### **B5. Hardware feasibility and regulations**

* R06 — P0: Evaluate the VAWT at realistic e-trike operating speeds, including additional aerodynamic drag and its possible net-negative energy contribution.  
* R07 — P0: Identify applicable LTO modification, dimensional, mounting, and road-safety requirements. Do not claim approved compliance without evidence.  
* R15 — P0: Evaluate the additional rooftop weight, practical installation, canopy strength, and mechanical stability.  
* R09 — P1: Define measurable energy-harvesting criteria. Distinguish conversion efficiency, harvested energy, battery charging, and daily energy offset.

### **B6. Development methodology and documentation**

* R13 — P1: Explain the actual application of every V-Model development stage and its corresponding verification/validation stage.  
* R14 — P0: Use future tense for procedures that have not yet been performed. Do not present expected results as completed tests.  
* R20 — P0: Standardize references, figures, standards, manufacturer data, and material sources according to the required APA format.

Important: These are the complete consolidated panelist-revision items. The following sections identify additional inconsistencies found directly in the manuscript that should be fixed when implementing those recommendations.

## **C. Chapter 1 — The Problem and Its Setting**

Introduction, theoretical framework, conceptual framework, SOP, scope, significance, definitions

### **C1. Introduction and research problem**

* P0: Replace statements that the study focuses strictly on BEMAC units operating in Malabon. The actual BEMAC inspection and principal respondent group concern the Manila City Government Motorpool.  
* P0: Identify the primary research population precisely: BEMAC 68VM drivers associated with the selected Manila operation.  
* P0: Separate the 16 reported Manila BEMAC driver interviews from the two Malabon NWOW interviews and the TODA president/key-informant interview.  
* P0: Verify who actually pays for electricity. Do not assume every driver personally shoulders grid-charging expenses.  
* P0: Remove or qualify the statement that daily energy use exceeding nominal battery capacity inevitably forces mid-shift charging. That conclusion needs operational evidence.  
* P0: Replace unsupported claims that theft is widespread, commonly occurs at certain parking locations, or causes a quantified income loss.  
* P1: Verify battery and replacement-cost figures. Distinguish one Toshiba battery unit, a complete battery set, and other vehicle components.  
* P1: Explain why combining renewable-energy monitoring with security is appropriate for this particular BEMAC application.  
* P1: Retain the inverted-pyramid format already present, but ensure its local facts and conclusions are supported.

The uploaded Introduction currently makes several claims about Malabon deployment, mid-shift charging, individual payment of electricity, and battery theft that require stronger site-specific support.

4104\_Manuscript(4).pdf

### **C2. Theoretical Framework**

* P1: Check that each theory is directly connected to a SOLAIR subsystem and an actual test.  
* P1: Distinguish energy harvesting from software monitoring and battery charging control.  
* P1: Verify all statements about the wind controller's electromagnetic braking. Its operating behavior has not yet been demonstrated.  
* P1: Ensure the IoT architecture reflects the actual communication implementation rather than an assumed completed LTE/MQTT system.  
* P1: Distinguish use of an IP65-rated enclosure from certification of the complete assembled device.  
* P1: Check consistency of the ISO/IEC 25010 quality characteristics throughout the manuscript.

### **C3. Conceptual Framework**

* P0: Update the Input–Process–Output diagram to use the actual research location and validated operational problems.  
* P1: Revise the inputs to reflect actual renewable-energy components, electrical measurements, security sensors, and user requirements.  
* P1: Distinguish intended outputs from confirmed prototype capabilities.  
* P1: Align conceptual diagrams with the final charging architecture and V-Model.  
* P1: Remove any implication that vehicle charging, wind generation, forecasting accuracy, or 12-hour backup operation has already been proven.

### **C4. Statement of the Problem**

* P0: Correct the geographic wording of SOP 1 and specify which respondent groups answer each subquestion.  
* P0: Ensure SOP 4.2 evaluates the actual intended solar and wind charging paths.  
* P0: Resolve SOP 4.4's use of MAE/RMSE versus the MAPE used in the scope and testing protocol.  
* P1: Clarify how LTO and structural constraints are assessed without implying regulatory approval.  
* P1: Identify specific proposed system features and measurable performance variables.  
* P1: Confirm whether predictive traction-battery depletion forecasting remains a feasible deliverable.

### **C5. Scope and Limitations**

* P0: Replace Malabon-primary vehicle deployment claims with the actual Manila-primary scope.  
* P0: Replace the assertion that four truck-topper clamps form an approved secure mounting arrangement.  
* P0: Revise the claim that the rooftop frame is already engineered to comply with LTO requirements.  
* P0: Explicitly state that direct BEMAC traction-battery charging remains subject to approved specifications and BMS/VCU interface verification.  
* P0: Confirm whether the VAWT will charge the existing 12 V auxiliary battery rather than share the traction-battery charging bus.  
* P1: Identify which tests can be completed on the bench and which require approved vehicle access.  
* P1: Differentiate DP1 design/prototype deliverables from later DP2 vehicle integration.  
* P1: Clarify whether the software scope is a single-vehicle dashboard or a fleet/multi-role platform.  
* P1: State limitations relating to solar irradiance, wind speed, vehicle weight, battery access, communication coverage, and prototype maturity.

The current Scope and Limitations still names truck-topper clamps and a direct 55.2 V VCU-bypass charging arrangement. Those claims need particular attention.

4104\_Manuscript(4).pdf

## **D. Chapter 2 — Review of Related Literature and Studies**

* P1: Add or strengthen literature specifically discussing the BEMAC 68VM and similar Philippine e-trikes.  
* P1: Incorporate the previous TSU BEMAC solar-charger study and clearly distinguish its three-panel implementation from SOLAIR.  
* P1: Discuss the TSU study's fabricated GI-pipe braces and aluminum rails as a relevant prior mounting approach, without assuming the attachment method was non-invasive.  
* P1: Add an annotated BEMAC component-location diagram using actual observations where available.  
* P1: Include literature on vehicle battery management, manufacturer charging interfaces, and DC charging protection.  
* P1: Include appropriate solar MPPT and solar-panel sizing computations using the actual 2 × 200 W modules.  
* P1: Explain wind power, rated wind speed, starting speed, realistic vehicle airflow, and drag.  
* P1: Include literature or engineering guidance on lightweight rooftop structures, removable mounts, vibration, and uplift.  
* P1: Clarify the role of the PWA, ESP32 edge computing, GPS and LTE in the proposed system.  
* P1: Check that all named technical standards are accurately cited and applicable.  
* P1: Strengthen the synthesis by identifying what previous studies achieved, what SOLAIR proposes to add, and what remains uncertain.  
* P2: Include more supporting figures only when they are relevant, correctly attributed, and properly captioned.

Avoid: Adding unrelated literature simply to increase the RRL's length. The panelists specifically wanted meaningful technical evidence, diagrams, and calculations.

## **E. Chapter 3 — Research Design and Methodology**

### **E1. Research design and respondent selection**

* P0: Reconcile the manuscript's “Mixed-Quantitative Research” description with the actual use of interviews and engineering measurements.  
* P0: Decide whether SOP 1 uses qualitative interviews, structured quantitative questionnaires, or both. Describe the methods accurately.  
* P0: Remove the statement that closed-ended questionnaires replace open-ended interviews if interviews were actually conducted.  
* P0: Correct the sampling location and population from Malabon BEMAC operators to the actual eligible Manila BEMAC respondents.  
* P1: Describe the use of purposive/criterion-based sampling, if that is the actual respondent-selection method.  
* P1: Explain inclusion/exclusion criteria and how participants were recruited.  
* P1: Separate driver interview respondents, key informants, questionnaire validators, and eventual system acceptability evaluators.  
* P1: Explain how interview responses will be transcribed, anonymized, coded, and summarized.  
* P1: Ensure the reported sample size matches the actual completed data collection.  
* P1: Avoid claiming population-wide statistical representativeness from purposively selected respondents.

The actual methodology describes a mixed-quantitative approach and a structured questionnaire that replaces qualitative interviews, making this one of the clearest sections requiring revision.

4104\_Manuscript(4).pdf

### **E2. Research instruments**

* P0: Include or reference the actual interview guide used during field data collection.  
* P0: Attach available verified interview evidence; do not invent missing transcripts.  
* P1: Align every questionnaire item with the SOP and actual respondent group.  
* P1: Clarify that a questionnaire about perceived electrical safety cannot establish that the charging connection is technically safe.  
* P1: Separate baseline operational questionnaires from post-prototype ISO/IEC 25010 evaluations.  
* P1: Retain the manuscript's planned three content validators only if that process will actually be performed.  
* P1: Specify how research instruments will be validated, administered, and analyzed.  
* P1: Clarify participant consent, confidentiality, and treatment of sensitive theft information.

### **E3. V-Model application**

* P1: Map requirement analysis to acceptance testing.  
* P1: Map system design to integration/system testing.  
* P1: Map subsystem design to subsystem verification.  
* P1: Map module implementation to unit testing.  
* P1: Give actual SOLAIR examples: ESP32, MPU6050, switches, siren, power sensing, GPS, LTE, solar controller, wind controller, and dashboard.  
* P1: Provide specific evidence or passing criteria for each stage.  
* P0: Change unperformed development and test actions to future tense.

### **E4. Multiple constraints and design selection**

* P1: Explain how the weights of 30% economic feasibility, 40% security/reliability, and 30% development complexity were chosen.  
* P1: State whether design-comparison scores are engineering judgments, questionnaire outcomes, or measured results.  
* P1: Avoid treating the selected design's numerical scores as proof of physical compliance or demonstrated performance.  
* P1: Reconcile the multiple-constraint tables with the actual budget and purchased hardware.  
* P1: Reevaluate any design advantage that depends on an unverified vehicle charging or rooftop connection.

## **F. Electrical Safety and Charging Architecture**

Critical feasibility corrections affecting the system block diagram and methodology. Update the figures and diagrams

### **F1. Solar charging**

* P0: State the correct solar-array nameplate values: 400 W total, 39.4 V Vmp, and 48.16 V Voc when the two panels are connected in series.  
* P0: Correct the assumption that nominal 55.2 V is the verified full-charge threshold.  
* P0: Remove claims that the MPT-7210A alone guarantees BEMAC battery overcharge protection.  
* P0: Do not describe bus-bar charging that bypasses the native VCU as a verified safe integration.  
* P0: Include the requirement for a reviewed battery-compatible charging interface, including charge-inhibit or protection coordination.  
* P1: Identify the actual MPPT model and distinguish advertised specifications from verified operation.  
* P1: Align breaker, fuse, conductor, connector, and protective-device specifications with the actual purchased materials.  
* P1: Distinguish electrical harvesting measurements from energy successfully transferred into the traction battery.  
* P1: Document the visibly damaged solar panel as an inspection and testing limitation.

### **F2. Wind charging**

* P0: Resolve the manuscript's wind-controller description as 48 V/55.2 V charging versus the purchased 24 V-rated VAWT and proposed charging of the existing 12 V battery.  
* P0: If the adviser approves wind-to-12 V charging, redraw the system architecture as two separate charging paths rather than two controllers converging on a common traction bus.  
* P0: Verify the included wind controller's actual battery-voltage support before specifying it as a 12 V charger.  
* P0: Include the need to evaluate its interaction with the BEMAC's existing 12 V auxiliary supply and factory DC-DC converter.  
* P1: Verify how the controller handles a full battery, loss of load, braking, and turbine overspeed.  
* P1: Treat the advertised 300 W rating as a specification, not demonstrated output.

### **F3. Sensing and power supply**

* P0: Correct the power diagram so that each sensor measures a clearly identified circuit or branch.  
* P0: Do not claim that the ACS758 on the harvesting line measures all traction-motor current.  
* P1: Add the PZEM-017/50 A shunt to the design if it is part of the final intended measurement architecture.  
* P1: Verify ESP32 ADC input protection, divider ratios, sensor supply compatibility, and isolation claims.  
* P1: Clarify the power-supply method for the ESP32, LTE module, siren, and backup source.  
* P1: Reconcile the manuscript's TP4056/18650 backup arrangement with the actual auxiliary-power design.  
* P1: Do not call the purchased fuse, circuit breaker, or isolator battery-management protection.

## **G. Mechanical Design, Rooftop Structure, and VAWT Mounting**

* P0: Replace the final-sounding description of four heavy-duty truck-topper clamps with a proposed removable attachment requiring verification.  
* P0: Do not identify C-clamps, generic gutter clamps, or custom J-hooks as approved mounting hardware.  
* P0: Add actual BEMAC roof measurements: 2,134 mm length × 1,385 mm width.  
* P0: Correct the vehicle-height value where it conflicts with the measured 1,804 mm.  
* P0: Show the proposed landscape orientation of the two panels, approximately 1,320 mm wide × 1,340 mm long before panel gaps.  
* P0: Correct rack drawings or cutting lists specifying 2,000 mm longitudinal members if the purchased pieces are only 1,829 mm.  
* P1: Clarify the proposed two-rail versus four-member 4040 frame design.  
* P1: State that a fourth 4040 extrusion is a conditional material requirement, not yet a confirmed purchase.  
* P1: Correct diagrams that show full-length 1,829 mm transverse members contained within a 1,385 mm roof width.  
* P1: Include the roof-lip geometry: approximately 69–72 mm depth, 19–20 mm front underside ledge, and 40–44 mm middle/rear ledges.  
* P1: Explain why the raised underside feature complicates standard clamp engagement.  
* P1: Label roof-edge clamp illustrations as conceptual and not structurally validated.  
* P1: Include the estimated rooftop assembly mass only as an unverified estimate until components are weighed.  
* P1: Add the required assessment of roof-load capacity, wind uplift, cornering, braking, vibration, and attachment fatigue.  
* P0: Correct the VAWT placement illustration where the 840 mm rotor cannot fit within the nominal remaining roof length at the same panel elevation.  
* P1: Include the approximate 840 mm rotor diameter and 590 mm height, and verify the actual turbine mass/mast dimensions.  
* P1: Describe the elevated rear VAWT mast as a proposed option, not a proven safe installation.  
* P1: Reconsider the manuscript's forward-crossbeam VAWT placement against the newer mechanical concept.  
* P1: Clarify that the 40 mm ventilation gap is a proposed clearance requiring measurement.  
* P1: Finalize the IP65 enclosure location or label it as preliminary.  
* P1: Distinguish owner permission, LTO-related requirements, mechanical review, and demonstrated roadworthiness.

This category is especially important: The manuscript currently describes the truck-topper clamps as installed structural components with manufacturer-specified tightening, although no final clamp product, load rating, or attachment design has been verified.

4104\_Manuscript(4).pdf

## **H. Computer Engineering, Embedded Hardware, and Software**

### **H1. Actual CPE hardware**

* P0: Update the anti-tamper actuator design to match the actual prototype: ESP32, MPU6050, two microswitches, MOSFET driver, 12 V siren, and appropriate power regulation.  
* P1: Reconcile the manuscript's 2N2222-driven 120 dB piezo buzzer with the actual 12 V siren and HW-548 switching arrangement.  
* P1: Identify actual ESP32 GPIO connections only where they have been confirmed.  
* P1: Clarify the function of the two tamper microswitches.  
* P1: Distinguish tested MPU6050 readings and siren operation from untested complete intrusion classification.  
* P1: Verify or mark pending the integration of GPS, LTE, current sensing, voltage sensing, and backup power.  
* P1: Review A7670E module power and UART interface compatibility before presenting a completed connection schematic.

### **H2. Firmware and security algorithms**

* P0: Clarify whether the manuscript's full FreeRTOS multitasking implementation exists or remains proposed.  
* P1: Align the documented sensor sampling frequency and edge-processing rates with the actual firmware.  
* P1: Define the anti-tamper classification conditions, thresholds, and calibration process.  
* P1: Clarify manual arming/disarming, automatic arming, alarm triggering, and reset behavior.  
* P1: Explain how the microswitch events interact with the MPU6050-based classification.  
* P1: Define fail-safe behavior during ESP32 restart, loss of power, and lost communication.  
* P1: Remove unsupported descriptions of machine learning or predictive model training if only mathematical forecasting is proposed.

### **H3. PWA, IoT, and communications**

* P0: Reconcile MQTT/LTE/SMS in the manuscript with the actual software architecture and currently implemented communications.  
* P0: State which dashboard information comes from genuine sensors and which is simulated or placeholder data.  
* P1: Decide whether the manuscript will describe a single-node interface or multi-role/fleet functionality.  
* P1: Align the PWA screenshots with the functions genuinely intended for the thesis.  
* P1: Distinguish manual alarm controls from actual remote vehicle immobilization.  
* P1: Explain how GPS data, electrical telemetry, and tamper events reach the application.  
* P1: Clarify that SMS may remain possible during some data-service interruptions but not when cellular service is completely unavailable.  
* P1: Identify the authentication, user-access, and data-protection mechanisms to be implemented and tested.  
* P1: Mark unverified LTE connectivity and end-to-end notifications as pending.

## **I. Mathematical Equations and Technical Computations**

The mathematical section contains several specific errors or inconsistencies that should not be overlooked.

4104\_Manuscript(4).pdf

| Priority | Equation or metric | Required correction |
| ----- | ----- | ----- |
| P0 | VAWT net-power equation | The Statistical Treatment section adds the mass-related power penalty rather than subtracting it. Reconcile the formula with the later testing protocol, which subtracts both drag and mass penalties. |
| P0 | Recall formula | Replace the incorrect denominator `TP + FP` with `TP + FN`. |
| P0 | Frequency and percentage formula | The description defines `P` as harvested energy in Wh even though the equation calculates a percentage of responses. Correct the variable definition. |
| P0 | MAE/RMSE versus MAPE | Choose and consistently define the forecast evaluation metrics across the SOP, Scope, Statistical Treatment, and testing protocol. |
| P0 | 44.0 V low-voltage cutoff | Do not treat this as the confirmed BEMAC operating cutoff without manufacturer or authorized technical evidence. |
| P0 | 55.2 V charging threshold | Correct the use of nominal battery voltage as a full-charge threshold. |
| P1 | State-of-charge calculation | Confirm battery capacity, initial SoC, measurement access, current sign convention, and the availability of actual traction-load current. |
| P1 | TTE equation | Explain what happens when net load current approaches zero, and validate the assumptions used for the forecast. |
| P1 | Percentage error | Define the calibrated/reference value consistently and account for zero or near-zero reference values. |
| P1 | Energy calculation | For varying voltage and current, use sampled power integrated over time rather than assuming a constant `E = VIt`. |
| P1 | Energy savings | Explain the difference between harvested Wh, charger output Wh, energy delivered to a battery, grid energy offset, and monetary savings. |
| P1 | Solar sizing | Verify the panel electrical ratings, series voltage and current, controller input range, and expected conversion losses. |
| P1 | Wind sizing | Distinguish wind power available in the airflow, turbine mechanical power, electrical output, and additional vehicle propulsion losses. |
| P1 | Aerodynamic calculations | Document assumptions for air density, drag coefficient, frontal area, relative wind speed, and vehicle velocity. |
| P1 | Acceptance scoring | Reconcile the ISO/IEC 25010 Likert interpretation ranges with the overall passing threshold. The protocol currently uses a mean of 2.41 while describing high acceptability, which does not match its earlier scale. |
| P1 | Percentage/efficiency thresholds | Explain and justify the 12–15% daily energy offset, efficiency benchmarks, and any other targets rather than treating them as automatically achievable. |

## **J. Testing Protocols and Experimental Validation**

### **J1. Hardware testing**

* P0: Clarify which tests have actually been completed versus merely planned.  
* P0: Remove claims of completed road trials where supporting test data does not exist.  
* P1: Include safe, controlled solar output measurements: voltage, current, power, accumulated energy, and test conditions.  
* P1: Identify the limitations of the available resistor-load test arrangement; it cannot automatically demonstrate the full rated 400 W.  
* P1: Clarify whether the solar MPPT supports the proposed battery-free resistive load testing mode.  
* P1: Establish a separate test plan for the VAWT and wind controller.  
* P1: Distinguish an unloaded turbine test from actual charging and net-positive vehicle energy.  
* P1: Ensure a moving-vehicle test is conditional on mechanical safety review and vehicle-owner authorization.

### **J2. Anti-tamper testing**

* P1: Retain the proposed 100-trial testing design only if it remains achievable and adviser-approved.  
* P1: Clearly separate 50 benign and 50 simulated tamper events.  
* P1: Correct the precision, recall, accuracy, and false-alarm calculations.  
* P1: Define realistic and reproducible test conditions.  
* P1: Keep the accuracy ≥90% and FAR ≤5% thresholds as proposed acceptance criteria until actual testing is conducted.

### **J3. Communications and resilience**

* P1: Define a feasible end-to-end latency measurement method using synchronized timestamps.  
* P1: Clarify the 30-trial MQTT/communications evaluation and 30-trial SMS evaluation.  
* P1: Distinguish laboratory Wi-Fi tests from actual LTE field tests.  
* P1: Reevaluate the claimed 12-hour continuous backup operation against actual system power consumption and available battery capacity.  
* P1: Do not present the backup battery as maintaining GPS/LTE operation for 12 hours without measurements.

### **J4. Battery forecasting and weatherproofing**

* P0: Do not schedule traction-battery discharge to an assumed 44 V cutoff as though it were an approved procedure.  
* P1: Replace unsafe or currently infeasible battery-discharge testing assumptions with an approved or conditional validation method.  
* P1: Define the reference measurements needed for meaningful TTE accuracy evaluation.  
* P1: Differentiate enclosure inspection from full IEC 60529/IP65 compliance testing.  
* P1: Describe dust/water testing only under suitable controlled conditions and with the electronics appropriately protected.  
* P1: Clarify that IP65 of an empty enclosure does not automatically prove IP65 of the modified assembly.

### **J5. ISO/IEC 25010 evaluation**

* P1: Conduct user-acceptability evaluation only after presenting actual system functionality.  
* P1: Specify evaluator selection and separate technical experts from end users.  
* P1: Verify content validation of the evaluation questionnaire.  
* P1: Correct inconsistent passing thresholds and quality-characteristic labels.  
* P1: Do not use Likert-scale perception scores to establish electrical safety or roadworthiness.

## **K. Appendices, Tables, Figures, References, and Formatting**

### **K1. Tables and figures**

* P0: Correct the Table of Contents page numbers. The current contents page lists Chapter 3 as page 51 even though the manuscript's Chapter 3 begins at printed page 58\.  
* P0: Recheck the references and appendices pagination. The current contents entries do not correspond consistently to the later pages.  
* P0: Update the List of Tables and List of Figures after all revisions.  
* P0: Remove duplicated or conflicting table numbers. The methodology introduces experimental logs as Tables 1–4, while the List of Tables starts again with a different Table 1\.  
* P1: Check figure numbering and captions, including the three Figure 10 process flowcharts.  
* P1: Correct the apparent IEC605029 typo in the list of figures to the properly identified IEC 60529 standard.  
* P1: Replace outdated block diagrams after finalizing the battery and wind-charging architecture.  
* P1: Update the dimensional rooftop CAD figures to match the actual 4040 materials and BEMAC measurements.  
* P1: Label CAD renders as proposed design illustrations, not photographs of completed installations.  
* P1: Clearly identify illustrations borrowed or adapted from external studies.  
* P1: Update the bill of materials to distinguish purchased, required, optional, and proposed components.

### **K2. Actual evidence and appendices**

* P0: Add the available field interview evidence and relevant permission/consent documentation.  
* P1: Include actual motorpool measurements and observations.  
* P1: Use available actual component photographs where appropriate.  
* P1: Include actual wiring or component-test evidence only for completed and documented tests.  
* P1: Keep test logs blank or clearly labeled as templates if measurements have not yet been collected.  
* P1: Remove prefilled values such as “Active” or “Operational” from proposed 12-hour backup test logs unless they are genuine results.  
* P1: Ensure each appendix is referenced from the appropriate chapter.

### **K3. Citations and document quality**

* P0: Check that every in-text citation has a matching reference-list entry.  
* P0: Check that every reference-list entry is authentic, retrievable, and relevant.  
* P0: Verify quotations and numerical claims from the cited sources.  
* P0: Correct APA formatting of author names, dates, titles, journal information, URLs, and DOIs.  
* P1: Check the sources of vehicle specifications, manufacturer datasheets, technical standards, and legal statements.  
* P1: Correct inconsistent terms such as SolAir/SOLAIR, wind controller descriptions, and charging-bus labels.  
* P1: Review grammar, sentence fragments, table formatting, spacing, and unusual stray characters.  
* P1: Remove repeated claims across chapters that have been superseded by the revised design.  
* P1: Check that all revised diagrams and equations still match their surrounding paragraphs.  
* P1: Export and inspect the final PDF after updating page numbers and contents.

The revision register specifically identifies the Manila-primary correction and APA audit as unfinished, and cautions against marking unperformed tests or unimplemented edits as complete.

SOLAIR\_Pending\_Revisions.pdf

## **L. Final revision matrix and submission requirements**

* P0: Confirm the finalized title with the adviser.  
* P0: Confirm the correct date of the earlier defense that generated the panelist comments. Do not incorrectly use October 28, 2026, merely because it is the upcoming DP1 defense.  
* P0: Preserve all original panelist concerns in the formal revision matrix.  
* P0: Differentiate changes already present in the manuscript, changes made during this revision, and work requiring future testing.  
* P0: Do not mark field validation, BEMAC battery charging, VAWT road testing, LTO compliance, or mounting safety as completed without the required evidence.  
* P1: Confirm which panelist comments came from the transcript and which came from the group's deliverables summary.  
* P1: Use correct manuscript page references after repagination.  
* P1: Obtain adviser verification/signature only according to the actual required approval process.  
* P1: Maintain one master edited manuscript to avoid submitting an older version.

## **M. Recommended work order before tomorrow's deadline**

Since October 17 is tomorrow, the main priority should be correcting technically misleading claims and manuscript contradictions, rather than attempting new physical experiments merely to satisfy wording already written in the document.

| Order | Task | Expected result |
| ----- | ----- | ----- |
| 1 | Finalize title, research location, respondents, and SOP | Consistent Chapter 1 |
| 2 | Resolve the intended solar and wind charging architecture with the adviser | One technically coherent proposed system |
| 3 | Correct bus-bar safety, 55.2 V claims, clamps, VAWT mounting, and LTO language | No unsupported safety or compliance assertions |
| 4 | Reconcile interviews, questionnaires, V-Model, and proposed test tense | Defensible Chapter 3 methodology |
| 5 | Correct calculation errors and SOP/test-metric inconsistencies | Consistent quantitative evaluation |
| 6 | Update all affected block diagrams, CAD figures, hardware lists, and appendices | Matching technical documentation |
| 7 | Incorporate available genuine interview and prototype evidence | Panelist-backed problem validation |
| 8 | Audit citations, tables, figures, contents, and revision matrix | Submission-ready manuscript |
| 9 | Conduct final group/adviser review and PDF quality check | Final version for October 17 |

### **The five decisions that must not remain contradictory**

Before final submission, obtain a single agreed answer to these:

1. Energy routing: Solar to the BEMAC traction battery and wind to its existing 12 V auxiliary battery, or the original combined 55.2 V architecture?  
2. Mechanical installation: Proposed roof-edge clamps only, or a different reviewed attachment approach? Can vehicle mounting honestly be claimed as part of DP1?  
3. Predictive analytics: Is actual traction SoC/TTE measurable with the available sensor access, or must that functionality remain conditional?  
4. Research methodology: How are the completed Manila interviews incorporated alongside the planned numerical questionnaires and experimental tests?  
5. DP1 versus DP2: Which functions are planned, which have actually been demonstrated, and which require further approval or testing?

Final recommendation: Concentrate first on the P0 items, especially scope consistency, panelist problem validation, electrical safety, mechanical safety, research methodology, and mathematical errors. Keep any validation that cannot be completed truthfully described as future work. A technically honest manuscript with clearly identified limitations is stronger than a manuscript that claims a complete, approved solar–wind vehicle installation without supporting evidence.

