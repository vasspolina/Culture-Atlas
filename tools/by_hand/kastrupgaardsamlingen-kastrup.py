"""Kastrupgaardsamlingen, in Kastrupgaard, the country house the sculptor and architect Jacob Fortling built for himself about 1749-53;
a museum since 1977 (the museum's site, Around Us).

Four ranges round a yard. Plan: OpenStreetMap's outline; roofs: the Esri picture. The main house stands on the east side: two full
storeys over a cellar under a steep tiled gable roof, front to the yard; the low ranges join it on both sides. The wider west wing
has a second ridge across it. Heights are estimated: the main house (eaves 8.2 m, ridge 12.5 m) and the low ranges (2.8 and
6.3 m) from the perspective of the museum's photograph of the yard front, with the front's 28 m as scale; the west wing (3 and
7.4 m) from its width and the pictures of the galleries inside. No photograph of its outside was found. Chimneys are left out.
`along` runs from the west wing to the main house (east by north), `out` toward the south range.
"""


def draw(h):
    lat, lon = 55.63469, 12.63857
    s = h.site(75, lat, lon)
    w = h.site(68.9, lat, lon)      # the west wing stands 6 degrees askew
    p = []

    def add(ring, *r):
        p.append(h.part(ring, *r))

    # North range, and the pieces that tie it to the main house and the west wing.
    add(s.box(-18.4, 24.1, -28.8, -20.7), 0, 6.3, 3.5, 'hipped')
    add(s.box(16.3, 24.4, -24.8, -11.6), 0, 6.3, 3.5, 'gabled')
    # The main house.
    add(s.ring([(16.5, -11.6), (24.6, -11.6), (25.5, 16.9), (17.5, 16.9)]), 0, 12.5, 4.3, 'gabled')
    # South range and its corners.
    add(s.ring([(17.5, 16.9), (25.5, 16.9), (26, 30.4), (17.7, 30.4)]), 0, 6.3, 3.5, 'gabled')
    add(s.ring([(-12.2, 25.2), (25.8, 26), (26.1, 35), (-11.9, 33.4)]), 0, 6.3, 3.5, 'hipped')
    add(s.ring([(-13.2, 19), (-4.8, 19), (-4.4, 29.4), (-12.2, 29.4)]), 0, 6.3, 3.5, 'gabled')
    # West wing, and the ridge across it.
    add(w.box(-21.2, -6.9, -19.5, 20.4), 0, 7.4, 4.4, 'gabled')
    add(w.box(-21.2, -6.9, -10.3, 1.7), 0, 7.4, 4.4, 'gabled')
    o = [s.ring([(-18.8, 22.5), (-13, 21.8), (-11.9, 33.4), (26.1, 35), (24.1, -28.8), (-18.4, -28.8), (-17.7, -17.9), (-23.2, -17.1)]),
         s.ring([(-9.1, -20.6), (16.3, -20.8), (16.5, -11.3), (17.5, 16.9), (17.7, 25.8), (-4.4, 25.3), (-5, 18.6), (-8.3, -13.7)])]
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Over the west wing into the yard, at the main house's front.
    return {'o': o, 'p': p, 'v': 60, 'g': mark}
