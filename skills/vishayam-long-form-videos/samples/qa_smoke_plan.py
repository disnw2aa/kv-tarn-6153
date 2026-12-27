"""Fast smoke test for the panel checker: the painters that still draw a panel in Python. Infographic designs are tested with tools/infographic.py test.
Run after ANY change to engine/info.py, info2.py or anim2d.py:   cd engine && python qa_panels.py ../samples/qa_smoke_plan.py"""
INFO = {i: (k, 'L1', kw) for i, (k, kw) in enumerate((('station', dict(kind='queue', title='EVERY FILL-UP COUNTS')), ('evap', dict(show_money=False)), ('teashop', {}), ('lease', {}),
        ('income', dict(items=(('atm', 'ATM RENT', '₹15,000'), ('car', 'CAR WASH', '₹45,000')))), ('noshot', {}), ('bushrun', {}), ('fog', {}), ('quiet', {}), ('forward', {}), ('forest_density', {})))}
