"""Kunstmuseum Pablo Picasso Münster, Picassoplatz 1, Münster: the two joined houses of the museum, the Druffelscher Hof (1784 to 1788,
Clemens August von Vagedes) with its shallow pedimented centre, and the taller brick Hensenbau beside it.

Measured: plans from North Rhine-Westphalia's open building model (LoD2), eaves, ridges and roof slopes from the state's 0.5 m surface
model (Druffelscher Hof eaves 11.5 m, pediment 13.4 m, ridge 18.2 m; Hensenbau cornice 16.5 m, roof break 18.6 m, ridge 20.8 m).
Seen: the whole street front, from the front and from both ends, and the roofs from above. Dates and architect: the city's tourism
pages and OpenStreetMap. Estimated: height of the front steps, width of the pediment (within 0.5 m), size of the three roof windows.
The Münster Arkaden, which touch both houses at each end and behind, and the glass roof behind the older house are not the museum.
The Hensenbau's stone doorway, balcony and other ornament are left out. Level 0 is the paving in front, 59.3 m above sea.

`along` runs east (away from the street), `out` runs south along the street; the front faces west.
"""


def draw(h):
    s = h.site(90, 51.9602, 7.62635)
    r, part = s.ring, h.part

    def roof(ring, base, top, rise, shape, d=None):
        q = part(ring, base, top, rise, shape)
        q[5] = d
        return q

    # Druffelscher Hof: its hipped roof runs on into the taller house, so only the north end is seen sloping
    old = [(-5.0, -14.0), (8.7, -12.8), (9.1, 10.3), (-4.6, 10.5)]
    p = [part(r(old), 0, 11.5)]
    p.append(roof(r([(-5.1, -14.1), (8.9, -13.0), (9.0, 16.9), (-3.9, 17.2)]), 11.5, 18.0, 6.5, 'hipped', 90))
    # the upper part of the roof stands a little proud of the lower
    p.append(roof(r([(-3.3, -11.9), (7.0, -11.2), (7.3, 15.1), (-2.8, 15.3)]), 13.3, 18.2, 4.7, 'hipped', 90))
    p += [part(r([(-5.4, -5.9), (-4.6, -5.9), (-4.4, 3.4), (-5.2, 3.4)]), 0, 11.0),
          roof(r([(-5.7, -6.3), (-.6, -6.3), (-.4, 3.8), (-5.5, 3.8)]), 11.0, 13.4, 2.4, 'gabled', 0)]
    for k in range(3):
        p.append(part(r([(-7.3, -2.6 - .8 * k), (-5.3, -2.6 - .8 * k), (-5.3, .2 + .8 * k), (-7.3, .2 + .8 * k)]), 0, 1.5 - .5 * k))

    # Hensenbau: steep lower roof, flatter hipped top
    a, b, c, d = (-4.5, 10.5), (7.0, 10.3), (7.2, 30.3), (-3.2, 29.9)
    e, f, g, i = (-2.4, 12.3), (6.4, 12.2), (6.5, 28.4), (-1.6, 28.3)
    p.append(part(r([a, b, c, d]), 0, 16.5))
    for q, down in (((a, b, f, e), 0), ((b, c, g, f), 90), ((c, d, i, g), 180), ((d, a, e, i), 266)):
        p.append(roof(r(q), 16.5, 18.6, 2.1, 'skillion', down))
    p += [part(r([e, f, g, i]), 16.5, 18.6), roof(r([e, f, g, i]), 18.6, 20.8, 2.2, 'hipped', 90)]
    for o in (14.5, 19.8, 25.1):
        x = -4.0 + (o - 10.5) * .066
        p.append(part(r([(x, o - .9), (x + 2.2, o - .9), (x + 2.3, o + .9), (x + .1, o + .9)]), 16.5, 18.8))
    # flat strip at the back
    p += [part(r([(7.0, 10.3), (9.2, 11.6), (11.0, 11.8), (10.4, 18.5), (7.1, 18.5)]), 0, 18.4),
          part(r([(7.1, 18.5), (10.4, 18.5), (9.3, 30.7), (7.2, 30.3)]), 0, 15.0)]
    mark = ['...........',
            '.......####',
            '......#####',
            '...#..#.#.#',
            '..###.#####',
            '#######.#.#',
            '#.#.#.#.#.#',
            '#######.#.#',
            '#.#.#.#####',
            '###.###.#.#',
            '###########']
    o = [r([(-5.0, -14.0), (8.7, -12.8), (9.1, 10.3), (9.2, 11.6), (11.0, 11.8), (9.3, 30.7), (-3.2, 29.9), (-4.5, 10.5)])]
    # From Picassoplatz, a little from the north-west.
    return {'o': o, 'p': p, 'v': 105, 'g': mark}
