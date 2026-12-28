"""MUCA, Museum of Urban and Contemporary Art, in a yard off Hotterstrasse in Munich: a former substation of the city's utility,
a museum since 2016 (muenchen.de), and in front of it the air-raid bunker built in 1942 from an application of 1941, which
the museum has used as its art bunker since 2019 (muca.eu).

The hall is long and low: a shallow gabled metal roof, raised to a flat edge at the front, where the black wall carries the
museum's name. A lean strip of one storey runs along its north-east side. The bunker is a tall plastered block with a hipped tile
roof and a low entrance building against its south-west wall.

Measured: outlines (OpenStreetMap), heights and roof lines (Bavaria's open surface model, 20 cm; aerial of the same survey):
hall 7.7 m, strip 2.5, bunker eaves 14.2 and ridge 22.0, its entrance 3.6 to 5.9. Seen in photographs: the front and the
south-west side of both. Estimated: the shape of the entrance roof's ends; the back is known from the aerial only.
Left out: the ventilator, the stairs and doors on the side, the yard walls and gate.

`along` runs north-north-east with the front (bearing 19.8), `out` runs east-south-east to Hotterstrasse.
"""


def draw(h):
    B = 19.8
    s = h.site(B, 48.13669, 11.56993)
    b, r, part = s.box, s.ring, h.part

    def lean(pts, base, low, top, fall):
        q = part(r(pts), base, top, top - low, 'skillion')
        q[5] = round(fall % 360, 1)
        return q

    p = [part(b(-11.3, 6.3, -15.8, 8.0), 0, 7.7, 1.2, 'gabled'),                                        # the hall
         part(r([(-11.3, 8.0), (6.4, 8.0), (6.8, 14.2), (-2.1, 14.1), (-2.1, 12.1), (-11.3, 12.1)]), 0, 7.7),    # its raised front
         part(r([(6.3, -15.6), (12.0, -15.4), (12.9, 14.2), (6.8, 14.2)]), 0, 2.5),                    # the strip beside it
         part(r([(-3.4, 14.2), (16.1, 14.4), (15.9, 28.5), (-3.5, 28.2)]), 0, 22.0, 7.8, 'hipped'),    # the bunker
         part(b(-5.8, -3.4, 17.2, 26.2), 0, 3.6),                                                       # its entrance and roof
         lean([(-5.8, 17.2), (-3.4, 19.6), (-3.4, 23.8), (-5.8, 26.2)], 3.6, 3.6, 5.9, B + 180),
         lean([(-5.8, 26.2), (-3.4, 23.8), (-3.4, 26.2)], 3.6, 3.6, 5.9, B + 90),
         lean([(-5.8, 17.2), (-3.4, 17.2), (-3.4, 19.6)], 3.6, 3.6, 5.9, B - 90)]
    o = [r([(-11.3, -15.8), (12.0, -15.4), (12.9, 14.3), (16.1, 14.4), (15.9, 28.5), (-3.5, 28.2), (-3.5, 26.2), (-5.8, 26.2),
            (-5.8, 17.2), (-3.4, 17.2), (-3.4, 14.1), (-2.1, 14.1), (-2.1, 12.1), (-11.3, 12.1)])]
    # Its mark: the low hall with its door and windows, and the tall bunker with its hipped roof beside it.
    mark = ['......###..',
            '.....#####.',
            '....#######',
            '....#######',
            '....#.###.#',
            '....#######',
            '#####.###.#',
            '#.#.#######',
            '#####.###.#',
            '#.#########',
            '#.#########']
    # From Hotterstrasse, a little from the left, where the hall shows beside the bunker.
    return {'o': o, 'p': p, 'v': 316, 'g': mark}
