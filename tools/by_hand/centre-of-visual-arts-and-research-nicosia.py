"""Centre of Visual Arts and Research (CVAR), 285 Ermou Street, Nicosia: a former khan, later a flour mill, open since 2014.

From photographs of the long street front (cyprushighlights.com, the museum's site), street panoramas (Panoramax, 2024-26)
and Esri's aerial view. One tall storey under a straight wall top, the whole roof a terrace behind a glass balustrade;
over it a glass lift tower near the front, a rendered room on the east and a timber pergola on the west.

The front block is OpenStreetMap's outline (house number 285), 26 by 12 m. Behind it the aerial view shows the same
terrace going on some 9 m, and a panorama from the west shows its rendered side wall; OpenStreetMap does not map that
part, so its edges are read off the aerial view. The front's top, 5.7 m, is reckoned from the panoramas (6 m away, wall
top 30 degrees up). Estimated from the photographs: tower 3.7 m above the terrace, room 2.9 m, pergola 2.7 m.
`along` runs east along the street front from its west end, `out` runs south, into the block.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(92.9, lat + 5.6 / 111320, lon - 12.6 / 91000)
    part = h.part
    t = 5.0                                   # the terrace
    top = 5.7                                 # the street wall's top
    p = []
    front = [(0, 0), (25.9, 0), (25.4, 11.8), (3.3, 12.2), (0.2, 12.2)]
    back = [(3.0, 12.0), (24.2, 11.8), (24.0, 21.2), (3.0, 21.2)]
    p.append(part(s.ring(front), 0, t))
    p.append(part(s.ring(back), 0, t))
    # The walls round the terrace.
    p.append(part(s.box(0, 25.9, 0, 0.35), t, top))
    p.append(part(s.box(0, 0.35, 0, 12.2), t, top))
    p.append(part(s.box(25.4, 25.75, 0, 11.8), t, top))
    p.append(part(s.box(3.0, 3.35, 12.2, 21.2), t, top))
    p.append(part(s.box(3.0, 24.0, 20.85, 21.2), t, top))
    p.append(part(s.box(23.75, 24.1, 11.8, 21.2), t, top))
    # The glass balustrade on the street wall.
    p.append(part(s.box(0.1, 25.8, 0.12, 0.2), top, top + 1.0))
    # The lift: a glass tower with a thin roof.
    p.append(part(s.box(19.3, 21.7, 0.9, 3.3), t, 9.1))
    p.append(part(s.box(19.1, 21.9, 0.7, 3.5), 9.1, 9.4))
    # The room on the terrace, east, and the lower stair head behind it.
    p.append(part(s.box(20.4, 25.5, 3.3, 8.0), t, 8.6))
    p.append(part(s.box(23.0, 25.4, 8.0, 11.8), t, 7.6))
    # The timber pergola, west: posts, two beams, rafters.
    for a in (4.6, 11.0):
        for o in (0.7, 4.3):
            p.append(part(s.box(a - 0.12, a + 0.12, o - 0.12, o + 0.12), t, 8.2))
    for o in (0.7, 4.3):
        p.append(part(s.box(4.3, 11.3, o - 0.12, o + 0.12), 8.2, 8.45))
    for i in range(6):
        a = 4.6 + 1.28 * i
        p.append(part(s.box(a - 0.1, a + 0.1, 0.3, 4.7), 8.45, 8.65))
    # The three-bay roof over the terrace's back part, seen only from above.
    p.append(part(s.box(4.9, 16.7, 13.0, 20.6), t, 5.9))
    # The arched way in and the shop fronts: the piers stand a little forward between them.
    for a0, a1 in ((0, 0.8), (5.0, 5.6), (9.4, 10.0), (13.0, 13.6), (16.6, 17.2), (18.6, 19.2), (21.2, 21.8), (25.1, 25.9)):
        p.append(part(s.box(a0, a1, -0.2, 0), 0, 4.3))
    p.append(part(s.box(0, 25.9, -0.2, 0), 4.3, top))
    mark = ['..##.......',
            '..##.......',
            '..##...####',
            '####...#..#',
            '####...#..#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    out = [(0, 0), (25.9, 0), (25.4, 11.8), (24.1, 11.8), (24.0, 21.2), (3.0, 21.2), (3.0, 12.2), (0.2, 12.2)]
    return {'o': [s.ring(out)], 'p': p, 'v': 215, 'g': mark}
