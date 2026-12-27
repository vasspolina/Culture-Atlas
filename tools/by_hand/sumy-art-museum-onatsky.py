"""The Nykanor Onatsky Regional Art Museum, 1 Pokrovska Square, Sumy: built at the end of the nineteenth century as the
State Bank, by the architect Karl Scholz (1837-1907), as the city's plaque in front of it says.

Two tall storeys over a basement. The front faces north-north-east: three wide bays, the middle one a little forward
under a low pediment, with balustrades at the roof on either side and an arched porch that carries a balcony. Behind it
the house is an H in plan: on the park side (west-north-west) two wings stand forward of a lower middle, which has a
gabled stair bay.

Measured: the outline from OpenStreetMap (way 111391542, 22 by 30.7 m), and the roofs' plan from satellite imagery; the
porch is not in the outline and is placed from the imagery. Estimated from photographs: every height, from the door and
the storeys. Seen: the front (the photograph on the plaque; vikna.tv, 2025) and the park side (Wikimedia Commons). The
sides to the south-south-west and east-south-east are known only from above. The roof was damaged by a blast in 2023 and
the windows in April 2025; it is drawn whole.

`along` runs with the front from the park side eastwards (bearing 116.7); `out` runs away from the front, which is at -16.
"""


def draw(h):
    s = h.site(116.7, 50.905980555, 34.799944444)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # The front range, the range at the far end, and the middle between them.
    p.append(part(box(-9.3, 12.6, -15.9, -8.7), 0, 12))
    p.append(part(box(-9.6, 12.9, -16.3, -8.5), 12, 12.6))
    p.append(part(box(-9.3, 12.6, 6.6, 14.6), 0, 12))
    p.append(part(box(-9.6, 12.9, 6.4, 14.9), 12, 12.6))
    p.append(part(box(-4.6, 11.4, -8.7, 6.6), 0, 11.2))
    p.append(part(box(-4.9, 11.7, -8.7, 6.6), 11.2, 11.6))
    roof(box(-9.3, 12.6, -15.2, -8.3), 12.6, 14.8, 2.2, 'hipped')
    roof(box(-9.3, 12.6, 6.2, 14.6), 12.6, 14.8, 2.2, 'hipped')
    roof(box(-4.9, 11.7, -11, 9), 11.6, 14.8, 3.2, 'hipped')
    # The basement stands out a little all round the front.
    p.append(part(box(-9.6, 12.9, -16.2, -8.6), 0, 1.7))
    p.append(part(box(-9.6, 12.9, 6.5, 14.9), 0, 1.7))
    # The middle of the front, its low pediment, and the balustrades either side.
    m = 1.7
    p.append(part(box(m - 3.6, m + 3.6, -16.9, -13), 0, 12))
    p.append(part(box(m - 3.9, m + 3.9, -17.3, -13), 12, 12.6))
    roof(box(m - 3.9, m + 3.9, -17.2, -13), 12.6, 13.9, 1.3, 'gabled', None, 1)
    for a0, a1 in ((-9.3, m - 4), (m + 4, 12.6)):
        p.append(part(box(a0, a1, -16, -15.6), 12.6, 13.5))
    # The porch with its balcony, and the steps.
    p.append(part(box(m - 2.5, m + 2.5, -20.4, -16.9), 0, 6.4))
    p.append(part(box(m - 2.8, m + 2.8, -20.7, -16.9), 6.4, 6.8))
    p.append(part(box(m - 2.6, m + 2.6, -20.5, -20.2), 6.8, 7.7))
    for a in (m - 2.6, m + 2.3):
        p.append(part(box(a, a + .3, -20.5, -16.9), 6.8, 7.7))
    p.append(part(box(m - 1.6, m + 1.6, -21.6, -20.4), 0, .5))
    # The stair bay on the park side, with its little gable, and the lean-to over the basement stair.
    p.append(part(box(-6.4, -4.6, -4, 1.3), 0, 11.4))
    roof(box(-6.7, 1, -4.3, 1.6), 11.4, 13, 1.6, 'gabled', None, 0)
    p.append([[box(-6.4, -4.6, 1.3, 6.6)], 0, 2.7, .8, 'skillion', 296.7, 0])
    # The chimneys.
    p.append(part(box(-2.6, -1.2, 3.6, 5), 12, 16))
    p.append(part(box(3, 4, 4, 5), 13, 15.6))

    outline = s.ring([(-9.3, -15.9), (m - 3.6, -15.9), (m - 3.6, -16.9), (m - 2.5, -16.9), (m - 2.5, -20.4), (m + 2.5, -20.4),
                      (m + 2.5, -16.9), (m + 3.6, -16.9), (m + 3.6, -15.9), (12.6, -15.9), (12.6, -8.6), (11.4, -8.6), (11.4, 6.6),
                      (12.6, 6.6), (12.6, 14.6), (-9.3, 14.6), (-9.3, 6.6), (-4.6, 6.6), (-4.6, 1.3), (-6.4, 1.3), (-6.4, -4),
                      (-4.6, -4), (-4.6, -8.7), (-9.3, -8.7)])
    # The front: three tall windows, a low pediment, the arched porch with its balcony.
    mark = ['.....#.....',
            '##.#####.##',
            '###########',
            '##.##.##.##',
            '##.##.##.##',
            '###########',
            '##.#####.##',
            '##.##.##.##',
            '#####.#####',
            '#####.#####']
    # From in front of it and a little to the park side, so that the porch and the two wings both show.
    return {'o': [outline], 'p': p, 'v': 168, 'g': mark}
