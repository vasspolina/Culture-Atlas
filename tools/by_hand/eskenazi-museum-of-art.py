"""Eskenazi Museum of Art, 1133 East 7th Street, Indiana University, Bloomington (I. M. Pei & Partners, 1978-82;
renovated by Ennead Architects, 2017-19).

The building stands about 280 m west of the record's pin, between the Fine Arts Building and Woodburn Hall: it is
OpenStreetMap way 154762561 ("Sidney and Lois Eskenazi Museum of Art", wikidata Q6023573), and an Esri aerial view
shows the same plan. Wikipedia and the museum describe two concrete wings joined by a triangular atrium under a glass
roof of triangles; the 2019 sky bridge crosses it at the third floor. The plan here is taken from OpenStreetMap's
footprint, checked against the aerial view: the west wing (galleries) with a straight west wall 68.5 m long and a
long north-east face running to a sharp prow; the south-east wing a triangle with a straight east wall and its sharp
south tip; the glass atrium in the wedge between them, with the entrance slot at its south-west end. The walled
sculpture terrace north of the atrium, which OpenStreetMap includes, is open ground and is left out.
No height is published. The heights are estimated from the Commons photograph "IU Art Museum.jpg" (taken from the
south-west, the 21 ft Indiana Arc in front) and from shadow lengths in the aerial view: west wing about 23 m, the
south-east wing about 16 m with a railed roof, the atrium glass about 19 m.
`along` runs north up the west wall from its south-west corner; `out` runs east.
"""


def draw(h):
    s = h.site(0, 39.1688821, -86.5200519)
    part = h.part

    def ring(pts):            # (east, north) in metres from the south-west corner
        return s.ring([(n, e) for e, n in pts])

    west = [(0, 0), (0.1, 68.5), (59.8, 34.4), (47.5, 26.7), (26.0, 38.0), (26.0, 13.0)]
    atrium = [(26.0, 6.5), (26.0, 38.0), (54.5, 23.0)]
    southeast = [(20.1, 3.6), (59.5, 26.6), (59.0, -19.2)]
    p = [
        part(ring(west), 0, 23.0),
        part(ring(atrium), 0, 19.0),
        part(ring(southeast), 0, 16.0),
        # the rooftop plant room on the south-east wing seen in the aerial view
        part(ring([(52.0, 12.0), (57.0, 12.0), (57.0, 16.5), (52.0, 16.5)]), 16.0, 18.5),
    ]
    outline = ring([(0, 0), (0.1, 68.5), (59.8, 34.4), (47.5, 26.7), (53.4, 23.0), (59.5, 26.6), (59.0, -19.2),
                    (20.1, 3.6), (25.9, 6.5), (26.0, 13.0)])
    return {
        'o': [outline],
        'p': p,
        'v': 40,
        'g': [
            '.####......',
            '#####......',
            '#####......',
            '#####......',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '#####.#####',
        ],
    }
