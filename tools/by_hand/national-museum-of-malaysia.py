"""Muzium Negara, the National Museum of Malaysia, Kuala Lumpur (opened August 1963; architect Ho Kok Hoe).

A long hall under one tiled gable roof, crossed in the middle by a tall entrance hall whose steep gable, in two tiers,
rises well above it; crossed timbers stand at the ends of every ridge. The design looks to old Malay palaces.

Measured: the plan, from OpenStreetMap (way 323394984), and the roofs' edges from Esri's aerial view.
Estimated: heights, scaled from the photograph of the whole front by the width of the entrance hall and its doors: the
entrance about 3.5 m above the pools, eaves 10.5 m, long ridge 18.5 m, entrance gable 28.5 m.
Seen: the front from the road, close to, and at an angle from both sides; the back from the air. Architect and date:
UNESCO's Silk Roads pages and Malay Mail. The offices behind, the gallery to the east and the pools are left out.

`along` runs east with the front, `out` runs south; the front faces south.
"""


def draw(h):
    s = h.site(89, 3.137662, 101.6873819)
    part, box = h.part, s.box
    m = 1.4                                     # the middle of the entrance hall
    p = []

    def roof(ring, base, top, rise, shape, to=None):
        p.append([[ring], base, top, rise, shape, to, 0])

    # The long hall, with the mural panels a little proud of the wall.
    p.append(part(box(-53.8, 53.8, -17.4, 7.5), 0, 10.5))
    p.append(part(box(-42, -7.5, 7.5, 8), 4, 9.6))
    p.append(part(box(10.3, 42, 7.5, 8), 4, 9.6))
    roof(box(-56.5, 56.5, -18.9, 9), 10.5, 18.5, 7.7, 'gabled')
    # The entrance hall: walls, its front with four tall ribs, the steps.
    p.append(part(box(m - 6.8, m + 6.8, -21.4, 9.8), 0, 19))
    for o in (-4.3, 4.3):
        p.append(part(box(*sorted((m + o * 1.58, m + o)), 9.8, 10.9), 0, 19))
    p.append(part(box(m - 4.3, m + 4.3, 9.8, 10.9), 16, 19))
    for a in (-4.1, -1.4, 1.4, 4.1):
        p.append(part(box(m + a - .2, m + a + .2, 10.9, 11.4), 3.5, 17))
    for a in (-2.8, 0, 2.8):                    # the three small gables over the doors
        roof(box(m + a - 1.3, m + a + 1.3, 10.9, 13), 6.2, 8.6, 2.2, 'gabled')
    p.append(part(box(m - 9, m + 9, 9.8, 14), 0, 3.5))
    for i in range(4):
        p.append(part(box(m - 5, m + 5, 14 + 1.2 * i, 15.2 + 1.2 * i), 0, 2.8 - .7 * i))
    # Its roof: a flatter lower tier, then the steep gable.
    f0, f1 = -24, 13.6
    p.append(part(box(m - 6.2, m + 6.2, -23, 12.4), 18.6, 19.8))
    roof(box(m - 10.3, m - 6.2, f0, f1), 14.7, 19.8, 4.8, 'skillion', 269)
    roof(box(m + 6.2, m + 10.3, f0, f1), 14.7, 19.8, 4.8, 'skillion', 89)
    roof(box(m - 7, m + 7, f0 - .4, f1 + .4), 19.8, 28.5, 8.4, 'gabled')

    # Crossed timbers at the ridge ends.
    def horns(a, o, z, across):
        for q in (-1, 1):
            for d, z0, z1 in ((.35, z - .6, z + .9), (.95, z + .9, z + 2.4)):
                da, do = (0, q * d) if across else (q * d, 0)
                p.append(part(box(a + da - .25, a + da + .25, o + do - .25, o + do + .25), z0, z1))
    for a in (-56, 56):
        horns(a, -4.95, 18.5, True)
    for o in (f0, f1):
        horns(m, o, 28.5, False)

    outline = [s.ring([(-53.8, -17.4), (m - 6.8, -17.4), (m - 6.8, -21.4), (m + 6.8, -21.4), (m + 6.8, -17.4), (53.8, -17.4), (53.8, 7.5),
                       (m + 9, 7.5), (m + 9, 14), (m - 9, 14), (m - 9, 7.5), (-53.8, 7.5)])]
    # The front: the steep gable with its crossed timbers over the long roof.
    mark = ['....#.#....',
            '.....#.....',
            '....###....',
            '...##.##...',
            '...#####...',
            '.####.####.',
            '####...####',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#']
    return {'o': outline, 'p': p, 'v': 350, 'g': mark}
