"""Museo di Castelvecchio, Verona (castle of Cangrande II della Scala, 1354 to 1376; museum by Carlo Scarpa, 1958 to 1974).

Plan: OpenStreetMap's outlines of the wings, towers and walls, checked against the straight-down aerial (Esri World
Imagery). No published heights were found: all are estimated from photographs on Wikimedia Commons, scaled by the mapped
width of the keep (about 9 m square): the great court with the gallery wing and the keep ("Castelvecchio courtyard and
tower, Verona - 2026-09-12.jpg", "Castelvecchio - cortile.jpg"), the river side from the north-east ("Castello Scaligero -
Verona.jpg") and the west side with the Reggia ("Castelvecchio and Ponte Scaligero across the Adige, Verona - 2026.jpg").
Keep about 30 m, towers 17 to 20 m, gallery wings 10 m to the eaves. The walls along the street and the moat were seen
only from above, so their heights are the weakest. Merlons are drawn as a plain parapet. The bridge, Ponte Scaligero, is
a public bridge and is left out. `along` runs north, `out` runs east, from the record's pin.
"""


def draw(h):
    s = h.site(0, 45.44, 10.987778)
    part = h.part
    p = []

    def tower(pts, eaves, top, over=1.09):
        # a brick tower under a low tiled roof that stands out over its walls
        ca, co = sum(q[0] for q in pts) / len(pts), sum(q[1] for q in pts) / len(pts)
        p.append(part(s.ring(pts), 0, eaves))
        p.append(part(s.ring([(ca + (a - ca) * over, co + (o - co) * over) for a, o in pts]), eaves, top, top - eaves - 0.3, 'pyramidal'))

    def wall(line, width, top):
        # a stretch of castle wall, one part to each straight run
        for (a0, o0), (a1, o1) in zip(line, line[1:]):
            d = ((a1 - a0) ** 2 + (o1 - o0) ** 2) ** 0.5
            x, y = -(o1 - o0) / d * width / 2, (a1 - a0) / d * width / 2
            p.append(part(s.ring([(a0 + x, o0 + y), (a1 + x, o1 + y), (a1 - x, o1 - y), (a0 - x, o0 - y)]), 0, top))

    def parapet(pts, thick, base, top):
        ca, co = sum(q[0] for q in pts) / len(pts), sum(q[1] for q in pts) / len(pts)
        r = sum(((a - ca) ** 2 + (o - co) ** 2) ** 0.5 for a, o in pts) / len(pts)
        f = 1 - thick * 1.4 / r
        p.append([[s.ring(pts), s.ring([(ca + (a - ca) * f, co + (o - co) * f) for a, o in pts])], base, top, 0, '', None, 0])

    # The gallery wings Scarpa made into the museum: along the river, and across the east end of the great court.
    p.append(part(s.ring([(-13.0, -30.0), (8.6, 18.0), (16.5, 32.5), (3.6, 34.8), (1.9, 31.1), (-21.0, -20.5)]), 0, 13.0, 3.0, 'gabled'))
    p.append(part(s.ring([(20.5, 38.5), (17.0, 46.0), (-15.4, 61.1), (-20.6, 54.9), (-24.9, 48.6), (3.9, 35.6), (12.0, 32.0)]), 0, 13.0, 3.0, 'gabled'))
    # The keep, in the middle of the castle at the head of the bridge, and the gate passage beside it.
    keep = [(-19.6, -37.5), (-20.7, -46.0), (-12.5, -46.6), (-11.4, -38.7)]
    p.append(part(s.ring(keep), 0, 28.4))
    top = [(-20.0, -36.9), (-21.2, -46.5), (-12.1, -47.2), (-10.8, -38.2)]
    p.append(part(s.ring(top), 27.6, 28.8))
    parapet(top, 0.7, 28.8, 30.6)
    p.append(part(s.ring([(-11.4, -38.7), (-10.3, -32.4), (-18.6, -30.7), (-19.6, -37.5)]), 0, 11.0))
    # The four towers of the great court: north-east on the river, south-east, the clock gate, south-west.
    tower([(18.7, 47.3), (15.7, 41.3), (24.1, 37.1), (27.8, 44.8)], 19.0, 21.0)
    tower([(-27.5, 59.4), (-18.7, 53.7), (-14.5, 63.1), (-22.6, 66.7)], 19.0, 21.0)
    tower([(-45.3, 34.3), (-38.4, 29.4), (-33.1, 37.0), (-39.9, 41.8)], 16.5, 18.4)
    tower([(-70.3, 6.5), (-76.8, -0.4), (-70.4, -7.2), (-64.0, 1.3)], 16.5, 18.4)
    # The walls between them along the street, and the old town wall that parts the two courts.
    p.append(part(s.ring([(-33.1, 37.0), (-35.4, 38.6), (-23.4, 56.7), (-20.6, 54.9)]), 0, 10.0))
    p.append(part(s.ring([(-38.4, 29.4), (-41.9, 31.9), (-64.0, 1.3), (-60.7, -1.9)]), 0, 7.0))
    wall([(-18.6, -31.5), (-43.6, -23.2), (-60.5, -16.5), (-68.0, -9.0)], 3.0, 11.0)
    # The Reggia, west of the keep: a crenellated range on the river, bent round the small court, with its corner tower.
    reggia = [(-25.0, -91.8), (-23.2, -66.0), (-18.2, -52.3), (-32.6, -49.5), (-42.2, -74.8), (-31.6, -81.3), (-31.7, -91.5)]
    p.append(part(s.ring(reggia), 0, 12.8))
    p.append([[s.ring(reggia), s.ring([(-26.2, -90.8), (-24.4, -66.4), (-19.8, -53.2), (-31.8, -50.9), (-40.5, -74.3), (-30.4, -80.6), (-30.5, -90.6)])],
              12.8, 14.4, 0, '', None, 0])
    p.append(part(s.ring([(-24.6, -66.6), (-20.4, -54.0), (-31.0, -51.8), (-37.0, -68.0)]), 12.8, 14.8, 2.0, 'gabled'))
    p.append(part(s.ring([(-18.2, -52.3), (-15.8, -46.2), (-20.7, -45.4), (-22.7, -50.6)]), 0, 11.0))
    tower([(-25.0, -91.8), (-25.3, -99.6), (-32.1, -99.3), (-31.7, -91.5)], 17.5, 19.2)
    # The Reggia's long wing to the street, the lower one beside it, the small tower and the block at the south gate.
    p.append(part(s.ring([(-37.6, -46.5), (-69.3, -34.3), (-73.6, -39.9), (-74.3, -41.9), (-40.6, -54.5)]), 0, 13.0, 2.6, 'gabled'))
    p.append(part(s.ring([(-69.3, -34.3), (-79.6, -27.6), (-83.5, -33.9), (-73.6, -39.9)]), 0, 11.0))
    p.append(part(s.ring([(-71.5, -17.3), (-76.7, -27.9), (-68.2, -33.3), (-49.5, -40.6), (-47.0, -28.3), (-57.6, -24.0)]), 0, 8.0))
    tower([(-79.6, -27.6), (-76.7, -27.9), (-74.3, -23.1), (-81.7, -19.1), (-84.3, -25.0)], 15.5, 17.2)
    p.append(part(s.ring([(-74.3, -3.1), (-81.7, -19.1), (-74.3, -23.1), (-67.8, -9.9)]), 0, 10.0))
    # The outer wall along the moat on the south-west.
    wall([(-32.5, -98.3), (-48.2, -79.4), (-92.0, -42.3)], 2.0, 8.0)
    wall([(-92.0, -42.3), (-83.5, -25.5)], 2.0, 8.0)
    o = [s.ring([(-26.1, -100.0), (-22.8, -66.2), (-15.8, -47.6), (-11.5, -48.1), (-10.4, -38.5), (-9.7, -30.4), (-8.9, -25.8),
                 (10.0, 17.6), (24.2, 36.7), (28.2, 45.0), (18.0, 48.5), (-14.5, 63.6), (-22.6, 67.2), (-43.0, 40.5), (-63.6, 12.0),
                 (-77.3, -0.4), (-93.5, -42.3), (-48.8, -80.4), (-33.0, -99.8)])]
    # Its mark: the keep over the crenellated wall, and a roofed tower to the left.
    mark = ['......#.#.#',
            '......#####',
            '......#####',
            '.###..#####',
            '#####.#####',
            '.###..#####',
            '.##########',
            '###########',
            '###########',
            '#.###.#####']
    # Seen from across the Adige, from the north-east bank.
    return {'o': o, 'p': p, 'v': 215, 'g': mark}
