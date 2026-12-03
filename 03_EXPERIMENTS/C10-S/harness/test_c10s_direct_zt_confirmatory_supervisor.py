import unittest
import sys
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from c10s_direct_zt_confirmatory_supervisor import _supervise, run_confirmatory

FIXTURE = """
import sys,json,pathlib
out=pathlib.Path(sys.argv[1])
name=sys.argv[2]
mode=sys.argv[3]
p=out/name
p.mkdir()
def write(path,obj):
    path.write_text(json.dumps(obj,sort_keys=True,separators=(',',':')))
row={'fixture':True}
write(p/'provenance.json',{})
write(p/'000000.json',row)
write(p/'complete.json',{'provenance':{},'rows':[row],'summaries':{}})
if mode!='missing':
    write(out/(name+'-evaluator.json'),{'fixture':True})
"""

class SupervisorTests(unittest.TestCase):
    def test_isolated_replay_and_primary_stop(self):
        with TemporaryDirectory() as d:
            for mode in ('valid','missing'):
                out=Path(d)/mode
                def command(name,output):
                    return [sys.executable,'-c',FIXTURE,str(output),name,mode]
                kwargs=dict(output=out,phase_command=command,cwd=d,
                    env=os.environ.copy(),maximum_wall_seconds=20)
                if mode=='valid':
                    self.assertEqual(len(_supervise(**kwargs)),64)
                else:
                    with self.assertRaises(ValueError):
                        _supervise(**kwargs)
                    self.assertFalse((out/'replay').exists())
        with self.assertRaises(PermissionError):
            run_confirmatory()
