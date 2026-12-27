"""Stift Goettweig, the Benedictine abbey on its hill south of Krems: the unfinished baroque square with its round corner towers,
the church with two flat-topped towers in the middle, and the imperial wing (the museum) at the north-west.

Plan and heights are measured from Austria's open lidar (BEV surface and terrain models, 1 m cells, 15 Sept 2024) with
OpenStreetMap's outline; the shapes are checked against an aerial photograph from the south-west, one of the east front, one
of the church front and the abbey's own drone picture from the north-west. Level 0 is the church court, 422 m above the sea.
From there: the tall pavilions 24 to 26 m, the plain wings 17 to 19, church roof 31, church towers 38, corner domes 38.
The lanterns on the three corner towers are too thin for the lidar; their 45 m is an estimate. Outside the walls the ground
is 5 to 10 m lower; the map is flat, so that foot is left out, with the restaurant terrace on the north side.
`along` runs east (bearing 90), `out` runs south.
"""


def draw(h):
    s = h.site(90, 48.3667, 15.6123)
    b, part, ring = s.box, h.part, s.ring
    p = []

    def wing(r, eave, top, shape='hipped'):
        r = b(*r) if isinstance(r, tuple) else ring(r)
        p.append(part(r, 0, top, top - eave, shape))

    # The imperial wing: the tall slanting pavilion by the north-west tower, then the lower range to the court's corner.
    wing([(-49.0, -56.0), (-38.0, -52.0), (-31.5, -44.9), (-44.1, -30.8), (-49.4, -25.0), (-49.3, -17.8), (-63.8, -17.6), (-64.1, -38.2)], 19, 26)
    wing((-42.0, 7.0, -60.8, -44.7), 12.5, 17.5)
    # North side: the tall middle with its gable to the Danube, the lower range east of it.
    wing((6.3, 50.8, -61.7, -44.2), 19.5, 25)
    p.append(part(b(20.0, 37.0, -61.9, -56.0), 0, 24.5, 3.5, 'gabled'))
    wing((50.8, 101.3, -58.8, -44.0), 12, 17)
    # West side of the north court, up to the church.
    wing((5.9, 22.9, -44.5, -2.2), 12.5, 19)
    # East front: two lower ranges and the taller middle.
    wing((86.8, 101.3, -58.0, -8.3), 12, 17.5)
    wing((86.6, 105.4, -8.3, 39.3), 19, 25)
    wing((86.7, 100.0, 39.3, 88.0), 12, 19)
    # South side: the tall range at the gate, the lower one to the south-east tower.
    wing((4.9, 50.2, 72.6, 89.8), 19.5, 25)
    wing((50.2, 100.0, 73.0, 88.0), 12, 17)
    # The three round corner towers.
    for a, o in ((-44.0, -57.8), (100.0, -56.0), (98.9, 86.8)):
        p.append(part(s.circle(a, o, 5.4, 20), 0, 29.0))
        p.append(part(s.circle(a, o, 6.0, 20), 29.0, 38.5, 9.0, 'onion'))
        p.append(part(s.circle(a, o, 1.3, 12), 37.5, 41.0))
        p.append(part(s.circle(a, o, 1.6, 12), 41.0, 45.0, 4.0, 'onion'))
    # The church: the nave with its low aisles, the taller choir with its chapels, the sacristy to the east wing.
    p.append(part(b(9.0, 47.3, -2.2, 7.0), 0, 13.5))
    p.append(part(b(9.0, 43.5, 19.0, 24.6), 0, 14.5))
    p.append(part(b(9.0, 44.0, 6.0, 20.0), 0, 31.0, 10.0, 'gabled'))
    p.append(part(ring([(43.5, 6.0), (62.0, 6.0), (70.0, 10.2), (70.0, 17.2), (62.0, 21.0), (43.5, 21.0)]), 0, 31.0, 7.0, 'hipped'))
    p.append(part(b(47.3, 56.8, 0.7, 6.5), 0, 13.0))
    p.append(part(b(43.5, 57.0, 20.0, 31.5), 0, 21.0, 5.0, 'hipped'))
    p.append(part(ring([(70.1, 10.2), (73.3, 7.1), (87.0, 7.2), (87.0, 21.0), (73.2, 20.7), (70.1, 17.2)]), 0, 21.0, 4.0, 'hipped'))
    # Its front: the columned porch between the two towers, under their low curved caps.
    p.append(part(b(3.9, 10.0, 6.0, 22.0), 0, 13.3))
    for o0 in (-2.4, 21.8):
        p.append(part(b(3.9, 13.6, o0, o0 + 8.4), 0, 24.0))
        p.append(part(b(4.4, 13.1, o0 + 0.5, o0 + 7.9), 24.0, 35.0))
        p.append(part(b(3.9, 13.6, o0, o0 + 8.4), 35.0, 36.0))
        p.append(part(b(5.2, 12.3, o0 + 1.2, o0 + 7.2), 36.0, 38.0, 2.0, 'dome'))
    # West of the court: the low curved range of the retreat house.
    p.append(part(ring([(-113.1, -3.4), (-114.8, 2.1), (-114.9, 27.0), (-104.3, 27.0), (-104.2, 4.1), (-102.1, -7.7), (-96.0, -16.7), (-90.2, -19.9), (-81.5, -21.4),
                        (-82.2, -47.6), (-64.4, -48.0), (-64.6, -56.0), (-95.7, -58.7), (-95.2, -41.7), (-92.2, -41.7), (-91.8, -28.7), (-101.6, -24.0), (-107.6, -17.6)]), 0, 4.5))
    wing((-114.6, -104.5, 2.1, 27.0), 4.5, 7.5)
    # South-west: the small round-ended chapel, and the old castle by the gate with its two round towers.
    p.append(part(ring([(-79.5, 47.5), (-72.8, 46.2), (-68.4, 50.2), (-71.0, 55.0), (-77.8, 56.3)]), 0, 14.5, 5.0, 'hipped'))
    p.append(part(b(-26.0, -16.0, 74.5, 99.0), 0, 10.0))
    wing([(-18.3, 77.1), (-7.8, 76.1), (-6.2, 93.4), (-11.0, 96.4), (-17.0, 96.5)], 11.5, 19)
    p.append(part(s.circle(-25.2, 76.0, 4.5, 16), 0, 11.0, 3.0, 'cone'))
    p.append(part(s.circle(-21.3, 102.5, 4.2, 16), 0, 11.5, 3.0, 'cone'))
    # The farm building of 1917, down the slope.
    wing([(-104.2, 60.2), (-93.4, 58.1), (-87.5, 87.0), (-99.2, 90.0)], 10.5, 16)
    wing([(-99.0, 84.0), (-70.6, 75.6), (-61.0, 77.5), (-60.0, 88.7), (-69.0, 90.0), (-98.3, 97.0)], 8.5, 13)
    wing([(-71.6, 71.4), (-47.1, 65.4), (-45.4, 72.4), (-70.6, 78.5)], 5, 9)

    outline = [ring([(-48.8, -60.0), (-41.4, -62.7), (-39.5, -60.5), (6.5, -62.0), (50.9, -61.3), (72.5, -58.6), (95.1, -58.2), (102.0, -60.5), (104.8, -53.5), (101.4, -50.1),
                     (101.3, -8.3), (105.5, -8.2), (105.3, 39.3), (100.2, 39.2), (99.4, 81.6), (103.9, 87.0), (97.7, 92.9), (91.9, 87.9), (50.0, 89.8), (4.9, 89.8),
                     (4.9, 72.6), (86.7, 73.3), (86.6, 21.0), (57.3, 20.7), (56.9, 31.6), (43.5, 31.5), (43.5, 24.5), (13.5, 24.5), (13.4, 30.2), (3.9, 30.1), (3.9, -2.3),
                     (5.8, -2.3), (6.2, -44.5), (-31.5, -44.9), (-49.4, -25.0), (-49.3, -17.8), (-63.8, -17.6), (-64.1, -38.2), (-48.8, -55.1)]),
               ring([(-113.1, -3.4), (-114.9, 27.0), (-104.3, 27.0), (-104.2, 4.1), (-102.1, -7.7), (-96.0, -16.7), (-81.5, -21.4), (-82.2, -47.6), (-64.4, -48.0),
                     (-64.6, -56.0), (-95.7, -58.7), (-91.8, -28.7), (-101.6, -24.0), (-107.6, -17.6)]),
               ring([(-29.8, 75.7), (-25.2, 71.4), (-18.3, 77.1), (-7.8, 76.1), (-6.2, 93.4), (-15.2, 96.5), (-17.7, 104.6), (-21.3, 106.7), (-25.4, 102.5), (-26.0, 80.0)]),
               ring([(-104.2, 60.2), (-93.4, 58.1), (-88.8, 81.1), (-71.6, 71.4), (-47.1, 65.4), (-45.4, 72.4), (-62.0, 76.5), (-60.0, 88.7), (-98.3, 105.3)])]
    # From the west: the two square church towers over the porch, a corner tower at each end.
    mark = ['...##.##...',
            '#..##.##..#',
            '#..#...#..#',
            '#..##.##..#',
            '#..#####..#',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '###.#.#.###']
    return {'o': outline, 'p': p, 'v': 60, 'g': mark}
