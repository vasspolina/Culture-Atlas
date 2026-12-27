"""William Humphreys Art Gallery, Cullinan Crescent, Civic Centre, Kimberley.

Plain red-brick galleries under low metal roofs, one and two floors high, round a planted court. The entrance block
stands forward of long blank walls and carries a tall white-framed porch on brick piers. From two photographs of the
entrance front and a satellite picture.

Measured on the satellite picture, which the streets and the hotel on OpenStreetMap fit: the plans. OpenStreetMap's
outline has the same shape but lies about 6 m to the west, so it is not used. Estimated from the photographs, against
people at the door: the entrance block (9.6 m), the walls beside it (8.8 m) and the porch (7 m high). Every other
height is a guess: the ranges behind and the long wing to the south-east are known only from above. OpenStreetMap
maps that wing as part of the gallery; no photograph confirms what it holds.

`along` runs with the entrance front from left to right (south-south-east); `out` comes towards Cullinan Crescent.
"""


def draw(h):
    s = h.site(162, -28.7438, 24.7692)
    part = h.part
    p = []

    def low(a0, a1, o0, o1, eave, rise, shape='gabled'):
        p.append(part(s.box(a0, a1, o0, o1), 0, round(eave + rise, 2), rise, shape))

    # The entrance block and the porch: white frame, two brick piers, the recessed door wall, steps.
    a0, a1, f = -5.2, 9.8, 24.0
    p.append(part(s.box(a0, a1, 12.0, 22.2), 0, 9.6))
    p.append(part(s.box(a0, -0.6, 22.2, f), 0, 9.6))
    p.append(part(s.box(5.2, a1, 22.2, f), 0, 9.6))
    p.append(part(s.box(-0.6, 5.2, 22.2, f), 7.8, 9.6))
    for b in ((-0.6, -0.1, 22.4, f + 0.5), (4.7, 5.2, 22.4, f + 0.5)):
        p.append(part(s.box(*b), 0.6, 7.8))
    p.append(part(s.box(-0.6, 5.2, 22.4, f + 0.5), 7.3, 7.8))
    for a in (1.0, 2.9):
        p.append(part(s.box(a, a + 0.7, 23.0, 23.8), 0.6, 7.3))
    p.append(part(s.box(-0.9, 5.5, 22.2, 25.6), 0, 0.6))
    p.append(part(s.box(0.2, 4.4, 25.6, 26.2), 0, 0.4))
    p.append(part(s.box(0.2, 4.4, 26.2, 26.8), 0, 0.2))
    p.append(part(s.box(a0 - 0.15, a1 + 0.15, 12.0, 24.15), 9.6, 9.9))
    # The blank galleries to its left and right.
    p.append(part(s.box(-21.5, a0, 12.0, 20.0), 0, 8.8))
    p.append(part(s.box(-30.0, -21.5, 12.0, 23.4), 0, 8.8))
    p.append(part(s.box(-30.2, a0, 11.8, 12.2), 8.8, 9.1))
    p.append(part(s.box(a1, 25.0, 10.2, 18.8), 0, 7.6))
    p.append(part(s.box(9.0, 20.3, 5.5, 10.2), 0, 6.0))
    # The ranges round the court.
    low(-31.0, -21.3, -11.0, 12.0, 6.2, 0.8)
    low(-21.3, -6.2, -10.5, 3.0, 6.2, 0.8)
    p.append(part(s.box(-20.0, -6.2, -16.5, -10.5), 0, 5.0))
    low(-6.2, 4.4, -12.0, 12.0, 6.2, 0.8)
    p.append(part(s.box(4.4, 9.0, -5.0, 10.0), 0, 5.0))
    # The low hall at the north end, in two roofs.
    low(-46.5, -31.2, -1.0, 12.2, 4.8, 0.8)
    low(-46.0, -31.2, 12.2, 24.8, 4.8, 0.6)
    # The long wing to the south-east and the link to it.
    p.append(part(s.box(9.0, 20.0, -0.4, 5.5), 0, 3.4))
    low(8.2, 39.5, -15.6, 2.4, 4.6, 1.8)
    low(26.6, 39.5, -32.0, -7.0, 4.6, 1.8)
    low(39.5, 58.4, -14.5, 0.0, 4.6, 1.6)
    p.append(part(s.box(17.5, 26.6, -31.0, -15.6), 0, 2.8))
    o = [s.ring([(-0.9, 24), (-0.9, 25.6), (5.5, 25.6), (5.5, 24), (9.8, 24), (9.8, 18.8), (25, 18.8), (25, 10.2), (20.3, 10.2), (20.3, 2.4), (39.5, 2.4),
                 (39.5, 0), (58.4, 0), (58.4, -14.5), (39.5, -14.5), (39.5, -32), (17.5, -31), (17.5, -15.6), (8.2, -15.6), (8.2, -5), (4.4, -5), (4.4, -12), (-6.2, -12),
                 (-6.2, -16.5), (-20, -16.5), (-20, -11), (-31, -11), (-31, -1), (-46.5, -1), (-46.5, 12.2), (-46, 24.8), (-31.2, 24.8), (-30, 23.4), (-21.5, 23.4), (-21.5, 20), (-5.2, 20), (-5.2, 24)])]
    # Its mark: the tall porch in the brick entrance block, blank walls either side.
    mark = ['..#######..',
            '..#######..',
            '###.....###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    return {'o': o, 'p': p, 'v': 95, 'g': mark}
