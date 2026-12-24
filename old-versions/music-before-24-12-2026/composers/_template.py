"""Copy to e.g. money_coins.py and write a NEW tune (new chords, melody, rhythm). Files starting with _ are ignored.
compose(N, C, T): T = length in beats; N(channel, note, beat, length, velocity) plays a note; C(channel, beat, value)
sets expression. Helpers from tools/music.py of the video skill are available: chords, strings, mel, swell. Return the final chord as
[(channel, note, velocity), ...]. Channel 9 is drums. PROGS = {channel: (GM instrument, volume, pan)}."""
MOOD = 'money_playful'
BPM = 100
PROGS = {0: (12, 100, 50), 1: (32, 105, 64), 9: (0, 80, 64)}
RV = .45


def compose(N, C, T):
    for i, s, c in chords(T, [[62, 65, 69], [55, 59, 62], [60, 64, 67], [57, 61, 64]]):
        for x, k, o in ((0, 0, 12), (.75, 2, 12), (1.5, 1, 12), (2.5, 2, 24), (3, 1, 12)):
            N(0, c[k] + o, s + x, .4, 82)
        N(1, c[0] - 24, s, 1.4, 92); N(1, c[2] - 24, s + 2, 1.4, 84)
        for k in range(8): N(9, 70, s + k / 2, .1, 50 if k % 2 == 0 else 34)
    return [(0, 74, 85), (1, 38, 95)]
