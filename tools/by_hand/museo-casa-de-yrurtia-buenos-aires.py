"""Museo Casa de Yrurtia, O'Higgins 2390 at the corner of Blanco Encalada, Belgrano: the sculptor Rogelio Yrurtia's
Spanish colonial revival house, one storey with a balustraded roof terrace, and a tiled two-storey wing.

Sources: two street photographs of the corner by the city (parcel 025-027-001), a Flickr photograph of the same corner,
five dated Esri satellite pictures, the parcel's outline (Buenos Aires cadastre) and OpenStreetMap's outline.
Measured on them: the outline, the roof terrace, the tiled wings, the courtyard. Estimated, from people and doors in the
photographs: every height (cornice 5.4 m, balustrade 6.4 m, portal crest 7.2 m, two-storey wing 7.6 m to the eave).

`along` runs down O'Higgins (bearing 144) from the street corner, `out` runs back from O'Higgins into the plot.
"""


def draw(h):
    s = h.site(144.0, -34.5571043, -58.4554234)
    P = h.part
    b = s.box
    p = [
        # the one-storey house under its roof terrace: corner pavilion, lower middle with the portal, far pavilion
        P(b(0, 6.7, 0, 12), 0, 5.4),
        P(b(6.7, 17.7, 0.6, 6.5), 0, 4.9),
        P(b(6.7, 17.7, 6.5, 12), 0, 5.4),
        P(b(17.7, 23.3, 0, 13), 0, 5.4),
        # balustrades
        P(b(0, 6.7, 0, 0.35), 5.4, 6.4), P(b(0, 0.35, 0.35, 12), 5.4, 6.4), P(b(6.35, 6.7, 0.35, 6.5), 5.4, 6.4),
        P(b(17.7, 23.3, 0, 0.35), 5.4, 6.4), P(b(17.7, 18.05, 0.35, 6.5), 5.4, 6.4), P(b(22.95, 23.3, 0.35, 13), 5.4, 6.4),
        P(b(6.7, 17.7, 0.6, 0.95), 4.9, 5.7),
        # corner urns
        P(b(0, 0.7, 0, 0.7), 5.4, 7.2, 0.6, 'pyramidal'), P(b(6, 6.7, 0, 0.7), 5.4, 7.2, 0.6, 'pyramidal'),
        P(b(17.7, 18.4, 0, 0.7), 5.4, 7.2, 0.6, 'pyramidal'),
        P(b(0, 0.7, 11.3, 12), 5.4, 7.0, 0.6, 'pyramidal'),
        # the portal: two steps and a crest
        P(b(10.2, 14.2, 0.1, 1.0), 0, 5.9), P(b(11.2, 13.2, 0.1, 1.0), 5.9, 6.7), P(b(11.8, 12.6, 0.1, 1.0), 6.7, 7.4),
        # the carved windows either side of it
        P(b(7.3, 9.4, 0.2, 0.6), 1.4, 4.7), P(b(15, 17.1, 0.2, 0.6), 1.4, 4.7),
        # the carved double window on Blanco Encalada
        P(b(-0.4, 0, 2.2, 5.8), 1.2, 3.9),
        # the two-storey wing on Blanco Encalada
        P(b(-0.2, 6.2, 12, 18.3), 0, 9.3, 1.7, 'hipped'),
        # tiled wings on the garden, the low one at the far end of O'Higgins
        P(b(6.2, 10.2, 13.4, 18.8), 0, 4.2, 0.9, 'hipped'),
        P(b(16.4, 23.4, 13, 19.2), 0, 5.6, 1.4, 'hipped'),
        P(b(23.3, 28.8, 1, 6.4), 0, 4.8, 1.3, 'hipped'),
        # the platform and its steps on the street
        P(b(7.5, 28, -2.4, 0), 0, 0.5), P(b(-1.6, 7.5, -2.4, 0), 0, 0.8), P(b(-1.6, 0, 0, 12), 0, 0.5),
    ]
    o = [s.ring([(-0.2, 0), (23.3, 0), (23.3, 1), (28.8, 1), (28.8, 6.4), (23.4, 6.4), (23.4, 19.2), (16.4, 19.2), (16.4, 12),
                 (10.2, 12), (10.2, 18.8), (-0.2, 18.8)])]
    g = ['.....#.....',
         '....###....',
         '#.#.###.#.#',
         '###########',
         '###########',
         '#.#.#.#.#.#',
         '#.#.#.#.#.#',
         '#####.#####']
    return {'o': o, 'p': p, 'v': 205, 'g': g}
