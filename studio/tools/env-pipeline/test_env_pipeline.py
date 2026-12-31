#!/usr/bin/env python3
import copy
import json
import pathlib
import unittest

import env_pipeline as e

HERE = pathlib.Path(__file__).parent
PROOF = json.loads((HERE / 'proof_briarford_props.json').read_text())


def mutated(fn):
    d = copy.deepcopy(PROOF)
    fn(d)
    return e.validate_data(d)


class SunsetStyleGate(unittest.TestCase):
    def test_proof_passes(self):
        r = e.validate(HERE / 'proof_briarford_props.json')
        self.assertTrue(r['pass'], r['errors'])
        self.assertEqual(r['style_preset'], 'sunset-steps-feel')

    def test_missing_style_fails(self):
        r = mutated(lambda d: d.pop('style'))
        self.assertFalse(r['pass'])

    def test_copied_assets_fail(self):
        r = mutated(lambda d: d['style'].update(copied_scene_assets=True))
        self.assertFalse(r['pass'])

    def test_adapted_without_attribution_fails(self):
        r = mutated(lambda d: d['style'].update(adapted_source=True))
        self.assertFalse(r['pass'])

    def test_hand_drawn_fails(self):
        r = mutated(lambda d: d['style'].update(hand_drawn=True))
        self.assertFalse(r['pass'])

    def test_hard_rectangular_pool_fails(self):
        def fn(d):
            d['style']['lamp_pools'].update(falloff='rectangular',
                                            rim_alpha=0.4)
        self.assertFalse(mutated(fn)['pass'])

    def test_real_dof_without_poco_fails(self):
        r = mutated(lambda d: d['style'].update(
            dof={'mode': 'real', 'poco_proof': False}))
        self.assertFalse(r['pass'])

    def test_sunset_wash_fails(self):
        r = mutated(lambda d: d['style']['sunset'].update(
            sky_gradient=False, orange_scale=1.0))
        self.assertFalse(r['pass'])

    def test_sprite_below_floor_fails(self):
        r = mutated(lambda d: d['style']['sprite'].update(
            readability_luminance_floor=0.5))
        self.assertFalse(r['pass'])

    def test_tree_blob_defects_fail(self):
        def fn(d):
            tree = [x for x in d['props'] if x['id'] == 'tree'][0]
            tree.update(canopy_clusters=6, root_spread_ratio=2.5,
                        dapple_pct=0, draws=647)
        r = mutated(fn)
        self.assertFalse(r['pass'])
        self.assertGreaterEqual(len(r['errors']), 4)

    def test_old_mechanics_still_checked(self):
        r = mutated(lambda d: d.update(layout='grid'))
        self.assertFalse(r['pass'])

    def test_missing_weather_fails(self):
        r = mutated(lambda d: d['style'].pop('weather'))
        self.assertFalse(r['pass'])

    def test_weather_over_budget_and_wash_fails(self):
        def fn(d):
            d['style']['weather']['particle_budgets']['rain'] = 5000
            d['style']['weather']['overlay_alpha_cap'] = 0.9
        self.assertFalse(mutated(fn)['pass'])

    def test_weather_live_without_poco_fails(self):
        r = mutated(lambda d: d['style']['weather'].update(
            activation='live'))
        self.assertFalse(r['pass'])

    def test_missing_pivot_fails(self):
        r = mutated(lambda d: d['props'][0].pop('pivot'))
        self.assertFalse(r['pass'])

    def test_bad_moving_part_fails(self):
        def fn(d):
            part = d['props'][0]['moving_parts'][0]
            part.update(motion='explode', range_deg=999, period_s=0)
            part.pop('collision_follows')
        r = mutated(fn)
        self.assertFalse(r['pass'])
        self.assertGreaterEqual(len(r['errors']), 3)

    def test_bad_prop_weather_fails(self):
        r = mutated(lambda d: d['props'][0]['weather'].update(
            snow_cap=2, wind_sway=-1))
        self.assertFalse(r['pass'])
    def test_pivot_axis_origin_required(self):
        def fn(d):
            d['props'][0]['moving_parts'][0]['pivot'] = {'type': 'hinge'}
        self.assertFalse(mutated(fn)['pass'])

    def test_moving_phase_and_strict_bool(self):
        def fn(d):
            part = d['props'][0]['moving_parts'][0]
            part.pop('phase_seed')
            part['collision_follows'] = 'banana'
        r = mutated(fn)
        self.assertFalse(r['pass'])
        self.assertGreaterEqual(len(r['errors']), 2)

    def test_hero_weather_hooks_required(self):
        r = mutated(lambda d: d['props'][0].pop('weather'))
        self.assertFalse(r['pass'])


class SunsetPreset(unittest.TestCase):
    """PR24 per-map look preset (water/lighting) checks."""

    def setUp(self):
        self.good = json.loads(
            (HERE / 'sunset_preset_briarford.json').read_text())

    def run_data(self, d):
        return e.validate_data(d)

    def test_sunset_preset_passes(self):
        r = self.run_data(self.good)
        self.assertTrue(r['pass'], r['errors'])

    def test_sprite_floor_catches_muddy_sprite(self):
        d = copy.deepcopy(self.good)
        d['sunset']['sprite_emissive_floor'] = 0.1
        self.assertFalse(self.run_data(d)['pass'])

    def test_real_dof_default_on_rejected(self):
        d = copy.deepcopy(self.good)
        d['sunset']['post']['dof'] = 'on'
        self.assertFalse(self.run_data(d)['pass'])

    def test_too_many_omni_rejected(self):
        d = copy.deepcopy(self.good)
        d['sunset']['real_omni_lights'] = 12
        self.assertFalse(self.run_data(d)['pass'])

    def test_unmerged_draws_rejected(self):
        d = copy.deepcopy(self.good)
        d['props'][0]['draws'] = 1235
        self.assertFalse(self.run_data(d)['pass'])

    def test_voxel_unit_out_of_range(self):
        d = copy.deepcopy(self.good)
        d['props'][0]['voxel_unit_m'] = 1.0
        self.assertFalse(self.run_data(d)['pass'])

    def test_water_screen_reflection_rejected(self):
        d = copy.deepcopy(self.good)
        d['sunset']['water']['screen_reflection'] = True
        self.assertFalse(self.run_data(d)['pass'])


class TaxonomyCatalogue(unittest.TestCase):
    def test_catalogue_passes(self):
        here = pathlib.Path(__file__).resolve().parents[2]
        r = e.validate_catalogue(here / 'props' / 'catalogue.json')
        self.assertTrue(r['pass'], r['errors'])
        self.assertGreaterEqual(r["entries"], 33)

    def test_uncategorized_prop_fails(self):
        def fn(d):
            for k in ('category', 'subcategory', 'tags', 'placement',
                      'contexts', 'interaction', 'status'):
                d['props'][0].pop(k, None)
        self.assertFalse(mutated(fn)['pass'])

    def test_bad_category_and_tag_fail(self):
        def fn(d):
            d['props'][0].update(category='misc', tags=['shiny'])
        self.assertFalse(mutated(fn)['pass'])

    def test_scatter_blocking_fails(self):
        def fn(d):
            g = [x for x in d['props'] if x['id'] == 'grass_tuft'][0]
            g['tags'] = g['tags'] + ['blocking']
            g['interaction'] = 'use'
        self.assertFalse(mutated(fn)['pass'])

    def test_fake_qc_pass_fails(self):
        def fn(d):
            d['props'][0].update(status='locked')
        self.assertFalse(mutated(fn)['pass'])


if __name__ == '__main__':
    unittest.main()
