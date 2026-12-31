import pathlib, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import validate_studio as v
class T(unittest.TestCase):
    def test_missing_root_fails(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(v.validate(pathlib.Path(d)))
    def test_repo_passes(self):
        self.assertEqual(v.validate(), [])
if __name__=="__main__": unittest.main()
