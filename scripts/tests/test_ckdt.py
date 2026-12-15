"""Run from the scripts folder: python -m unittest discover -s tests -t ."""
import unittest

import ledger
from ckdt import constants as c
from ckdt import cascade, flow, heat, stress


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
        self.assertLess(flow.serpentinite_holding(0.03), 600)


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


class DehydrationTests(unittest.TestCase):
    def test_collapse_heat_falls_short_across_the_range(self):
        for latent in heat.DEHYDRATION:
            self.assertLess(heat.collapse_share_of_sink(500, latent), 0.6)

    def test_share_hardly_depends_on_drop(self):
        self.assertAlmostEqual(heat.collapse_share_of_sink(500), heat.collapse_share_of_sink(900), delta=0.02)


class MagmaTests(unittest.TestCase):
    def test_sheet_supplies_exactly_the_missing_heat(self):
        sheet = heat.magma_sheet(500)
        given = heat.RHO_MAGMA * sheet * heat.magma_heat_per_kg()
        self.assertAlmostEqual(given / heat.missing_heat(500), 1.0)

    def test_central_sheet_is_about_300_m(self):
        self.assertTrue(250 < heat.magma_sheet(500) < 350)

    def test_gross_drop_leaves_the_target(self):
        gross = heat.gross_drop_for(500)
        self.assertAlmostEqual(heat.net_drop(gross), 500, places=3)

    def test_high_heat_case_never_nets_the_drop(self):
        self.assertIsNone(heat.gross_drop_for(500, heat.DEHYDRATION[2]))


class LedgerTests(unittest.TestCase):
    def test_covers_the_eight_problems(self):
        self.assertEqual({r["problem"] for r in ledger.load()},
                         {"O4", "O9", "O15", "O16", "O17", "O19", "O20", "O21"})

    def test_rows_are_complete(self):
        verdicts = {"Supported", "Unsupported", "Contradicted", "Unresolved"}
        keys = {"mode", "item", "problem", "verdict", "need", "supply", "gap", "lever", "source"}
        for row in ledger.load():
            self.assertEqual(set(row), keys)
            self.assertIn(row["verdict"], verdicts)


if __name__ == "__main__":
    unittest.main()
