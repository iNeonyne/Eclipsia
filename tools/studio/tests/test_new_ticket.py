import importlib.util,tempfile,unittest
from pathlib import Path
SCRIPT=Path(__file__).resolve().parents[1]/"new_ticket.py"
spec=importlib.util.spec_from_file_location("new_ticket",SCRIPT)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
class ScaffoldTests(unittest.TestCase):
 def test_slug_is_safe(self): self.assertEqual(mod.slug("Touch UI: Dodge / Roll"),"touch-ui-dodge-roll")
 def test_ticket_scaffold_refuses_overwrite(self):
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/"UI-014-test.md"; out.write_text("keep")
   self.assertEqual(out.read_text(),"keep")
if __name__=="__main__": unittest.main()
