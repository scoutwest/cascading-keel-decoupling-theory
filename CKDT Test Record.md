# CKDT Test Record

The dated record behind `Cascading Keel Decoupling Theory (CKDT).md`. That file is the model; this one shows how it got there. Section numbers are the originals. Sections on dropped ideas are in `CKDT Dead Ends.md`.

**Read these as history.** Modes: G = densification (now the only mode), S = serpentinite (DE-17), X = scour (DE-18), F = fracture trigger. Section 49 in the main file is the latest test and overrides older statements where they differ. In Sections 14-36, references to Sections 4.3-4.8 and 5.1 mean older front matter kept in the Dead Ends file (4.3-4.4 and 4.7: DE-1; 4.5: DE-2; 4.8: DE-15; 5.1: DE-13).

---

## 8. Conflicts between v1 and v2 (to be resolved in Phase D)

| # | Topic | v1 | v2 | Used in CKDT |
|---|-------|----|----|--------------------|
| C1 | Subsidence needed | 3,000-9,000 m | about 910 m (geometry) | v2, now about 0.5-0.8 km with net water (Section 4.2) |
| C5 | Flood timeline | "Year 692" and Day 0-150 mixed | 150 days prevailing, 371-day total | v2 |
| C7 | Pangea geometry | GPlates Merdith 2021 anchors at 250 Ma | own fit, 9 blocks, 0.3% overlap, no ages | v2 (v1 anchors rely on a deep-time model, breaks P1) |
| C8 | Radiometric dates | used to test the plume redirect | rejects deep-time ages as inputs | v2 rule |
| C9 | Data provenance | mixed local and fetched files | clean-room, traceable to source IDs | v2 |
| C10 | Province count | 914 provinces, 647 continental | 914 polygons, 893 distinct names (prompt said 899) | 914/893 |
| C11 | DTAT status | integrated into animation | candidate theory | DTAT is a separate theory with its own document |
Rows C2-C4 and C13 (drip and peeling) are in DE-1; C6 (block speeds) and C12 (uplift curve) are DTAT's (DE-14).

---

## 10. Obstacle log (merged highlights)

| # | Obstacle | Status |
|---|----------|--------|
| 1 | v1 thermal-buoyancy flood mechanism is 150-500× too small (about 19 m by Year 4,600) | Replaced, later struck (DE-1) |
| 2 | v1 keel-delamination table ignored thermal density; sign contradiction found | Drip struck under P9 (DE-1) |
| 3 | v2 first hand estimate of failure time used 5 MPa instead of 50 MPa | Fixed by script integrals |
| 4 | v1 uses GPlates 250 Ma anchors (deep-time model) | Conflicts with P1; v2 Pangea fit used |
| 5 | v2's 150-day breakup fails basal-drag physics | DTAT's (DE-14) |
| 6 | No global suture dataset exists; five named sutures and proxies only | Open |
| 7 | Province count mismatch (899 vs 914/893) | Unresolved |
| 8 | Shapefile `area` field wrong for four provinces | Geometry areas used |
| 9 | Hirth and Kohlstedt table garbled on extraction | Drip only (DE-1) |
| 11 | The keel drip and Moho peeling conflict with today's deep keels (P9) | Both struck (DE-1) |
| 12 | My first hydrogen estimate was 2-20 times too high | Corrected; hydrogen is DE-9 |
| 13 | Hacker 2011 and Matsuishi 2003 could not be read | Both no longer needed (DE-5, DE-9) |
| 14 | A search summary gave Archean-time Moho temperatures | Not used (P1) |
| 15 | Section 26 first used the shallow-reservoir total as the Moho water volume | Clarified in Section 26.1a |
| 16 | The steady-state geotherm maps (Sections 24-25, 29-31, 34) contradict P1 and H3 (Section 36.2) | Removed (DE-6); thermal state set by option D constrained by A |
| 17 | Section 15 used reaction durations of 20 thousand to 4 million years, partly from age-based methods | Removed (DE-3, P1) |
| 18 | The eclogite pressure boundary was treated as a pass/fail gate although the model needs only garnet granulite | Retired (DE-5) |
| 19 | Today's xenolith Moho temperatures were read as pre-Flood temperatures | Corrected (DE-7, P10) |

---

## 14. Phase A results: re-verification of scientific attributes (2026-11-24)

**Reading Sections 14-36.** These sections are the dated record. Their references to Sections 4.3-4.8 and 5.1 point to an older front matter, now kept in Section 38: old 4.3-4.4 and 4.7 are DE-1, old 4.5 is DE-2, old 4.8 is DE-15, old 5.1 is DE-13. Where a later review changed a verdict, the change is marked in place.

**Method.** Each input was checked by web search against the primary paper or a reputable summary, and by recomputing where the check is arithmetic. Search snippets are not full papers, so "Verified" means the figure was confirmed in the abstract or summary seen, not that the full paper was read. Codes: **V** verified; **C** verified with a caveat; **X** corrected; **U** still unverified; **F** free parameter or assumption.

**Note.** Rows 11-18 (keel base temperature, thermal expansion, keel temperature deficit, keel chemistry, creep law, water conversion and natural keel water) were checked for the drip, which is now struck. They stay here as a verification record.

### 14.1 Attribute table
| # | Attribute | Model value | Code | Finding |
|---|-----------|-------------|------|---------|
| 1 | Ocean volume | 1.335×10⁹ km³ | V | NOAA/Eakins & Sharman 2010: 1.335×10⁹ km³; Charette & Smith 2010: 1.332×10⁹ (0.2% lower). Mean depth 3,688 m matches the 3.68 km basin case. |
| 2 | Ocean heat capacity | 5.59×10²⁴ J/K | V | Recomputed (ρ 1030, c_p 3990): 5.49×10²⁴ J/K, 2% lower. B recomputes to 1.37×10²⁶ J vs 1.40×10²⁶ J. |
| 3 | Ocean temperature cap | 40 °C bulk, 15 °C start | F | Assumption. Sensitivity: 30/40/50 °C gives B = 8.4×10²⁵ / 1.4×10²⁶ / 2.0×10²⁶ J. |
| 4 | Heat per m² of new oceanic lithosphere | 3.9×10¹⁴ J/m² | C | Furlong & Chapman 2013 exists (Earth total about 47 TW) but the figure was not seen. Independent check: plate model, ρ 3300, c_p 1200, 1,300 K, 100 km, heat released = ρc_pΔT·L/2 = 2.6×10¹⁴ J/m² (sensible heat only), so 3.9×10¹⁴ is within 1.5× once crust and latent heat are added. 3.9×10¹⁴ × 3.6×10¹¹ m² = 1.40×10²⁶ J, so H1 is self-consistent. |
| 5 | Continental groundwater to 2 km | 2.3×10⁷ km³ | V | Gleeson et al.: 22.6×10⁶ km³. |
| 6 | Sediment pore water; serpentinite | 6×10⁷; 5×10⁷ km³ | F | Still my parametric guesses, not sourced. |
| 7 | Transition-zone water | 1.5 wt% (one inclusion); capacity 2.5 wt% | C | Pearson et al. 2014: inclusion about 1.5 wt%; paper concludes the zone is hydrous to about 1 wt% at least locally; capacity up to about 2.5 wt%. One 30-40 µm sample; global hydration is disputed. |
| 8 | Zealandia | 4.9×10⁶ km², 94% submerged | V | Mortimer et al. 2017 (GSA Today 27:27-35); modal elevation about −1,100 m. The paper explains the submergence with deep-time thinning; only the area and elevation data are used here. |
| 9 | Province count | 914 polygons, 893 names | U | The search did not reach the 899 figure. Dataset counts stand; the mismatch with the prompt stays open. |
| 10 | Craton keel thickness | 150-250 km | V | A 2025 surface-wave study gives a mean craton lithosphere base of 228 km. |
| 11 | Keel base temperature | 1,500-1,650 K used | C | Same study uses 1,290 °C = **1,563 K** as the base. The 1,650 K case is about 90 K hotter than the keel base; the 1,500 K case is inside the range. |
| 12 | Thermal expansion α | 3.2×10⁻⁵ /K | C | Forsterite α rises from 2.8 to 4.5×10⁻⁵ over 400-2,160 K (Bouhifd et al. 1996). 3.2×10⁻⁵ is inside the range. |
| 13 | Mean keel temperature deficit | 718 K | U | A linear-geotherm check gives about 675 K, same order. Not sourced. |
| 14 | Chemical lightness of keel | scanned 0.5-2.5% | V | Kaban et al. 2003: average 1.1-1.5%, maximum 1.7-2.5% (Archean cores). Isopycnic hypothesis (Jordan 1988) says thermal and chemical cancel and is still debated; Debayle & Ricard (2025) argue a compositional density decrease is required. |
| 15 | Wet dislocation creep law | A = 90, n = 3.5, r = 1.2, E = 480 kJ/mol, V = 11 cm³/mol (constant C_OH) | V | Hirth & Kohlstedt 2003 table and footnote. Recomputed this phase: 2.475×10⁻¹² /s vs the paper's 2.5×10⁻¹². |
| 16 | Dry dislocation activation volume | 15 cm³/mol (v2 assumed) | U | The table text extracts garbled; not resolved. |
| 17 | "Wet" = 1,000 H/10⁶ Si | about 60 ppm wt H₂O | C | Standard conversion (about 16 H/10⁶ Si per ppm wt, from memory) agrees with v2's 60 ppm. |
| 18 | Natural keel water | not in v2 | V | Kaapvaal base olivine <10 ppm at >6 GPa; Siberian (Udachnaya) 6-323 ppm; diamond-hosted olivine <20 ppm. Metasomatism controls water, and xenoliths may be biased to wetter rock. |
| 19 | Earthquake stress drop | median 4 MPa, 0.3-50 MPa | V | Allmann & Shearer 2009 (about 2,000 events, Mb ≥ 5.5). Values depend on the source model; strike-slip and intraplate events are higher. They describe crustal faults. |
| 20 | McKenzie initial subsidence | 755/1,511/2,266 m | **X** | v2's code applied (1 − αT_m) twice. Corrected: 722 / 1,445 / 2,167 m for β = 1.2 / 1.5 / 2 (35 km crust, 125 km lithosphere, ρ_m 3330, α 3.28×10⁻⁵, T_m 1333 °C). The formula is the textbook form; the original paper's PDF was unreadable in search, so a direct check against it is still pending. |
| 21 | Present mean plate speed | 5 cm/yr | **X** | NNR-MORVEL56 map captions: mean 3.7 cm/yr, maximum 19.5 (secondary source). The 150-day speed (0.30 m/s) does not depend on it; "× present rate" multiples rise by 1.35×. |
| 22 | Ridge push; slab pull | 2.5×10¹²; 3.3×10¹³ N/m | C / U | Ridge push about 2×10¹² N/m (up to 6×10¹² over a hotspot) in lecture notes: same order. Slab pull: sources span orders of magnitude; 3.3×10¹³ not confirmed. |
| 23 | Mantle solidus | not sourced | U | Search returned no values (Hirschmann 2000, Katz et al. 2003 hold them). Needed for the H10 melting statement. |
| 24 | Pangea mean elevation; peak | 200 m; 610 m | F | Premise P5. Sensitivity: 100-300 m gives 839-980 m of subsidence. |
| 25 | Cubit length | 0.457 m (15 cubits = 6.86 m) | F | Assumption, not checked. A different cubit changes the flood depth by only a few metres. |
| 26 | Water per 10⁸ km³ released | saves about 330 m of subsidence | V | Recomputed: 10⁸ km³ over Earth = 196 m of sea level; ÷ (1 − 0.413) = 334 m. |

### 14.2 What Phase A changes
1. **Stretching numbers corrected** by −4.6% (row 20). Conclusions unchanged: β of about 1.5-1.6 explains the transitional crust.
2. **Plate-speed multiples corrected** (row 21): 23,800× for a 4,370-year drift. This makes O2 slightly worse.
3. *(Items on the keel sign and the fast wet-failure case served the struck drip; moved to DE-1.)*
4. **Still unverified, passed to later phases:** slab pull, solidus, dry activation volume, mean keel temperature deficit, sediment and serpentinite reservoirs, the 40 °C cap, cubit, McKenzie against the original paper, the province count.
5. **Deep-time wording to avoid.** Several sources explain their data with deep-time ages (Zealandia thinning, keels "foundering at about 1 km per Gyr"). Only the measured quantities are used; the ages are not.

### 14.3 Sources (Phase A)
NOAA/Eakins & Sharman 2010 and Charette & Smith 2010 (ocean volume); Gleeson et al. 2016, *Nature Geoscience* 9; Pearson et al. 2014, *Nature* 507; Mortimer et al. 2017, *GSA Today* 27(3); Kaban et al. 2003, *EPSL*; Hirth & Kohlstedt 2003 (local copy in v2 `data/rheology/`); Allmann & Shearer 2009, *JGR*; Bouhifd et al. 1996, *GRL*; McKenzie 1978, *EPSL* 40; Furlong & Chapman 2013, *Annu. Rev. Earth Planet. Sci.* 41; NNR-MORVEL56 map captions (UT Austin); Sydney University lecture notes on plate forces; xenolith-water abstracts (NASA NTRS 20160006653 and Udachnaya FTIR study); 2025 craton LAB study (surface waves).

---

## 15. Phase B step 1: test of the crust-base collapse (2026-11-24)

**Question.** Can a layer at the crust base collapse enough to give 0.48-0.91 km of subsidence, without touching the keel (P9)? **Method.** Web search of abstracts and summaries (not full papers), plus arithmetic I did myself. Codes as in Section 14.

### 15.1 Findings
| # | Requirement | Finding | Code |
|---|-------------|---------|------|
| 1 | Density change from gabbro to eclogite | Eclogite 3.4-3.5 g/cm³ (up to 3.45-3.75 in one review); granulite stage 3.2-3.3. The jump is about 10% (one summary), about 15% (a conference abstract) and up to about 20% where calcic plagioclase breaks down. I did not find a source for a 2.9-3.0 g/cm³ starting density. | C |
| 2 | Is a metastable mafic layer possible at Moho depth? | Cratonic lower crust at about 500-600 °C and 1.3-1.6 GPa is expected to be in the eclogite field. At 1 GPa (35-40 km) on a cratonic geotherm, granulite has been described persisting metastably inside the eclogite field. Eclogite facies is also quoted at 1.8-2.2 GPa (60-70 km). Granulite and eclogite coexist over 35-75 km in Australian xenoliths. So the transition is set by temperature, composition and kinetics, not one boundary. | C |
| 3 | Is there a mafic layer thick enough? | Rudnick & Gao: lower crust 17 km thick and 80% mafic. Huang et al. 2013: about 10 km of mafic lower crust. Hacker et al. 2015: the lower crust need not be mafic at all. The field is divided. | C |
| 4 | Reaction speed | Dry granulites stay metastable until fluid arrives. Eclogitization is fluid-limited and mostly occurs along shear zones. No direct lab rate was found. *(Indirect durations, partly from age-based methods, moved to DE-3.)* | U |
| 5 | Stability of the product | Eclogite is denser than mantle peridotite (3.45-3.75 vs 3.3-3.47 g/cm³), so it can founder, but Jull & Kelemen (2001) find this needs more than about 700 °C (more than about 500 °C with strain). Cold cratons stay stable. | C |
| 6 | What it would look like today | Fennoscandian Shield: a thinned high-velocity lowermost crust (Vp 7.3-7.4 km/s) over more than 350 km, which the authors link to 50-70% eclogitization, and a 6-8 km body with Vp 8.5-8.6 km/s below it. The same authors say eclogitization can create a seismic Moho that does not coincide with the petrological crust-mantle boundary. Seen in one craton only, interpreted in the authors' own timeline. | C |

### 15.2 Arithmetic (mine)
Subsidence equals the thickness the layer loses (mass is conserved and the keel does not move). A phase change that raises density by fraction d shrinks the layer by d/(1+d).
| Density increase | Thickness loss | Layer needed for 0.91 km | Layer needed for 0.48 km (with shallow water) |
|------------------|----------------|--------------------------|-----------------------------------------------|
| 10% | 9.1% | 10.0 km (6.2 mi) | 5.3 km (3.3 mi) |
| 15% | 13.0% | 7.0 km (4.3 mi) | 3.7 km (2.3 mi) |
| 20% | 16.7% | 5.5 km (3.4 mi) | 2.9 km (1.8 mi) |

- **Correction to Section 4.8 and the image.** A 27% collapse of a 3.3 km layer is more than a phase change can give. The layer must have been about 3-10 km thick before and about 2.5-9 km thick after. A thickness after collapse of 5-9 km is in the range of the 6-8 km high-velocity bodies reported in the Fennoscandian Shield, but it is thicker than the 0.1-few km Moho transition zone, so "the layer we see today" would be the eclogitized layer, not the thin Moho transition.
- **Speed gap:** removed (DE-3, P1); Section 17.8 has the only measured analog.
- **Heat:** sinking the crust 0.91 km releases about 1.5×10²⁶ J over all continental crust (1.1 B), 3.6×10²⁵ J over cratons alone (0.25 B), at about 35 km depth, where conduction takes about 40 million years. It passes H3.
- **Where the layer is eclogite-stable** *(eclogite gate, retired: DE-5)***:** 35-40 km is 1.0-1.2 GPa. Only a cold lower crust (cratons) reaches the eclogite field there. So the idea would work mainly under cratons, which is where stretching does not act and where P9 forbids removing keel. Warm lower crust (stretched or young regions) would stay granulite. This is my inference and is unchecked.

### 15.3 Verdict
**Not ruled out, not shown.** It satisfies P9, it targets the keel-bearing interiors that stretching cannot reach, it passes H3, and a similar structure (a partly eclogitized layer 6-8 km thick) has been reported in one craton. It is weakest on three points:
1. **Speed:** unmeasured (the 4.7-7 orders figure is DE-3). Fluid supply is the controlling factor, and the model's released shallow water is a possible but unexamined source. Revised in Section 17: the best-case literature (weeks) fits the window.
2. **Thickness:** it needs a 3-10 km mafic layer at the crust base before the Flood, and whether the lower crust is mafic at all is disputed.
3. **Coverage:** it probably works only where the lower crust is cold. *(This rested on the eclogite gate; see K16.)*

### 15.5 Sources (Phase B step 1)
Ahrens & Schubert (gabbro-eclogite reaction rate and geophysical significance); JpGU 2006 and EGU 2013 abstracts on eclogitization density; Hacker et al. 2011, 2015; Rudnick & Gao 2003; Huang et al. 2013; Jull & Kelemen 2001, *JGR* 106; Buntin, Artemieva, Thybo et al. 2021, *Nature Communications*; Erambert & Austrheim 1993; Bjørnerud et al. 2002; Kaatz et al. 2021, 2022; Zertani et al. 2019; Athabasca granulite and Fiordland studies; Australian lower-crust xenolith study. Figures are from search summaries, not full-paper reads.

---

## 16. Phase B step 2: how much do stretching and shallow water cover? (2026-11-24)

**Note.** The result below led to stretching being withdrawn as a flood source (DE-2; cases C and D). The water rows use gross water; Section 35 replaces them with net water (DE-13).

**Question.** With stretching of the margins and shallow released water, how much subsidence is still missing in the continental interior, where P9 forbids removing keel? **Method.** Arithmetic only, using the water-budget geometry of Section 4.2 (water volume conserved, ocean floor fixed). No new literature.

### 16.1 Setup
- Pangea is 2.105×10⁸ km² (fraction f = 0.4127 of Earth's 5.10×10⁸ km²). The transitional (margin) share is w = 0.181 (3.8×10⁷ km²); the rest (82%) is interior.
- Mean pre-Flood land 200 m; highest peak 610 m; flood depth over the peak 6.86 m (15 cubits at 0.457 m, assumed).
- When all land is submerged, the final sea level (relative to the old one) is h = V_r/A_Earth + f × (mean land height after subsidence). Water released V_r raises it by 196 m per 10⁸ km³.
- Stretching: β = 1.5 lowers the margins by 1.445 km (Section 4.5, corrected).
- Two bounds for the interior: **uniform** (all interior drops by D) and **peaks only** (only the highest ground drops, so the mean barely moves). The truth lies between, and depends on the pre-Flood hypsometry, which is unknown.

### 16.2 Result
Correction: the first version of this table had "margins stay put" rows that treated the margins (at +200 m mean, peaks to 610 m) as flooded. They are not flooded unless they also drop or sea level reaches their peaks, so those rows were not a valid global flood and have been replaced. The valid cases are below. Numbers are in metres.

| Water released | Sea-level rise from water | A. Collapse only: **all** Pangea drops uniformly (the v2 H6 line) | B. Collapse only: only the **highest ground** drops | C. Margins stretched (β = 1.5), interior drops uniformly | D. Margins stretched, interior highest ground only |
|---|---|---|---|---|---|
| none | 0 | 910 | 534 | 970 | 642 |
| 2.26×10⁷ km³ (groundwater, verified) | 44 | 834 | 490 | 903 | 598 |
| 1.3×10⁸ km³ (all shallow reservoirs; two of three assumed) | 255 | 476 | 279 | 585 | 387 |
| 2.3×10⁸ km³ (present-depth requirement, Section 5.1) | 451 | 142 | 83 | 289 | 191 |

Cases A and B are the model as now defined (collapse is the only subsidence). Cases C and D keep the earlier stretching idea for comparison only.

### 16.3 Findings
1. **Stretching floods the margins but raises what the interior must drop.** In C and D the margins are covered by their own 1.4 km drop, but the water that fills that new space lowers sea level, so the interior needs 60-147 m more when it drops uniformly (970 vs 910 m with no water; 585 vs 476 m with all shallow water) and 108 m more at its highest ground (642 vs 534 m; 387 vs 279 m). Stretching therefore does not help flood the interior. It is withdrawn as a flood source and kept only as a province note (DE-2).
2. **With collapse as the only subsidence, the budget is A or B.** Everywhere on Pangea, including the margins, must drop 0.48-0.91 km (uniform, with all shallow water to none) or 0.28-0.53 km at the highest ground (peaks only). With only verified groundwater it is 0.84 km uniform or 0.49 km peaks only.
3. **Released water is the main lever.** Each 10⁸ km³ is 196 m of sea level. The full shallow sum gives 255 m but two of three reservoirs are my assumptions (Section 14, row 6). The 2.3×10⁸ km³ the present-depth ocean requires exceeds the shallow sources (1.3×10⁸ km³).
4. **What this asks of the collapse (Section 15.2).** Layer thickness before collapse, for a 9-17% thickness loss (10-20% density rise):
| Drop needed | Layer needed |
|-------------|--------------|
| 0.28 km (peaks only, all shallow water) | 1.7-3.1 km |
| 0.48 km (uniform, all shallow water) | 2.9-5.3 km |
| 0.84 km (uniform, verified groundwater only) | 5.0-9.2 km |
| 0.91 km (uniform, no water) | 5.5-10.0 km |
5. **A coverage problem now appears.** The collapse idea probably acts only where the lower crust is cold (cratons, Section 15.2). The margins (18% of Pangea) are warm and stretched, so the collapse would not cover them, and nothing else in the model does. Either the collapse works there too, or the margins need a different source (stretching was one), or the flood is not global over the margins. This is open (O16).

### 16.4 Limits
- Pre-Flood hypsometry (the spread of land heights between the 200 m mean and the 610 m peak) is a free parameter. B and D bracket it from below.
- The water reservoirs are mostly my parametric guesses. Only groundwater is verified.
- It assumes the ocean floor stays fixed and the shallow-ocean pre-Flood case is excluded (Section 5.1).
- The margins were assumed to be land with a 200 m mean before the Flood.

### 16.5 Consequence for the model
The model's burden is water plus collapse subsidence everywhere on Pangea. The more shallow water the model can justify, the smaller the layer the collapse needs. Verifying the sediment and serpentinite water reservoirs (O9) is as important as testing the collapse. Whether the collapse can act under the margins is open (O16).

---

## 17. Phase B step 3: can the collapse reaction be fast enough? (2026-11-24)

**Question.** Section 15 found the gabbro-to-eclogite reaction 4.7-7 orders too slow on indirect numbers. Is there a physical route that closes the gap? **Method.** Web search of abstracts and summaries (not full papers) plus arithmetic. Codes as in Section 14.

### 17.1 Findings
| # | Finding | Code |
|---|---------|------|
| 1 | Ahrens & Schubert (1975): dry solid-state diffusion cannot finish the transformation in "geologically meaningful" time below about 600-800 °C. They propose a water-film mechanism in which the reaction proceeds rapidly if water pressure is at least about 0.5-1 kbar, with ion solubility the rate-limiting step. They say almost no direct rate data existed beyond rough times at two temperatures (Ito & Kennedy 1971). | C |
| 2 | Natural examples (Bergen Arcs): the transformation stays overstepped until fluid arrives. One study says the reaction was limited by dissolution-precipitation kinetics, not by pressure-temperature. A separate abstract on partially eclogitized slab gabbros (not the Bergen Arcs) gives "a few weeks" (conference abstract) or days to "a few months" (full paper) for fluid flow through a shear zone (see 17.7 and 17.8 for what that does and does not cover). | C |
| 3 | Lower-crustal earthquakes in dry, strong granulite are described as the first step: faulting and melting produce fine fragments and fluid pathways, and metamorphism and shear zones follow. | C |
| 4 | A proposed feedback: the volume decrease of the reaction creates porosity that keeps the fluid pathways open until the whole rock is converted. | C |
| 5 | Laboratory work: deformation speeds the reaction compared with static runs (preliminary); fluid-present runs at 700 °C and 2 GPa reproduce natural textures (durations not seen); an albite-to-jadeite reaction ran quickly at 400-500 °C both with and without water (preliminary). | C |
| 6 | Heat from the reaction is mentioned as a possible accelerator ("thermal runaway" is cited as one idea, mechanisms unclear). Not quantified. | U |
| 7 | *(Indirect durations moved to DE-3.)* | n/a |

### 17.2 Arithmetic (mine)
- 150 days = 1.3×10⁷ s. "Weeks" (2-4 weeks) is 1.2-2.4×10⁶ s, so about 5-10 times faster than the window.
- The reaction cannot be called too slow, but it has not been shown fast over a whole craton.

### 17.3 What the findings add to the model
1. **A physical cascade.** Findings 3 and 4 give a loop: a lower-crustal earthquake opens fluid pathways → eclogitization begins → the layer densifies and shrinks (crust drops, and porosity opens) → the stress change loads neighbouring crust → the next earthquake. This is my synthesis from the cited findings, not a result in any one source. It would give the theory's "cascade" a basis, and it addresses the earlier worry (Section 15) that earthquake triggering describes brittle rock. Cold, dry lower crust under cratons is brittle (observed in the Bergen Arcs). It would also supply a candidate trigger for O4.
2. **Fluid supply is now the controlling unknown (O17).** The reaction needs water in contact with dry granulite at 35-42 km. The shallow water in Section 5.1 is released near the surface, so a source or path to the crust base is not identified. The heat of any deep fluid stays deep (H3), so hot water at that depth is not excluded by the model's own limits. Whether deep mantle water could reach the crust base (Genesis 7:11, "fountains of the great deep") is not examined here. The earlier model (v2) rejected deep water only because it would reach the ocean too hot.
3. **Coverage is still limited.** The loop works where the lower crust is cold, dry and brittle, so it does not cover the warm margins (O16).

### 17.4 Verdict
**The speed objection weakens but is not closed.** Best-case literature (about 7-14 days of fluid flow through one shear zone, at 820 °C and 90-110 km, in one study; see 17.8 for its limits) fits the 150-day window. Typical estimates do not. The reaction can be fast where fluid and fracturing are present. Whether that holds across a whole craton depends on fluid supply, which is now the weakest point (O17).

### 17.6 Sources (Phase B step 3)
Ahrens & Schubert 1975, *Reviews of Geophysics* 13(2); Ito & Kennedy 1971; Austrheim and colleagues on Bergen Arcs earthquakes and pseudotachylyte (2012, 2017, 2018); Malvoisin et al. (EGU 2018) on the porosity feedback; Kaatz et al. 2021; Zertani et al. 2019; a GSA 2020 abstract on shear-zone eclogitization over weeks; Smit & Pogge von Strandmann on fluid-limited overstepping; deformation and fluid-present experiment abstracts. Figures are from search summaries, not full-paper reads.

### 17.7 Addendum: the primary source behind the "weeks" figure (2026-11-24)
**Source.** Smit, M. A. and Pogge von Strandmann, P., "Rapid reaction-induced breaching of the slab lower crust sparks deep fluid release beneath arcs", GSA Annual Meeting 2020, abstract 109-7 (doi 10.1130/abs/2020AM-357180). The abstract cites a full paper, Smit & Pogge von Strandmann (2020), *Earth and Planetary Science Letters* 534, 116046, which I have not read.

**Exact claim.** "Lithium chronometry indicates that it took only a few weeks for the shear zone network to develop and for the externally derived fluids to traverse this network and drive eclogitization."

**What it covers, and what it does not**
- It covers the time for a shear-zone network to form and for fluids to cross it and drive the reaction, in gabbros that were **partially** transformed to hydrous ultrahigh-pressure eclogite along shear zones. The degree of conversion is not quantified.
- It does not give the time to convert a whole 3-10 km layer by 9-17%.
- The rocks are from a subducting slab, with re-equilibration at about 90 km depth. The CKDT layer is at 35-42 km under a cold craton. The locality is not named in the abstract.
- The abstract frames its larger conclusion as a hypothesis ("It is possible that...", "Our data suggest that...").
- The method is named only as "Li chemical and isotope chronometry". The abstract gives no model. Whether it is diffusion-based (a rate, acceptable under P1) or not is not stated; lithium chronometry is usually diffusion-based, but that is my inference.

**Conflicting evidence.** A 2025 study of Holsnøy (Bergen Arcs) garnets reports that diffusion-based estimates for that rock span hundreds of years to millions of years and that the metamorphism lasted longer than 10⁶ years with short, pulsed eclogite episodes. So "a few weeks" describes one stage in particular rocks, not the whole transformation.

**A useful analog for O17.** The same abstract argues that fluids from the slab mantle accumulate beneath the Moho until the lower crust is breached by dynamic fluid vents, after which the delayed transformation starts. That is a fluid-supply-and-breach mechanism at the crust base. Its fluid comes from slab dehydration, which a craton interior does not have, so CKDT would still need its own source.

**Effect on the verdict.** The speed gap is narrower than "4.7 to 7 orders" only for the network-and-fluid-traversal stage. The time to complete the conversion over a craton is still unmeasured. The "weeks" figure is a supporting data point, not a measurement of the collapse.

### 17.8 Addendum 2: the full paper (2026-11-24)
**Source read.** Smit & Pogge von Strandmann, "Deep fluid release in warm subduction zones from a breached slab seal" (accepted manuscript of *EPSL* 534, 116046, 2020; the open-access PDF's metadata carries a different title but its text matches). I read the abstract, Section 5.2 (duration) and the methods; the figures and the full discussion I did not study.

**What the study is.** Eclogitized gabbros from the Western Gneiss Complex, Norway (the Seiholmen occurrence), exhumed from a Caledonian ultrahigh-pressure setting. Peak conditions about 820 °C and 3.0-3.6 GPa (90-110 km depth). These are subducted slab rocks, not Bergen Arcs rocks and not craton lower crust.

**The timescale, as the paper gives it**
| Statement | Where |
|-----------|-------|
| Duration of diffusive Li exchange (the time dynamic fluid-filled porosity existed across the shear zone): 7.1 (+4.3/-3.9) days from the ⁷Li profile and 13.6 (+6.0/-5.4) days from the Li concentration profile | Section 5.2 |
| "Shearing, and by extension the associated reactions, occurred on very short timescales of days, perhaps months" | Section 5.2 |
| "Breached and permeated within a few months" | Abstract |
| The GSA conference abstract's "a few weeks" is a shorter wording of the same result; the paper itself says days to months | 17.7 vs the paper |

**Method (P1 check).** Fick's-law diffusion modelling of a lithium profile: diffusion length scale 0.11-0.13 m, Li diffusivity in the fluid 1.98×10⁻⁸ m²/s (extrapolated from lab data to 820 °C and 3.0-3.6 GPa), rock-fluid partition coefficient 1.19 (from experiments), porosity 3×10⁻³. It is a rate calculation from laboratory diffusion data, not a radiometric age, so it is acceptable under P1. The authors say their estimate may be a maximum (shear heating and later solid-state diffusion would overestimate it), may miss delays in Li supply, and that true uncertainty may be larger than quoted.

**What it supports, and what it does not**
- It supports a rapid breach: dry, rigid gabbro stayed metastable, then a permeable shear-zone network developed and sustained fluid flow for days to months. That matches the idea of a metastable layer followed by a rapid, pulsed transformation.
- It measures how long fluid flowed through a **decimetre-scale** shear zone, not the time to convert a layer kilometres across. The authors note the reaction front outran the lithium diffusion, so the reaction itself was at least that fast in that rock.
- It was at **820 °C**. A cold craton Moho is about 500-600 °C (Section 15.1), 220-320 °C cooler. Reactions slow strongly with falling temperature, so these rates do not transfer directly. The slowing has not been estimated.
- The fluid came from the deserpentinizing slab mantle, trapped at very high pore pressure beneath the slab Moho until the lower crust failed. A craton interior has no such reservoir under its Moho (a cold, depleted keel lies there), so the fluid question (O17) is unchanged.

**Effect on the verdict.** The speed objection is weaker still for the breach stage (days to months at 820 °C) but remains open at craton temperature and over a whole layer. The "weeks" wording in earlier sections should be read as "days to a few months".

---

## 18. Phase B step 4: reaction speed at craton temperature (2026-11-24)

**Question.** The best-case timescale (Section 17.8) was measured at about 820 °C. A cold craton Moho is 500-600 °C. How much slower is the reaction there? **Method.** Arrhenius scaling with activation energies from the literature on fluid-mediated mineral reactions, plus arithmetic. Codes as in Section 14.

### 18.1-18.2 Inputs and arithmetic (moved to Section 38, DE-4)
Arrhenius scaling of the 820 °C time, with activation energies borrowed from feldspar dissolution, gave 12 days to 15 years for a decimetre-scale zone. It spanned the window and decided nothing.

### 18.3 What this does not settle, and a new concern
1. **The base time was not a reaction time.** The paper says the reaction front outran the lithium, and that lithium diffusion in the pore fluid set the 7-14 days. So at 820 °C the reaction was faster than that, by an unknown amount. If a temperature-sensitive reaction step was the limit at craton temperature, the scaled times are upper bounds. If fluid supply or fracture-network spacing stays the limit, temperature matters little. Either way the table brackets the possibilities and does not give a measured answer.
2. **The activation energies are borrowed** from feldspar dissolution at much lower temperature. The eclogite reaction may differ by a large factor.
3. **Scale** is still about 0.1 m, not kilometres (Section 17.8).
4. **New concern: the driving force at 35-42 km** *(this became the eclogite gate, retired in DE-5)***.** That depth is 1.0-1.25 GPa. Section 15.1 reports cratonic lower crust at 500-600 °C expected to be in the eclogite field at about 1.3-1.6 GPa, and eclogite facies quoted at 1.8-2.2 GPa. At 1.0-1.25 GPa the rock may be near or below the eclogite boundary. If it stops at garnet granulite (3.2-3.3 g/cm³ against a 2.9-3.0 g/cm³ start, about 10% denser), the collapse is at the low end of 9-17%, so the layer must be about 10 km thick for 0.91 km of drop (5.3 km with all shallow water). A deeper layer, or a smaller reaction, is open. This may matter more than the speed.

### 18.4 Verdict
**Speed at craton temperature is not shown to fail, and not shown to work.** The scaled estimates (12 days to 15 years for a decimetre-scale zone) span the 150-day window and are built on borrowed activation energies. The decisive unknowns were then the driving force at 35-42 km (O18, since retired: DE-5) and the fluid supply (O17). Together with the unshown mafic layer (Section 15), these are the three conditions most likely to decide whether the idea survives.

### 18.6 Sources (Phase B step 4)
Albite, andesine and anorthite dissolution activation energies from the cited mineral-dissolution studies (a 1995 anorthite study, a review of albite dissolution at 100-300 °C, andesine at 150 °C); a JpGU 2006 abstract on plagioclase breakdown at 400-500 °C; Smit & Pogge von Strandmann 2020 (Section 17.8). Figures from search summaries, not full-paper reads.

---

## 19. Phase B step 5: does the craton Moho lie in the eclogite field? (2026-11-24)

**Question.** Section 18 raised O18: at 35-42 km (1.0-1.25 GPa) a cold craton lower crust may be below the pressure where eclogite is stable. How deep and how high-pressure are real craton Mohos, and how thick is the lower crust? **Method.** I computed it from data already in the project: CRUST1.0 (crustal boundaries and layer densities on a 1° grid; `Noah's Pangea v1/data/reference/crust1/`) and the 114 craton polygons of Hasterok et al. (2022; `Noah's Pangea v2/data/hasterok_2022/cratons.shp`). 5,709 grid cells fall inside the craton polygons. Their cosine-latitude area share is 8.0% of the sphere, matching the 8% in Section 4.1. Everything below is area-weighted. Pressure at the Moho comes from integrating the CRUST1.0 layer densities (g = 9.81 m/s²).

Chart: `images/dead_ends/04_craton_moho_pressure.png` (and `.svg`).

### 19.1 Results
| Quantity (craton cells) | 5% | 25% | Median | 75% | 95% |
|--------------------------|----|-----|--------|-----|-----|
| Moho depth below surface (km) | 31.7 | 36.5 | 39.0 | 41.5 | 46.2 |
| Pressure at the Moho (GPa) | 0.87 | 1.00 | 1.07 | 1.14 | 1.28 |
| Lower-crust layer thickness (km) | 8.2 | 11.3 | 12.5 | 13.5 | 15.0 |
| Lower-crust density (g/cm³) | 2.86 | | 2.92 | | 3.00 |

| Share of craton area with... | Fraction |
|------------------------------|----------|
| Moho deeper than 35 / 40 / 45 / 50 km | 0.84 / 0.36 / 0.08 / 0.01 |
| Moho pressure at least 1.0 / 1.2 / 1.3 / 1.4 / 1.5 GPa | 0.75 / 0.13 / 0.03 / 0.01 / 0.00 |
| CRUST1.0 lower-crust layer at least 3 / 5.5 / 7 / 10 km thick | 1.00 / 1.00 / 0.97 / 0.88 |

### 19.2 What this means
*Note: items 2-5 measure the eclogite gate, retired in DE-5. The pressure is within the garnet-granulite range the model now uses (Section 34.8).*
1. **The layer thickness requirement is met.** The model needs a 2.9-10 km layer (Sections 15.2 and 16.3). CRUST1.0 gives a lower crust 8-15 km thick (median 12.5 km) over essentially all craton area, with a density of about 2.9-3.0 g/cm³, in the gabbro range. That helps the "layer exists" requirement. Caveats: CRUST1.0 is a seismic model with assumed velocity-density relations, and whether the lower crust is mafic is disputed (Section 15.1). The "layer" is therefore the lower part of the lower crust, not a separate thin Moho layer.
2. **The pressure is mostly too low.** The median Moho pressure is 1.07 GPa, and only 3% of craton area reaches 1.3 GPa. Section 15.1 cites cratonic lower crust at 500-600 °C expected in the eclogite field at about 1.3-1.6 GPa, and eclogite facies quoted at 1.8-2.2 GPa. By that boundary, about 97% of craton area has its Moho below the eclogite field, and the rest of the lower crust is shallower still (its top is about 0.7 GPa for a 12.5 km layer).
3. **The boundary is uncertain.** One source in Section 15.1 describes conditions at about 1 GPa (35-40 km) as inside the eclogite field on a cratonic geotherm for a particular rock. Composition, temperature and kinetics all move the boundary. The test shows the Moho is mostly near the low-pressure edge, not that eclogite cannot form.
4. **If eclogite is not reached,** the product is garnet granulite (3.2-3.3 g/cm³, about 10% denser than a 2.9-3.0 starting rock). That is the low end of 9-17%, so the layer must be about 10 km for 0.91 km of drop, or 5.3 km with all shallow water (Section 15.2). The 12.5 km median lower crust fits those thicknesses, but only if essentially all of it converts, which is less likely at these pressures.
5. **Fluids cannot drive a reaction that is not thermodynamically favoured.** The reaction needs a pressure or temperature overstep. Where the rock sits below the eclogite boundary there is none to drive.

### 19.3 Verdict (revised; the original is in DE-5)
**The layer is thick enough and the pressure suits garnet granulite.** About 97% of craton area has its Moho below the eclogite field, but the model needs only about a 10% density gain, which garnet granulite gives across about 0.34-1.2 GPa (Section 34.8), and the median craton Moho is at 1.07 GPa. At 10% the layer that must convert is 5.5-8.8 km (Section 4.3) inside a 12.5 km median lower crust, so about half to most of it must be mafic and convert. The original verdict ("O18 is now the main weakness") rested on the eclogite gate and is in DE-5.

### 19.5 Sources (Phase B step 5)
CRUST1.0 (Laske et al.), local copy from v1; Hasterok et al. (2022) cratons, local copy from v2; eclogite-field pressure ranges from the cited studies in Section 15.1 (unverified in full). Computation is mine (`scripts/craton_moho_stats.py`).

---

## 23. Interface with DTAT (2026-11-24; rewritten 2026-12-21 for DTAT Draft 4)

CKDT and the Differential Terrane Accretion Theory (DTAT) depend on each other but are kept as two theories. Section 50 of the main file explains DTAT. DTAT Section 12 holds this table from its side. The 2026-11-24 table, written for the serpentinite layer and for venting along cracks, is in git history (commit f0e953f).

| Direction | Item | Status |
|-----------|------|--------|
| CKDT gives DTAT | Covered land: average drop 180-333 m, with 54-144 m of water over average land. Cold cratons covered, not sunk (Section 49) | Unresolved here |
| CKDT gives DTAT | Energy: 3.5-6.7×10²⁵ J released, 2.6-4.4×10²⁵ J left after melting | Computed in DTAT 7.5. Shared with any heat the cascade needs (O20) |
| CKDT gives DTAT | A possible slip layer: melt from the hornblende reaction (Section 49.2) | Candidate (DTAT 8.1) |
| CKDT gives DTAT | Heat budget B, H1-H5, H11 and the water budget H6 (Section 3) | DTAT cites them |
| CKDT gives DTAT | Sliding, uplift and peaks (DE-14) | Accepted by DTAT. New ocean floor (H9) and separating the continents are not: they belong to neither theory (Section 50.6) |
| DTAT gives CKDT | The land's return and today's submerged margins | Partly shown: enough crust; 24-125 m of sea-level fall unexplained once the released water goes back into the ground (DTAT 7.6, 9.5) |
| DTAT gives CKDT | Heat in the slip layer: up to about 40 K for 300 km at 1 MPa in a 3 km zone | Deep, so it does not reach the ocean (H3; DTAT 8.2) |
| Shared | Floating crust | CKDT needs it before the Flood (49.6). DTAT needs it reached within months (its D4) |
| Shared | Order of events: collapse, slide, collision | Not decided (DTAT D10) |

The registration test (do cratons still sit on keels?) has been run: DTAT 8.5.

**Rule for this file:** DTAT results are cited here only by pointing to the DTAT document, and nothing in CKDT's verdicts rests on DTAT.

---

## 24. Phase B step 9: craton Moho temperature from a conductive geotherm (2026-11-24, COMPUTED, INPUTS ASSUMED)

**Note:** 24.1-24.5 and 24.7 moved to DE-6 (a steady-state geotherm, which P1 does not allow), 24.8 to DE-7. The measured values in 24.6 stay and are the only Moho temperatures the model uses.

**Question.** Sections 19-21 need the temperature at the craton Moho (about 1.0-1.25 GPa). No source gave a present-day value (Section 21.7). **Method.** `scripts/dead_ends/craton_geotherm.py`: steady-state conduction with exponentially decreasing crustal heat production, T(z) = T0 + q_m z/k + (A0 hr²/k)(1 - e^(-z/hr)), where q_m = q0 - A0 hr. **Inputs from searches:** surface heat flow q0 = 40, 44, 47 mW/m² (Archean mean 41; Kalahari 47 ± 2); Moho depth 35-42 km (35-40 from search, 39 median from Section 19). **Inputs assumed from memory, not sourced:** surface temperature 15 °C, surface heat production A0 = 0.8-1.6 µW/m³, its decay depth hr = 8-12 km, conductivity k = 2.5-3.0 W/m/K. All 162 combinations are valid (reduced heat flow q_m 8-40 mW/m²). Nothing is fitted.

### 24.1-24.5 Steady-state Moho temperatures (moved to Section 38, DE-6)

### 24.6 Measured Moho temperatures from lower-crustal xenoliths (added 2026-11-24)
**Source read:** Rudnick, Apen and Ringwood (2024), "New insights into the age, composition, and thermal history of the lower crust", 12th International Kimberlite Conference extended abstract 12IKC-177 (text extracted from the PDF). This is a three-page summary. The papers it cites, Apen et al. (2022, Geochem. Geophys. Geosyst. 23: e2022GC010497, Siberia) and Apen et al. (2020, Tanzania), were **not read**: the publisher returned HTTP 403 and no open preprint was found. The data are on Dryad (doi:10.25349/D94K79).

| Region | Moho temperature | Basis (as stated in the abstract) | Crustal heat production |
|--------|------------------|-----------------------------------|------------------------|
| Siberian craton (Udachnaya) | **below 400 °C** at the time of kimberlite emplacement | Lower-crustal granulites preserve Archean-Proterozoic events | about 0.3 µW/m³ (from xenolith temperatures plus the Udachnaya garnet-peridotite P-T array) |
| Tanzanian craton | **500-600 °C** | Apatite and rutile both record pre-eruption dates | about 0.5 µW/m³ (stated for both Tanzanian regions) |
| Mozambique Belt | **above 650 °C** | Rutile and apatite open to Pb diffusion at eruption | about 0.5 µW/m³ |
| Montana (Great Falls Tectonic Zone, not a craton interior) | above 650 °C | Rutile open to Pb diffusion; slab-derived fluids present | not given |

- The abstract compares these with the continental average heat production of 0.8-1.0 µW/m³ and Archean regions at 0.56-0.73 µW/m³ (Jaupart and Mareschal 2014). My assumed 0.8-1.6 µW/m³ is therefore too high for cratons, and my sweep should be redone with 0.3-0.6.
- **Siberian surface heat flow is disputed.** The abstract says the measured values of 19 mW/m² "are impossibly low and suggest they are in error". My formula needs about 27-33 mW/m² at the surface to give 400 °C with 0.3-0.5 µW/m³ (my quick calculation, not saved as a script).
- **Method point:** the abstract does not describe the thermobarometry argument. A second-hand summary says ordinary thermobarometry overestimates Moho temperature in dry granulites; I could not confirm that from the abstract.
- **Dates:** the xenolith ages are conventional ages and are not used here (P1). Only the temperature inferences are.

**Consequence.** Measured present-day Moho temperatures span below 400 °C (Siberia) to 500-600 °C (Tanzania), and the craton median in this model (500 °C) is the upper half of that range. A craton Moho at 400 °C is 200-300 °C below the antigorite limit and further below the 600-800 °C that eclogitization needs, so O20 (heat to trigger) is harder at the cold end. The model must say which craton it describes. Heat is needed in every case, and it is least available where the Moho is coldest.

### 24.7 Rerun with measured heat production (moved to Section 38, DE-6)

### 24.8 Effect of the lower antigorite limit (moved to Section 38, DE-7)
What stays: the antigorite limit near 1.2 GPa is 500-550 °C (long runs) or 570-625 °C (one-week runs). Mode S needs the pre-Flood Moho below it and a heat input to cross it (O20).

---

## 25. Phase B step 10: the craton selection problem (moved to Section 38, DE-6 and DE-7)

---

## 28. Phase B close-out: claim register and the P9 decision (2026-11-25)

Phase B asked for a verdict on each claim and a plain answer to the P9 question. This section gives both from the results in Sections 14-27. It runs no new calculation and adds no new source. Verdict codes: **Supported** (arithmetic or sourced data back it), **Unsupported** (the sourced data point the other way, or nothing backs it), **Contradicted** (a test or premise rules it out), **Unresolved** (not shown either way).

### 28.1 Claim register
**Later changes to K10, K11, K13, K14, K16-K18, K22 and K23 are in Section 49.8.** K12 (is the Moho hot enough?) now has measured shares for one region: Section 51.1.

| ID | Claim | Verdict | Basis |
|----|-------|---------|-------|
| K1 | Cratons carry keels 150-250 km thick today | **Supported** | Section 14.1 row 10; Section 4.1 |
| K2 | A flood of Pangea needs about 0.91 km of uniform subsidence, or about 0.48 km with 1.3×10⁸ km³ of released water | **Supported** (arithmetic only) | Sections 4.2, 16. Rests on free parameters: mean land height 200 m, peak 610 m, cubit length, ocean floor fixed |
| K3 | A dense keel base drips off and lowers the surface | **Contradicted** | Net-dense keel would raise the surface (14.2); the drip leaves about 65 km of keel, against P9 (DE-1) |
| K4 | Moho peeling lowers the surface | **Contradicted** | Removes the whole keel, against P9 (DE-1) |
| K5 | Stretching of the margins is a flood source | **Contradicted** | Lowers sea level, so the interior must drop 60-147 m more (16.3) |
| K6 | Stretching explains the submerged transitional crust and Zealandia | **Unresolved** | The 92.6% submergence fits β of about 1.5-1.6 (DE-2, 14.1 row 8), but timing and mechanism are untested and the data would fit other causes |
| K7 | Shallow reservoirs release 1.3×10⁸ km³ | **Contradicted** as a net sea-level source (was Unsupported) | Section 35: the sediment (8.46×10⁷ km³ sourced) and oceanic-crust water lie under the ocean floor, so the basin gains what they lose. Net supply is about 3×10⁷ km³ (groundwater 2.3×10⁷ plus 0.5-1.6×10⁷ of serpentinite water) |
| K8 | A layer at the crust base collapses by 9-17% and lowers the land, leaving keels untouched | **Unresolved** | Not ruled out (15.3). Its supporting conditions are rated K9-K16 |
| K9 | Gabbro turns to eclogite at the craton Moho | **Retired** (DE-5) | The model needs only about a 10% density gain (garnet granulite, K22). The Unsupported verdict stands for eclogite itself |
| K10 | A serpentinized layer shrinks enough (23-25% of the solid) | **Supported** (volume only) | 2-4 km of layer is enough (21.2) |
| K11 | That layer exists under cratons | **Unsupported** | Serpentinite forms where water meets mantle rock, not under cratons (21.4, O19); not tested with seismic or magnetic data |
| K12 | The craton Moho is hot enough for the reaction to start | **Unresolved** (was Unsupported) | The pre-Flood Moho temperature is not measurable (P10). Measured xenolith values (24.6) are time-of-eruption values, and a Moho at or above the antigorite limit today fits a layer that has already broken down. The heat to add before the Flood is a requirement (O20), not a measured shortfall (DE-6, DE-7) |
| K13 | The reaction can finish within 150 days | **Unresolved** | The only measured analog is days to months of fluid flow through a decimetre-scale shear zone at about 820 °C (17.8). The rate at 500-700 °C over a whole layer is unmeasured (DE-3, DE-4) |
| K14 | Fluid reaches 35-42 km | **Unresolved** | No source found (O17); the slab analog depends on a subducting slab (17.7) |
| K15 | A lower-crustal earthquake triggers the first collapse and the cascade follows | **Unresolved** | A candidate only (17, O4); no data that cratons have such earthquakes (17.5) |
| K16 | The collapse also covers the warm margins (18% of Pangea) | **Unresolved** (was Unsupported) | The "needs cold crust" basis came from eclogite and serpentinite. Mode G prefers hot crust (34.1), but margin lower crust is thinner; untested (O16). Stretching would cover them (DE-2) |
| K17 | Boundary cracks guide the venting | **Unresolved** | Geometry allows it: 89% of continental area is within 250 km of a boundary (22). Nothing independent supports it; no suture map |
| K18 | Water vented from the Moho stays within the ocean heat budget | **Contradicted** for uncapped deep water (1.4-2.6 B); **Unresolved** for the capped fix | Sections 26, 27. The cap is 6-9×10⁷ km³ and needs 0.6-0.7 km of collapse; storage of the rest (about 8×10⁷ km³) in the crust is unchecked |
| K19 | The collapse heat stays deep (H3) | **Supported** | About 1.1 B at about 35 km, conduction time about 40 million years (4.7, 15.2) |
| K20 | Xenolith data show keels intact today | **Supported**, with a gap | Cool geotherms where sampled; samples do not reach 200-240 km (7.3) |
| K21 | CKDT alone solves H9 (new ocean floor) and H10 (block motion) | **Contradicted** | v2 results: O1 and O2 stand; handed to DTAT (5.2, 9) |
| K22 | Mafic lower crust densifies by about 10% (garnet granulite) at the craton Moho and lowers the land (mode G) | **Unresolved** | Lower crust 8-15 km thick at a median 1.07 GPa (19); the garnet-granulite transition spans about 0.34-1.2 GPa at 1,100 °C (34.8); mafic fraction, fluid, trigger and the transition at 500-900 °C not shown (34.7-34.9) |
| K23 | Weak Moho-layer material is scoured out from under the land (mode X) | **Unresolved** | Not tested; rate, shear heat and destination open (4.5) |

Tally of the 23 claims: 5 Supported (K1, K2, K10, K19, K20), 5 Contradicted (K3, K4, K5, K7, K21), 1 Unsupported (K11), 10 Unresolved (K6, K8, K12, K13, K14, K15, K16, K17, K22, K23), K18 split between Contradicted (uncapped water) and Unresolved (capped fix), and K9 retired (DE-5).

### 28.2 The P9 decision

The Phase B question was whether any mechanism satisfies P9, or whether none does.

**Answer: no mechanism is shown to satisfy P9 together with the flood requirement.**
1. **Every keel-removal mechanism fails P9.** The drip (K3) and peeling (K4) are struck. Stretching is not a flood source (K5).
2. **One P9-compatible mechanism family is left, the collapse of the Moho layer (K8, modes G, S and X), and it is not ruled out.** It is also not supported. It needs at once: a mafic lower crust that converts (K22) or a serpentinite layer (K11), fluid at 35-42 km (K14), a trigger (K15), the heat to start (K12) and, for mode S only, a way to shed the heat of the water (K18). Eclogite is not needed (K9 retired, DE-5).
3. **What stands without the collapse:** the flood geometry (K2), the heat limits (K19), the keel evidence (K1, K20) and a partial water source (K7, only groundwater sourced).

So CKDT is a **flood geometry plus a heat analysis plus candidate mechanisms not yet shown**. It does not yet have a mechanism that passes P4 (match known data).

### 28.3 Phase B items not closed

These were listed for Phase B and were not run. Each is carried forward and none changes a verdict above.
| Item | Status | Why not run | Carried to |
|------|--------|-------------|------------|
| Compare predicted flooded area with ETOPO 2022 and the 647/136 province data | **Not run** | Today's land is post-Flood, and the pre-Flood hypsometry is a free parameter (16.4), so such a comparison cannot test the flood geometry. It can test only the province note (DE-2), which that note already covers with the dataset's submerged shares | Phase C, as a script, if needed |
| Post-failure uplift against GIA and isostatic rebound data | **Not run** | Uplift and recession belong to DTAT (O12, DTAT D4-D6) | DTAT |
| Eclogite boundary at 500-600 °C | **Dropped** (Section 20: only the 1.9 GPa high-temperature value found) | Eclogite is not needed | DE-5 |
| Hacker 2011 and Matsuishi 2003 | **Not read** (obstacle log 13) | No longer needed | DE-5, DE-9 |

### 28.4 What this sets up for Phase E

The order of importance in Section 11 stays, with one change: the collapse conditions (K10-K16, K22-K23, O15-O20) are now the largest block of unresolved work, and they decide whether CKDT keeps any mechanism. O1 and O2 stay with DTAT.

---

## 29-31. Phase E steps 1-3: craton heat flow, the heat-flow disagreement, the per-craton table (moved to Section 38, DE-6)

Steady-state geotherm results. What stays as data: the Lucazeau grid matches the NGHF point measurements inside cratons (median difference 0.3 mW/m²), and local heat flow is low at Udachnaya (15-22 mW/m²) and the Tanzanian craton (about 35 mW/m²), as the cold xenolith temperatures there suggest.

---

## 33. Phase E step 5: are there lower-crustal earthquakes in cratons? (2026-11-25, FIRST PASS, SEARCH ONLY)

**Question.** The trigger candidate (Section 17, K15) is a lower-crustal earthquake in cold, dry crust that opens fluid pathways. Do such earthquakes occur at craton Moho depths (35-42 km)? **Method.** Web search only, two queries; results are abstracts and excerpts. No script.

### 33.1 Findings
| Item | Result | Source (excerpt only) |
|------|--------|-----------------------|
| Seismogenic thickness in Africa | Thin lithosphere: about 20 km or less. Around the Archean cratons the seismogenic layer can include the whole crust | Craig, Jackson, Priestley and McKenzie 2011, *Geophys. J. Int.* ("Earthquake distribution patterns in Africa") |
| Depth of the deepest events | Lower-crustal earthquakes down to about 35 km in parts of the East African Rift; another abstract mentions about 40 km | same; search summary |
| Why they are deep | A thick mantle root alone does not explain it; a strong dry granulite-like lower crust stays seismogenic at higher temperature | same |
| Where it is common | Seismogenic thickness is larger where tectonothermal ages are 1,500 Ma or more (the age is a deep-time reading, not used here) | same |
| Cratons overall | Fewer crustal earthquakes and a lower maximum magnitude than other stable regions, attributed to cold, dry lower crust and a depleted root | USGS stable-continental-region study (search summary) |
| Lower-crust earthquakes elsewhere | Restricted to forelands in shortening and to rifts where lithosphere thickness changes abruptly | Sloan, Jackson, McKenzie and Priestley 2011, central Asia (search summary) |
| Mantle events under a craton | Wyoming Craton, 2013: mainshock Mw 4.8 at 76 km, with eight of nine events more than 15 km below the Moho where T is probably above 700 °C | search summary |
| Depth accuracy | Crustal focal depths are harder to constrain than epicentres | Tibet study (search summary) |

### 33.2 What it shows
1. **The precondition is real.** Brittle failure in the lower crust at 30-40 km does occur in cratonic Africa. A lower-crustal earthquake at a craton Moho is therefore not excluded by observation.
2. **Today's quietness is not evidence against a Flood-time cascade.** Cratons are on the whole quiet now, and the deep events cited sit in rifts and at lithosphere-thickness steps. That describes the present. The model says today is the state after the collapse, with the stress released, so it predicts quiet cratons. The modern pattern therefore cannot test the trigger either way. What the observation does show is that the physics is available (brittle failure at 30-40 km). What it cannot show is whether the stress and trigger existed at the time of the Flood. Any such stress source would have to be named as an assumption (P4) and cannot be checked from today's seismicity.
3. **The same papers say the lower crust is dry.** A strong, dry granulite is what lets it be brittle, and it is also why the reaction needs fluid (O17). The observation supports the trigger and the fluid problem at once.
4. **Nothing found links an earthquake to a reaction in a craton.** The only linked case is the Holsnøy (Norway) analog already in Section 17.

### 33.3 Limits
Two searches, excerpts only, no focal-depth catalogue, and no study specific to Kaapvaal, Slave or Canadian Shield interiors. The papers' age statements are not used (P1).

### 33.4 Verdict
**K15 stays Unresolved, with a small gain:** lower-crustal rupture at craton Moho depth is observed, so the physics is available. Today's seismicity cannot test whether it happened at the Flood, and nothing ties an earthquake to a reaction.

### 33.5 Follow-up
- Look for evidence a past cascade would leave in cratons today, since seismicity cannot show it: reaction fronts or pseudotachylyte (fault-melt) in lower-crustal rock at Moho depth, a dense or high-velocity layer at the base of cratonic crust, and fractures along province boundaries (Section 22).
- Focal-depth catalogue studies of the Kaapvaal, Slave, Tanzania and Canadian Shield interiors would still show how brittle the lower crust is now.

---

## 34. Phase E step 6: exploring solutions to what hurts (2026-11-25, FIRST PASS, ASSUMED BOUNDARIES)

**Note:** the coverage shares this section computed come from a steady-state geotherm and are in DE-6; present elevation as the high ground is DE-12. What stays here is mode G's definition (34.1), the water lever (34.3) and the two addenda.

**Problems taken from the Phase E results.** (1) Coverage: the serpentinite window is about 2% of Pangea (Sections 29-31). (2) 84% of craton area is above the antigorite limit (Section 31). (3) O21: no cooler water source (Section 32). (4) The unsupported links (layer, fluid, trigger). **Method.** `scripts/flood_fraction_needed.py` (how much land must be lowered) and `scripts/dead_ends/coverage_modes.py` (what each mode can reach), on CRUST1.0 cells with the Lucazeau grid heat flow and the Section 24.7 geotherm. Continental crust here is CRUST1.0 cells with crust 25 km or thicker: 1.715×10⁸ km², against Pangea's 2.105×10⁸ km², so shares are of continental area.

### 34.1 Two modes, one assumed boundary
- **S (serpentinite window):** Moho T between 425 and 525 °C, layer assumed to exist (Sections 21, 25).
- **G (garnet-granulite densification of the lower crust):** the lower crust, if it is gabbro, becomes about 10% denser (Section 19.2). Subsidence available = lower-crust thickness × mafic fraction × 10%. It is dry, so it vents no water. **Assumed boundary:** Moho T of 600-900 °C and Moho P of at least 1.0 GPa. The search found garnet growth in mafic lower crust at 1-1.5 GPa (Jijal granulite at about 1.5 GPa and 800 °C; an Athabasca reaction at about 1 GPa), but **no boundary curve**. The boundary is my choice; Section 34.2 shows how much it matters.

### 34.2 Results (moved to Section 38, DE-6)
Steady-state coverage shares. What stays: CRUST1.0 continental Moho pressure median 1.01 GPa (60% at 1.0 GPa or more) and lower-crust thickness median 11.2 km.

### 34.3 The water lever: the collapse need not lower all of Pangea
The earlier budget (Section 16) took two extremes. A fuller version, `scripts/flood_fraction_needed.py`, lets each land cell end only as low as needed (cells below the final water level need no help). With pre-Flood heights spread between 0 and 610 m (mean about 200 m, three shapes tried), the result depends mainly on released water:
| Released water | Share of Pangea that must be lowered | Largest drop needed |
|---|---|---|
| none | 100% | 0.60-0.61 km |
| 2.26×10⁷ km³ (groundwater, verified) | 82-92% | 0.54-0.55 km |
| 7.3×10⁷ km³ (hot Moho water at its heat cap) | 47% | 0.40-0.42 km |
| 1.3×10⁸ km³ (all shallow reservoirs) | **14-22%** | **0.27-0.29 km** |
| 2.3×10⁸ km³ (present-depth ocean) | 0.1-1.8% | 0.07-0.08 km |
The 1.3×10⁸ km³ row agrees with the "highest ground only" case of Section 16 (279 m). The shares depend on the pre-Flood height distribution, which is unknown (16.4). **Rows above 3.9×10⁷ km³ use gross water (DE-13); Section 35.2 gives the net rows.**

### 34.4 What each problem looks like now (moved to Section 38, DE-12 and DE-6)

### 34.5 Limits
- G's boundary (T and P), the mafic fraction and the 10% density gain are assumptions; no boundary curve was found.
- The conductive geotherm is not trusted above about 900 °C; those cells are excluded from G.
- One heat-production set per run; continental Moho depth and lower-crust thickness are CRUST1.0.
- The pre-Flood height distribution (three Beta shapes) is invented; the real one is unknown.
- Nothing here tests whether a collapse can be triggered, spread or fed with fluid.

### 34.6 Verdict
**Route 1 is closed; mode G stays.** The route found here (about 1.3×10⁸ km³ of water, so only the highest 14-22% of land drops 0.28 km, with mode G in hot crust and the serpentinite window in cold) fails on Section 35: net shallow water is about 3×10⁷ km³, so 74-83% of land must drop by up to 0.5 km (DE-13). Its coverage shares are steady-state results (DE-6, DE-12). Mode G's definition (34.1) and requirements stay, and G is now the leading mode (Section 4.4).

### 34.7 Follow-up
- **Source the garnet-granulite boundary** for gabbro (pressure at 600-900 °C) and the mafic fraction of the lower crust (Section 37.2 step 4).
- Ask whether pre-Flood high ground can be placed from a source other than present elevation (DE-12).

### 34.8 Addendum: the garnet-granulite boundary search (2026-11-25, one extended search, abstracts only)
**Timeline correction (Section 36.3):** the "unreacted today" condition below should read unreacted before the Flood and reacted today where the collapse acted.
- **The transition is wide and gradual, not a line.** An experimental study of the gabbro-eclogite transformation (*Tectonophysics* 1966, authors not shown in the excerpt) puts the garnet-granulite transitional zone at about 3.4 to 12 kbar (0.34-1.2 GPa) at 1,100 °C. The pressure at which garnet appears and plagioclase disappears depends on the bulk composition. Density and seismic velocity change gradually across it.
- **Eclogite** is commonly described as forming above about 500 °C and 1.2 GPa for natural rocks (*Scientific Reports* excerpt). Mineral-equilibria modelling shows the granulite-eclogite transition is sensitive to ferric iron and bulk composition.
- **What this does to mode G:**
  1. The assumed boundary (T of 600 °C or more, P of 1.0 GPa or more) is not unreasonable, and may be conservative: the transition at lower temperature is expected at lower pressure than at 1,100 °C (slope not checked).
  2. **A gradual transition weakens the "unreacted today" condition.** If hot lower crust at 1.0-1.2 GPa and 700-900 °C is inside the transition zone, then at equilibrium it is already partly garnet granulite, and the collapse would be only the part that is kinetically stuck. Dry granulite that stays out of equilibrium is documented (Holsnøy), but how much of the 10% is still unreacted is not known.
  3. **The 10% density gain is a maximum,** reached only after full conversion. Partial conversion lowers the supply by the same share.
- **Status:** the boundary is still not sourced as a curve; this is bracketing only. Mode G stays conditional, now with a stated risk that the hot lower crust is already (partly) converted. Section 34.6 stands, and the "unreacted today" test in 34.7 matters more.

### 34.9 Addendum: is the lower crust unreacted today? (2026-11-25, one search, abstracts only; INCONCLUSIVE)
- **Siberia:** the lower crust is described as mainly mafic granulite, possibly heterogeneous. Very high P-wave velocities (above 7.2 km/s) in the lowermost crust are fitted by a mixture of rock types, and the same work argues for multistage magma underplating at the crust-mantle boundary.
- **Kaapvaal:** one paper notes that cratonic lower crust may be less mafic than lower crust under Proterozoic terranes (citing earlier work). That would lower the mafic fraction f for cratons.
- **Xenoliths are not faithful samples of in-situ velocity or density** (Hannuoba study): entrainment and surfacing change them. They cannot settle whether the rock is gabbro or garnet granulite at depth.
- **Not found:** Tanzania lower-crust data, density values for gabbro and garnet granulite, or a clean link between a 7.0-7.4 km/s layer and either rock.
- **Reading:** a mafic, heterogeneous lower crust with very high velocities at the base fits some garnet-bearing material already being present at the base, which is the risk named in 34.8. It is not shown either way. The craton mafic fraction may be below 0.5, and the steady-state run (DE-6) had G falling to 0.6% (0.48 km) or 29% (0.28 km) of continental area at f = 0.3.
- **Status:** the "unreacted today" test cannot be run with the sources found. Mode G stays conditional.

---

## 35. Phase E step 7: the net sea-level effect of the shallow water (O9) (2026-11-25, FIRST PASS, CORRECTS SECTION 5.1)

**Question.** Section 34's route rests on 1.3×10⁸ km³ of released shallow water (Section 5.1). Are those reservoirs sourced, and does each cubic kilometre of water leaving rock raise sea level by 196 m per 10⁸ km³ as the budget assumes? **Method.** One web search (sediment and oceanic-crust water) and `scripts/water_net_effect.py`. The calculation is arithmetic on volumes; no new physical input beyond the search values.

### 35.1 The error in the budget
The Section 4.2 and 16 water budget holds **the ocean floor fixed**. That is correct only for water whose source space does not become ocean basin. Water that leaves rock **under the ocean floor** lets the floor settle: the sediment compacts or the rock shrinks, and the basin gains volume equal to the volume lost. Only the difference raises sea level.
| Reservoir | Gross (km³) | Net effect on sea level | Net (km³) |
|---|---|---|---|
| Continental groundwater, to 2 km (Gleeson et al. 2016, sourced) | 2.26×10⁷ | the same as gross: the land does not become basin | 2.26×10⁷ |
| Ocean-sediment pore water (model 6×10⁷; **LaRowe et al. 2017: 8.46×10⁷**, sourced) | 6×10⁷ to 8.46×10⁷ | **zero**: the sediment compacts as the water leaves and the basin gains exactly that volume (if the pores stayed open the ocean would refill them) | 0 |
| Oceanic serpentinite (model: 5×10⁷, assumed) | 5×10⁷ | (w − s) / w, where w is the water volume per unit rock volume (0.28 at 10.7 wt%, 0.34 at 13 wt%) and s the solid shrink (0.23-0.25): **0.10-0.32** | 0.5-1.6×10⁷ |
| **Total** | **1.33×10⁸** (model) | | **2.8-3.9×10⁷** |

### 35.2 What it does to the flood geometry
Pre-Flood heights Beta(1.5, 3) on 0-610 m, mean about 200 m (same as Section 34.3):
| Water counted | V_r (km³) | Share of Pangea that must be lowered | Largest drop | Uniform lowering (Section 16 case A) |
|---|---|---|---|---|
| Gross model total (Section 5.1) | 1.33×10⁸ | 17% | 0.27 km | 0.47 km |
| **Net, upper** | 3.9×10⁷ | **74%** | **0.50 km** | 0.78 km |
| **Net, lower** | 2.8×10⁷ | **83%** | **0.53 km** | 0.82 km |
| Groundwater only | 2.3×10⁷ | 88% | 0.54 km | 0.83 km |
| None | 0 | 100% | 0.61 km | 0.91 km |
*(A coverage share from the steady-state maps stood here; moved to DE-6.)*

### 35.3 What it does to the model
1. **The 1.3×10⁸ km³ is a gross volume, not a sea-level source.** About half of it (the sediment pore water) is worth nothing, and the serpentinite share is worth 10-32%. The net is about **3×10⁷ km³**, close to the groundwater alone.
2. **Route 1 of Section 34 closes.** With 1.3×10⁸ km³ only 17% of land needed lowering. With the net water, 74-83% of land does, by up to 0.5 km, so the highest-ground shortcut mostly disappears.
3. **Section 16, 26 and 34 numbers that used 1.3×10⁸ km³ need re-reading:** the 0.48 km "uniform with all shallow water" case becomes about 0.8 km; cases B and C of Section 26.1a (Moho water at the cap plus sediment pore water, or shallow reservoirs only) lose most of their water.
4. **Not affected:** water that comes out of the continental Moho layer itself. It is under land, so its full volume counts, but it brings the heat problem back (O21).
5. **The sediment figure is now sourced** (LaRowe et al. 2017 gives 8.46×10⁷ km³, about 6.3% of sediment volume), which turns an assumption into a verified number. It does not help the budget.

### 35.4 Limits
- The cancellation assumes the sediment and rock settle freely; a rigid, open pore space under the ocean would be filled by ocean water, which gives the same net of zero.
- Net fractions for serpentinite use the Section 21 shrink (23-25%) and assumed water contents; the 5×10⁷ km³ reservoir size is itself an assumption. No global total for water in oceanic crust was found.
- The pre-Flood height distribution is invented (Section 34.5).
- The sea floor settling may also change other things not modelled (isostatic response of the displaced water load).
- One web search; the LaRowe paper itself was not opened.

### 35.5 Verdict
**Unsupported in the form used, and the correction goes against the model.** The shallow-water supply is about 3×10⁷ km³, not 1.3×10⁸. K7 is Contradicted as a net sea-level source (K7 row updated). The collapse must lower most of Pangea by up to 0.5 km (uniform 0.8 km) unless a water source that is not under the ocean floor is found. *(The coverage share that followed is a steady-state result, DE-6.)*

### 35.6 Follow-up
- Look for water sources whose space is not ocean basin: deeper continental pore and fracture water, hydrous minerals in continental crust, the sub-continental mantle wedge, or the Moho water of Section 26 (each raises the heat question).
- Check whether the model could instead raise sea level by displacing water (basins that fill, rising floor) rather than adding it; this was not examined.
- Open and read LaRowe et al. 2017; look for a global water inventory of the oceanic crust.

---

## 36. What carries over to pre-Flood Pangea, and what each candidate requires (2026-11-25, REVIEW)

**Why this section.** Sections 19 and 24-35 used present-day crust (CRUST1.0), present heat flow and the present craton polygons as stand-ins for the crust before the Flood. A global flood would have reconfigured the landmasses, and under the model's own timeline today is the state after the collapse. This section sorts what holds, records one conflict in the method, and replaces the map-based analysis with a table of requirements.

### 36.1 What carries over
| Item | Where | Status for pre-Flood Pangea |
|---|---|---|
| Flood geometry (Pangea area, mean height, water, cubits) | 4.2, 16, 34.3, 35 | **Carries.** Uses only P5 values and water volumes |
| Net-water logic (water leaving rock under the ocean floor adds little) | 35 | **Carries** as geometry |
| Sizes of the water reservoirs | 5.1, 14.1, 35 | **Do not carry.** Today's groundwater and sediment are post-Flood values; much sediment may be Flood deposit. Sediment is net zero anyway |
| Heat physics (water, steam, budget B, H1-H5) | 3, 26, 27 | **Carries** |
| Reaction physics (serpentinite shrink, antigorite limits, kinetics, density gain) | 17, 18, 21, 32, 34 | **Carries** as properties |
| Craton polygons as rigid cores with keels (P9) | 4.1, 31 | **Carries as identities**; the numbers attached to them are today's |
| Moho depth, pressure and lower-crust thickness (CRUST1.0) | 19, 31, 34 | **Proxy.** Reasonable inside stable cratons (the collapse thins a layer by under 1 km); weak for margins and orogens, which DTAT treats as partly built after the Flood |
| Moho temperature from surface heat flow | 24, 25, 29, 30, 31, 34 | **Does not carry.** See 36.2 |
| Coverage figures (2%, 12%, 28-37%) and "84% above the limit" | 29, 31, 34, 35 | **Present-day, steady-state results; not statements about pre-Flood Pangea** |
| Measured xenolith Moho temperatures (below 400 °C, 500-600 °C, above 650 °C) | 24.6 | **Direct measurements**, but at the time of eruption, not necessarily before the Flood |
| Present elevation as a proxy for the high ground | 34.4 | Already flagged weak; **does not carry** |

### 36.2 A conflict in the method
Sections 24, 25 and 29-31 infer the Moho temperature from the surface heat flow by assuming a **steady conduction profile**. Section 3.2 gives the conduction time through 10 km as about 3 million years and through 100 km as about 300 million. Under P1 (about 6,000 years) a steady profile cannot have formed, and a surface heat flow constrains only the top few hundred metres (√(κt) for κ = 10⁻⁶ m²/s and 4,370 years is about 0.37 km). The thermal state at depth is then an initial condition, not something surface heat flow measures. The H3 argument (heat released at 35 km stays deep for about 40 million years) uses the same slow conduction, so the two parts of the model disagree.
- **Consequence.** Only direct measurements (the xenolith temperatures of Section 24.6) can be used for Moho temperature. The heat-flow maps stay as a picture of what a steady-state Earth would show.
- **DTAT.** DTAT Section 12 lists "the Moho temperature of cratons (CKDT 24-25)" as an item handed to it. That item carries the same limit.

### 36.3 A correction to the timeline in 34.8-34.9
*The density check below cannot discriminate and is replaced by Section 49.3.*

Those addenda asked whether the hot lower crust is **unreacted today**. Under the model's timeline it must be unreacted **before the Flood** and already reacted **today** in places where the collapse acted. The fingerprint to look for is therefore a dense lower crust (garnet granulite, 3.2-3.3 g/cm³, Section 19.2) in the collapsed places.
- **Check made (`scripts/dead_ends/coverage_modes.py`):** CRUST1.0 lower-crust density is 2.92 g/cm³ (10-90%: 2.86-3.03) over continental crust, **2.92 in the G candidate cells** and 2.91 in the S window cells, with **0.0% at 3.15 or more** anywhere.
- **Reading:** if mode G had acted over the cells that meet its conditions, a dense lower crust would be expected there. It is not seen, but CRUST1.0 densities come from assumed velocity-density relations and are almost uniform, so **the test cannot discriminate**. It is a weak point against G, not a contradiction.

### 36.4 Requirements table: what pre-Flood Pangea must have been, and what can check it
| # | Requirement | Needed by | Check available now | Status |
|---|---|---|---|---|
| C1 | At least about 3×10⁷ km³ of net water, or more from sources not under the ocean floor | both | none for pre-Flood values | **Not shown** (O9, Section 35) |
| C2 | The collapse leaves every craton keel at 150-250 km (P9) | both | keels today are 150-250 km | **Consistent** |
| C3 | Heat released stays deep or leaves the ocean within budget (H3-H5) | both | physics only | **Open** (O21) |
| C4 | The state after the collapse matches today's data (P4): Moho depth, lower-crust density and thickness, no leftover signs of a cascade that today's data contradict | both | CRUST1.0, seismic data | **Not contradicted, not tested** (36.3) |
| S1 | A serpentinized layer 2-4 km thick at the crust base, under the high ground at least | S | none | **Not shown** (O19) |
| S2 | Moho temperature of about 425-525 °C before the Flood, with no more than 100 °C to add | S | xenoliths only: below 400 °C (Siberia), 500-600 °C (Tanzania) | **At the edge or below** for the two measured cratons |
| S3 | A source of water at the Moho to make the layer, and an exit for the water when it breaks down | S | none | **Not shown** (O17, O19) |
| S4 | A trigger and a cascade | both | observation of lower-crustal rupture in cratonic Africa (Section 33); today's quiet cannot test a Flood-time trigger | **Not shown** (O4) |
| G1 | Lower crust at least 10 km thick, with a mafic fraction of at least 0.3-0.5 | G | CRUST1.0 median 11.2 km; mafic fraction unknown or lower under cratons (34.9) | **Partly shown** |
| G2 | Moho at or above about 1.0 GPa and 600-900 °C before the Flood | G | pressure from CRUST1.0 (proxy); temperature not measurable | **Pressure shown for cratons; temperature not shown** |
| G3 | Gabbro unreacted before the Flood and reacting in the Flood | G | density fingerprint is non-discriminating (36.3) | **Not shown** |
| G4 | Fluid to start the reaction, and a trigger | G | Holsnøy analog only | **Not shown** (O17, O4) |

### 36.5 What this does to the model
1. **The map-based "hurts" become "unknown", not "shown to hurt".** The 2% coverage, the 12% craton window and the 84% above the limit were computed from a present steady geotherm. Treat them as the present-day picture only.
2. **K12 rests on Section 24.6 only** (measured xenolith temperatures); Sections 29-31 are not evidence for or against it.
3. **What was not touched:** the heat physics, the reaction physics, the net-water correction (35), and the flood geometry. Section 35, the largest setback, stands.
4. **The model now has a requirements table (36.4) with 12 rows.** Of these, only C2 is consistent with data; two are partly shown (G1, G2 pressure); the rest are not shown. None is contradicted by a direct measurement.

**Note.** The steady-state results named in item 1 are now in DE-6, and K12 rests on no evidence either way (DE-7). The requirements table (36.4) is the test list; its S2 row should read the xenolith values as post-Flood (P10).

### 36.6 Limits
- This is a review, not a new calculation, apart from the density check in 36.3.
- Whether the Flood changed crustal thickness or Moho depth by more than the collapse itself is unexamined (DTAT collisions and orogeny).
- The xenolith temperatures are the only direct temperature data; they are three regions plus the Mozambique Belt, and the source was an abstract (Section 24.6).

---

## 39. Requirements ledger, and mode G's own heat (2026-12-14, FIRST PASS)

**The ledger.** `scripts/ledger.json` lists, for each mode, what is needed, what can be shown, the gap, and the input the gap is most sensitive to, for eight open problems (O4, O9, O15, O16, O17, O19, O20, O21). `scripts/ledger.py` prints it (`python ledger.py G`, or `python ledger.py O20`). Shared calculations are in `scripts/ckdt/`, with tests in `scripts/tests/`; this is the start of the Phase C rebuild. When an entry changes, edit the ledger in the same turn.

**Question.** How much does mode G's own collapse warm the layer that converts (O20)?

**Method.** The layer that converts is tied to the drop: thickness = drop / (d/(1+d)) for a density gain d (Section 4.3). The energy is the gravitational energy of the column sinking above it (2800 kg/m³, Moho 39 km, counted to the middle of the layer). All of it is assumed to stay in the layer (3000 kg/m³, 1000 J/kg/K, assumed).

| Density gain | Whole layer heated | All heat in 30% of it | All heat in 10% of it |
|---|---|---|---|
| 10% | 30 K | 101 K | 302 K |
| 15% | 44 K | 148 K | 443 K |
| 20% | 57 K | 191 K | 572 K |

(0.5 km drop. For 0.8 and 0.9 km at 10%, the whole-layer value is 29 and 28 K.)

**Findings.**
1. **The warming hardly depends on the size of the drop.** A bigger drop releases more energy but needs a thicker layer to convert.
2. **A thin-layer figure does not apply to mode G.** The earlier Section 37 estimate of 60-110 K for a 3 km layer assumed the layer could be chosen separately from the drop; at 10% denser a 3 km layer gives only about 0.27 km of drop.
3. **Concentration is the lever.** Spread evenly the warming is small; in narrow zones, like the fluid-fed shear zones of Section 17.8, it could reach hundreds of K. Nothing here shows that it concentrates that way. **Corrected in Section 44:** concentrating the heat warms only the share that holds it, so it does not help the drop.
4. **Conduction cannot pass the heat on.** It reaches about 3.6 m in 150 days. The next block must be reached by stress or fluid (O4), or make its own heat as it deforms. The same distance means zones only a few metres thick would lose part of their heat sideways during the Flood.

**Limits.** Upper limit: not all the released energy need end up in the converting layer. Reaction enthalpy is not included. The starting temperature is unknown (P10), so whether 30 K is enough cannot be said.

**Verdict: Unresolved.** Mode G supplies a modest amount of its own heat. Whether it is enough depends on the starting temperature and on how concentrated the deformation is. No Section 28 verdict changes.

---

## 40. Toy cascade: what a chain of collapsing blocks would need (O4) (2026-12-14, TOY MODEL)

**What it is.** A grid of equal blocks (`scripts/ckdt/cascade.py`, run with `python cascade.py`). A share of the blocks is *ready* (has the rock and water to collapse); the rest never collapse. Each ready block has a strength drawn evenly from 0 to 1. It collapses when *nudge* (a load on every block at once) plus *push* (the load from each collapsed neighbour, times their number) reaches its strength. It is not a physical model: none of the three inputs is measured. It shows what they would need to be.

**Results** (share of all blocks collapsed, 200 x 200 grid, mean of 5 random grids, seed 1656):

| Start | Ready share | Push per neighbour | Covered |
|---|---|---|---|
| 1 block | 0.85 | 0.5 | 11% |
| 1 block | 0.95 | 0.5 | 76% |
| 1 block | 1.00 | 0.4 | 1% |
| 100 blocks | 0.95 | 0.5 | 95% |
| Nudge 0.01 everywhere | 1.00 | 0.4 | 82% |
| Nudge 0.05 everywhere | 0.95 | 0.4 | 85% |
| Nudge 0.20 everywhere | 0.95 | 0.3 | 88% |

**Findings.**
1. **The ready share sets the ceiling.** Lowering 74-83% of the land (Section 35) needs at least that share ready, however hard the push.
2. **It is close to all or nothing.** Below a threshold the chain dies within a few blocks; above it, it crosses most of the grid.
3. **Slow, fast, slow.** With one starting block at ready 0.95 and push 0.5, four of five grids built up slowly, peaked in the middle and tailed off. The fifth died after 3 steps.
4. **One start is very demanding:** ready about 0.95 or more, and each collapsed neighbour adding about half the largest strength.
5. **A nudge everywhere lowers the bar** and finishes in fewer steps: it works as many starting points at once. A larger nudge allows a smaller push.
6. **Time.** With one start the chain takes about 290 steps on this grid (blocks about 70 km across), so about half a day per step to finish in 150 days. The step count of a single-start chain roughly doubles when the blocks are half as wide; with a nudge it grows little.

**On "everything ready at once".** This is the nudge case, and it is not a dead end. It needs two things that are not shown. (a) Blocks that are close to failing yet stand for the 1,656 years before the Flood: the toy starts with no load and assumes this. (b) A source for the nudge. For mode S, the antigorite breakdown temperature is a mineral property and cannot have been different (P3, P4), but the pre-Flood temperature at the Moho is unknown (P10) and could have been nearer that limit. That would be a stated initial condition, not a result: radiogenic heating over 1,656 years warms the rock by only about 0.01 K, so the state could not have built up in that time.

**Limits.** Square grid, four neighbours, equal blocks, load passes only to direct neighbours and never fades. Real stress spreads farther, which would likely change the thresholds. Strengths are uncorrelated between neighbours. Nothing ties a step to a length of time.

**Verdict: Unresolved.** The model turns O4 into two requirements: a ready share of at least about 0.75 (nearer 0.95 from a single start), and either a strong push or a nudge applied widely. No Section 28 verdict changes.

---

## 41. How much push one collapsing block gives its neighbour (O4) (2026-12-14, FIRST PASS)

**Question.** Section 40 used an invented push. What does a collapsing block really put on the block beside it?

**Method.** `scripts/ckdt/stress.py`. The block is a flat strip 72 km wide (the toy's block size) that closes by the 0.5 km drop. In an elastic solid with no free surface this is two edge dislocations at its ends, which gives the added compression in the plane of the layer at distance x beyond the edge: G d / (2 pi (1 - nu)) x (1/x - 1/(x + W)). G = 40 GPa and nu = 0.25 are assumed.

| Distance beyond the edge | Added compression |
|---|---|
| 5.5 km | about 700 MPa |
| 18 km | 190 MPa |
| 36 km (middle of the neighbour) | 80 MPa |
| 72 km (its far side) | 29 MPa |
| 144 km (two blocks away) | 10 MPa |

Averaged over the neighbour (from 5.5 km out, half the layer thickness): **about 125 MPa of compression, about 100 MPa of added pressure**. For blocks 36-144 km wide and G of 30-70 GPa the pressure change is 50-270 MPa.

**What that is in the toy's units** depends on what decides when a ready block goes.

| If a block waits on | Spread of "strength" | Push per neighbour | Reading |
|---|---|---|---|
| Pressure to run the reaction | about 0.86 GPa, the width of the garnet-granulite transition (34.8, measured at 1,100 °C) | **about 0.12** (0.06-0.31) | Weak. With ready share 0.95 the toy needs a nudge of about 0.45 (some 0.4 GPa) to cover 74% |
| A fracture that lets fluid in | not known. Earthquake stress changes are a few MPa (from memory) | could be far above 0.5 | Strong, if blocks are already near breaking and water is there |

**Findings.**
1. **The push is large as a mechanical load** and reaches past the next block, though weakly. It is strongest at the edge, where it could crack rock.
2. **It is small as a way to force the reaction by pressure alone.**
3. **So the cascade more likely works through cracking and fluid than through pressure.** This is an inference; the fracture strength of a primed block is unknown.

**Limits.** No free surface (the block is about twice as wide as it is deep, so this is a large error, and probably overstates the push). No fault at the block edge. A strip, not a square block. Elastic rock; hot lower crust would relax some of the stress. The sideways pull from the shrinking layer is not included. The 0.86 GPa spread is at 1,100 °C, hotter than the Moho is likely to have been.

**Verdict: Unresolved.** Section 40's push is now about 0.1 for the pressure route. The fracture route has no number. No Section 28 verdict changes.

*The missing number for the fracture route is in Section 49.5.*

---

## 44. Do shear zones concentrate enough heat for mode G? (O20, O17) (2026-12-15, FIRST PASS)

**Question.** Section 39 found about 30 K of warming over the converting layer, or about 300 K if all the heat lands in a tenth of it. Do narrow shear zones deliver that?

**Source read.** Kaatz et al. (2021), *Tectonics* 40, e2020TC006572 (open access, text read): two mapped outcrops on Holsnøy. Their ages, and the strain rate they borrow to set a fluid diffusivity, are not used (P1). Zertani et al. (2019), the island-wide map, could not be read (access refused), so there is no area-wide converted fraction.

**What is mapped**
| | Outcrop A (earlier stage) | Outcrop B (later stage) |
|---|---|---|
| Unreacted granulite | 69% | 58% |
| Eclogite in shear zones | 17% | 23% |
| Eclogite formed without shearing | 14% | 16% |
| Mean shear zone width | 0.5 m | 1.3 m |
| Spacing / width | about 4.2 | about 1.6-2.6 |

The zones widen as they deform, and the authors conclude that this needs a continuous or repeated fluid supply. Zones up to a few hundred metres wide and almost fully converted areas exist elsewhere on the island.

**Findings**
1. **Outcrop-scale zones do not keep their heat.** They are about 2-3 m apart (my arithmetic from the table), and heat conducts about 3.6 m in 150 days. It would even out across the network.
2. **Wide zones keep it, but energy is conserved.** A tenth of the layer at about 300 K converts hot only that tenth, about 0.05 km of the 0.5 km drop. The average over all converted rock cannot exceed the 30 K of Section 39. A moving front does not carry the heat forward: at metres per day it far outruns conduction.
3. **At Holsnøy the control is fluid.** Conversion follows the water, and part of it happens with no shearing.
4. **The fluid must get very close to all the rock.** Distance reached is about sqrt(D t) for t = 150 days (diffusion only). With D = 2×10⁻⁸ m²/s (Li in free fluid, Section 17.8) it is about 0.5 m; with D about 10⁻¹² m²/s (wet grain boundaries, quoted by Kaatz et al.) about 4 mm. So water-carrying cracks must be about 1 m apart, or closer, through a layer 5.5 km thick.

**Limits.** These rocks went to eclogite at about 700 °C and 2 GPa, not to garnet granulite near 1.07 GPa. Two small outcrops of incipient conversion. Pressure-driven flow can be much faster than diffusion and is not computed. Reaction enthalpy is not included. A small hot share could still matter as a trigger.

**Verdict: Unsupported** that shear zones give mode G more useful warming. Mode G is not ruled out: it needs a starting temperature at which fluid alone runs the reaction (not sourced as a curve, P10), and a way to get fluid through the layer (O17). No Section 28 verdict changes.

---

## 45. Can water reach every metre in time? (O17) (2026-12-15, FIRST PASS, ASSUMED INPUTS)

**Question.** Section 44 found, by diffusion alone, that water-carrying cracks must be about 1 m apart. Can pressure-driven flow do it?

**Method.** `scripts/ckdt/flow.py`. A wetting front filling the rock as it goes: distance = sqrt(2 k dp t / (mu phi)), t = 150 days. Water viscosity mu = 1.1×10⁻⁴ Pa s (IAPWS, 1 GPa, 700 °C, computed). Excess water pressure dp = 100 MPa (assumption). Water taken up per volume of rock, phi = 0.003 (pores only, the porosity of Section 17.8), 0.006 (plus about 0.1 wt%) or 0.03 (about 1 wt%). Garnet granulite holds no water in its main minerals, so the low end may apply to mode G (inference).

**1. From a crack into a block: probably yes.**
| Permeability of the uncracked rock | Distance in 150 days (phi 0.003 / 0.006 / 0.03) |
|---|---|
| 8×10⁻²⁴ m² (lab, intact gabbro, low end) | 0.25 / 0.18 / 0.08 m |
| 2×10⁻²² m² (lab, intact gabbro, high end) | 1.3 / 0.9 / 0.40 m |
| 8×10⁻²⁰ m² (mean crust curve at 39 km) | 25 / 18 / 8 m |

To cover 0.5 m the rock needs about 3×10⁻²³ to 3×10⁻²² m². That is inside the lab range or just above it, so cracks would be about 0.2-3 m apart on lab values and much farther apart if the rock in bulk is as leaky as the crust curve. The lab values are at up to 25 MPa effective pressure on intact gabbro, not hot granulite.

**2. Down the main cracks through 5.5 km: needs open cracks.** The bulk permeability needed is about 4×10⁻¹⁵ to 4×10⁻¹⁴ m². The crust curves at 39 km give 8×10⁻²⁰ (mean) and 3×10⁻¹⁷ (disturbed), 150 to 500,000 times less. But the need is met by hairline cracks: about 0.04-0.08 mm wide every metre, or 0.2-0.4 mm every 100 m (cubic law). The question is whether such cracks open and stay open at about 1 GPa, which takes water pressure close to the rock pressure. Lower-crustal earthquakes (Section 33) show rock can break there; they do not show a connected network.

**3. The amount of water is a new limit.** The layer under 74% of Pangea is about 8.6×10⁸ km³ of rock. Filling it takes about **3×10⁶ km³** (pores only), 5×10⁶ km³, or **2.6×10⁷ km³** (1 wt%). The net shallow water is only about 3×10⁷ km³ (Section 35), so if the reaction locks up 1 wt% and that water is the source, most of the flood water is gone.

**Porosity feedback** (Section 17.1) helps: the reacted rock shrinks, which opens pores, and closing them can push the same water on into unreacted rock. It is not computed. Pores left open would also mean no drop. The reaction must start before it can help.

**Limits.** One-dimensional flow, constant permeability, no capillary effects, no water consumed beyond phi, no time for the cracks to form. dp could be higher or lower by a factor of 10, which scales distance by about 3. Fracture energy is not computed.

**Verdict: Unresolved.** Transport is no longer ruled out by rate: the last metre is plausible and the main supply needs only hairline cracks. It now rests on three things not shown: a crack network through the layer under most of Pangea, water at near rock pressure at 35-42 km, and a source for 3×10⁶ to 3×10⁷ km³ of it. No Section 28 verdict changes.

**Sources.** Manning & Ingebritsen 1999; Ingebritsen & Manning 2010 (*Geofluids*); Trimmer, Bonner, Heard & Duba 1980 (*JGR* 85, B12). All from search summaries; the papers were not opened.

*Superseded for hornblende-bearing rock (Section 49): the water is already in the rock, so neither the delivery nor the amount in part 3 is needed.*

---

## 46. The "fountains of the great deep" as the water at the Moho (moved to Section 38, DE-16)

Not adopted: it needs water sealed below the Moho layer as an unprovable starting condition (owner's decision, 2026-12-15). O17 has no source.

---

## 48. Reflection and receiver-function search for a double Moho under cratons (O19, O15) (2026-12-15, SEARCH AND TWO PAPERS READ)

**Question.** Section 47: mode S should leave a 1.5-1.7 km layer (Vp about 7.7-7.8 km/s) under the crust, seen as a double Moho.

**Read.** Abbott, Mooney & VanTongeren 2013, *Tectonophysics* 609 (review of Archean craton Mohos) and James 2003, *The Leading Edge* (Kaapvaal project). Their ages are not used (P1); the grouping "undisturbed Archean" is theirs. Kennett & Saygin 2015 (Australia, reflection profiling) could not be read (access refused).

**What they show**
| Item | Finding |
|---|---|
| Kaapvaal near Kimberley | Crust-mantle transition **less than 0.5 km**, Moho flat within 1 km (Niu & James 2002, as given by James 2003) |
| Central Kaapvaal reflection profiles | Locally flat, sharp Moho; refraction gives a 1-3 km transition (Durrheim & Green 1992, as given by Abbott et al.) |
| Undisturbed Kaapvaal and Zimbabwe cratons | Sharp Moho, few internal boundaries, **no high-velocity lower crust**; lowermost crust near Kimberley is felsic to intermediate (about 2.86 g/cm³) |
| Younger Archean crust | About 67-74% has a sharp, flat Moho |
| Australia | A review reports a double Moho in several Precambrian places, including Yilgarn margins, read with underthrusting (search summary only; spacing unknown) |

**Reading**
1. **Mode S leftover.** A 1.5 km talc-olivine layer should not fit inside a transition under 0.5 km. Near Kimberley it appears to be absent. The refraction figure of 1-3 km is looser and would not exclude it.
2. **Mode G leftover.** Converted mafic lower crust should be fast and dense. Where these authors looked, it is absent. This also differs from the CRUST1.0 values of Section 19 (2.9-3.0 g/cm³ over 8-15 km).
3. **Elsewhere is open.** Disturbed and off-craton areas have diffuse or complex Mohos, the Fennoscandian Shield has high-velocity lower crust (Section 15.1), and the Australian double Mohos are unread.

**Limits.** One well-studied region carries most of the weight. Strong talc anisotropy could raise its speed toward mantle values and hide the lower boundary. The resolution behind "less than 0.5 km" was not checked in Niu & James.

**Verdict: Unsupported** for a leftover layer under undisturbed Kaapvaal, from mode S or mode G. *(Corrected in Section 49.3: up to 13-32% of the land needs no drop, so this does not follow.)* Since the Flood must cover all land, a craton with neither leftover needs another explanation (mode X removes material and would leave a sharp Moho, but is untested). Section 28 verdicts are not changed here; O15 and O19 should be re-judged.

---

## 51. Simpler answers to O20 and O4 (2026-12-22, FIRST PASS)

**Question.** The review of 2026-12-22 asked whether the open blockers have simpler answers. Results are used in Sections 49.1, 49.4 and 49.5.

### 51.1 How much crust is hot enough (O20)
**Method.** `scripts/moho_temperature_map.py`. Schutt, Lowry & Buehler (2018) turn the speed of Pn, the seismic wave that runs just under the Moho, into temperature. That uses mineral properties and assumes one mantle composition; it does not use heat flow or a steady geotherm, so P1 allows it. The values are today's (P10), and Section 49.4 says why they should be close to those of the Flood. They are for the top few km of the mantle, taken here as the crust base.

| Area | Median | ≥ 550 °C | ≥ 600 | ≥ 650 | ≥ 700 | ≥ 750 | ≥ 800 |
|---|---|---|---|---|---|---|---|
| All of the map (25-50° N, 126-88° W) | 649 °C | 82% | 66% | 50% | 36% | 22% | 12% |
| Craton polygons | 668 °C | 85% | 71% | 56% | 39% | 21% | 12% |
| Not craton | 642 °C | 81% | 64% | 47% | 35% | 23% | 13% |
| Not craton, east of 105° W | 597 °C | 74% | 49% | 27% | 13% | 7% | 4% |
| Not craton, west of 105° W | 737 °C | 92% | 85% | 77% | 65% | 44% | 25% |

**Reading.** The old Step 1 said the model fails if most non-craton crust is below about 750 °C and no cooler reaction is found. The first half is now true for this region (77% is below). The model lives only if the cooler reaction is fast enough. Craton polygons here are no colder than the rest, so "craton" is not a safe stand-in for "cold".

### 51.2 The sea as a push (O4)
**Method.** `scripts/sea_load_cascade.py`, part 1. The Section 40 toy with a push of 100 MPa, one start, and the weight of the water as the nudge. Share of blocks that collapse, for 75% / 85% / 95% ready:

| Spread | No water | 54 m (0.5 MPa) | 144 m (1.4 MPa) |
|---|---|---|---|
| 150 MPa | 8 / 83 / 95% | 54 / 83 / 95% | 60 / 83 / 95% |
| 200 MPa | 0 / 11 / 76% | 7 / 63 / 95% | 18 / 70 / 95% |
| 250 MPa | 0 / 0 / 0% | 1 / 3 / 15% | 4 / 8 / 34% |
| 300 MPa | 0 / 0 / 0% | 1 / 1 / 2% | 2 / 3 / 6% |

**Reading.** The load is small but reaches every block, which starts the chain in many places at once. It widens the workable spread from about 100-150 to about 200 MPa. **Limits:** all of Section 40's; the full depth is applied from the start, though it builds up as land sinks; and pressure can clamp a fault as well as load it.

### 51.3 Lower hills (O15, O16)
**Method.** The same script, part 2: heights scaled down, 3.35×10⁷ km³ of net water, land sinking only as far as it must.

| Highest ground | Largest drop | Land that must sink | Layer at 6 / 10 / 14% denser |
|---|---|---|---|
| 610 m (P5's limit) | 516 m | 78% | 9.1 / 5.7 / 4.2 km |
| 500 m | 408 m | 72% | 7.2 / 4.5 / 3.3 km |
| 400 m | 310 m | 65% | 5.5 / 3.4 / 2.5 km |
| 300 m | 213 m | 53% | 3.8 / 2.3 / 1.7 km |

**Reading.** The 0.5 km target is the worst case P5 allows. Lower hills ease O15 and O16, but pre-Flood heights cannot be checked, so this shows the range and is **not** used as a fix.

### 51.4 Speed of the cooler reaction
One web search for garnet growth in mafic rock at 550-650 °C found no figure for days to years. The natural timescales it returned were mostly 10⁴ years or more, partly from methods P1 excludes. That is not a measurement of cracked, water-bearing rock, but it does not help the model. Below the melting point the freed water would not go into melt. Where it goes, and whether any reaches the surface hot (old O21), would need checking.

**Verdict: Unresolved.** O20 changes from "is the crust hot enough?" to "is the reaction fast enough at 550-650 °C?" The first now has a partly favourable answer for one region. The second has none. *(Section 52.1 finds one, for wet powder.)*

**Sources.** Listed in Section 49. Abstracts, search summaries and the temperature data file only; no paper was read in full. The 825 ± 25 °C in Section 49.1 was rechecked against the Wolf & Wyllie (1993) abstract and is right; their 1994 abstract gives 850 °C.

---

## 52. Laboratory answers for O20, O15, O4 and O16 (2026-12-22, FIRST PASS)

**Question.** A second review the same day asked for simple, factual answers to the open blockers. Results are used in Sections 4, 9, 37 and 49.

### 52.1 Speed below the melting point (O20)
**Source read in full text.** Ernst & Liu (1998), *American Mineralogist* 83:952-969: basalt plus water, 650-950 °C, 0.8-2.2 GPa. This is the "no figure found" of Section 51.4.
- Average run lengths, chosen because reactions were slow: **4, 7, 30 and 50 days at 900, 800, 700 and 650 °C.**
- Garnet present near the craton Moho pressure: 800 °C and 1.0 GPa; 750 °C and 1.0 GPa (336 h); 700 °C and 1.0 GPa (573 h, from their Figure 1); 700 °C and 1.2 GPa (264-500 h). None at 700 °C and 0.8 GPa.
- Their Figure 1 (my reading of the graph): garnet starts at about 0.8 GPa at 600 °C and 0.87 GPa at 700 °C. Plagioclase is gone above about 1.1 GPa at 600 °C and 1.3 GPa at 700 °C. Melting starts between 700 and 750 °C.
- At 28 kN per cubic metre, 0.8 and 1.1 GPa are about 29 and 40 km.

**Scaling** (`scripts/cool_route.py`). The run lengths follow an Arrhenius slope of about 96 kJ/mol, which gives about 100 days at 600 °C, 150 days at about 575 °C and 230 days at 550 °C.

**Limits.** Powdered glass; 4 wt% water added; garnet seeds (under 0.5%) in some runs near boundaries or below melting. Run lengths are choices, not rates. The 600 and 650 °C runs were at 2 GPa or more. Coarse rock with only a trace of free water is not tested.

### 52.2 How much denser (O15)
**Wet rock, from their mineral analyses.** The mineral mix that best matches the bulk rock at 700 °C (assumed mineral densities; the match is poorest at 1.4 GPa):
| Pressure | Density | Gain | Garnet | Plagioclase | Hornblende |
|---|---|---|---|---|---|
| 0.8 GPa | 3.05 g/cm³ | start | 0 | 26% | 70% |
| 1.0 GPa | 3.09 | 1.2% | 3% | 19% | 72% |
| 1.2 GPa | 3.12 | 2.1% | 4% | 16% | 73% |
| 1.4 GPa | 3.23 | 5.8% | 14% | 0 | 73% |

*(Corrected 2026-12-23: these gains are for 700 °C. Cooler wet rock should gain more at the same depth; see Section 69.)*

**This goes against the model.** Where water is plentiful, hornblende survives and little is gained. The gain the model needs comes from plagioclase and pyroxene turning to garnet, in rock with little hornblende. The upside: no melt and no freed water, so the old hot-water problem (O21) does not come back.

**Natural rock, Kohistan.** Two figures, neither for one rock before and after:
- Garnet adds about 150 kg/m³ to the Jijal granulite over the Sarangar gabbro, about 5% (Almqvist et al. 2013, search summary only). At face value that is at or below the 6% where the model fails.
- Lower crust 2.90-2.96 and garnet gabbro 3.50 g/cm³, about 18% (Jagoutz & Kelemen 2015, Figure 16, after Jagoutz & Schmidt 2013). These rocks differ in composition.

### 52.3 The push and the start (O4)
**Method.** `scripts/edge_push.py`; `ckdt/stress.py` now adds the land surface to Section 41 by cancelling the load the full-space answer leaves on it.
| Collapsed strip | Mean over its neighbour | Over the first 20 km |
|---|---|---|
| 20 km | 229 MPa | 230 MPa |
| 72 km | 100 MPa (105 without the surface) | 296 MPa |
| 500 km | 97 MPa (first 72 km) | 295 MPa |

So Section 41's largest stated error was small. A 20 km block then feels at least 230 MPa. Share of land collapsed in the end / after five steps, for 75 / 85 / 95% ready:
| Starts | Spread 200 MPa | 300 MPa | 500 MPa | 750 MPa |
|---|---|---|---|---|
| One | 74, 85, 95% / 0% | 22, 84, 95% / 0% | 0, 1, 58% / 0% | 0% / 0% |
| 1 block in 100 | 74, 85, 95% / 27, 35, 42% | 70, 84, 95% / 19, 26, 33% | 14, 44, 92% / 7, 10, 14% | 4, 5, 8% / 3, 4, 5% |
| 1 block in 16 | 74, 85, 95% / 70, 81, 92% | 72, 84, 95% / 60, 75, 88% | 47, 72, 93% / 36, 48, 62% | 20, 26, 36% / 19, 23, 29% |

**Reading.** Five steps of about 30 days fill the 150 days. One start needs about 340 steps, so the "single start" of Section 49.5 fails on time once a real reaction time is used. This is a correction. If a small part of the drop is enough to crack the next block, steps are shorter and fewer starts are needed; that is not calculated.

**Limits.** Elastic rock, a sharp edge and the full 0.5 km drop. A gentler edge pushes less. Section 40's toy limits apply.

**Closeness to failure.** Aftershocks of the 2001 Bhuj earthquake (M 7.7, stable India) clustered at about 25-38 km (search summaries). Jamtveit et al. (2018) argue that ordinary upper-crust earthquakes send stress pulses that set off lower-crust aftershocks, and that dry lower crust needs more than 2 GPa of stress difference to break in the lasting, unweakened case.

### 52.4 The margins (O16)
A floating crust stands lower by 1/(root ratio), about 120-150 m, for each kilometre it is thinner (Section 49.6). Pangea's mean height is 200 m, so crust about 1.5 km thinner than average land is at or below sea level. Thin margins were already sea; thick ones are ordinary land. Only cold cratons are left in O16.

**Tried and not used.** Do cold cratons stand low for their thickness? In CRUST1.0, cratons with crust 44-56 km thick stand 0.2-0.8 km lower than other land of the same thickness, but at 28-44 km they stand about the same or higher. Siberia averages 0.44 km on 43 km of crust. It does not settle O16.

### 52.5 Verdict
**O20: Unresolved, half answered.** Growth within the window is Supported for wet powder at 700 °C. **O15: Unresolved;** the wet-rock gain is too small and the natural figures disagree. **O4: Unresolved;** the spread allowed is wider, but many starts are needed. **O16:** margins closed, cold cratons open. **O17:** closed into O15.

---

## 53. A matched pair, partial drop, and cracks in cooler rock (O15, O4, O20) (2026-12-22, FIRST PASS)

**Question.** Section 37 named two things that could be done without new papers or experiments: a density for the same rock before and after (O15), and the share of the drop that cracks the next block (O4). Results are used in Sections 4, 7, 9, 37 and 49.

### 53.1 One rock, before and after (O15)
**Source read in full.** Kono, Ishikawa, Harigane, Michibayashi & Arima (2009), *Tectonophysics* (authors' copy, Shizuoka University repository). Samples PH332Y and PH332X were taken "around the boundary" between two-pyroxene granulite and garnet granulite at Jijal. The authors call their major-element chemistry similar.

| | Before (PH332Y) | After (PH332X) |
|---|---|---|
| Density (their Figure 10, my reading; the text gives the difference as 0.18) | 3.01 g/cm³ | 3.19 g/cm³ |
| Garnet / plagioclase, volume % | 0 / 53.6 | 36.8 / 36.0 |
| Orthopyroxene / clinopyroxene | 19.2 / 20.0 | 0 / 21.8 |
| Hornblende | 2.6% (about 0.06 wt% water) | 0.2% |
| SiO₂ / Al₂O₃ / CaO / Na₂O, wt% | 48.2 / 17.1 / 10.6 / 2.4 | 49.2 / 17.8 / 11.0 / 1.5 |

**Gain: 6.0%.** Their other garnet granulites are 4.8-6.8% denser than PH332Y, but are not matched to it. This agrees with the roughly 5% quoted from Almqvist et al. (2013), which could not be opened. The 18% of Section 52.2 compares rocks of different make-up and should not be used.

**What 6.0% means** (`scripts/same_rock_density.py`; method of 49.6, 3.35×10⁷ km³ of water, crust 2.8-2.9 g/cm³):
| Highest hills | Layer under the highest ground at 6% | at 8% | at 10% |
|---|---|---|---|
| 610 m | 11.8-12.2 km | 8.4-8.9 | 6.4-6.9 |
| 500 m | 9.3-9.7 | 6.6-7.0 | 5.0-5.4 |
| 400 m | 7.1-7.4 | 5.0-5.4 | 3.8-4.1 |

The median lower crust is 11.2 km. It is enough at a gain of 6.4% or more, or at 6.0% if the hills stood below about 570 m. All of it would have to be the right rock. Pre-Flood heights cannot be checked, so lower hills are not used as a fix (Section 51.3).

**What would give more.** This pair used up about 20 of its 54 parts of plagioclase. In simple proportion, 10% needs about 33. Plagioclase runs out sooner in cooler or deeper rock (Section 52.1, wet rock). But cooler rock is where the reaction stalls (53.3), so the two needs pull against each other.

**Limits.** One pair. Sodium fell by about 40%, so the match is not exact. The mineral counts with textbook densities give 9%, not 6%; the measured figure is used, but the gap is not explained (small cracks, or uneven mineral counts). Measured at room conditions.

### 53.2 How much of the drop cracks the next block (O4)
**Method.** `scripts/partial_drop.py`. The Section 40 toy with a clock: each cracked block sinks over a set number of days, and its push grows as it sinks. Push 230 MPa for a finished 20 km block (Section 52.3).

| Spread | One side sinking | Two sides sinking |
|---|---|---|
| 100 MPa | 22% of the drop (109 m) | 11% (54 m) |
| 200 MPa | 43% (217 m) | 22% (109 m) |
| 300 MPa | 65% (326 m) | 33% (163 m) |
| 500 MPa | never | 54% (272 m) |

(For a block of middling strength.) Share of land finished by Day 150, spread 300 MPa, for 75 / 85 / 95% ready:
| Starts apart | Must wait for full drop | 30 days, steady | 30 days, slow start | 60 days | 10 days |
|---|---|---|---|---|---|
| 80 km | 53, 67, 79% | 70, 84, 95% | 61, 76, 90% | 46, 59, 73% | 72, 84, 95% |
| 120 km | 33, 42, 53% | 59, 78, 94% | 41, 54, 70% | 26, 34, 45% | 70, 84, 95% |
| 160 km | 21, 27, 35% | 46, 67, 86% | 28, 37, 50% | 16, 22, 29% | 69, 84, 95% |
| 200 km | 15, 19, 24% | 35, 54, 75% | 19, 27, 36% | 11, 14, 19% | 68, 84, 95% |
| 400 km | 4, 5, 7% | 11, 21, 32% | 5, 8, 11% | 3, 4, 5% | 49, 79, 94% |

At a 200 MPa spread and 30 days, starts 200 km apart give 61, 78, 92%. At 500 MPa, 80 km gives only 41, 59, 80%.

**Reading.** Section 37 hoped a small share would mean far fewer starts. The share is not small, and the saving is about two to four times: 8,000-15,000 starts instead of 33,000. How fast each block reacts matters more. **Correction to 52.3:** its five steps did not count the 30 days the first blocks need. On the clock, 80 km gives 53-79%, not 60-88%, if neighbours must wait.

**Limits.** The Section 40 toy: equal blocks, four neighbours, evenly spread strengths, elastic push. All starts happen on the same day. The slow start is a cube law, chosen to be unhelpful.

### 53.3 Cracks in cooler rock (O20) (rewritten the same day, with measured widths)
**Sources.** Daczko, Clarke & Klepeis (2001), *J. Metamorphic Geology* 19:549-562, Clarke, Klepeis & Daczko (2000), 18:359-374, and Clarke et al. (2005), same journal (relevant parts read). Bradshaw (1989), *J. Geology*, doi 10.1086/629353 (abstract only; the rest is behind a paywall). Yoshino, thesis on the Kohistan lower crust, University of Tokyo (parts read).

**Fiordland, New Zealand.** Two-pyroxene hornblende granulite is cut by a grid of cracks filled with thin feldspar-rich veins. Garnet granulite replaced it only beside them.
| Measured | Value |
|---|---|
| Veins measured | more than 200, over about 0.75 km² |
| Average vein | 4 mm |
| Average vein plus both changed zones | 40 mm, so about **18 mm on each side** |
| Most zones / widest | 10-50 mm / 100 mm |
| Gap between zones | often under 100 mm; some overlap |
| Garnet in the rock between | none |
| Share of the outcrop changed (Clarke et al. 2000) | **under 20%** |
| Conditions | about 750 °C and up to 1.4 GPa (Daczko et al.); 650-700 °C and about 1.2 GPa (Bradshaw) |

In another Fiordland body, the Malaspina Pluton, zones run from centimetres to metres wide (Stowell et al. 2022).

**What crack spacing does the model need?** (`scripts/crack_spacing.py`)
- **To match nature:** about 36 mm, so that the zones meet.
- **To finish in 150 days:** about 7 mm, at the speed Section 44 assumed (10⁻¹² m²/s, a reach of 3.6 mm). At that speed 18 mm takes about 10 years. Reaching it in 150 days needs a speed about 25 times higher.
- **Energy:** not the obstacle. Cracks 7-36 mm apart take 0.001-0.3% of what the collapse releases, for 10-1,000 J per m² of crack (assumed).

**Why the rest did not change.** Clarke et al. (2000) take the rock between the cracks to have been at the same, or nearly the same, pressure and temperature. They say it stayed out of balance most probably because it was hardly strained.

**A second way in: shear (CANDIDATE).** In the same place, narrow sheared bands changed right through. The first set (their D3) formed garnet-bearing rock at conditions like those of the crack zones. The surrounding Milford Gneiss was sheared so thoroughly that its older make-up is mostly gone. So strain can do what heat alone did not. Three cautions:
- The later sheared rock (D4) took up water and kept more hornblende and less garnet, so it would gain less density.
- The collapse itself strains the layer by only about 6%. Something else would have to shear it.
- DTAT slides the crust on this same layer, but after Day 150, and shear would have to run through 9-12 km of rock, not along one slip surface.

**In the model's favour.** Fiordland shows that deep crust can crack at close to this spacing over an area of outcrop. Daczko et al. infer that melt opened those cracks. Yoshino argues that water can leave through a crack without any fluid coming in, and that shrinkage opens space that helps the reaction on.

**Against it.** This is the model's own kind of rock, at its pressure or deeper and at 650-750 °C, and between the cracks it did not change. So the 575 °C limit of Section 52.1, from wet powder, does not carry over to solid rock. The Daczko temperature also weakens the fallback: 750 °C was not enough either. Only Jijal, at about 800 °C, changed right through, and 800 °C is found under 12% of the western and central United States, against 68-87% needed. Even in Fiordland the cracks were not close enough to change all the rock.

**Density, a second place (O15).** Mineral counts for the rock beside and inside the zones give gains of 8.1% and 9.2% (point counts, 200 points each) and 6.7% (image analysis, zone only partly changed). The same method gave 9.0% at Jijal where the measured figure was 6.0%. Scaled the same way, Fiordland gives about 5-6%. So 6% looks typical, not unlucky.

**Limits.** The crack spacing assumes parallel cracks. How long the rock stayed hot is not used (P1); if it was short, as this model's own timeline would require, the rock between the cracks had less chance to change. The Fiordland zones lost water to melt in the veins, and the model has no such melt on the cooler route. No measured densities were found for Fiordland.

### 53.4 Verdict
**O15: Unresolved,** measured for the first time, and just short of the need. **O4: Unresolved,** eased by two to four times. **O20: Unresolved,** and harder: the cooler route is **Unsupported** unless rock kilometres thick is cracked every 7-36 mm, or sheared throughout. Overall the model is weaker than before this section.

---

## 54. Can quakes or shear carry the change through cooler rock? (O20) (2026-12-22, FIRST PASS)

**Question.** Section 53.3 left two ways to change solid rock at 650-750 °C: crack it every 7-36 mm, or shear all of it. Can either happen through a layer about 9 km thick in 150 days? Script: `scripts/shear_route.py`.

### 54.1 Quakes: the shattered zone is far too thin
**Source.** Jamtveit et al. (2019), *JGR Solid Earth*, doi 10.1029/2018JB016461 (accepted copy, OSTI; relevant parts read), a review of ancient lower-crust earthquake faults in Norway.
- **The damaged zone gets narrower with depth.** Near the surface it can pass 100 m. At 1.0-1.5 GPa, the pressure this model needs, it is **about 5 cm**, and the finely shattered part is about a millimetre.
- **Shattering alone was not enough.** At Moskenesøya, without fluid, earthquakes "did not trigger a significant metamorphic transformation of the metastable wall rocks".
- Single faults at Nusfjord slipped 1-26 cm.

**Reading.** If each fault changes its 5 cm plus 18 mm on each side, a 9 km layer needs about **100,000 faults, 9 cm apart, under every point**. With 1-26 cm of slip on each, that is 1-27 km of slip in total. Nothing seen in nature comes close. Section 37's test for this step was "fails if it is metres". It is centimetres.

### 54.2 Shear: too stiff, and nothing to drive it
**Force needed** for a shear of 1 (the top moves 9 km past the bottom) in 150 days, for rock as strong as plagioclase (Rybacki & Dresen 2000):
| Grain size | 650 °C | 700 °C | 750 °C | 800 °C |
|---|---|---|---|---|
| Wet, 0.1 mm or coarser | 1,450 MPa | 650 | 320 | 170 |
| Wet, 0.01 mm | 1,130 | 450 | 190 | 84 |
| Wet, 0.001 mm | 2 | 0.7 | 0.2 | 0.1 |
| Dry, any size shown | far above 1,000 | far above 1,000 | far above 1,000 | above 1,000 |

**Force available:**
| Limit or source | Value |
|---|---|
| The most the collapse's own energy could pay for | 54 MPa at a shear of 1; 11 MPa at 5; 5 MPa at 10 |
| Weight of 610 m hills, on the base of the crust | 6 MPa over 100 km; 0.6 MPa over 1,000 km |
| Shear from one block dropping 0.5 km beside another, spread over 20 km | 0.025, not 1 |

**Reading.** Ordinary lower crust (grains near a millimetre) is several to tens of times too strong. Only wet rock already ground to a thousandth of a millimetre is weak enough. Faults do make such rock, but in thin bands, and the movement then stays in those bands instead of spreading through the layer.

**DTAT's sliding.** Its 81-268 km would give a shear of 9-30 if spread through the layer. That is plenty, but DTAT needs the slip to stay on a very weak surface, and it comes after Day 150.

**How much shear is enough?** No figure was found. A shear of 1 is a trial value. Real sheared bands are often sheared much more, which makes the case harder.

### 54.3 What is left
- **Jijal.** Water-poor rock did change right through there, at about 800 °C. Why it did, when Fiordland at about 750 °C did not, is the question to answer.
- **Cracks from shrinking (CANDIDATE).** Rock that shrinks 6% can crack the rock beside it, and geologists credit fractures at Holsnøy, Norway, to this (Zertani et al. 2019, citing Austrheim 1987). The change could then carry itself forward. **Against it:** Fiordland's zones shrank too, and still stopped after about 18 mm.
- **Water from outside.** At Holsnøy, large areas changed without shear, where fluid came in (Zertani et al. 2019). That brings back O17, the water supply this model was built to avoid.

### 54.4 Verdict
**Quakes shattering the layer: Contradicted** by the observed width at this pressure. **Shearing the whole layer before Day 150: Unsupported.** O20 stays Unresolved near 800 °C, but **below about 800 °C the model has no known way to work.** The one mapped region has 12% of its crust that hot, against 68-87% needed.

**Limits.** The 5 cm is from a few ancient faults. Zones could overlap where a fault slips many times, and that is not counted. The flow law is for pure plagioclase at low pressure. Melt would weaken the rock, and the cooler route has none. Whether 800 °C is a true limit rests on one place, Jijal, whose temperature is uncertain by 50 °C.

---

## 55. Why did Jijal change right through when Fiordland did not? (O20) (2026-12-22, FIRST PASS)

**Question.** Section 54 left one natural case of solid, water-poor rock changing right through: Jijal, Pakistan. What was different there? Section 37 said the model fails if the answer is heat. Script: `scripts/jijal_heat.py`.

### 55.1 What the Jijal team reports
Three conference abstracts, read in full: Sánchez-Navas et al. (2005), Padrón-Navarta et al. (2008), Garrido et al. (2016), all at the European Geosciences Union.

| Possible difference | Evidence | Answer |
|---|---|---|
| **Melt** | Garnet started on the hornblende, then "grew directly from the melt phase". Water freed from hornblende melted the plagioclase, and "the H2O content of the melt hence controlled the overall rate" | **Most likely the reason** |
| **Heat** | 800 ± 50 °C. The 2016 abstract names "burial and partial melting" as the key factors | **Yes, because melting needs it** |
| Outside water | The path is described as fluid-absent until hornblende breaks down | Not needed |
| Shear | The 2008 abstract explains the garnet's growth "in the absence of deformation" | Not needed |
| Cracks from shrinking | Not mentioned in any of the three | No support found |

**It slowed down too.** As hornblende was used up, melting became sluggish and garnet growth slowed (2005). No duration is given.

**Other temperature estimates.** Rutile grains give up to about 860 °C, and mineral pairs 818 ± 80 °C at 1.2 ± 0.2 GPa (*J. Mineral. Petrol. Sci.* 115(2), abstract read). George et al. (2022, *J. Metamorphic Geology*, doi 10.1111/jmg.12622) are reported to give 850-1,050 °C, with slow, incomplete reaction in water-free rock even then. **That paper is known only from a search summary**; its page could not be opened. If it is right, the shortfall below is worse.

### 55.2 How far short is ordinary crust?
| Temperature needed | Share of the western and central US that hot | Needed |
|---|---|---|
| 700 °C | 36% | 68-87% |
| 750 °C | 22% | 68-87% |
| 800 °C | 12% | 68-87% |
| 850 °C | 6% | 68-87% |

The middle value for the region is 649 °C, about **150 °C short** of 800 °C. The map's uncertainty is about 70 °C. Even if the whole map read 70 °C too low, the share would be under 36%.

### 55.3 Could something supply the heat?
- **The collapse itself:** about 18 °C, if none of it escapes. Far too little.
- **Magma from below:** warming a typical 8.8 km layer to 800 °C takes about 1.8 km of basalt magma. Heat spreads only about 7 m through rock in 150 days, so the magma would have to lie in sheets about 14 m apart or closer, all through the layer, under most of the land. Nothing known does that, and hot magma would also lift the land. **Unsupported.** (Magma values are round assumed figures.)

### 55.4 Verdict
**The best answer is heat: Jijal was hot enough to melt a little, and Fiordland mostly was not.** So Section 37's fail condition is met. **Moho collapse as the cause of most land sinking: Unsupported.** For land with a crust base near 800 °C or hotter it stays Unresolved. What the model does next is the owner's decision (Section 37, step 1).

**Limits.** This is an inference from two places, not a controlled test. Their temperature ranges touch at 750 °C, and Fiordland's cracks may themselves have been opened by melt (Section 53.3). Laboratory melting starts below 750 °C (Section 49.1), so the true limit could be nearer 750 °C; at 22% that still fails. Only one region is mapped, and its west is unusually hot. The experiment in Section 37 step 4 could still overturn this, if crushed rock with little water changes at 600-700 °C, but something would then have to crush the rock.

---

## 56. If only the hot land sank, how much stays dry, and what could cover it? (O22) (2026-12-22, FIRST PASS)

**Decision.** After Section 55 the owner narrowed the claim: Moho collapse sank only land with a hot crust base. This section works out what that leaves. Script: `scripts/hot_only.py`.

**Method.** The land heights of Section 35 (0-610 m, average about 200 m, three shapes; invented) and 3.35×10⁷ km³ of net water. The hot share drops 500 m. Water is conserved, and some land may stay dry; the older formula assumed all of it was covered. Two cases: hot land lies at any height, or (**best case**) the hot land is exactly the highest land.

### 56.1 Result
| Hot enough at | Share that sinks | Sea level | Land left dry, any height | Land left dry, best case |
|---|---|---|---|---|
| nothing sinks | 0% | +101 to +106 m | 70-79% | 70-79% |
| 800 °C | 12% | +75 to +92 m | 68-77% | **60-71%** |
| 750 °C | 22% | +55 to +80 m | 65-73% | 54-66% |
| 700 °C | 36% | +29 to +59 m | 59-63% | 46-58% |

- **Sinking the hot land hardly helps the rest.** The new low ground fills with water, so the sea everywhere else ends **lower**.
- **The dry land is not just hilltops.** Up to 340-610 m of height is left standing.

### 56.2 What could cover the rest?
| Idea | What it needs (800 °C case) | Verdict |
|---|---|---|
| More net water | 1.5-2.8×10⁸ km³ in all, or 11-21% of today's ocean. The model has 5-8 times less | **Unsupported:** no source known (Section 35) |
| A higher sea floor | The whole floor 380-840 m higher | **Unresolved.** The known way is hot new floor, which H1 limits to about 0.1% of the ocean floor. A cool way has not been looked for |
| Lower hills before the Flood | No ground above about 56-81 m | Not adopted: it cannot be checked (P4) |
| Stiff crust sharing the drop | Hot patches drag cool land down with them | **Not enough:** averaged over all land, the drop is only 60 m (180 m at 700 °C) |
| Shift of the spin axis | The sea moves up to about 190 m per degree, so roughly 2.6 degrees for 500 m | **Unsupported:** no cause known, and it lowers the sea in some regions while raising it in others |

### 56.3 Verdict
**Hot land sinking alone does not flood the Earth: Contradicted** by the water balance, for any height pattern tried. The narrowed claim itself stays Unresolved. O22 is the main gap. The best lead is **a cool way to raise the sea floor**, because it lifts the sea over all land at once.

**Limits.** The hot share comes from one region today. The heights are invented. The drop is the same everywhere. The axis figure is for water on a rigid Earth. No literature search was made for this section.

---

## 57-58. Moved
Spreading land failed its first test (Section 59). Both sections are now in `CKDT Dead Ends.md`, DE-20.

---

## 59. Can the push of the land also shorten the ocean floor? (O22) (2026-12-23)

**Question.** Section 57 needs the land to stretch about 2% and the ocean floor to give way by about the same volume. The push is 0.7-1.6×10¹² N/m. Is that enough for both? Script: `scripts/dead_ends/ocean_side.py`.

| Cost | N/m | Against the push |
|---|---|---|
| **Published:** starting to push one plate under another at a quiet continental edge (Candioti et al. 2022; they quote Kiss et al. 2020 for the high end) | 14-37×10¹², ocean side only | **9-56 times too much** |
| Ordinary rock friction (0.6), both sides | 67×10¹² | 42-101 times |
| **Best case:** every fault as slippery as the Tohoku fault in the 2011 earthquake (0.08; Fulton et al. 2013), both sides | 7.0×10¹² | **4-11 times** |
| The same, with ocean plate only 20 km thick | 3.6×10¹² | 2.3 times, at the largest push |

Friction would have to be below about 0.008-0.018 on every fault, through the whole crust and ocean plate.

**Ways round that were tried**
| Idea | Result |
|---|---|
| Use ocean trenches that already exist, so nothing has to break | The edge must move about 6 mm a second. Even the strongest pull of a sinking plate (35×10¹² N/m) can do that only in mantle below about 6×10¹⁵ Pa s. Mantle that runny would refill the thinned land at once, which cancels the drop |
| Stretch into the hot land that has already sunk, not into the ocean | The rock stays on the land, so the average height does not change and the sea gains nothing |
| Stretch less, and let other causes do part of the work | Does not help. The force is a threshold: below it nothing moves |

**The costs are low estimates.** Speed is ignored, though the edge would move about 10 million times faster than in the published models, and flowing rock resists more at speed. Drag under the land is left out too.

**Verdict: Contradicted** at published strengths, and **Unsupported** even with the weakest fault yet measured. Section 57's fault-spacing problem no longer needs testing. Spreading is DE-20.

**Limits.** Well-placed faults; ocean plate brittle to 40 km (assumed); Candioti et al. read in part (abstract, introduction and method), the 35×10¹² from a summary of its later sections; Fulton et al. as abstract and summaries.

**Sources.** Candioti, Duretz & Schmalholz 2022, *Front. Earth Sci.* 10:785418. Fulton et al. 2013, *Science* 342:1214.

---

## 60. What narrowing the claim fixes (O15, O4) (2026-12-23)

**Question.** Several needs were worked out for a collapse under **all** the land. Since Section 56 the claim is only for hot land. Do they still apply?

### 60.1 The density gap closes for hot land
When all land sinks, the sea falls with it. When only the hot 12% sinks, the sea stays 75-92 m **above** its old level, so the land has less far to go. Script: `scripts/hot_layer.py` (hills to 610 m, hot land at any height).

| Net water | Drop needed | Gain needed (11.2 km of lower crust) | Layer needed at the measured 6.0% |
|---|---|---|---|
| 3.7×10⁷ km³ | 531-534 m | 5.0% | 9.4-9.5 km |
| **3.35×10⁷** | **541-544 m** | **5.1%** | **9.6 km** |
| 2.6×10⁷ | 565-567 m | 5.3% | 10.0 km |
| 1.6×10⁷ | 598 m | 5.6% | 10.6 km |

With all land sinking, the need was 6.4%. **The measured 6.0% is now enough.** It would still be enough at 750 °C (22% of land, 5.4%).

### 60.2 Is the crust thick enough under hot land? A test that could have undone this
Script: `scripts/hot_crust_thickness.py` (CRUST1.0 under the map of Section 51.1).
- Under land at 800 °C or more, the lower crust today is a median **10.0 km**. If it collapsed by about 0.5 km it was about 10.5 km before.
- On 10.0-10.5 km the gain needed is about 5.5-5.7%. **It passes at the median, narrowly.** At the lowest water figure (1.6×10⁷) it needs 6.0-6.4%, and does not clearly pass.
- About 53% of that land has at least 9.6 km today. The thinner half passes only where its hills were lower than 610 m.
- Nearly all of the lower crust there has to be the right rock. That is **not shown**, and is what is left of O15.

### 60.3 Far fewer starts
The spacing of 120-160 km (Section 53.2) is unchanged, but the area is 12% of what it was: **about 1,000-1,750 starts, not 8,000-15,000.**

**A real example of quakes starting far apart within days.** After the magnitude 8.6 Indian Ocean earthquake of 11 April 2012, the worldwide rate of quakes of magnitude 5.5 or more rose about **five times for six days** (Pollitz et al. 2012, abstract and news summaries). So one great quake can set off others around the world. It is the right kind of cause, but not the right number: normal rates are roughly one or two such quakes a day (from memory), so this gives tens, not a thousand. It was also very unusual, and those quakes were not shown to be in hot lower crust.

### 60.4 Verdict
**O15, density: Supported at the median for hot land, narrowly.** O15, extent of the rock: Unresolved. **O4: Unresolved, about eight times smaller.** None of this covers any more land: 60-77% still stays dry.

**Source.** Pollitz, Stein, Sevilgen & Bürgmann 2012, *Nature* 490:250.

---

## 61. The cooler land: other simple routes, the water supply and the old hills (O22, O9, P5) (2026-12-23)

### 61.1 Routes tried
Script: `scripts/cooler_land_routes.py`. The need is 1.5-2.8×10⁸ km³ of net water, or the same effect.

| Idea | Why it looked good | Result |
|---|---|---|
| **Water from deep in the mantle** | There may be plenty | Arriving at 800-1,000 °C it brings 4-8 times the heat budget B. **Contradicted** by H5 |
| **Shallow water from under the land; pores stay open** | Cool | 11-23% of the top 5 km would have to be water. Crystalline rock holds about 1% |
| **The same, but the pores close as it leaves** | The best idea on paper: cool, and the land sinks by exactly what the sea gains | The land must lose 469 m, or 9.4% of its top 5 km. With 1-2% pores it gives 11-21% of that. It needs a thick, porous, wet layer under most land. Many places have Flood layers sitting directly on granite, so no such layer is seen there. **Unsupported** |
| **Warmer ocean swells** | Free, and P8 wants a warm ocean | 18 m at 40 °C, using the whole heat budget. A small helper |
| **Weight of Flood sediment presses the land down** | The old surface does sink, by about 73% of the sediment's thickness | The new surface on top ends 27% **higher**. Wrong direction |
| **The land was simply low** | No mechanism needed | Needs no hill above 51-76 m. Buried hills are far taller (61.3). **Contradicted** as a full answer |

**None covers the cooler land. O22 stays open.**

### 61.2 A hidden flaw in the water supply, found and repaired (O9)
**The flaw.** 21 of the 22.6 million km³ in the Gleeson figure sits in sediments. In this model the Flood laid most of those down, so that water cannot be counted as there beforehand (P10).

**The repair.** Leave the sediments out and go deeper. Ferguson et al. (2021) find groundwater down to at least 10 km and use 1% pore space for crystalline rock at all depths (0.5-2%; the Kola hole measured 0.6% below 11 km). Under Pangea that is **1.1-4.2×10⁷ km³, middle 2.1×10⁷**, against the 2.3×10⁷ used before. With the oceanic serpentinite, the net supply is 2.6-3.7×10⁷ km³ at 1% pores, against 2.8-3.9. **The total hardly changes, and it no longer rests on Flood sediments.** Its heat is about 0.07 B.

**Limits.** This is an upper figure: it assumes all of that water gets out. The authors describe the deep water as largely cut off from the rest of the water cycle, and nothing here shows what would drive it out. The pore space is today's. If half stays behind, the low rows of 60.1 apply.

### 61.3 The old hills can be measured (P5)
The heights used so far (0-610 m) were assumed. But the surface under the lowest Flood layers is still there, buried, and its hills can be measured.

| Place | Height of buried hills above the ground around them |
|---|---|
| Ozarks, Missouri | up to 450 m |
| Illinois Basin | about 305 m or 549 m (two reports by the same authors) |
| Pike County | about 240 m between two wells 13 km apart |
| Baltic Shield, exposed parts | under 20 m over wide areas; hillier farther south |

- **For the model:** the tallest found, 549 m, is **under the 610 m limit of P5**. The limit now has measured support. Much of the old surface was also very flat.
- **Against an easy way out:** hills this tall rule out "all the land was low" (61.1).
- **Limits.** These are heights above nearby ground, not above the old sea, so true heights were greater by an unknown amount. The surface may have been cut down early in the Flood. A few places, from summaries.

**Also measured (CRUST1.0):** under 52% of today's dry land, the rock floor beneath the sediments is now below sea level, and under 39% it is more than 500 m below. The sediment's own weight can explain that, so it is not evidence for this model.

### 61.4 Verdict
**O22: Unresolved, no candidate.** O9: the 3×10⁷ km³ supply stands on better ground, as an upper figure. P5: Supported in part.

**Sources.** Ferguson et al. 2021, *Geophys. Res. Lett.* 48:e2021GL093549 (introduction, methods and first results read). Iowa Geological Survey MP-40, citing Chenoweth 1968; Illinois State Geological Survey, "Precambrian Hills"; Leetaru & McBride 2009, *Environmental Geosciences*, and their GSA abstract; "Sub-Cambrian peneplain", Wikipedia (search summaries for all four). Heat of water, swelling of sea water and sediment density are textbook values from memory.

---

## 62. How hot was Pangea's crust base? Lower-crust rock instead of the heat map (O20, O22) (2026-12-23, FIRST PASS)

**The owner's objection.** Everything was probably different before the Flood. If craton slabs slid onto new keels, today's heat map says little about the crust that collapsed.

**What is right about it.** The map behind the 12% (Schutt et al. 2018) uses waves that run just **below** the Moho. That is the top of the mantle, not the crust. If the crust slid afterwards, the map shows the new keel. It is also one region, today (P10). **So 12% is a stand-in, not a measurement of Pangea.** The true share could be larger or smaller.

**What still holds.** The need for about 800 °C comes from how rock behaves (Sections 53-55), not from the map. And a slab carries its own heat: conduction reaches only about 370 m in 4,370 years. **So look at the lower crust itself.**

### 62.1 What rock from the lower crust records
These pieces were carried up by volcanoes, so they travelled with the crust.
| Place | Hottest stage recorded | Temperature when brought up | Reads as |
|---|---|---|---|
| Slave craton, Canada (Diavik) | not found | **500 °C at most**, probably less | Cool |
| Siberian craton | 800-900 °C | below 400 °C at the Moho (rests on uranium-lead dating, which P1 does not accept) | Was hot, then cool |
| Tanzanian craton | not found | 500-600 °C (dating also used) | Cool |
| Kaapvaal craton, South Africa | above 1,000 °C | not found | Was hot; later state unknown |
| Karelian craton, Finland | about 800 °C | not found | Was hot; later state unknown |
| Rio Grande Rift, New Mexico | 860-1,000 °C | lowest 10 km described as granulite conditions **today**, lowest 2 km above 900 °C (dating also used; others argue it has cooled) | Hot |
| Middle Atlas, Morocco | about 1,050 °C | about 800 °C | Hot |
| Central Mexico | 950-1,050 °C | not below 850-900 °C | Hot |
| Mojave Desert, California | 750-800 °C, 1.0-1.2 GPa, rich in garnet | not clear | Was hot |

### 62.2 What this says
1. **For the idea: hot lower crust was once widespread, even under cold cratons.** Siberia, Kaapvaal and Finland all record about 800 °C or more.
2. **Against it: at least some of it was already cool.** Pairs of minerals keep adjusting until the rock drops below a set temperature. In the Slave rocks they had adjusted down to 500 °C.
3. **It cannot have cooled since the Flood by conduction** (`scripts/cooling_time.py`). The middle of a 10 km layer starting at 850 °C would still be 850 °C today. Reaching 500 °C takes about 560,000 years, even with its top and bottom held at 400 °C from the start. Only a layer under about 0.9 km thick could do it. So whether those rocks came up during the Flood or after it, a thick layer there was not hot when the Flood began. **Sliding onto a new keel does not change this** (nor does any other known way of cooling: DE-26).
4. **Most ordinary land is not sampled.** Volcanoes that carry such rock mostly rise through hot crust, or through cratons. The land in between, which matters most, is missing.

### 62.3 A warning for O15
In the Mojave set only **about 25%** of the pieces are mafic. The model needs nearly all of the lower crust under hot land to be the right rock (Section 60.2). Hacker et al. (2015) also conclude that much of the lower crust could be silica-rich, and that such pieces may not represent it. One place, but it points the wrong way.

### 62.4 Verdict
**"Pangea's crust base was hot everywhere": Contradicted** for the Slave craton, and by dated evidence for Siberia. **The hot share of Pangea: Unknown.** The 12% is kept only as a placeholder. O22 stays open.

**What would settle more:** signs of slight melting in the lower crust under ordinary land, from electrical and seismic surveys. Crust at 800 °C with a little water should show them. Such signs are reported under Tibet and the central Andes; ordinary land has not been searched yet.

**Limits.** Abstracts and search summaries, except Hacker et al. (relevant parts read). Several papers' pages blocked reading. The cooling sum is conduction only; water moving through rock could cool it faster, but no evidence for that at this depth was looked for.

**Sources.** Slave: University of Alberta thesis and 2019 AGU abstract T13E-0235 (Diavik A-154). Siberia: Apen et al. 2022, *G-cubed*, doi 10.1029/2022GC010497. Siberia and Tanzania at the Moho: 12th International Kimberlite Conference abstract 177 (2024). Kaapvaal: *Contrib. Mineral. Petrol.* 2024, doi 10.1007/s00410-024-02121-4. Finland: University of Helsinki thesis on Lahtojoki. Rio Grande: Cipar et al. 2020, *Nature Geoscience*, doi 10.1038/s41561-020-0640-z. Morocco: *Solid Earth* 16:1 (2025). Mojave: Hanchar et al. 1994, *J. Petrology* 35:1377. Central Mexico: from a search summary; paper not identified.

---

## 63. Is the lower crust under ordinary land hot or slightly melted? (O22, O15) (2026-12-23, FIRST PASS)

**Question.** Section 62 found almost no rock samples from ordinary land. Electricity can look there instead. Hot rock conducts better than cool rock, and melt conducts much better.

**Method: a one-sided test.** Script: `scripts/crust_conductivity.py`.
- A laboratory formula gives the conductivity of dry, iron-rich granulite from its heat and iron content (Jennings et al. 2023).
- Two published models give the conductivity under the lower 48 states (Kelbert et al. 2026; Murphy et al. 2023). They read **the lower crust itself**, not the mantle below it.
- Melt, salty water and graphite can only **raise** conductivity. So a place that conducts too poorly cannot be **both** 800 °C **and** the rock the model needs. A place that conducts well proves nothing by itself.

### 63.1 Result
| Area | Conducts well enough for 800 °C (average iron, 8.6%) | With the iron of the Jijal rock (10.7%) | As conductive as 2% melt |
|---|---|---|---|
| **Lower 48 states** | **56-64%** | 28-30% | 40-46% |
| West of 105° W | 74-81% | 46-47% | 61-65% |
| East of it, outside cratons (ordinary land) | 48-55% | 18-22% | 30-36% |
| Cratons | 55-62% | 32-33% | 44-46% |
| Rio Grande Rift (known to be hot) | 91-100% | 66-87% | 79-97% |

(The two figures are the two models.) With less iron (8.0%) the first line is 66-75%.

### 63.2 How much is a "pass" worth?
Compared with the heat map of Section 51.1, in the region both cover:
| The heat map says | Passes the 800 °C test |
|---|---|
| below 600 °C | **49%** |
| 600-700 °C | 64% |
| 700-800 °C | 84% |
| 800 °C or more | 87% |

**The test does respond to heat** (correlation 0.37). But about half of the places mapped as cool pass too, and cratons pass as often as ordinary land. In the east the good conductors are mostly narrow stripes along old seams between crust blocks, where graphite or minerals are the usual explanation. **So 56-64% is a ceiling, not an estimate.**

### 63.3 What it means
1. **No broad sign of melting under ordinary land.** The wide conductive region is the west. Another study finds melt common in the uppermost mantle under the western states and absent under the central and eastern ones.
2. **The hot share could be more than 12%, but not most of the land.** At least 36-44% of the lower 48 is too resistive to be hot, average-iron mafic rock.
3. **Even the ceiling does not flood the Earth** (`scripts/hot_layer.py`):

| Hot share | Density gain needed | Land left dry |
|---|---|---|
| 12% | 5.1% | 61-78% |
| 30% | 5.6% | 53-69% |
| 56% | 6.3% | 44% |
| 64% | 6.6% | 36% |

   Above roughly 45% the gain needed also passes the 6.0% that has been measured. So **a hotter Pangea cannot close O22 by itself.** A separate cause is still needed.

### 63.4 A result in the model's favour
Li, Hibbard, Gao & Williams find a widespread fast, dense layer in the lower crust of eastern North America, on the craton and in the Grenville Province. They explain it by **garnet growing in the lower crust**. That is the leftover this model predicts (Section 4.6), under land that is cool today. **It is consistent, not proof:** the authors place the garnet growth during and after mountain building, as the crust cooled, and give no sign that it was fast. If it grew while cooling, it may help with O20, so the paper is worth reading in full.

### 63.5 Verdict
**Slight melting under most ordinary land: Unsupported.** **A hot share large enough to flood the Earth: Contradicted** for the lower 48 states, if they stand for Pangea. The true hot share stays unknown, between what the west shows and a ceiling near 60%.

**Limits.** One country, today. The formula was fitted at 500-700 °C and is stretched to 800. One percent more iron moves the limit by about 50 °C. Conductivity surveys blur what lies under good conductors and see poor conductors least well. The figure for melt assumes 0.5 S/m, connected (from memory). Average iron content is from memory. The Jennings and Li papers were read as abstracts and search summaries. If most of the lower crust is iron-poor it could be hot and still resistive, but then it is not the rock the model needs.

**Sources.** Jennings, Hasterok, Hand & Bhowany 2023, *Phys. Earth Planet. Inter.* 344:107092. Kelbert et al. 2026, *Reviews of Geophysics*, doi 10.1029/2024RG000850; models CONUS-MT-2026 and CONUS-MT-2023, EarthScope data archive. Li, Hibbard, Gao & Williams, "Seismic Evidence for Metamorphic Densification of the Lower Continental Crust in Eastern North America" (NSF record 10426710). Melt in the upper mantle: NSF record 10368824 (search summary).

---

## 64. Supervolcanoes and draining magma (O22, O4) (2026-12-23, FIRST PASS)

**The owner's questions.** Could the world's twenty or so supervolcanoes heat the cooler rock? If not, could draining magma from under only the cooler land sink it? Script: `scripts/draining.py`.

### 64.1 Heating: no
Warming the cooler 88% of the land to 800 °C takes about 3.3×10⁸ km³ of magma (Section 55.3). Twenty systems the size of Yellowstone's hold about 1.1×10⁶ km³, **about 300 times too little**, enough for 0.3% of the land. That is generous, because Yellowstone's deep reservoir is only about 2% melt. Heat also moves only a few metres through rock in 150 days. **DE-21.**

### 64.2 Draining: land really does sink this way
In 2018 the summit of Kīlauea, Hawaii, dropped **more than 500 m in about 78 days** as magma drained away, with 62 collapse events, near-daily and each about magnitude 5. The hot land here must drop about 540 m in 150 days. So the size and speed are seen in nature, though over 0.8 km³, not millions.

If the melt comes out on the sea floor, the land sinks and the sea rises. No rock has to change, and no ocean floor has to be pushed aside (the failure in Section 59).

| Under the cooler land | Melt to drain | Heat, if it all reaches the sea |
|---|---|---|
| The same drop everywhere (494 m) | 9.1×10⁷ km³ | 2.7 B: **fails** |
| **Only as much as each place needs** | **1.8-2.0×10⁷ km³** | **0.5-0.6 B: passes** |

**This is useful beyond draining.** Whatever the separate cause is, it need move only about 1.9×10⁷ km³ of rock from high ground to the sea, once the hot 12% has sunk. That is close to the 1.8×10⁷ km³ found for erosion in Section 57.4.

### 64.3 What stops it
1. **Cold rock holds no melt.** Wet rock starts to melt at about 700-750 °C (Section 52.1). So draining can help only land at 700-800 °C, about 24% of the mapped region. **The 64% below 700 °C is out of reach.** With the lukewarm land drained, **47-53% of the land is still dry** (68-77% without).
2. **No melt seen.** There is no broad sign of it under ordinary land today (Section 63). Drained melt would be gone, but assuming it was there before the Flood is an uncheckable start.
3. **The hills would have to drain most.** Nothing known arranges that.
4. **Getting there.** From inside Pangea the melt must travel up to thousands of kilometres to the sea. If it erupts on land, nothing is gained.
5. **The wrong rock on the sea floor.** Melt from the crust would be rich in silica. Today's ocean floor is mostly basalt from the mantle.
6. **Melt from below the keels** (150-250 km) would put the keels at risk (P9).

### 64.4 Verdict
**Heating by supervolcanoes: Contradicted** (DE-21). **Draining: a possible helper for land at 700-800 °C, otherwise Unsupported.** O22 stays open. Volcanic haze would help the ice age (P8), and collapses like Kīlauea's are a kind of trigger for O4, but mostly shallow and far too few.

**Limits.** Shares from the one mapped region (Section 62). Heights are invented. Magma heat values are round figures. That there are about twenty supervolcanoes is the owner's figure and was not checked. The Yellowstone and Kīlauea papers were read as abstracts and summaries.

**Sources.** Huang et al. 2015, *Science* (Yellowstone). U.S. Geological Survey, "2018 lower East Rift Zone Eruption and Summit Collapse"; Anderson et al. 2019 (Kīlauea).

---

## 65. Can the hot land topple the rest? Shock, push and self-breaking rock (O20, O22) (2026-12-23)

**The owner's idea.** The cooler rock is already out of balance, so perhaps the collapse of the hot 12% could set it off, as a few rebels brought down the Soviet Union. Script: `scripts/self_breaking.py`.

### 65.1 Shock and push alone
| From the hot land | Reach |
|---|---|
| Energy to crack all the cooler rock | **Enough:** 1-5% of what the collapse releases |
| Heat | About 3 °C, against roughly 150 °C needed |
| Shock | Even a free fall of 540 m gives about 1 GPa. The changes found reported for shocked plagioclase start at about 15 GPa |
| Push | 100-300 MPa, within about 72 km: 1-4% of the cooler land, for 1 to 30 hot patches |

The energy is there. But cracked cool rock changes only beside the crack and does not sink, so it cannot push its neighbour. The chain stops at the edge of the hot land.

### 65.2 Rock that breaks itself
Granulite can turn brittle **because** it starts to change: the new grains are tiny and weak, so the rock slips there. Could that feed itself? Two laboratory studies were read directly (Incel et al. 2019, results and discussion; Shi et al. 2018, relevant parts).

| Run (Incel et al.; 2.5-3 GPa, about 2 hours) | Changed | Behaviour |
|---|---|---|
| **750 °C** | **under 1%** | "strong and ductile"; almost no quakes |
| 900 °C | about 2.5% | brittle, 794 small quakes |
| 722 rising to 952 °C | about 5% | brittle |
| the same, at 3 GPa | about 10% | weak and flowing |

**It fails four ways.**
1. **It needs heat too.** The effect was missing at 750 °C and began near 800 °C (Shi et al., at laboratory speed). That is the limit the model already has.
2. **It did not run away.** Samples squashed by 34-40% changed by 10% at most. The collapse squashes rock by about 6%.
3. **It costs far more than it returns.** Squashing the samples took 140-440 times the energy that their changed share would give back by sinking. The load was 6-8 times the best push a collapsing block gives (0.3 GPa).
4. **The bands join up.** Shi et al. report that the bands thicken and merge into large faults. So slip gathers on a few surfaces instead of filling the rock.

**In its favour:** the tests lasted hours, not 150 days, and longer runs would change more. But Fiordland had far longer than hours, at 650-750 °C, and still changed only within about 18 mm of its cracks.

**Verdict: Unsupported.** DE-22. **It comes back if** a test at 600-700 °C and about 1.1 GPa shows the change spreading through the rock with little squashing.

**Limits.** The rock was powder, mostly plagioclase, at 2-3 times the model's pressure. The energy cost uses the peak load throughout, so it is an upper figure; even a tenth of it is still 14-44 times too much.

**Sources.** Incel et al. 2019, *Geology* 47, doi 10.1130/G45527.1. Shi et al. 2018, *Nature Communications* 9:3483. Shock figures: search summaries.

---

## 66. Hot land sinks, and the Flood cuts the hills down (O22) (2026-12-23)

**The idea.** The hot 12% sinks about 540 m. The Flood strips the hills of the cooler land and drops the rock into the new low ground and the sea. It works at any temperature. Script: `scripts/erosion_route.py`.

### 66.1 What works
| Check | Result |
|---|---|
| Rock to cut | 1.8-2.0×10⁷ km³ |
| **Where it goes** | Over half (1.1×10⁷ km³) fits in the hot land that has just sunk. **Only about 5×10⁶ km³ has to reach the ocean,** because rock lifts the water wherever it is put under it |
| Heat | No hot rock is involved |
| **Is it a lot, for a Flood?** | No. The layered rock above the Great Unconformity is about 6.7×10⁸ km³ worldwide, scaled up from North America. In this model the Flood laid most of it, so it already moved **about 36 times** as much |
| Average speed | 0.9-1.1 m a day. Canyon Lake, Texas, cut 7 m in 3 days, in one channel |
| Flat old surface | Parts of the Baltic Shield have under 20 m of relief (Section 61.3) |

### 66.2 What does not
1. **Tall hills survived, over cool crust.** This is the main evidence against it.
| Buried hills | Height | Its foot must lie this far below the old sea | Crust base there today (Section 51.1 map, about ±70-90 °C) |
|---|---|---|---|
| Ozarks, Missouri | 450 m | 334 m | about 635 °C |
| Illinois Basin (Decatur) | 305-549 m | 189-433 m | about 530 °C |
| Pike County, Illinois | 240 m | 124 m | about 565 °C |

   The hills were not cut away, yet Flood layers buried most of them. For the sea to cover them, their feet had to be well below the old sea level. The crust there is too cool to have sunk by this model's mechanism. Either that ground was already low, which cannot be checked, or **something lowered cool land by 120-430 m.**
2. **Hilltops need 3.1-3.3 m a day, and they gather no water.** Fast cutting is seen in channels, not on summits.
3. **Not enough running water.** The sky can shed only enough heat for about 35 mm of steady rain a day, or 5 m in 150 days. Groundwater released once would have to carry a flow that is 47% rock. Sea water would have to do most of the work, and it starts at the bottom of the hills.
4. **Sound rock is too tough.** That groundwater falling 200 m has about 460 times too little energy to wear hard rock away grain by grain. It could work only where the rock was already cracked into blocks that could be lifted out, or was soft.

### 66.3 Verdict
**As the whole answer: Contradicted** where the tall hills survived, unless that ground was already low. **As a helper: the best found so far.** Its volume, heat and dumping ground all work, and flat old surfaces are real. O22 stays open.

### 66.4 What this gives the search
**A target.** Missouri and Illinois are places where the separate cause can be checked: tall hills, cool crust, and Flood layers on top. **Whatever covered the cooler land must explain 120-430 m of lowering there,** or show that the ground was low.

**Limits.** Heights are invented, and hill heights are above nearby ground. Crust temperatures are today's, from below the crust (Section 62). The energy to wear rock and the rain limit are round figures from memory. The worldwide rock volume scales one continent by land area, and some of it would be later than the Flood.

**Sources.** Peters & Husson 2017, *Geology*; Keller et al. 2019, *PNAS* (scaling factor 6.1). Lamb & Fonstad 2010. Illinois State Geological Survey, "Precambrian Hills"; Iowa Geological Survey MP-40. All as abstracts or search summaries. Schutt et al. 2018 map (data).

---

## 67. A chain of small volcanoes, fed by the heat of garnet growth (O22) (2026-12-23)

**The owner's idea.** Hot rock makes garnet at its cracks. That gives off heat, sets off small volcanoes, and heats the cold rock next door until it cracks and does the same. Script: `scripts/volcano_chain.py`.

**What is right.** Garnet growth does give off heat, and the model had not counted it. Eclogite forming from granulite gives about 15 kJ per 100 cm³ (Jamtveit et al. 1990, abstract). That warms the rock by **about 52 °C**. Part of that heat comes from taking up water, so rock that frees its own water would give less.

**The chain test.** One mass of changed rock can bring this much equal rock up to 800 °C. Below 1, the chain dies out.
| Neighbour at | Chain number |
|---|---|
| 775 °C | 2.1 |
| 750 °C | 1.03 |
| 700 °C | 0.5 |
| 650 °C | 0.3 |
| 550 °C | 0.2 |

**Why it fails for cold rock**
1. **Too little heat.** All the hot land's garnet heat, spread through the cooler layer, warms it about 7 °C.
2. **Heat is slow.** It spreads about 3.6 m through rock in 150 days. Magma-filled cracks would be needed every few metres.
3. **The cracks are narrow.** A block sinking 540 m opens about 2 m at its edge, or about 7 m if the bend is only 20 km wide. A gap as wide as Maine needs the land to pull apart, which is separation, not sinking.
4. **Maine-sized gaps would not be enough.** One, 40 km deep and full of magma, holds about 3.7×10⁶ km³. Heating the cooler layer takes about **90 of them**, about ten times the heat budget (DE-21).
5. **Garnet growth does not make the magma.** Its heat is too small to melt cool rock. Magma would have to come from the mantle, as in DE-21.

**Best case.** If all land at 750-800 °C joined in, the hot share would rise from 12% to 22% and dry land would fall by only 3-4 points, to 65-73%. Even that needs the heat to cross rock faster than it can. **A cost to carry:** the garnet heat of the hot land is about 3.6×10²⁵ J, 26% of the heat budget. It stays deep in the rock, so it is not surface heat.

**Verdict: Contradicted** as a cause for cold land. DE-23.

---

## 68. The buried hills of Missouri: did the ground sink as the layers built up? (O22, P5) (2026-12-23)

Script: `scripts/missouri_stack.py`. Main source, searched directly: USGS Water-Resources Investigations Report 2000-4037 (Mark Twain National Forest, southeast Missouri).

### 68.1 What is there
- Most buried knobs rise under 200 ft (61 m) above the surface around them. Some rise more than 500 ft (152 m).
- The knobs were **islands in a shallow sea** while the first layers were laid. Fans of debris and mud flowed off them.
- **Shallow-water rock recurs up the stack.** The report finds "whiterock", formed above wave base, in much of the Lamotte to Eminence of southern Missouri. Higher up, the Roubidoux and Jefferson City are described as near-tidal (search summary).

### 68.2 What it means
If the top and bottom of a stack both formed near sea level, the ground dropped by the stack's thickness compared with the sea.
| Layers | Thickness | Room made by the model's own sea rise (123 m) |
|---|---|---|
| Lamotte to Eminence | 297-422 m | 123 m |
| Lamotte to Jefferson City | **472-666 m** | 123 m |

| If the ground | Another cause must lower it by |
|---|---|
| stayed stiff under the new layers | 174-299 m (to Eminence); **349-543 m** (to Jefferson City) |
| sank fully under their weight | nothing (to Eminence); 2-53 m (to Jefferson City) |

**So this cool land did go down compared with the sea, while the layers were being laid.** The starting height cannot remove this: low ground would have given deep water at the bottom, not islands and shallows.

**The simple candidate is the weight of the layers.** It needs no heat and no garnet. But the mantle must flow out of the way within 150 days. After the Ice Age that has taken thousands of years, and the mantle must have somewhere to go (compare DE-20). Section 61 found that sediment over all the land leaves its surface higher, not lower. Weight can keep a shallow basin filling; it cannot by itself flood high ground.

### 68.3 Against the model
1. **Stromatolites.** The report describes mounds up to 1 ft (30 cm) high. Living ones at Shark Bay grow 0.5 mm a year or less, so 30 cm takes about 600 years. *(Faster living examples are in Section 71.2; the gap is much smaller.)* **They do not fit inside a Flood year** unless they grew hundreds of times faster or are not what they seem. This is a problem for any one-year Flood that laid these layers. Tracked as part of P5's evidence; not solved.
2. **No sign of a collapsed root under the Ozarks.** One study finds the crust of the Ozark Uplift normal (search summary).

### 68.4 For the model: Illinois
- The crust under the central and southeastern Illinois Basin is up to **62 km thick** (Yang et al. 2017, abstract). Another study finds unusually fast deep crust under the southern basin and the Reelfoot Rift.
- Basin studies already blame part of the sinking on **a dense mass in the lower crust** (Treworgy et al. 1989, 1992, abstracts read directly). They place it under the Reelfoot Rift and credit rifting and cooling first.
- **A lead: pressure instead of heat.** At 50-62 km the pressure is about 1.4-1.75 GPa, not 1.1. At Bergen, Norway, rock at about 700 °C and 1.8-2.1 GPa changed along bands from centimetres **to tens of metres** wide where water got in, against 18 mm at Fiordland. So thick, wet crust might collapse at lower heat. **Not tested.** Illinois is cooler still (about 530 °C), and the crust may have been this thick only in some places.

### 68.5 Verdict
**Supported:** cool land in Missouri went down compared with the sea by 470-670 m while layers built up. **Not known:** the cause. O22 stays open.

**Limits.** The thicknesses are from one area. Shallow water at the top rests on a search summary. The 123 m sea rise assumes the hills were also lowered; without that it is less, and the gap is bigger. No layer ages are used.

**Sources.** USGS WRI 2000-4037. Jamtveit et al. 1990, *Contributions to Mineralogy and Petrology*. Yang et al. 2017, *JGR Solid Earth* 122:6323. Treworgy et al. 1989, 1992, AAPG abstracts. Chivas et al. 1990; Collins & Jahnert 2014 (Shark Bay growth). Abstracts or search summaries unless stated.

---

## 69. Wet rock where the crust is cool: a candidate for part of the cooler land (O22, O20) (2026-12-23, FIRST PASS)

**The fresh look.** Section 52.2 found that wet rock gains only 1-2% in density at 1.0-1.2 GPa, and that was held against the cooler route. But that figure is for **700 °C**. The same laboratory chart (Section 52.1) has plagioclase, the light mineral, gone by about 1.3 GPa at 700 °C and **about 1.1 GPa at 600 °C**. So cooler wet rock gets its full gain at a shallower depth. Script: `scripts/cool_wet_route.py`.

### 69.1 More gain, and pressure buys speed
| Pressure (depth) | Gain at 700 °C | 650 °C | **600 °C** |
|---|---|---|---|
| 1.0 GPa (36 km) | 1.2% | 1.5% | 1.9% |
| 1.1 GPa (40 km) | 1.7% | 2.0% | **4.0%** |
| 1.2 GPa (44 km) | 2.1% | 3.9% | **5.8%** |
| 1.4 GPa (51 km) | 5.8% | 5.8% | 5.8% |

Deeper rock is also pushed harder toward the change. Scaled days needed (kinder to stricter reading):
| | 530 °C | 565 °C | 600 °C | 650 °C |
|---|---|---|---|---|
| 1.1 GPa | 110-260 | 67-158 | 43-101 | 25-58 |
| 1.6 GPa | 56-131 | 32-76 | 19-46 | 10-24 |

This route makes **no melt**, and hornblende stays at about 70% of the rock, so little water is freed. Neither the heat problem nor the hot-water problem returns.

### 69.2 How far the land would drop
The lowest 11.2 km all wet mafic rock, 12 °C cooler per km upward, and only rock quick enough for 150 days counted:
| Crust | 530 °C at the base | 565 °C | 600 °C | 635 °C |
|---|---|---|---|---|
| 40 km | 0-61 m | 0-184 | 63-178 | 70-128 |
| 45 km | 0-138 m | 61-261 | 184-368 | 276-448 |
| 50 km | 0-184 m | 107-307 | 246-445 | 368-568 |
| 62 km | 46-246 m | 200-399 | 338-537 | 476-614 |

**The three test places (Section 66.2),** with their own crust thickness from CRUST1.0:
| Place | Drop this gives | Needed | Result |
|---|---|---|---|
| Ozarks, Missouri (44 km, 635 °C) | 230-387 m | 334 m | **In range** |
| Pike County, Illinois (39 km, 565 °C) | 0-148 m | 124 m | Only on the kinder reading |
| Decatur, Illinois (41 km, 530 °C) | 0-90 m | 189-433 m | **Fails** (46-246 m if the crust is 62 km thick there) |

**Over the whole mapped region,** with the hot land sinking 540 m as before:
| Share of the lower crust that is wet mafic rock | Land left dry |
|---|---|
| none (as before) | 68-78% |
| 25% | 62-74% |
| 50% | 58-70% |
| **100% (best case)** | **52-65%** |

So this does not close O22. It is the first thing found that lowers cool land at all, and it works best under thick crust.

### 69.3 What could kill it
1. **Why had it not already changed?** This is the most serious. If this rock can change in 20-150 days, it had 1,656 years to do so before the Flood. Quick wet rock should not still be out of balance. The answer would have to be that its water was locked in hornblende and none was free until quakes cracked it. Then the laboratory speeds, which had free water present, apply only after water arrives, and **where that water comes from is O17 again.** The same objection applies to any cool wet route.
2. **The 600 °C line is weak.** It is a reading of a graph, and the experimenters' own 600 and 650 °C runs were at 2 GPa or more. If plagioclase lasts 0.1 GPa longer at 600 °C, Missouri drops only 134-201 m, which is not enough. At 0.2 GPa it is 96-151 m.
3. **Solid rock.** Fiordland, at 1.2-1.4 GPa and 650-750 °C, changed only beside its cracks (Section 53.3). That rock was poor in water, so it is not the same case, but no wet solid rock has been shown to change this fast.
4. **The right rock.** Best cases need nearly all of the lower crust to be wet and mafic.

**A test.** Hold solid, coarse amphibolite at 600 °C and 1.2 GPa, with and without a little free water, for 30-150 days. **Fails if** plagioclase is still there, or if the dry-pored sample changes just as fast (then objection 1 is fatal).

### 69.4 Verdict
**The full gain in wet rock at 600 °C and about 1.2 GPa: Unresolved,** laboratory-based but extrapolated. **O22: Unresolved, with a partial candidate** where there was none. It corrects Section 52.2, whose 1-2% holds only near 700 °C.

**Limits.** The gains are placed at other temperatures by how far the rock lies between the garnet and plagioclase lines, and the lines are extended below 600 °C. The effect of pressure on speed is a standard rate rule with round values, not a measurement. Run lengths were chosen by the experimenters, on seeded powder with 4% water. Temperatures are today's, from below the crust, about ±70 °C (Section 62). Heights are invented.

**Source.** Ernst & Liu 1998 (as in Section 52).

---

## 70. One push instead of a thousand starts (O4) (2026-12-23, FIRST PASS)

**The fresh look.** O4 asked for a cause of about 1,000-1,750 **separate** starts. But the model already assumes that blocks differ evenly, by up to 300 MPa, in how close they are to failing. Then some are always near the edge: hot land holds about 63,000 blocks of 20 km, so **about 210 of them fail for each extra 1 MPa felt everywhere.** Script: `scripts/common_push.py`.

### 70.1 How big a push?
Share of blocks finished by Day 150 with no chosen starts, for 75 / 85 / 95% ready, push arriving at once:
| Push felt everywhere | Spread 200 MPa | Spread 300 MPa | Spread 500 MPa |
|---|---|---|---|
| 1 MPa | 39, 62, 84% | 11, 23, 40% | 2, 3, 5% |
| 2 MPa | 57, 78, 93% | 22, 41, 65% | 3, 6, 11% |
| 5 MPa | 71, 84, 95% | 42, 66, 88% | 8, 14, 26% |
| **8 MPa** | 74, 85, 95% | **54, 77, 94%** | 11, 21, 37% |
| 20 MPa | 75, 85, 95% | 70, 84, 95% | 28, 47, 72% |

Spread over 40 days instead, 8 MPa gives 48, 70, 90% at a 300 MPa spread. **So O4 becomes one question: what adds about 5-8 MPa everywhere under the hot land?** That is 2-3% of the spread, and like 500-800 m of water.

### 70.2 What could supply it?
| Source | Push | Against 5-8 MPa |
|---|---|---|
| Groundwater leaving the crust (Section 61.2), which takes weight off all the land | 1.0 MPa | 5-8 times short |
| The sea spreading over land (Section 51.2) | 0.5-1.4 MPa | 4-16 times short |
| Shaking from an impact the size of Chicxulub (0.1-1 J/m³ through the upper 200 km; Richards et al. 2015, abstract) | 0.1-0.3 MPa; above 1.5 MPa at the far side of the Earth (Meschede et al. 2011, meeting abstract) | 5 times short at best |
| Distant collapsed land | **Negative** past about 80-100 km: up to 3.6 MPa of relief | Wrong direction *(for pressure only; for faults it helps to about 100 km: Section 75)* |

*(Corrected in Section 75: they act on opposite kinds of fault, so they do not add.)* Groundwater and sea together come to roughly 2 MPa **if they act the same way**, which is not shown. That is enough at a 200 MPa spread and 2.5-4 times short at 300. **Correction worth keeping:** a wide collapse *relaxes* rock more than about 100 km away, so collapses do not set each other off at long range.

### 70.3 What could kill it
**Why did it wait 1,656 years?** Rock this close to failing should have started by itself from ordinary slow loading. The even spread also has to run right down to zero. If the readiest block was still some way from failing, the push must cover that gap too.

### 70.4 Verdict
**O4: Unresolved, and simpler.** A thousand separate causes become one push, 2.5-8 times larger than anything found. **Limits.** Section 40's toy; 20 km blocks; every push assumed to load faults, though taking weight off helps some faults and clamps others.

**Sources.** Richards et al. 2015, *GSA Bulletin*; Meschede, Myhrvold & Tromp 2011, AGU abstract P33A-1747. Search summaries.

---

## 71. Short checks (O22, O16, P5) (2026-12-23)

Script: `scripts/quick_checks.py`.

### 71.1 Hot land should be the high land
Section 56 has two columns: hot land at any height, or (best case) hot land is the highest. The second now has a physical reason. **Hot rock is lighter, so hot land floats higher.** Across North America, once differences in crust are removed, hot provinces stand up to about 3 km above cold ones (Hasterok & Chapman 2007, abstract).
- **Checked against the Section 51.1 map:** heat and height are linked, with a rank strength of 0.44 over 693 cells. But within the west alone it is 0.07 and in the east 0.21, so most of it is one contrast between west and east.
- **What it saves:** at a strength of 0.3-0.5, dry land falls from 68-78% to **64-76%**. A perfect link gives 61-72%.
- **It also helps O16.** Cold cratons *should* tend to stand low for their crust. That gives the requirement a reason, but not a proof: Section 52.4 found it clearly only for thick craton crust.

**Verdict: Supported in part.** Today's land is only a stand-in (P10).

### 71.2 Stromatolites: the gap is far smaller than thought
Section 68.3 used Shark Bay, at 0.5 mm a year or less: 30 cm takes 600 years. That is one of the slow places.
| Where | Growth | Time for 30 cm |
|---|---|---|
| Shark Bay | 0.5 mm a year or less | 600 years or more |
| Stromatolites in a Yellowstone hot spring (Berelson et al. 2011, abstract) | 1-5 cm a year | 6-30 years |
| Lime deposits at Mammoth Hot Springs (Allen 1934, in USGS Bulletin 1444) | 2.8-56.5 cm a year, average 21 | 0.5-11 years |
| **Needed** | 73 cm a year for 150 days; 30 cm a year for the whole year | |

**The gap falls from about 1,500 times to 15-73 times for true stromatolites, and to about 1.3 times for the fastest hot-spring lime.** Still open: these are hot springs, not a shallow sea; Mammoth's lime is mostly not stromatolite; and several layers of mounds stacked up would each need their own time. **Weakened, not solved.** *(Weakened further by sea-floor stromatolites: Section 76.)*

### 71.3 Are the invented heights reasonable?
The heights of Section 35 average about 200 m, with 13-25% of land below 80 m. Today's land under 610 m (ETOPO 2022) averages 247 m, with 19% below 80 m, and leaves 76% dry with no sinking (invented: 70-79%). **So the invented shape is realistic for ordinary land.** Truly flat land (under 50 m of relief per degree) is lower: 45% is below 80 m, and 51% would stay dry. If the old surface was as flat as the Baltic one (Section 61.3) the need shrinks, but it does not vanish. Today's land is used only as a check on the shape (P10, DE-12).

### 71.4 Two new ideas that failed
| Idea | Why it looked good | Result |
|---|---|---|
| **A spinning dome of water** held on the land by the Earth's rotation | No sinking needed. A dome 400 m high needs a flow of only 8-13 m/s, and Baumgardner & Barnette (1994) report currents of 40-80 m/s over flooded continents | Drag on the bottom is 20-55 times what a 50 m/s wind can supply, so it stops within about 3 hours. Their strong gyres are also cyclonic, which means a **low** centre (my inference; only the abstract was readable). **DE-24** |
| **A mineral boundary deep in the mantle,** below the keels | At 410-660 km all rock is hot enough to change quickly, under cool land too, and the keels are untouched | The boundary must move 7-11 km, which takes 0.24-0.38 GPa or cooling by about 80-130 °C. Rock that hot is not out of balance, so nothing is waiting to be released. **DE-25** |

**Sources.** Hasterok & Chapman 2007, *JGR*, parts 1 and 2 (part 2: doi 10.1029/2006JB004664). Berelson et al. 2011, *Geobiology* 9:411. USGS Bulletin 1444. Baumgardner & Barnette 1994, ICC. Abstracts or search summaries. Drag, density steps and the 3 MPa per °C are textbook values from memory.

---

## 72. Water is the clock: why the rock could wait, and what Fiordland really shows (O20, O22) (2026-12-23, FIRST PASS)

Script for Sections 72-75: `scripts/chip_blockers.py`.

**Two objections looked at again.** (a) If the rock can change in weeks, why had it not changed in the 1,656 years before the Flood (Section 69.3)? (b) At 650-750 °C in Fiordland, solid rock changed only within about 18 mm of cracks (Section 53.3).

### 72.1 Dry rock is slow by a factor of about a million
Building garnet means moving aluminium along the edges of the grains. At 600 °C that is nearly 10⁷ times faster in water-soaked rock than in nearly dry rock. Damp rock with no free water lies between, about 10⁴ times slower than soaked (Carlson 2010, 2011). A separate laboratory study finds a jump of 10⁴-10⁵ when a little water is added (Gardés et al. 2012; another mineral, 1,000 °C).

Waiting 1,656 years instead of 150 days takes a slow-down of about 4,000 times; instead of 20 days, 30,000 times.
| Rock before the Flood | Time for the full change (rock that takes 20 / 50 / 150 days when soaked) | Already done before the Flood |
|---|---|---|
| Damp, no free water | 550 / 1,370 / 4,110 years | 100 / 100 / 64%: **the objection stands** |
| **Nearly dry** | 0.2-1.6 million years | **9 / 6 / 3%: the objection is answered** |

So rock can sit out of balance for 1,656 years and still change within weeks once wet. **It works for nearly dry rock, not for damp rock.** The wet route (Section 69) uses hornblende-rich rock, which is more likely damp, so there the objection is weaker but not gone.

### 72.2 Where could the first water come from?
The dry-looking minerals hold some. Lower-crust granulite from Nushan, China, held 150-950 parts per million of water inside ordinary pyroxene and plagioclase (Xia et al. 2006). When plagioclase breaks down, its water is set free. If only 1% of the rock's water is freed, it coats every grain edge with a film 1.5-9.5 nm thick (1 mm grains). So the change might feed itself once cracking starts it. **Not shown:** that so little water is enough, or that hornblende would not soak it up. This is something today's rocks and a laboratory can check, not an assumed starting state.

### 72.3 Fiordland: the rock changed where water was drawn OUT
The team that mapped it says melt in the cracks "scavenged water from surrounding rocks and induced the limited recrystallization to garnet granulite" (Clarke et al. 2001). The unchanged rock still held its hornblende and its water. On that reading **the 18 mm is how far water was drawn out, not how far the change can creep in 150 days.**
- **What this weakens:** Fiordland is no longer good evidence that rock already poor in water is too slow at 650-750 °C. Cracks every 7-36 mm are then a need of hornblende-bearing rock only.
- **What it does not do:** show that such rock *does* change quickly below 800 °C. Nothing found shows that.
- **It also cuts against the model:** hornblende holds the dense minerals back until its water leaves. That fits Section 52.2.
- Bradshaw (1989) prefers a fluid rich in carbon dioxide coming in. That also lowers the water, so the reading is much the same.

### 72.4 Verdict
**"It should already have changed": answered in principle for nearly dry rock,** Unresolved for damp rock. **O20 below 800 °C: still Unresolved,** with its main field evidence against it weakened.

**Limits.** Abstracts only. Carlson's figures come partly from natural rocks whose heating times were modelled, so they are a guide under P1; the laboratory jump does not have that problem. Aluminium movement is assumed to set the pace, with growth slowing as the square root of time.

**Sources.** Carlson 2010, *J. Metamorphic Geology* 28:735; Carlson 2011, GSA abstract 53-7. Gardés et al. 2012, *Contrib. Mineral. Petrol.*, doi 10.1007/s00410-012-0721-0. Xia et al. 2006, *JGR*, doi 10.1029/2006JB004296. Clarke, Daczko, Klepeis & Stevenson 2001, GSA abstract, session 89.

---

## 73. How much of the right rock is there, and how much is needed? (O15, O22) (2026-12-23, FIRST PASS)

### 73.1 A map to set against the Mojave sample
Section 62.3 warned that only about 25% of the Mojave pieces are mafic. Sui et al. (2022) mapped the silica in the crust under the lower 48 states from two kinds of earthquake wave. Basalt is about 45-52% silica.
| Lower crust (5 km above the Moho) | Silica | Reads as |
|---|---|---|
| Western states (mostly the hot land) | about 54% average | between basalt and andesite: partly the right rock |
| **Central and eastern states (cool land), Missouri and Illinois included** | about 47-51% (my reading of their Figure 9) | **mafic nearly everywhere** |

- **It helps the cool land most.** The wet route needs mafic lower crust under cool land, and that is what the map shows.
- **It helps the hot land a little.** An average of 54% is far better than "25% mafic", but the Basin and Range and southern Rio Grande Rift are richer in silica.
- **It does not show water.** Whether that rock is wet is still unknown. Garnet also raises wave speed, but the authors find mafic rock the better fit in the central states.

### 73.2 "Nearly all of it" is needed only under the highest hills
Section 60.2 asked that nearly all of a 10 km lower crust be the right rock. That was for ground at 610 m. Most land is lower.
| Share that is the right rock | Hot land covered, hot land at any height | Hot land is the highest land |
|---|---|---|
| 25% | **63-66%** | 0% |
| 50% | **85-93%** | 0-46% |
| 75% | 97-100% | 82-98% |
| 90% | 100% | 100% |

**So O15 is a slope, not a cliff.** A shortage leaves the highest hot hills dry instead of sinking the whole idea. But if hot land stood high (Section 71.1), about 75-90% is still needed.

### 73.3 Verdict
**O15, extent: Unresolved, weakened.** The need falls from "nearly all" to 50-90%, and the first wide map leans mafic. **Rock type under the cool land: Supported** for the lower 48 states; its water is unknown.

**One result against.** With no free water, basalt-like rock at 900 °C kept some plagioclase up to 1.75 GPa, and garnet appeared over the last 0.7 GPa or so before that (Nair & Chacko 2004). So water-poor rock of that kind may gain little at 1.1 GPa. Jijal did gain 6.0% there, but its rock is not the same.

**Limits.** One country, today (P10). Silica error is about 3% in the east and more in the west. The layer is taken as 10 km everywhere.

**Sources.** Sui, Shen, Mahan & Schulte-Pelkum 2022, *GSA Bulletin*, doi 10.1130/B36229.1 (relevant parts read). Nair & Chacko 2004, GSA abstract 195-8.

---

## 74. The wet route put under strain (O22) (2026-12-23)

### 74.1 The weak line on the chart, checked at its source
The chart is Figure 1 of Ernst & Liu (1998), and it was read correctly: the line where plagioclase disappears is drawn down to about 1.1 GPa at 600 °C. **But no run was made near that line at 600 °C.** The nearest is at 700 °C, where it lies between 1.2 and 1.4 GPa. So step 1(a) is **not settled**: no published run that tests it was found. What if the line is too low?
| Plagioclase at 600 °C lasts | Land left dry, best case (all lower crust wet and mafic) |
|---|---|
| to 1.1 GPa (as drawn) | 52-65% |
| 0.1 GPa more | 55-66% |
| 0.2 GPa more | 57-68% |
| 0.3 GPa more | 58-69% |
| *hot land only, for comparison* | *68-78%* |

**The doubt costs 1-7 points, not the whole route,** because much of the help comes from thick crust, well past the line. It does still remove Missouri as a success: 0.1 GPa more leaves it 134-201 m of drop against 334 m needed (Section 69.3).

### 74.2 High ground should sink more
Section 69 gave out the drops at random. But high ground stands on thicker crust (Section 49.6), and thicker crust sinks more on this route.
| Link between height and drop | Land left dry (best case) | Rock left to cut |
|---|---|---|
| none | 52-65% | 1.4-1.7×10⁷ km³ |
| **half** | **45-62%** | **1.0-1.3×10⁷ km³** |
| *hot land only, no link* | *68-78%* | *1.8-2.0×10⁷ km³* |

**Today's link is weak:** 0.12-0.28 between height and crust thickness (0.16 for land under 610 m). So "half" is hopeful, and the true gain is probably a few points.

### 74.3 Two helpers together
If the wet route sinks what it can, erosion (Section 66) has **about 15-45% less rock to cut**. Neither covers the cooler land alone. Together the gap is smaller, but tall hills over cool crust at Decatur are still unexplained.

**Verdict. O22: Unresolved, weakened.** The partial candidate survives a doubt that could have ended it, and its rock type is supported (Section 73). Its water, and why it had not already changed, are the open points.

---

## 75. Which faults does a collapse push? A correction (O4) (2026-12-23, FIRST PASS)

**The question.** Sections 41, 52.3 and 70.2 used added **pressure**. But pressure squeezes a fault shut as well as loading it. What matters for a quake is the push along the fault less the extra squeeze.

Push toward slip in MPa beside a collapsed strip (540 m drop, 72-500 km wide, friction 0.1-0.6). Minus means held shut.
| Distance from the edge | 10 km | 20 km | 40 km | 60 km | 80 km | 100 km | 150 km |
|---|---|---|---|---|---|---|---|
| **15 km deep,** faults where the crust pulls apart | **77 to 109** | 68 to 98 | 25 to 56 | 17 to 43 | 13 to 32 | **9 to 23** | 4 to 10 |
| 38 km deep, same faults | -288 to -54 | -157 to -50 | -79 to -45 | -40 to -28 | -17 to -13 | -6 to -3 | 0 to 3 |
| 38 km deep, faults where the crust is squeezed | -250 to -21 | -79 to 20 | **12 to 37** | 22 to 26 | 13 to 16 | **6 to 9** | 0 to 1 |

1. **For the model: the push reaches farther.** Section 70.2 said distant collapsed land pushes the "wrong direction" past 80-100 km. That is true of pressure, not of faults. **A wide collapse gives 5 MPa or more out to about 100 km,** the size Section 70 asks for.
2. **Against the model: close in, at the depth of the layer, most faults are held shut.** The "230-300 MPa over the first 20 km" (Section 52.3) is mostly squeeze. The cracking beside a collapse should happen **above** the layer, and must work its way down. How it would do that is not shown *(tested in Section 77: it can get to about 27-36 km)*. The cascade tables of Sections 49.5, 53.2 and 70.1 use the older figure and need redoing.
3. **Against the model: the common pushes shrink.** Groundwater leaving gives at most +0.4 to +0.6 MPa, and only on squeezed faults. The sea coming in gives +0.05 to +0.4, and only on pulled-apart ones. They work on **opposite** kinds of fault, so they do not add up to the "roughly 2 MPa" of Section 70.2.

**Verdict. O4: Unresolved.** One objection is removed (no reach beyond 100 km) and one figure is taken back (2 MPa of common push). On balance it is **no easier**, but better posed: how do cracks above the layer reach down into it?

**Limits.** Elastic rock, a long straight strip (square blocks would reach less far), faults at the best angle. Aftershocks at 25-38 km at Bhuj (Section 52.3) show that deep faults do slip after a quake above them.

---

## 76. Stromatolites again: the gap is about two times (P5) (2026-12-23)

Section 71.2 left a gap of 15-73 times between hot-spring stromatolites and the Flood's need. Those were hot springs. **Living stromatolites on the sea floor at Bermuda, 1-8 m down, add one full layer a day** (Gebelein 1969, abstract). A later paper gives their growth as 36.5 cm a year, or 1 mm a day (a creationist conference paper of 2018, citing Gebelein; the original was not readable).

| Time allowed | Needed for a 30 cm mound | At 1 mm a day |
|---|---|---|
| 150 days | 73 cm a year | **2 times too slow** |
| the whole Flood year | 30 cm a year | **fits** |

**Still open.** Several levels of mounds, one above another, each need their own time. The Bermuda ones need day and night, shallow water and a moderate current (1-11 cm a second), which is calm for a Flood. Mounds taller than 30 cm would need more time. The daily rate was disputed at the time (a 1970 reply is on record). **Weakened a great deal, not solved.**

**Source.** Gebelein 1969, *J. Sedimentary Petrology* 39:49-69. *Proceedings of the International Conference on Creationism*, vol. 8 (2018), article 391 (search summary).

---

## 77. How deep can cracks beside a sinking block go, and can water follow? (O4, O20, O22) (2026-12-23, FIRST PASS)

**The owner's idea.** As land sinks, it drags on the rock beside it, like a long thin rock pulled down at one end until it shatters. Could that crack nearby rock enough for water to circulate? Section 75 left the matching question: can cracks that start above the layer reach down to it? Script: `scripts/crack_depth.py`.

### 77.1 Breaking: nearly to the layer
The collapsing layer is put at 38 km, with a 540 m drop.
| Distance from the edge | 1 km | 5 km | 10 km | 20 km | 40 km |
|---|---|---|---|---|---|
| **Faults pushed toward slip down to** | 30-36 km | **27-33 km** | 25-30 km | 22-24 km | 22-24 km |

(500 km strip, friction 0.6; the range is for a drop that fades out over 5 to 40 km. A perfectly sharp edge gives 35 km at 5 km and 32 km at 10.)

**Would rock that deep and hot break, or flow?** It depends on how fast it is bent. This is the depth to which plagioclase rock breaks first, in crust 40 km thick:
| Speed | Base at 635 °C, wet | Base at 800 °C, wet | Dry, 635 / 800 °C |
|---|---|---|---|
| Ordinary slow movement | 28 km | 23 km | 40 / 34 km |
| **Bent in 150 days** | **40 km** | **34 km** | 40 / 40 km |

So a collapse this fast would make the deep crust brittle. Nature shows the effect on a smaller scale: after four large earthquakes in California and Baja California, aftershocks reached up to 5 km deeper than usual, then rose again over years (Cheng & Ben-Zion 2019). At Bhuj most aftershocks were at 15-37 km (Kayal et al. 2002).

**This eases the cost found in Section 75.** Cracks can come down to about 27-36 km within 5 km of the edge, near the top of a layer about 10 km thick. The last few kilometres are still squeezed.

### 77.2 Water: it does not follow
| Water in the crack | Cracks stay open down to |
|---|---|
| Open to the surface | **3-8 km** |
| Trapped, at 90% of the rock's weight | 5-32 km |
| Trapped, at the rock's full weight | 20-33 km |

- **Surface water stops far short.** Below about 8 km the rock's weight shuts the crack. In nature, surface water is reported down to about 5-18 km, along faults, and how it gets below the brittle zone is debated.
- **Only trapped deep water could hold cracks open near the layer,** and it is lighter than rock, so it tends to rise. A source for it is not shown. Bhuj may be an example: one team reads its 20-30 km zone as rock full of fluid, but an electrical survey finds only about 0.02% pore space and disagrees.

### 77.3 Shattering: near the edges only
Rock breaks where it bends, and each break eases the strain around it. The deep reach is within about 10 km of an edge. If the hot land lay in 30 round patches, that is about 0.5% of the cooler land; in 1,000 patches, about 3%.

### 77.4 Verdict
| Use | Verdict |
|---|---|
| **Passing the collapse to the next hot block (O4)** | **Unresolved, eased.** Cracks reach near the top of the layer. It is not shown that they cross the last few kilometres, or that the rock was near enough to breaking |
| **Bringing surface water to the layer (O20, O22)** | **Unsupported.** It stops about 20-30 km short |
| **Cooling a hot crust base by circulating water** | **Unsupported.** Same reason. It would also have to remove about 1.9×10²⁷ J, 14 times the heat budget B |
| **Shattering the cooler land** | **Contradicted** as a general cause: at most a few percent of it lies near an edge |

**Limits.** Elastic rock, a long straight strip, faults at the best angle, heat rising evenly with depth, one kind of rock with 1 mm grains. "Pushed toward slip" is not "breaks": that depends on the load already there, which is unknown. The heat figure is for cooling 10 km of rock by 300 °C under all of Pangea.

**Sources.** Cheng & Ben-Zion 2019, *GRL*. Kayal et al. 2002, *GRL*, doi 10.1029/2002GL015177. Bhuj electrical survey: *Geologica Acta*. Surface-water depths: several studies, including the Alpine Fault (more than 6-8 km) and the Cordillera Blanca (9-11 km). All as search summaries. Flow strength: Rybacki & Dresen 2000 (Section 54).

---

## Appendix. Front matter as it stood before 2026-12-21

Replaced by the shorter main file. Kept unchanged; headings are pushed down two levels.

#### (old) 1. Purpose and goal

**Purpose.** Show one physically possible way Noah's Flood could have covered all the land without Baumgardner's Catastrophic Plate Tectonics (CPT) and its "heat problem" (runaway subduction and rapid making of new ocean floor, which put 10²⁸-10²⁹ J into the ocean in about a year and boil it).

**Goal.** Demonstrate how the whole Earth could flood by **disrupting, compressing, fracturing or scouring the Moho layer** until the cratons and the rest of the land above it subside below sea level. The keels below (150-250 km today) are not touched (P9). The subsidence equals the thickness the layer loses under the land, because the keel does not move.

**The four ways the layer can lose thickness (Section 4):**
| Mode | What happens at the Moho | Thickness lost | Status |
|------|--------------------------|----------------|--------|
| **G. Compression by densification** | Mafic lower crust turns to garnet granulite (about 10% denser; up to 15-20% toward eclogite) | 9-17% of the converting layer | Unresolved (needs mafic lower crust, a fluid, a trigger) |
| **S. Fracture and dehydration** | A serpentinized layer breaks down; cracks let the water out | 23-25% of the solid | Unresolved (needs the layer to exist, heat, an exit) |
| **X. Scour (sideways extrusion)** | Weak Moho-layer material is squeezed or sheared out from under the land toward the ocean margins | whatever leaves the area under the land | Reopened, untested (Section 4.5) |
| **F. Fracture as the trigger** | Lower-crustal earthquakes open fluid pathways and pass stress to the next block (the cascade) | none by itself; starts G or S | Unresolved (Section 33: the physics is observed) |

**What CKDT is for, and what it is not for.**
- It is a flood (submergence) mechanism. It lowers land relative to sea level. It makes no ocean floor.
- It is not a continent-making or drift mechanism. Moving the continents, making today's ocean floor and building the high peaks belong to DTAT (Section 5.2; Dead End DE-14 lists what was moved).

#### (old) 4. The mechanism: collapse of the Moho layer

##### (old) 4.1 Keels exist, and the collapse does not touch them
- Hasterok et al. (2022) gives 114 craton polygons covering 4.08×10⁷ km² (8% of Earth, 24% of continental-province area). At 150-250 km thick (Pearson et al. 2021) that is 6.1-10.2×10⁹ km³. *(v2 5.5; checked against dataset)*
- Seismic tomography and mantle xenoliths show cold, depleted peridotite roots 150-300+ km deep. *(v1 13.0; literature, not re-verified)*
- Mechanisms that remove keel (the drip and Moho peeling) are Dead End DE-1. Every mode below acts between the crust and the keel and leaves the keel in place.

##### (old) 4.2 How much subsidence is needed
With Pangea covering 41.3% of the Earth (2.105×10⁸ km²), mean elevation 200 m and the highest ground 610 m, covering the highest ground by 15 cubits (6.86 m) needs **0.91 km** of uniform subsidence with no released water (839-980 m for 100-300 m mean elevation), ocean floor fixed. *(v2 3.4; Section 16)*

Released water lowers that. **Only net water counts** (Section 35): water leaving rock under the ocean floor lets the floor settle and adds almost nothing. The net shallow supply is about **3×10⁷ km³** (continental groundwater 2.3×10⁷ km³, sourced, plus 0.5-1.6×10⁷ km³ net from oceanic serpentinite, assumed). With that:
| Net water | Share of Pangea that must be lowered | Largest drop (at the highest ground) | Uniform drop |
|-----------|--------------------------------------|---------------------------------------|--------------|
| none | 100% | 0.61 km | 0.91 km |
| 2.8-3.9×10⁷ km³ (net shallow) | **74-83%** | **0.50-0.53 km** | 0.78-0.82 km |
Pre-Flood heights are spread 0-610 m (mean about 200 m), an invented distribution (Section 35.2). **Working target: about 0.5 km at the highest ground, about 0.8 km if the drop is uniform.** Water vented from the Moho layer itself (mode S) is under land and counts in full, but carries a heat cost (O21).

##### (old) 4.3 Layer thickness each mode needs
Subsidence = thickness lost. A density increase d shrinks a layer by d/(1+d).
| Mode | Thickness lost | Layer that must convert, for 0.5 km | for 0.8 km | Available today (CRUST1.0) |
|------|----------------|-------------------------------------|------------|-----------------------------|
| G, 10% denser (garnet granulite) | 9.1% | 5.5 km | 8.8 km | craton lower crust median 12.5 km (8-15 km), 2.9-3.0 g/cm³ (Section 19); continental median 11.2 km (Section 34) |
| G, 15-20% denser (toward eclogite) | 13-17% | 3.0-3.8 km | 4.8-6.2 km | as above |
| S, serpentinite breakdown, water escapes | 23-25% | 2.0-2.2 km | 3.2-3.5 km | not shown to exist under cratons (O19) |
| X, scour | all that leaves | 0.5 km of layer leaves from under the land | 0.8 km | depends on a weak layer (S or hot G) |

##### (old) 4.4 Modes G and S: what each needs
**G (compression by densification).** Mafic lower crust becomes about 10% denser as garnet grows and plagioclase goes. It is dry, so it vents no water and carries no ocean heat problem. The garnet-granulite transition is wide (about 0.34-1.2 GPa at 1,100 °C; Section 34.8), and the craton Moho sits at a median 1.07 GPa (Section 19), so the pressure is in the right range; the eclogite boundary (about 1.9 GPa for basic rock) is **not needed** (DE-5). Needs: a mafic fraction of about half or more of the lower crust (34.9 suggests craton lower crust may be less mafic); a fluid to start the reaction (O17; dry granulite stays unreacted until fluid arrives, Holsnøy); a trigger (O4); a temperature the reaction can run at, not yet sourced as a curve (Section 37.2 step 4).

**S (fracture and dehydration).** A serpentinized layer at the crust base loses 23-25% of its solid volume when antigorite breaks down to forsterite + talc + water (Section 21.2). Subsidence happens only if the water leaves through cracks; if it stays, the layer swells 0-5%. Needs: the layer to exist (O19); a pre-Flood Moho below the antigorite limit (about 500-550 °C at 1.2 GPa in long runs, 570-625 °C in one-week runs) and a heat input to cross it (O20); an exit for the water; a way to shed the heat that the water carries (O21). Hydrogen and methane add at most about 2% (DE-9).

##### (old) 4.5 Mode X: scour (reopened, untested)
Section 21.1 dismissed sideways flow as "no net subsidence". That is true only if the material stays under the land. If weak Moho-layer material (serpentinite, or hot, partly reacted lower crust) is squeezed or sheared out from under the continents toward the margins and the ocean floor, the land drops by the thickness that leaves, and an ocean floor raised from below displaces water and raises sea level, which helps twice. Lateral flow of weak lower crust is documented on other timescales (lower-crustal channel flow), and the DTAT fixed-keel slip (DTAT Section 8) would shear this same layer. **Costs, all untested:** moving about 0.5-0.8 km of layer under 1.7×10⁸ km² of continent is about 10⁸ km³; doing it within the Flood needs a very low viscosity or a fractured, fluid-lubricated layer; the shear heat must stay deep (H3); where the material goes must match today's margins (P4). Status: **Unresolved, a candidate**. Old dismissal: DE-8.

##### (old) 4.6 Trigger and cascade (mode F)
A lower-crustal earthquake in cold, dry crust opens fluid pathways; the reaction starts; the layer shrinks, which keeps pathways open (porosity feedback) and loads the neighbouring crust; the next earthquake follows (Section 17.3, my synthesis from the cited findings). Lower-crustal rupture at 30-40 km is observed in cratonic Africa (Section 33), so the physics is available. Today's quiet cratons cannot test a Flood-time trigger (P10). Speed: the only measured analog is days to months of fluid flow through a decimetre-scale shear zone at about 820 °C (Section 17.8); the rate at 500-700 °C over a whole layer is unmeasured (K13).

##### (old) 4.7 Heat of the collapse
Crust sinking about 0.9 km releases about 1.5×10²⁶ J over all land (about 1.1 B; about 0.9 B for 0.8 km) at about 35 km depth, where conduction takes about 40 million years, so it passes H3 (Section 15.2). This heat is released in the deforming layer and is a candidate part of the heat that warms it (O20). For mode G it is at most about 30 K over the whole converting layer, and conduction cannot carry it to the next block within the Flood (Section 39).

##### (old) 4.8 What the collapse must leave today (P4, P10)
A layer at the crust base that is denser (G) or dehydrated (S) or thinner (X) where the collapse acted, with keels intact. Possible fingerprints: high-velocity lowermost crust (Fennoscandian Shield: Vp 7.3-7.4 km/s over more than 350 km, linked by its authors to 50-70% eclogitization; Section 15.1), reaction fronts or pseudotachylyte at Moho depth, magnetite left by serpentinite breakdown. CRUST1.0 densities are too uniform to test this (Section 36.3). Images: `images/01_collapse_overview`, `02_craton_vs_margin`, `03_cascade_loop`, `04_craton_moho_pressure` (image 02's "cold crust only" reading reflects the retired eclogite gate, DE-5).

#### (old) 5. Companion mechanisms

##### (old) 5.1 Released water (net, Section 35)
| Reservoir | Gross | Net to sea level | Status |
|-----------|-------|------------------|--------|
| Continental groundwater to 2 km (Gleeson et al. 2016) | 2.3×10⁷ km³ | 2.3×10⁷ km³ | sourced; a present-day (post-Flood) size |
| Ocean-sediment pore water (LaRowe et al. 2017: 8.46×10⁷ km³) | 6-8.5×10⁷ km³ | about 0 | sediment compacts and the basin gains the volume |
| Serpentinized oceanic lithosphere (my assumption) | 5×10⁷ km³ | 0.5-1.6×10⁷ km³ | assumed |
| Water vented from a continental Moho layer (mode S) | depends on the layer | full volume (it is under land) | heat-limited: about 6-9×10⁷ km³ fits B at 400-580 °C (Section 26.3) |
Each 10⁸ km³ of net water saves about 330 m of uniform subsidence. Deep (transition-zone) water is too hot (H5). The shallow-ocean pre-Flood case needs 78% of the ocean underground and is not used. Water sources whose space is not ocean basin are the open lever (Section 37.2 step 3).

##### (old) 5.2 Handoff to DTAT (note only)
CKDT stops once subsidence and destabilization are done. DTAT takes over: new ocean floor (H9, old O1), moving the blocks (H10, old O2), recession and lasting uplift (old O12), the ten highest peaks (old O13), and the province note that stretching provides (DE-2). CKDT hands DTAT a cause for the submergence and the possible crack lines in Section 22; the meeting points are in Section 23.

#### (old) 6. Energy and heat accounting for CKDT

| Process | Energy | Depth of dissipation | Result |
|---------|--------|----------------------|--------|
| Released shallow water (lift from 10 km) | 2.3×10²⁵ J (0.16 B) | water column | Passes if source ≲ 5 km |
| Collapse of the Moho layer (crust sinks 0.8-0.9 km) | about 1 B | about 35 km | Passes H3 |
| Mode S: water vented from the Moho at 400-700 °C, per 1.3×10⁸ km³ | 1.6-2.6 B (IAPWS-95, Section 27.2) | surface and atmosphere | **Fails H5 unless capped** at 6-9×10⁷ km³ (O21) |
| Mode X: shear heat of scour | not estimated | Moho | Open |
Motion and new ocean floor (old rows: basal drag ≥ 350 B, new floor 456 B) are DTAT's (DE-14).

#### (old) 7. Evidence check

##### (old) 7.1 Supports
- Keels exist and are large (4.1); cool xenolith geotherms say they are intact today. Consistent with P9 and with a collapse that leaves keels in place.
- The craton lower crust is thick enough for mode G (8-15 km, median 12.5 km) and at the right pressure for garnet granulite (median 1.07 GPa) (Section 19).
- Lower-crustal earthquakes at craton Moho depth are observed (Section 33).
- A metastable dry gabbro that converts quickly once breached by fluid is documented (Section 17.8, days to months at 820 °C).
- Energy released deep stays deep (Section 15.2).

##### (old) 7.2 Cuts against
- The net shallow water is only about 3×10⁷ km³, so most of the land must be lowered (Section 35).
- No source of fluid at 35-42 km is identified (O17).
- No serpentinized layer is known under cratons (O19).
- Vented Moho water exceeds the heat budget unless capped (O21).

##### (old) 7.3 The xenolith test (v1 13.6)
Cool, conductive xenolith geotherms show no recent catastrophic heating where sampled, and fine depth structure appears at Siberian, Slave and Kaapvaal cratons. Kaapvaal samples reach only 150-200 km against a keel base of 220-240 km. The "ancient" reading in those papers is deep-time (P1); only the temperatures and compositions are used. Under P9 this supports the model: keels are intact today. Whether a collapse at 35-42 km would leave a heating signal at keel depth is open.

#### (old) 9. Open problems register

| ID | Problem | Why it matters | Where |
|----|---------|----------------|-------|
| O4 | **Trigger and cascade.** Candidate: a lower-crustal earthquake that opens fluid pathways; the volume loss keeps them open and the stress change triggers the next block. The physics is observed (lower-crustal earthquakes at 30-40 km in cratonic Africa); no link to a reaction is shown | Without a trigger there is no cascade | Sections 17, 33 |
| O9 | **Net water.** Only about 3×10⁷ km³ of shallow water counts (groundwater sourced, serpentinite assumed). Water whose space is not ocean basin is needed to lower the burden | Sets how much land must drop (0.5 km at the highest ground, 0.8 km uniform) | Section 35 |
| O15 | **The collapse itself.** Modes G, S and X are each possible and none is shown. G needs a mafic lower crust that converts; S needs a layer that is not shown to exist; X needs a very weak layer and a place for the material to go | The model's only P9-compatible mechanism | Sections 4, 15-21, 34 |
| O16 | **Coverage of the margins.** Warm, stretched margins (18% of Pangea) have thinner lower crust. G may act there (it prefers hot crust), S probably not. Stretching would cover them but was withdrawn as a flood source (DE-2) | A global flood needs all land covered | Sections 16, 34 |
| O17 | **Fluid at the crust base (35-42 km).** G starts only when fluid arrives. S starts by heating, but needs water beforehand to make the serpentinite and then an exit for the water it releases, through cracks held open at near rock pressure. No source or path to the Moho is identified; the slab analog (fluid trapped under the Moho until it breaches) needs a slab | G cannot start or spread without it; S has no layer to break down and no drop if the water stays | Sections 17.3, 17.7 |
| O19 | **A serpentinized layer and an exit for its water** (mode S). Serpentinite forms where water meets mantle rock (forearcs, rifted margins), not known under cratons | Without it mode S has nothing to collapse | Section 21.4 |
| O20 | **Heat to start the reaction.** The pre-Flood Moho temperature is not measurable (P10). Mode S needs it below the antigorite limit and then raised across it; G needs enough heat for the reaction to run. Candidate source: the collapse's own released energy (4.7): for mode G at most about 30 K over the converting layer, about 300 K if it all lands in a tenth of it; it cannot reach the next block by conduction (39). For mode S the collapse pays for only about 23-48% of the dehydration heat (42). Counter-cost for S: dehydration absorbs heat (not yet sourced) | Without heat neither G nor S starts | Sections 21.2, 24.6, 37.2 |
| O21 | **Heat of water vented from the Moho** (mode S). Water leaving at 400-700 °C carries 1.6-2.6 B per 1.3×10⁸ km³; narrow cracks cool it by 0.08%; steam moves the heat to the atmosphere but does not remove it. Fix: cap Moho water at 6-9×10⁷ km³ and take more subsidence from the collapse. No cooler source found | Without it a deep-water flood overheats the ocean | Sections 26, 27, 32 |
| O11 | Post-Flood ice age (P8) and the 40-day rain | Not modelled; separate study (27.5) | v2 Phase 9 |
Moved to DTAT: O1, O2, O12, O13 (DE-14). Retired: O18 as an eclogite gate (DE-5). Removed with the drip: old O3, O5-O8, O10 (DE-1).

#### (old) 11. Follow-on phases

**The live next-steps list is Section 37.** Phases A (attributes, Section 14) and B (claims, Section 28) are done.

##### (old) Phase C: Rebuild the Python math files
One clean package with a shared `sphere.py`, one script per calculation, fixed seed (1656), unit tests, and a single `run_all.py`. Cover: heat budget (3.2), net water budget (4.2, 35), the layer thickness for each mode (4.3), the energy table (6), the vent-water heat (26-27). Scripts that only serve Dead Ends are not rebuilt (see `scripts/README.md`).

##### (old) Phase D: Resolve conflicting claims
Work through Section 8 row by row; state the evidence for both sides, pick one, record why.

##### (old) Phase E: Solve outstanding issues
In this order: O9 (net water), O15 with O17 and O20 (the collapse, its fluid and its heat), O4 (trigger), O16 (margins), O21 (vent heat), O11 (ice age). For each, propose a mechanism that passes H1-H6, H8 and H11, or say plainly that it fails.

#### (old) 12. Key numbers (cheat sheet)

| Item | Value |
|------|-------|
| Heat budget B | 1.4×10²⁶ J (40 °C ocean) |
| Cratons | 114 polygons, 4.08×10⁷ km² (24% of continental area) |
| Subsidence with no water | 0.91 km uniform; 0.61 km at the highest ground |
| Net shallow water | about 3×10⁷ km³ (gross 1.3×10⁸) |
| Subsidence with net water | 0.50-0.53 km at the highest ground over 74-83% of Pangea; 0.78-0.82 km uniform |
| Subsidence saved per 10⁸ km³ of net water | about 330 m (uniform) |
| Craton Moho: median depth, pressure | 39.0 km, 1.07 GPa (CRUST1.0; Section 19) |
| Craton lower crust: thickness, density | 8-15 km (median 12.5), 2.9-3.0 g/cm³ (Section 19) |
| Garnet-granulite transition (basic rock, 1,100 °C) | about 0.34-1.2 GPa, gradual (Section 34.8) |
| Mode G layer needed (10% denser) | 5.5 km for 0.5 km, 8.8 km for 0.8 km |
| Mode S: solid volume lost, water released, layer needed | 23-25%; 10.7 wt%; 2.0-3.5 km (Section 21.2) |
| Antigorite limit at 1.2 GPa | 500-550 °C (long runs); 570-625 °C (one-week runs) |
| Measured Moho temperatures (xenoliths, time of eruption) | below 400 °C (Siberia), 500-600 °C (Tanzania), above 650 °C (Mozambique Belt) (Section 24.6) |
| Heat in 1.3×10⁸ km³ of Moho water cooled to 40 °C (400 / 500 / 580 / 700 °C start) | 1.6 / 1.9 / 2.2 / 2.6 times B (Section 27.2) |
| Moho water that fits B | 6-9×10⁷ km³ (400-580 °C) |
| Collapse heat | about 1 B at about 35 km (passes H3) |
| Province-boundary reach (crack lines) | 89% of continental area within 250 km of a boundary (Section 22) |

#### (old) 13. Sources and provenance

- `Noah's Pangea v1/Theories.md` and `Model.md` (Phase 13, sections 13.0-13.8). Mixed provenance; some files are local and some mainstream-model-dependent.
- `Noah's Pangea v2/Model.md`, `data/`, `model/`, `sources/README.md` (S01-S23). Clean-room; raw data unmodified; Hasterok et al. 2022 provinces and cratons, ETOPO 2022, Mortimer et al. 2017, Hirth and Kohlstedt 2000.
- Literature named in v1 and v2 and not yet re-read in full: Pearson et al. 2021, Wang, Liu and Zhou 2022, Liu et al. 2022 (*Geology* 50:891), Jollands et al. 2017/2018, Gleeson et al. 2016, Bird 1978/1979.
- Numbers marked "my estimate" in v2 or "assumption" here are placeholders for Phase A.
- `scripts/`: the working scripts behind the images and the arithmetic in Sections 14-19 (see `scripts/README.md`). Phase C will replace them with a tested package.

#### (old) 37. Next steps and pending decisions (present this section when asked "what's next?")

Update this section whenever a step is done or a decision is made. The rest of the spec is the record; this section is the live list.

##### (old) 37.1 Decision taken: the thermal state at depth
Option **D constrained by A** is adopted. Each mode states the Moho temperature it needs, and only the measured xenolith values (Section 24.6) are compared with it, read as post-Flood or time-of-eruption values (P10). The steady-state maps are Dead End DE-6; **option B (steady state as a created condition) is the way to resurrect them**, and it is the owner's call if wanted. The options:
| Option | Assumes | Allows | Cost |
|---|---|---|---|
| A. Direct measurements only | Moho temperature is what the xenoliths show | Consistent with H3 | Known at three or four sites |
| B. Steady state as a created condition | The Earth was created in a steady thermal state | Restores DE-6 | A new premise about created appearance of age; may sit awkwardly with P3; H3 stays inconsistent with the equilibrium it assumes |
| C. A young, non-steady profile | An initial profile plus 6,000 years of conduction | A real thermal model | The initial profile is unknown |
| **D. Moho temperature as a requirement (adopted, with A)** | Each mode states the temperature it needs | Uses only checkable data; sets no premise | Gives requirements, not predictions |

##### (old) 37.2 Steps, in order
1. **Heat and trigger of the cascade (O20, O4).** Done so far: mode G's own collapse warms its converting layer by at most about 30 K (Section 39); mode S's collapse releases only about a third of the heat its dehydration absorbs, so it cannot spread on its own heat (Section 42); the toy cascade (Section 40); the push on a neighbour, about 100 MPa, weak for forcing the reaction, possibly strong for cracking (Section 41).
   - **Shear zones, mode G, checked (Section 44):** concentration does not raise the useful warming. Heating a tenth of the layer to about 300 K serves only that tenth (about 0.05 km of drop). Over the whole layer it stays about 30 K.
   - **Next for mode G, fluid (O17):** the fluid has to reach rock about every 1 m or closer within 150 days. Pressure-driven flow can (Section 45), if open hairline cracks run through the layer. Still open: whether such cracks form and stay open, porosity feedback (not computed), and a source for 3×10⁶-3×10⁷ km³ of water at 35-42 km. Water sealed below the layer since before the Flood is not adopted (DE-16), so O17 has no source.
   - **Next for O4:** what load cracks a primed block and lets fluid in, the free-surface correction to Section 41, and what could nudge all of Pangea at once.
   - **Magma plus snap (O4, O20), heat half checked (Section 43):** for mode S the magma sheet is about 0.3 km (0.16-0.5 km), and its lift leaves only about 0.19 km of the 0.5 km drop; a 0.5 km net drop needs about 5.8 km of serpentinite, and in the high-heat case none is enough. Still open: the snap half (an earthquake cracking primed rock, Section 41), the same check for mode G (which needs warming, not dehydration heat), and the source of the magma (P3).
2. **Water not under the ocean floor (O9, Section 35.6):** deeper continental pore and fracture water, hydrous minerals in continental crust, the Moho water of mode S within its heat cap, and raising sea level by displacing water (a sea floor raised from below by mode X). Look for a global inventory of oceanic-crust water and read LaRowe et al. 2017.
3. **Mode X (scour), first pass:** the viscosity or fracture state needed to move about 10⁸ km³ of Moho-layer material out from under the land within the Flood, its shear heat (H3), and where it would have to go (today's margins, P4). Link to DTAT's fixed-keel slip.
4. **Mode G:** source the garnet-granulite transition for gabbro as a curve at 500-900 °C, and the mafic fraction of craton lower crust (Sections 34.7-34.9).
5. **DE-2 review (margins, O16):** decide whether stretching comes back as the margin flood source, at its stated cost of 60-147 m more for the interior. Owner's decision.
6. **Look for a collapse fingerprint** in cratons today (searched for modes S and G, not found under undisturbed Kaapvaal, Sections 47-48): high-velocity or dense lowermost crust, reaction fronts or pseudotachylyte at Moho depth, magnetite from serpentinite breakdown, fractures along province boundaries (Sections 4.8, 22, 33).
7. **Check DTAT Section 12** and its Moho-temperature item against DE-6 (DTAT file, not edited so far), and DTAT's acceptance of the items in DE-14.
8. **Phases C, D and E as in Section 11.**
9. **Section 1 decision:** when steps 1-4 are done, state whether CKDT is a full answer (a mechanism shown to cover the land) or a partial one (flood geometry and heat analysis with candidate mechanisms).
Dropped as Dead Ends, do not reopen without meeting their resurrect condition: the eclogite boundary at 500-600 °C (DE-5), the Matsuishi OCR (DE-9). Chlorite and brucite limits for a cooler water source matter only under O21, if mode S is pursued.

##### (old) 37.3 Where the model stands (one line each)
- One family of mechanism is left that satisfies P9: collapse of the Moho layer, by densification (G), dehydration through fractures (S) or scour (X), triggered by lower-crustal fracture (F). None is shown. Seismic results under undisturbed Kaapvaal show no leftover of modes G or S there (Section 48).
- Net shallow water is about 3×10⁷ km³, so about 0.5 km of drop is needed at the highest ground over 74-83% of Pangea (0.8 km uniform).
- Mode G is the leading mode: the craton lower crust is thick enough and at the right pressure; it needs a mafic lower crust, a fluid and a trigger. It vents no water, so it carries no ocean heat problem.
- The thermal state at depth is set by requirement (option D with A); the steady-state maps are Dead End DE-6.
