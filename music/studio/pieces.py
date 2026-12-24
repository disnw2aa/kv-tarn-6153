from studio import Piece
P = {}
def piece(f): P[f.__name__] = f; return f


@piece
def sad_1():                                              # solo violin over piano, then the whole string section sings it back
    p = Piece('Empty Chair', 'sad_emotional', 66, 'Dm Bbmaj7 F C/E Gm7 Dm/F Bb A7sus4@2 A7@2 Bb C Gm6 Dm', seed=11); p.outro = 11
    p.arp('piano', (1, 8), 'D3', '0 2 3 4 3 2 3 2', .5, .34, .46, d=1.4); p.arp('piano', (9, 10), 'D3', '0 2 4 5 4 3 4 2', .5, .5, .55, d=1.3); p.arp('piano', 11, 'D3', '0 2 3 4 3 2 3 2', .5, .4, d=1.4); p.arp('piano', 12, 'D3', '0 1 2 3 4 - - -', .5, .32, d=4)
    p.low('piano', (1, 12), 'D2', ((0, 'r', 4),), .4)
    p.mel('violin', 'r:1 A4:1 D5:1.5 E5:.5 | F5:2.5 E5:.5 D5:1 | C5~:2.5 A4:.5 C5:1 | G4:3.5 r:.5 | Bb4:1.5 D5:.5 G5~:2 | F5:1.5 E5:.5 D5:2 | D5:1 F5:1 Bb5~:1.5 A5:.5 | A5:1 G5:1 E5:1 C#5:1', 1, .55, .75)
    p.mel('violins', 'D5:1 F5:1 Bb5:2 | C6:1 Bb5:.5 A5:.5 G5:1 E5:1 | D5:2 Bb4:2 | A4:4', 9, .85, .45); p.mel('violin', 'D5:1 F5:1 Bb5~:2 | C6:1 Bb5:.5 A5:.5 G5:1 E5:1 | D5:2 E5:2 | F5:1.5 E5:.5 D5:2', 9, .85, .45)
    p.mel('oboe', 'r:3 G4:.5 A4:.5 | Bb4:2 r:2 | r:2 A4:1 C5:1 | D5:3 r:1', 4, .5)
    p.mel('celli', 'D3:4 | D3:4 | C3:4 | C3:2 E3:2 | G3:4 | F3:3 E3:1 | D3:2 F3:2 | E3:4 | D3:1.5 F3:.5 Bb3:2 | G3:2 C4:2 | Bb3:4 | A3:4', 1, .4, .7)
    p.pad('violas', (3, 12), 'F3', 'D5', 2, .35, .6); p.pad('choir', (9, 12), 'D4', 'D5', 3, .5); p.low('bass', (5, 12), 'E1', ((0, 'r', 4),), .5, .6)
    p.arp('harp', (7, 10), 'D4', '0 1 2 3 4 5 4 3', .5, .4, .55); p.once('cym_swell', 9, 0, .35); p.once('harp', 12, 2, .4, 86, 2)
    return p.mix(violin=(0, -.1, .55), violins=(-2, -.3, .6), piano=(-5, .1, .4), celli=(-6, .3, .5), oboe=(-6, .25, .6), violas=(-10, .15, .6), choir=(-10, 0, .9), bass=(-8, 0, .3), harp=(-10, -.4, .6), cym_swell=(-17, .2, .7))


@piece
def sad_2():                                              # slow waltz: flute and harp like rain, a cello answers
    p = Piece('Rain on the Window', 'sad_emotional', 88, 'Em Bm/D C G/B Am7 Em/G F#m7b5 B7 Em D/F# G C Am Em/B B7sus4 B7 Am6 Emadd9 Em', bar=3, seed=12); p.outro = 17
    p.arp('harp', (1, 16), 'E3', '0 2 3 4 3 2', .5, .4, .55); p.arp('harp', (17, 18), 'E3', '0 1 2 3 4 5', .5, .4, .3); p.low('piano', (1, 19), 'E2', ((0, 'r', 3),), .45); p.stab('piano', (1, 16), 'G3', 'E4', (1, 2), 2, .28, .9)
    p.mel('flute', 'B4:2 E5:1 | F#5:1.5 E5:.5 D5:1 | E5:2 G5:1 | D5:3 | C5:1 E5:1 A5:1 | G5:1.5 F#5:.5 E5:1 | F#5:1 E5:1 C5:1 | B4:3', 1, .6, .75)
    p.mel('celli', 'r:3 | r:3 | r:3 | r:1 G3:1 B3:1 | C4:3 | r:1 B3:1 G3:1 | A3:3 | D#4:2 F#4:1', 1, .6)
    p.mel('violins', 'G5:2 F#5:.5 E5:.5 | F#5:1.5 E5:.5 D5:1 | B5:2 A5:.5 G5:.5 | E5:2 G5:1 | A5:1 C6:1 B5:.5 A5:.5 | G5:1.5 F#5:.5 E5:1 | E5:1 F#5:1 A5:1 | A5:1 F#5:1 D#5:1', 9, .7, .85); p.mel('flute', 'E5:2 D5:.5 C5:.5 | D5:3 | G5:2 F#5:.5 D5:.5 | C5:2 E5:1 | C5:1 E5:2 | E5:3 | B4:1 E5:1 F#5:1 | F#5:1 D#5:1 B4:1 | C5:2 B4:.5 A4:.5 | B4:3 | E5:3', 9, .55, .45)
    p.mel('celli', 'E3:2 G3:1 | F#3:2 A3:1 | G3:2 B3:1 | C4:2 G3:1 | A3:3 | B3:3 | B3:2 A3:1 | B3:3 | C4:2 F#3:1 | G3:3 | E3:3', 9, .7, .4); p.pad('violas', (9, 19), 'E3', 'C5', 3, .5, .35); p.low('bass', (9, 19), 'E1', ((0, 'r', 3),), .5)
    p.mel('glock', 'B5:1 r:2 | r:3 | E6:1 r:2 | r:3', 1, .3); p.once('glock', 19, 0, .3, 88); p.pad('oohs', (13, 19), 'E4', 'E5', 2, .45)
    return p.mix(flute=(-1, .15, .6), harp=(-6, -.3, .5), piano=(-8, .05, .4), celli=(-3, .3, .5), violins=(-1, -.25, .6), violas=(-10, .1, .6), bass=(-8, 0, .3), glock=(-15, .4, .7), oohs=(-12, 0, .9))


@piece
def punchy_1():                                           # hybrid trailer drive, brass theme from the first beat
    p = Piece('Lights On', 'opening_punchy', 126, 'Am F C G Am F Dm E Am F C G/B Am F Dm@2 E@2 Am F@2 G@2 Am', seed=21); p.outro = 17
    p.mel('horns', 'A4>:1.5 E4:.5 D4:1 C4:1 | C4:1.5 A3:.5 F4:1 A4:1 | G4>:1.5 C4:.5 E4:1 G4:1 | D4:3 B3:1 | A4>:1.5 E4:.5 D4:1 C4:1 | A4:1.5 G4:.5 F4:1 C4:1 | D4:1 F4:1 A4:1 G4:.5 F4:.5 | E4:3 r:1', 1, .75, .85); p.mel('trumpet', 'r:3 G#4:.5 B4:.5 | C5>:1.5 B4:.5 A4:1 E5:1 | F5:1.5 E5:.5 C5:1 A4:1 | G4>:1.5 C5:.5 E5:1 G5:1 | D5:3 B4:1 | C5>:1.5 B4:.5 A4:1 E5:1 | F5:1.5 A5:.5 F5:1 C5:1 | D5:1 F5:1 E5:1 G#4:1 | A4:3 r:1 | A4:1 C5:1 B4:1 D5:1 | E5:3 r:1', 8, .7, .85)
    p.mel('horns', 'A4>:1.5 E4:.5 D4:1 C4:1 | A4:2 F4:2 | G4:2 E4:2 | G4:2 D4:2 | A4:2 E4:2 | A4:2 C4:2 | F4:2 E4:2 | E4:3 r:1 | F4:2 G4:2 | A4:3 r:1', 9, .75)
    p.arp('vc_spic', (1, 16), 'A2', '0 0 1 0 0 1 0 2', .5, .7, .85, .3); p.arp('vla_spic', (1, 16), 'E3', '0 1 2 1 0 1 2 1 0 1 2 1 0 1 3 1', .25, .5, .7, .2); p.arp('vln_spic', (5, 16), 'A4', '0 - 2 1 - 0 2 -', .5, .55, .7, .25); p.pad('violins', (9, 18), 'A4', 'G5', 3, .6, .75)
    p.low('sbass', (1, 16), 'A1', ((0, 'r', .7), (.75, 'r', .6), (1.5, '8', .4), (2, 'r', .9), (3, 'r', .4), (3.5, 'a', .4)), .75); p.low('tuba', (9, 18), 'F1', ((0, 'r', 3.5),), .7); p.stab('trombone', (9, 16), 'A3', 'E4', (0, 1.5), 2, .7, .5)
    p.beat('kick', (1, 16), 'x... ..x. x... ....|x... ..x. x.x. ....', .85); p.beat('snr', (1, 16), '.... x... .... x...|.... x... .... x..o', .75); p.beat('hat', (1, 16), 'x.o.x.o.x.o.x.o.', .4); p.beat('taiko', (1, 16), 'X..x..x.....x...|X..x..x...x.x.xx', .7, .85); p.beat('clap', (9, 16), '.... x... .... x...', .5)
    for b in (1, 9, 17): p.once('sub', b, 0, .8); p.once('crash', b, 0, .6)
    p.once('cym_swell', 9, 0, .7); p.once('rise', 7, 0, .8, 0, 8); p.once('cym_swell', 17, 0, .7); p.beat('taiko', 17, 'X...x...X...x.xx', .8); p.once('taiko', 18, 0, 1); p.once('kick', 18, 0, 1); p.once('sub', 18, 0, .9); p.once('crash', 18, 0, .8); p.low('sbass', (17, 18), 'A1', ((0, 'r', 3),), .7)
    return p.mix(horns=(0, -.2, .45), trumpet=(-2, .2, .4), vc_spic=(-5, .3, .25), vla_spic=(-8, .1, .3), vln_spic=(-8, -.35, .3), violins=(-8, -.2, .5), sbass=(-5, 0, 0), tuba=(-9, 0, .3), trombone=(-7, .3, .4), kick=(-3, 0, .05), snr=(-6, .05, .25), hat=(-15, .3, .1), taiko=(-5, -.05, .35), clap=(-13, 0, .3), sub=(-7, 0, .1), crash=(-14, .1, .4), cym_swell=(-12, 0, .5), rise=(-13, 0, .4))


@piece
def punchy_2():                                           # Tamil street-drum energy: folk drums, reed pipe tune, strings and brass answering
    p = Piece('Street Drums', 'opening_punchy', 132, 'D D G A D Bm G A D D G A Bm G A D G@2 A@2 D', seed=22); p.outro = 17
    tune = 'D5:.5 E5:.5 F#5:1 A5:.5 F#5:.5 E5:1 | D5:.5 E5:.5 F#5:.5 E5:.5 D5:1 A4:1 | B4:.5 D5:.5 E5:1 D5:.5 B4:.5 D5:1 | E5:1 F#5:.5 E5:.5 A4:1.5 r:.5'
    t2 = 'A5>:1 F#5:.5 A5:.5 B5:1 A5:1 | F#5:.5 E5:.5 D5:1 F#5:.5 E5:.5 D5:1 | B4:.5 D5:.5 E5:.5 F#5:.5 G5:1 D5:1 | E5:1.5 D5:.5 E5:2'
    p.mel('shehnai', tune, 1, .7); p.mel('shehnai', t2, 5, .8); p.mel('shehnai', tune, 9, .8); p.mel('shehnai', 'F#5:.5 F#5:.5 E5:.5 D5:.5 B4:1 D5:1 | D5:.5 E5:.5 G5:1 B5:1 A5:.5 G5:.5 | A5:1 E5:.5 F#5:.5 E5:1 C#5:1 | D5:3 r:1 | B4:.5 D5:.5 G5:1 A5:.5 G5:.5 E5:1 | D5:3 r:1', 13, .85)
    p.mel('violins', tune, 9, .8, tr=0); p.mel('violins', t2, 5, .6); p.mel('violins', 'F#5:2 B4:2 | G5:2 B5:2 | A5:2 E5:2 | D5:3 r:1 | G5:2 A5:2 | A5:3 r:1', 13, .8); p.stab('tpt_st', (5, 16), 'A4', 'F#5', (1.5, 2, 3.5), 3, .65, .3); p.stab('horn_st', (5, 16), 'D4', 'A4', (0, 1.5, 3), 2, .7, .3); p.low('tuba_st', (5, 16), 'G1', ((0, 'r', .4), (1.5, 'r', .4), (2, '5', .4), (3, 'r', .4)), .75)
    p.arp('vc_spic', (1, 16), 'D3', '0 2 1 2 0 2 1 2', .5, .55, .7, .25); p.low('abass', (1, 16), 'G1', ((0, 'r', .8), (1.5, 'r', .4), (2, '5', .8), (3, '8', .8)), .7); p.arp('santoor', (9, 16), 'D5', '0 1 2 1 3 2 1 2', .25, .45, .55)
    p.beat('taiko', (1, 16), 'X..x..x.X..x..x.|X..x..x.X.xx.xx.', .8); p.beat('stick', (1, 16), 'x.xxx.xxx.xxx.xx', .55); p.beat('conga_hi', (1, 16), '..x..x..x..x..xx', .6); p.beat('conga_lo', (1, 16), 'x..x..x.....x...', .6); p.beat('tb_dha', (1, 16), 'X.....x.X.......', .7); p.beat('tb_na', (1, 16), '..x.x..x..x.x.xx', .6); p.beat('clap', (5, 16), '....x.......x...', .7); p.beat('tamb', (5, 16), 'o.x.o.x.o.x.o.x.', .5)
    p.beat('taiko', 17, 'X.x.X.x.X.xxXXXX', .9); p.beat('stick', 17, 'xxxxxxxxxxxxxxxx', .5, m=0); p.once('taiko', 18, 0, 1); p.once('tb_dha', 18, 0, 1); p.once('crash', 18, 0, .7); p.once('crash', 5, 0, .5); p.once('crash', 9, 0, .6); p.low('tuba_st', 18, 'G1', ((0, 'r', 1),), .9); p.pad('horns', (17, 18), 'D4', 'B4', 3, .75)
    return p.mix(shehnai=(-2, .05, .4), violins=(-2, -.25, .4), tpt_st=(-6, .3, .35), horn_st=(-7, -.2, .4), tuba_st=(-8, 0, .25), vc_spic=(-8, .3, .25), abass=(-7, 0, .05), santoor=(-11, -.4, .35), taiko=(-3, 0, .3), stick=(-9, .35, .2), conga_hi=(-10, -.3, .2), conga_lo=(-9, -.2, .2), tb_dha=(-8, .1, .15), tb_na=(-10, .2, .2), clap=(-10, 0, .35), tamb=(-15, .4, .2), crash=(-14, 0, .4), horns=(-6, -.1, .5))


@piece
def tense_1():                                            # heartbeat and low strings, a two-note warning that keeps coming back
    p = Piece('Something Is Wrong', 'tense_danger', 84, 'Cm Cm Ab Ab Fm Fm G G7 Cm Ab Fm@2 G@2 Cm Cm', seed=31); p.outro = 12
    p.beat('heart', (1, 13), 'x..x....x..x....', .7, .9); p.beat('tick', (1, 11), 'x.o.x.o.x.o.x.o.', .5); p.arp('vc_spic', (3, 11), 'C3', '0 0 1 0 0 1 2 1', .5, .45, .8, .3); p.arp('cb_spic', (5, 11), 'C2', '0 - - 0 - - 0 -', .5, .6, .8, .4)
    p.mel('celli', 'r:1 G3:1 Ab3~:2 | G3:3.5 r:.5 | r:1 Eb4:1 D4:2 | C4:3.5 r:.5 | r:1 C4:1 Db4:2 | C4:1 Ab3:2.5 r:.5 | r:1 D4:1 Eb4:2 | D4:1.5 B3:2 r:.5 | G4:1 Eb4:1 Ab4:2 | G4:1 C4:1 Eb4:2 | F4:1 Ab4:1 G4:1 B3:1 | C4:4 | C4:3 r:1', 1, .6, .85)
    p.mel('bassoon', 'C3:4 | C3:4 | Ab2:4 | Ab2:4 | F3:4 | F3:4 | G2:4 | G2:4', 1, .5); p.pad('vln_trem', (3, 11), 'G4', 'Eb5', 2, .3, .75); p.pad('vla_trem', (5, 12), 'C4', 'Ab4', 2, .35, .7); p.mel('clarinet', 'r:2 G4:1 Ab4:1 | Ab4:3 r:1 | r:2 C5:1 Db5:1 | C5:3 r:1 | r:2 D5:1 Eb5:1 | D5:3 r:1', 3, .5)
    p.mel('horns', 'C4:4 | Ab3:4 | F4:2 G4:2 | C4:4', 9, .5, .85); p.low('bass', (1, 13), 'E1', ((0, 'r', 4),), .5, .7); p.stab('piano', (1, 11), 'C2', 'G3', (0,), 3, .5, 3); p.once('gong', 1, 0, .35); p.once('sub', 5, 0, .6); p.once('sub', 9, 0, .9); p.once('sub', 12, 0, .9)
    p.once('timp', 9, 0, .7, 48); p.beat('timp', 11, 'o.o.o.o.x.x.xxxx', .6, m=43); p.once('timp', 12, 0, .9, 48); p.once('cym_swell', 9, 0, .5); p.once('cym_swell', 12, 0, .7); p.once('rise', 9, 0, .7, 0, 12); p.once('taiko', 9, 0, .8); p.once('taiko', 12, 0, .95); p.pad('sweep', (1, 13), 'C3', 'G4', 3, .4)
    return p.mix(heart=(-6, 0, .1), tick=(-15, .3, .3), vc_spic=(-6, .3, .3), cb_spic=(-8, 0, .25), celli=(0, .15, .5), bassoon=(-11, -.2, .4), vln_trem=(-8, -.35, .6), vla_trem=(-10, .2, .5), clarinet=(-8, -.3, .6), horns=(-5, -.15, .5), bass=(-7, 0, .2), piano=(-9, 0, .5), gong=(-15, 0, .7), sub=(-6, 0, .1), timp=(-7, .1, .5), cym_swell=(-14, 0, .6), rise=(-15, 0, .5), taiko=(-7, 0, .4), sweep=(-16, 0, .7))


@piece
def tense_2():                                            # countdown: the key climbs a half step every four bars
    p = Piece('Countdown', 'tense_danger', 116, 'Dm Bb Gm A Ebm B Abm Bb Em C Am B Fm Db C7sus4@2 C7@2 Fm Fm', seed=32); p.outro = 16
    p.beat('tick', (1, 15), 'X.x.x.x.X.x.x.x.', .6, .8); p.beat('wood', (1, 15), '..x...x...x...x.', .35, .5); p.arp('marimba', (1, 15), 'D4', '0 1 2 1 0 1 2 1', .5, .5, .75, .3); p.arp('vc_pizz', (1, 8), 'D3', '0 - 1 - 2 - 1 -', .5, .6, .7); p.arp('vc_spic', (5, 15), 'C3', '0 0 0 1 0 0 2 1', .5, .55, .85, .25); p.arp('vla_spic', (9, 15), 'G3', '0 1 0 2 0 1 0 2 0 1 0 2 0 1 0 2', .25, .5, .75, .2)
    p.mel('violins', 'A4:3 Bb4:1 | D5:4 | Bb4:3 D5:1 | C#5:4 | Bb4:3 B4:1 | D#5:4 | B4:3 D#5:1 | D5:4 | B4:3 C5:1 | E5:4 | C5:2 E5:1 F#5:1 | D#5:4 | C5:2 Eb5:1 F5:1 | Ab5:4 | F5:2 E5:1 G5:1 | F5:4 | F5:3 r:1', 1, .4, .9)
    p.mel('clar_st', 'r:2 D5:.5 r:.5 F5:.5 r:.5 | r:2 F5:.5 r:.5 D5:.5 r:.5 | r:2 G5:.5 r:.5 D5:.5 r:.5 | r:2 E5:.5 r:.5 C#5:.5 r:.5', 1, .6); p.mel('horns', 'E4:2 G4:1 F#4:1 | E4:4 | A4:2 E4:2 | F#4:4 | Ab4:2 C5:1 Bb4:1 | Ab4:4 | Bb4:2 C5:2 | Ab4:4 | Ab4:3 r:1', 9, .6, .9); p.low('bass', (5, 17), 'E1', ((0, 'r', 4),), .55, .75); p.low('sbass', (9, 15), 'E1', ((0, 'r', .4), (.5, 'r', .4), (1, 'r', .4), (1.5, 'r', .4), (2, 'r', .4), (2.5, 'r', .4), (3, 'r', .4), (3.5, '8', .4)), .6)
    for b, m in ((1, 50), (5, 51), (9, 52), (13, 53), (16, 53)): p.once('timp', b, 0, .85, m); p.once('taiko', b, 0, .85); p.once('sub', b, 0, .7)
    p.beat('taiko', (9, 15), 'x.....x.x...x...', .6, .85); p.once('cym_swell', 13, 0, .6); p.once('rise', 12, 0, .8, 0, 16); p.once('cym_swell', 16, 0, .8); p.pad('vln_trem', (13, 15), 'F5', 'C6', 2, .7); p.stab('trombone', (13, 16), 'C4', 'Ab4', (0,), 3, .75, 3.5); p.once('gong', 16, 0, .5); p.beat('tick', (16, 17), 'X...x...x...x...|x...............', .5)
    return p.mix(tick=(-10, .2, .25), wood=(-15, -.3, .3), marimba=(-5, -.25, .35), vc_pizz=(-8, .3, .3), vc_spic=(-7, .3, .3), vla_spic=(-9, .1, .3), violins=(-1, -.25, .55), clar_st=(-8, .3, .5), horns=(-3, -.1, .5), bass=(-8, 0, .2), sbass=(-9, 0, 0), timp=(-6, 0, .5), taiko=(-6, 0, .35), sub=(-8, 0, .1), cym_swell=(-13, 0, .5), rise=(-14, 0, .4), vln_trem=(-9, -.4, .5), trombone=(-6, .3, .45), gong=(-14, 0, .6))


@piece
def curious_1():                                          # tiptoe mystery: clarinet, harp, celesta, plucked strings
    p = Piece('The Hidden Door', 'curious_mystery', 98, 'Em Em C B7 Em Am F#m7b5 B7 C D Em@2 A@2 Am@2 B7@2 Em Em', seed=41); p.outro = 13
    a = 'E4:.5 F#4:.5 G4:1 B4:1.5 A#4:.5 | B4:2 r:1 E5:1 | C5:1 B4:.5 A4:.5 G4:1 E4:1 | D#4:1.5 F#4:.5 B4:1 r:1'
    p.mel('clarinet', a, 1, .65); p.mel('clarinet', 'G4:.5 F#4:.5 G4:1 B4:1.5 E5:.5 | C5:1 E5:1 A5:1.5 G5:.5 | F#5:1 E5:.5 C5:.5 A4:1 C5:1 | B4:1.5 A4:.5 F#4:1 r:1', 5, .75)
    p.mel('oboe', 'G5:1.5 E5:.5 G5:1 C5:1 | A5:1.5 F#5:.5 D5:1 F#5:1 | G5:1 B4:1 C#5:1 E5:1 | C5:1 E5:1 D#5:1 F#5:1 | E5:3 r:1', 9, .7); p.mel('flute', a, 9, .01); p.ev.pop('flute')
    p.mel('celesta', 'r:2 r:.5 B5:.5 E6:1 | r:2 G6:.5 F#6:.5 E6:1 | r:2 r:.5 C6:.5 G5:1 | r:2 B5:.5 A5:.5 F#5:1 | r:2 r:.5 B5:.5 G6:1 | r:2 E6:.5 C6:.5 A5:1 | r:2 C6:.5 A5:.5 E5:1 | r:2 D#6:.5 B5:.5 F#5:1 | G5:.5 C6:.5 E6:1 r:2 | A5:.5 D6:.5 F#6:1 r:2 | r:4 | r:4 | E5:.5 G5:.5 B5:.5 E6:.5 G6:1 B6:1 | E6:2 r:2', 1, .5)
    p.arp('harp', (1, 12), 'E3', '0 - 2 1 3 - 2 1', .5, .45, .6); p.arp('vla_pizz', (1, 12), 'E3', '- 1 - 2 - 1 - 2', .5, .5, .65, .3); p.low('cb_pizz', (1, 12), 'E1', ((0, 'r', .8), (2, '5', .8), (3.5, 'a', .4)), .65); p.pad('violas', (5, 14), 'E3', 'C5', 2, .35, .55); p.pad('celli', (9, 14), 'E2', 'C4', 2, .45, .5); p.pad('halo', (1, 14), 'E4', 'E5', 2, .4)
    p.beat('bong_h', (3, 12), '..x...x...x..xx.', .4, .55); p.beat('bong_l', (3, 12), 'x.......x.......', .45); p.beat('shaker', (5, 12), 'o.x.o.x.o.x.o.x.', .35); p.once('triangle', 1, 0, .4); p.once('triangle', 5, 0, .4); p.once('triangle', 9, 0, .5); p.once('cym_swell', 9, 0, .35); p.low('cb_pizz', (13, 14), 'E1', ((0, 'r', 1),), .7); p.arp('harp', 13, 'E3', '0 1 2 3 4 5 6 7', .5, .55, .4); p.once('harp', 14, 0, .5, 52, 3)
    return p.mix(clarinet=(0, -.15, .5), oboe=(-2, .2, .5), celesta=(-7, .4, .6), harp=(-7, -.35, .5), vla_pizz=(-8, .25, .35), cb_pizz=(-5, 0, .2), violas=(-12, .1, .6), celli=(-10, .3, .5), halo=(-16, 0, .8), bong_h=(-14, .3, .25), bong_l=(-13, -.2, .25), shaker=(-18, .4, .2), triangle=(-19, .4, .6), cym_swell=(-18, 0, .6))


@piece
def curious_2():                                          # wonder of machines and space: glassy pulses, wide open harmony
    p = Piece('Inside the Machine', 'curious_mystery', 92, 'Dmaj9 E/D Dmaj9 E/D Bm9 C#m7 F#m7 E Dmaj9 E F#m7 Dmaj9@2 E@2 Amaj9 Amaj9', seed=42); p.outro = 13
    p.arp('marimba', (1, 12), 'A3', '0 2 1 3 2 1 3 2 0 2 1 3 2 1 4 2', .25, .4, .6, .2); p.arp('vibes', (3, 12), 'D4', '0 - 2 - - 3 - 1', .5, .45, .6, 1.5); p.arp('crystal', (5, 12), 'A4', '- - 2 - - 3 - -', .5, .4, .5, 1.5)
    p.mel('flute', 'r:2 F#5:1 E5:1 | G#5:3 E5:1 | C#5:1 E5:1 F#5:1 A5:1 | G#5:3.5 r:.5 | F#5:1.5 E5:.5 D5:1 F#5:1 | E5:2 G#5:2 | A5:1.5 G#5:.5 E5:1 C#5:1 | B4:3 r:1', 1, .55, .75); p.mel('violins', 'A5:2 F#5:1 E5:1 | G#5:2 B5:2 | C#6:1.5 B5:.5 A5:1 G#5:1 | F#5:1 E5:1 G#5:2 | A5:4 | B5:4', 9, .65, .8); p.mel('flute', 'F#5:4 | E5:4 | E5:4 | C#5:2 B4:2 | C#5:4 | E5:4', 9, .6, .4)
    p.low('sbass', (1, 14), 'A1', ((0, 'r', 3.4), (3.5, '8', .4)), .55); p.pad('warmpad', (1, 14), 'A3', 'A4', 3, .5); p.pad('celli', (5, 14), 'A2', 'E4', 2, .4, .65); p.pad('violas', (9, 14), 'C#4', 'C#5', 2, .5); p.pad('choir', (9, 14), 'E4', 'E5', 2, .45)
    p.beat('kick', (5, 12), 'x.......x.o.....', .6); p.beat('rim', (5, 12), '....x.......x..o', .4); p.beat('hat', (5, 12), 'o.xoo.xoo.xoo.xx', .3); p.beat('tick', (1, 12), 'x..x..x..x..x.x.', .35); p.once('cym_swell', 5, 0, .35); p.once('cym_swell', 9, 0, .55); p.once('sub', 9, 0, .6); p.once('sub', 5, 0, .4); p.once('triangle', 1, 0, .4); p.once('triangle', 13, 0, .4); p.arp('harp', (9, 12), 'A3', '0 1 2 3 4 5 6 5', .5, .45, .6); p.arp('harp', 13, 'A3', '0 1 2 3 4 5 6 7', .5, .5, .35); p.arp('vibes', 13, 'A4', '0 1 2 3 - - - -', .5, .5, .4, 3)
    return p.mix(marimba=(-5, -.3, .35), vibes=(-7, .35, .5), crystal=(-13, .5, .6), flute=(-1, .1, .55), violins=(-1, -.2, .55), sbass=(-6, 0, 0), warmpad=(-12, 0, .6), celli=(-9, .3, .5), violas=(-12, .1, .5), choir=(-12, 0, .9), kick=(-6, 0, .05), rim=(-15, .2, .3), hat=(-19, .35, .15), tick=(-20, -.4, .3), cym_swell=(-16, 0, .6), sub=(-9, 0, .1), triangle=(-19, .4, .6), harp=(-9, -.4, .5))


@piece
def calm_1():                                             # village morning: bamboo flute in a five-note raga, guitar, soft tabla
    p = Piece('Morning in the Village', 'calm_explain', 80, 'G G Em D G C Em D C G/B Am7 D Gadd9 G', seed=51); p.outro = 13
    p.arp('nylon', (1, 12), 'G2', '0 2 3 4 3 2 4 2', .5, .5, .6, d=1.2); p.arp('nylon', 13, 'G2', '0 2 3 4 5 4 3 2', .5, .5, .4, d=1.5); p.once('nylon', 14, 0, .5, 43, 4); p.once('nylon', 14, .05, .45, 59, 4); p.once('nylon', 14, .1, .45, 67, 4)
    a = 'D5~:1.5 E5:.5 D5:1 B4:1 | A4:.5 B4:.5 G4:2 r:1 | E5:1 G5:1 E5:.5 D5:.5 B4:1 | A4:3 r:1'
    p.mel('bansuri', a, 1, .6); p.mel('flute', a, 1, .6); b = 'D5~:1.5 E5:.5 G5:1 A5:1 | G5:1 E5:.5 D5:.5 E5:2 | B4:.5 D5:.5 E5:1 G5:.5 E5:.5 D5:1 | A4:1 B4:.5 A4:.5 D5:2'
    p.mel('flute', b, 5, .75); p.mel('bansuri', b, 5, .65); p.mel('violin', 'E5:1.5 G5:.5 E5:1 D5:1 | B4:1 D5:1 G5:2 | A5:1 G5:.5 E5:.5 C5:1 E5:1 | D5:3 r:1', 9, .65); p.mel('flute', 'r:2 G5:2 | r:2 B5:1 A5:1 | r:3 G5:1 | F#5:1 E5:1 D5:1 A4:1 | B4:1 D5:1 E5:1 D5:1 | G4:3.5', 9, .55)
    p.mel('celli', 'G3:4 | B3:4 | G3:4 | F#3:4 | G3:4 | E3:2 G3:2 | B3:4 | A3:2 F#3:2 | C4:4 | D4:4 | C4:4 | A3:2 F#3:2 | G3:4 | G3:4', 1, .35, .5); p.pad('violas', (5, 14), 'G3', 'D5', 2, .35, .5); p.pad('violins', (9, 13), 'D4', 'E5', 2, .4)
    p.low('abass', (3, 13), 'E1', ((0, 'r', 1.4), (2, '5', 1.4)), .5); p.beat('tb_na', (3, 12), '..o.x..o..o.x.o.', .4, .5); p.beat('tb_ge', (3, 12), 'x.....o.x.......', .5, .6); p.beat('tb_tin', (5, 12), '......x.......x.', .4); p.beat('shaker', (5, 12), 'o.x.o.x.o.x.o.x.', .3); p.arp('kalimba', (9, 12), 'G4', '0 - 2 1 - 3 - 2', .5, .4, .5); p.once('triangle', 1, 0, .3); p.once('triangle', 9, 0, .35); p.once('glock', 14, 1, .25, 91)
    return p.mix(flute=(-1, .1, .5), bansuri=(-5, .1, .55), nylon=(-4, -.25, .3), violin=(-3, -.2, .5), celli=(-9, .3, .5), violas=(-13, .15, .5), violins=(-13, -.3, .5), abass=(-8, 0, .05), tb_na=(-12, .25, .2), tb_ge=(-10, .1, .15), tb_tin=(-15, .25, .25), shaker=(-19, .4, .2), kalimba=(-13, -.4, .4), triangle=(-20, .4, .6), glock=(-18, .3, .7))


@piece
def calm_2():                                             # clear thinking: electric piano, plucked strings, friendly clarinet
    p = Piece('Now It Makes Sense', 'calm_explain', 94, 'Fmaj7 C/E Dm7 Bb Fmaj7 Am7 Gm7 C7sus4 Bbmaj7 F/A Gm7 C Dm7 Bb@2 C@2 Fadd9 F', seed=52); p.outro = 15
    p.stab('epiano', (1, 14), 'F3', 'E4', (0, 1.5, 2.5), 3, .5, 1.1); p.arp('harp', (1, 14), 'F3', '- 0 2 - 3 - 2 1', .5, .4, .55); p.arp('vla_pizz', (3, 14), 'F3', '0 - 1 - 2 - 1 -', .5, .5, .6); p.arp('marimba', (5, 14), 'C4', '- 1 - 2 - 0 - 2', .5, .4, .5)
    p.mel('clarinet', 'A4:1 C5:.5 A4:.5 G4:1 F4:1 | G4:2.5 r:.5 E4:.5 G4:.5 | A4:1 F4:1 A4:.5 C5:.5 D5:1 | D5:1 C5:.5 Bb4:.5 F4:1 r:1 | A4:1 C5:.5 D5:.5 E5:1 C5:1 | C5:1.5 A4:.5 E4:1 G4:1 | Bb4:1 D5:1 F5:1 D5:1 | C5:1.5 Bb4:.5 G4:1 r:1', 1, .55, .7)
    p.mel('violins', 'D5:1 F5:.5 D5:.5 A5:2 | C5:1 F5:1 A5:1 G5:1 | F5:1 D5:1 Bb4:1 D5:1 | E5:1 G5:2 E5:1 | F5:1 A5:1 D5:1 F5:1 | D5:1 F5:1 E5:1 G5:1 | A5:4 | A5:3 r:1', 9, .6, .55); p.mel('flute', 'r:2 F5:1 A5:1 | r:3 C6:1 | Bb5:1 A5:.5 G5:.5 F5:2 | G5:3 r:1 | A5:2 F5:2 | F5:2 G5:2 | C6:1 A5:1 G5:1 F5:1 | C5:3 r:1', 9, .55, .4)
    p.low('abass', (1, 14), 'E1', ((0, 'r', 1.3), (1.5, 'r', .4), (2.5, '5', 1), (3.5, 'a', .4)), .55); p.low('abass', (15, 16), 'E1', ((0, 'r', 3),), .5); p.pad('celli', (5, 16), 'C3', 'E4', 2, .4, .5); p.pad('violas', (9, 16), 'A3', 'C5', 2, .4)
    p.beat('kick', (5, 14), 'x.....o.x.......', .5); p.beat('rim', (5, 14), '....x.......x...', .35); p.beat('shaker', (3, 14), 'x.o.x.o.x.o.x.oo', .35); p.once('cym_swell', 9, 0, .3); p.arp('harp', 15, 'F3', '0 1 2 3 4 5 6 7', .5, .5, .35); p.stab('epiano', (15, 16), 'F3', 'E4', (0,), 3, .45, 3.5); p.once('glock', 16, 0, .3, 89); p.mel('glock', 'A5:1 r:3 | r:4 | F5:1 r:3 | r:4', 9, .3)
    return p.mix(epiano=(-5, -.15, .3), harp=(-8, -.4, .45), vla_pizz=(-10, .3, .3), marimba=(-10, .4, .35), clarinet=(-1, .1, .45), violins=(-3, -.25, .5), flute=(-5, .25, .55), abass=(-5, 0, .05), celli=(-11, .3, .5), violas=(-13, .1, .5), kick=(-8, 0, .05), rim=(-16, .2, .25), shaker=(-18, .35, .15), cym_swell=(-20, 0, .6), glock=(-17, .4, .6))


@piece
def money_1():                                            # cheeky counting tune
    p = Piece('Coins on the Table', 'money_playful', 112, 'C C F G C A7 Dm G7 C C/E F F#dim7 C/G Am Dm@2 G7@2 C', seed=61); p.outro = 15
    a = 'G4:.5 r:.5 C5:.5 E5:.5 D5:.5 C5:.5 A4:.5 r:.5 | G4:.5 r:.5 E4:.5 G4:.5 C5:1 r:1 | A4:.5 r:.5 C5:.5 F5:.5 E5:.5 D5:.5 C5:.5 r:.5 | B4:.5 D5:.5 G5:.5 F5:.5 D5:1 r:1'
    b = 'E5:.5 r:.5 G5:.5 E5:.5 C5:.5 D5:.5 E5:1 | C#5:.5 E5:.5 A5:.5 G5:.5 E5:1 r:1 | F5:.5 r:.5 D5:.5 F5:.5 A5:.5 G5:.5 F5:.5 D5:.5 | B4:.5 D5:.5 F5:.5 B5:.5 G5:1 r:1'
    p.mel('marimba', a, 1, .7, leg=.8); p.mel('marimba', b, 5, .75, leg=.8); p.mel('clar_st', b, 5, .6, leg=.6); p.mel('marimba', a, 9, .6, leg=.8)
    p.mel('flute_st', 'G5:.5 r:.5 C6:.5 E6:.5 D6:.5 C6:.5 A5:.5 r:.5 | G5:.5 r:.5 E5:.5 G5:.5 C6:1 r:1 | A5:.5 r:.5 C6:.5 F6:.5 E6:.5 D6:.5 C6:.5 r:.5 | A5:.5 C6:.5 Eb6:.5 C6:.5 A5:.5 r:1.5', 9, .7, leg=.6); p.mel('violins', 'E5:1.5 G5:.5 C6:1 G5:1 | A5:1.5 G5:.5 E5:1 C5:1 | F5:1 A5:1 G5:1 B5:1 | C6:1 r:3', 13, .75); p.mel('marimba', 'E5:.5 G5:.5 C5:.5 E5:.5 G5:.5 E5:.5 C5:1 | C5:.5 E5:.5 A4:.5 C5:.5 E5:.5 C5:.5 A4:1 | F5:.5 D5:.5 A4:.5 D5:.5 G5:.5 F5:.5 D5:.5 B4:.5 | C5:1 r:3', 13, .75, leg=.8)
    p.low('cb_pizz', (1, 15), 'E1', ((0, 'r', .6), (1, '5', .5), (2, 'r', .6), (3, '5', .5)), .7); p.stab('vla_pizz', (1, 15), 'E3', 'C5', (.5, 1.5, 2.5, 3.5), 3, .55, .3); p.stab('nylon', (5, 15), 'G3', 'G4', (.5, 1.5, 2.5, 3.5), 3, .5, .3); p.low('bsn_st', (9, 14), 'G2', ((0, 'r', .4), (2, '5', .4), (3.5, 'a', .3)), .6); p.arp('vln_pizz', (9, 14), 'E4', '0 - 1 2 - 1 2 -', .5, .5)
    p.beat('shaker', (1, 15), 'x.oxx.oxx.oxx.ox', .4); p.beat('snap', (3, 14), '....x.......x...', .5); p.beat('kick', (5, 14), 'x.......x.......', .5); p.beat('wood', (1, 14), '......x.......xx|..........x...x.', .45); p.beat('tamb', (9, 14), '..x...x...x...x.', .4); p.beat('bell', (1, 14), 'x...............|................|................|................', .35)
    p.stab('nylon', 16, 'G3', 'G4', (0,), 3, .7, .6); p.once('cb_pizz', 16, 0, .9, 36, 1); p.once('bsn_st', 16, 0, .8, 48, .4); p.once('triangle', 16, 0, .6); p.stab('vla_pizz', 16, 'E3', 'C5', (0,), 3, .8, .5); p.once('glock', 16, 0, .5, 84); p.mel('glock', 'r:3 G6:.5 C7:.5 | r:4 | r:3 A6:.5 C7:.5 | r:4', 1, .35)
    return p.mix(marimba=(0, -.1, .3), clar_st=(-4, .3, .35), flute_st=(-3, .25, .4), violins=(-4, -.25, .4), cb_pizz=(-3, 0, .15), vla_pizz=(-7, .2, .25), nylon=(-9, -.35, .2), bsn_st=(-6, .15, .3), vln_pizz=(-11, -.4, .3), shaker=(-17, .4, .1), snap=(-12, -.2, .3), kick=(-9, 0, .05), wood=(-15, .35, .25), tamb=(-19, .3, .2), bell=(-20, -.3, .3), triangle=(-18, .4, .5), glock=(-14, .4, .5))


@piece
def money_2():                                            # sneaky bassoon: the money that quietly disappears
    p = Piece('Where Did It Go', 'money_playful', 104, 'Gm Gm D7/F# Gm Cm Gm A7 D7 Bb F/A Gm D7 Eb Cm@2 D7@2 Gm Gm', seed=62, swing=.12); p.outro = 15
    a = 'G2:.5 r:.5 Bb2:.5 D3:.5 G3:.5 r:.5 F#3:.5 G3:.5 | Bb3:.5 A3:.5 G3:.5 D3:.5 Bb2:1 r:1 | A2:.5 r:.5 C3:.5 D3:.5 F#3:.5 r:.5 A3:.5 F#3:.5 | G3:.5 D3:.5 Bb2:.5 A2:.5 G2:1 r:1'
    p.mel('bsn_st', a, 1, .75, leg=.8, tr=0); p.mel('bsn_st', a, 9, .01); p.ev['bsn_st'] = [e for e in p.ev['bsn_st'] if e[0] < 32]
    p.mel('clar_st', 'r:4 | r:2 D5:.5 r:.5 G4:.5 r:.5 | r:4 | r:2 Bb4:.5 r:.5 D5:.5 r:.5 | Eb5:.5 r:.5 D5:.5 C5:.5 G4:.5 r:.5 C5:.5 Eb5:.5 | D5:.5 C5:.5 Bb4:.5 A4:.5 G4:1 r:1 | C#5:.5 r:.5 E5:.5 G5:.5 E5:.5 r:.5 C#5:.5 A4:.5 | D5:.5 F#5:.5 A5:.5 F#5:.5 D5:1 r:1', 1, .7, leg=.7); p.mel('bsn_st', 'C3:.5 r:.5 Eb3:.5 r:.5 G3:.5 r:.5 C3:.5 r:.5 | Bb2:.5 r:.5 D3:.5 r:.5 G3:.5 r:.5 D3:.5 r:.5 | A2:.5 r:.5 C#3:.5 r:.5 E3:.5 r:.5 G3:.5 r:.5 | D3:.5 r:.5 F#3:.5 r:.5 A3:.5 r:.5 C4:.5 r:.5', 5, .6)
    p.mel('violins', 'D5:1.5 F5:.5 Bb5:1 A5:.5 G5:.5 | F5:1.5 C5:.5 A5:2 | G5:1 D5:.5 G5:.5 Bb5:1 G5:1 | F#5:1 A5:1 D5:2 | G5:1.5 Bb5:.5 Eb5:1 G5:1 | Eb5:1 G5:1 F#5:1 A5:1 | G5:1 r:3', 9, .7, .8); p.mel('xylo', 'r:2 F5:.5 D5:.5 Bb4:.5 F5:.5 | r:2 C6:.5 A5:.5 F5:.5 C5:.5 | r:2 D6:.5 Bb5:.5 G5:.5 D5:.5 | r:2 F#5:.5 A5:.5 C6:.5 A5:.5 | r:2 Bb5:.5 G5:.5 Eb5:.5 Bb4:.5 | C6:.5 G5:.5 Eb5:.5 C5:.5 D5:.5 F#5:.5 A5:.5 C6:.5', 9, .6); p.mel('bsn_st', 'Bb2:.5 r:.5 D3:.5 F3:.5 Bb3:.5 r:.5 F3:.5 r:.5 | A2:.5 r:.5 C3:.5 F3:.5 A3:.5 r:.5 F3:.5 r:.5 | G2:.5 r:.5 Bb2:.5 D3:.5 G3:.5 r:.5 D3:.5 r:.5 | F#3:.5 r:.5 D3:.5 A2:.5 D3:.5 r:.5 C3:.5 r:.5 | Eb3:.5 r:.5 G3:.5 Bb3:.5 G3:.5 r:.5 Eb3:.5 r:.5 | C3:.5 Eb3:.5 G3:.5 r:.5 D3:.5 F#3:.5 A3:.5 r:.5 | G3:.5 r:.5 D3:.5 r:.5 Bb2:.5 A2:.5 G2:.5 r:.5 | G2:1 r:3', 9, .7)
    p.low('cb_pizz', (1, 14), 'E1', ((0, 'r', .6), (2, '5', .6)), .7); p.stab('nylon', (1, 14), 'G3', 'G4', (1, 3), 3, .55, .3); p.stab('vla_pizz', (3, 14), 'F3', 'D5', (1, 3), 3, .55, .3); p.stab('piano', (5, 14), 'D3', 'D4', (1, 3), 3, .45, .3); p.low('tuba_st', (9, 14), 'G1', ((0, 'r', .5), (2, '5', .5)), .6); p.stab('mutetpt', (9, 14), 'D4', 'C5', (1.5, 3.5), 3, .5, .3)
    p.beat('rim', (1, 14), '....x.......x...', .45); p.beat('hat', (3, 14), 'x.xxx.xxx.xxx.xx', .3); p.beat('kick', (5, 14), 'x.......x.......', .5); p.beat('snap', (1, 14), '....x.......x...', .45); p.beat('castanet', (4, 14), '..............xx|................', .4); p.beat('wood', 2, '............x.x.', .5); p.once('cb_pizz', 15, 0, .8, 31, 1); p.once('cb_pizz', 15, 3, .7, 38, 1); p.once('cb_pizz', 16, 0, .9, 31, 1.5); p.stab('nylon', 16, 'G3', 'G4', (0,), 3, .6, .6); p.once('xylo', 15, 2, .6, 74, .4); p.once('xylo', 16, 0, .7, 79, .4); p.once('triangle', 16, 0, .5); p.once('clar_st', 16, 0, .6, 67, .4)
    return p.mix(bsn_st=(0, -.1, .3), clar_st=(-2, .3, .35), violins=(-2, -.25, .4), xylo=(-9, .4, .35), cb_pizz=(-3, 0, .15), nylon=(-9, -.35, .2), vla_pizz=(-9, .2, .25), piano=(-11, .1, .25), tuba_st=(-9, 0, .2), mutetpt=(-12, .35, .3), rim=(-15, .1, .2), hat=(-20, .35, .1), kick=(-9, 0, .05), snap=(-13, -.2, .3), castanet=(-19, -.4, .3), wood=(-15, .35, .3), triangle=(-19, .4, .5))


@piece
def reveal_1():                                           # whisper to thunder: the drop is on bar 7
    p = Piece('The Truth', 'big_reveal', 78, 'Em C Am B7sus4@2 B7@2 Em/G C@2 D@2 Em Cmaj7 G D/F# Em C G/B@2 D@2 Em', seed=71); p.outro = 12
    p.arp('piano', (1, 6), 'E3', '0 - 2 - 1 - 2 -', .5, .35, .65, d=1); p.low('piano', (1, 13), 'B1', ((0, 'r', 4),), .5, .8); p.mel('piano', 'B4:3 r:1 | G4:2 E4:1 G4:1 | A4:3 C5:1 | B4:2 A4:2', 1, .5)
    p.mel('celli', 'r:4 | r:2 G3:2 | A3:2 C4:2 | E4:2 D#4:2 | E4:2 G4:2 | G4:1 E4:1 F#4:1 A4:1', 1, .5, .85); p.pad('vln_trem', (3, 6), 'E4', 'B4', 2, .25, .8); p.pad('violas', (4, 6), 'E3', 'B4', 3, .4, .8)
    p.mel('horns', 'B4>:2 G4:1 F#4:1 | E4:2.5 G4:.5 B4:1 | D4:2 G4:1 B4:1 | A4:3 F#4:1 | G4:1.5 F#4:.5 E4:1 B4:1', 7, .85, .95); p.mel('violins', 'B5>:2 G5:1 F#5:1 | E5:2.5 G5:.5 B5:1 | D5:1 G5:1 D6:2 | A5:3 F#5:1 | G5:1.5 F#5:.5 E5:1 B5:1 | C6:2 B5:.5 A5:.5 G5:1 | D5:1 G5:1 F#5:1 A5:1 | E5:4', 7, .85, .7); p.mel('trumpet', 'E5:3 r:1 | G5:3 r:1 | D5:2 G5:2 | F#5:3 r:1 | E5:2 G5:2 | G5:3 r:1', 7, .75); p.mel('choir', 'r:4', 1, .1); p.pad('choir', (7, 13), 'E4', 'B5', 4, .85, .5); p.pad('trombone', (7, 12), 'B3', 'G4', 3, .75); p.low('tuba', (7, 13), 'F1', ((0, 'r', 4),), .75); p.low('bass', (5, 13), 'E1', ((0, 'r', 4),), .55, .8); p.pad('violas', (7, 13), 'G3', 'E5', 3, .7, .5)
    p.arp('vc_spic', (5, 11), 'E3', '0 0 1 0 2 0 1 0 0 0 1 0 2 0 1 2', .25, .45, .8, .25); p.arp('harp', (7, 11), 'E3', '0 1 2 3 4 5 6 7 8 7 6 5 4 3 2 1', .25, .6)
    p.beat('taiko', (5, 6), 'o.......o.......|x...x...x.x.xxxx', .6); p.beat('taiko', (7, 11), 'X..x..x.X..x..xx', .9); p.beat('timp', 6, 'o.o.o.o.x.x.xxxx', .6, m=47)
    for b, m in ((7, 52), (8, 48), (9, 55), (10, 54), (11, 52), (12, 48), (13, 52)): p.once('timp', b, 0, .9, m)
    p.once('sub', 7, 0, 1); p.once('sub', 1, 0, .4); p.once('crash', 7, 0, .9); p.once('cym_swell', 7, 0, .95); p.once('rise', 5, 0, .9, 0, 8); p.once('gong', 7, 0, .7); p.once('bdrum', 7, 0, 1); p.once('bdrum', 11, 0, .8); p.once('bdrum', 13, 0, .9); p.once('cym_swell', 11, 0, .5); p.once('sub', 13, 0, .8)
    return p.mix(piano=(-4, 0, .5), celli=(-2, .25, .5), vln_trem=(-9, -.35, .6), violas=(-9, .1, .55), horns=(.5, -.15, .45), violins=(.5, -.3, .5), trumpet=(-5, .25, .45), choir=(-6.5, 0, .8), trombone=(-7, .3, .45), tuba=(-8, 0, .3), bass=(-7, 0, .2), vc_spic=(-7, .3, .3), harp=(-11, -.4, .5), taiko=(-3, 0, .35), timp=(-5, .1, .45), sub=(-6, 0, .1), crash=(-13, 0, .5), cym_swell=(-10, 0, .5), rise=(-12, 0, .4), gong=(-13, 0, .6), bdrum=(-6, 0, .35))


@piece
def reveal_2():                                           # curtain rises: dark question, then the same tune opens in the major key
    p = Piece('The Curtain Rises', 'big_reveal', 100, 'Dm Dm Bb Gm Dm/F Gm A7sus4 A7 D A/C# Bm G D/F# Em7 G@2 A@2 D D', seed=72); p.outro = 16
    p.arp('harp', (1, 8), 'D3', '0 1 2 3 4 3 2 1', .5, .45, .75); p.arp('harp', (9, 15), 'D3', '0 1 2 3 4 5 6 7 8 7 6 5 4 3 2 1', .25, .6, .7); p.arp('piano', (3, 8), 'D4', '0 2 1 2 0 2 1 2', .5, .35, .7, d=.6); p.arp('celesta', (1, 4), 'D5', '- - 1 - - 2 - -', .5, .45)
    q = 'D4:1 A4:2 G4:1 | F4:1.5 E4:.5 D4:2 | F4:1 D5:2 C5:1 | Bb4:2 G4:2 | A4:1 F4:1 D5:2 | Bb4:1 D5:1 G5:2 | E5:2 D5:2 | C#5:2 E5:2'
    p.mel('oboe', q, 1, .6, .8); p.mel('celli', 'D3:4 | D3:4 | Bb2:4 | G2:4 | F3:4 | G3:4 | A3:4 | A3:2 G3:2', 1, .45, .8); p.pad('vln_trem', (5, 8), 'D4', 'E5', 2, .3, .85); p.pad('violas', (3, 8), 'D3', 'A4', 2, .35, .75)
    m = 'D5>:1 A5:2 G5:1 | E5:1.5 F#5:.5 A5:2 | F#5:1 D6:2 C#6:1 | B5:2 G5:1 B5:1 | A5:1 F#5:1 D6:2 | B5:1 G5:1 E5:1 G5:1 | B5:1 D6:1 C#6:1 E6:1 | D6:4 | D6:3 r:1'
    p.mel('violins', m, 9, .85, .9); p.mel('trumpet', 'D5>:1 A5:2 G5:1 | E5:1.5 F#5:.5 A5:2 | F#5:2 D5:2 | G5:3 r:1 | F#5:1 A5:1 F#5:2 | G5:2 E5:2 | G5:2 A5:2 | A5:3 r:1', 9, .8); p.mel('horns', 'F#4:2 D4:2 | E4:2 C#4:2 | D4:1 F#4:2 E4:1 | D4:2 B3:2 | F#4:2 A4:2 | G4:2 E4:2 | D4:2 E4:2 | F#4:4 | F#4:3 r:1', 9, .8)
    p.pad('choir', (9, 17), 'D4', 'A5', 4, .8, .7); p.pad('violas', (9, 17), 'F#3', 'D5', 3, .65); p.pad('trombone', (9, 16), 'A3', 'F#4', 3, .7); p.low('tuba', (9, 17), 'F#1', ((0, 'r', 4),), .7); p.low('bass', (5, 17), 'E1', ((0, 'r', 4),), .5, .75); p.arp('vla_spic', (9, 15), 'D4', '0 1 2 1 0 1 2 1 0 1 2 1 0 1 2 1', .25, .6, .7, .2); p.arp('vc_spic', (5, 15), 'D3', '0 0 1 0 2 0 1 0', .5, .5, .8, .25)
    p.beat('timp', 8, 'o.o.o.o.x.x.xxxx', .6, m=45); p.once('cym_swell', 9, 0, .9); p.once('crash', 9, 0, .8); p.once('sub', 9, 0, .9); p.once('rise', 7, 0, .8, 0, 8); p.beat('taiko', (7, 8), 'o...o...o...o...|x...x...x.x.xxxx', .6); p.beat('taiko', (9, 15), 'X..x..x.X.....xx', .8); p.beat('snare', (9, 15), '....x.......x.oo', .5); p.once('cym_swell', 13, 0, .6); p.once('cym_swell', 16, 0, .8); p.once('crash', 16, 0, .8); p.once('bdrum', 9, 0, 1); p.once('bdrum', 16, 0, .95); p.beat('glock', (9, 15), 'x...............', .45, m=86); p.once('triangle', 9, 0, .5)
    for b, k in ((9, 50), (11, 47), (13, 54), (15, 55), (16, 50), (17, 50)): p.once('timp', b, 0, .85, k)
    return p.mix(harp=(-7, -.4, .45), piano=(-8, .1, .4), celesta=(-13, .4, .6), oboe=(-1, .1, .5), celli=(-6, .3, .5), vln_trem=(-9, -.35, .6), violas=(-10, .1, .5), violins=(1.2, -.25, .45), trumpet=(-4, .25, .45), horns=(-5, -.1, .5), choir=(-6, 0, .85), trombone=(-9, .3, .45), tuba=(-9, 0, .3), bass=(-8, 0, .2), vla_spic=(-11, .15, .3), vc_spic=(-8, .3, .3), timp=(-6, .1, .45), cym_swell=(-11, 0, .5), crash=(-14, 0, .5), sub=(-7, 0, .1), rise=(-13, 0, .4), taiko=(-5, 0, .35), snare=(-12, .05, .4), bdrum=(-7, 0, .35), glock=(-15, .4, .6), triangle=(-19, .4, .6))


@piece
def epic_1():                                             # anthem of getting up again
    p = Piece('We Rise', 'epic_inspiring', 92, 'D A/C# Bm G D/F# G A D D A/C# Bm G D/F# G@2 A@2 D Dadd9', seed=81); p.outro = 15
    p.arp('piano', (1, 8), 'D3', '0 2 3 2 4 2 3 2', .5, .45, .65, d=.8); p.arp('vla_spic', (3, 14), 'D4', '0 1 2 1 0 1 2 1 0 1 2 1 0 1 2 1', .25, .4, .75, .2); p.arp('vc_spic', (5, 14), 'D3', '0 0 1 0 2 0 1 0', .5, .5, .8, .25)
    a = 'F#4:1 A4:1.5 G4:.5 F#4:1 | E4:3 C#4:1 | D4:1 F#4:1 B4:1.5 A4:.5 | G4:3 r:1 | A4:1 D5:1.5 C#5:.5 A4:1 | B4:1.5 A4:.5 G4:1 D4:1 | E4:1 A4:2 G4:1 | F#4:3 r:1'
    p.mel('horns', a, 1, .6, .85); p.mel('celli', 'D3:4 | C#3:4 | B2:4 | G2:4 | F#3:4 | G3:4 | A3:4 | D3:2 F#3:2', 1, .4, .7)
    p.mel('violins', 'F#5>:1 A5:1.5 G5:.5 F#5:1 | E5:3 A5:1 | B5:1 F#5:1 D6:1.5 C#6:.5 | B5:3 G5:1 | A5:1 D6:1.5 C#6:.5 A5:1 | B5:1 G5:1 A5:1 C#6:1 | D6:4 | D6:3 r:1', 9, .85, .9); p.mel('trumpet', 'D5:2 F#5:2 | E5:3 r:1 | F#5:2 B4:2 | D5:3 r:1 | F#5:2 A5:2 | G5:2 E5:2 | F#5:4 | A5:3 r:1', 9, .75); p.mel('horns', 'A4:2 D4:2 | A4:2 E4:2 | F#4:2 B4:2 | B4:2 D4:2 | A4:2 F#4:2 | G4:2 A4:2 | A4:4 | F#4:3 r:1', 9, .8)
    p.pad('choir', (9, 16), 'D4', 'A5', 4, .75); p.pad('violas', (5, 16), 'A3', 'D5', 2, .45, .7); p.pad('trombone', (9, 15), 'A3', 'F#4', 3, .65); p.low('bass', (3, 16), 'E1', ((0, 'r', 4),), .5, .75); p.low('tuba', (9, 16), 'F#1', ((0, 'r', 4),), .65); p.pad('polypad', (1, 8), 'D4', 'D5', 3, .4)
    p.beat('taiko', (5, 8), 'x.......x.......|x.......x.....xx', .5, .75); p.beat('taiko', (9, 14), 'X..x..x.X..x..xx', .8); p.beat('snare', (7, 14), 'x.ooxoo.x.ooxoxo', .3, .55); p.beat('kick', (9, 14), 'x.......x.......', .7); p.once('cym_swell', 9, 0, .85); p.once('crash', 9, 0, .7); p.once('sub', 9, 0, .7); p.once('cym_swell', 5, 0, .4); p.once('cym_swell', 15, 0, .8); p.once('crash', 15, 0, .8); p.once('rise', 8, 0, .5, 0, 4); p.once('bdrum', 9, 0, .9); p.once('bdrum', 15, 0, .95); p.beat('timp', 8, '........o.o.xxxx', .6, m=45); p.arp('harp', (9, 14), 'D4', '0 1 2 3 4 5 4 3', .5, .5); p.beat('glock', (9, 14), 'x.......x.......', .4, m=81)
    for b, k in ((9, 50), (11, 47), (13, 54), (15, 50), (16, 50)): p.once('timp', b, 0, .8, k)
    return p.mix(piano=(-6, 0, .4), vla_spic=(-10, .15, .3), vc_spic=(-7, .3, .3), horns=(-1, -.15, .45), celli=(-7, .3, .5), violins=(1.5, -.25, .45), trumpet=(-5, .25, .45), choir=(-7, 0, .85), violas=(-11, .1, .5), trombone=(-9, .3, .45), bass=(-8, 0, .2), tuba=(-10, 0, .3), polypad=(-15, 0, .6), taiko=(-5, 0, .35), snare=(-13, .05, .4), kick=(-7, 0, .1), cym_swell=(-12, 0, .5), crash=(-15, 0, .5), sub=(-8, 0, .1), rise=(-15, 0, .4), bdrum=(-7, 0, .35), timp=(-7, .1, .45), harp=(-13, -.4, .5), glock=(-17, .4, .6))


@piece
def epic_2():                                             # Tamil festival of victory: raga tune on sitar and violin, folk drums, full orchestra (6/8)
    p = Piece('Festival of Light', 'epic_inspiring', 212, 'D D A D Bm A D A D D Bm A G D/F# A A D Bm A D D D', bar=6, seed=82); p.outro = 21
    a = 'D4:2 F#4:1 A4:2 F#4:1 | E4:2 D4:1 F#4:3 | E4:1 F#4:1 A4:1 C#5:2 A4:1 | D5:3 A4:3 | B4:2 D5:1 C#5:2 B4:1 | A4:3 E4:3 | F#4:2 A4:1 D5:2 A4:1 | E4:3 r:3'
    b = 'F#5:2 A5:1 F#5:2 E5:1 | D5:2 E5:1 F#5:3 | D5:2 F#5:1 B5:2 A5:1 | C#5:3 E5:3 | B4:2 D5:1 G5:2 D5:1 | A5:3 F#5:3 | E5:2 F#5:1 A5:2 C#6:1 | E5:3 A5:3 | D6:3 A5:2 F#5:1 | B5:2 F#5:1 D5:3 | E5:1 A5:1 C#6:1 E6:2 C#6:1 | D6:6 | F#5:1 A5:1 D6:1 A5:1 F#5:1 D5:1 | D6:3 r:3'
    p.mel('sitar', a, 1, .75); p.mel('violin', a, 1, .6, tr=12); p.mel('violins', b, 9, .85, .9); p.mel('sitar', b, 9, .7, tr=-12); p.mel('trumpet', 'r:6 | r:6 | r:6 | r:6 | D5:3 G5:3 | F#5:3 A5:3 | E5:3 A5:3 | E5:6 | F#5:3 D5:3 | F#5:3 B4:3 | E5:3 A5:3 | F#5:6 | F#5:6 | A5:3 r:3', 9, .75)
    p.mel('horns', 'A4:6 | F#4:6 | F#4:3 B4:3 | A4:6 | G4:3 B4:3 | A4:6 | A4:3 C#5:3 | C#5:6 | A4:6 | B4:6 | C#5:6 | A4:6 | A4:6 | F#4:3 r:3', 9, .7); p.pad('choir', (13, 22), 'D4', 'A5', 4, .7); p.pad('violas', (5, 22), 'A3', 'D5', 2, .45, .65); p.pad('celli', (5, 22), 'D3', 'D4', 2, .5, .7); p.low('bass', (5, 22), 'E1', ((0, 'r', 6),), .6); p.low('tuba', (13, 22), 'F#1', ((0, 'r', 6),), .6)
    p.arp('santoor', (1, 20), 'D4', '0 2 1 3 2 1', 1, .45, .6); p.arp('nylon', (5, 20), 'D3', '0 1 2 3 2 1', 1, .5); p.arp('vla_spic', (9, 20), 'D4', '0 1 2 0 1 2', 1, .55, .7, .25); p.low('abass', (5, 20), 'E1', ((0, 'r', 2.4), (3, '5', 2)), .6)
    p.beat('tb_dha', (1, 20), 'x.....', .6, .8); p.beat('tb_na', (1, 20), '..x.xx', .5, .65); p.beat('tb_ge', (1, 20), '...x..', .6); p.beat('taiko', (5, 20), 'X..x.x', .6, .85); p.beat('stick', (9, 20), 'x.xxxx|x.xx.x', .5); p.beat('conga_hi', (9, 20), '..x..x', .5); p.beat('tamb', (5, 20), 'x.xx.x', .45); p.beat('clap', (13, 20), '...x..', .6); p.beat('bell', (9, 20), 'x..x..', .3)
    for q in (9, 17): p.once('crash', q, 0, .6); p.once('cym_swell', q, 0, .6); p.once('bdrum', q, 0, .8)
    p.beat('taiko', 21, 'xxxxxx', .8); p.once('crash', 21, 0, .8); p.once('cym_swell', 21, 0, .8); p.once('bdrum', 21, 0, .9); p.once('timp', 21, 0, .8, 50); p.once('timp', 22, 0, .9, 50); p.once('taiko', 22, 0, 1); p.once('crash', 22, 0, .8); p.once('timp', 13, 0, .7, 55); p.once('timp', 17, 0, .7, 50); p.beat('glock', (17, 20), 'x..x..', .4, m=86)
    return p.mix(sitar=(-4, .2, .4), violin=(-1, -.15, .5), violins=(0, -.25, .5), trumpet=(-6, .25, .45), horns=(-6, -.1, .5), choir=(-9, 0, .85), violas=(-12, .1, .5), celli=(-10, .3, .5), bass=(-9, 0, .2), tuba=(-11, 0, .3), santoor=(-10, -.4, .4), nylon=(-12, .4, .25), vla_spic=(-12, .1, .3), abass=(-8, 0, .05), tb_dha=(-7, .1, .15), tb_na=(-10, .2, .2), tb_ge=(-10, .1, .15), taiko=(-5, 0, .3), stick=(-13, .35, .2), conga_hi=(-13, -.3, .2), tamb=(-18, .4, .2), clap=(-13, 0, .35), bell=(-23, -.3, .3), crash=(-16, 0, .5), cym_swell=(-14, 0, .5), bdrum=(-8, 0, .35), timp=(-8, .1, .45), glock=(-18, .4, .6))
