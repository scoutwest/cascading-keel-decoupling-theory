"""Run from the scripts folder: python -m unittest discover -s tests -t ."""
import os
import sys
import unittest

import numpy as np

sys.path.insert(1, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dead_ends"))

import chip_blockers
import common_push
import cool_route
import cool_wet_route
import cooler_land_routes
import cooling_time
import crack_depth
import crack_spacing
import crust_conductivity
import draining
import erosion_route
import hot_layer
import hot_only
import missouri_stack
import post_flood_cooling
import quick_checks
import volcano_chain
import jijal_heat
import ledger
import ocean_side
import same_rock_density
import self_breaking
import shear_route
import spread_route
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


class TimedCascadeTests(unittest.TestCase):
    OPTIONS = dict(react_days=30, size=80)

    def test_partial_drop_never_does_worse_than_waiting(self):
        wait = cascade.run_timed(0.85, 0.77, 100, full_drop=True, **self.OPTIONS)[0]
        self.assertGreater(cascade.run_timed(0.85, 0.77, 100, **self.OPTIONS)[0], wait)

    def test_given_time_it_ends_where_the_untimed_toy_does(self):
        timed = cascade.run_timed(0.95, 0.8, 5, react_days=2, limit=600, size=50)[0]
        self.assertAlmostEqual(timed, cascade.run(0.95, 0.8, starters=5, size=50)[0])


class CrackSpacingTests(unittest.TestCase):
    def test_zone_reach_and_time(self):
        self.assertAlmostEqual(crack_spacing.reach(), 0.018)
        self.assertLess(selfwater.grain_reach(), crack_spacing.reach())

    def test_closer_cracks_cost_more_but_far_less_than_the_collapse_gives(self):
        self.assertGreater(crack_spacing.crack_cost(.007, 100), crack_spacing.crack_cost(.036, 100))
        layer = heat.converting_thickness(500, 0.06)
        self.assertLess(crack_spacing.crack_cost(.007, 1000), 0.01 * heat.energy_per_area(500, layer) / layer)


class SpreadRouteTests(unittest.TestCase):
    def test_drop_covers_the_highest_hill(self):
        # Rock that leaves the land displaces sea water, so the sea level is water added plus the mean land height.
        sea = spread_route.WATER / flood.A_EARTH * 1000 + flood.F * spread_route.MEAN
        self.assertAlmostEqual(flood.HMAX - spread_route.drop_needed() + flood.CUBITS, sea, places=6)

    def test_elastic_thinning_balances(self):
        for n, love in spread_route.LOVE.items():
            t = spread_route.elastic_thinning(n)
            load = spread_route.RHO * t - spread_route.RHO_W * (flood.HMAX + flood.CUBITS - spread_route.MEAN)
            back = 3 * love / (2 * n + 1) * load / spread_route.RHO_EARTH
            self.assertAlmostEqual(t - back, spread_route.drop_needed(), places=6)

    def test_push_is_near_zero_for_equal_columns_and_grows_with_depth(self):
        self.assertLess(spread_route.push(2500), spread_route.push(4500))
        self.assertGreater(spread_route.push(2500), 0)

    def test_unmoved_craton_is_covered_up_to_the_raft_height(self):
        h = flood.heights()
        raft = spread_route.raft_height(mean=h.mean())
        z = np.where(h < raft, h, h - 700)      # low land stays, the rest sinks; its rock takes up sea room
        lost = flood.PANGEA * (h - z).mean() / 1000
        sea = flood.sea_level(z, spread_route.WATER + lost)
        self.assertAlmostEqual(sea - flood.CUBITS, raft, places=1)

    def test_soft_mantle_spoils_it_and_measured_mantle_does_not(self):
        self.assertGreater(spread_route.returned(1e18, 150), 0.4)
        self.assertLess(spread_route.returned(8e18, 150), 0.1)


class OceanSideTests(unittest.TestCase):
    def test_no_friction_costs_nothing_and_more_friction_costs_more(self):
        self.assertAlmostEqual(ocean_side.shorten(0) + ocean_side.stretch_cost(0), 0)
        self.assertGreater(ocean_side.shorten(.2), ocean_side.shorten(.08))

    def test_push_cannot_pay_even_on_the_weakest_measured_fault(self):
        cost = ocean_side.shorten(ocean_side.WEAKEST) + ocean_side.stretch_cost(ocean_side.WEAKEST)
        self.assertGreater(cost, 4 * spread_route.push(4500))
        self.assertLess(ocean_side.friction_allowed(spread_route.push(4500)), .02)


class HotLayerTests(unittest.TestCase):
    def test_drop_just_covers_the_highest_hot_hill(self):
        shape = hot_layer.SHAPES[0]
        d = hot_layer.drop_for_hot(.12, shape)
        h = flood.heights(*shape, n=20000)
        sea = flood.sea_level(hot_only.surface(h, .12, False, d), hot_only.WATER)
        self.assertAlmostEqual(flood.HMAX - d + flood.CUBITS, sea, places=2)

    def test_measured_gain_is_enough_for_hot_land_and_not_for_all_land(self):
        need = hot_layer.gain_needed(hot_layer.drop_for_hot(.12, hot_layer.SHAPES[0]))
        self.assertLess(need, same_rock_density.AFTER / same_rock_density.BEFORE - 1)
        self.assertGreater(same_rock_density.layers(.06)[1], same_rock_density.MEDIAN_LAYER)


class CoolerLandTests(unittest.TestCase):
    def test_closing_pores_covers_the_highest_hill(self):
        d = cooler_land_routes.pore_drop()
        sea = hot_only.WATER / flood.A_EARTH * 1000 + flood.F * cooler_land_routes.MEAN     # water squeezed out replaces the land's lost height
        self.assertAlmostEqual(flood.HMAX - d + flood.CUBITS, sea, places=6)


class CoolingTests(unittest.TestCase):
    def test_slab_cooling_limits(self):
        self.assertAlmostEqual(cooling_time.middle(1e4, 1e9), cooling_time.SIDES, places=3)
        self.assertGreater(cooling_time.middle(1e4, cooling_time.SINCE_FLOOD), 849)
        self.assertAlmostEqual(cooling_time.years_to_cool(1e4) / cooling_time.years_to_cool(5e3), 4, places=3)


class ConductivityTests(unittest.TestCase):
    def test_heat_iron_and_melt_all_raise_conductivity(self):
        self.assertGreater(crust_conductivity.log_sigma(800, 8.6), crust_conductivity.log_sigma(700, 8.6))
        self.assertGreater(crust_conductivity.log_sigma(700, 10), crust_conductivity.log_sigma(700, 8))
        self.assertGreater(crust_conductivity.with_melt(.05), crust_conductivity.with_melt(.01))


class DrainingTests(unittest.TestCase):
    def test_draining_only_as_needed_covers_all_land_and_moves_far_less(self):
        shape = draining.SHAPES[0]
        sea, melt, z = draining.tailored(shape)
        self.assertLessEqual(z.max() + flood.CUBITS, sea + 1e-6)
        self.assertAlmostEqual(flood.sea_level(z, draining.WATER + melt), sea, places=2)
        self.assertLess(melt, draining.uniform(shape)[1] / 4)


class VolcanoAndMissouriTests(unittest.TestCase):
    def test_garnet_heat_carries_only_rock_that_is_nearly_hot_enough(self):
        self.assertGreater(volcano_chain.chain_number(775), 1)
        self.assertLess(volcano_chain.chain_number(700), 1)

    def test_a_sinking_block_opens_metres_not_kilometres(self):
        self.assertAlmostEqual(volcano_chain.crack_width(), 540 ** 2 / (2 * 72e3), places=2)

    def test_missouri_layers_outgrow_the_sea_unless_the_ground_sinks(self):
        lo, hi = missouri_stack.stack()
        self.assertGreater(lo, missouri_stack.room(missouri_stack.SEA, False))
        self.assertGreater(missouri_stack.extra_sinking(lo, False), missouri_stack.extra_sinking(lo, True))


class DominoAndErosionTests(unittest.TestCase):
    def test_no_laboratory_run_pays_for_itself(self):
        for strain, stress, changed in self_breaking.RUNS.values():
            if stress:
                self.assertGreater(self_breaking.cost(strain, stress), 100 * self_breaking.paid_back(changed))

    def test_rock_kept_on_sunken_land_means_less_must_reach_the_ocean(self):
        shape = draining.SHAPES[0]
        self.assertLess(erosion_route.to_ocean(shape), draining.tailored(shape)[1])
        self.assertGreater(erosion_route.to_ocean(shape), 0)


class HotOnlyTests(unittest.TestCase):
    def test_new_balance_agrees_with_the_old_one_when_all_land_is_covered(self):
        h = flood.heights()
        z = np.minimum(h, flood.cap(h, 3.35e7))
        self.assertAlmostEqual(flood.sea_level(z, 3.35e7), z.max() + flood.CUBITS, places=1)

    def test_water_to_cover_leaves_nothing_dry(self):
        z = hot_only.surface(flood.heights(), 0.12, True)
        self.assertEqual(hot_only.dry(z, flood.water_to_cover(z))[1], 0)
        self.assertEqual(hot_only.dry(z, floor_rise=hot_only.floor_rise_to_cover(z))[1], 0)

    def test_most_land_stays_dry_and_sinking_lowers_the_sea(self):
        h = flood.heights()
        before, _ = hot_only.dry(h)
        after, dry = hot_only.dry(hot_only.surface(h, 0.12, True))
        self.assertGreater(dry, 0.5)
        self.assertLess(after, before)


class JijalHeatTests(unittest.TestCase):
    def test_collapse_heat_cannot_close_the_gap(self):
        self.assertLess(jijal_heat.self_heating(), 0.2 * (800 - jijal_heat.MEDIAN))

    def test_magma_heat_balances(self):
        gained = jijal_heat.LAYER * c.RHO_LOWER * c.CP_ROCK * (800 - jijal_heat.MEDIAN)
        lost = jijal_heat.magma_needed(800) * jijal_heat.RHO_MAGMA * (jijal_heat.LATENT + c.CP_ROCK * 400)
        self.assertAlmostEqual(gained / lost, 1, places=9)

    def test_even_700_c_is_too_rare(self):
        self.assertLess(jijal_heat.SHARE[700], jijal_heat.NEED[0])


class ShearRouteTests(unittest.TestCase):
    def test_stress_gives_back_the_wanted_rate(self):
        tau = shear_route.shear_stress(1, 700, 100, "wet")
        rate = shear_route.creep_rate(tau * 3 ** 0.5, 700, 100, "wet") * 3 ** 0.5
        self.assertAlmostEqual(rate * c.FLOOD_SECONDS, 1, places=5)

    def test_ordinary_lower_crust_is_too_strong_to_shear_in_time(self):
        self.assertGreater(shear_route.shear_stress(1, 750, 1000, "wet"), 5 * shear_route.affordable(1))
        self.assertLess(shear_route.shear_stress(1, 750, 1, "wet"), shear_route.affordable(1))

    def test_shattering_needs_a_huge_number_of_faults(self):
        self.assertGreater(shear_route.faults_needed(), 9e4)


class SameRockTests(unittest.TestCase):
    def test_measured_gain_is_just_short_with_610_m_hills(self):
        gain = same_rock_density.AFTER / same_rock_density.BEFORE - 1
        self.assertAlmostEqual(gain, 0.06, places=3)
        self.assertGreater(same_rock_density.layers(gain)[1], same_rock_density.MEDIAN_LAYER)
        self.assertLess(same_rock_density.layers(0.065)[1], same_rock_density.MEDIAN_LAYER)

    def test_layers_match_the_shared_calculation(self):
        self.assertAlmostEqual(same_rock_density.layers(0.10)[1], flood.self_levelling(0.10, 3.35e7)[2])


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


class CoolWetRouteTests(unittest.TestCase):
    def test_gains_at_700_c_are_the_ones_worked_out_before(self):
        for p, g in cool_wet_route.GAIN_AT_700.items():
            self.assertAlmostEqual(float(cool_wet_route.gain(p, 700)), g)

    def test_cooler_rock_gains_more_at_the_same_depth_but_is_slower(self):
        self.assertGreater(cool_wet_route.gain(1.2, 600), 2 * cool_wet_route.gain(1.2, 700))
        self.assertGreater(cool_wet_route.days(1.2, 600), cool_wet_route.days(1.2, 700))

    def test_pressure_speeds_the_change_and_none_happens_without_garnet(self):
        self.assertLess(cool_wet_route.days(1.6, 565), cool_wet_route.days(1.1, 565))
        self.assertEqual(cool_wet_route.drop(25, 600), 0)


class CommonPushTests(unittest.TestCase):
    def test_no_push_starts_nothing_and_more_push_finishes_more(self):
        self.assertEqual(common_push.run(.85, 300, 0, size=50), 0)
        self.assertGreater(common_push.run(.85, 300, 8, size=80), common_push.run(.85, 300, 1, size=80))

    def test_far_from_a_collapse_the_push_reverses(self):
        far, _ = stress.pressure_with_surface(np.array([200e3]), 540, 500e3)
        self.assertLess(far[0], 0)


class QuickCheckTests(unittest.TestCase):
    def test_dome_needs_far_more_push_than_wind_gives(self):
        self.assertGreater(quick_checks.water_dome(400, 5e6)[1], 15 * 1.2 * quick_checks.DRAG * 2500)

    def test_hot_high_ground_leaves_less_land_dry(self):
        shape = (1.5, 3.0)
        self.assertLess(quick_checks.dry_if_hot_is_high(1, .12, shape), quick_checks.dry_if_hot_is_high(0, .12, shape))


class ChipBlockerTests(unittest.TestCase):
    def test_dry_rock_waits_and_damp_rock_does_not(self):
        self.assertLess(chip_blockers.part_done(20, chip_blockers.SLOWER["nearly dry"]), .1)
        self.assertGreater(chip_blockers.part_done(150, chip_blockers.SLOWER["damp, no free water"]), .5)

    def test_half_the_right_rock_still_covers_most_hot_land(self):
        self.assertGreater(chip_blockers.hot_covered(.5, (1.5, 3.0))[0], .8)

    def test_collapse_loads_faults_above_the_layer_and_clamps_those_beside_it(self):
        self.assertGreater(chip_blockers.fault_push(10, 500, 15, .4)[0][0], 50)
        self.assertLess(chip_blockers.fault_push(10, 500, 38, .4)[0][0], 0)
        self.assertGreater(chip_blockers.fault_push(100, 500, 15, .4)[0][0], 5)

    def test_groundwater_and_sea_act_on_opposite_faults(self):
        out, sea = chip_blockers.common_load(-1, .4), chip_blockers.common_load(1, .4)
        self.assertTrue(out[0] < 0 < out[1] and sea[1] < 0 < sea[0])

    def test_linking_height_and_drop_leaves_less_to_cut(self):
        d, w = np.array([0., 540.]), np.array([.88, .12])
        self.assertLess(chip_blockers.linked_dry(d, w, (1.5, 3.), 1)[1], chip_blockers.linked_dry(d, w, (1.5, 3.), 0)[1])


class CrackDepthTests(unittest.TestCase):
    def test_breaks_go_much_deeper_than_surface_water(self):
        deep, water, _ = crack_depth.soft_edge(5, 500, .6, 20)
        self.assertGreater(deep, 25)
        self.assertLess(water, 10)

    def test_fast_bending_breaks_deeper_rock(self):
        self.assertGreater(crack_depth.break_depth(800, 2e-9, "wet"), crack_depth.break_depth(800, 1e-15, "wet"))

    def test_no_pull_opens_no_crack(self):
        self.assertEqual(crack_depth.open_depth(np.zeros(5), .36, np.arange(1., 6)), 0)


class PostFloodCoolingTests(unittest.TestCase):
    def test_a_cold_keel_cools_only_the_bottom_of_the_layer(self):
        self.assertAlmostEqual(post_flood_cooling.after_contact(0), 625)
        self.assertGreater(post_flood_cooling.after_contact(2000), 798)


class LedgerTests(unittest.TestCase):
    def test_covers_the_open_problems(self):
        self.assertEqual({r["problem"] for r in ledger.load()},
                         {"O4", "O9", "O15", "O16", "O20", "O22"})

    def test_rows_are_complete(self):
        verdicts = {"Supported", "Unsupported", "Contradicted", "Unresolved"}
        keys = {"mode", "item", "problem", "verdict", "need", "supply", "gap", "lever", "source"}
        for row in ledger.load():
            self.assertEqual(set(row), keys)
            self.assertIn(row["verdict"], verdicts)


if __name__ == "__main__":
    unittest.main()
