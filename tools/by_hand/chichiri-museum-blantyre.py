"""Chichiri Museum (the Museum of Malawi), Blantyre, 1965-66: low flat-roofed brick halls set apart round an entrance
block, whose front is a wall of dark rough stone under a thin overhanging roof slab.

The plan is read from Esri's satellite picture (about 0.3 m a cell) and set down where OpenStreetMap maps the building,
some 5 m south of that picture. The heights are estimates: the entrance slab about 4.3 m from its photographed
proportions, the other blocks from the lengths of their shadows and one photograph of the south front (hall 6 m, east
hall 4.2 m, west block 3.6 m). The north side is known only from above. The bus and engine shelters are left out.
`along` runs north (5 degrees), away from the entrance front; `out` runs east.
"""


def draw(h):
    s = h.site(5, -15.804194, 35.039504)
    part, box = h.part, s.box

    def hall(a0, a1, o0, o1, top, fascia=0.7, band=0.5):
        """Brick walls, a strip of high windows set back, and the deep roof edge over them."""
        return [part(box(a0 + 0.4, a1 - 0.4, o0 + 0.4, o1 - 0.4), 0, top - fascia - band),
                part(box(a0 + 0.7, a1 - 0.7, o0 + 0.7, o1 - 0.7), top - fascia - band, top - fascia),
                part(box(a0, a1, o0, o1), top - fascia, top)]

    p = hall(9.2, 19.8, -18.4, 0.8, 6.0)                       # the main hall
    p += hall(3.3, 14.2, 5.6, 22, 4.2, 0.6, 0.4)               # east hall
    p += hall(-2, 12.8, -29, -23, 3.6, 0.5, 0.4)               # west block
    p += [
        part(box(9.4, 11.8, -23.4, -18), 0, 3),                # link between the west block and the main hall
        part(box(0.2, 9.6, -3.7, 0.8), 0, 4.0),                # brick block beside the entrance
        part(box(6, 12, 0.8, 5.8), 0, 3.6),                    # middle link
        # The entrance: rough stone wall turning its corner, glazing above it, and the slab over all.
        part(box(-3, 6, 1.2, 5.6), 0, 3.7),
        part(box(-4, -3.4, -0.6, 6.2), 0, 3.3),
        part(box(-3.4, -0.6, 5.6, 6.2), 0, 3.3),
        part(box(-3.9, 6.1, 0, 6.6), 3.7, 4.3),
        part(box(-0.4, 3.3, 6.2, 8), 0, 0.5),                  # ramp up to the door
    ]
    # The pierced screen in the front of the east hall, as uprights and rails.
    for i in range(8):
        p.append(part(box(3.0, 3.4, 8 + i * 1.8, 8.25 + i * 1.8), 0.4, 3.5))
    for z in (0.4, 1.4, 2.4):
        p.append(part(box(3.0, 3.4, 8, 20.85), z, z + 0.2))
    outline = [(9.2, -18.4), (19.8, -18.4), (19.8, 0.8), (12, 0.8), (12, 5.6), (14.2, 5.6), (14.2, 22), (3.3, 22),
               (3.3, 6.6), (-4, 6.6), (-4, -0.6), (0.2, -0.6), (0.2, -3.7), (9.2, -3.7)]
    # The stone wall under its roof slab, between the brick hall and the screen.
    mark = ['..######...',
            '..######...',
            '###........',
            '###.####...',
            '...#####.##',
            '##.#####...',
            '##.#####.##',
            '##.#####...',
            '##.#####.##']
    return {'o': [s.ring(outline), box(-2, 12.8, -29, -23)], 'p': p, 'v': 345, 'g': mark}
