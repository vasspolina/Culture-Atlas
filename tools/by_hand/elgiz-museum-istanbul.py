"""Elgiz Museum, Maslak: the long, low glass-fronted building at the foot of the Beybi Giz Plaza tower, with the
museum's sculpture terrace on its roof.

Sources: the museum's photograph of its entrance, photographs of the glass front and of the terrace (My Art Guides, Flickr),
five dated Esri satellite pictures and OpenStreetMap's outline, which fits them.
Measured: the plan (about 82 by 25 m), the gravel terrace over the western half and the plant on the eastern half. Estimated:
the heights (roof 6.3 m, parapet 7.3 m, from the doors in the photographs), the place of the entrance along the front, and
the plant, which is drawn as a few blocks. The museum may not fill the eastern end. The office tower is left out: it is a
separate block of offices, and the museum is not in it.

`along` runs east (bearing 97.2) from the south-west corner, `out` runs south to the forecourt; the building has out < 0.
"""


def draw(h):
    s = h.site(97.2, 41.10983333 + 37.4 / 111320, 29.02044444 - 5.3 / 83880.0)
    P, b = h.part, s.box
    ring = [(0, 0), (65.8, 0), (83.0, -13.3), (83.0, -25.4), (0, -25.4)]
    p = [
        P(s.ring(ring), 0, 6.3),
        # parapet of the terrace
        P(b(0, 46, -0.4, 0), 6.3, 7.3), P(b(0, 0.4, -25.4, -0.4), 6.3, 7.3), P(b(0.4, 46, -25.4, -25), 6.3, 7.3),
        P(b(45.6, 46, -25, -0.4), 6.3, 7.3),
        # the eastern roof and its plant
        P(s.ring([(46, 0), (65.8, 0), (83.0, -13.3), (83.0, -25.4), (46, -25.4)]), 6.3, 7.3),
        P(b(47, 58, -24.6, -20.6), 7.3, 9.3), P(b(60, 72, -24.4, -20), 7.3, 9.0), P(b(50, 56, -17, -12), 7.3, 8.8),
        P(b(60, 68, -16.5, -10), 7.3, 9.2), P(b(72, 79, -18, -13.5), 7.3, 8.8),
        # the name panel and the glass porch under it
        P(b(29.5, 37.5, 0, 0.3), 4.7, 7.6),
        P(b(29.8, 37.2, 0, 2.6), 0, 3.0),
        # the second doorway on the forecourt
        P(b(47.5, 53, 0, 1.6), 0, 3.0),
    ]
    # mullions of the glass front
    for i in range(14):
        a = 2 + 4.6 * i
        if not (29 < a < 38 or 47 < a < 53.5):
            p.append(P(b(a, a + 0.2, 0, 0.15), 0, 6.3))
    o = [s.ring(ring)]
    g = ['...........',
         '...#....#..',
         '..##..#.##.',
         '###########',
         '#.#.###.#.#',
         '###.###.###',
         '#.#.###.#.#',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#']
    return {'o': o, 'p': p, 'v': 345, 'g': g}
