"""Toyota Municipal Museum of Art, by Yoshio Taniguchi (opened 1995): a white glass box standing behind a long thin
portico on a terrace, with low slate wings at either end.

Architect and year from the Aichi tourist office's and Bijutsu Techo's pages. Plan and heights are measured: the city's
3D model (Project PLATEAU, 2023) has the roofs in detail, and they agree with the aerial pictures. Photographs from the
pond, from the garden path and from the south-west (the museum's site, Bijutsu Techo, Aichi tourist office) gave the
portico, the open court and which walls reach the ground.
The site falls about 5 m from the pond to the street on the east. The drawing stands on the level of the garden and the
entrance court (57.8 m above the sea, Japan's mapping agency), so the upper terrace is 5.1 m high and the box 16.7 m;
the lower floor on the street side and the pond itself are left out.
Estimated: the piers' spacing (ten equal bays) and depth, the south edge of the terrace.
`along` runs east (91 degrees), `out` runs south.
"""


def draw(h):
    s = h.site(91, 35.0802, 137.152)
    b = lambda a0, a1, o0, o1, z0, z1, r=0, k='': h.part(s.box(a0, a1, o0, o1), z0, z1, r, k)
    slope = lambda q, d: q[:5] + [d, 0]
    p = [
        # The upper terrace, on the level of the pond, round the box.
        b(-40.3, 2.1, -53.6, 17, 0, 5.1),
        # The white box, the block that stands out of it over the terrace, and the lower strips against it.
        b(-19.7, 2.1, -20.6, 42.8, 0, 16.7),
        b(-30.1, -21.1, -.6, 8.9, 7.6, 16.7), b(-29, -20, .5, 7.8, 5.1, 7.6),
        b(-21.1, -19.7, .5, 7.8, 5.1, 16.7),
        b(-19.7, 2.1, -22.5, -20.6, 5.1, 7.3),
        b(-22.8, -19.7, 28.2, 41.3, 0, 4.3),
        b(2.1, 4.7, -13.8, 10.6, 0, 12), b(2.1, 5.3, 27.7, 37.3, 0, 10.5), b(2.1, 10.3, 37.3, 42.8, 0, 16.9),
        # Its folded glass roof, and the long lantern on the west.
        slope(b(-14.5, -12, -9.8, 35.3, 16.7, 19.9, 2.8, 'skillion'), 91),
        b(-12, -7.1, -9.8, 7.7, 16.7, 19.9, 2.8, 'gabled'), b(-7.1, -2.1, -9.8, 7.7, 16.7, 19.9, 2.8, 'gabled'),
        slope(b(-2.1, .4, -9.8, 7.7, 16.7, 19.9, 2.8, 'skillion'), 271),
        # The south wing with its five roof lights.
        b(-41.3, 1.3, 41.3, 63.5, 0, 9.5),
    ]
    p += [b(-35 + 6.9 * i, -30.9 + 6.9 * i, 47.1, 51.1, 9.5, 11.7) for i in range(5)]
    # The north wing (the Setsuro Takahashi gallery) with its long roof light.
    p += [b(-40.3, 2.1, -76.1, -53.6, 0, 9.7), b(-20.4, 2.1, -53.6, -40.2, 5.1, 9.7), b(-27.3, -3.9, -64.4, -58.7, 9.7, 12),
          b(-32.3, -20, -80, -76.1, 0, 7.7)]
    # The portico: a thin roof on piers set across it, and its return round the little court.
    p += [b(-40.3, -34.7, -53.6, 41.3, 9, 9.6), b(-34.7, -20.4, -41.6, -40.4, 9, 9.6), b(-34.7, -20.4, -53.6, -51.2, 9, 9.6)]
    for i in range(1, 10):
        o = -53.6 + 9.49 * i
        p.append(b(-39.7, -35.7, o - .3, o + .3, 5.1 if o < 17 else 0, 9))
    o = s.ring([(-40.3, -76.1), (-32.3, -76.1), (-32.3, -80), (-20, -80), (-20, -76.1), (2.1, -76.1), (2.1, -13.8), (4.7, -13.8), (4.7, 10.6), (2.1, 10.6), (2.1, 27.7),
                (5.3, 27.7), (5.3, 37.3), (10.3, 37.3), (10.3, 42.8), (1.3, 42.8), (1.3, 63.5), (-41.3, 63.5), (-41.3, 41.3), (-40.3, 41.3)])
    mark = ['...######..',
            '...######..',
            '.#########.',
            '.#########.',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [o], 'p': p, 'v': 91, 'g': mark}
