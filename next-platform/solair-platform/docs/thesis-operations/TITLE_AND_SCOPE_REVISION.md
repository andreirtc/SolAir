# SOLTRIKE (formerly SOLAIR) — Official Locked Thesis Title & Manila-Only Scope Audit

**Prepared:** 8 December 2026 (Locked 9 December 2026)  
**Status:** **OFFICIAL TITLE LOCKED BY GROUP VOTE (9 December 2026):**
> **`SOLTRIKE: SOLAR ENERGY HARVESTING WITH PREDICTIVE BATTERY ANALYTICS AND EDGE-COMPUTED ANTI-TAMPER IOT MONITORING FOR MANILA COMMUTER E-TRIKES`**

---

## 1. Why the Title & Acronym Are Being Reassessed

Two confirmed thesis-scope decisions change how the title should be framed:
1. **Wind turbine is now optional / empirical findings-only:** Primary on-board harvesting is **solar photovoltaic (400 Wp)**. The 3-phase micro-VAWT is characterized standalone for empirical feasibility (including negative riding net-energy / aerodynamic drag limits) rather than claiming an active dual-source vehicle charger.
2. **Study site narrowed strictly to Manila (BEMAC 68VM):** All Malabon / NWOW baseline references are being removed from SOP 1 and supporting documents so the study stays sharply focused on one operational setting.

> **Protected SOP notice (`solair-thesis-revision`):** Finalized Statement of the Problem wording stays protected until the author explicitly approves each edit alongside the full October 28 panel matrix.

---

## 2. Recommended Research Title & Project Name Options

### OFFICIAL LOCKED TITLE — **`SOLTRIKE`** *(Approved by Team Vote · 9 December 2026)*
- **Proposed Title:**  
  > **SOLTRIKE: SOLAR ENERGY HARVESTING WITH PREDICTIVE BATTERY ANALYTICS AND EDGE-COMPUTED ANTI-TAMPER IOT MONITORING FOR MANILA COMMUTER E-TRIKES**
- **Pros:** Catchy and instantly clear (*Solar + E-Trike*); eliminates "where is the wind charging?" pushback while keeping standalone VAWT empirical findings cleanly inside Chapters 1, 3, and 4; drops *"Non-Invasive"* from the title to avoid unnecessary defense nitpicking; *"Predictive Battery Analytics"* cleanly covers both Sir Racusa's charging status/time AND Sir Cansino's battery % / 2-bar TTE & critical alerts; explicitly names Manila.
- **Note:** Requires one coordinated rename sweep across manuscript headers, diagrams, User Manual PDF, and (optionally) visible app branding once officially locked by the group.

### Option A — Keep **SOLAIR** (Reframe "AIR" honestly as Empirical Airflow/Wind Feasibility) *(Recommended if you want zero rebranding churn on logos/PWA/domain)*
- **Proposed Title:**  
  > **SOLAIR: SOLAR ENERGY HARVESTING WITH EMPIRICAL MICRO-WIND FEASIBILITY, PREDICTIVE BATTERY DEPLETION ANALYTICS, AND EDGE-COMPUTED ANTI-TAMPER IOT SYSTEM FOR MANILA COMMUTER E-TRIKES**
- **Pros:** Keeps existing approved `SOLAIR` branding, PWA logos, and hardware identity; directly satisfies the panel by explicitly separating active solar harvesting from empirical micro-wind findings; names Manila explicitly.
- **Cons:** Still carries "AIR" in the acronym, so you should state in one sentence during defense that *AIR* reflects the empirical aerodynamic/micro-wind feasibility investigation conducted alongside the solar system.

### Option B — Solar-First Clean Rename: **SOLGUARD** *(Strongest match if you want to retire "AIR" completely)*
- **Proposed Title:**  
  > **SOLGUARD: SOLAR ENERGY HARVESTING, PREDICTIVE BATTERY DEPLETION ANALYTICS, AND EDGE-COMPUTED ANTI-TAMPER IOT MONITORING SYSTEM FOR MANILA COMMUTER E-TRIKES**
- **Short Subtitle / Scope Note:** Retains standalone micro-wind empirical evaluation inside Chapter 3/4 as a comparative auxiliary-harvesting finding without overpromising hybrid wind charging in the title.
- **Pros:** Crystal clear, zero panel pushback about "where is the wind charging?", highlights all three working engineering pillars (Solar + Predictive Depletion + Edge Anti-Tamper IoT).
- **Cons:** Requires updating acronym/branding references in manuscript, slides, and optionally PWA branding text (frontend team coordination).

### Option C — Engineering-Focused Acronym: **SOLTRAC** (Solar-Assisted Tracking, Depletion Analytics & Anti-Tamper Control)
- **Proposed Title:**  
  > **SOLTRAC: SOLAR-ASSISTED ENERGY MONITORING, PREDICTIVE BATTERY DEPLETION, AND EDGE-COMPUTED ANTI-TAMPER IOT SYSTEM FOR COMMUTER E-TRIKES IN MANILA**
- **Pros:** Clean, technical BS CpE tone; emphasizes monitoring, tracking, analytics, and anti-tamper without exaggerating range-extension claims.

### Option D — Ultra-Direct Academic Title (No Forced Acronym, or Optional **SOL-ET** / **SOLAR-EDGE** tag)
- **Proposed Title:**  
  > **DESIGN AND EVALUATION OF A SOLAR ENERGY HARVESTING AND EDGE-COMPUTED ANTI-TAMPER IOT SYSTEM WITH PREDICTIVE BATTERY DEPLETION ANALYTICS FOR MANILA COMMUTER E-TRIKES**
- **Pros:** Classic thesis title style; directly aligns with V-Model SDLC (SOP 2), ISO/IEC 25010 acceptability (SOP 3), and technical evaluation (SOP 4); completely bulletproof against acronym nitpicks.

### Quick Recommendation
- Pick **Option A** if you want the fastest manuscript/app alignment with zero rebranding rework and still keep the micro-wind findings visible in the title.
- Pick **Option B (`SOLGUARD`)** or **Option D** if the defense panel explicitly asked you to drop "Hybrid / Wind" from the title.

---

## 3. Exact Audit of Malabon / NWOW References to Remove (Manila-Only Narrowing)

### A. Baseline Manuscript PDF (`.tools/solair-team-kit/pilot/before.pdf` — 158 pages)
Exact PDF pages containing `Malabon` or `NWOW` that must be revised once the panel matrix is locked:

| PDF Page | Section | Current Content to Update |
|---|---|---|
| **p. 18** | Ch. 1 Introduction | Mentions Malabon City NWOW context and "two Malabon NWOW drivers" alongside 16 Manila BEMAC drivers. Restrict baseline strictly to Manila BEMAC drivers + Manila key informant. |
| **p. 28** | Ch. 1 Conceptual Framework | Lists "Malabon/NWOW and Manila/BEMAC" as separate input sources. Retain Manila/BEMAC only. |
| **p. 34** | Ch. 1 Statement of the Problem (SOP 1) | States *"selected commuter e-trikes in Malabon City and Manila City"*. Revise to **Manila City** only (requires author/adviser sign-off on SOP update). |
| **p. 35** | Ch. 1 Scope & Limitations | Mentions *"NWOW drivers in Malabon City"*. Restrict problem validation scope to Manila BEMAC drivers and association key informant. |
| **p. 40** | Ch. 1 Significance / context | Check comparative local-context reference; remove Malabon if cited as a study site. |
| **p. 50** | Ch. 2 Security / Baseline context | Mentions *"recorded interviews with Manila BEMAC drivers, Malabon NWOW drivers"*. Remove Malabon NWOW interviews. |
| **p. 80** | Ch. 3 Research Instruments / Baseline | Check baseline operational interview description and confirm Manila-only respondent counts and denominators. |
| **p. 113** | Ch. 3 Laboratory/Field Experiment | States *"The Malabon NWOW interviews provide a separate baseline context..."*. Remove sentence cleanly. |

*(Also verify Appendix interview tables, English/Tagalog questionnaires, and defense slide deck p. 10 / 18 / 37–38 for any Malabon denominators.)*

### B. SOLAIR Web Application (`next-platform/solair-platform`)
Exact code references found (ready to clean up in one small backend/content PR once confirmed with frontend team):

1. `src/map-reference.ts` (lines 6, 11): defines `MALABON` fallback center `[14.668, 120.965]` and maps `NWOW` vehicle models to Malabon.
2. `src/help-topics.ts` (line 6): help text mentions *"Manila, Malabon or Metro Manila can appear as reference areas"*.
3. `src/content/solair-user-manual.json` (line 89): user manual text mentions *"Manila, Malabon or Metro Manila can appear as a reference"*.

---

## 4. Ripple Checklist Once Title & Oct 28 Panel Matrix Are Confirmed

- [ ] Title page & running headers (PUP 14-pt Arial inverted pyramid ALL CAPS)
- [ ] Chapter 1: Introduction, Conceptual Framework (Fig. 7), SOP 1 & SOP 4.2, Scope & Limitations, Definition of Terms
- [ ] Chapter 2: Thematic headings (ensure all new citations are **2023+**) + mechanical roof-fit paragraph (remove the 26 mm VAWT overhang conflict by presenting solar-first rack + optional standalone wind evaluation!)
- [ ] Chapter 3: Research Design, Process Flowcharts (fix `00: DISARMED`, orthogonal Yes/No routing), Block Diagrams (updated BEMAC mechanical & electrical sheets), Protocol 4.2 (solar primary + standalone wind characterization), Protocol 4.5 (confirm SMS vs. PWA-only + backup battery scope)
- [ ] References & Appendices A–F (reconcile BOM prices, updated current sensor, BEMAC dimensions)
