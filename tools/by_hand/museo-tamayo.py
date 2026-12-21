"""Museo Tamayo Arte Contemporáneo, Paseo de la Reforma 51, Bosque de Chapultepec, Mexico City
(Teodoro González de León and Abraham Zabludovsky, 1979-1981; enlarged by about 30% by González de León, 2011-2012).

From OpenStreetMap's footprint (way 55213083, "Museo Rufino Tamayo", Q3330551), which fits the building in Esri World
Imagery, and from that imagery for the plan of the roofs: long parallel concrete bars on the west and east, cut by a
diagonal hall that runs from the north-west to the south-east under four stepped skylights, a large block projecting
north on the north-east, a lower block on the south, and a corner cut off on the south-west where the entrance faces
the paved plaza. Photographs: the entrance from the plaza (Wikimedia Commons, "Museo Rufino Tamayo - Mexico 2024.jpg":
broad stairs, a long cantilevered band over the recessed glazed entrance, blind blocks stepping up behind) and the
north side ("MUSEO TAMAYO - ARQUITECTURA.jpg": grassed banks up to a low wall, the bars stepping up to the middle).
Published: the 4,584 m2 built area and the stepped, pyramidal form rising to the centre. No heights are published:
every height here is estimated from the photographs (wall about 4 to 7 m on the edges, 16 m at the top of the hall).
`along` runs east, about 9 degrees south of east, with the north front; `out` runs south, square to it, from the pin.
"""


def draw(h):
    s = h.site(99, 19.425802, -99.18171)
    part = h.part
    p = []
    R = s.ring
    # The diagonal hall: one body under the four stepped skylight bands, each band a step lower to the south-west.
    hull = [(-13.8, -24.0), (-10.2, -25.0), (7.2, -5.4), (7.3, 1.2), (6.7, 9.4), (6.6, 14.6), (3.4, 15.6),
            (-14.1, -2.1), (-16.6, -8.8), (-15.5, -16.6)]
    p.append(part(R(hull), 0, 11.5))
    strips = [((-13.8, -24.0), (-10.2, -25.0), (7.2, -5.4), (4.1, -4.0)),
              ((-15.5, -16.6), (-12.7, -17.0), (7.3, 1.2), (4.2, 2.6)),
              ((-16.6, -8.8), (-13.8, -9.2), (6.7, 9.4), (3.5, 10.4)),
              ((-14.1, -2.1), (-10.9, -2.6), (6.6, 14.6), (3.4, 15.6))]
    nx, no = 0.74, -0.67            # square to the hall, towards its north-east side
    for i, (a, b, c, d) in enumerate(strips):
        w0, w1 = 2.0, 2.6           # widen each skylight band to the step it crowns
        ring = [(a[0] - nx * w0, a[1] - no * w0), (b[0] + nx * w1, b[1] + no * w1),
                (c[0] + nx * w1, c[1] + no * w1), (d[0] - nx * w0, d[1] - no * w0)]
        top = 16.0 - 1.3 * i
        p.append(part(R(ring), 11.5, top))
        p.append(part(R([a, b, c, d]), top, top + 0.8))       # the skylight's upstand
    # West bars, stepping up from the north front towards the middle.
    for o0, o1, top in ((-25.0, -18.0, 7.0), (-18.0, -11.0, 9.0), (-11.0, -3.0, 10.5), (-3.0, 3.0, 12.0)):
        p.append(part(s.box(-38.0, -13.0, o0, o1), 0, top))
    # The south-west block that carries the name, beside the entrance.
    p.append(part(s.box(-38.0, -16.4, 3.0, 12.1), 0, 10.0))
    # The north-east block, projecting north, and the roofs between it and the hall.
    p.append(part(s.box(12.0, 38.0, -32.5, -5.0), 0, 12.0))
    p.append(part(R([(-10.2, -25.0), (12.0, -25.0), (12.0, -5.0), (7.2, -5.4)]), 0, 10.0))
    # East bars, stepping down to the south.
    p.append(part(s.box(5.0, 30.5, -5.0, 1.5), 0, 13.0))
    p.append(part(s.box(5.0, 32.0, 1.5, 8.5), 0, 11.0))
    p.append(part(s.box(30.0, 38.2, -5.0, 9.0), 0, 9.5))
    p.append(part(R([(38.1, 3.6), (41.5, 6.9), (45.8, 11.0), (44.0, 12.8), (40.7, 16.3), (37.0, 17.5), (37.0, 9.0)]), 0, 5.0))
    p.append(part(s.box(5.0, 37.0, 8.5, 17.5), 0, 9.0))
    # The low south block.
    p.append(part(R([(5.0, 17.5), (40.6, 17.5), (40.6, 26.9), (37.9, 26.9), (37.9, 34.8), (5.0, 34.6)]), 0, 7.0))
    # The entrance: glazed hall set back under the long cantilevered band, and the broad stairs to the plaza.
    ux, uo = -0.725, 0.689           # out of the cut corner, towards the plaza
    corner = [(-16.4, 12.3), (4.7, 34.5)]
    back = [(-13.1, 9.2), (5.0, 28.3)]   # 4.5 m in from the cut corner, as far as the south block
    p.append(part(R([(-16.4, 3.0), (-11.0, 2.5), (3.4, 15.6), (5.0, 17.5), back[1], back[0], (-16.4, 9.2)]), 0, 9.0))
    p.append(part(R([corner[0], corner[1], (5.0, 34.5), back[1], back[0], (-16.4, 9.2)]), 5.6, 9.0))
    steps = [(a + ux * 6.0, o + uo * 6.0) for a, o in corner]
    p.append(part(R([corner[0], corner[1], steps[1], steps[0]]), 0, 0.6))
    p.append(part(R([corner[0], corner[1], ((corner[1][0] + steps[1][0]) / 2, (corner[1][1] + steps[1][1]) / 2),
                     ((corner[0][0] + steps[0][0]) / 2, (corner[0][1] + steps[0][1]) / 2)]), 0.6, 1.2))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[-99.1814057, 19.4254402], [-99.1813934, 19.4255099], [-99.1813684, 19.4255059], [-99.1813516, 19.4256006],
         [-99.1813153, 19.4256262], [-99.181296, 19.4256398], [-99.1813299, 19.4256825], [-99.1813568, 19.4257165],
         [-99.1813082, 19.425991], [-99.1813002, 19.426036], [-99.1813261, 19.42604], [-99.1815493, 19.4260752],
         [-99.181562, 19.4260037], [-99.1820297, 19.4260775], [-99.1820655, 19.425876], [-99.1820692, 19.4258548],
         [-99.1820881, 19.4257484], [-99.1818825, 19.425716], [-99.1818027, 19.4256065], [-99.1817172, 19.4254894],
         [-99.1815505, 19.4254631], [-99.1815372, 19.425461], [-99.1814307, 19.4254441], [-99.1814057, 19.4254402]]
    # Its mark: the entrance front, blind blocks stepping up, the band over the dark entrance, the stairs.
    mark = ['.....###...',
            '...######..',
            '...######..',
            '##########.',
            '###########',
            '###########',
            '####.......',
            '####.......',
            '###########']
    # Seen from the plaza on the south-west, looking north-east at the entrance.
    return {'o': [o], 'p': p, 'v': 54, 'g': mark}
