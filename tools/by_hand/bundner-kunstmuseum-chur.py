"""Bündner Kunstmuseum Chur, Bahnhofstrasse 35: the Villa Planta (1876) and, across a lane, the block of 2016 by Barozzi Veiga. They join below ground.

The villa is nearly square, two tall storeys on a cellar, with a low hipped roof cut off flat and an eight-sided cupola in the middle. Its west front
has a two-storey columned porch between two glazed verandas; a double stair leads to the old south door. The block is a plain box on a concrete base,
with a tall door frame standing out from its south side.

Measured: plan and every roof height, from swisstopo's lidar surface (2020), above the pavement at the block's door (591.5 m above sea): rim of the
block 19.8 m, its roof deck 17.9, door frame 7.4; villa eaves 13.3, flat roof 15.3, cupola 19.4, verandas 7.4. The villa's own forecourt lies about 1 m
higher than that pavement. OpenStreetMap's outlines agree to within half a metre for the villa and one metre for the block. Years from the federal
register of buildings; architects from the captions of the photographs (Barozzi Veiga).
Estimated from photographs: the porch's floors and columns, the drum of the cupola, how far the door lies back in its frame (drawn at the wall). Left out: the rooflights in the
villa's eaves, the cupola's spike, the solar panels and plant on the block, and the garden pavilions.

`along` runs east (bearing 79.7), `out` south, towards Grabenstrasse.
"""
import math

B = 79.7


def draw(h):
    s = h.site(B, 46.85121, 9.53237)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def plane(ring, low, high, a, o):
        """A roof slope from `low` up to `high`, falling towards (a, o)."""
        q = h.part(s.ring(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    # the villa: body, eaves to flat top
    box(-10.3, 9.4, -25.5, .4, 13.3)
    e, f = 13.3, 15.3
    plane([(-10.3, -25.5), (9.4, -25.5), (1.8, -19.9), (-5.5, -19.9)], e, f, 0, -1)
    plane([(-10.3, .4), (9.4, .4), (1.8, -6.3), (-5.5, -6.3)], e, f, 0, 1)
    plane([(9.4, -25.5), (9.4, .4), (1.8, -6.3), (1.8, -19.9)], e, f, 1, 0)
    plane([(-10.3, -25.5), (-5.5, -19.9), (-5.5, -13), (-10.3, -17.5)], e, f, -1, 0)
    plane([(-10.3, .4), (-5.5, -6.3), (-5.5, -13), (-10.3, -8.3)], e, f, -1, 0)
    box(-5.5, 1.8, -19.9, -6.3, f, e)
    box(1.8, 7, -17.8, -15, f, e)
    box(1.8, 7, -10, -7.6, f, e)
    # the roof running out over the porch
    plane([(-12.2, -17.5), (-10.3, -17.5), (-5.5, -13), (-7.8, -13)], e, f, 0, -1)
    plane([(-12.2, -8.3), (-10.3, -8.3), (-5.5, -13), (-7.8, -13)], e, f, 0, 1)
    plane([(-12.2, -17.5), (-12.2, -8.3), (-7.8, -13)], e, f, -1, 0)
    # the cupola
    c = [(-.6 + 2.75 * math.cos(math.radians(22.5 + 45 * i)), -12.5 + 2.75 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    p.append(h.part(s.ring(c), f, 17.3))
    p.append(h.part(s.ring(c), 17.3, 19.4, 2.1, 'dome'))
    # the porch on the west front: floor, upper floor, roof, corner piers and columns
    box(-14.6, -10.3, -17.5, -8.3, 2.6)
    box(-14.6, -10.3, -17.5, -8.3, 7.7, 6.6)
    box(-14.6, -10.3, -17.5, -8.3, 13.3, 11.3)
    for lo, hi in ((2.6, 6.6), (7.7, 11.3)):
        for o in (-17.5, -9.2):
            box(-14.6, -13.7, o, o + .9, hi, lo)
        for o in (-15.6, -13.8, -12, -10.2):
            p.append(h.part(s.circle(-14.1, o, .3, 10), lo, hi))
    for i in range(4):
        box(-17.4 + .7 * i, -14.6, -16.3, -9.5, round(1.25 + .35 * i, 2))
    # the verandas on either side of it
    box(-14.7, -10.3, -25.5, -17.5, 7.4)
    box(-14.7, -10.3, -8.3, .4, 7.4)
    # the double stair to the south door
    p.append(h.part(s.ring([(-2.4, .4), (1.6, .4)] + [(-.4 + 2 * math.cos(math.radians(t)), 1.6 + 2 * math.sin(math.radians(t))) for t in range(0, 181, 15)]), 0, 2.6))
    plane([(-5.4, .4), (-2.4, .4), (-2.4, 1.9), (-5.4, 1.9)], .8, 2.6, -1, 0)
    plane([(1.6, .4), (4.6, .4), (4.6, 1.9), (1.6, 1.9)], .8, 2.6, 1, 0)
    # the block of 2016: its walls up to the rim, the deck inside, and the door frame
    q = h.part(s.box(20.1, 39.1, -20.9, -2.4), 0, 19.8)
    q[0].append(s.box(21, 38.2, -20, -3.3))
    p.append(q)
    box(21, 38.2, -20, -3.3, 17.9)
    box(27.5, 27.9, -2.4, -.7, 7.4)
    box(31.1, 31.5, -2.4, -.7, 7.4)
    box(27.9, 31.1, -2.4, -.7, 7.4, 7)
    villa = [(-14.7, -25.5), (9.4, -25.5), (9.4, .4), (-14.7, .4)]
    block = [(20.1, -20.9), (39.1, -20.9), (39.1, -2.4), (20.1, -2.4)]
    # From across Grabenstrasse: the villa on the left, the block with its door on the right.
    return {'o': [s.ring(villa), s.ring(block)], 'p': p, 'v': 15,
            'g': ['.....######',
                  '.....######',
                  '..#..######',
                  '.###.######',
                  '####.######',
                  '#.##.######',
                  '####.##..##',
                  '#.##.##..##',
                  '####.##..##']}
