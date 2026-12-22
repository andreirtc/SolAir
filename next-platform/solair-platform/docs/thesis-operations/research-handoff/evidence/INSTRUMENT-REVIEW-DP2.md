# Research instrument review for DP2 — 16 October 2026

Scope: content review of the supplied `Research-Instrument.md` against the preserved finalized SOP. This is a suggested DP2 improvement record, not formal content validation, pilot results, psychometric reliability, adviser approval or a replacement of the already-submitted instrument.

## Judgment

The two SOP 3 questionnaires are a useful researcher-developed acceptability draft. The technical SOP 4 questionnaire is useful supplementary evaluator observation, but cannot alone establish measured hardware effectiveness. Preserve the submitted version and version any later changes separately.

The strengths are separate expert/driver forms, English/Filipino statements, version/date/feature fields, explicit actual-demonstration instructions, an option for unobserved features, open comments, and distinction between a component enclosure rating and assembled-system evidence (technical item 7). SOP 3.5 combines security and maintainability in the finalized SOP; separate E/F questionnaire sections with the same SOP 3.5 tag are therefore legitimate, not an accidental numbering error.

## Evaluator fit and item improvements

- IT/software experts: functional behavior, interface, software reliability, access permissions, diagnostics and configuration. Engineer/qualified technical evaluators with appropriate expertise: electrical measurement/test records, weatherproofing procedure, harvesting/energy accounting, backup-power measurements. Expertise must match the item; an IT qualification does not by itself establish electrical-test competence.
- Driver/TODA form: observed clarity, ease of use, perceived responsiveness and actual demonstrations. Driver items 15–17 primarily concern alarm notice and information/control clarity, not proof of software access security. Keep physical theft deterrence and information security distinct.
- Driver maintainability items 18–19 concern basic instructions/problem reporting. They do not demonstrate technical analysability, modifiability or testability. Report user-facing support experience separately from expert technical maintainability; do not pool unlike constructs without a defensible analysis plan.
- Driver item 4 bundles monitoring and security. Separate these if each can receive a different answer. Item 1 should identify only the subsystem actually demonstrated; the current solar-or-wind wording can conceal missing wind evaluation. Expert item 1's "corresponding" wording is ambiguous about measurement accuracy; accuracy needs a reference instrument.
- Expert reliability item 10 requires repeated trials, and item 13 requires an actual interruption/recovery test. Supply scenario IDs or use Not observed. One successful demonstration cannot establish long-term reliability.
- Technical item 29 combines several classification metrics. Treat this as separate checklist fields linked to a test report rather than one agreement score. Technical item 36 similarly checks presentation of MAE/RMSE, not their magnitude or whether forecasting accuracy is adequate.
- Split Not observed and Not applicable. Exclude both from numeric Likert calculations; report their counts and the valid n per item/domain. A high mean from a few observed features must not conceal broad missing coverage. Never code N/O as zero, neutral, agreement or a pass.
- Identify the specific ISO/IEC 25010 edition already adopted in the thesis and call the questionnaire an adapted researcher-developed instrument. The 2011 and 2023 models differ; do not silently update the finalized SOP or edition. No ISO certification or official ISO questionnaire is implied.
- Pilot the bilingual wording with representative respondents, get qualified content review, record item changes and define domain scoring/missing-data rules before DP2 collection. Reliability statistics require actual adequate data and a defensible construct structure; none were calculated in this review. Keep expert and driver results separate, with any common-item comparison explicitly justified.
- Trim duplication between expert SOP 3 and SOP 4 forms by giving a shared demo/test record ID; the current expert package has 26 SOP 3 ratings plus 47 SOP 4 ratings, before comments. Retain only items needed for an identified research question; do not set a promised completion time without a pilot.

## Required SOP 4 measurement companions

| SOP | Evaluator observation can support | Actual evidence still required |
| --- | --- | --- |
| 4.1 | Assembly, seals/glands and observed limitations | Documented environmental procedure/conditions, ingress observations and before/after function. Component IP65 markings do not certify the assembled system. |
| 4.2 | Clarity of readings and whether results were shown | Reference instruments/calibration, configuration/load, timestamped loaded V/A, W calculation, observation interval, integrated Wh and a defined net-energy boundary. Record solar and wind separately. Vehicle-induced wind energy is not automatically free net energy. Wind battery integration/test configuration remains pending. |
| 4.3 | Demonstrated detection behavior | Ground-truth normal/tamper labels, trial counts and TP/FP/TN/FN; calculated appropriate classification metrics. An agreement rating is not detection accuracy. |
| 4.4 | Whether runtime/limitations are understandable | Stored prediction horizon/time, observed reference time to a defined verified endpoint, paired errors and MAE/RMSE in minutes; no test/claim of accuracy from display responsiveness alone. |
| 4.5 | Perceived alert timeliness/recovery | Defined send/receive events, time basis and network/method for latency; autonomous-operation start/end and load/power/uptime conditions. Include failed trials and outages. |

SOP 4.2 must remain open until the team decides its real test configuration. The latest wind rating is 300 W seller-listed, with no confirming turbine/controller label; it is not measured output. Do not turn any instrument statement into a completed result.

## References inspected for this review

- User-supplied Research-Instrument.md and finalized SOP from the native trial snapshot; a new native read is needed before any manuscript write.
- [ISO/IEC 25010:2011](https://www.iso.org/standard/35733.html) and [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html): edition/model distinction only; the full paid standards were not purchased or inspected.
- [Pew Research Center: Writing Survey Questions](https://www.pewresearch.org/writing-survey-questions/): question wording and multiple-concept questions.
- [IEC 60529 public catalogue](https://webstore.iec.ch/en/publication/2447): enclosure protection classification reference; no claim of having run its conformity tests.

Next: retain this assessment alongside the submitted instrument; let the team/adviser approve a separately versioned DP2 revision and the corresponding test-record forms. Nothing here changes the finalized SOP or manuscript automatically.
