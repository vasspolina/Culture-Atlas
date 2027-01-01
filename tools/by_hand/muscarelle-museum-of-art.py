"""Muscarelle Museum of Art, William & Mary, Williamsburg: the low brick museum of 1983 (Carlton Abbott), with the
wall of coloured tubes on its south side, and the wedge-shaped wing by Pelli Clarke & Partners that reopened it in
February 2025 as the Martha Wren Briggs Center for the Visual Arts, the two joined by a glazed entrance hall.

The plan is OpenStreetMap's outline (the way named for the museum, already redrawn with the new wing), which fits
the Esri aerial picture of the finished building; the line between old and new is taken from the roofs on that
picture. No heights are published. Heights are read from photographs of the finished building (Archinect, the
Virginian-Pilot, the engineers MBP, William & Mary News): the new wing has two tall glazed storeys and stands about
13 m by a cyclist in front of it, the entrance hall a little lower, the old museum about 6.5 m by a person before
the coloured wall. The blocks that rise a little above the old museum's roof are left out: their place is not clear.
`along` runs east (bearing 90), `out` runs south.
"""


def draw(h):
    s = h.site(90, 37.2678, -76.716)
    part = h.part
    wing = [(-43.7, 1.2), (-33.6, -5.0), (-37.7, -11.8), (-18.0, -23.4), (-5.0, 1.0), (-3.4, 6.3), (-13.6, 49.6)]
    hall = [(-3.4, 6.3), (4.9, 1.3), (1.5, -3.5), (-5.0, 1.0)]
    old = [(-18.0, -23.4), (-23.5, -33.0), (-20.5, -41.7), (-17.0, -38.4), (-15.1, -39.8), (-13.5, -37.5), (3.6, -33.1), (8.3, -36.2), (9.0, -37.7),
           (16.9, -24.7), (25.5, -22.7), (27.3, -20.2), (25.5, -11.4), (36.9, 8.9), (10.9, 2.9), (4.9, 1.3), (1.5, -3.5), (-5.0, 1.0)]
    p = [
        part(s.ring(wing), 0, 13.0),
        part(s.ring(hall), 0, 10.5),
        part(s.ring(old), 0, 6.5),
    ]
    outline = s.ring([(-20.5, -41.7), (-17.0, -38.4), (-15.1, -39.8), (-13.5, -37.5), (3.6, -33.1), (8.3, -36.2), (9.0, -37.7), (16.9, -24.7),
                      (25.5, -22.7), (27.3, -20.2), (25.5, -11.4), (36.9, 8.9), (10.9, 2.9), (4.9, 1.3), (-3.4, 6.3), (-13.6, 49.6), (-43.7, 1.2),
                      (-33.6, -5.0), (-37.7, -11.8), (-18.0, -23.4), (-23.5, -33.0)])
    # The tall wing with its sharp corner on the left, the entrance hall, the low museum with the coloured wall.
    mark = ['...........',
            '...........',
            '#..........',
            '##.........',
            '###........',
            '####.......',
            '#####.#....',
            '#####.#####',
            '#####.#.#.#',
            '#####.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 315, 'g': mark}
