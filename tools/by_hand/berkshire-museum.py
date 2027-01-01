"""Berkshire Museum, 39 South Street, Pittsfield, Massachusetts.

Founded by Zenas Crane in 1903, the building by the local architect Henry Seaver (Wikipedia): a broad two-storey block of buff brick and
stone on the east side of South Street, with a pedimented entrance in the middle of the front, slightly projecting ends, and
a hipped metal roof that rises to a flat deck with a raised skylight at its centre. Lower wings run back behind it and a
one-storey service wing stands against the north wall.

Sources: the 2015 laser survey of Massachusetts (USGS 3DEP): every height and wall line, above the ground at the walls
(314.6 m above sea). OpenStreetMap way 215698905 (39 South Street) is the outline and agrees with the survey. Esri aerial.
Photographs of the South Street front, the north end and one from the air (the museum's own site, Housatonic Heritage,
WhichMuseum, Allegrone, Downtown Pittsfield), tied by the museum's banners beside the door.
Measured: eaves 9; roof deck 13; skylight curb 14.2, its peak 16.2; rear strip 4.7 and 7.7; rear wings 7.2, 5.9 and 6;
service wing 5.4.
Estimated: the entrance pediment's apex (11.3), from the photographs against the eaves.
Left out: the porch's two columns and balcony (set into the door surround), roof machinery, the garden's dinosaur.

`along` runs north-north-east with South Street (bearing 11.5) from the pin; `out` runs into the block, away from the
street. The street front is the wall at out = -23.4.
"""


def draw(h):
    s = h.site(11.5)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    W, E, F, R = -10.1, 33.3, -23.4, 16
    w, e, f, r = -1.5, 24.8, -15, 7.5
    box(W, E, F, R, 9)
    # the ends and the entrance stand forward of the front wall
    box(W, 1.4, F - 1.3, F, 9)
    box(22.2, E, F - 1.3, F, 9)
    box(7.7, 15.8, F - 1.2, F, 9)
    q = h.part(s.box(7.7, 15.8, F - 1.2, F + 6), 9, 11.3, 2.3, 'gabled')
    q[5] = 11.5
    p.append(q)
    # hipped roof up to the deck, the skylight on it
    p.append(s.slope([(W, F), (E, F)], [(w, f), (e, f)], 9, 13))
    p.append(s.slope([(W, R), (E, R)], [(w, r), (e, r)], 9, 13))
    p.append(s.slope([(W, F), (W, R)], [(w, f), (w, r)], 9, 13))
    p.append(s.slope([(E, F), (E, R)], [(e, f), (e, r)], 9, 13))
    box(w, e, f, r, 13, 9)
    box(0, 20, -9, 5, 14.2, 13)
    q = h.part(s.box(3, 17, -6, 2), 14.2, 16.2, 2, 'hipped')
    q[5] = 101.5
    p.append(q)
    # behind: a low strip, then the rear wings
    box(W, 10, R, 21, 4.7)
    box(10, 24, R, 19, 7.7)
    box(-12, 8.5, 21.5, 34, 7.2)
    box(-9, 8, 34, 38.5, 5.9)
    box(-6, 8, 38.5, 52, 6)
    # service wing on the north side
    box(-17, W, -5, R, 5.4)
    o = [(W, F - 1.3), (1.4, F - 1.3), (1.4, F), (7.7, F), (7.7, F - 1.2), (15.8, F - 1.2), (15.8, F), (22.2, F),
         (22.2, F - 1.3), (E, F - 1.3), (E, R), (24, R), (24, 19), (10, 19), (10, 21), (8.5, 21), (8.5, 34), (8, 34), (8, 52),
         (-6, 52), (-6, 38.5), (-9, 38.5), (-9, 34), (-12, 34), (-12, 21.5), (W, 21.5), (W, R), (-17, R), (-17, -5), (W, -5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 101.5, 'g': [
        '...#####...',
        '.#########.',
        '###########',
        '#....#....#',
        '#...###...#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '####...####']}
