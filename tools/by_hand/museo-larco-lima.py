"""Museo Larco, Avenida Simon Bolivar 1515, Pueblo Libre, Lima: the collection of Rafael Larco Hoyle (founded 1926 at
Chiclin, moved to Lima in 1958), in an 18th-century viceregal mansion that stands on a pre-Columbian pyramid, said to
date from the 7th century.

The mansion is one storey of white walls with a flat parapet, standing on the pyramid's platform, which shows as a white
retaining wall a few metres high above the lawn in front; the entrance front faces north-north-east over that lawn, with
a raised portal crowned by a curved pediment and a flagpole. A ramp climbs from the gate on the avenue along the west
side of the garden to the terrace. Behind the courtyard the south-west half is one large grey roof.

Sources: OpenStreetMap (the API, December 2026: the mansion "Museo Larco", way 387071625, Wikidata Q1954240; the paved
terrace and ramp around it, way 454554135; the garden buildings to the north-east and the canopies at the gate and along
the lawn), an Esri World Imagery aerial (mapped outlines sit on the roofs to a metre or two), and the Wikimedia Commons
photographs "Fachada Museo Larco en baja.JPG", "Larco museum exterior 3.jpg" and "MuseumLarcoGarden.jpg" (the entrance
front and portal from the garden). No dimensions are published. Plan positions come from the mapped outlines; the
courtyard (about 9 m square) is placed from the aerial. Estimated from the photographs: the platform 3 m above the lawn,
the mansion's parapet 5 m above the platform (8 m), the portal 10 m with its pediment, the ramp at 2 m and 1 m, the
north-east garden building 4.5 m, the east range 3.5 m, the canopies at about 3 m.

`along` runs east-south-east (bearing 104), with the entrance front; `out` runs south-south-west, into the house, so the
entrance front is at out = -19, the courtyard at out = -13 to -4 and the back of the house at out = 20. The garden lies
at out = -28 to -60. The pin stands on the mansion.
"""

PLAT = 3.0     # the pyramid's platform, above the lawn
WALL = 8.0     # the mansion's parapet, from the lawn
PORTAL = 10.0  # the portal's crest


def draw(h):
    s = h.site(104)
    en = h.site(0)          # for the mapped garden buildings, given as metres east, north of the pin
    def EN(pts):
        return en.ring([(n, e) for e, n in pts])
    P = h.part
    p = []
    # the mansion, in wings round its courtyard (along -3.5..5.5, out -13..-4)
    for a0, a1, o0, o1 in [(-21.1, -3.5, -19.0, 3.1), (-22.8, -3.5, 3.1, 20.7),     # west range
                           (-3.5, 5.5, -19.0, -13.0),                                 # entrance range
                           (-3.5, 0.7, -4.0, 20.7), (0.7, 5.5, -4.0, 19.8),           # back of the court
                           (5.5, 15.7, -18.9, 19.8), (15.7, 20.7, -18.8, 13.8),       # east range
                           (20.6, 24.7, -5.6, 13.9)]:
        p.append(P(s.box(a0, a1, o0, o1), 0, WALL))
    # the portal on the entrance front, with its curved pediment
    p.append(P(s.box(-0.5, 5.5, -19.8, -18.0), 0, PORTAL - 1.2))
    p.append(P(s.box(0.5, 4.5, -19.8, -18.4), PORTAL - 1.2, PORTAL, 1.2, 'round'))
    # the pyramid's platform: the terrace in front of and west of the house, and its arm east of the lawn
    p.append(P(s.ring([(-30.1, 20.7), (-22.8, 20.6), (-22.7, 3.1), (-21.2, 3.1), (-21.1, -19.0), (2.6, -18.9),
                       (16.6, -18.8), (16.6, -24.9), (16.1, -50.7), (11.3, -50.5), (11.5, -34.7), (7.4, -30.5),
                       (3.8, -28.4), (1.2, -27.9), (-3.3, -28.1), (-10.0, -28.7), (-13.2, -30.5), (-16.9, -33.6),
                       (-19.9, -37.2), (-21.2, -39.3), (-28.4, -39.3), (-28.1, -27.1), (-32.8, -26.9),
                       (-31.0, 5.1)]), 0, PLAT))
    # the ramp up from the gate on the avenue, along the west side of the garden
    p.append(P(s.ring([(-21.2, -39.3), (-22.0, -41.1), (-23.0, -47.6), (-23.3, -54.0), (-27.4, -54.0),
                       (-26.9, -39.3)]), 0, 2.0))
    p.append(P(s.ring([(-23.3, -54.0), (-23.6, -59.1), (-23.7, -68.1), (-27.9, -68.0), (-27.4, -54.0)]), 0, 1.0))
    # garden buildings: the block north-east of the lawn, the range along its east side, the lodge at the gate
    p.append(P(EN([(7.5, 49.9), (23.2, 46.3), (27.9, 45.3), (29.8, 44.8), (32.7, 57.8), (39.2, 56.3), (36.2, 43.3),
                   (35.1, 38.7), (44.2, 36.6), (51.0, 66.1), (13.1, 74.8), (11.5, 67.9)]), 0, 4.5))
    p.append(P(EN([(27.9, 45.3), (29.8, 44.8), (36.2, 43.3), (34.7, 36.8), (30.4, 18.3), (22.1, 20.2)]), 0, 3.5))
    p.append(P(EN([(1.9, 76.3), (12.9, 73.9), (11.5, 67.9), (0.6, 70.3)]), 0, 3.5))
    # canopies: at the gate, and the covered walk along the north side of the lawn
    p.append(P(EN([(0.6, 70.3), (-10.6, 72.7), (-9.3, 78.7), (1.9, 76.3)]), 2.6, 3.0))
    p.append(P(EN([(-8.6, 63.1), (-6.5, 71.8), (0.6, 70.3), (11.5, 67.9), (7.5, 49.9), (23.2, 46.3), (21.7, 40.0),
                   (8.8, 43.4), (5.2, 44.9), (3.0, 47.7), (3.2, 52.2), (5.2, 59.6)]), 2.6, 3.0))
    o = [s.ring([(-30.1, 20.7), (-22.8, 20.6), (0.7, 20.7), (0.8, 19.7), (15.7, 19.8), (15.6, 13.7), (24.6, 13.9),
                 (24.7, -5.6), (20.6, -5.7), (20.7, -18.8), (16.6, -18.8), (16.1, -50.7), (11.3, -50.5),
                 (11.5, -34.7), (7.4, -30.5), (1.2, -27.9), (-10.0, -28.7), (-16.9, -33.6), (-22.0, -41.1),
                 (-23.0, -47.6), (-23.7, -68.1), (-27.9, -68.0), (-26.9, -39.3), (-28.4, -39.3), (-28.1, -27.1),
                 (-32.8, -26.9), (-31.0, 5.1)])]
    g = ['.....#.....',
         '.....#.....',
         '....###....',
         '...#...#...',
         '###########',
         '#...#.#...#',
         '#...#.#...#',
         '###########',
         '#.........#',
         '###########']
    return {'o': o, 'p': p, 'v': 194, 'g': g}
