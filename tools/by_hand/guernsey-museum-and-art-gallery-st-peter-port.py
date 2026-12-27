"""Guernsey Museum at Candie, St Peter Port: low white pavilions with cut corners under slate roofs, each lit by a lantern
of one slope, gathered round the Victorian bandstand of Candie Gardens. Opened in 1978, built for the purpose (museums.gov.gg).

Sources: OpenStreetMap's outline; Esri's aerial views of 2023 and 2025, for the roofs and lanterns; Visit Guernsey's
photograph of the entrance and bandstand; Flickr 48727016562 (the west end), 55071562326 (the entrance side) and
1206273613 (from the lawn to the east).
Measured: the plan only (OpenStreetMap, with the lanterns placed from the aerial views). No height is published.
Estimated from the photographs, taking the doors as 2.1 m: bandstand eaves 4.0 m, roof 5.7 m, crown 7.0 m; entrance vault
4.8 m; white walls 2.8 m at the corners and about 4.2 m in the middle; lanterns 5.4 to 6 m.
Trees hide the north side in every view: its roof is a guess from the outline.
`along` runs down the long side to the east-south-east (bearing 112); `out` runs to the south-south-west, where the
entrance is.
"""
import math

DOWN = 202


def draw(h):
    s = h.site(112)
    part = h.part
    p = []

    def lean(ring, base, eave, top, down=DOWN):          # one slope: high at the back, falling toward `down`
        q = part(ring, base, top, top - eave, 'skillion')
        q[5] = down
        p.append(q)

    west = [(-26.2, 2.6), (-18.5, 2.6), (-5.6, 3.0), (-5.6, 8.8), (-8.1, 11.6), (-26.1, 12.0), (-29.0, 8.5), (-28.6, 5.4)]
    south = [(-2.6, 7.6), (4.6, 0.8), (9.0, 1.6), (11.2, 4.2), (11.0, 9.5), (4.8, 15.0), (0.4, 15.0), (-2.6, 11.7)]
    north = [(12.8, -16.0), (13.0, -19.5), (14.9, -22.0), (18.3, -21.9), (20.4, -19.6), (20.0, -15.6), (20.0, -12.5), (12.8, -12.5)]
    east = [(18.2, -14.5), (24.8, -14.9), (27.0, -12.4), (27.0, -8.4), (24.6, -6.2), (24.5, -3.2), (18.2, -3.2)]
    main = [(-13.0, -12.3), (2.8, -12.2), (4.8, -14.4), (18.2, -14.5), (19.5, -3.2), (19.0, 1.0), (17.0, 3.0), (4.6, 3.0), (-16.5, 3.0), (-16.0, -7.1), (-13.3, -9.6)]
    p.append(part(s.ring(main), 0, 3.0))                                                    # the galleries between
    p.append(part(s.ring([(-15.9, -7.0), (-13.0, -9.6), (3.0, -9.6), (3.0, 3.0), (-16.3, 3.0)]), 3.0, 4.6, 1.6, 'hipped'))
    p.append(part(s.ring(west), 0, 4.2, 1.4, 'hipped'))
    lean(s.ring([(-25.9, 5.6), (-5.6, 6.6), (-5.7, 10.6), (-26.0, 9.8)]), 2.8, 4.0, 6.0)
    q = part(s.ring(south), 0, 4.2, 1.4, 'hipped')
    p.append(q)
    d = (math.degrees(math.atan2(7.4, 6.6)) + 112) % 360                                    # the south gallery stands askew
    lean(s.ring([(-1.6, 11.7), (8.0, 4.0), (10.6, 7.2), (1.0, 14.9)]), 2.8, 3.8, 6.0, d)
    p.append(part(s.ring(north), 0, 4.0, 1.2, 'hipped'))
    p.append(part(s.ring(east), 0, 4.0, 1.2, 'hipped'))
    lean(s.box(-12.8, 0.0, 0.8, 4.0), 3.0, 3.8, 5.6)                                        # the strip along the main roof
    lean(s.ring([(0.3, -3.0), (3.2, -3.9), (3.0, 0.8), (0.0, 0.8)]), 3.0, 3.8, 5.0)
    for a, o in ((15.6, -14.0), (22.2, -6.2), (14.8, 0.4), (7.2, -7.2)):                    # the four square lanterns
        lean(s.ring([(a - 2.0, o - 2.6), (a + 2.6, o - 2.2), (a + 2.0, o + 2.7), (a - 2.6, o + 2.3)]), 3.0, 4.0, 5.8)
    # the glazed entrance under its half-round vault
    q = part(s.box(12.4, 16.2, 2.6, 13.0), 0, 4.8, 1.9, 'round')
    q[5] = 112
    p.append(q)
    p.append(part(s.box(11.6, 17.0, 2.6, 10.6), 0, 2.6))
    # the bandstand: glazed in under its eight-sided roof, posts outside, an iron crown on top
    c, o = 23.9, 3.3
    ang = [math.radians(22.5 + 45 * i) for i in range(8)]
    ring = lambda r: s.ring([(c + r * math.cos(t), o + r * math.sin(t)) for t in ang])
    p.append(part(ring(5.0), 0, 0.3))
    p.append(part(ring(3.5), 0.3, 3.9))
    for t in ang:
        p.append(part(s.circle(c + 4.5 * math.cos(t), o + 4.5 * math.sin(t), 0.12, 6), 0.3, 3.9))
    p.append(part(ring(5.2), 3.8, 4.1))
    p.append(part(ring(5.2), 4.1, 5.8, 1.7, 'pyramidal'))
    p.append(part(ring(0.75), 5.4, 5.9))
    p.append(part(ring(0.7), 5.9, 6.6, 0.7, 'dome'))
    p.append(part(s.circle(c, o, 0.07, 6), 6.5, 7.1))
    w = [(-29.0, 8.5), (-28.6, 5.4), (-26.2, 2.6), (-18.5, 2.6), (-16.5, 0.9), (-16.0, -7.1), (-13.3, -9.6), (-13.0, -12.3), (2.8, -12.2),
                    (4.8, -14.4), (11.0, -14.6), (12.8, -16.0), (13.0, -19.5), (14.9, -22.0), (18.3, -21.9), (20.4, -19.6), (20.0, -15.6), (20.9, -14.5),
                    (24.8, -14.9), (27.0, -12.4), (27.0, -8.4), (24.6, -6.2), (24.5, -2.9), (26.3, -3.0), (28.6, -0.2), (28.2, 5.0), (25.1, 8.1), (22.1, 8.0),
                    (19.3, 4.9), (19.2, 1.1), (16.9, 3.2), (16.9, 10.2), (16.2, 13.0), (12.4, 13.0), (12.4, 11.0), (10.9, 9.5), (4.8, 15.0), (0.4, 15.0),
                    (-2.6, 11.7), (-2.7, 8.5), (-5.8, 8.8), (-8.1, 11.6), (-26.1, 12.0)]
    mark = ['........#..',
            '.......###.',
            '.###..#####',
            '#...##.....',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#######']
    return {'o': [s.ring(w)], 'p': p, 'v': 22, 'g': mark}
