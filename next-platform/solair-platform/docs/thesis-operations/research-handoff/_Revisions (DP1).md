## **Project Scope and Energy System Revisions**

| Panels | Panel Recommendation | Reason | Proposed Implementation | Expected Outcome |
| :---- | :---- | :---- | :---- | :---- |
| Sir Lorico, Sir Teña | Prioritize solar; remove VAWT from the installed prototype | Reduce installation complexity and vehicle loading concerns. | Use solar as the primary energy source; evaluate VAWT independently. | More feasible solar-focused system. |
| Sir Teña | Evaluate standalone VAWT feasibility | Determine potential wind energy contribution. | Measure wind turbine output and compare it with e-trike energy requirements. | Evidence-based wind feasibility assessment. |
| Sir Racusa | Check charging time, status, and indicators | Verify charging performance. | Measure charging time, voltage, current, and power; incorporate charging-status monitoring and status indicators. | Documented charging behavior. |
| Sir Racusa | Verify battery type and compatibility | Prevent unsuitable charging connections. | Review BEMAC battery/BMS specifications and charging requirements. | Safer charging configuration. |
| To verify | Evaluate input/output efficiency and net energy contribution | Establish actual energy benefits. | Calculate regulated output efficiency and delivered energy. | Quantifiable system performance. |
| Sir Cansino, Sir Lorico | Investigate a fallback/backup battery | Determine whether additional energy storage is beneficial when the main battery is fully charged or critically low. | Assess the feasibility, intended purpose, operating conditions, and electrical compatibility of a separate backup battery. \[FOR FEASIBILITY STUDY\] | Justified assessment of additional energy storage options. |
| Sir Lorico | Evaluate an optional charging port | Explore additional charging flexibility and convenience, such as charging a mobile phone or similar devices. | Assess the purpose, compatibility, safety, and feasibility of an additional charging interface. \[OPTIONAL / TO BE CONFIRMED\] | Determination of whether an additional charging port is practical. |

## 

## **Hardware, Security, and IoT Revisions**

| Panels | Panel Recommendation | Reason | Proposed Implementation | Expected Outcome |
| :---- | :---- | :---- | :---- | :---- |
| Sir Racusa | Evaluate the effect of the modification on the e-trike load, including vehicle loading and rooftop safety | Avoid excessive weight and unsafe mounting. | Calculate solar assembly weight and review BEMAC canopy measurements. Assess how the modification affects the e-trike load. \[SCOPE OF LOAD TO BE CONFIRMED\] | Documented mounting feasibility. |
| Sir Teña | Ensure waterproofing and security | Protect electrical components and the vehicle. | Review IP65 enclosure sealing, wiring, and cable protection. | Improved environmental and electrical safety. |
| Sir Racusa | Clarify anti-tamper versus mechanical locking | Avoid overstating theft-prevention capability. | Define motion/switch detection, alarms, and notifications separately from locking. | Clear anti-tamper functionality. |
| Sir Cansino | Identify current-monitoring sensors | Clarify data acquisition and hardware connections. | Label sensor modules and ESP32 interfaces in the block diagram. | Accurate hardware architecture. |
| Sir Lorico | Improve IoT tracking and notifications | Align proposed features with actual capabilities. | Test GPS/LTE communication, dashboard updates, and alerts. | Verifiable IoT monitoring. |
| Sir Lorico, Sir Teña | Consult LTO (permit requirements) and electrical experts on the solar system | Address vehicle and electrical safety requirements and provide the LTO consultation results requested by the panel. | After the system is completed and attached to the BEMAC, seek applicable guidance, including whether an LTO permit is required once the system is installed, and document compatibility findings and the consultation results for presentation to the panel. \[SCHEDULE TO BE CONFIRMED\] | Better-supported safety decisions and LTO consultation results ready for presentation after system completion. |
| Sir Cansino | Include critical battery-level notifications | Alert drivers when the main battery approaches a critically low charge level. | Evaluate methods for measuring battery condition, criteria for determining critical and warning levels, and how the driver is notified through the SolAir platform. \[METHOD AND THRESHOLDS TO BE CONFIRMED\] | Timely low-battery warnings to support charging decisions. |
| Sir Cansino | Validate battery percentage and estimated time-to-empty accuracy | The e-trike's existing battery indicator may still display two bars despite the battery being nearly depleted. | Investigate independent battery-level and time-to-empty (TTE) estimation methods; compare estimated TTE with measured battery conditions and actual runtime, including cases where the indicator shows two bars while the battery is nearly depleted. \[METHOD TO BE CONFIRMED\] | More reliable battery percentage and remaining operating-time estimates. |

## **Research Documentation, Testing, and Implementation Plan**

| Panels | Panel Recommendation | Reason | Proposed Implementation | Expected Outcome |
| :---- | :---- | :---- | :---- | :---- |
| All panelists | Revise thesis title, objectives, and scope | Reflect solar installation and separate wind research. | Update Chapters 1–3 to match the revised system. | Consistent thesis direction. |
| Sir Racusa, Sir Lorico, Sir Teña | Revise block, process, and research flowcharts and the conceptual framework | Align diagrams with actual methodology. | Update system architecture, workflows, and conceptual framework. | Accurate technical documentation. |
| Sir Racusa | Validate theft-related concerns | Support the need for anti-tamper features. | Review Manila driver interview findings. | Evidence-based security requirements. |
| Sir Racusa | Establish proper testing procedures | Support measurable performance claims. | Define charging, sensor, IoT, security, and VAWT evaluation metrics. | Reproducible performance evaluation. |
| Sir Teña | Add material sources and user manual | Improve technical traceability and usability. | Include source links, datasheets, component specifications, and operating instructions. | Complete technical documentation. |
| Sir Teña | Review switching arrangements | Evaluate alternative energy configurations without unnecessary complexity. | Assess possible switching arrangements and other alternatives alongside the separate backup-battery feasibility study; consult the adviser/EE. | Justified system design decisions. |
| Sir Teña | Conduct a self-check of the study | Ensure the revised study is complete and internally consistent. | Review the objectives, methodology, diagrams, and documentation for consistency with the revised scope. \[MEANING OF COMMENT TO BE CONFIRMED\] | Verified and consistent study documentation. |
| Sir Lorico | Limit the research location to Manila only | Maintain a consistent research location throughout the study. | Review SOP 1 and all other sections that mention Malabon, remove Malabon as a research location, and revise the text so that Manila is the only research location. | Consistent research location across the manuscript. |

# 

# **Panel Written Comments**

## **Panel 1 — J. Lorico (Lead Panel / Panel 1\)**

* **Final Verdict:** Passed with Minor Revision  
* **Written Comments / Recommendations:**  
  * SOLAR HARVESTING ONLY  
  * IF POSSIBLE, USE 2 BATTERIES (AS SPARE / EXTRA) — OFFER AN EXTRA PORT FOR CHARGING CELLPHONE, ETC. ? OPTIONAL  
  * PERMIT FROM LTO WHEN THE PROTO WILL BE INSTALLED  
  * IoT, NOTIFICATION  
  * FLOWCHART ? REVISE  
  * BLOCK DIAGRAM ?

## **Panel 2 — Jan Revelle P. Teña**

* **Final Verdict:** Passed with Minor Revision  
* **Written Comments / Recommendations:**  
  * Revised process flowchart, block diagram, and research flowchart  
  * Ensure waterproof of your study  
  * Add source link of materials requirement  
  * Ensure security of the prototype  
  * Revised conceptual framework  
  * Self check of your study?  
  * Safety and security of the vehicle  
  * User Manual of the study  
  * Focus only on the solar but consider switching  
  * Wind turbine still needed  
  * Consult EE on solar

## **Panel 3 — Sir Racusa (signed under Panel 1 slot on form)**

* **Final Verdict:** None checked  
* **Written Comments / Recommendations:**  
  * EVALUATION ON THE MODIFICATION OF THE E-TRIKE LOAD  
  * CHECK CHARGING TIME OF STATUS OF CHARGING  
  * STATUS INDICATORS OF CHARGING  
  * CHANGE FLOW CHART  
  * INCLUDE PROCESS FLOW CHART  
  * CHECK TYPE OF BATTERY TO CHARGE  
  * CHANGE FLOW CHART  
  * INCLUDE PROCESS FLOW CHART  
  * CHECK TYPE OF BATTERY TO CHARGE