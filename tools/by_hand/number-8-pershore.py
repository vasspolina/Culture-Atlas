"""Number 8, 8 High Street, Pershore: an 18th-century brick street house with a balcony under a long metal canopy, and behind it
the theatre of the community arts centre opened in 2004 (Wikipedia).

Plan: OpenStreetMap way 73432255, corrected from the laser heights, which are placed with the OSTN15 grid. Measured:
Environment Agency 1 m lidar, above the High Street pavement (19.2 m above sea level): street house 11.6 m to the
ridge and 9.5 m to the parapet, flat link 4.5 m, theatre roof 11.7 m, its three roof lights 13.3 m, rehearsal room
9.7 m, canopy 6.5 m at the wall. From photographs of the street front: the balcony floor at 3.7 m and the canopy's
outer edge (the thin iron posts and railings are left out). The sides and back are known from the laser and the aerial only.
Left out: a low flat roof at the back (3.5 m), which may belong to a neighbour.
`along` runs east-north-east towards the High Street (bearing 71.3), `out` runs south along the front.
"""


def draw(h):
    s, p = h.site(71.3, 52.1102, -2.075), h.part
    def roof(edge, line, low, high):
        (a, b), (c, d) = edge, line
        return [p(s.ring([a, b, d, c]), 0, low), s.slope(edge, line, low, high)]
    parts = [
        p(s.box(0.9, 6.5, -11.5, 2.6), 0, 11.6, 2.4, 'gabled'), p(s.box(6.1, 6.6, -11.5, 2.6), 0, 9.5),      # street house
        p(s.box(6.6, 7.9, -10.9, 2), 3.5, 3.7),                                                             # balcony
        s.slope(((8.1, -11.4), (8.1, 2.5)), ((6.6, -11.4), (6.6, 2.5)), 5.9, 6.5),                          # canopy
        p(s.box(-8.3, 0.9, -11, 2.6), 0, 4.5),
        *roof(((-44.3, -10.8), (-8.3, -10.8)), ((-38, -3.6), (-8.3, -3.6)), 6.4, 11.7),                     # theatre
        *roof(((-44.3, 2.9), (-8.3, 2.9)), ((-38, -3.6), (-8.3, -3.6)), 6.4, 11.7),
        *roof(((-44.3, -10.8), (-44.3, 2.9)), ((-38, -3.65), (-38, -3.55)), 6.4, 11.7),
        *roof(((-44.3, 6.3), (-27.3, 6.3)), ((-44.3, 2.9), (-27.3, 2.9)), 3.6, 6.4),
        *[p(s.box(a, a + 5, -5.2, -2.6), 11, 13.3) for a in (-35.6, -27, -18.4)],                           # roof lights
        p(s.box(-27.3, -12.8, 2.9, 11.4), 0, 9.7, 3.3, 'hipped'),                                           # rehearsal room
    ]
    return {'o': [s.ring([(-44.3, -10.8), (-8.3, -11), (0.9, -11.5), (6.6, -11.5), (6.6, 2.6), (-8.3, 2.6), (-12.8, 2.9),
                          (-12.8, 11.4), (-27.3, 11.4), (-27.3, 6.3), (-44.3, 6.3)])],
            'p': parts, 'v': 235,
            'g': ['.#########.',
                  '###########',
                  '##.#.#.#.##',
                  '##.#.#.#.##',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#...#.#...#',
                  '#...#.#.#.#',
                  '#####.#.#.#']}
