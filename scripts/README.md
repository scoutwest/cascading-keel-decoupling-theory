# Scripts

Scripts that produce the images and the numbers quoted in `Cascading Keel Decoupling Theory (CKDT).md`. Shared, tested code is in `ckdt/`.

| Script | Produces | Inputs |
|--------|----------|--------|
| `simplest_model.py` | **The Section 49 numbers, the current model:** water in hornblende, net density gain, heat, land that needs no drop, scour, cascade, self-levelling | none |
| `section_arithmetic.py` | The tables in Sections 14-18 (McKenzie subsidence, water sea-level equivalents, layer thickness, the Section 16 budgets, the Arrhenius scaling, pressure at depth) | none |
| `craton_moho_stats.py` | The Section 19 statistics (craton Moho depth and pressure, lower-crust thickness) | CRUST1.0 and the Hasterok craton polygons |
| `flood_fraction_needed.py` | The Section 34.3 share of Pangea that must be lowered, by released water | none |
| `water_net_effect.py` | The Section 35 net sea-level effect of the shallow water reservoirs and the flood geometry with net water | none |
| `post_flood_drift.py` | The Section 50.6 check of drift after the Flood against ocean-floor heat flow | v2's heat-flow table |
| `moho_temperature_map.py` | The Section 49.4, 51.1 and 52.1 shares of crust hot enough at its base | `data/moho_temperature/`; Hasterok craton polygons; needs `h5py`, `pyshp`, `shapely` |
| `sea_load_cascade.py` | The Section 51.2 cascade with the sea's weight, and the Section 51.3 lower-hills table | none |
| `cool_route.py` | The Section 52.1 run-length scaling and the Section 52.2 wet-rock densities; needs `scipy` | none (values from Ernst & Liu 1998 are in the script) |
| `edge_push.py` | The Section 52.3 push with the land surface included, and the cascade with many starts | none |
| `same_rock_density.py` | The Section 53.1 density of one rock before and after, and the layer it implies | none (values from Kono et al. 2009 are in the script) |
| `crack_spacing.py` | The Section 53.3 crack spacing, time and energy, and the Fiordland densities | none (values from Daczko et al. 2001 are in the script) |
| `hot_layer.py` | Section 60.1, 60.3: drop, density gain and number of starts if only hot land sinks | none |
| `hot_crust_thickness.py` | Section 60.2: thickness of the lower crust under hot land | CRUST1.0 and `data/moho_temperature/`; needs `h5py` |
| `crust_conductivity.py` | Section 63: is the lower crust conductive enough to be hot mafic rock? | CRUST1.0, craton polygons, `data/conductivity/`, `data/moho_temperature/`; needs `h5py`, `pyshp`, `shapely` |
| `cool_wet_route.py` | Section 69: density gain, speed and drop of wet mafic rock where the crust base is cool | CRUST1.0 and `data/moho_temperature/`; needs `h5py`, `scipy` |
| `common_push.py` | Section 70: one push felt everywhere instead of many starts (about 10 s) | none |
| `quick_checks.py` | Section 71: water dome, deep mantle boundary, hot land and height, stromatolite growth, land heights | CRUST1.0, `data/moho_temperature/`, v2's ETOPO 2022 grid; needs `h5py`, `scipy` |
| `chip_blockers.py` | Sections 72-75: water as the clock, how much right rock is needed, the wet route under strain, and which faults a collapse pushes (about 30 s) | CRUST1.0 and `data/moho_temperature/`; needs `h5py`, `scipy` |
| `crack_depth.py` | Section 77: how deep cracks beside a sinking block go, and whether water can follow (about 15 s) | none |
| `volcano_chain.py` | Section 67: heat of garnet growth, crack widths and magma in the cracks | none |
| `missouri_stack.py` | Section 68: layers over the Missouri hills against the sea's rise | none (USGS thicknesses are in the script) |
| `self_breaking.py` | Section 65: energy and load of rock that weakens as it changes | none (values from Incel et al. 2019 are in the script) |
| `erosion_route.py` | Section 66: hills cut down into the sunken hot land | none |
| `draining.py` | Section 64: supervolcano heat, and melt drained from under the cooler land | none |
| `cooling_time.py` | Section 62: how long a hot lower crust takes to cool | none |
| `cooler_land_routes.py` | Section 61: other routes for the cooler land, and water in crystalline rock | CRUST1.0 for the last line only |
| `hot_only.py` | Section 56: land left dry if only the hot land sinks, and the water or sea-floor rise needed to cover it | none (heights are invented, Section 35) |
| `jijal_heat.py` | Section 55: how far short of about 800 °C ordinary crust is, and the magma needed to make it up | none (shares are copied from `moho_temperature_map.py`) |
| `shear_route.py` | Section 54: faults needed to shatter the layer, and the force needed to shear it | none (flow law from Rybacki & Dresen 2000 is in the script) |
| `partial_drop.py` | The Section 53.2 share of the drop that cracks the next block, and how far apart the starts may be (about 30 s) | none |
| `draw_01_collapse_overview.py` | `images/01_collapse_overview` (.png, .svg) | none |
| `draw_02_high_ground_sinks_most.py` | `images/02_high_ground_sinks_most` (Section 49.6) | none |
| `draw_03_cascade_loop.py` | `images/03_cascade_loop` | none |
| `draw_04_temperature_test.py` | `images/04_temperature_test` (Sections 19, 24.6, 49) | none |

## Requirements ledger and shared code (Section 39)

| File | What it is |
|------|------------|
| `ledger.json` | Each mode's needs, supply, gap and lever, by open problem |
| `ledger.py` | Prints the ledger and the mode G heat tables (`python ledger.py [G\|O-number]`); no inputs needed |
| `cascade.py` | The Section 40 toy cascade sweeps (O4); the model is in `ckdt/cascade.py`; needs `numpy` |
| `ckdt/stress.py` | The Section 41 stress passed to a neighbouring block (O4) |
| `ckdt/heat.py` | Mode G's own heat (Section 39) |
| `ckdt/selfwater.py`, `ckdt/flood.py` | Water held in the rock, and flood geometry (Section 49) |
| `ckdt/` | Shared constants and calculations |
| `tests/` | `python -m unittest discover -s tests -t .` from `scripts/` |

## Dead-end scripts (`dead_ends/`)

These serve ideas in `CKDT Dead Ends.md`. They still run, so a result can be reproduced or an idea revived. `dead_ends/ledger_modes_s_x.json` is the ledger as it stood with modes S and X; `ckdt/mode_s.py` holds the shared mode S code.

| Script | Produces | Inputs |
|--------|----------|--------|
| `serpentinite_volume.py` | The Section 21 volume arithmetic for serpentinite breakdown | none |
| `gas_volume.py` | The Section 21.3 upper bound on hydrogen volume in serpentinite | none |
| `craton_geotherm.py` | The Section 24 Moho temperature sweep (conductive geotherm; heat production and conductivity assumed) | none |
| `craton_geotherm_measured.py` | The Section 24.7 forward and inverse geotherm with the measured xenolith values | none |
| `craton_selection.py` | The Section 25 craton selection test (Moho temperature against surface heat flow, window against the antigorite limit) | CRUST1.0 and the Hasterok craton polygons |
| `craton_heatflow.py` | The Section 29 craton heat-flow sampling and Moho-temperature window | CRUST1.0, Hasterok craton polygons, and the Lucazeau 2019 grid `HFgrid14.csv` (`data/heatflow/` in this repository's folder; override with `HEATFLOW_GRID`) |
| `craton_heatflow_points.py` | The Section 30 comparison of NGHF point heat flow, the grid and the xenolith sites, and the Moho temperature spread | Hasterok craton polygons; `data/heatflow/NGHF.csv` and `HFgrid14.csv` |
| `craton_table.py` | The Section 31 per-craton Moho temperature table and window classes | Hasterok craton polygons, CRUST1.0, `data/heatflow/` |
| `coverage_modes.py` | The Section 34 coverage of the serpentinite-window and garnet-granulite modes over continental crust (set `HEAT_PRODUCTION=0.8,0.9,1.0` for the second run) | CRUST1.0 and `data/heatflow/` |
| `vent_water_heat.py` | The Section 26 heat carried by vented water against the heat budget | none |
| `free_water_layer.py` | The Section 27.1 free-water-layer checks (buoyant crack height, ascent time, density-inversion time) | none |
| `vent_steam.py` | The Section 27.2-27.3 steam-state and heat calculation (IAPWS-95) | needs `iapws` (`pip install iapws`) |
| `province_suture_distance.py` | The Section 22 distances from continental crust to province boundaries (`python province_suture_distance.py strict` for different-type boundaries only) | Hasterok provinces (`global_gprv.shp`); needs `scipy` too |
| `spread_route.py` | Sections 57, 58: stretch, spring-back, refilling, fault spacing and push if the land spreads outward | none |
| `ocean_side.py` | Section 59: cost of moving the ocean floor aside, against that push | none |
| `post_flood_cooling.py` | DE-26: ways a hot lower crust might have cooled since the Flood | none |
| `draw_05_spreading_land.py` | `images/dead_ends/05_spreading_land` | none |
| `draw_02_craton_vs_margin.py` | `images/dead_ends/02_craton_vs_margin` | none |
| `draw_04_craton_moho_pressure.py` | `images/dead_ends/04_craton_moho_pressure` | CRUST1.0 and the Hasterok craton polygons |

**Dead End for each:** geotherm, heat-flow, craton table and selection scripts: DE-6, DE-7. `coverage_modes.py`: DE-6. `gas_volume.py`: DE-9. `free_water_layer.py`: DE-10. `province_suture_distance.py`: DE-11. `serpentinite_volume.py`, `vent_water_heat.py`, `vent_steam.py`: DE-17. `spread_route.py`, `ocean_side.py`, `draw_05`: DE-20. `post_flood_cooling.py`: DE-26. `draw_02`, `draw_04`: DE-5 (images in `images/dead_ends/`). In `section_arithmetic.py`, the Arrhenius part is DE-4.

## Running

```
python section_arithmetic.py
python draw_01_collapse_overview.py        # writes into ../images
python craton_moho_stats.py                # prints the Section 19 statistics
```

Needs Python 3 with `numpy` and `matplotlib`. The two data scripts also need `pyshp` (`pip install pyshp`) and `shapely`.

## Data the data scripts need

The data are not in this repository. The scripts look for them in the folder that holds this repository's folder (override with the `FLOOD_MODELS_ROOT` environment variable):

- `Noah's Pangea v1/data/reference/crust1/crust1.bnds` and `crust1.rho` (CRUST1.0, Laske et al., 1°x1° grid; nine layers per cell).
- `Noah's Pangea v2/data/hasterok_2022/cratons.shp` (and its companion files): the 114 craton polygons of Hasterok et al. (2022).

## Notes

- Moho depth is the surface elevation minus the top-of-mantle boundary (the last CRUST1.0 column); pressure at the Moho is the sum of layer density x g x thickness. Statistics are area-weighted by the cosine of latitude over the 5,709 cells that fall inside the craton polygons (8.0% of the sphere).
- Inputs marked as assumptions in the scripts (densities, cubit length, ocean volume) are placeholders recorded in Section 14 of the model.
- The images regenerate to identical PNGs. The SVGs differ only in embedded metadata (date and identifiers).

`data/moho_temperature/Moho_Temperature.r0.0-n4c.nc` (git-ignored): Schutt, Lowry & Buehler 2018, doi:10.1130/G39507.1, from https://data.earthscope.org/archive/seismology/products/emc/netcdf/.

`data/` (git-ignored, not in the repository) also holds the Lucazeau (2019) supplement files for `craton_heatflow.py`: `2019gc008389-sup-0003-data_set_si-s01.zip` (grid `HFgrid14.csv`), `-sup-0004-...-s02.zip` (point data `NGHF.csv`) and the figure PDF. Source: doi:10.1029/2019GC008389, Supporting Information.

`data/conductivity/CONUS-MT-2026.r0.2-n4c.nc` and `CONUS-MT-2023.r0.0-n4c.nc` (git-ignored): from https://data.earthscope.org/archive/seismology/products/emc/netcdf/.
