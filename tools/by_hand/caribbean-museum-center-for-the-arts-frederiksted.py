"""Caribbean Museum Center for the Arts, 10 Strand Street, Frederiksted, St. Croix: a two-storey town house over an arcade.

Which house: the photograph of its street front (gotostcroix.com) shows the yellow house next door on the south side, with
a terrace over three arches and a red roof behind; Esri World Imagery shows that house just south of this one. Measured:
the plan, 18.9 m of front, a main house 15 m deep and a wing along the north side to 32 m, from OpenStreetMap's outline.
From photographs: the arcade on square piers, the string course and the upper wall of shuttered windows, and the court
behind; from the imagery: a hipped red roof along the street with a second red roof behind it, and a wing with a
lower grey roof and then a red one. Estimated: every height, the slope of the second roof, and the number of arches (the south end was seen, not the whole front). The upper gallery
toward the court is drawn as Flickr photographs taken from it suggest.
`along` runs north with the street front from its south corner, `out` runs east, away from the street; the front is out = 0.
"""


def draw(h):
    k = h.site(0).k
    lat, lon = 17.71253, -64.8832
    s = h.site(353, lat + 10.5 / 111320, lon - 13.0 / k)
    part = h.part
    p = []
    F, D = 18.9, 14.9                 # front, depth of the main house
    p.append(part(s.box(0, F, 2.6, D), 0, 4.3))
    p.append(part(s.box(0, F, 0, D), 4.3, 8.0))
    p.append(part(s.box(-0.1, F + 0.1, -0.15, 0.1), 4.2, 4.5))
    p.append([[s.box(-0.2, F + 0.2, -0.3, 9.4)], 8.0, 11.0, 3.0, 'hipped', 83, 0])
    p.append([[s.box(-0.2, F + 0.2, 9.4, D + 0.2)], 8.0, 9.3, 1.3, 'skillion', 83, 0])
    # The arcade: seven piers and six arches, each arch's shoulders in two steps.
    n, w = 6, 1.0
    step = (F - w) / n
    p.append(part(s.box(0, F, 0, 0.7), 3.5, 4.3))
    for i in range(n + 1):
        a = i * step
        p.append(part(s.box(a, a + w, 0, 0.8), 0, 2.5))
        lo, hi = (0 if i == 0 else a - .25), (F if i == n else a + w + .25)
        p.append(part(s.box(lo, hi, 0, 0.7), 2.5, 3.0))
        lo, hi = (0 if i == 0 else a - .65), (F if i == n else a + w + .65)
        p.append(part(s.box(lo, hi, 0, 0.7), 3.0, 3.5))
    # The gallery toward the court.
    p.append(part(s.box(0, 11.2, D, D + 1.8), 4.0, 4.3))
    p.append(part(s.box(0, 11.2, D + 1.7, D + 1.8), 4.3, 5.2))
    for a in (0.1, 3.8, 7.5, 11.1):
        p.append(part(s.box(a - .1, a + .1, D + 1.6, D + 1.8), 0, 4.0))
    # The wing along the north side.
    p.append(part(s.box(11.3, F, D, 22.5), 0, 5.6))
    p.append([[s.box(11.3, F, 22.5, 32.3)], 0, 7.2, 1.8, 'gabled', 353, 0])
    o = s.ring([(0, 0), (F, 0), (F, 32.3), (11.3, 32.3), (11.3, D), (0, D)])
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#...#.#...#',
            '#...#.#...#',
            '#...#.#...#']
    return {'o': [o], 'p': p, 'v': 60, 'g': mark}
