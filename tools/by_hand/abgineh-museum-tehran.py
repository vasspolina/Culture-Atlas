"""Abgineh Museum (Glassware and Ceramic Museum of Iran), 59 Si Tir Street, Tehran: a two-storey yellow brick mansion with
its back to the street. The known side looks west over the garden: two many-sided wings, a flat front between them, a
porch of columns carrying a balcony, and a broad flight of steps.

Sources: OpenStreetMap way 570044887 (outline, checked on Esri World Imagery); photographs of the garden front, square on
and from the south-west and north-west (Flickr 5979363368, 1096023260, 33848748253, 6290910344; kojaro.com).

Measured: the outline; the flat roof. The front's 11.2 m is scaled from the 12.1 m between the wings in a photograph taken
square to it. Estimated from the same photographs: the floor levels, the porch (4.8 m wide, balcony floor at 6.6 m) and
the steps. The street side and the ends are seen only from above and are drawn plain.

`along` runs north, `out` runs east, both from the record's first pin.
"""


def draw(h):
    s = h.site(0, 35.693416666, 51.415083333)
    part = h.part
    o = [(11.6, 8.8), (11.7, -8.1), (9.2, -10.8), (6.3, -9.9), (4.8, -7.8), (-7.3, -6.9), (-8.9, -9.5), (-11.3, -10.0),
         (-13.6, -8.8), (-14.1, 9.5)]
    c = (sum(a for a, _ in o) / len(o), sum(b for _, b in o) / len(o))

    def grown(d):
        # the outline pushed out by about d metres
        return s.ring([(a + d * (1 if a > c[0] else -1) * (abs(a - c[0]) > 9), b + d * (1 if b > 0 else -1)) for a, b in o])
    house = s.ring(o)
    m = -1.3                    # the porch's middle
    f = -7.35                   # the front between the wings
    p = [
        part(grown(0.2), 0, 1.5),                      # basement
        part(house, 1.5, 10.6),
        part(grown(0.15), 6.0, 6.4),                   # the course between the floors
        part(grown(0.35), 10.6, 11.2),                 # cornice
        part(s.box(m - 2.4, m + 2.4, f - 1.9, f + 0.2), 0, 1.2),       # porch floor
        part(s.box(m - 2.4, m + 2.4, f - 1.9, f + 0.2), 6.0, 6.6),     # balcony
        part(s.box(m - 2.4, m + 2.4, f - 1.9, f - 1.65), 6.6, 7.5),    # its balustrade
        part(s.box(m - 2.4, m - 2.15, f - 1.65, f), 6.6, 7.5),
        part(s.box(m + 2.15, m + 2.4, f - 1.65, f), 6.6, 7.5),
    ]
    for a in (m - 2.0, m - 1.45, m + 1.45, m + 2.0):
        p.append(part(s.circle(a, f - 1.5, 0.22, 10), 1.2, 6.0))
    for i in range(6):          # steps, spreading as they come down
        w = 2.8 + 0.3 * i
        p.append(part(s.box(m - w, m + w, f - 2.3 - 0.4 * i, f - 1.9), 0, 1.2 - 0.2 * i))
    return {
        'o': [house],
        'p': p,
        'v': 85,
        'g': [
            '###.....###',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '#.##.#.##.#',
            '####.#.####',
            '..#######..',
            '.#########.',
        ],
    }
