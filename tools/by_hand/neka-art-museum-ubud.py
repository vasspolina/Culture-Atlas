"""Neka Art Museum, Jalan Raya Sanggingan, Kedewatan, Ubud: tiled Balinese pavilions laid out like a family compound.

The entrance range, two floors high, stands across the north side of a paved yard, with a two-tiered porch roof over the
lobby and a cafe wing beside it; a hall for events closes the yard's east side; the brick temple gate beside it is left out. Behind the range
a covered way leads to the older galleries round a garden: the long Balinese painting hall, two two-storey halls and
three small pavilions.

The plan is read from an Esri satellite picture and checked against the museum's own floor plans of all three levels
(nekaartmuseum.com/area-map), which give the rooms and which halls have an upper floor; OpenStreetMap maps the northern
half only. Photographs seen: the yard with the lobby porch and the range, and the temple gate with the event hall's
corner; the galleries behind only from above.
No height is published. Upper-floor halls (eaves 6.6 m), single-storey ones (eaves 3.3 m), and the porch (9.4 m)
are estimates from the two photographs. A small open pavilion in the garden, hidden by trees, is left out.
Measured from the museum, not from the record's pin, which stood about 350 m to the north.
`along` runs just south of east (98.5 degrees) with the entrance range, `out` south to the yard.
"""


def draw(h):
    s = h.site(98.5, -8.49205, 115.25385)
    part, box = h.part, s.box
    p = []

    def hall(a0, a1, o0, o1, eave, top, e=0.9):
        """Walls set back under a hipped tile roof; a0..o1 is the edge of the eaves."""
        p.append(part(box(a0 + e, a1 - e, o0 + e, o1 - e), 0, eave))
        p.append(part(box(a0, a1, o0, o1), eave, top, top - eave, 'hipped'))

    # The entrance range, its porch over the steps and the cafe wing.
    hall(-35.0, -11.6, 18.6, 35.4, 6.8, 10.8)
    hall(-12.4, 19.6, 22.0, 35.4, 6.6, 10.2)
    hall(-9.6, 0.4, 33.6, 38.6, 3.4, 5.4, 0.5)
    hall(10.4, 17.8, 33.8, 46.4, 3.4, 5.6, 0.6)
    # The lobby porch: open on square columns, one roof above another.
    p += [part(box(a - 0.4, a + 0.4, o - 0.4, o + 0.4), 0, 5.0) for a in (-23.0, -13.6) for o in (36.6, 45.0)]
    p += [part(box(-24.4, -12.2, 35.0, 46.4), 5.0, 5.6), part(box(-24.4, -12.2, 35.0, 46.4), 5.6, 7.6, 2.0, 'pyramidal'),
          part(box(-20.7, -15.9, 38.5, 42.9), 5.6, 7.9), part(box(-21.5, -15.1, 37.7, 43.7), 7.9, 9.4, 1.5, 'hipped')]
    # The older galleries behind, and the covered way to them.
    p += [part(box(-1.4, 1.8, 10.0, 22.4), 0, 3.0), part(box(-2.0, 2.4, 10.0, 22.4), 3.0, 4.4, 1.4, 'gabled')]
    hall(-4.6, 5.6, -20.4, 10.6, 3.6, 6.8)
    hall(-27.4, -5.0, -4.6, 14.2, 6.6, 10.8)
    hall(-33.4, -26.4, 1.0, 13.2, 5.8, 8.2)
    hall(-36.2, -24.4, -28.0, -5.4, 3.3, 6.4)
    hall(-20.6, -11.4, -28.2, -19.6, 3.3, 5.8)
    hall(-10.0, 3.4, -29.0, -19.8, 3.3, 5.9)
    hall(10.4, 39.6, -24.0, -12.6, 6.4, 9.6)
    hall(27.0, 39.6, -23.8, -3.4, 6.4, 9.6)
    # The event hall.
    p += [part(box(9.6, 32.2, 67.6, 82.0), 0, 3.6), part(box(8.2, 33.6, 66.2, 83.2), 3.6, 5.2, 1.6, 'mansard'),
          part(box(12.0, 29.8, 69.4, 80.0), 5.2, 8.4, 3.2, 'hipped')]
    # The lobby porch: two tiled roofs, one above the other, on square columns.
    mark = ['....###....',
            '...#####...',
            '...#...#...',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.#.#...#.#.']
    outline = [s.ring([(-35, 18.6), (-12, 18.6), (-12, 22), (-2, 22), (-2, 10.6), (-5, 10.6), (-5, 14.2), (-26.4, 14.2), (-26.4, 13.2),
                       (-33.4, 13.2), (-33.4, 1), (-27.4, 1), (-27.4, -4.6), (-5, -4.6), (-4.6, -19.8), (-10, -19.8), (-10, -29), (3.4, -29),
                       (3.4, -20.4), (5.6, -20.4), (5.6, 10.6), (2.4, 10.6), (2.4, 22), (19.6, 22), (19.6, 35.4), (17.8, 35.4), (17.8, 46.4),
                       (10.4, 46.4), (10.4, 35.4), (0.4, 35.4), (0.4, 38.6), (-9.6, 38.6), (-9.6, 35.4), (-12.2, 35.4), (-12.2, 46.4),
                       (-24.4, 46.4), (-24.4, 35.4), (-35, 35.4)]),
               s.box(-36.2, -24.4, -28.0, -5.4), s.box(-20.6, -11.4, -28.2, -19.6),
               s.ring([(10.4, -24), (39.6, -24), (39.6, -3.4), (27, -3.4), (27, -12.6), (10.4, -12.6)]),
               s.box(8.2, 33.6, 66.2, 83.2)]
    return {'o': outline, 'p': p, 'v': 20, 'g': mark}
