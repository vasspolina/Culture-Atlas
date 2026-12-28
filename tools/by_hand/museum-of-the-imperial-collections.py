"""Museum of the Imperial Collections, Sannomaru Shozokan, in the East Gardens of the Imperial Palace, Tokyo: two white tiled store
and gallery blocks under green copper eaves (opened in 2023) and the third gallery with its columned entrance hall (2026).

The plan is read from the newest Esri aerial picture, the first to show the whole building, and agrees with OpenStreetMap's
outline; the tall roofs lean a few metres west in that picture and are set back east by an estimated 1 to 3 m. No height is
published or in the city's 3D model. The heights are scaled from the museum's own square-on drawing of the south side by the
aerial's widths and checked against its photograph of the entrance: eaves near 17.6 m (north-west block), 14.3 m (south-west),
11.7 m (north-east), porch 6.5 m with its ridge at 8.3 m. Take them as good to a metre or two. Column positions are estimated.
`along` runs east (98 degrees) with the garden road, `out` south to it.
"""

SOUTH, NORTH, EAST, WEST = 188, 8, 98, 278      # the way a slope falls


def draw(h):
    s = h.site(98, 35.6863, 139.75905)
    p = []

    def slope(pts, low, high, fall):
        q = h.part(s.ring(pts), low - 0.4, high, round(high - low + 0.01, 2), 'skillion')
        q[5] = fall
        p.append(q)

    def block(a0, a1, o0, o1, top, well=0):
        """White walls set in under a sloping copper eave that runs round a flat roof, or round a sunk one."""
        i, w, low = 2, 3.6, top - 1
        p.append(h.part(s.box(a0 + i, a1 - i, o0 + i, o1 - i), 0, low - 0.4))
        slope([(a0, o1), (a1, o1), (a1 - w, o1 - w), (a0 + w, o1 - w)], low, top, SOUTH)
        slope([(a0, o0), (a1, o0), (a1 - w, o0 + w), (a0 + w, o0 + w)], low, top, NORTH)
        slope([(a1, o0), (a1, o1), (a1 - w, o1 - w), (a1 - w, o0 + w)], low, top, EAST)
        slope([(a0, o0), (a0, o1), (a0 + w, o1 - w), (a0 + w, o0 + w)], low, top, WEST)
        if not well:
            p.append(h.part(s.box(a0 + w, a1 - w, o0 + w, o1 - w), low - 0.4, top - 0.3))

    block(-64, -17.6, -53.4, -18.2, 17.6, well=1)                          # north-west, the plant sunk in its roof
    block(-52, -6, -18.2, -1, 14.3)                                        # south-west
    p.append(h.part(s.box(-19.6, -6, -50, -18.2), 0, 13.6))                # the flat link north of it
    block(-6, 33, -52.5, -27, 11.7)                                        # north-east, the third gallery

    # The low gallery along the road: a lean-to with hipped ends.
    p.append(h.part(s.box(-47, -5.5, -3, 8.5), 0, 3.9))
    slope([(-49, 10), (-3.5, 10), (-3.5, -3), (-43, -3)], 4.2, 6.2, SOUTH)
    slope([(-49, 10), (-43, -3), (-49, -3)], 4.2, 6.2, WEST)

    # The entrance hall and its porch: one ridge from the south-west block to a hip at the east end.
    e, m, r = (-18, 0), -9, 8.3
    p.append(h.part(s.box(-8, 33, -29, -17), 0, 6.4))                      # the rooms between the hall and the third gallery
    slope([(-8, -27), (33, -27), (33, -18), (-8, -18)], 6.8, 7.6, SOUTH)
    p.append(h.part(s.box(-8, 28, -17, -4.4), 0, 6.1))                     # the glazed hall
    slope([(-8, e[1]), (44.5, e[1]), (35.5, m), (-8, m)], 6.5, r, SOUTH)
    slope([(-8, e[0]), (44.5, e[0]), (35.5, m), (-8, m)], 6.5, r, NORTH)
    slope([(44.5, e[0]), (44.5, e[1]), (35.5, m)], 6.5, r, EAST)
    p.append(h.part(s.box(-3, 43.5, -17, 1.5), 0, 1))                      # the deck, and steps to the drive
    p.append(h.part(s.box(29, 40, 1.5, 2.7), 0, 0.5))
    for k in range(9):
        a = 41 - 5.2 * k
        p.append(h.part(s.box(a - 0.5, a + 0.5, -4, -3), 1, 6.1))
        if k < 3:
            p.append(h.part(s.box(a - 0.5, a + 0.5, -15, -14), 1, 6.1))

    o = [(-62, -51.4), (31, -50.5), (31, -17), (43.5, -17), (43.5, 1.5), (-3, 1.5), (-5.5, 8.5), (-47, 8.5), (-47, -3), (-50, -3),
         (-50, -20.2), (-62, -20.2)]
    mark = ['.#####.....',
            '#######....',
            '.#####.....',
            '########...',
            '.##########',
            '.##########',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 345, 'g': mark}
