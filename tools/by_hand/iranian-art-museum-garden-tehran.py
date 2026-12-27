"""Iranian Art Museum Garden, Tehran: the gallery pavilion at the head of the pool, the main building of the walled garden.

One raised storey under a green sheet roof. The front has a high porch with a half-octagon plan on white columns, and a
lower porch on each side. The place and size (20.2 x 17.3 m, taken as the edge of the roof) are OpenStreetMap's; the
trees hide most of it from above, but Esri's satellite picture shows the green roof there and the pool in front. The form
is from photographs on Wikimedia Commons and Kojaro: the front across the pool, the side at night, the whole roof in
winter. The heights are estimated from the doors: floor 1.2 m, side eaves 5.5 m, porch eave 6.7 m, ridge 8.7 m. The
depth of the porch is estimated and the back was not seen. The gate, the shops at the edge of the garden and the models
of Iranian monuments are left out. `along` runs with the front (117 degrees), `out` towards the pool.
"""


def draw(h):
    s = h.site(117, 35.799316, 51.424309)
    part, box = h.part, s.box

    def bay(a, c, front, back, d=0.0):
        """The half-octagon of the porch: half-width a, half-width of its front c, drawn out by d."""
        a, c, f = a + d, c + 0.41 * d, front + d
        return s.ring([(-a, back), (a, back), (a, f - (a - c)), (c, f), (-c, f), (-a, f - (a - c))])

    p = [part(box(-9.4, 9.4, -7.9, 3.4), 0, 5.2),                      # the rooms
         part(box(-9.4, 9.4, 3.4, 5.3), 0, 1.2),                       # floor of the side porches
         part(bay(6.3, 4.3, 7.9, 3.4), 0, 1.2),                        # floor of the middle porch
         part(box(-4.4, 4.4, 3.4, 3.7), 1.2, 6.2),                     # tiled frame of the glazed doors
         part(box(-6.2, 6.2, 1.5, 3.4), 5.2, 6.2),                     # wall above the side eaves, under the porch roof
         part(box(-10.1, 10.1, -8.65, 5.9), 5.2, 8.7, 3.2, 'hipped')]  # main roof
    # The porch roof, higher than the side eaves and running back into the main roof.
    p.append(part(bay(6.3, 4.3, 7.9, 0.5, 0.7), 6.2, 6.7))
    p.append(part(bay(5.2, 3.6, 6.4, -0.5), 6.7, 7.2))
    p.append(part(bay(3.8, 2.8, 4.2, -1.2), 7.2, 7.7))
    # White columns.
    for sg in (-1, 1):
        for a, o, top in ((1.35, 7.6, 6.2), (4.05, 7.6, 6.2), (5.6, 6.2, 6.2), (6.05, 5.0, 6.2), (8.9, 4.9, 5.2)):
            p.append(part(s.circle(sg * a, o, 0.2, 10), 1.2, top - 0.5))
            p.append(part(box(sg * a - 0.32, sg * a + 0.32, o - 0.32, o + 0.32), top - 0.5, top))
        # Steps up to the side porches.
        p.append(part(box(*sorted((sg * 7.0, sg * 8.4)), 5.3, 5.9), 0, 0.8))
        p.append(part(box(*sorted((sg * 7.0, sg * 8.4)), 5.9, 6.5), 0, 0.4))
    mark = ['..#######..',
            '.#########.',
            '...........',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...........',
            '.####.####.',
            '...#####...']
    return {'o': [box(-10.1, 10.1, -8.65, 8.65)], 'p': p, 'v': 27, 'g': mark}
