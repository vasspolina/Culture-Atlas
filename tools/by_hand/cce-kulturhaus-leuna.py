"""cCe Kulturhaus Leuna, Spergauer Strasse 41a: the company club house of the Leuna works, built 1927/28 to plans by Karl
Barth (cce-leuna.de): a long front block under a hipped roof with a pedimented middle, the hall behind it, the stage
tower and two hipped wings beside the stage.

Sources: OpenStreetMap way 87868817 for the outline; the nationwide LoD2 building model (basemap.de, from the state's
survey of Saxony-Anhalt) for every roof plane; an aerial; photographs in the record's folder from the front
(cce-leuna.de, saalekreis.im-bild.org), from the back (kuladig.de) and from both sides.

Measured (LoD2, above the lowest ground at the walls, which is the level of the lawn and the street): eaves of the front
block 17.6 m, ridge 28.2, pediment 22.8; hall ridge 26.7; stage tower 30.7 at the walls and 32.6 at the top; shaft on its
back 25.5; flat side pieces 17.5 and 9.0. The front stands on a raised drive: against the 52.8 m of the front block
the photograph gives 15 m from the drive to the eaves, so the drive is about 2.6 m up; the steps to it are placed from the
aerial. The lower row of dormers is placed from the aerial, its size is estimated; the small upper row is left out. The arcade is not opened up; flag poles, the
bronze on the lawn and the curved side ramps are left out.

`along` runs south-south-east with the front (bearing 150); `out` runs west-south-west, to the lawn and the street.
"""


def plane(h, s, pts, low, high, fall):
    """A roof plane over a piece of ground: `low` to `high` metres, falling towards the compass bearing `fall`."""
    q = h.part(s.ring(pts), 0, high, round(high - low, 2), "skillion")
    q[5] = fall % 360
    return q


def draw(h):
    s = h.site(150, 51.322583, 12.016333)
    N, S, W, E = 330, 150, 240, 60
    e = 17.6
    parts = [
        # front block: four planes of a hipped roof
        plane(h, s, [(-36.2, 25.7), (16.8, 25.7), (5.9, 14.9), (-25.3, 14.9)], e, 28.2, W),
        plane(h, s, [(-36.2, 4.1), (16.8, 4.1), (5.9, 14.9), (-25.3, 14.9)], e, 28.2, E),
        plane(h, s, [(-36.2, 4.1), (-25.3, 14.9), (-36.2, 25.7)], e, 28.2, N),
        plane(h, s, [(16.8, 4.1), (5.9, 14.9), (16.8, 25.7)], e, 28.2, S),
        # pedimented middle
        plane(h, s, [(-20.5, 25.7), (-9.7, 20.4), (-9.7, 30.8), (-20.5, 30.8)], e, 22.8, N),
        plane(h, s, [(1.1, 25.7), (-9.7, 20.4), (-9.7, 30.8), (1.1, 30.8)], e, 22.8, S),
        # hall
        plane(h, s, [(-23.6, -19.7), (-9.8, -19.7), (-9.8, 13.4), (-23.6, 4.1)], e, 26.7, N),
        plane(h, s, [(4.1, -19.7), (-9.8, -19.7), (-9.8, 13.4), (4.1, 4.1)], e, 26.7, S),
        plane(h, s, [(-19.9, -23.8), (-9.8, -23.8), (-9.8, -19.7), (-19.9, -19.7)], 20.1, 26.7, N),
        plane(h, s, [(0.6, -23.8), (-9.8, -23.8), (-9.8, -19.7), (0.6, -19.7)], 19.8, 26.7, S),
        # stage tower
        plane(h, s, [(-19.9, -37.8), (0.6, -37.8), (-5.2, -30.8), (-14.1, -30.8)], 30.7, 32.6, E),
        plane(h, s, [(-19.9, -23.8), (0.6, -23.8), (-5.2, -30.8), (-14.1, -30.8)], 30.7, 32.6, W),
        plane(h, s, [(-19.9, -37.8), (-14.1, -30.8), (-19.9, -23.8)], 30.7, 32.6, N),
        plane(h, s, [(0.6, -37.8), (-5.2, -30.8), (0.6, -23.8)], 30.7, 32.6, S),
        # wings beside the stage
        plane(h, s, [(-29.5, -38.4), (-19.9, -38.4), (-19.9, -29)], e, 26.7, E),
        plane(h, s, [(-29.5, -19.7), (-19.9, -19.7), (-19.9, -29)], e, 26.7, W),
        plane(h, s, [(-29.5, -38.4), (-19.9, -29), (-29.5, -19.7)], e, 26.7, N),
        plane(h, s, [(10.3, -38.4), (0.6, -38.4), (0.6, -29)], e, 26.7, E),
        plane(h, s, [(10.3, -19.7), (0.6, -19.7), (0.6, -29)], e, 26.7, W),
        plane(h, s, [(10.3, -38.4), (0.6, -29), (10.3, -19.7)], e, 26.7, S),
        # shaft and low rooms at the back
        plane(h, s, [(-12.8, -43.5), (-9.7, -43.5), (-9.7, -37.8), (-12.8, -37.8)], 24.8, 25.5, N),
        plane(h, s, [(-6.5, -43.5), (-9.7, -43.5), (-9.7, -37.8), (-6.5, -37.8)], 24.8, 25.5, S),
        h.part(s.ring([(-16.4, -46), (-11.5, -46), (-11.5, -43.5), (-7.7, -43.5), (-7.7, -46), (-2.9, -46), (-2.9, -37.8), (-16.4, -37.8)]), 0, 8.9),
        h.part(s.box(-11.5, -7.7, -46, -43.5), 0, 3.5),
        # flat pieces along the hall
        h.part(s.box(-31.7, -23.6, -19.7, -13.6), 0, 17.5),
        h.part(s.box(-28.0, -23.6, -13.6, 4.1), 0, 9.0),
        h.part(s.box(4.1, 9.1, -19.7, 4.1), 0, 9.0),
        # raised drive and steps
        h.part(s.box(-20.5, 1.1, 30.8, 35.0), 0, 2.6),
    ]
    for i in range(5):
        parts.append(h.part(s.box(-16.5, -5.5, 35.0 + i, 36.0 + i), 0, round(2.17 - 0.43 * i, 2)))
    # dormers, mirrored about the middle of the front (along -9.7)
    for a in (11.0, 15.0, 18.5):
        for m in (-9.7 - a, -9.7 + a):
            parts.append(h.part(s.box(m - 0.7, m + 0.7, 23.5, 25.2), 17.8, 19.6))
    for o in (10.0, 13.2, 16.6, 19.8):
        parts.append(h.part(s.box(14.6, 16.3, o - 0.7, o + 0.7), 17.8, 19.6))
        parts.append(h.part(s.box(-35.7, -34.0, o - 0.7, o + 0.7), 17.8, 19.6))
    ring = [(-36.2, 4.1), (-28.0, 4.1), (-28.0, -13.6), (-31.7, -13.6), (-31.7, -19.7), (-29.5, -19.7), (-29.5, -38.4),
            (-16.4, -38.4), (-16.4, -46), (-2.9, -46), (-2.9, -38.4), (10.3, -38.4), (10.3, -19.7), (9.1, -19.7), (9.1, 4.1),
            (16.8, 4.1), (16.8, 25.7), (1.1, 25.7), (1.1, 35), (-5.5, 35), (-5.5, 40), (-16.5, 40), (-16.5, 35), (-20.5, 35),
            (-20.5, 25.7), (-36.2, 25.7)]
    return {'o': [s.ring(ring)], 'p': parts, 'v': 60,
            'g': ['..#######..', '.####.####.', '####...####', '###########', '#.#.#.#.#.#', '###########', '#.#.#.#.#.#', '####.#.####', '####.#.####']}
