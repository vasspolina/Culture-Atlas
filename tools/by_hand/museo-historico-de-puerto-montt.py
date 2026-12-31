"""Museo Historico de Puerto Montt "Juan Pablo II" (MuPA), Avenida Diego Portales: one long gabled hall end-on to the
avenue, its roof carried forward over a narrower street front.

The outline is OpenStreetMap's, which names the museum; Esri's aerial shows the same roof with its ridge down the middle.
Photographs (the city's own pages, soychile.cl, the museum's account) show it from the street, from both ends and from
above. No height is published. The eaves (7.4 m) and the ridge (10.8 m) are scaled from people standing before the front
and from the entrance door; the two glazed bays, front and back, are scaled the same way.
`along` runs from the avenue back towards the sea (bearing 149.5), `out` runs south-west, both from the record's pin.
"""


def draw(h):
    s = h.site(149.5, -41.476102, -72.948507)
    p = []
    EAVE, RIDGE, MID = 7.4, 10.8, -4.0

    def b(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def roof(a0, a1, o0, o1):
        p.append(s.slope([(a0, o0), (a1, o0)], [(a0, MID), (a1, MID)], EAVE, RIDGE))
        p.append(s.slope([(a0, o1), (a1, o1)], [(a0, MID), (a1, MID)], EAVE, RIDGE))

    # The hall, and the front section, whose upper wall and roof overhang the ground floor at both corners.
    b(-9.4, 27.6, -15.4, 7.0, EAVE)
    roof(-9.4, 27.6, -15.4, 7.0)
    b(-15.2, -9.4, -11.6, 3.4, 5.7)
    b(-12.0, -9.4, -13.6, 6.0, 5.7)
    b(-15.2, -9.4, -13.6, 6.4, EAVE, 5.7)
    roof(-15.2, -9.4, -13.6, 6.4)
    # The glazed bay on the avenue and the lower one at the back, each under its own lean-to roof.
    b(-17.0, -15.2, -8.4, -1.2, 6.1)
    p.append(s.slope([(-17.4, -8.7), (-17.4, -0.9)], [(-15.2, -8.7), (-15.2, -0.9)], 6.1, 6.9))
    b(27.6, 29.8, -6.2, 1.2, 2.6)
    p.append(s.slope([(30.0, -6.4), (30.0, 1.4)], [(27.6, -6.4), (27.6, 1.4)], 2.6, 3.7))
    o = [s.ring([(-15.2, -13.6), (-15.2, 6.4), (-9.4, 6.4), (-9.4, 7.0), (27.6, 7.0), (27.6, -15.4), (-9.4, -15.4), (-9.4, -13.6)])]
    # Its mark: the gable with the glazed bay.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '.##.....##.',
            '.##.#.#.##.',
            '.##.....##.',
            '.##.#.#.##.']
    # Seen from the avenue, a little from the east: the camera looks south.
    return {'o': o, 'p': p, 'v': 180, 'g': mark}
