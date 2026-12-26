"""LaM, Villeneuve-d'Ascq: Roland Simounet's brick museum of 1983 and Manuelle Gautrand's extension of 2010.

Simounet's building is a cluster of low brick boxes in two halves joined by the entrance link in front of a patio; its
galleries stand up in narrow raised bars. The extension runs low along the north side, bends round the east end and
spreads in concrete "fingers", one of them rising above the rest, each closed by a pierced screen.

Measured: the outline from OpenStreetMap; every height from IGN's open lidar surface model (LiDAR HD), half-metre cells;
the plan checked on the IGN aerial photograph, taken while the roofs were under repair. Seen in photographs, plan and
model view (Arch2O's page on the extension): the park side of both buildings, the fingers from the south and the east.
Estimated: the folded concrete roofs of the extension, drawn as level pieces at their middle height, and the room at the
south-west corner, which is on the plan but missing from the lidar and is given its neighbour's height.

The frame is plain: `along` is metres east and `out` metres south of the pin.
"""


def draw(h):
    s = h.site(90, 50.6374, 3.1503)
    part, ring = h.part, s.ring
    p = []

    def box(top, *b):
        p.append(part(s.box(*b), 0, top))

    def shell(top, *pts):
        p.append(part(ring(pts), 0, top))

    # The west half: offices, library and workshops.
    p.append(part(ring([(-55.2, -46.4), (-30, -46.4), (-30, -22), (-33, -22), (-33, -15), (-39, -15), (-39, -5.6), (-55.6, -5.6), (-55.5, -15.1), (-52.6, -15.1),
                        (-52.6, -18.7), (-55.5, -18.7)]), 0, 4.4))
    box(6.0, -48.5, -25, -39, -22.5)
    box(6.2, -28.7, -12.6, -54, -35)
    p.append(part(ring([(-25, -35.4), (-16.5, -35.4), (-16.5, -20), (-8.6, -20), (-8.6, -6.8), (-16.5, -6.8), (-16.5, -3.5), (-24.5, -3.5),
                        (-24.5, 4), (-33, 4), (-33, -5), (-40, -5), (-40, -15), (-33, -15), (-33, -23), (-25, -23)]), 0, 7.7))
    box(7.0, -16.5, -8.4, -35.4, -20)
    box(6.0, -40, -33, -5, 1)
    p.append(part(ring([(-37.5, 1), (-33, 1), (-33, 4), (-24, 4), (-24, -3.5), (-16.5, -3.5), (-16.5, -6.8), (-8.7, -6.8), (-8.7, 3.8),
                        (-16.6, 3.8), (-16.6, 0.5), (-21.1, 0.5), (-21.2, 11.2), (-37.5, 11.2)]), 0, 4.6))
    box(4.6, -47.2, -37.5, 2.1, 11)
    for b, top in (((-27.2, -24.2, -20.5, -14.3), 10.4), ((-38.4, -36, -15, -11.5), 9.8), ((-33, -27.5, -4.7, 1.2), 10.6)):
        p.append(part(s.box(*b), 4.4, top))
    # The entrance link, with the patio behind it.
    p.append(part(ring([(-8.6, -22.5), (-5.2, -22.5), (-5.2, -19.5), (-1, -19.5), (-1, -14.6), (25, -14.6), (25, -4), (17.7, -4), (17.7, -6.8),
                        (-8.6, -6.8)]), 0, 3.8))
    # The east half: the galleries.
    box(4.2, 19, 25, -38, -26)
    box(6.7, 14, 26, -27, -14.6)
    box(8.2, 25.5, 38, -35, -22.5)
    box(6.2, 38, 41, -35, -22.5)
    box(6.0, 25.5, 33, -22.5, -4)
    box(6.4, 33, 56, -28.5, -3.5)
    box(9.0, 40.5, 58, -22.5, -19.6)
    box(8.8, 32.8, 40.4, -19.2, -16.5)
    box(9.0, 32.8, 53.2, -14, -11)
    box(9.0, 32.8, 53.2, -10.4, -8)
    box(9.0, 32.8, 40.4, -7, -3.8)
    box(8.8, 53.2, 56, -27, -14)
    # Their saw-toothed glass roofs, three lines each.
    for o in (-40.5, -36.5, -32.5):
        p.append(part(s.box(42, 53, o - 1.5, o + 1.5), 0, 8.0, 1.6, 'gabled'))
    for o in (-35.5, -31.5):
        p.append(part(s.box(54.5, 64, o - 1.5, o + 1.5), 0, 8.4, 1.6, 'gabled'))
    box(6.6, 41, 65, -42, -28)
    # The large hall, and the low rooms and lantern in the corner south of it.
    box(8.1, 56, 82.4, -26.8, -14.3)
    box(7.2, 64, 80, -38, -26.8)
    box(4.7, 53.2, 73, -14.3, -2.7)
    box(4.7, 69.5, 82, -14.3, -10.3)
    p.append(part(s.box(56, 64, -10.8, -8), 4.7, 7.5))
    # The rooms toward the park, brick bars round lower roofs.
    p.append(part(ring([(17.7, -4), (62, -4), (62, 4.8), (64.8, 4.8), (64.8, 17), (37.7, 17), (37.7, 12.2), (25.4, 12.2), (25.4, 8.6),
                        (17.7, 8.6)]), 0, 5.6))
    box(4.1, 41.2, 53.7, 17, 19.9)
    box(7.0, 45.5, 56, -3.5, 13.5)
    for b, top in (((17.8, 20.3, -4, 8.5), 7.2), ((23, 28, -4, 4), 7.9), ((28, 40.4, -4, -1), 8.2), ((28, 32.5, 4.8, 12), 8.0), ((35, 40.4, -1, 17), 8.3),
                   ((42.4, 45.5, -3.5, 17), 8.4), ((53, 61.5, -4, -1), 8.4), ((52.5, 61, 2, 4.6), 8.0), ((53, 56, 13, 17), 8.3), ((61.2, 64.7, 5, 17), 8.4)):
        box(top, *b)

    # The extension: the corridor along the patio, the long back range against the north boundary.
    shell(4.6, (-12.5, -46.3), (-10.7, -49.1), (-6.3, -49.9), (41, -49.6), (41, -36), (20, -36), (18, -38), (-1.8, -39.8), (-12.9, -38.7))
    shell(5.6, (7.2, -51), (30, -50), (30, -46.5), (41, -44), (60, -42), (88, -34), (97.4, -35.5), (31, -59.3), (19.6, -59.1), (7.2, -57.5))
    shell(7.2, (7.2, -57.5), (19.6, -59.1), (29, -59.2), (22, -51), (7.2, -51.2))
    shell(6.4, (41, -45.5), (56, -46), (86, -37), (80, -34), (64, -38), (41, -42))
    # The fingers, from the hall round to the east; between two of them a small court is left open.
    shell(8.3, (68, -38), (77, -39), (84, -34.5), (88, -27), (88, -11), (85.5, -3), (82.4, -3), (81.4, -10), (82.4, -14.3), (82.4, -26.8), (78, -33))
    shell(5.8, (82.4, -3), (86, -3), (90.8, 1.5), (91.7, 4.8), (90, 9), (81.2, 11.7), (79.7, 6.9), (84.2, 4.1))
    shell(6.7, (84, -36), (90, -33), (92.5, -26), (92.5, -14), (97, -12.5), (102, -3.5), (100.6, -1.1), (102.4, 6.9), (94.5, 9.7), (92.6, 3.5),
          (90.8, 1.5), (85.5, -3), (88, -11), (88, -27))
    shell(5.8, (90, -36.5), (97.4, -35.5), (99, -29), (96, -20), (97, -12.5), (92.5, -14), (92.5, -26), (88, -34))
    shell(7.9, (96, -31), (99, -30), (102, -21), (109.6, -13.5), (109.6, -8.5), (103, -8.5), (102.7, -11), (98.5, -14.5), (96, -20))
    shell(10.3, (102.5, -8.5), (109.6, -8.5), (109.6, -2), (106, 1.4), (102.4, -1))
    shell(5.2, (103, 0), (109.4, -1.6), (111, 0.9), (112.4, 5.9), (105.3, 8))
    shell(5.7, (97.4, -35.5), (106.4, -25.2), (108.7, -18.3), (114.3, -16.1), (117.5, -11.3), (118.8, -6.6), (114.3, -3.2), (109.6, -10),
          (109.6, -13.5), (102, -21), (99, -30))

    outer = ring([(-55.2, -46.4), (-28.7, -46.4), (-28.7, -54), (-12.6, -54), (-12.6, -46.3), (-10.7, -49.1), (-6.3, -49.9), (7.2, -50), (7.2, -57.5),
                  (19.6, -59.1), (31, -59.3), (97.4, -35.5), (106.4, -25.2), (108.7, -18.3), (114.3, -16.1), (117.5, -11.3), (118.8, -6.6),
                  (114.3, -3.2), (111.1, -7.5), (109.3, -1.4), (112.4, 5.9), (105.3, 8), (103, 0), (100.6, -1.1), (102.4, 6.9), (94.5, 9.7),
                  (92.6, 3.5), (90.8, 1.5), (91.7, 4.8), (90, 9), (81.2, 11.7), (79.7, 6.9), (84.2, 4.1), (81.4, -10), (73, -10.3), (73, -2.7),
                  (62, -2.7), (62, 4.8), (64.8, 4.8), (64.8, 17), (53.7, 17), (53.7, 19.9), (41.2, 19.9), (41.2, 17), (37.7, 17), (37.7, 12.2),
                  (25.4, 12.2), (25.4, 8.6), (17.7, 8.6), (17.7, -6.8), (-8.6, -6.8), (-8.7, 3.8), (-16.6, 3.8), (-16.6, 0.5), (-21.1, 0.5),
                  (-21.2, 11.2), (-47.2, 11), (-47.2, 2.1), (-40, 2.1), (-40, -5.6), (-55.6, -5.6)])
    patio = ring([(-12.9, -38.7), (-1.8, -39.8), (19, -38), (19, -27), (14, -27), (14, -14.6), (-1, -14.6), (-1, -19.5), (-5.2, -19.5), (-5.2, -22.5), (-8.4, -22.5),
                  (-8.4, -34.9), (-12.9, -34.9)])
    # Its mark: the brick boxes on the left, the pierced screens of the fingers on the right.
    mark = ['........##.',
            '.##.....##.',
            '.##.##.####',
            '######.#.##',
            '######.##.#',
            '##.###.#.##',
            '######.####']
    # From the park, looking north-north-west: the fingers nearest.
    return {'o': [outer, patio], 'p': p, 'v': 335, 'g': mark}
