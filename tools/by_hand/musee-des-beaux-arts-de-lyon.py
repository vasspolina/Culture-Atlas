"""Musee des Beaux-Arts de Lyon: the Palais Saint-Pierre, 20 place des Terreaux (the abbey of the Dames de Saint-Pierre,
rebuilt by Francois Royers de La Valfeniere from 1659, finished after 1672; interiors 1676 to 1687; a museum since
1803), with the old abbey church of Saint-Pierre on its south side, part of the museum since 1907 (bell tower by
Antoine Degerando, 1740s).

There is no mapped file for this record. OpenStreetMap (read from the API, December 2026) outlines the palace as a
relation "Palais Saint-Pierre" (Wikidata Q2820699): a four-sided block about 100 m by 77 m round the cloister garden,
and south of it the church (way "Eglise Saint-Pierre-des-Terreaux", whose note says it is part of the museum) with its
bell tower. Neither carries a height. Outlines here are those rings, simplified to their corners.

Massing from photographs on Wikimedia Commons: a panorama of the front on the place des Terreaux ("Palais Saint Pierre
- Lyon I (FR69) - 2026-08-23 - 3.jpg"): a long Italian front of a tall ground floor with mezzanine, two storeys and
a balustrade, with a central pavilion one storey higher and slightly raised end pavilions; and two views from the
roofs on the south ("Cour du palais Saint-Pierre - Vue d'en haut.jpg", "... - Clocher vu des toits.jpg"): low hipped
roofs of round tiles with dormers behind the balustrade, the church nave under a long tiled gable, and the square
bell tower with its dome and lantern.

Published: none of the heights; the plan comes from OpenStreetMap. Estimated from the photographs (floor counts and
window rhythm): cornice 20.5 m, roofs rising 3.5 m behind it, end pavilions 23 m, central pavilion 26 m, the church
nave walls 14 m and ridge 21 m, the bell tower 27 m to its cornice and 36 m to the top of its lantern.

`along` runs east (bearing 81), along the front on the place des Terreaux; `out` runs south (bearing 171), towards
the church. The Terreaux front is at out = -54, the rue Edouard-Herriot front at along = 52, the rue Paul-Chenavard
front at along = -50, the garden between along -33 and 35, out -36 and 5. The pin stands in the cloister garden.
"""


def draw(h):
    s = h.site(81, 45.7667, 4.83365)
    part = h.part
    p = []
    cornice, ridge = 20.5, 24.0
    # The four wings round the garden, each under a low hipped roof behind the balustrade.
    wings = [
        [(-49, -54), (52, -52), (52, -36), (-49, -36)],      # place des Terreaux
        [(-51, 5), (51, 5), (47, 23), (-52, 22)],           # south, towards the church
        [(-49, -54), (-31, -54), (-34, 22), (-52, 22)],     # rue Paul-Chenavard
        [(34, -53), (52, -52), (47, 23), (32, 23)],         # rue Edouard-Herriot
    ]
    for w in wings:
        p.append(part(s.ring(w), 0, ridge, ridge - cornice, 'hipped'))
    # On the Terreaux front: the central pavilion, a storey higher, and the end pavilions.
    p.append(part(s.ring([(-10, -55), (10, -55), (10, -37), (-10, -37)]), 0, 26.0))
    p.append(part(s.ring([(-49, -54), (-37, -54), (-37, -38), (-49, -38)]), 0, 23.0))
    p.append(part(s.ring([(40, -52), (52, -52), (52, -38), (40, -38)]), 0, 23.0))
    # The church: the nave and its side chapels under one tiled gable, the choir at the east end.
    p.append(part(s.ring([(-53, 33), (10, 33), (10, 53), (-53, 53)]), 0, 21.0, 7.0, 'gabled'))
    p.append(part(s.ring([(10, 36), (17, 39), (17, 47), (10, 50)]), 0, 18.0, 4.0, 'hipped'))
    # The bell tower on the south side of the nave: square shaft, dome, lantern.
    p.append(part(s.box(-10, -3, 52, 59), 0, 27.0))
    p.append(part(s.box(-10, -3, 52, 59), 27.0, 31.0, 4.0, 'dome'))
    p.append(part(s.box(-7.6, -5.4, 54.4, 56.6), 31.0, 36.0, 1.5, 'dome'))
    outline = [
        s.ring([(-49, -54), (52, -52), (52, -41), (50, -12), (51, 6), (47, 23), (-52, 22), (-50, -6), (-49, -39)]),
        s.ring([(-31, -36), (35, -36), (34, -15), (32, 5), (-34, 5), (-33, -16)]),
        s.ring([(-53, 40), (-48, 39), (-25, 36), (-21, 31), (-4, 28), (0, 29), (0, 36), (13, 38), (17, 43), (16, 49),
                (6, 51), (0, 49), (-3, 54), (-3, 59), (-10, 59), (-16, 54), (-28, 54), (-33, 50), (-53, 45)]),
    ]
    # Its mark: the Terreaux front, its rows of windows and the raised central pavilion.
    mark = ['....###....',
            '....#.#....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    # Seen from the place des Terreaux, looking south at the front.
    return {'o': outline, 'p': p, 'v': 171, 'g': mark}
