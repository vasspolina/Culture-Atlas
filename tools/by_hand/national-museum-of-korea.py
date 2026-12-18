"""National Museum of Korea, Yongsan, Seoul (Park Seung-hong, Junglim Architecture; opened 28 October 2005).

One long stone slab, 404 m from west to east, cut through near its west third by the Open Plaza: a raised terrace,
reached from the south by the Great Steps, open to the sky to north and south under the roof that spans it. East of the
plaza the curved glass wall of the entrance hall bulges into it, and above that hall a low round drum sits on the roof.
The west part (the 서관: special exhibitions, education) is shorter than the east (the 동관: the permanent galleries).

OpenStreetMap maps this well (way 168364800 and its parts 1591100440 to 1591100444, 382079361): the outline, the
two wings, the span over the plaza, the drum and a low south annex. Its outline and part rings are kept here, written
out in metres. Heights: Korean Wikipedia gives 404 m long and 43.08 m at the highest point, six floors above ground;
that highest point is taken to be the drum, which the photographs show about 4 to 5 m above the parapet, so the slab
stands to 39 m (estimate) and the drum to 43.1 m. The plaza's opening (to about 30 m), its floor (about 5 m) and the
Great Steps are estimated from photographs on Wikimedia Commons: the front across the Mirror Pond from the south-east
(two views, 2010s and 2020s), the Great Steps from the south, and the plaza at night looking south.

`along` runs east (bearing 93.8) from the pin, which stands on the drum; `out` runs south, towards the Mirror Pond.
The plaza lies between along = -74 and -28.
"""


def draw(h):
    s = h.site(93.8, 37.52395, 126.98032)
    part = h.part
    ROOF, DRUM, SPAN, FLOOR = 39.0, 43.1, 30.0, 5.0

    outline = s.ring([(123.4, -69.7), (88.6, -66.0), (88.7, -61.3), (77.2, -61.2), (77.1, -47.8), (9.7, -48.3),
                      (9.7, -29.3), (-106.6, -30.0), (-107.0, -47.1), (-191.4, -38.2), (-191.5, -34.5),
                      (-196.4, -34.7), (-197.9, 16.6), (-181.9, 18.2), (-181.9, 36.2), (-186.8, 36.2), (-187.6, 66.9),
                      (-92.7, 63.9), (-92.2, 36.0), (167.8, 36.2), (167.7, 32.8), (177.2, 32.7), (177.2, 28.8),
                      (200.9, 28.6), (200.8, 12.5), (196.6, 12.6), (196.5, 9.4), (190.6, 9.3), (190.5, -6.5),
                      (196.6, -6.5), (196.5, -19.7), (189.4, -19.6), (189.3, -24.7), (182.5, -24.6), (182.5, -29.5),
                      (152.8, -29.2), (152.7, -47.9), (123.5, -47.6)])
    # The curved glass wall of the entrance hall, facing the plaza.
    curve = [(-15.1, -29.6), (-22.5, -19.5), (-26.9, -8.9), (-28.3, 0.2), (-28.2, 9.2), (-27.1, 19.7), (-22.8, 29.0),
             (-17.4, 35.8)]
    plaza = [(-73.9, -29.8), (-74.8, 36.0)] + curve[::-1]
    p = []
    # East wing: the permanent galleries, from the curved hall to the east end.
    p.append(part(s.ring(curve + [(167.8, 36.2), (167.7, 32.8), (177.2, 32.7), (177.2, 28.8), (200.9, 28.6),
                                  (200.8, 12.5), (196.6, 12.6), (196.5, 9.4), (190.6, 9.3), (190.5, -6.5),
                                  (196.6, -6.5), (196.5, -19.7), (189.4, -19.6), (189.3, -24.7), (182.5, -24.6),
                                  (182.5, -29.5)]), 0, ROOF))
    # Its block on the north side.
    p.append(part(s.ring([(9.7, -48.3), (9.7, -29.3), (152.8, -29.2), (152.7, -47.9), (123.5, -47.6), (123.4, -69.7),
                          (88.6, -66.0), (88.7, -61.3), (77.2, -61.2), (77.1, -47.8)]), 0, ROOF))
    # West wing: special exhibitions and education.
    p.append(part(s.ring([(-74.8, 36.0), (-181.9, 36.2), (-181.9, 18.2), (-197.9, 16.6), (-196.4, -34.7),
                          (-191.5, -34.5), (-191.4, -38.2), (-107.0, -47.1), (-106.6, -30.0), (-73.9, -29.8)]), 0, ROOF))
    # The roof spanning the Open Plaza, and the plaza's raised floor under it.
    p.append(part(s.ring(plaza), SPAN, ROOF))
    p.append(part(s.ring(plaza), 0, FLOOR))
    # The round drum on the roof above the entrance hall: the highest point.
    p.append(part(s.ring([(-22.8, 14.2), (-19.0, 19.7), (-13.9, 23.8), (-7.8, 26.3), (-1.1, 26.7), (5.4, 25.3),
                          (11.1, 22.0), (15.6, 17.1), (18.5, 11.2), (19.5, 4.5), (18.5, -2.1), (15.6, -8.1),
                          (11.0, -12.9), (5.2, -16.2), (-1.3, -17.6), (-7.9, -17.0), (-14.1, -14.6), (-19.2, -10.4),
                          (-22.8, -5.0), (-24.8, 1.4), (-24.7, 8.0)]), ROOF, DRUM))
    # The low annex along the south front of the west wing (two floors in OpenStreetMap).
    p.append(part(s.ring([(-181.9, 36.2), (-186.8, 36.2), (-187.6, 66.9), (-92.7, 63.9), (-92.2, 36.0)]), 0, 6.4))
    # The Great Steps, climbing from the south up to the plaza floor.
    for i in range(4):
        p.append(part(s.box(-72, -30, 36 + 8 * i, 44 + 8 * i), 0, round(FLOOR * (4 - i) / 4, 2)))
    # Its mark: the long slab, the plaza cut through it, the drum on the roof.
    mark = ['.....##....',
            '###########',
            '###########',
            '###..######',
            '###..######',
            '###..######',
            '###########']
    # Seen from the south-east, across the Mirror Pond, as the museum is photographed.
    return {'o': [outline], 'p': p, 'v': 340, 'g': mark}
