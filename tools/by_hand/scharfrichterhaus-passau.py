"""Scharfrichterhaus, cabaret, jazz stage, cinema and cafe in Passau's old town: once the official residence of the city's
executioner, a stage since 1977 (Wikipedia). It stands at the fork of two lanes, three storeys of plain plaster under a hipped sheet-metal
roof, with a wide bay stepping forward at the front.

Measured: walls and roof planes (Bavaria's open building model and 20 cm surface model, checked on the aerial of the same
survey; OpenStreetMap's outline lies up to 1.8 m further north-west). Heights are above the paving in front: eaves 10.2 m, ridge 15.3.
Seen in photographs: the front with both flanks (the house's own site). Known only from the aerial: the lane sides further back.
Estimated: that the bay's eaves stand level with the rest. The ground rises about 1 m to the south-east.
The house behind, which shares the south wall, is another address and is left out, as are the front's sculpture, sign and terrace.

`along` runs east, `out` runs south, away from the front.
"""


def draw(h):
    s = h.site(90, 48.574698533, 13.469312698)
    r, part = s.ring, h.part

    def lean(pts, low, top, fall):
        q = part(r(pts), low, top, top - low, 'skillion')
        q[5] = fall
        return q

    walls = [(-6.7, -1.5), (-4.3, -7.7), (-2.0, -14.6), (.7, -14.0), (1.0, -16.6), (7.8, -14.7), (7.9, -11.8), (10.7, -11.2),
             (10.5, -3.5), (9.5, 0), (4.8, .2), (1.7, .3)]
    top = (2.7, -6.0)
    p = [part(r(walls), 0, 10.2),
         lean([(-2.0, -14.6), top, (1.7, .3), (-6.7, -1.5), (-4.3, -7.7)], 10.2, 15.3, 278),                   # west slope
         lean([top, (10.7, -11.2), (10.5, -3.5), (9.5, 0), (4.8, .2), (1.7, .3)], 10.2, 15.3, 98),           # east slope
         lean([(-2.0, -14.6), (.7, -14.0), (7.9, -11.8), (10.7, -11.2), top], 10.2, 15.3, 15),               # front slope
         lean([(1.0, -16.6), (7.8, -14.7), (4.1, -13.1)], 10.2, 11.7, 15),                                    # the bay's roof
         lean([(1.0, -16.6), (4.1, -13.1), (3.5, -11.0), (.7, -14.0)], 10.2, 11.7, 286),
         lean([(7.8, -14.7), (7.9, -11.8), (3.5, -11.0), (4.1, -13.1)], 10.2, 11.7, 106)]
    # Its mark: the stepped front with the bay's two arched openings under the hipped roof.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '###########',
            '#.#.###.#.#',
            '###########',
            '###..#..###',
            '###..#..###',
            '###..#..###']
    # From the little square in front, on the north.
    return {'o': [r(walls)], 'p': p, 'v': 195, 'g': mark}
