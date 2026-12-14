"""Run from the scripts folder: python -m unittest discover -s tests -t ."""
import unittest

import ledger
from ckdt import constants as c
from ckdt import cascade, heat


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
