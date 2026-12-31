import copy, json, pathlib, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from env_pipeline import validate

HERE = pathlib.Path(__file__).parent

def run(d):
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
        json.dump(d, f); name = f.name
    return validate(name)

class SunsetValidator(unittest.TestCase):
    def setUp(self):
        self.good = json.loads((HERE / 'sunset_preset_briarford.json').read_text())
        self.old = json.loads((HERE / 'proof_briarford_props.json').read_text())

    def test_old_manifest_still_passes(self):
        self.assertTrue(validate(str(HERE / 'proof_briarford_props.json'))['pass'])

    def test_sunset_preset_passes(self):
        r = run(self.good); self.assertTrue(r['pass'], r)

    def test_sprite_floor_catches_muddy_sprite(self):
        d = copy.deepcopy(self.good); d['sunset']['sprite_emissive_floor'] = 0.1
        self.assertFalse(run(d)['pass'])

    def test_real_dof_default_on_rejected(self):
        d = copy.deepcopy(self.good); d['sunset']['post']['dof'] = 'on'
        self.assertFalse(run(d)['pass'])

    def test_too_many_omni_rejected(self):
        d = copy.deepcopy(self.good); d['sunset']['real_omni_lights'] = 12
        self.assertFalse(run(d)['pass'])

    def test_unmerged_draws_rejected(self):
        d = copy.deepcopy(self.good); d['props'][0]['draws'] = 1235
        self.assertFalse(run(d)['pass'])

    def test_voxel_unit_out_of_range(self):
        d = copy.deepcopy(self.good); d['props'][0]['voxel_unit_m'] = 1.0
        self.assertFalse(run(d)['pass'])

if __name__ == '__main__':
    unittest.main()
