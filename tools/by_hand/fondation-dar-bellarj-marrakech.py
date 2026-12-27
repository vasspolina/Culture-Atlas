"""Fondation Dar Bellarj, 9 Toualate Zaouiate Lahdar, Marrakesh: a white courtyard house beside the Ben Youssef madrasa.

A low, blank-walled block round one arcaded court: horseshoe arches on columns on all four sides, a green tile coping, a
flat roof. Guidebooks say a fondouk used as a stork hospital stood here and that this house replaced it in the 1930s.
Sources: OpenStreetMap's outline and court; Esri's aerial view for what lies on the roof; photographs of the court
(Wikimedia Commons, January 2016). No photograph of the street side was found.
Measured: the plan (23 by 25 m), the court (10.2 by 10.4 m), the place of the roof areas. Estimated: the court wall,
7.6 m to its coping, scaled in a photograph from the width of the court; the outer walls, taken as the same height.
A guess: the three dark areas on the roof are drawn as low tiled roofs over the rooms.
`along` runs up the lane front from west-southwest to east-northeast; `out` runs from the house to the lane, so the
house lies at negative `out`.
"""


def draw(h):
    s = h.site(67.3, 31.63208049, -7.98663056)
    part = h.part
    A, B = 23.1, -25.0
    c0, c1, d0, d1 = 4.6, 14.75, -17.7, -7.3          # the court
    g = 2.3                                          # depth of the galleries
    roof = 7.3
    p = []
    # The rooms round the court: four ranges under one flat roof, with a parapet on the outer edge.
    p.append(part(s.box(0, A, d1 + g, 0), 0, roof))
    p.append(part(s.box(0, A, B, d0 - g), 0, roof))
    p.append(part(s.box(0, c0 - g, d0 - g, d1 + g), 0, roof))
    p.append(part(s.box(c1 + g, A, d0 - g, d1 + g), 0, roof))
    p.append(part(s.box(0, A, -0.4, 0), roof, 8.0))
    p.append(part(s.box(0, A, B, B + 0.4), roof, 8.0))
    p.append(part(s.box(0, 0.4, B + 0.4, -0.4), roof, 8.0))
    p.append(part(s.box(A - 0.4, A, B + 0.4, -0.4), roof, 8.0))
    # The galleries: a slab carried on arches, open below; the wall over the arches starts at 5.2 m.
    for a0, a1, o0, o1 in ((c0 - g, c1 + g, d1, d1 + g), (c0 - g, c1 + g, d0 - g, d0), (c0 - g, c0, d0, d1), (c1, c1 + g, d0, d1)):
        p.append(part(s.box(a0, a1, o0, o1), 5.2, roof))
    # The green tile coping round the court.
    for a0, a1, o0, o1 in ((c0 - 0.1, c1 + 0.1, d1 - 0.3, d1 + 0.5), (c0 - 0.1, c1 + 0.1, d0 - 0.5, d0 + 0.3),
                           (c0 - 0.5, c0 + 0.3, d0 + 0.3, d1 - 0.3), (c1 - 0.3, c1 + 0.5, d0 + 0.3, d1 - 0.3)):
        p.append(part(s.box(a0, a1, o0, o1), roof, 7.7))
    # Four columns to a side, the corner ones shared.
    q = 0.28
    al = [c0 - 0.3, c0 + 3.3, c1 - 3.3, c1 + 0.3]
    ou = [d0 - 0.3, d0 + 3.4, d1 - 3.4, d1 + 0.3]
    for i, a in enumerate(al):
        for j, o in enumerate(ou):
            if i in (0, 3) or j in (0, 3):
                p.append(part(s.box(a - q, a + q, o - q, o + q), 0, 5.2))
    # The dark roof areas: over the room on the lane, the east room and the northeast corner.
    p.append(part(s.box(2.6, 16.5, -5.0, -1.8), roof, 8.3, 1.0, 'hipped'))
    p.append(part(s.box(17.6, 20.6, -16.4, -8.2), roof, 8.3, 1.0, 'hipped'))
    p.append(part(s.box(17.0, 21.5, -24.4, -20.8), roof, 8.0, 0.7, 'hipped'))
    # The basin in the middle of the court.
    m, n = (c0 + c1) / 2, (d0 + d1) / 2
    p.append(part(s.circle(m, n, 0.7, 12), 0, 0.9))
    mark = ['###########',
            '#.........#',
            '###########',
            '##...#...##',
            '#...###...#',
            '#...###...#',
            '#...###...#',
            '#...###...#',
            '#...###...#']
    return {'o': [s.box(0, A, B, 0), s.box(c0, c1, d0, d1)], 'p': p, 'v': 337, 'g': mark}
