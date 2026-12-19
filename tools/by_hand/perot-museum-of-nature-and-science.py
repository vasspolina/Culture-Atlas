"""Perot Museum of Nature and Science, 2201 North Field Street, Dallas (Morphosis, Thom Mayne; opened December 2012).

A concrete cube that floats over a landscaped plinth, with a glass tube holding the escalator run diagonally down its
south-east face and out past the east corner, where the cube is cut open by a glazed atrium and a stair tower. Sources:
Wikipedia and Dezeen (a cube over a plinth whose roof is an acre of rock and native grasses; a 54 ft escalator in a
150 ft (46 m) glass casing); the 2009 press release (170 ft, about 14 storeys, so 52 m); OpenStreetMap's footprint of
the plinth and of the cube (47.6 by 45.4 m, mapped at 44 m); Wikimedia Commons photographs: from the south-east across
Woodall Rodgers Freeway (the tube square on), from North Field Street (the tube over the plinth front), the entry plaza
under the tube, the west side from the car park (the glazed, recessed ground floor), and from Reunion Tower (the plinth's
roof falling to the east). Published: the cube's top (taken at 51 m, the stair tower to 52 m) and the casing's length.
Estimated from the square-on photograph, scaled by the mapped width of the face: the tube's ends (from along 22 m, its
underside 13 m above the ground, to along 54 m, 6.5 m past the corner, its top at 35 m), its 7 m section, the corner cut
and the atrium's 36 m. The plinth's heights (14 m by the cube, 11 m and 6 m towards the east tip) are from the
photographs; OpenStreetMap gives one height, 14 m. `along` runs up the south-east face from the cube's south corner
(0) to its east corner (47.6); `out` runs square to it, south-east towards the plaza and the freeway; the cube fills
out = -45.4 to 0. The pin (along 39, out -8.5) is inside the cube.
"""


def draw(h):
    s = h.site(33, 32.786592, -96.806563)
    part = h.part
    p = []
    # The plinth, as OpenStreetMap outlines it, in this frame: it wraps the entry plaza (along 0 to 30, out 0 to 35)
    # on the east and south, and runs out north-east to the Field Street front.
    plinth = [(-0.3, 28.5), (6.1, 35.0), (9.3, 35.6), (13.3, 35.0), (25.2, 27.2), (28.5, 24.0), (30.5, 20.8),
              (30.6, 18.1), (27.7, 11.7), (20.6, 0.0), (0.0, 0.0), (0.0, -45.3), (47.6, -45.4), (47.6, -36.6),
              (60.7, -36.7), (65.8, -35.5), (69.7, -35.6), (85.0, -40.7), (87.5, -37.2), (75.0, -23.2), (72.7, -19.7),
              (72.2, -15.2), (72.0, -5.5), (68.7, 4.5), (66.5, 17.8), (63.7, 25.6), (62.3, 31.5), (59.1, 49.5),
              (41.8, 41.5), (28.8, 41.7), (9.5, 43.3), (8.3, 42.9), (-1.3, 34.1)]
    o = s.ring(plinth)
    p.append(part(o, 0, 6.0))
    # Its roof rises from the east tip towards the cube in two steps.
    p.append(part(s.ring(plinth[:9] + [(20.6, 0.0), (47.6, 0.0), (47.6, -36.6)] + plinth[14:27] + [(54.0, 40.0)]
                         + plinth[28:]), 6.0, 11.0))
    p.append(part(s.ring([(20.6, 0.0), (27.7, 11.7), (42.0, 17.0), (60.0, 14.0), (68.7, 4.5), (72.0, -5.5),
                          (72.2, -15.2), (72.7, -19.7), (66.0, -36.0), (47.6, -36.6), (47.6, 0.0)]), 11.0, 14.0))
    # The cube: a glazed ground floor set back under it, then the concrete box to 51 m, its east corner cut away.
    p.append(part(s.box(1.5, 46.1, -43.9, -1.5), 0, 5.0))
    p.append(part(s.ring([(0, 0), (38.0, 0), (47.6, -10.0), (47.6, -45.4), (0, -45.4)]), 5.0, 51.0))
    # In the cut: the glass atrium, and the concrete stair tower standing in its corner.
    p.append(part(s.ring([(37.0, -1.0), (46.6, -1.0), (46.6, -11.0)]), 14.0, 36.0))
    p.append(part(s.box(42.5, 47.0, -10.5, -6.0), 14.0, 52.0))
    # The escalator's glass tube: 7 m deep and 7 m high, laid against the face, rising from its middle to past the
    # east corner, in eight steps.
    n, a0, a1, z0, z1 = 8, 22.0, 54.0, 13.0, 28.0
    for i in range(n):
        z = z0 + (z1 - z0) * (i + 0.5) / n
        p.append(part(s.box(a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n, 0.0, 7.0), z, z + 7.0))
    # Its mark: the cube with the tube slanting up out of its corner.
    mark = ['########...',
            '########...',
            '########...',
            '#######..##',
            '######..###',
            '#####..###.',
            '####..###..',
            '###..###...',
            '##..###....',
            '###########',
            '###########']
    # Seen from the south-east, as from the plaza and the freeway: the camera looks north-west at the tube's face.
    return {'o': [o], 'p': p, 'v': 300, 'g': mark}
