"""Hood Museum of Art, Dartmouth College, 6 East Wheelock Street, Hanover NH.

Charles Moore's brick museum of 1985 (the gabled hall set at an angle, the long wing, the pavilion with its sloping
stair), enlarged by Tod Williams Billie Tsien Architects, reopened January 2019: a tall block of pale brick on the
north side whose northwest corner hangs over the entrance.

Sources: the open USGS laser scan of the Connecticut River, 2016 (the retained 1985 parts and the old storage annex,
measured with the site already dug for the new block); the floor plans printed in Architectural Record (February
2020); OpenStreetMap way 837183231 and the Esri aerial; photographs of the front (TWBTA, New Criterion, Architectural
Record), two Dartmouth drone pictures from the south, and the architects' model photographed by Radii Inc.
Measured by the scan, above the paving at the north entrance: hall ridge 18.6 m and eaves 14.4, wing ridge 12.1 and
eaves 9.8, stair tower at its end 8.6, pavilion eaves 10.0, sloping stair 9.8 down to 4.9, annex 5.5.
Solved from the photographs and the model against those heights: new block 15.7 (within about 0.7), underside of the
overhang 4.2, stair tower 19.6 (within about 1), southeast corner 13.2, lobby roof 9.4, generator house 5.6. The roof
screen (18.2) is the least certain. The ground falls about 2 m to the south court and 3.5 m to the east; it is drawn
level with the entrance.

Left out: the big display window on the front, the pavilion's lantern, garden walls and stairs, and the plant
building against the annex on the south, which the plans show as not the museum's. The Hopkins Center touches the
pavilion on the west and is not drawn. `along` runs east along the north front, `out` runs south, away from the green.
"""


def draw(h):
    s = h.site(86.9, 43.70185, -72.2874)
    part, ring, box = h.part, s.ring, s.box

    def lean(pts, low, high, down):            # a roof sloping one way, falling towards the bearing `down`
        q = part(ring(pts), 0, high, round(high - low, 2), 'skillion')
        q[5] = down
        return q

    N, U, H = -25.2, 4.2, 15.7                 # north front, underside of the overhang, parapet
    p = [
        # The new block: the ground floor behind the entrance recess, then the storeys above with the hanging corner.
        part(ring([(-2.5, N), (15, N), (15, 1.5), (-4, 1.5), (-4, 5), (-12.5, 5), (-12.5, -21.2), (-2.5, -21.2)]), 0, U),
        part(ring([(-18, N), (15, N), (15, 1.5), (-4, 1.5), (-4, 5), (-12.5, 5), (-12.5, -13.7), (-18, -13.7)]), U, H),
        part(box(-3.5, 11.5, -14.2, -1.0), H, 18.2),          # the screen round the roof plant
        part(box(15, 19.7, -13.9, -3.5), 0, 19.6),            # stairs and lift
        part(box(9.0, 15, 1.5, 6.3), 0, 13.2),
        part(box(10.3, 15, 6.3, 14.3), 0, 5.6),               # generator house
        part(ring([(-12.5, 5), (-4, 5), (-4, 1.5), (5, 1.5), (0.2, 6.9), (-6.4, 14), (-12.5, 14)]), 0, 9.4),   # lobby
        # The storage annex, one storey.
        part(ring([(19.7, -19.0), (34.6, -19.2), (34.6, 9.0), (17.0, 9.0), (17.0, -0.5), (19.7, -0.5)]), 0, 5.5),
        # The 1985 hall: two slopes meeting in a ridge, its east corner cut by the wing's wall.
        lean([(-11.7, 19.7), (5.2, 1.4), (9.2, 5.05), (-7.7, 23.35)], 14.4, 18.6, 309),
        lean([(-7.7, 23.35), (9.2, 5.05), (10.3, 6.1), (10.3, 11.9), (-3.7, 27.0)], 14.4, 18.6, 129),
        # The long wing and the stair at its end.
        part(box(0.8, 10.3, 8.0, 41.6), 0, 12.1, 2.3, 'hipped'),
        part(ring([(-1.7, 24.8), (0.8, 22.2), (0.8, 27.0), (-1.7, 27.0)]), 0, 8.9),
        part(box(4.0, 10.3, 41.6, 44.6), 0, 8.6),
        # The pavilion, the neck that joins it to the hall, and the stair that runs down from it.
        part(box(-23.6, -13.0, 13.0, 23.0), 0, 13.4, 3.4, 'pyramidal'),
        part(ring([(-13.0, 18.0), (-10.0, 18.0), (-8.1, 23.0), (-13.0, 23.0)]), 0, 10.5),
        lean([(-23.6, 21.0), (-19.8, 23.0), (-26.0, 31.8), (-30.5, 29.0)], 4.9, 9.8, 214),
    ]
    o = ring([(-18, N), (15, N), (15, -13.9), (19.7, -13.9), (19.7, -19.0), (34.6, -19.2), (34.6, 9.0), (17.0, 9.0),
              (17.0, -0.5), (19.7, -0.5), (19.7, -3.5), (15, -3.5), (15, 14.3), (10.3, 14.3), (10.3, 44.6), (4.0, 44.6),
              (4.0, 41.6), (0.8, 41.6), (0.8, 27.0), (-3.7, 27.0), (-8.1, 23.0), (-19.8, 23.0), (-26.0, 31.8),
              (-30.5, 29.0), (-23.6, 21.0), (-23.6, 13.0), (-12.5, 13.0), (-12.5, -13.7), (-18, -13.7)])
    mark = ['###########',
            '###########',
            '######....#',
            '######.##.#',
            '######.##.#',
            '######....#',
            '###########',
            '###########',
            '##....##...',
            '##.##.##...',
            '##.##.##...']
    # From the green, a little west of the entrance: the camera looks south-southeast at the hanging corner.
    return {'o': [o], 'p': p, 'v': 150, 'g': mark}
