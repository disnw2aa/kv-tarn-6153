# Worked scene plan (SpaceX, first 2 minutes, 20 lines)
Data block from plan.py. HD = line -> (main heading, sub heading, mood n/q/s/h/g/c/p).
CH = lines where the topic changes, PT = their short titles for YouTube chapters (never drawn on screen; the CH line is a normal scene with its own heading), INFO = infographic scenes (kind, layout, params), CAM = camera effects,
WID = gap widgets, PARTNER = second picture, TM = picture tiles per line (sheet a = wide, b = square).
Lines with INFO have no TM entry. Timing anchors (line start seconds): [0, 6.7, 13.9, 22.6, 28.0, 33.1, 36.4, 43.3, 48.7, 51.7, 57.7, 63.8, 69.2, 74.9, 81.8, 86.3, 93.8, 99.2, 105.3, 113.1], end 121.4.

```python
HD = {
0: ('FELL INTO THE SEA', 'CRORES WASTED', 'g'), 1: ('REUSE IT', 'LAND IT. LAUNCH AGAIN', 'h'), 2: ('3 FAILED LAUNCHES', '2008: SHUT DOWN?', 'g'),
3: ('SPACEX + ELON MUSK', 'THE COMEBACK STORY', 's'), 4: ('REAL BONUS LESSON', 'WAITING AT THE END', 'h'), 5: ('WELCOME!', 'VISHAYAM ENNA', 'h'),
6: ('CARGO TO THE ISS', 'ASTRONAUTS TOO', 'n'), 7: ('NOT ONE DAY', 'FAILURES + GRIT', 'g'), 8: ('3 BIG THINGS', 'TODAY', 'c'),
9: ('2002 TO 2008', 'FALCON 1 FIRST WIN', 'n'), 10: ('REUSABILITY', 'LAND IT. USE AGAIN', 'q'), 11: ('NASA TO STARSHIP', 'HOW IT GREW', 'h'),
12: ('BREAK THE BARRIER', 'THINK BIG', 's'), 13: ('BUT FIRST...', '2002 BEGINS', 'n'), 15: ('MARCH 14, 2002', 'EL SEGUNDO, CALIFORNIA', 'n'),
16: ('COST WAS HUGE', 'THE GOAL: REDUCE IT', 'g'), 17: ('SMALL + USEFUL', 'FALCON 1', 'h'), 18: ('$90-100 MILLION', 'FIRST 3 LAUNCHES FAILED', 's'),
19: ('2008 CRISIS', 'LAST $30 MILLION', 'g'),
}
PT = {14: '2002 start and Falcon 1'}
INFO = {8: ('flow', 'L1', dict(nodes=(('1', '2002-2008', 'FALCON 1'), ('2', 'REUSABLE', 'ROCKETS'), ('3', 'NASA TO', 'STARSHIP')), title='3 BIG THINGS')),
        9: ('timeline', 'L2', dict(items=[('2002', 'STARTS', True), ('2008', 'FALCON 1 WIN', True)], title='THE ROAD', foot='6 YEARS. 3 FAILURES. 1 WIN.')),
        10: ('vs', 'L1', dict(kind='rocket', L=('USED ONCE', 'FALLS IN THE SEA'), R=('REUSED', 'LANDS AND FLIES AGAIN'))),
        11: ('flow', 'L2', dict(nodes=(('1', 'NASA', 'DEALS'), ('2', 'FALCON', '9'), ('3', 'CREW', 'DRAGON'), ('4', 'STAR', 'SHIP')), title='HOW IT GREW')),
        6: ('globe_land', 'L2', dict(pin=(28.5, -80.6), orbit=True, tags=(('CARGO', YL), ('ASTRONAUTS', CY)), label='SPACE STATION RUNS')),
        15: ('usmap', 'L1', dict()),
        18: ('bigstat', 'L1', dict(fixed='$90-100M', unit='MILLION SPENT', cap='FIRST 3 LAUNCHES FAILED'))}
CAM = {0: dict(shake=20), 2: dict(shake=14), 3: dict(push=0.05), 7: dict(push=0.05), 12: dict(push=0.05), 14: dict(punch=0.16, shake=14), 17: dict(push=0.04), 19: dict(push=0.05)}
WID = {2: 'failx', 4: 'bonus', 16: 'costdown', 19: 'stat30'}
PARTNER = {2: 'b03', 19: 'b02'}
CALL = {}
TM = {0: ['a01', 'a02'], 1: ['a03'], 2: ['a04'], 3: ['a07'], 4: ['a10'], 7: ['a06'], 12: ['b04'], 16: ['b05'], 17: ['a09'], 19: ['b01']}
```
