# SOLTRIKE (formerly SOLAIR) — Complete DP1 Defense Panel Revision Matrix Tracker

**Source:** Consolidated DP1 revision matrix (`docs/thesis-operations/research-handoff/_Revisions (DP1).md`, moved into repo 9 December 2026)  
**Official Locked Title (9 Dec 2026):** **`SOLTRIKE: Solar Energy Harvesting with Predictive Battery Analytics and Edge-Computed Anti-Tamper IoT Monitoring for Manila Commuter E-Trikes`**  
**Verdicts Recorded:** Panel 1 (J. Lorico) — *Passed with Minor Revision*; Panel 2 (Jan Revelle P. Teña) — *Passed with Minor Revision*; Panel 3 (Sir Racusa) — *Written comments recorded*; plus Sir Cansino's recorded recommendations.

---

## 1. Master 23-Item Panel Matrix (Mapped to Owner, Workstream & Status)

| # | Panelist(s) | Panel Recommendation | Workstream | Current Status (8 Dec 2026) | Evidence / Artifact |
|---|---|---|---|---|---|
| **1** | Sir Lorico, Sir Teña | Prioritize solar; remove VAWT from the installed prototype | Scope / Mechanical / Paper | **DONE (Design & Plan)**; Manuscript edit queued | Solar-first `BEMAC_68VM_MECHANICAL_INTEGRATION.png` (zero roof overhang); `TITLE_AND_SCOPE_REVISION.md` |
| **2** | Sir Teña | Evaluate standalone VAWT feasibility | Hardware (F2F) / Ch. 4 | **QUEUED (Face-to-Face)** | Updated 4-step no-fan/no-anemometer protocol (`04_vawt_standalone_multimeter_triage.png`); static `200 Ω` fault check queued for F2F |
| **3** | Sir Racusa | Check charging time, status, and indicators | App Backend + Hardware (F2F) | **IMPLEMENTED IN APP**; Bench readings pending F2F | `estimateBattery().charging` (`status`, `charging_minutes`, `latest_net_power_w`, `indicator_label`) in `packages/research` & `BatterySummary.tsx` |
| **4** | Sir Racusa | Verify battery type and compatibility | Feasibility / EE / Beta | **DRAFTED (Remote)**; OEM/Motorpool confirmation in Beta | `DP1_FEASIBILITY_AND_EE_CONSULTATION_BRIEF.md` (Toshiba SCiB 12S 2S2P `55.2 V / 80 Ah` LTO chemistry & BMS limits) |
| **5** | To verify | Evaluate input/output efficiency and net energy contribution | App + Alpha/Beta Trials | **READY IN APP**; Physical runs pending F2F | `recorded_energy` + `energy_trial` (`solar_only_net_wh`, `hybrid_net_wh`, `vehicle_net_benefit_wh`) + `ALPHA_HARDWARE_FIX_AND_TEST_LOGBOOK.md` |
| **6** | Sir Cansino, Sir Lorico | Investigate a fallback/backup battery `[FOR FEASIBILITY STUDY]` | Remote Feasibility + Paper | **DONE (Quantitative Non-Feasibility Proof)** | `DP1_FEASIBILITY_AND_EE_CONSULTATION_BRIEF.md` (Sec. 1: Budget >₱50k cap, SCiB mismatch, +25–45 kg mass & OEM safety proof) |
| **7** | Sir Lorico | Evaluate an optional charging port (e.g., phone) `[OPTIONAL / TO BE CONFIRMED]` | Remote Feasibility + Paper | **DRAFTED (Remote)** | `DP1_FEASIBILITY_AND_EE_CONSULTATION_BRIEF.md` (Sec. 2: Safe fused 5 V USB DC-DC buck option & decision criteria) |
| **8** | Sir Racusa | Evaluate effect of modification on e-trike load & rooftop safety `[SCOPE OF LOAD TO BE CONFIRMED]` | Mechanical / Beta | **DRAFTED (Remote)**; Actual scale weigh-in at Beta | `BEMAC_68VM_MECHANICAL_INTEGRATION.png` + `DP1_FEASIBILITY_AND_EE_CONSULTATION_BRIEF.md` (Sec. 3: Mass budget vs. 385 kg BEMAC payload) |
| **9** | Sir Teña | Ensure waterproofing and security | Hardware (F2F) / SOP 4.1 | **PROCEDURE READY**; Physical SOP 4.1 test pending F2F | IP65 boxes (`255×200×120` ×2, `150×150×70`), PG cable glands, Protocol 4.1 logbook |
| **10** | Sir Racusa | Clarify anti-tamper vs. mechanical locking | Paper / App Scope | **DRAFTED (Remote)**; Manuscript edit queued | `DP1_FEASIBILITY_AND_EE_CONSULTATION_BRIEF.md` (Sec. 4: Explicit boundary — sensors/alarm/IoT alerts ≠ mechanical steering/wheel lock) |
| **11** | Sir Cansino | Identify current-monitoring sensors in block diagram | Electrical Diagram / Hardware | **DONE (Sensor Locked & Labelled!)** | `YHDC HSTS016L-100A` + `PZEM-017` labelled with exact pins on `BEMAC_68VM_ELECTRICAL_SYSTEM_ARCHITECTURE.png` + Visual Guide 5 |
| **12** | Sir Lorico | Improve IoT tracking and notifications | App Backend + Firmware | **HARDENED IN CODE**; Live LTE/Railway bench pending F2F | SOP 4.5 clock-synced wireless latency + battery alerts + live GPS/LTE ingestion verified in 33+ test suites |
| **13** | Sir Lorico, Sir Teña | Consult LTO (permit requirements) and electrical experts (EE) on solar `[SCHEDULE TO BE CONFIRMED]` | Governance / EE / Beta | **PACKETS READY (Remote)**; Execute LTO post-BEMAC fitment | `BETA_PERMISSIONS_WAIVER_LTO_PACKET.md` + EE Consultation Brief (`DP1_FEASIBILITY_AND_EE_CONSULTATION_BRIEF.md` Sec. 5) |
| **14** | Sir Cansino | Include critical battery-level notifications `[METHOD AND THRESHOLDS TO BE CONFIRMED]` | App Backend + UI | **IMPLEMENTED IN APP**; Calibrated sensor pending F2F | `estimateBattery().battery_alert` (`warning` / `critical` strictly from coulomb-counted SOC) wired into `server/notifications.ts` & `BatterySummary.tsx` |
| **15** | Sir Cansino | Validate battery % & TTE accuracy (addressing stock dash showing 2 bars when nearly empty) `[METHOD TO BE CONFIRMED]` | App Backend + SOP 4.4 | **IMPLEMENTED IN APP**; Controlled discharge trials pending F2F | Coulomb-counting SOC/TTE + frozen predictions + optional `dashboard_bars_observed` field on `forecast_outcome` |
| **16** | All panelists | Revise thesis title, objectives, and scope | Manuscript (Ch. 1–3) | **TITLE LOCKED (`SOLTRIKE`, 9 Dec 2026)**; Ready to apply in live Google Docs batch | `TITLE_AND_SCOPE_REVISION.md` + updated `SOLTRIKE` diagrams, User Manual PDF v1.1 & `manuscript-app` Panel Follow-Up |
| **17** | Sir Racusa, Sir Lorico, Sir Teña | Revise block, process, research flowcharts & conceptual framework | Diagrams / Manuscript | **ALL 4 `SOLTRIKE` DIAGRAMS DONE (Remote)**; Manuscript App updated with 1-click briefs | `BEMAC_68VM_MECHANICAL_INTEGRATION.png`, `BEMAC_68VM_ELECTRICAL_SYSTEM_ARCHITECTURE.png`, `SOLTRIKE_REVISED_CONCEPTUAL_FRAMEWORK.png`, `SOLTRIKE_REVISED_PROCESS_FLOWCHART.png` |
| **18** | Sir Racusa | Validate theft-related concerns (Manila driver interviews) | Manuscript (Ch. 1–3) | **AUDITED (Remote)**; Reconcile denominators in manuscript | `TITLE_AND_SCOPE_REVISION.md` (16 Manila BEMAC drivers + Manila key informant; Malabon NWOW excluded) |
| **19** | Sir Racusa | Establish proper testing procedures (charging, sensor, IoT, security, VAWT) | Testing / Ch. 3 | **DONE (Remote)** | `ALPHA_HARDWARE_FIX_AND_TEST_LOGBOOK.md` (SOP 4.1–4.5 + standalone VAWT triage) |
| **20** | Sir Teña | Add material sources (links/datasheets) and user manual | App + Manuscript Appendix | **DONE (Remote — User Manual v1.1 Regenerated for `SOLTRIKE`!)** | Complete Materials & Source Links table in `DP1_FEASIBILITY_AND_EE_CONSULTATION_BRIEF.md` (Sec. 6) + regenerated 9-page User Manual (`public/downloads/SOLAIR-user-manual.pdf`) |
| **21** | Sir Teña | Review switching arrangements (alongside backup battery study + EE consult) | Feasibility / EE | **DRAFTED (Remote)** | `DP1_FEASIBILITY_AND_EE_CONSULTATION_BRIEF.md` (Sec. 1B: Switching options compared for EE/adviser review) |
| **22** | Sir Teña | Conduct a self-check of the study `[MEANING OF COMMENT TO BE CONFIRMED]` | QA / Consistency Audit | **CHECKLIST READY (Remote)** | `DP1_FEASIBILITY_AND_EE_CONSULTATION_BRIEF.md` (Sec. 7: End-to-end internal consistency self-check matrix) |
| **23** | Sir Lorico | Limit research location to Manila only (remove Malabon) | App + Manuscript | **DONE IN APP**; 8 manuscript PDF pages audited & queued | `src/map-reference.ts`, `src/help-topics.ts` cleaned; exact 8 PDF pages (`18, 28, 34, 35, 40, 50, 80, 113`) mapped in `TITLE_AND_SCOPE_REVISION.md` |

---

## 2. Verbatim Panel Written Comments Reference

* **Panel 1 — J. Lorico (Lead Panel) — Passed with Minor Revision:**
  Solar harvesting only; if possible, use 2 batteries (as spare/extra) & offer an extra port for charging cellphone etc. (optional); permit from LTO when prototype will be installed; IoT & notifications; revise flowchart & block diagram; limit study location to Manila only.
* **Panel 2 — Jan Revelle P. Teña — Passed with Minor Revision:**
  Revise process flowchart, block diagram, research flowchart, and conceptual framework; ensure waterproofing and security of prototype/vehicle; add source links of materials; self-check of the study; User Manual of the study; focus only on solar but consider switching; wind turbine still needed (standalone empirical findings); consult EE on solar.
* **Panel 3 — Sir Racusa:**
  Evaluation on modification of the e-trike load; check charging time, status of charging, and status indicators of charging; change flowchart & include process flowchart; check type of battery to charge.
* **Sir Cansino:**
  Identify current-monitoring sensors on block diagram; investigate fallback/backup battery; include critical battery-level notifications; validate battery % and TTE accuracy (specifically addressing stock e-trike dash still showing 2 bars when nearly depleted).
