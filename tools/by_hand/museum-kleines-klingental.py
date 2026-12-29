"""Museum Kleines Klingental, Unterer Rheinweg 26, Basel: the founding house (1274) of the nuns' convent of Klingental, a museum since 1939, run by the
canton's heritage office, which has its seat in it. Two plastered three-storey wings stand at a right angle: the long one runs back from the
Rhine under a steep hipped roof, the lower one runs along the river, where the door is. Behind them, in the yard, are a gabled annex and a low
L-shaped house.

Which walls belong to it: the federal register of buildings lists nos. 24 and 26 (and Klingental 17a and 19) as a museum, dated 1274. The river
wing's roof runs on over no. 22, which is flats, and the drawing stops at the party wall between the two (OpenStreetMap's line).

Measured: plan and every ridge and eaves height, from swisstopo's lidar surface (2023), above the forecourt at the river door (248.7 m above sea):
long wing ridge 16.9 m, eaves 8.5 to 10; river wing ridge 15.1, eaves 10; annex 10.7; yard house 9.5 and 8.1. The yard lies 1.8 m higher than
the river front. OpenStreetMap's outline is right to about one metre along the front but misses the overhang of the roofs, some two metres on the
yard side; walls are drawn at the edge of the roofs. Seen only from above: the yard house and the far end of the long wing.
Left out: dormers, chimneys, the little roofs over door and windows, yard walls and stairs, the convent church, the small workshop in the yard.

`along` runs north-east, away from the Rhine (bearing 57.5), `out` south-east along the river front.
"""
import math

B = 57.5


def draw(h):
    s = h.site(B, 47.56195, 7.58992)
    p = []

    def plane(ring, at, z, deg, slope):
        """Walls and one roof slope over `ring`: height z at the point `at`, falling at `slope` toward `deg` (0 = along, 90 = out)."""
        u = (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
        t = [z - slope * ((a - at[0]) * u[0] + (o - at[1]) * u[1]) for a, o in ring]
        lo, hi = round(min(t), 2), round(max(t), 2)
        q = h.part(s.ring(ring), 0, hi, round(hi - lo, 2), 'skillion')
        q[5] = round((B + deg) % 360, 1)
        p.append(q)

    # the long wing: two slopes and two hips
    w, e = (-8.8, -25), (46.8, -23.3)
    tilt = math.degrees(math.atan2(e[1] - w[1], e[0] - w[0]))
    nw, sw, ne, se = (-15.7, -32.8), (-15.5, -18.4), (52.3, -29.4), (52.5, -17.2)
    plane([w, e, ne, (-2, -31.1), (-2, -32.1), nw], w, 16.9, tilt - 90, 1.15)
    plane([w, e, se, sw], w, 16.9, tilt + 90, 1.17)
    plane([nw, w, sw], w, 16.9, 180, 1.13)
    plane([ne, e, se], e, 16.9, 0, 1.3)
    # the river wing, up to the party wall
    r = (-7.9, 0)
    plane([(-7.9, -23.2), (-7.9, 8.8), (-14.3, 9.5), (-14.9, -19), (-14.9, -23.2)], r, 15.1, 180, .76)
    plane([(-7.9, -23.2), (-7.9, 8.8), (-1.7, 8.1), (-2.2, -20), (-5.4, -21.5)], r, 15.1, 0, .85)
    # the gabled annex in the yard
    plane([(-3, -10.6), (8.7, -10.6), (8.7, -15), (-3, -15)], (0, -10.6), 10.7, -90, .75)
    plane([(-3, -10.6), (8.7, -10.6), (8.7, -5.9), (-3, -5.9)], (0, -10.6), 10.7, 90, .7)
    # the yard house: one hipped range and an arm to the east
    n, m = (10.8, -7), (10.8, -.2)
    plane([(5.4, -9.3), n, m, (5.4, 2.6)], n, 9.5, 180, .6)
    plane([(14.5, -9.3), n, m, (14.5, 2.6)], n, 9.5, 0, .66)
    plane([(5.4, -9.3), n, (14.5, -9.3)], n, 9.5, -90, .9)
    plane([(5.4, 2.6), m, (14.5, 2.6)], m, 9.5, 90, .9)
    j, k = (13, -1), (19.2, -1)
    plane([j, k, (21.6, -4.4), (14.5, -4.4), (13, -4.4)], j, 8.1, -90, .5)
    plane([j, k, (21.6, 2.6), (13, 2.6)], j, 8.1, 90, .4)
    plane([(21.6, -4.4), k, (21.6, 2.6)], k, 8.1, 0, .75)
    main = [nw, (-2, -32.1), (-2, -31.1), ne, se, (-2.2, -18), (-2.2, -15), (8.7, -15), (8.7, -9.3), (14.5, -9.3), (14.5, -4.4), (21.6, -4.4), (21.6, 2.6),
            (5.4, 2.6), (5.4, -5.9), (-2, -5.9), (-1.7, 8.1), (-14.3, 9.5), (-14.9, -18.4), sw]
    # From the riverside, at the corner where the two wings meet.
    return {'o': [s.ring(main)], 'p': p, 'v': 80,
            'g': ['...#.......',
                  '..###......',
                  '.##########',
                  '###########',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '####.######',
                  '####.######']}
