"""Kerala Museum, Pathadippalam, Kochi: the three buildings of the Madhavan Nayar Foundation's grounds.

The round Museum of Kerala History (opened 1987, by its foundation stone), the Centre for Visual Arts with a bowed middle
and two wings, and the crescent of the art museum round a small lawn. The museum's own visitor map shows all three as
its buildings; OpenStreetMap maps them (ways 676492952, 676493319, where it is called a kindergarten, and 676492953).
Plan from Esri World Imagery, moved 2.5 m north to agree with OpenStreetMap; good to about 2 m.
Heights are scaled from photographs of each entrance front, taking the doors as 2.4 m: the round eave 7.2 m, the arts
centre 8.5 and its porch 5.3. The crescent (10 m) has only been seen in part, from its lawn, and is an estimate, as are
the rise of the low dome, which shows only from above, and the way the round building's door faces (south-east, from the
visitor map). The reading room and other small buildings under the trees are left out.

`along` runs north, `out` runs east, from the record's pin.
"""
import math


def draw(h):
    s = h.site(0, 10.03796, 76.314995)
    part, p = h.part, []

    # The history museum: a stone drum between white columns, under a wide flat eave and a low dome.
    a, o, d = 4.5, -27.5, 140
    p.append(part(s.circle(a, o, 12.4, 48), 0, .5))
    p.append(part(s.circle(a, o, 10.3, 48), .5, 6.4))
    p.append(part(s.circle(a, o, 11.7, 48), 6.4, 7.2))
    p.append(part(s.circle(a, o, 11.2, 48), 7.2, 7.9, .7, 'cone'))
    p.append(part(s.circle(a + .3, o - .7, 4.8, 32), 7.2, 9.4, 1.8, 'dome'))
    for k in range(12):
        t = math.radians(d + 30 * k)
        p.append(part(s.circle(a + 10.75 * math.cos(t), o + 10.75 * math.sin(t), .32, 8), .5, 6.4))
    p.append(part(s.arc(a, o, 12, 14.5, d - 14, d + 14), 0, .3))

    # The Centre for Visual Arts: `t` runs along it to the north-west, `n` out of its bowed front to the north-east.
    b = math.radians(32)

    def at(t, n):
        return (25.5 + t * math.sin(b) + n * math.cos(b), -71.5 - t * math.cos(b) + n * math.sin(b))

    def add(pts, z0, z1, roof=0, shape='', to=None):
        q = part(s.ring([at(*x) for x in pts]), z0, z1, roof, shape)
        q[5] = to
        p.append(q)

    def box(t0, t1, n0, n1, z0, z1, *r):
        add([(t0, n0), (t1, n0), (t1, n1), (t0, n1)], z0, z1, *r)

    bow = [(9 * math.cos(math.radians(x)), -2 + 9 * math.sin(math.radians(x))) for x in range(0, 181, 12)]
    box(-17, -8, -5, 3.5, 0, 7.5)
    box(8, 17, -5, 3.5, 0, 7.5)
    add([(9, -8)] + bow + [(-9, -8)], 0, 7.8)
    add([(9.5, -8.4)] + [(t * 1.06, n * 1.06) for t, n in bow] + [(-9.5, -8.4)], 7.8, 8.6)
    box(-3.6, 3.6, 5.5, 11, 4.5, 5.3)
    for t in (-3.1, 2.5):
        for n in (7.4, 10):
            box(t, t + .6, n, n + .6, 0, 4.5)
    # The small gabled porch of the dolls museum, on the south-eastern wing.
    box(-15.6, -12.4, 3.5, 6, 3.2, 4.6, 1.2, 'gabled', 32)
    for t in (-15.4, -13):
        box(t, t + .4, 5.4, 5.8, 0, 3.2)

    # The art museum: a half ring, two floors, with a gallery on columns along its inner side.
    a, o = 55, -69.5
    p.append(part(s.arc(a, o, 9.4, 17.6, -115, 65, 28), 0, 10))
    p.append(part(s.arc(a, o, 7.4, 9.4, -115, 65, 28), 3.4, 7.4))
    for k in range(8):
        t = math.radians(-111 + 172 * k / 7)
        p.append(part(s.circle(a + 7.8 * math.cos(t), o + 7.8 * math.sin(t), .3, 6), 0, 3.4))

    outline = [s.circle(4.5, -27.5, 11.7, 48), s.arc(a, o, 7.4, 17.6, -115, 65, 28),
               s.ring([at(*x) for x in [(-17, -5), (-17, 3.5), (-8, 3.5)] + bow[::-1] + [(8, 3.5), (17, 3.5), (17, -5), (9, -5), (9, -8), (-9, -8), (-9, -5)]])]
    # The round museum: the low dome, the eave, stone between columns, the dark doorway.
    mark = ['....###....',
            '..#######..',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    return {'o': outline, 'p': p, 'v': 320, 'g': mark}
