"""Museu de Arte e Ciência (MAC), Rua João Lélis 581, Campina Grande: a white windowless box cut in steps along its
south-west front, with a dark and gold glass prow leaning out over the door and a low wing with a round corner.

The place and overall size are OpenStreetMap's (38 by 40 m). The steps of the front, the low wing, the round bay on the
street side and the roof lights are read from an aerial photograph (Esri World Imagery), moved 4 m along and 3 m out to
lie on that outline. No height is published: 9 m walls, 10 m roof and 5.6 m wing are scaled from the glass doors in
two photographs of the front (Flickr), taking the doors as 2.4 m. How far the prow leans is an estimate. The back and
the street side were seen only from above. No architect is named here because no source read gives one.
`along` runs north-east from the front into the building (50 degrees), `out` runs south-east, away from the street.
"""


def draw(h):
    s = h.site(50, -7.231226, -35.873999)
    part = h.part

    def ring(pts):
        return s.ring([(a + 4, o + 3) for a, o in pts])

    def box(a0, a1, o0, o1):
        return ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    outline = ring([(-27, -22), (15, -22), (15, 15.5), (-0.5, 15.5), (-0.5, 12), (-14, 8), (-15.3, 7.5), (-15.3, 1), (-24, 2), (-27, -1)])
    p = [
        # The box in three steps: the street half, the middle with the big letters, the block beyond the door.
        part(box(-23.2, 15, -22, -5), 0, 9.3),
        part(box(-15.3, 15, -5, 7.5), 0, 9),
        part(ring([(-0.5, 7.5), (15, 7.5), (15, 15.5), (-0.5, 15.5)]), 0, 8.6),
        # The roof slopes up and in from the wall tops.
        part(box(-22.4, 14.2, -21.2, -5), 9.3, 9.7),
        part(box(-21.4, 13.2, -20.2, -5.6), 9.7, 10.1),
        part(box(-14.5, 14.2, -5, 6.7), 9, 9.4),
        part(box(-13.5, 13.2, -5, 5.7), 9.4, 9.8),
        part(box(0.3, 14.2, 6.7, 14.7), 8.6, 9),
        # The roof lights.
        part(box(-12, -9, -3.5, 2.5), 9.8, 10.2),
        part(box(5.5, 7.5, -0.5, 9), 9.8, 10.2),
        part(box(-6, 4, -15.6, -13.8), 10.1, 10.7),
        # The low wing along the front with its round corner, and the box over its own door.
        part(box(-27, -23.2, -22, -5), 0, 5.6),
        part(ring([(-27, -5), (-15.3, -5), (-15.3, 0.5), (-22, 2.2), (-23.6, 2.1), (-25, 1.5), (-26.2, 0.4), (-26.8, -1)]), 0, 5.6),
        part(box(-29.6, -27, -17.5, -9.5), 0, 3.4),
        # The half-round bay on the street side.
        part(ring([(-10, -22), (-9.4, -24), (-7.7, -25.5), (-5.8, -26), (-3.9, -25.5), (-2.2, -24), (-1.6, -22)]), 0, 5),
        # The stepped wall that climbs beside the ramp.
        part(box(-38, -28, 4.7, 5.1), 0, 1.2),
        part(box(-28, -15.3, 4.7, 5.1), 0, 2),
    ]
    # The glass prow: set back at the door, leaning out as it rises to a point.
    n = 8
    p.append(part(ring([(-13.4, 7.5), (-9, 8.2), (-0.5, 12), (-0.5, 7.5)]), 0, 2.4))
    for i in range(n):
        t = (i + 1) / n
        z0, z1 = 2.4 + 6.4 * i / n, 2.4 + 6.4 * (i + 1) / n
        p.append(part(ring([(-13.4 - 1.2 * t, 7.5), (-9 - 3.5 * t, 8.2 + 5.6 * t), (-0.5, 12 + 0.6 * t), (-0.5, 7.5)]), z0, z1))
    # The white steps on the left, the V of dark and gold glass on the right.
    mark = ['####.......',
            '#######....',
            '###########',
            '#####.#.#.#',
            '#####..#..#',
            '#####.....#',
            '#######.###',
            '#######.###']
    return {'o': [outline], 'p': p, 'v': 62, 'g': mark}
