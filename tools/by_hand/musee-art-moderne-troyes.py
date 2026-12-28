"""Musee d'Art moderne, 14 place Saint-Pierre, Troyes: the former bishops' palace beside the cathedral, built in the 16th and 17th
centuries. A long two-storey range with one steep slate roof lies between the cathedral court and the garden; a taller east
range with a mansard roof and a pediment closes the court, and ends in a corner pavilion under a hipped roof.

Sources: photographs from the garden and from the court (singulars.fr, bienvenue-en-champagne.com, france-voyage.com,
tripadvisor.fr, journees-du-patrimoine.com, lequotidiendelart.com); dates from francetoday.com and the listing
pop.culture.gouv.fr PA00078262; OpenStreetMap, whose outline is named Palais episcopal; IGN aerial photograph and LiDAR HD.
Measured, above the court (the garden lies 1 m lower): long range 9.2 m at the eaves and 15.8 m at the ridge, east range 12.0 m at
the break of its roof and 16.2 m at the ridge, corner pavilion 11.8 and 17.2 m, garden wing 8 and 12.2 m, west wing 13.6 and
10.3 m, link 10.2 m. Estimated: the east range's cornice (9.2 m) and the pediment's width, from the photographs. The
west wing and the link are drawn from the aerial and the laser heights only. Dormers and chimneys are left out, and so are
the houses and gates on the west side of the court, outside the mapped palace.

Frame: h.site(55.5) at 48.300014, 4.082308, in the court side of the palace: `along` runs north-east with the long range,
`out` runs south-east from the court to the garden, in metres.
"""


def draw(h):
    s = h.site(55.5, 48.300014, 4.082308)
    P = h.part
    b, r = s.box, s.ring
    ALONG = 55.5

    def lean(q, bearing):      # a one-way slope, falling towards the bearing
        q[5] = round(bearing % 360)
        return q

    def west(o, i=0.0):        # the court face of the east range, i metres in from it
        return (13.0 - 0.096 * (o + 0.4) + i, o)

    def east(o, i=0.0):
        return (28.2 - 0.112 * o - i, o)

    p = [
        # long range between court and garden
        P(r([(-47.0, -2.1), (29.0, -0.5), (29.0, 11.2), (-47.0, 11.0)]), 0, 15.8, 6.6, 'hipped'),
        P(b(-30.6, -24.6, 4.0, 21.3), 0, 12.2, 4.2, 'hipped'),
        # link and west wing
        P(b(-66.0, -42.0, 3.8, 11.0), 0, 10.2, 4.5, 'gabled'),
        P(b(-71.0, -62.6, -11.6, -0.6), 0, 13.6, 4.9, 'gabled'),
        P(b(-71.6, -62.8, -3.0, 11.5), 0, 10.3, 4.4, 'hipped'),
        # east range: walls, steep lower slopes, upper roof
        P(r([west(-26.3), east(-24.8), east(-0.5), west(-0.5)]), 0, 9.2),
        P(r([west(-26.3, 1.1), east(-24.8, 1.1), east(-0.5, 1.1), west(-0.5, 1.1)]), 9.2, 12.0),
        lean(P(r([west(-26.3), west(-26.3, 1.1), west(-0.5, 1.1), west(-0.5)]), 9.2, 12.0, 2.8, 'skillion'), ALONG + 180),
        lean(P(r([east(-24.8, 1.1), east(-24.8), east(-0.5), east(-0.5, 1.1)]), 9.2, 12.0, 2.8, 'skillion'), ALONG),
        P(r([west(-26.3, 1.1), east(-24.8, 1.1), east(4.5, 1.1), west(4.5, 1.1)]), 12.0, 16.2, 4.2, 'gabled'),
        # its pediment towards the court
        P(r([west(-17.3), west(-17.3, 3.0), west(-9.7, 3.0), west(-9.7)]), 9.2, 12.2),
        P(r([west(-17.3), west(-17.3, 6.5), west(-9.7, 6.5), west(-9.7)]), 12.2, 14.4, 2.2, 'gabled'),
        # corner pavilion
        P(r([(16.4, -35.8), (32.3, -34.2), (31.6, -24.9), (15.6, -26.3)]), 0, 17.2, 5.4, 'hipped'),
    ]
    p[-2][6] = 1     # its ridge runs back from the court
    return {
        'o': [r([(-71.0, -11.6), (-62.6, -11.6), (-62.8, 3.8), (-47.0, 3.8), (-47.0, -2.1), (12.9, -0.5), (15.5, -26.3),
                 (16.4, -35.8), (32.3, -34.2), (31.4, -24.8), (29.0, -0.5), (29.0, 11.2), (-24.6, 11.1), (-24.6, 21.3),
                 (-30.6, 21.3), (-30.6, 11.0), (-62.8, 11.5), (-71.6, 11.5)])],
        'p': p,
        'v': 312,
        'g': [
            '.........#.',
            '..#######.#',
            '.##########',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.##.##',
            '#.#.#.##.##',
        ],
    }
