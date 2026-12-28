"""Palazzo d'Arco, Piazza Carlo d'Arco 4, Mantua: the counts' palace by Antonio Colonna, begun about 1784, its long front with a pediment on four columns
and an attic above the middle; behind it two wings and an arcaded half-circle close the court, and beyond that, in the garden, stand two small palaces, one
of them with the Sala dello Zodiaco.

Measured, from Lombardy's open town map (building volumes, heights above ground): every wall; the palace 13.5 m at the eaves, the attic 16.9, the lower house at
the left end 11.3, the rear parts 6.7 to 10.7, the garden palaces 14.9 and 10.4. A street photograph shows the same steps. The hips and ridges are laid out
from the 2015 and 2021 aerials, which also place the half-circle.
Estimated: how far the roofs rise (about 18 degrees), the pediment's height (from photographs), the half-circle 5.2 m high (from a person beside it).
Taken as the museum's: the lower house at the left, which shares the palace's roofs and the map's outline, and both garden palaces; no source found says which
of the two holds the zodiac room.
Left out: the long building across the drive (the university's), garden walls, the urns.

`along` runs north-east with the front (bearing 35.8), `out` south-east to the square.
"""


def draw(h):
    s = h.site(35.8, 45.16082, 10.78892)
    r, b, part = s.ring, s.box, h.part
    E, R = 13.5, 15.9
    NE, SW, SE, NW = 35.8, 215.8, 125.8, 305.8

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    # palace: front and two wings
    p = [part(r([(33, -22), (23.5, -21.1), (23.5, -12.7), (18.8, -12.2), (18.7, 4.6), (-8.7, 4.5), (-8.9, -15.5), (-22.8, -15), (-22.6, 16), (33.2, 16)]), 0, E)]
    A, B = (-16, 10.2), (26, 10.2)
    p += [lean([(-22.8, 16.5), (33.6, 16.5), B, A], E, R, SE),
          lean([(-22.8, 16.5), A, (-16, -15.4), (-23.2, -15.2)], E, R, SW),
          lean([A, (-16, -15.4), (-8.5, -15.6), (-8.3, 4.2)], E, R, NE),
          lean([A, B, (18.3, 4.2), (-8.3, 4.2)], E, R, NW),
          lean([B, (26, -12.5), (18.4, -12.4), (18.3, 4.2)], E, R, SW),
          lean([(33.6, 16.5), B, (26, -12.5), (33.4, -12.5)], E, R, NE),
          lean([(28.3, -22), (33.4, -22.4), (33.4, -12.5), (28.3, -12.5)], E, 15.1, NE),
          lean([(28.3, -22), (23.1, -21.4), (23.1, -12.5), (28.3, -12.5)], E, 15.1, SW)]
    # attic with its hipped roof; entablature, pediment and four columns in front
    p += [part(r([(11.8, 3.4), (11.8, 15.6), (-1, 15.6), (-1.1, 3.5)]), 0, 16.9), part(r([(12.2, 3), (12.2, 16), (-1.4, 16), (-1.5, 3.1)]), 16.9, 18.7, 1.8, 'pyramidal'),
          part(b(-.9, 11.8, 15.9, 17), 12, E), lean([(-1.2, 15.6), (5.45, 15.6), (5.45, 17.3), (-1.2, 17.3)], E, 16.4, SW), lean([(12.1, 15.6), (5.45, 15.6), (5.45, 17.3), (12.1, 17.3)], E, 16.4, NE)]
    p += [part(s.circle(a, 16.4, .55, 12), 0, 12) for a in (-.2, 3, 7.9, 11.1)]
    # lower house at the left end
    C, D, F = (-34.8, 12.2), (-22.8, 11.5), (-35.5, -1.2)
    p += [part(r([(-30.4, -1.5), (-40.8, -.4), (-39.2, 18), (-22.8, 15.9), (-22.8, 7.2), (-29.8, 7.9)]), 0, 11.3),
          lean([(-39.5, 18.4), (-22.8, 16.2), D, C], 11.3, 13, SE), lean([(-39.5, 18.4), C, F, (-41.2, -.6)], 11.3, 13, SW),
          lean([F, (-30, -1.8), (-29.5, 7.6), C], 11.3, 13, NE), lean([C, D, (-22.8, 6.9), (-29.5, 7.6)], 11.3, 13, NW),
          part(r([(-22.8, -2.4), (-30.2, -1.5), (-29.5, 7.7), (-22.8, 7)]), 0, 7.7)]
    # behind the wings
    p += [part(r([(-8.9, -22.8), (-17.6, -22.6), (-17.8, -19.5), (-22.9, -18.8), (-22.8, -15), (-9, -15.6)]), 0, 10.7),
          part(r([(-18, -22.4), (-25.5, -22), (-25.2, -18.6), (-18, -19.5)]), 0, 8.9),
          part(r([(-10.4, -30.1), (-26.3, -28.8), (-25.5, -22.3), (-10.3, -23.3)]), 0, 6.7), part(r([(-10.1, -30.5), (-26.7, -29.2), (-25.8, -22.1), (-10, -23)]), 6.7, 8, 1.3, 'hipped'),
          part(r([(23.5, -21.2), (18.1, -20.3), (18.8, -12.2), (23.5, -12.7)]), 0, 10.7)]
    # arcaded half-circle: piers, then the wall over the arches
    c, o, r0, r1 = 5.2, -4.7, 6.3, 7.4
    p += [part(s.arc(c, o, r0, r1, d0, d1, 5), 0, 4) for d0, d1 in ((180, 214), (234, 260), (280, 306), (326, 360))]
    p += [part(s.arc(c, o, r0, r1, 180, 360, 24), 4, 5.2)]
    for a0, a1 in ((-8.8, -6.3), (-3.5, -1.1), (11.5, 13.6), (16.3, 18.8)):
        p.append(part(b(a0, a1, -5.3, -4.1), 0, 4))
    p += [part(b(-8.8, -1.1, -5.3, -4.1), 4, 5.2), part(b(11.5, 18.8, -5.3, -4.1), 4, 5.2)]
    # the two small palaces in the garden
    p += [part(r([(34.9, -57.2), (17.8, -55), (19.6, -42.5), (35.3, -44.7)]), 0, 14.9), part(r([(35.4, -57.8), (17.2, -55.4), (19.2, -42), (35.8, -44.2)]), 14.9, 16.9, 2, 'hipped'),
          part(r([(12.3, -82.9), (14, -75.5), (-2.1, -72.5), (-3.6, -79.3)]), 0, 10.4), part(r([(12.6, -83.3), (14.4, -75.2), (-2.4, -72.1), (-4, -79.6)]), 10.4, 11.7, 1.3, 'gabled')]
    main = [(33, -22), (18.1, -20.3), (18.7, 4.6), (-8.7, 4.5), (-8.9, -22.8), (-10.4, -30.1), (-26.3, -28.8), (-25.2, -18.6), (-22.8, -15), (-22.8, -2.4), (-40.8, -.4), (-39.2, 18), (-22.6, 16), (33.2, 16)]
    return {'o': [r(main), r([(34.9, -57.2), (17.8, -55), (19.6, -42.5), (35.3, -44.7)]), r([(12.3, -82.9), (14, -75.5), (-2.1, -72.5), (-3.6, -79.3)])], 'p': p, 'v': 318,
            'g': ['....###....',
                  '...#.#.#...',
                  '....###....',
                  '..#######..',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '###########']}
