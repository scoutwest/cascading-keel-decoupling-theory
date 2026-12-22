"""Run from the scripts folder: python -m unittest discover -s tests -t ."""
import unittest

import numpy as np

import cool_route
import ledger
from ckdt import constants as c
from ckdt import cascade, flood, flow, heat, mode_s, selfwater, stress


class HeatTests(unittest.TestCase):
    def test_layer_thickness_matches_section_4_3(self):
        self.assertAlmostEqual(heat.converting_thickness(500, 0.10), 5500)
        self.assertAlmostEqual(heat.converting_thickness(800, 0.10), 8800)

    def test_energy_balance(self):
        layer = heat.converting_thickness(500, 0.10)
        stored = c.RHO_LOWER * layer * c.CP_ROCK * heat.temperature_rise(500, 0.10)
        self.assertAlmostEqual(stored / heat.energy_per_area(500, layer), 1.0)

    def test_concentrating_the_heat_scales_inversely(self):
        self.assertAlmostEqual(heat.temperature_rise(500, 0.10, 0.1),
                               10 * heat.temperature_rise(500, 0.10))

    def test_conduction_length(self):
        self.assertAlmostEqual(heat.conduction_length(c.FLOOD_SECONDS), 3.6, places=1)


    def test_fluid_reach_in_the_flood(self):
        self.assertAlmostEqual(heat.diffusion_reach(2e-8, c.FLOOD_SECONDS), 0.51, places=2)
        self.assertLess(heat.diffusion_reach(1e-12, c.FLOOD_SECONDS), 0.005)


class FlowTests(unittest.TestCase):
    def test_reach_and_permeability_are_inverses(self):
        k = flow.permeability_needed(0.5, 0.006)
        self.assertAlmostEqual(flow.reach(k, 0.006), 0.5)

    def test_main_cracks_need_more_than_the_crust_curves_but_only_hairlines(self):
        k = flow.permeability_needed(5500, 0.006)
        self.assertGreater(k, 100 * flow.crust_permeability(39, disturbed=True))
        self.assertLess(flow.crack_width(k, 100), 1e-3)


    def test_intact_seal_lasts_until_the_flood(self):
        years = 1656 * 3.156e7
        self.assertLess(flow.reach(2e-22, 0.006, seconds=years), 100)

    def test_water_store_is_thinner_than_the_mode_s_layer(self):
        self.assertLess(mode_s.serpentinite_holding(0.03), 600)


class CascadeTests(unittest.TestCase):
    def test_blocks_that_are_not_ready_never_fall(self):
        cover, _ = cascade.run(0.5, push=1.0, nudge=1.0, starters=0, size=50)
        self.assertAlmostEqual(cover, 0.5, delta=0.03)

    def test_no_push_and_no_nudge_stops_at_the_starters(self):
        cover, history = cascade.run(1.0, push=0.0, starters=3, size=20)
        self.assertEqual(history, [3])
        self.assertAlmostEqual(cover, 3 / 400)

    def test_history_adds_up_to_coverage(self):
        cover, history = cascade.run(0.95, push=0.5, size=50)
        self.assertEqual(sum(history), round(cover * 2500))


class StressTests(unittest.TestCase):
    def test_average_matches_numerical_integral(self):
        n, edge, width = 100000, 5.5e3, 72e3
        total = sum(stress.push_at(edge + (width - edge) * (i + 0.5) / n, 500, width) for i in range(n))
        self.assertAlmostEqual(total / n / stress.push_average(500, width, edge), 1.0, places=5)

    def test_push_fades_with_distance(self):
        near, far = stress.push_at(18e3, 500, 72e3), stress.push_at(36e3, 500, 72e3)
        self.assertGreater(near, far)
        self.assertGreater(far, 0)


    def test_land_surface_carries_no_load(self):
        x = np.array([-60e3, -20e3, 10e3, 50e3])
        _, normal = stress.pressure_with_surface(x, 500, 144e3, z=1500.0)
        self.assertLess(np.abs(normal).max(), 3e6)

    def test_surface_changes_the_72_km_push_little_but_the_edge_feels_far_more(self):
        whole, near = np.linspace(5.5e3, 72e3, 100), np.linspace(5.5e3, 20e3, 60)
        mean = stress.pressure_with_surface(whole, 500, 72e3)[0].mean()
        self.assertAlmostEqual(mean / 1e6, 100, delta=5)
        self.assertGreater(stress.pressure_with_surface(near, 500, 72e3)[0].mean(), 2.5 * mean)


class CoolRouteTests(unittest.TestCase):
    def test_flood_window_reaches_about_575_c(self):
        self.assertAlmostEqual(cool_route.temperature_for(150), 575, delta=5)
        self.assertAlmostEqual(cool_route.days_at(cool_route.temperature_for(150)), 150, places=6)

    def test_wet_rock_gains_too_little_at_moho_pressure(self):
        start = cool_route.mix(0.8)[1]
        self.assertLess(cool_route.mix(1.0)[1] / start - 1, 0.03)
        self.assertLess(cool_route.mix(1.4)[1] / start - 1, 0.07)


class DehydrationTests(unittest.TestCase):
    def test_collapse_heat_falls_short_across_the_range(self):
        for latent in mode_s.DEHYDRATION:
            self.assertLess(mode_s.collapse_share_of_sink(500, latent), 0.6)

    def test_share_hardly_depends_on_drop(self):
        self.assertAlmostEqual(mode_s.collapse_share_of_sink(500), mode_s.collapse_share_of_sink(900), delta=0.02)


class MagmaTests(unittest.TestCase):
    def test_sheet_supplies_exactly_the_missing_heat(self):
        sheet = mode_s.magma_sheet(500)
        given = mode_s.RHO_MAGMA * sheet * mode_s.magma_heat_per_kg()
        self.assertAlmostEqual(given / mode_s.missing_heat(500), 1.0)

    def test_central_sheet_is_about_300_m(self):
        self.assertTrue(250 < mode_s.magma_sheet(500) < 350)

    def test_gross_drop_leaves_the_target(self):
        gross = mode_s.gross_drop_for(500)
        self.assertAlmostEqual(mode_s.net_drop(gross), 500, places=3)

    def test_high_heat_case_never_nets_the_drop(self):
        self.assertIsNone(mode_s.gross_drop_for(500, mode_s.DEHYDRATION[2]))


class SelfWaterTests(unittest.TestCase):
    def test_five_percent_hornblende_fills_the_pores(self):
        self.assertAlmostEqual(selfwater.hornblende_to_fill(0.003), 0.05)

    def test_melt_eats_into_the_density_gain(self):
        gains = [selfwater.net_density_gain(h, 3270) for h in (0.0, 0.1, 0.3)]
        self.assertAlmostEqual(gains[0], 3270 / selfwater.RHO_START - 1)
        self.assertEqual(gains, sorted(gains, reverse=True))

    def test_melting_is_paid_for_at_ten_percent_but_not_at_forty(self):
        def spare(h):
            gain = selfwater.net_density_gain(h, 3270)
            return heat.temperature_rise(500, gain) - selfwater.melting_cost(h)
        self.assertGreater(spare(0.1), 0)
        self.assertLess(spare(0.4), 0)

    def test_deep_rock_keeps_its_flood_temperature(self):
        self.assertLess(selfwater.heat_memory(4370), 500)


class FloodTests(unittest.TestCase):
    def test_uniform_drop_matches_section_4_2(self):
        self.assertAlmostEqual(flood.uniform_drop(0), 910, delta=1)

    def test_low_ground_share_matches_section_35(self):
        h = flood.heights()
        self.assertAlmostEqual((h > flood.cap(h, 3.9e7)).mean(), 0.74, delta=0.01)
        self.assertAlmostEqual((h > flood.cap(h, 2.8e7)).mean(), 0.83, delta=0.01)

    def test_water_is_conserved_when_rock_moves_under_the_sea_floor(self):
        drop = flood.uniform_drop(3e7, to_sea_floor=True)
        floor_rise = flood.F * drop / (1 - flood.F)
        sea = 3e7 / flood.A_EARTH * 1000 + flood.F * (200 - drop) + (1 - flood.F) * floor_rise
        self.assertAlmostEqual(sea, flood.HMAX - drop + flood.CUBITS)

    def test_high_ground_is_just_covered_by_self_levelling(self):
        slope, low, high, sea = flood.self_levelling(0.10, 3.35e7)
        top = flood.HMAX - 0.10 / 1.10 * high * 1000
        self.assertAlmostEqual(top + flood.CUBITS, sea)

    def test_sea_load_is_about_one_megapascal_per_100_m(self):
        self.assertAlmostEqual(flood.water_load(100), 1.0, delta=0.01)

    def test_lower_hills_need_a_smaller_drop(self):
        h = flood.heights()
        self.assertLess(400 - flood.cap(h * 400 / flood.HMAX, 3.35e7), flood.HMAX - flood.cap(h, 3.35e7))

    def test_scour_needs_rock_far_runnier_than_any_measured(self):
        self.assertLess(flood.scour_viscosity(475) * 1e5, 1e16)


class LedgerTests(unittest.TestCase):
    def test_covers_the_open_problems(self):
        self.assertEqual({r["problem"] for r in ledger.load()},
                         {"O4", "O9", "O15", "O16", "O20"})

    def test_rows_are_complete(self):
        verdicts = {"Supported", "Unsupported", "Contradicted", "Unresolved"}
        keys = {"mode", "item", "problem", "verdict", "need", "supply", "gap", "lever", "source"}
        for row in ledger.load():
            self.assertEqual(set(row), keys)
            self.assertIn(row["verdict"], verdicts)


if __name__ == "__main__":
    unittest.main()
