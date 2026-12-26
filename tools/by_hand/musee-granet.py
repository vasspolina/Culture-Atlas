"""Musée Granet, place Saint-Jean-de-Malte, Aix-en-Provence: the former priory beside the church, with the wings added
from 1860 on, after 1870 and in 1900, enlarged about 1940 and rebuilt inside from 1990 to 2005 (dates: French Wikipedia).

The plan is OpenStreetMap's outline. Every height is measured on the IGN's LiDAR HD surface model (height above ground,
0.5 m grid): eaves about 13 m, ridges 14 to 15.5 m. The front on the square was checked against photographs on Wikimedia
Commons (Musée Granet Aix en Provence.jpg, Musee Granet by Malost.jpg and others): two storeys, an attic of oval windows,
an arched door over a few steps. The church next to it and the Granet XXe chapel nearby are not drawn.
`along` runs from the square's west end east along the front (bearing 73.8), `out` runs south, away from the square.
"""


def draw(h):
    s = h.site(73.8, 43.52538, 5.4528)
    b, part = s.box, h.part
    p = [
        # The old priory on the square: tiled roof, cornice, the door and its steps.
        part(b(-28.3, 2.4, -16.4, -0.5), 0, 15.2, 2.2, 'hipped'),
        part(b(-28.5, 2.4, -16.9, -16.2), 12.4, 13.0),
        part(b(-14.6, -11.2, -16.8, -16.3), 1.2, 6.8),
        part(b(-14.8, -11.0, -18.0, -16.3), 0, 1.2),
        part(b(-16.0, -9.8, -19.0, -16.3), 0, 0.6),
        # The spine that joins the wings, with a long glazed strip along its roof.
        part(b(0.0, 7.1, -16.4, -1.0), 0, 12.8),
        part(b(1.4, 4.4, -14.0, 12.0), 12.8, 13.8, 1.0, 'gabled'),
        part(b(-4.0, 7.1, -1.0, 14.0), 0, 13.0),
        # The east wing.
        part(b(7.1, 43.7, -2.2, 6.0), 0, 13.7, 2.0, 'gabled'),
        # The lower blocks south of it.
        part(b(7.1, 16.2, 6.0, 13.9), 0, 13.6),
        part(b(8.4, 15.0, 7.2, 10.6), 13.6, 14.4, 0.8, 'gabled'),
        part(b(16.2, 25.6, 6.0, 12.7), 0, 12.7, 0.8, 'gabled'),
        # The south wing, whose outer wall follows rue Roux-Alphéran at a slant.
        part(s.ring([(-29.3, 12.6), (-4.0, 12.2), (-4.0, 24.0), (-29.3, 20.2)]), 0, 14.8, 2.8, 'hipped'),
        part(s.ring([(-4.0, 12.2), (3.7, 14.0), (3.7, 25.2), (-4.0, 24.0)]), 0, 14.0),
    ]
    outline = s.ring([(7.2, -1.6), (7.1, -16.5), (-28.1, -16.3), (-28.9, -0.6), (-4.1, -0.4), (-4.0, 12.2), (-29.3, 12.8), (-29.3, 20.2),
                      (3.7, 25.2), (3.7, 14.0), (14.8, 13.9), (14.8, 12.8), (25.6, 12.6), (25.6, 6.2), (43.9, 5.6), (43.5, -2.8)])
    # The front on the square: tiled roof, two rows of windows, the arched door in the middle.
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 164, 'g': mark}
