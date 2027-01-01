"""Maison des esclaves (Wood Home), Agbodrafo, Togo (built about 1835 for the trader John Henry Wood).

From photographs captioned as the slave house of Agbodrafo (Alamy, Tripadvisor's page for the house,
27avril.com, togo-tourisme.fr): one Afro-Brazilian house of a single storey raised on a low cellar, six
arched windows and a door on the long front, a hipped roof with a deep eave, and in the middle of the front a
porch of four square pillars under its own roof, reached by a straight flight of steps. The plan is placed on
the hipped roof of about 21 by 12 m that the Esri aerial view (zoom 18) shows at the pin, with the porch
standing out to the south into a sandy yard with trees, as in the photographs; OpenStreetMap maps no outline
here. The house is described as 21.6 m long and about 10 m wide (UNESCO tentative-list text, from memory,
agreeing with the aerial view). Heights are read from the photographs against the people in the doorway and
the nine steps: floor about 1.5 m above the yard, eaves about 5 m, ridge about 6.9 m.
`along` runs east with the front, `out` runs south into the yard.
"""


def draw(h):
    s = h.site(92, 6.20379, 1.47685)
    part = h.part
    p = []
    # The house on its cellar, and the hipped roof with its eave.
    p.append(part(s.box(-11.5, 10.1, -8.5, 1.5), 0, 5.0))
    p.append(part(s.box(-12.2, 10.8, -9.2, 2.2), 4.9, 6.9, 2.0, 'hipped'))
    # The porch: its floor, four pillars and roof.
    p.append(part(s.box(-3.4, 2.0, 1.5, 5.0), 0, 1.5))
    for a in (-3.4, 1.4):
        for o in (1.6, 4.4):
            p.append(part(s.box(a, a + 0.6, o, o + 0.6), 1.5, 5.3))
    p.append(part(s.box(-4.2, 2.8, 1.5, 5.8), 5.3, 6.3, 1.0, 'hipped'))
    # The steps down to the yard.
    p.append(part(s.box(-1.8, 0.4, 5.0, 6.3), 0, 1.0))
    p.append(part(s.box(-1.8, 0.4, 6.3, 7.6), 0, 0.5))
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '####...####']
    o = s.ring([(-12.2, -9.2), (10.8, -9.2), (10.8, 2.2), (2.8, 2.2), (2.8, 5.8), (0.4, 5.8), (0.4, 7.6),
                (-1.8, 7.6), (-1.8, 5.8), (-4.2, 5.8), (-4.2, 2.2), (-12.2, 2.2)])
    # Seen from the yard: the camera looks north.
    return {'o': [o], 'p': p, 'v': 2, 'g': mark}
