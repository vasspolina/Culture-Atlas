"""Charles M. Schulz Museum and Research Center, 2301 Hardies Lane, Santa Rosa, California.

White flat-roofed blocks in an L. At the inner corner of the entrance court the main block ends in a tall quarter-round
wall over a recessed glazed entrance; a square slate-clad tower stands behind it, and a long metal lean-to roof runs
down the east side of the main block. The museum's education building (Othmar Hall, Samaha + Hart), one room under a
single slope, stands apart to the north-west across the garden.

Sources: the 2022 laser survey of northern California (USGS 3DEP, about 19 points a square metre): every height and
nearly every wall line, above the paving of the entrance court (41.8 m above sea). OpenStreetMap ways 115913822 and
1104546907 agree with it to about 1 m. Esri aerial; photographs of the entrance, the garden side and the south-east
corner (Wally Gobetz, SFGate, Oliver and Company, Strandberg Engineering).
Measured: wall tops 9.5, tower 12.5, office wing 7.5, lean-to 7.3 falling to 3.5, link 4.9, balconies 4.5, hall 4.8
falling to 2.7.
Estimated: the height (3.5) and depth of the recess under the round wall, from the photographs.
Left out: walled yard on the north, garden pergola and stair, the piers and recess under the lean-to's edge, the
education building's porch, roof machinery.

`along` runs north, `out` runs east.
"""
import math


def draw(h):
    s = h.site(0, 38.46, -122.7359)
    p = []

    def flat(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def poly(pts, top, base=0):
        p.append(h.part(s.ring(pts), base, top))

    def slope(a0, a1, o0, o1, low, high, falls):
        q = h.part(s.box(a0, a1, o0, o1), 0, high, round(high - low, 1), 'skillion')
        q[5] = falls
        p.append(q)

    # main block, and the round wall at its north-east corner over the recessed entrance
    flat(14.8, 44.2, -2.9, 14.8, 9.5)
    curve = [(53.9, 6.3), (53.5, 8.2), (52.7, 10), (51.5, 11.8), (50, 13.2), (48.2, 14.2), (46.2, 14.7), (44.2, 14.8)]
    poly([(44.2, -3.3), (53.9, -3.3)] + curve, 9.5, 3.5)
    poly([(44.2, -3.3), (53.9, -3.3), (53.9, 6.3), (50.4, 8.6), (48.6, 14.0)] + curve[5:], 3.5)
    # lean-to roof along the east side
    slope(15.9, 40.5, 14.8, 24.6, 3.5, 7.3, 90)
    # tower
    flat(39.9, 54.6, -12.7, -3.3, 12.5)
    # north block: a sloping strip on its garden side, then flat
    slope(40.3, 43.8, -34.2, -12.7, 7.4, 9.0, 180)
    poly([(43.8, -34.2), (59.2, -34.2), (59.2, -19.3), (54.4, -19.3), (54.4, -12.7), (43.8, -12.7)], 9.5)
    flat(54.4, 59.4, -19.3, -12.2, 4.9)
    # office wing beside the entrance
    flat(54, 62.9, -12.2, 6.3, 7.5)
    # rounded balconies: garden side and south end
    b1 = [(39.9, -2.9), (34.6, -2.9), (34.9, -5.2), (35.8, -7.4), (37.3, -9.2), (39.9, -10.3)]
    poly(b1, 4.5)
    b2 = [(14.8 - 2.3 * math.sin(math.radians(t)), 9.4 - 2.7 * math.cos(math.radians(t))) for t in range(0, 181, 30)]
    poly(b2, 4.5)
    # education building
    slope(15.4, 42.3, -57.2, -44.3, 2.7, 4.8, 90)
    o = [(14.8, -2.9), (34.6, -2.9)] + b1[2:] + [(39.9, -12.7), (40.3, -34.2), (59.2, -34.2), (59.2, -19.3), (59.4, -12.2), (62.9, -12.2),
         (62.9, 6.3)] + curve + [(40.5, 14.8), (40.5, 24.6), (15.9, 24.6), (15.9, 14.8), (14.8, 14.8)] + b2[::-1]
    return {'o': [s.ring(o), s.box(15.4, 42.3, -57.2, -44.3)], 'p': p, 'v': 222, 'g': [
        '......###..',
        '......###..',
        '.######....',
        '#########..',
        '#########..',
        '#.....#####',
        '###########',
        '###########',
        '###...#####',
        '###...#####']}
