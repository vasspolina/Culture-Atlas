"""Museu Lasar Segall, Rua Berta 111, Vila Mariana, São Paulo.

The house and studio Gregori Warchavchik designed in 1932 for his brother-in-law Lasar Segall, turned into the museum
from 1967 (public wings from the 1960s, renovated 2013-2015 with a cinema and an engraving studio). White rendered
cubic volumes with flat roofs, behind a one-storey white wall on Rua Berta, on the corner of Rua Afonso Celso.

Sources: the OpenStreetMap way 428901231 (name "Museu Lasar Segall", height 8.91 m), used as the outline; Wikimedia
Commons street photographs from Rua Berta (Museu-lasar-segall.JPG, Museu Lasar Segall 01.jpg) showing the low entrance
wall with its canopy and, behind its right half, a two-storey block with a roof terrace, railing and light canopy;
a Commons photograph of the inner courtyard under a translucent pergola roof with a black glazed hall; Esri aerial
imagery (white flat roofs over the southern half, a darker roof over the northern half). Published: the 8.91 m top
(OSM). Estimated: every other height (one storey about 4 m, two storeys about 7 m) and the division of the outline
into wings, which the aerial only roughly shows.

Frame: `along` runs east along Rua Berta, `out` runs south toward the street; the pin is the origin. The street front
faces south, so the camera looks north.
"""


def draw(h):
    s = h.site(90)

    def box(x0, x1, y0, y1):          # x east, y north, metres from the pin
        return s.box(x0, x1, -y0, -y1)

    outline = [(12.0, -14.1), (9.5, -14.1), (-13.1, -14.1), (-13.4, -5.5), (-13.8, 5.5), (-7.3, 5.8), (-7.4, 8.3),
               (-13.9, 8.1), (-14.1, 12.9), (-11.9, 13.0), (-12.2, 20.2), (1.9, 20.8), (2.3, 12.6), (7.5, 12.8),
               (7.5, 11.1), (13.2, 11.3), (14.0, -10.3), (11.9, -10.4)]
    o = s.ring([(x, -y) for x, y in outline])
    P = h.part
    p = [
        P(box(-13.2, 13.9, -14.1, -10.0), 0, 4.0),       # the white wall range on Rua Berta, entrance and garage
        P(box(-13.5, 1.0, -10.0, -1.0), 0, 4.0),         # one-storey rooms behind it, west
        P(box(1.0, 13.8, -10.6, -1.0), 0, 7.2),          # the two-storey block with the roof terrace
        P(box(2.0, 10.0, -9.0, -4.0), 8.4, 8.9),         # light canopy over the roof terrace
        P(box(-13.8, -7.3, -1.0, 13.0), 0, 7.0),         # west wing, two storeys
        P(box(-7.3, 13.4, -1.0, 11.2), 4.2, 4.6),        # translucent pergola roof over the courtyard
        P(box(2.0, 13.3, 5.5, 11.2), 0, 4.2),            # black glazed hall on the courtyard's north side
        P(box(-12.1, 2.0, 13.0, 20.6), 0, 8.9),          # northern block, the tallest (OSM 8.91 m)
        P(box(-7.3, 2.0, 11.2, 13.0), 0, 7.0),           # its link to the courtyard
        P(box(2.0, 7.5, 11.2, 12.7), 0, 4.0),            # small north-east room
    ]
    g = [
        '...........',
        '......####.',
        '.....#....#',
        '.....######',
        '.....#.#.##',
        '.....######',
        '###########',
        '#..........',
        '#...##.#.##',
        '#...##.#.##',
        '###########',
    ]
    return {'o': [o], 'p': p, 'v': 0, 'g': g}
