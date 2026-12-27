"""Medelhavsmuseet, the Museum of Mediterranean and Near Eastern Antiquities, in Gustav Horn's palace, Gustav Adolfs
torg, Stockholm (built 1642 to 1648 for Gustaf Horn; its fronts smoothed and rendered in 1934 by Hakon Ahlberg).

A four-storey block, plain rendered walls under low copper roofs, round one courtyard whose foot is glazed over: the
former banking hall, now the museum's main hall. The long side runs north from the square up Malmtorgsgatan; the
entrance, a stone portal, is in the short front on Fredsgatan.

Sources: OpenStreetMap relation 18632015 (outline and courtyard; no heights, four storeys); an aerial view (Esri World
Imagery) for the ridges, the wide west range and the glass over the court; Flickr photographs 29132022637 (the corner of
the square), 19204499863 (the portal, with people) and 42719029734 (from the square). Dates from the Swedish Wikipedia
article on Gustav Horns palats, read in a search summary.
Changed from OpenStreetMap: the west range is drawn 14 m deep, not 8, as its roof shows.

No height is published. Estimated from people and the portal in the photographs: eaves 16 m, ridge 19.5 m, portal 4.8 m;
the glass roof over the hall, 8 m, is a guess from its two storeys inside.

`along` runs east-northeast on the Fredsgatan front from its west end (bearing 62.2), 38.4 m to the corner of the
square; `out` is negative into the building, 47 m to the back.
"""


def draw(h):
    s = h.site(62.2, 59.3293073, 18.0670692)     # the west end of the Fredsgatan front
    part = h.part

    def slope(pts, base, top, roof, down):
        q = part(s.ring(pts), base, top, roof, 'skillion')
        q[5] = down % 360
        return q

    A, B, D = 38.5, 47.2, 62.2                  # length of the front, depth, bearing of `along`
    r0, r1, r2, r3 = 4.7, 31.3, -10.0, -41.0      # the ridges: west, east, south, north
    c0, c1, c2, c3 = 14.0, 29.3, -13.0, -37.5     # the inner eaves
    eave, top = 16.0, 19.5
    roof = top - eave
    p = [
        # Outer slopes: Fredsgatan, the square and Malmtorgsgatan, the back, the party wall.
        slope([(0, 0), (A, 0), (r1, r2), (r0, r2)], 0, top, roof, D + 90),
        slope([(A, 0), (A, -B), (r1, r3), (r1, r2)], 0, top, roof, D),
        slope([(A, -B), (0, -B), (r0, r3), (r1, r3)], 0, top, roof, D - 90),
        slope([(0, -B), (0, 0), (r0, r2), (r0, r3)], 0, top, roof, D + 180),
        # Inner slopes, toward the court.
        slope([(r0, r2), (r1, r2), (c1, c2), (c0, c2)], 0, top, roof, D - 90),
        slope([(r1, r2), (r1, r3), (c1, c3), (c1, c2)], 0, top, roof, D + 180),
        slope([(r1, r3), (r0, r3), (c0, c3), (c1, c3)], 0, top, roof, D + 90),
        slope([(r0, r3), (r0, r2), (c0, c2), (c0, c3)], 0, top, roof, D),
        # The terrace behind the front range, the glass roof of the hall, the lift housing on the back range.
        part(s.box(c0, c1, -16.2, c2), 0, 12.0),
        part(s.box(c0, c1, c3, -16.2), 0, 8.0, 1.2, 'hipped'),
        part(s.box(9.3, 14.3, -46.2, -40.6), 0, 20.5),
        # The portal.
        part(s.box(14.8, 19.3, 0, 0.7), 0, 4.8),
    ]
    outline = s.box(0, A, -B, 0)
    # Its mark: the Fredsgatan front, three rows of windows over the shop floor and the arched portal.
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    # From the square: the portal front and the long side together.
    return {'o': [outline], 'p': p, 'v': 312, 'g': mark}
