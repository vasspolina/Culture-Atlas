"""Casa Natale di Raffaello, Via Raffaello 57, Urbino: a plain brick house of three storeys in a row on a steep street, one roof along the street with
deep eaves, and a small paved court cut into its back.

Measured: the plan (OpenStreetMap; the 2025 satellite picture shows the same party walls and court, and the region's 1:10,000 map the same front within
about 2 m). No heights are published here, so the wall is scaled from photographs of the front in two ways, by the measured length of the front (19 m) and
by people standing against it: 11.6 m from the street door to the eaves, good to about 1 m. Counted from the street at that door; the street falls
about 1.5 m to the left end of the front and climbs as much to the right.
Estimated: the ridge (14), from the slope the satellite picture suggests; the back eaves; the wall round the court (4). The house has an old wing with two
arches on this court; no source places it, so it is not drawn. The roof is level, the street too.

`along` runs up the street, north-west (bearing 320.7), `out` towards it.
"""


def draw(h):
    s = h.site(-39.3, 43.727046, 12.635355)
    r, part = s.ring, h.part

    def lean(ring, falls):
        q = part(r(ring), 11.4, 14, 2.6, 'skillion')
        q[5] = falls
        return q
    house = [(-5.3, 7.1), (13.9, 7.1), (13.1, -6.1), (4.3, -6.1), (4.3, -11.8), (-5.4, -12.7), (-5.8, -9.1), (-5.3, 0)]
    p = [part(r(house), 0, 11.4),
         lean([(-5.3, -1), (13.4, -1), (13.9, 8.2), (-5.3, 8.2)], 50.7),
         lean([(-5.3, -1), (13.4, -1), (13.1, -6.7), (4.9, -6.7), (4.9, -12.4), (-5.4, -13.2), (-5.8, -9.1)], 230.7),
         part(r([(4.3, -11.8), (9.7, -11.6), (9.7, -11.2), (4.3, -11.4)]), 0, 4),
         part(r([(9.7, -11.6), (9.7, -8.3), (13.1, -8.2), (13.1, -7.8), (9.3, -7.9), (9.3, -11.6)]), 0, 4)]
    o = [(-5.3, 7.1), (13.9, 7.1), (13.1, -8.2), (9.7, -8.3), (9.7, -11.6), (4.3, -11.8), (-5.4, -12.7), (-5.8, -9.1), (-5.3, 0)]
    return {'o': [r(o)], 'p': p, 'v': 255,
            'g': ['###########',
                  '###########',
                  '#.##.##.#.#',
                  '###########',
                  '#.##.##.#.#',
                  '#.##.##.#.#',
                  '###########',
                  '#.#.#..##.#',
                  '#####..####',
                  '..#.#..####',
                  '..#.#..####']}
