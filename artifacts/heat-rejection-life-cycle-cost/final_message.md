### Deliverable Summary

The completed 95% construction document deliverable package has been written to:
- [`output/submission.zip`](file:///filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip) (128,196 bytes)

Contents verified inside `output/submission.zip`:
1. **Cooling Tower Schedules & Roof Layouts (DXF, plan units feet in `M-401` Rev C coordinates):**
   - `CT_SCHEDULE_CUP.dxf`, `CT_SCHEDULE_ANNEX.dxf`, `CT_SCHEDULE_LAB.dxf` — each containing `M-CTWR-SCHD` cell/plant text entities, `M-CTWR-PLAN` closed rectangular support-frame `LWPOLYLINE` entities (one per installed cell), and `G-TBLK` title block with `REVISION C`.
2. **Calculation Workbooks (XLSX, five sheets each with exact numeric values):**
   - `CT_CALC_CUP.xlsx`, `CT_CALC_ANNEX.xlsx`, `CT_CALC_LAB.xlsx` — sheets `DesignPoint`, `OffDesign` (180 scenario bins summing to 8,760.0 hours), `WaterBalance`, `Energy`, and `LifeCycleCost`.
3. **Constraint Register:**
   - `constraint_register.csv` — 142 atomic rows covering all adopted federal, agency, utility, submittal, drawing, schedule, RFI, and simulation requirements, with zero superseded or cancelled documents cited as authority.
4. **Design Basis:**
   - `design_basis.md` — governing documents, conflict resolutions (`CONFLICT 1–3`), weather/freeze basis, `SATURATED-EXIT` evaporation formulation, calculation methods, selected plant summaries, and `GOVERNING CONSTRAINT` declarations.

---

### Key Engineering Results

| Parameter | CUP | ANNEX | LAB |
|---|---|---|---|
| **Selected Plant** | 4 × `CTX-0600-S` | 4 × `CTX-0600-S` | 3 × `CTX-0900-H` |
| **Options** | `SS-304`, `DE-2` (0.002%), 20 hp 6P TEFC (91.7%) | `SS-304`, `DE-2` (0.002%), 20 hp 6P TEFC (91.7%) | `SS-304`, `DE-2` (0.002%), 20 hp 6P TEFC (91.7%) |
| **Design Flow (`GPMTOTAL` / per cell)** | 1,800 gpm (450 gpm, WFRR 0.75) | 1,800 gpm (450 gpm, WFRR 0.75) | 2,025 gpm (675 gpm, WFRR 0.75) |
| **Achieved Design CWS / CWR / Approach** | 85.36 / 98.02 / 5.36 °F | 85.69 / 99.38 / 5.69 °F | 85.99 / 100.58 / 5.99 °F |
| **Scheduled `CWSDESIGN` / `APPROACHDESIGN`** | 86.5 / 6.5 °F | 86.5 / 6.5 °F | 87.0 / 7.0 °F |
| **Reset Schedule (`CWSMIN` / `CWSOFFSET`)** | 65.5 °F / 11.5 °F | 79.4 °F / 11.5 °F | 57.4 °F / 8.7 °F |
| **Scheduled `COC` / Max Allowable (`PSI`)** | 4.14 / 4.1421 (PSI 5.6004) | 4.00 / 4.0009 (PSI 5.6002) | 3.875 / 3.8794 (PSI 5.6009) |
| **Redundancy Capacity @ 81.0 °F WB (Req.)** | 917.8 t (≥ 820 t) | 945.9 t (≥ 880 t) | 1,233.8 t (≥ 1,070 t) |
| **Annual Plant Energy** | 2,127,902 kWh | 3,596,338 kWh | 3,178,251 kWh |
| **Peak Coincident Demand / MCC Spare** | 515.07 / 528.00 kW | 570.73 / 590.00 kW | 633.86 / 641.14 kW |
| **Annual Makeup / Allocation (`SATURATED-EXIT`)** | 9,564.4 / 10,300 kgal | 12,588.5 / 12,600 kgal | 16,938.8 / 17,400 kgal |
| **Peak-Day Makeup / Blowdown (Limits)** | 49,034 / 11,815 gal (58k / 14.5k) | 52,972 / 13,213 gal (62k / 15.8k) | 73,650 / 19,017 gal (80k / 20.8k) |
| **Investment / Proposed LCC** | $786,200 / $5,645,535 | $786,200 / $7,638,726 | $926,220 / $7,774,505 |
| **Basic Design LCC** | $5,891,325 | $7,900,808 | $8,064,176 |
| **Life-Cycle Net Savings** | **$245,790** | **$262,082** | **$289,670** |
| **Governing Constraint (Relative Margin)** | `electrical capacity` (0.0245) | `water allocation` (0.0009) | `electrical capacity` (0.0114) |

---

### Governing Basis, Conflict Resolutions, and Key Assumptions

- **Documented conflicts resolved (`design_basis.md`):**
  - `CONFLICT 1: ADOPTED UFC 3-410-01 2-4.2.4 | SET ASIDE GSA PBS-P100 5.3.1` (design wet-bulb = 1.0% annual WB 75.0 °F + 5.0 °F = 80.0 °F; failure-case cooling robustness per `GSA PBS-P100 5.1.3` + `RFI-031` = 0.4% annual WB 76.0 °F + 5.0 °F = 81.0 °F).
  - `CONFLICT 2: ADOPTED UFM 3-230-13 2026 edition (5 February 2026, Chapter 5 and Appendix A) | SET ASIDE UFC 3-230-13 2023 edition (1 March 2023)`.
  - `CONFLICT 3: ADOPTED M-401 Revision C | SET ASIDE M-401 Revision B`.
- **Site & utility amendments applied:** `PW-LTR-019` Amendment No. 1 reduces ANNEX firm annual reclaimed makeup allocation to 12,600 kgal/yr; `RFI-034` reduces LAB `MCC-R3` spare capacity by 18.86 kW (three continuous 7.5 hp VFD exhaust fans) to 641.14 kW.
- **Climate & freeze determination:** Phoenix Sky Harbor Airport (`72278023183`) 2022–2024 `FM-15`/`FM-16` POR (26,527 paired records; mean station pressure 28.722 inHg / 97,264 Pa). Computed 99.6% annual dry-bulb = 41.0 °F > 32.0 °F, so `BASINHEATER = NO` for all plants (`DC-02 5.4`).
- **Evaporation & chemistry basis:** `SATURATED-EXIT` moist-air formulation (`EnergyPlus CondenserLoopTowers.cc` + `Psychrometrics.cc/.hh` + `DC-02 §7` Kell water density) applied consistently to water balances, allocation/discharge checks, and LCC pricing. Makeup chemistry taken from the most recent complete USGS WQP sample (`2022-07-26`: Ca = 109 mg/L → 272.173 mg/L CaCO₃, ROE TDS = 1,720 mg/L, SiO₂ = 16.0 mg/L), acid-controlled circulating M-alkalinity = 120 ppm CaCO₃, and `UFM 3-230-13` Appendix A-2.2 closed-form `pHeq = 1.485 log10(TA) + 4.54` with `PSI ≥ 5.60` at achieved design CWR.
- **Economic basis (`10 CFR 436 Subpart A`, `EC-01`, 2025 NIST Supplement `NISTIR 85-3273-40`):** Constant 1 Oct 2025 dollars; DOE real discount rate 3.0% (implied inflation 1.5%); `ConstructionPeriod_yr = 1`; `StudyPeriod_yr = 26` (1 + 25 yr service life of `SS-304`); delayed-start factors `UPVStarElectricity = 15.335223` (West/Mountain Commercial Electricity), `UPVStarWater = 21.777005` (real escalation `1.035/1.015 − 1 = 1.9704%/yr`), and `UPVNonFuel = 16.905969`.

All 8 files inside `output/submission.zip` passed an independent end-to-end verification suite covering schema compliance, DXF siting/clearances/framing/OAI separation (verified visually and numerically), off-design and design-point thermal/hydraulic/electrical/chemistry/LCC recomputation, and register completeness with 0 errors and 0 warnings.