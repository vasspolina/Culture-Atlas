"""The Museum of Fine Arts, Gifu: white-tiled boxes either side of a long hall whose west end hangs over the entrance.

Opened 3 November 1982, reopened after works on 3 November 2019 (the museum's own pages). The outlines are
OpenStreetMap's, taken from the national 3D city model (Project PLATEAU), which also gives the highest point of the
main building, 13.8 m, of the northern stores, 8.8 m, and of the studio on the south, 8.9 m. The main building has
one height there, so its steps are estimated from photographs of the entrance side and the satellite picture: the long
hall (12.4 m) and its overhang, the galleries (9 to 10 m), the high south block (taken here as the 13.8 m), the lecture
hall, the low rooms. The rows of roof lights, the plant, the plinth and the steps of the square are left out.
`along` runs east (91.5 degrees); `out` runs south.
"""


def draw(h):
    s = h.site(91.5, 35.401309, 136.730221)
    p = [
        # The long hall, its west end hanging over a glazed ground floor.
        h.part(s.box(-34, 40.8, -13, -3.2), 0, 12.4),
        h.part(s.box(-42.7, -34, -13, -3.2), 4.2, 12.4),
        h.part(s.box(-39, -34, -12.5, -5.5), 0, 4.2),
        # North: gallery 1 with a low hipped roof, gallery 3, the lecture hall.
        h.part(s.ring([(-46.7, -46.3), (-22, -46.3), (-22, -13), (-40.1, -13), (-40.1, -15), (-46.7, -15)]), 0, 9),
        h.part(s.box(-45.7, -23, -45.3, -16), 9, 10.4, 1.4, 'hipped'),
        h.part(s.box(-22, 20.3, -37.2, -13), 0, 9.6),
        h.part(s.ring([(20.3, -18.9), (25.7, -18.9), (25.7, -36.5), (38.2, -36.5), (38.2, -30.7), (47.1, -30.7), (47.1, -11.1), (40.8, -11.1), (40.8, -13), (20.3, -13)]), 0, 7.5),
        # The northern stores: a flat part between two hipped roofs.
        h.part(s.box(-46.1, -17, -56.5, -46.3), 0, 8.8, 2, 'hipped'),
        h.part(s.ring([(-17, -56.5), (-15, -56.5), (-15, -54.6), (-0.7, -54), (-0.7, -48.5), (-10, -48.5), (-10, -37.2), (-22, -37.2), (-22, -46.3), (-17, -46.3)]), 0, 6),
        h.part(s.box(-10, 17.5, -48.5, -37.2), 0, 8.8, 2, 'hipped'),
        # South of the hall: the low foyer rooms, gallery 4, the high block and the service rooms.
        h.part(s.box(-16.4, 38.1, -3.2, 13.9), 0, 8),
        h.part(s.box(-3, 9.5, 1.5, 13.9), 8, 10),
        h.part(s.box(-40.8, -10.4, 13.9, 38.4), 0, 9),
        h.part(s.box(-10.4, 26, 13.9, 44.7), 0, 13.8),
        h.part(s.ring([(26, 13.9), (38.1, 13.9), (38.1, 41.2), (32.4, 41.2), (32.4, 44.7), (26, 44.7)]), 0, 7.5),
        h.part(s.box(38.1, 51.3, 31.3, 44.4), 0, 5),
        # The entrance canopy on its posts.
        h.part(s.box(-34.9, -22, -3.2, 9.4), 3.6, 4.4),
    ]
    p += [h.part(s.box(a, a + 0.5, o, o + 0.5), 0, 3.6) for a in (-34.6, -28.7, -22.8) for o in (0.5, 8.6)]
    studio = s.ring([(-46.4, 51), (-46.5, 63), (-16.8, 63), (-16.8, 51.2)])
    p.append(h.part(studio, 0, 8.9))
    o = s.ring([(-40.8, 38.4), (-10.4, 38.4), (-10.4, 44.7), (32.4, 44.7), (32.4, 41.2), (38.1, 41.2), (38.1, 44.4), (51.3, 44.4), (51.3, 31.3),
                (38.1, 31.3), (38.1, -3.1), (40.8, -3.1), (40.8, -11.1), (47.1, -11.1), (47.1, -30.7), (38.2, -30.7), (38.2, -36.5),
                (25.7, -36.5), (25.7, -18.9), (20.3, -18.9), (20.3, -37.2), (17.5, -37.2), (17.5, -48.5), (-0.7, -48.5), (-0.7, -54),
                (-15, -54.6), (-15, -56.5), (-46.1, -56.5), (-46.7, -15), (-40.1, -15), (-40.1, -13), (-42.7, -13), (-42.7, -3.2),
                (-16.4, -3.2), (-16.4, 13.9), (-40.8, 13.9)])
    mark = ['..#######..',
            '..#########',
            '###########',
            '###########',
            '##...######',
            '##...##.#.#',
            '##...##.#.#']
    return {'o': [o, studio], 'p': p, 'v': 60, 'g': mark}
