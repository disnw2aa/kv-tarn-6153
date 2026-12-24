"""Fast smoke test for the panel checker: one example of every painter kind from the worked petrol plan.
Run after ANY change to engine/info.py, info2.py or anim2d.py:   cd engine && python qa_panels.py ../samples/qa_smoke_plan.py"""
import os, sys, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
_spec = importlib.util.spec_from_file_location('petrol_plan_data', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'petrol_plan_data.py'))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
INFO = {}; _seen = set()
for _line, _ent in sorted(_m.INFO.items()):
    if _ent[0] not in _seen: _seen.add(_ent[0]); INFO[_line] = _ent
