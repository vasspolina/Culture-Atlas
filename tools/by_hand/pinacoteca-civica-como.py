"""Palazzo Volpi, Pinacoteca Civica, Via Diaz 84, Como: a plain palace of three storeys on a corner, with a wing down Via Giovio, a shorter wing on
the other side of the court and hipped tile roofs with deep eaves.

Outline: the region's town map, checked against the aerials of 2015 and 2018 (OpenStreetMap draws the palace about 5 m too far south-east).
Measured by the town map, above the street: walls of the front and the Via Giovio wing 18.7 m, wing on the court 16.8 m, low block behind it 8.5 m.
Photographs of the front agree with 18.7 m to about a metre. The lines of the ridges, hips and valleys are read off the aerial of 2018.
Estimated: slope of the roofs (ridge 21.9 m) and the depth of the eaves (about 1.2 m).
Not drawn: the house on the garden behind, which is a separate building, the glazed arches on the court, chimneys and roof lights.

`along` runs south-east down Via Diaz with the front, `out` south-west down Via Giovio.
"""


def draw(h):
    s = h.site(145, 45.807374, 9.083302)
    r, box, part = s.ring, s.box, h.part

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, high - low, 'skillion')
        q[5] = (falls + 145) % 360               # 0 falls south-east (along), 90 south-west (out)
        return q
    E, R = 18.7, 21.9
    main = [(-26.3, -8.5), (17, -8.5), (17, 29.1), (2.2, 29.2), (2.2, 6.3), (-10.9, 6.3), (-10.9, 6.9), (-23.5, 6.9), (-23.5, 6.1), (-25.3, 6.1), (-25.4, 0),
            (-26.3, 0)]
    wing = [(-23.5, 6.9), (-10.9, 6.9), (-10.4, 17.9), (-22.2, 19.2)]
    low = [(-10.8, 17.9), (-10.8, 24.5), (-22, 24.5), (-22, 19.2)]
    p = [part(r(main), 0, E), part(r(wing), 0, 16.8), part(r(low), 0, 8.5)]
    # front range and Via Giovio wing: ridge from a to b, then down to c
    a, b, c = (-17.8, -1), (9.6, -1), (9.6, 21.8)
    A, B, C, D = (-27, -9.7), (18.2, -9.7), (18.2, 30.2), (1, 30.2)
    p += [lean([A, B, b, a], E, R, 270), lean([a, b, (1, 7.4), (-11, 7.4)], E, R, 90),
          lean([B, C, c, b], E, R, 0), lean([D, (1, 7.4), b, c], E, R, 180), lean([C, D, c], E, R, 90),
          lean([A, a, (-17.8, 6.9), (-27, 6.9)], E, R, 180), lean([a, (-11, 7.4), (-17.8, 7.4)], E + .7, R, 0)]
    # wing on the court, a step lower
    w, W = 16.8, 19.5
    p += [lean([(-24.4, 6.9), (-17.2, 6.9), (-17.2, 11.8), (-23.2, 20.1)], w, W, 180), lean([(-17.2, 6.9), (-10, 6.9), (-9.5, 18.8), (-17.2, 11.8)], w, W, 0),
          lean([(-9.5, 18.8), (-23.2, 20.1), (-17.2, 11.8)], w, W, 90)]
    outline = main[:6] + [(-10.4, 17.9)] + low[:3] + [(-22, 19.2), (-22.2, 19.2)] + main[7:]
    return {'o': [r(outline)], 'p': p, 'v': 262,
            'g': ['..#########',
                  '.##########',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '###########',
                  '#.#.#.#...#',
                  '#######...#',
                  '#######...#']}
