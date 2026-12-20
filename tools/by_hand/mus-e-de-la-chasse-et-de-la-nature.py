"""Musée de la Chasse et de la Nature, Paris: the Hôtel de Guénégaud and the Hôtel de Mongelas, side by side on the
east side of the rue des Archives (nos 60 and 62) in the Marais, the Guénégaud on the corner of the rue des Quatre-Fils.

Hôtel de Guénégaud: François Mansart, 1651-1655, for Henri du Plessis-Guénégaud; restored for the Fondation François
Sommer, museum opened 1967. A courtyard house between court and garden: a low street range with a balustraded terrace
and the carriage gate, a full-height wing on the rue des Quatre-Fils corner and a narrower one on the north side, and
the corps de logis at the back facing the garden (central avant-corps with a pediment). Two storeys of dressed stone
under a tall slate mansard with dormers. Hôtel de Mongelas (c. 1703-1704, joined to the museum in 2007): the same
scheme, a street range with an arched porte-cochère, two side wings and a corps de logis with a carved pediment on the
court, two storeys and a mansard.

Sources: the OpenStreetMap multipolygons of both hôtels (cadastre outlines, with each courtyard as a hole: the plan,
the courts and the wing widths come from them); Wikimedia Commons photographs of the rue des Archives front, the corner
on the rue des Quatre-Fils, the garden front over the railing, and both courtyards. No published heights: the cornice
(about 11.5 m) and roof heights (5 to 6.5 m) are estimates from the photographs, scaled from people and doors; the
street range of the Guénégaud (about 7.5 m) likewise.

Frame: `along` runs north-north-east up the rue des Archives (bearing 37.6) from the corner with the rue des
Quatre-Fils; `out` runs east-south-east into the block, away from the street.
"""


def draw(h):
    s = h.site(37.6, 48.8612473, 2.3583064)   # the street corner of the Hôtel de Guénégaud
    P = h.part

    def ring(pts):
        return s.ring(pts)

    def wall(o):            # the party wall between the two hôtels runs from (25.7, 0) to (24.7, 27.9)
        return 25.7 - o / 27.9

    parts = [
        # Hôtel de Guénégaud
        P(s.box(0, 6.8, 0, 23.4), 0, 17.5, 6, 'mansard'),               # corner wing on the rue des Quatre-Fils
        P(ring([(20.4, 0), (wall(0), 0), (wall(23.4), 23.4), (20.4, 23.4)]), 0, 16, 4.5, 'mansard'),   # north wing
        P(s.box(6.8, 20.4, 0, 5.4), 0, 7.5),                              # street range with the gate and terrace
        P(ring([(-0.5, 23.4), (wall(23.4), 23.4), (24.5, 33.2), (-0.7, 33.2)]), 0, 18, 6.5, 'mansard'),  # corps de logis
        P(s.box(10.6, 15.7, 33.2, 33.9), 0, 11.5),                        # garden avant-corps
        P(s.box(10.6, 15.7, 32.6, 33.9), 11.5, 14, 2.5, 'gabled'),        # its pediment
        P(s.box(1.0, 2.6, 26.5, 28.0), 12, 21),                           # chimney stacks
        P(s.box(21.5, 23.0, 27.5, 29.0), 12, 20),
        # Hôtel de Mongelas
        P(ring([(25.7, 0), (46.2, 0), (46.0, 6.1), (wall(6.1), 6.1)]), 0, 17, 5.5, 'mansard'),       # street range
        P(ring([(wall(6.1), 6.1), (29.9, 6.1), (29.9, 20.0), (wall(20.0), 20.0)]), 0, 15.5, 4, 'mansard'),   # south wing
        P(s.box(42.4, 46.0, 6.1, 20.0), 0, 15.5, 4, 'mansard'),                                         # north wing
        P(ring([(wall(20.0), 20.0), (45.5, 20.0), (45.1, 27.6), (24.7, 27.9)]), 0, 16.5, 5, 'mansard'),    # corps de logis
        P(s.box(33.5, 38.5, 19.4, 20.0), 11.5, 14, 2.5, 'gabled'),       # court pediment
        P(s.box(31.0, 32.5, 1.5, 3.0), 12, 20),                           # chimney
    ]
    o = [
        ring([(0, 0), (25.7, 0), (24.4, 33.9), (-0.8, 33.5)]),
        ring([(25.7, 0), (46.2, 0), (45.1, 27.6), (24.7, 27.9)]),
    ]
    g = [
        '...........',
        '..#.#.#.#..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.###.#.#',
        '#.#.#.#.#.#',
        '#...#.#...#',
        '###########',
    ]
    return {'o': o, 'p': parts, 'v': 85, 'g': g}
