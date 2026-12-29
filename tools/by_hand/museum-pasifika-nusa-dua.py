"""Museum Pasifika, Nusa Dua, Bali: eight tiled pavilions round a garden court.

Two rows of three brick pavilions with hipped roofs run down the long sides, joined by low flat links; one hall closes the
far end, and a taller entrance hall stands at the front with four round brick columns under its eaves and steps before them.

The plan is OpenStreetMap's outline checked against an Esri satellite picture, which shows every ridge and hip.
Photographs seen: the front from the drive and the entrance porch close by; the back and the court only from above.
No height is published. The entrance hall (eaves 7.6 m, ridge 13.0 m) and the side pavilions (eaves 4.3 m, ridge 8.6 m)
are scaled from the front photograph against the mapped widths; the hall at the far end is given the side pavilions'
heights, an estimate, as are the links (3.6 m).
`along` runs south-south-east (150 degrees) to the entrance front, `out` west-south-west.
"""


def draw(h):
    s = h.site(150, -8.8, 115.2306)
    part, box, ring = h.part, s.box, s.ring
    p = []

    def pavilion(a0, a1, o0, o1, eave, top):
        """Brick walls set back under a hipped roof; a0..o1 is the edge of the eaves."""
        p.append(part(box(a0 + 1.2, a1 - 1.2, o0 + 1.2, o1 - 1.2), 0, eave))
        p.append(part(box(a0, a1, o0, o1), eave, top, top - eave, 'hipped'))

    for o0, o1 in ((-28.0, -11.8), (10.4, 27.0)):
        for a0, a1 in ((-50.0, -28.4), (-24.4, 4.8), (9.0, 31.2)):
            pavilion(a0, a1, o0, o1, 4.3, 8.6)
        for a0, a1 in ((-29.6, -23.2), (3.6, 10.2)):
            p.append(part(box(a0, a1, o0 + 2.2, o1 - 2.0), 0, 3.6))
    # The hall that closes the far end, and its links to the rows.
    pavilion(-49.0, -28.6, -10.0, 9.4, 4.3, 8.6)
    p += [part(box(-42.0, -33.0, -13.0, -8.8), 0, 3.6), part(box(-42.0, -33.0, 8.2, 11.6), 0, 3.6)]
    # The entrance hall: wider in the middle, its porch open under the front of the roof.
    hall = [(6.0, -4.6), (16.0, -7.8), (26.6, -7.8), (29.0, -6.8), (29.0, 7.2), (26.6, 8.6), (15.6, 8.6), (6.0, 5.6)]
    roof = [(4.7, -5.6), (15.6, -9.2), (26.9, -9.2), (37.0, -5.6), (37.0, 6.2), (26.9, 9.9), (15.0, 9.9), (4.7, 6.6)]
    p += [part(ring(hall), 0, 7.6), part(ring(roof), 7.6, 13.0, 5.4, 'hipped')]
    p += [part(box(20.0, 27.0, -13.0, -7.8), 0, 3.6), part(box(20.0, 27.0, 8.6, 11.6), 0, 3.6)]
    p += [part(box(29.0, 36.4, -5.4, 6.0), 0, 0.9), part(box(36.4, 37.4, -4.9, 5.5), 0, 0.6), part(box(37.4, 38.4, -4.9, 5.5), 0, 0.3)]
    p += [part(s.circle(35.4, o, 0.55, 12), 0.9, 7.6) for o in (-4.4, -1.3, 1.9, 5.0)]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '.#########.']
    outline = [ring([(-49, -28), (31, -28), (31, -12), (27, -12), (27, -10), (36.4, -6), (36.4, 6), (27, 9.9), (27, 11), (31, 11),
                     (31, 27), (-49, 27)])]
    return {'o': outline, 'p': p, 'v': 330, 'g': mark}
