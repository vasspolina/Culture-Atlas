"""Eli and Edythe Broad Art Museum, Michigan State University, East Lansing (Zaha Hadid Architects, 2012).

The roof's outline is OpenStreetMap's, which fits the Esri aerial. The slope and the leaning ends come from the
architect's south elevation and plans and Paul Warchol's photographs (published by ArchDaily): highest at the west end,
which leans out over the plaza, and falling to nothing at the southeast tip. Published: a peak of 12 m. Measured on the
elevation against that: about 8 m where the roof breaks near the east end. Estimated: how far each side leans, the glazed
hall by the courtyard, and the courtyard's wall. The pleats of the steel skin are not drawn.
Points are metres east and north of the building's middle.
"""


def draw(h):
    s = h.site(0, 42.732789, -84.476642)
    part = h.part

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def slope(pts, base, top, roof, toward):
        q = part(ring(pts), base, top, roof, 'skillion')
        q[5] = toward
        return q

    p = []
    # The main body in four storeys of about 2 m, each reaching further west than the one below; the south side leans too.
    for lean, base, top in ((1.0, 0, 2.0), (0.75, 2.0, 4.0), (0.5, 4.0, 6.0), (0.25, 6.0, 7.6)):
        nw, sw, so = 3.5 * lean, 10.0 * lean, 2.6 * lean
        p.append(part(ring([(-42.1 + nw, 19.3 - so * 0.5), (18.5, 7.1 - so * 0.4), (15.5, -0.9), (4.0, -0.9), (18.5, -19.2 + so), (8.8, -16.7 + so), (-37.8 + sw, -4.7 + so * 0.6)]), base, top))
    # The top of it, under one roof that falls from 12 m at the west end.
    p.append(slope([(-42.1, 19.3), (18.5, 7.1), (15.5, -0.9), (4.0, -0.9), (18.5, -19.2), (8.8, -16.7), (-37.8, -4.7)], 7.6, 12.0, 3.4, 100))
    # The north point, folded down in pleats toward the east.
    p.append(slope([(18.5, 7.1), (32.0, 4.4), (25.7, -0.9), (15.5, -0.9)], 0, 8.6, 7.0, 80))
    # The south wing past the courtyard: level first, then down to the ground at its tip.
    p.append(part(ring([(4.0, -0.9), (18.5, -19.2), (38.5, -24.4), (28.8, -15.0), (15.4, -15.6)]), 0, 8.4))
    p.append(slope([(28.8, -15.0), (42.5, -15.1), (56.5, -28.9), (38.5, -24.4)], 0, 8.2, 7.8, 118))
    # The glazed hall that slopes down to the courtyard, and the courtyard's low walls.
    p.append(slope([(4.0, -0.9), (13.5, -0.9), (19.8, -14.6), (15.4, -15.6)], 0, 7.8, 4.0, 65))
    p.append(part(ring([(15.5, -5.2), (31.0, -6.0), (31.0, -7.0), (15.9, -6.2)]), 0, 1.6))
    p.append(part(ring([(30.0, -6.0), (31.2, -6.0), (39.4, -15.0), (38.0, -15.0)]), 0, 1.6))
    # The skylight's raised fins across the north half of the roof.
    p.append(part(ring([(-15.5, 12.6), (-6.4, 10.4), (-0.6, 0.6), (-8.6, 0.6)]), 8.5, 11.4))
    o = [(-42.1, 19.3), (-5.4, 12.0), (32.0, 4.4), (25.7, -1.1), (15.5, -0.7), (17.4, -5.6), (23.6, -14.4), (42.5, -15.1), (56.5, -28.9),
         (8.8, -16.7), (-37.8, -4.7)]
    mark = ['.....#.....',
            '....####...',
            '...#..####.',
            '..#.#..####',
            '.##.##..###',
            '###.###.##.',
            '#.#.###.#..',
            '#.#######..',
            '########...']
    # From the plaza at the northwest: the west end's leaning face, the body running off behind it.
    return {'o': [ring(o)], 'p': p, 'v': 120, 'g': mark}
