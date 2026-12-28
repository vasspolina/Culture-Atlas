"""Musee Camille Claudel, 10 rue Gustave Flaubert, Nogent-sur-Seine: Adelfo Scaranello's brick museum, opened in March 2017,
built onto the Maison Claudel, where the sculptor's family lived. The old house with its mansard roof and the new wings stand
round a gravel court; a square brick tower with a glazed top storey rises over the low glass-fronted entrance.

Sources: photographs from the court, the entrance side, the north and both streets (amc-archi.com, lemoniteur.fr,
pavillon-arsenal.com, museesgrandest.org, museecamilleclaudel.com, menschmaus.eu); architect and dates from
pavillon-arsenal.com and museecamilleclaudel.fr; OpenStreetMap for the outlines (its way for the site and its museum node);
IGN aerial photograph and LiDAR HD. Measured, above the entrance court: tower 13.3 m, low roofs 4.1 m, street wing 8.1 and
10.1 m, Maison Claudel about 12.2 m at the ridge, the house further along the street 11.2 m. The street at the back lies 1 to 4 m
lower than the court; the map is flat and the drawing starts from the court.
Estimated: the Maison Claudel's eaves (8.2 m, from the photographs) and the break in its mansard. That the older house at the
north-west end belongs to the museum is inferred: its restored front carries the same new brick and windows, and the museum's low
roof runs on to its back wall. The entrance screen, dormers and chimneys are left out.

Frame: h.site(132.6) at 48.4943857, 3.5006636, the museum's place on the map: `along` runs south-east with the Maison
Claudel, `out` runs south-west to the street behind it, in metres.
"""


def draw(h):
    s = h.site(132.6, 48.4943857, 3.5006636)
    P = h.part
    b, r = s.box, s.ring
    ALONG, OUT = 132.6, 222.6

    def lean(q, bearing):      # a one-way slope, falling towards the bearing
        q[5] = round(bearing % 360)
        return q

    p = [
        # tower, its lower shoulder, the low roofs round it
        P(b(-16.4, 0.4, -11.5, 2.5), 0, 9.7),
        P(b(-16.4, 0.4, -11.5, 2.5), 9.7, 13.3),
        P(b(-18.9, -16.4, -8.5, -0.5), 0, 9.7),
        P(r([(-16.4, -4.0), (0.4, -9.4), (2.0, -8.8), (9.9, -5.2), (5.1, 7.9), (5.1, 11.5), (-14.0, 13.6), (-26.4, 13.6),
             (-26.7, 8.6), (-16.4, 7.2)]), 0, 4.1),
        P(r([(-26.4, -17.2), (-16.2, -16.2), (-13.8, -12.6), (-13.6, -11.5), (-16.4, -11.5), (-16.4, -3.7), (-24.8, -3.6)]), 0, 3.9),
        # new wing on the street
        P(r([(-14.2, 11.8), (4.8, 10.2), (5.8, 16.8), (-14.2, 16.8)]), 0, 8.1),
        P(b(-14.7, -12.6, 16.8, 22.0), 0, 7.8),
        lean(P(r([(-12.6, 16.8), (5.8, 16.8), (5.8, 20.4), (-12.6, 21.9)]), 0, 10.1, 1.7, 'skillion'), OUT),
        # Maison Claudel: walls, steep lower slopes, shallow upper roof
        P(b(5.8, 29.3, 13.6, 20.5), 0, 8.2),
        P(b(5.8, 28.3, 14.6, 19.5), 8.2, 10.7),
        lean(P(r([(5.8, 13.6), (29.3, 13.6), (28.3, 14.6), (5.8, 14.6)]), 8.2, 10.7, 2.5, 'skillion'), OUT + 180),
        lean(P(r([(5.8, 19.5), (28.3, 19.5), (29.3, 20.5), (5.8, 20.5)]), 8.2, 10.7, 2.5, 'skillion'), OUT),
        lean(P(r([(28.3, 14.6), (29.3, 13.6), (29.3, 20.5), (28.3, 19.5)]), 8.2, 10.7, 2.5, 'skillion'), ALONG),
        P(b(5.8, 16.0, 14.6, 19.5), 10.7, 12.2, 1.5, 'gabled'),
        P(b(13.0, 28.3, 14.6, 19.5), 10.7, 12.2, 1.5, 'hipped'),
        # older house further along the street, and its wing to the north
        P(r([(-32.0, 13.0), (-14.7, 13.0), (-14.7, 22.3), (-32.0, 24.9)]), 0, 11.2, 4.6, 'gabled'),
        P(r([(-38.6, 10.6), (-26.4, 10.6), (-26.4, 24.0), (-36.5, 25.6)]), 0, 11.2, 5.7, 'hipped'),
        P(r([(-38.6, 10.6), (-26.4, 10.6), (-26.4, 17.0), (-37.9, 17.0)]), 0, 11.2, 5.7, 'gabled'),
        P(r([(-33.6, -4.0), (-28.9, -4.4), (-26.9, 10.6), (-34.6, 10.6)]), 0, 7.9, 2.5, 'gabled'),
    ]
    p[-2][6] = 1     # its ridge runs back from the street
    return {
        'o': [r([(-26.4, -17.2), (-16.2, -16.2), (-13.8, -12.6), (-13.6, -11.5), (0.4, -11.5), (0.4, -9.4), (9.9, -5.2),
                 (5.1, 7.9), (5.2, 13.6), (29.3, 13.6), (29.3, 20.5), (5.8, 20.5), (-14.7, 22.3), (-26.4, 24.0),
                 (-36.5, 25.6), (-38.6, 10.6), (-34.6, 10.6), (-33.6, -4.0), (-28.9, -4.4), (-26.7, 8.6), (-16.4, 7.2),
                 (-16.4, -0.5), (-18.9, -0.5), (-18.9, -3.7), (-24.8, -3.6)])],
        'p': p,
        'v': 300,
        'g': [
            '......#####',
            '......#.#.#',
            '......#.#.#',
            '.##...#####',
            '####..#####',
            '####..#####',
            '#.#########',
            '###########',
            '#.##.#.#.#.',
            '####.#.#.#.',
        ],
    }
