"""Kanazawa Yuwaku Yumeji-kan: a small museum at the hot spring, known by its round tower on the street corner, with a
deep porch behind it and two low halls under hipped roofs.

Outline from OpenStreetMap; the roofs, the porch and the round opening in it from the aerial picture of Japan's mapping
agency, moved about 4 m to lie on that outline, which agrees with the rest of the street map. Photographs of the tower and
the street front (the museum's site, Walker Plus, visitors' on Fortravel).
Estimated from the photographs, scaled by the tower's width of 7.3 m: tower eaves 7 m and top 8.6 m, porch 4.4 m, the
hall behind 7.6 m to its eaves, the hall on the right 5.4 m. The back was seen only from above. The ground, which rises
about 3 m to the east, is drawn flat. No source named the architect.
`along` runs south-east (135 degrees) with the street front, `out` runs to the street.
"""


def draw(h):
    s = h.site(135, 36.485972, 136.757444)
    b = lambda a0, a1, o0, o1, z0, z1, r=0, k='': h.part(s.box(a0, a1, o0, o1), z0, z1, r, k)
    porch = s.ring([(-12.4, -1.8), (4.4, -1.8), (4.4, 8.9), (-10.2, 8.9)])
    p = [
        # The round tower: the wall, the wide eaves, the low roof and its lantern.
        h.part(s.circle(-13.9, 9.4, 3.65), 0, 6.8),
        h.part(s.circle(-13.9, 9.4, 4.3), 6.8, 7.2),
        h.part(s.circle(-13.9, 9.4, 3.9), 7.2, 8.1, .8, 'cone'),
        h.part(s.circle(-13.9, 9.4, 1.6), 7.8, 8.6),
        # The round entrance beside it, and its canopy.
        h.part(s.circle(-9.3, 7.2, 1.9), 0, 3.3), h.part(s.circle(-8.9, 7.6, 2.7), 3.1, 3.4),
        # The porch roof with its round opening, on columns, and the glazed foyer behind.
        [[porch, s.circle(.8, 5.9, 1.7)[::-1]], 3.3, 4.4, 0, '', None, 0],
        h.part(s.ring([(-12.4, -1.8), (4.4, -1.8), (4.4, 2.5), (-9.8, 2.5)]), 0, 3.3),
        # The hall behind and the hall on the right.
        b(-11, 11.2, -13.3, -1.8, 0, 7.6), b(-9.6, 8, -12, -3.6, 7.6, 8.8, 1.2, 'hipped'),
        b(4.4, 19.2, -6, 8.6, 0, 5.4), b(5.6, 17.2, -1.8, 6.8, 5.4, 6.6, 1.2, 'hipped'),
    ]
    p += [h.part(s.circle(a, 7.6, .45, 12), 0, 3.3) for a in (-5.2, -1.2, 2.8)]
    c = s.circle(-13.9, 9.4, 3.65)
    o = s.ring([(-12.4, -1.8), (-11, -1.8), (-11, -13.3), (11.2, -13.3), (11.2, -6), (19.2, -6), (19.2, 8.6), (4.4, 8.9), (-9.8, 8.9), (-11.5, 7)])
    mark = ['..###......',
            '.#####.....',
            '#######....',
            '.#####.....',
            '.#.#.#.####',
            '.##########',
            '.##########',
            '.#.#.#.#.#.',
            '.#####.#.#.',
            '.#####.#.#.']
    return {'o': [c, o], 'p': p, 'v': 65, 'g': mark}
