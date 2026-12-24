"""Fast smoke test for the panel checker: one example of every painter kind from the worked petrol plan.
Run after ANY change to engine/info.py, info2.py or anim2d.py:   cd engine && python qa_panels.py ../samples/qa_smoke_plan.py"""
import os, sys, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
_spec = importlib.util.spec_from_file_location('petrol_plan_data', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'petrol_plan_data.py'))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
INFO = {}; _seen = set()
for _line, _ent in sorted(_m.INFO.items()):
    if _ent[0] not in _seen: _seen.add(_ent[0]); INFO[_line] = _ent
# the money graphics of engine/anim2d.py
INFO[900] = ('cutoff_zones', 'L1', dict(options=(('10 KM A DAY', .17, 0), ('50 KM A DAY', .83, 2)), win=dict(zone=2, amount=12500000, label='SAVED IN 5 YEARS')))
INFO[901] = ('cutoff_zones', 'L1', dict(options=(('RENT', .75, 2), ('OWN', .9, 2)), win=dict(zone=0, amount=632000, label='LOST IN 5 YEARS')))
INFO[902] = ('scoreboard', 'L1', dict(rows=(('SOLAR', 650000, 310000), ('EV BIKE', 420000, 520000), ('CNG', 300000, 350000)), title='5-YEAR SAVINGS', title2='AFTER THE TWIST', twist='PETROL RISES 12%', twist_at=.5))
INFO[903] = ('rupee_math', 'L1', dict(lines=(('SALARY', 50000), ('RENT', -15000), ('EMI', -18000))))
