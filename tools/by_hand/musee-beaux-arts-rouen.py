"""Musée des Beaux-Arts de Rouen (Louis Sauvageot, 1877 to 1888), on the Square Verdrel.

Two long picture-gallery wings and a cross gallery at the back stand round two courts that are glazed over; the entrance
range joins the wings on the square, with a domed pavilion in the middle. OpenStreetMap maps the outline as one block of
three storeys.

Measured: the outline from OpenStreetMap; all the roofs, courts and heights from IGN's open lidar surface model (LiDAR HD)
and the IGN aerial photograph. Seen in a photograph (Wikimedia Commons): the entrance front from the square, west side; the
back was seen only from above. Estimated: the height of the wall under the central dome, and the pitch of the pediments.

`along` runs north-north-east with the entrance front, `out` east-south-east away from the square, so the front is at out =
-32 to -26 and the back at out = 35.
"""


def draw(h):
    s = h.site(16.5, 49.444736, 1.094521)
    part, box = h.part, s.box
    p = []
    # The outline, with the small open court left in the south-east corner.
    outer = s.ring([(43.5, -31.5), (38.2, -31.5), (38.2, -32.3), (26.3, -32.3), (26.3, -31.5), (20.9, -31.5), (20.9, -26.3), (-22, -26),
                    (-22, -31.2), (-27.2, -31.2), (-27.2, -32), (-39.9, -32), (-39.9, -31.2), (-45.2, -31.2), (-44.7, 18.2), (-44.2, 24),
                    (-34, 34.5), (-9.3, 34.7), (-9.2, 39.1), (8.5, 39), (8.5, 34.6), (33.3, 33.3), (43.8, 23), (44, 17.3)])
    corner = s.ring([(-38, 19), (-29, 18.5), (-29, 27), (-31.5, 27.5)])
    p.append([[outer, corner], 0, 11.2, 0, '', None, 0])
    # The main storey under its cornice, without the two low blocks at the back corners.
    p.append(part(s.ring([(43.5, -31.5), (20.9, -31.5), (20.9, -26.3), (-22, -26), (-22, -31.2), (-45.2, -31.2), (-44.7, 17.8), (-28.5, 17.8),
                          (-27.5, 34.8), (26.5, 34.2), (27, 17), (44, 17)]), 11.2, 15.2))
    p.append(part(box(-9.2, 8.5, 34, 39), 11.2, 14.5))
    # The lower slopes round each wing, then the gallery roofs standing out of them with glass in their slopes.
    p.append(part(box(-43.5, -25, -29.5, 16), 15.2, 17.4))
    p.append(part(box(25, 42, -29.5, 16), 15.2, 16.9))
    p.append(part(box(-40, -26.8, -26.5, 13.5), 15.2, 25.4, 3.6, 'hipped'))
    p.append(part(box(26, 39.3, -26.5, 13), 15.2, 24.0, 3.6, 'hipped'))
    p.append(part(box(-25.5, 25, 14, 33), 15.2, 17.6))
    p.append(part(box(-23.5, 22.5, 16.5, 30.5), 15.2, 24.4, 3.6, 'hipped'))
    # The entrance range.
    p.append(part(box(-25, 25, -26, -15), 15.2, 18.6, 3.4, 'gabled'))
    # The two glazed courts, each with a raised lantern, and the flat roof between them.
    p.append(part(box(-24.5, 24, -15.2, 14), 15.2, 17.6))
    for a in (-14.5, 14):
        p.append(part(box(a - 9.5, a + 9.5, -15.2, 13.5), 17.6, 23.4, 3.8, 'hipped'))
        p.append(part(box(a - 4.2, a + 4.2, -10.5, 8), 21.5, 23.9, 1.0, 'hipped'))
    p.append(part(box(-2.5, 2, -13, 7), 17.6, 19.6))
    # The central pavilion: a taller block with a square dome, flat on top.
    p.append(part(box(-6, 4.6, -27.3, -15.5), 0, 18.4))
    p.append(part(box(-5.6, 4.2, -26, -15.8), 18.4, 20.6))
    p.append(part(box(-4.8, 3.4, -25, -16.6), 20.6, 22.2))
    p.append(part(box(-3.6, 2.2, -23.6, -17.8), 22.2, 23.3))
    # The pediments on the ends of the two wings, facing the square.
    for a in (-33.5, 32.2):
        q = part(box(a - 6.2, a + 6.2, -32.3, -26.5), 13.5, 18.0, 2.8, 'gabled')
        q[5] = 16.5
        p.append(q)

    # Its mark: the front on the square, two pedimented wings and the domed pavilion.
    mark = ['.....#.....',
            '....###....',
            '.#..###..#.',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the square, looking east-south-east.
    return {'o': [outer, corner], 'p': p, 'v': 106, 'g': mark}
