"""Museo de Arte Moderno, Plaza de la Cultura Juan Pablo Duarte, Santo Domingo.

José Radhamés Miniño, designed from 1973, opened 15 December 1976 as the Galería de Arte Moderno. A brutalist block in
exposed concrete: three gallery levels and a basement (Spanish Wikipedia), with a sunken sculpture patio beside it.

Sources: OpenStreetMap way 80445126 ("Museo de Arte Moderno", 38.7 m by 47.2 m, square to the plaza grid at 76°),
which matches the roof seen on Esri World Imagery; that imagery for the roof (a row of three skylight lanterns down the
middle, recessed terraces cut into the west and east sides and the south corners); a photograph of the north entrance
front from the plaza (the raised central bay that carries exhibition banners, the entrance under it, the fountain to its
north). Published: the plan size (mapped), three levels and a basement. Estimated: every height (roof 17 m from the
photograph, about six times the entrance door; the central bay 18.5 m; terraces at the first and second floor), and the
depths of the recesses (from the imagery, to a few metres).

Frame: the mapped north-west corner; `along` runs east-north-east along the north entrance front (bearing 76), `out`
runs south-south-east into the building, 0 to 47.2.
"""


def draw(h):
    s = h.site(76, 18.4717228, -69.9099516)
    P = h.part
    L, D, H = 38.7, 47.2, 17.0
    p = []
    # the body, as strips so the side recesses read: a central spine the full depth
    p.append(P(s.box(7, 31, 0, D), 0, H))
    # west side (along 0..7): full height except two recesses that step down to the first-floor roof
    for o0, o1 in ((0, 7), (15, 21), (29, 41)):
        p.append(P(s.box(0, 7, o0, o1), 0, H))
    for o0, o1 in ((7, 15), (21, 29)):
        p.append(P(s.box(0, 7, o0, o1), 0, 6))
    p.append(P(s.box(0, 7, 41, D), 0, 11))          # south-west corner terrace
    # east side (along 31..38.7): a small notch at the north and a deep court stepping to the second-floor roof
    for o0, o1 in ((0, 4), (11, 17), (31, 41)):
        p.append(P(s.box(31, L, o0, o1), 0, H))
    p.append(P(s.box(31, L, 4, 11), 0, 11))
    p.append(P(s.box(29, L, 17, 31), 0, 11))
    p.append(P(s.box(31, L, 41, D), 0, 11))         # south-east corner terrace
    # the central bay of the entrance front, standing a little forward and above the roof line
    p.append(P(s.box(14, 26, -1.5, 3), 4.5, 18.5))
    # the entrance canopy under it
    p.append(P(s.box(13, 27, -4, 0), 3.6, 4.2))
    # three skylight lanterns down the middle of the roof
    for o0, o1 in ((9, 15.5), (16.5, 23), (24, 30.5)):
        p.append(P(s.box(15.5, 23.5, o0, o1), H, H + 1.8, 1.0, 'hipped'))
    # rooftop plant rooms seen on the imagery, east of the lanterns
    p.append(P(s.box(26, 30, 19, 26), H, H + 2.2))
    return {
        'o': [s.box(0, L, 0, D)],
        'p': p,
        'v': 166,
        'g': [
            '...#####...',
            '...#####...',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.###.#.#',
            '###########',
            '####...####',
            '####...####',
        ],
    }
