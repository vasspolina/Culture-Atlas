"""Royal Cambrian Academy, Crown Lane, Conwy: the academy's purpose-built gallery, its home since 1993 (its development plan;
other sources say 1994), a rendered block behind Plas Mawr with a slate roof and a glazed blue bay hung over the door.

Measured: the plan, from OpenStreetMap (way 159742207), and the roof heights, from the Welsh Government's open 1 m laser
survey, taken above Crown Lane at the door (21.5 m above sea level). The lane falls past the door from the north-west, where
it lies about a metre higher; the drawing is level.
Estimated: the underside of the bay and the wall below it, from photographs; the west end of the roof is simplified.
Seen: the Crown Lane side and the north corner in several photographs; the back and west only from the air.
Left out: the chimney, the bay's framing, and Plas Mawr, which it touches on the south and which is not the academy's.

`along` runs north-east to the lane (bearing 49.8), `out` runs south-east, metres from h.site's point.
"""


def draw(h):
    s = h.site(49.8, 53.281481, -3.830236)
    part, ring, box = h.part, s.ring, s.box
    a0, a1, o0, o1, r, e, ro = -15.5, .4, -7.6, 4.7, -9.3, -4.6, -1.4        # walls, the ridge's two ends and its line

    def slope(q, base, eave, top, down):
        return [[ring(q)], base, top, round(top - eave, 2), 'skillion', down, 0]
    p = [
        slope([(a0, o0), (a1, o0), (e, ro), (r, ro)], 0, 7, 9.9, 319.8),
        slope([(a0, o1), (a1, o1), (e, ro), (r, ro)], 0, 7, 9.9, 139.8),
        slope([(a0, o0), (r, ro), (a0, o1)], 0, 6.2, 9.9, 229.8),
        slope([(a1, o0), (e, ro), (a1, o1)], 0, 7, 9.9, 49.8),
        part(box(e, a1, -3.1, .3), 6.5, 9.7, 1.7, 'gabled'),                                # timber gable over the lane
        slope([(a1, -7.4), (2.9, -7.4), (2.9, 1.6), (a1, 1.6)], 3.3, 6, 6.7, 49.8),         # the bay
        part(ring([(a1, -7.4), (2.4, -7.4), (2.4, -3.2), (a1, -1.8)]), 0, 3.3),             # wall below it
    ]
    outline = ring([(a0, o0), (a1, o0), (a1, -7.4), (2.9, -7.4), (2.9, 1.6), (a1, 1.6), (a1, o1), (a0, o1)])
    # The gable over the lane with the glazed bay hung on it.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###########',
            '###########',
            '#####.###..',
            '#####.###..']
    return {'o': [outline], 'p': p, 'v': 205, 'g': mark}
