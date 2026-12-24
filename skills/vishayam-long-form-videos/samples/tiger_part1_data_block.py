"""Worked data block: Vandalur tiger video, first 2 minutes (18 lines, M2 presenter).
Shows: 2D map zoom with a walking tiger (tn_zoom), 2D forest-density diagram (forest_density), custom gap widgets via I.WIDGETS.update.
Paste into plan.py in place of the data block (plan.py must import tnmap, forest2d). Line starts used:
[0, 7.77, 16.95, 26.92, 33.84, 41.59, 45.37, 51.3, 56.31, 61.71, 69.11, 75.44, 80.7, 87.16, 91.35, 97.5, 108.7, 113.7], end 123.03."""
LN = D['lines']; CH = [13]; TOT = D['T']

HD = {
0: ('TIGER ESCAPED', 'DAY 8. STILL FREE', 'g'), 1: ('DART FIRED', 'SEEN 6 TIMES. NOT CAUGHT', 'q'), 2: ('HUGE TEAM', 'DRONES. KUMKIS. 7 VETS', 'n'),
3: ('THE FULL OPERATION', 'TECH. PLAN. CHALLENGES', 's'), 4: ('REAL BONUS', 'SAFETY GUIDE AT THE END', 'h'), 5: ('WELCOME!', 'VISHAYAM ENNA', 'h'),
6: ('WHY SO LONG?', 'EVERYONE ASKS THIS', 'q'), 7: ('3 BIG THINGS', 'TODAY', 'c'), 8: ('HOW IT ESCAPED', 'DAY 8 STATUS', 'n'),
9: ('LIVE CAPTURE PLAN', 'KUMKI + THERMAL DRONES', 'h'), 10: ('DENSE BUSH', 'THE DART CLOCK', 'g'), 11: ('THE FULL SYSTEM', 'CLEAR BY THE END', 's'),
12: ('BUT FIRST...', 'WHAT HAPPENED ON DEC 5?', 'n'), 14: ('TIGER ID', 'T37 / GFD-22', 'n'), 15: ('NILGIRIS TO VANDALUR', 'RESCUE CENTRE SINCE SEPT', 'n'),
16: ('OLD + INJURED', 'KEPT IN SAFE CARE', 'g'), 17: ('DECEMBER 5', 'ESCAPED AT DAWN, 2026', 's'),
}
PT = {13: 'THE ESCAPE AND DAY 8 STATUS'}
INFO = {7: ('flow', 'L1', dict(nodes=(('1', 'ESCAPE +', 'DAY 8'), ('2', 'CAPTURE', 'PLAN'), ('3', 'WHY SO', 'HARD')), title='3 BIG THINGS')),
        14: ('bigstat', 'L1', dict(fixed='T37', unit='GFD-22', cap='12-YEAR-OLD MALE TIGER')),
        10: ('forest_density', 'L1', dict()),
        15: ('tn_zoom', 'L2', dict())}
CAM = {0: dict(shake=20), 3: dict(push=0.05), 11: dict(push=0.05), 13: dict(punch=0.16, shake=14), 17: dict(push=0.04)}
WID = {2: 'team3', 4: 'bonus', 6: 'whylong', 17: 'dec5'}
PARTNER = {2: 'a05'}
CALL = {}
TM = {0: ['a01'], 1: ['a02', 'a03'], 2: ['a04'], 3: ['b01'], 4: ['b02'], 6: ['a07'], 8: ['b04'], 9: ['a06'], 12: ['b06'], 16: ['a08'], 17: ['a10']}
def _w_why(t, T0, d, p):
    import math as _m; ox = 8 * _m.sin((t - T0) * 2.5)
    d.ellipse((60 + ox, 50, 190 + ox, 180), outline=CY + (255,), width=14); d.line((178 + ox, 168, 230 + ox, 222), fill=CY + (255,), width=18)
    I.ctext(d, (125 + ox, 115), '?', 90, YL); I.ctext(d, (145, 285), '8 DAYS', 44, WH)
def _w_clock(t, T0, d, p):
    r = I.ease(I.cl((t - T0 - 0.8) / 3.0)); v = int(round(20 * (1 - r)))
    d.arc((45, 40, 245, 240), -90, 270, fill=(70, 80, 140, 255), width=14)
    d.arc((45, 40, 245, 240), -90, -90 + 360 * (1 - r), fill=RD + (255,), width=14)
    I.ctext(d, (145, 140), str(v), 100, WH); I.ctext(d, (145, 285), '15-20 MIN', 40, RD)
def _w_dec5(t, T0, d, p):
    d.rounded_rectangle((55, 50, 235, 250), 18, fill=(245, 245, 250, 255)); d.rectangle((55, 50, 235, 100), fill=RD + (255,))
    I.ctext(d, (145, 76), 'DEC', 34, WH); I.ctext(d, (145, 165), '5', 96, NV); I.ctext(d, (145, 225), '2026', 40, NV)
    I.ctext(d, (145, 292), 'VANDALUR', 30, CY)
I.WIDGETS.update({'team3': (I._mk('7 VETS', '+ KUMKIS + DRONES', CY, bs=80, ss=28), CY), 'whylong': (_w_why, CY), 'dartclock': (_w_clock, RD), 'dec5': (_w_dec5, CY)})
