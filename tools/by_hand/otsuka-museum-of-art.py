"""Otsuka Museum of Art, Naruto (1998): the part that shows above the hill.

Most of the museum lies inside the hill. On top stand two long blocks with colonnades, square to each other round a lawn; the
lawn is the roof of the halls below, whose walls step down on the north side to a round court with a covered walk (Monet's Water
Lilies). From the museum's own aerial photograph, taken from the north (o-museum.or.jp), a second one
(japan-experience.com) and the aerial picture of the Geospatial Information Authority of Japan. The two blocks are
OpenStreetMap's in plan; the court and the terraces are placed by the aerial picture. The levels of the court (27.8 m) and of the
lawn (45.4 m) are the authority's laser survey, so the lawn stands 17.6 m above the court, which is the ground here. The real
hill rises round the other sides and hides those walls. Estimated from the photograph: the blocks 11 and 11.5 m above the lawn, their
colonnades, the covered walk (4 m) and the lower terrace (8 m). The curved entrance on the road, at the foot of the hill
115 m to the south-west, is left out, as are the planting and the light wells.
`along` runs 45 degrees (north-east), `out` runs 135 degrees (away from the court).
"""


def draw(h):
    s = h.site(45, 34.23245, 134.63795)
    L = 17.6                                  # the lawn

    def frame(a, o, e, f):
        def box(x0, x1, y0, y1):
            return s.ring([(a + x * e[0] + y * f[0], o + x * e[1] + y * f[1]) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))])
        return box

    e = frame(0, 0, (.9957, -.0921), (.0921, .9957))           # the east block: x along it, y away from the lawn
    w = frame(-72.5, -46.2, (.0920, .9958), (.9958, -.0920))   # the west block: x along it from the joint, y toward the lawn
    top = [(-77.1, -86.1), (-57.2, -87.9), (-56.6, -81), (-40, -82.3), (-39, -73.5), (-30, -74.4), (-25, -32), (23, -37), (25.5, -17), (46, -19),
           (48.4, 9.2), (13, 13), (-38, 16), (-47.5, 7.6), (-67.5, 9)]
    p = [
        h.part(s.ring(top), 0, L),
        h.part(s.ring([(25.2, -20), (24, -38), (37.5, -39.3), (39.4, -18.4)]), 0, 8),
        # The west block in two lengths, each with an open walk behind pillars on the lawn, and the lower link.
        h.part(w(0, 54.4, 0, 16.4), L, L + 4.6),
        h.part(w(0, 54.4, 0, 19.9), L + 4.6, L + 11),
        *[h.part(w(x, x + 1.2, 18.7, 19.9), L, L + 4.6) for x in (0, 3.55, 7.1, 10.65, 14.2, 17.75, 21.3, 24.85, 28.4, 31.95, 35.5, 39.05, 42.6, 46.15, 49.7, 53.2)],
        h.part(w(-40, -4.5, 0, 16.4), L, L + 4.6),
        h.part(w(-40, -4.5, 0, 19.9), L + 4.6, L + 11),
        *[h.part(w(x, x + 1.2, 18.7, 19.9), L, L + 4.6) for x in (-40, -36.6, -33.2, -29.8, -26.4, -23, -19.6, -16.2, -12.8, -9.4, -5.7)],
        h.part(w(-4.5, 0, 2, 17), L, L + 9.5),
        # The east block, with its tall colonnade by the plaza and the low arcade at the far end, each under a terrace.
        h.part(e(-17.5, 11.8, -1.5, 9.4), L, L + 11.5),
        h.part(e(11.8, 46.9, -2, 13.5), L, L + 11.5),
        h.part(e(-23.3, -17.5, 1.1, 6.8), L, L + 6),
        h.part(e(-11.4, 15.8, -4.8, -1.5), L + 6.6, L + 7.8),
        *[h.part(e(x, x + .9, -4.8, -3.9), L, L + 6.6) for x in (-11.4, -8.48, -5.56, -2.64, .28, 3.2, 6.12, 9.04, 11.96, 14.9)],
        h.part(e(30.4, 45.8, -4.8, -2), L + 4.6, L + 7.8),
        *[h.part(e(x, x + 1, -4.8, -3.8), L, L + 4.6) for x in (30.4, 33.28, 36.16, 39.04, 41.92, 44.8)],
        # The round court: outer wall, the roof of the walk, and the oval in the pool where the paintings hang.
        *[h.part(s.arc(3.5, -64.5, 18, 18.5, d, d + 180, 24), 0, 3.6) for d in (0, 180)],
        *[h.part(s.arc(3.5, -64.5, 14.5, 18.5, d, d + 180, 24), 3.6, 4) for d in (0, 180)],
        h.part(s.ring([(5.5 + x * .8 + y * .6, -65 - x * .6 + y * .8) for x, y in
                       ((12, 0), (10.4, 3.2), (6, 5.6), (0, 6.5), (-6, 5.6), (-10.4, 3.2), (-12, 0), (-10.4, -3.2), (-6, -5.6), (0, -6.5), (6, -5.6), (10.4, -3.2))]), 0, .6),
    ]
    mark = ['........###',
            '###.....###',
            '###....###.',
            '.##########',
            '.#.......#.',
            '.#.......#.',
            '.#########.',
            '...#####...',
            '..#.....#..',
            '..#..#..#..',
            '...#####...']
    return {'o': [s.ring(top), s.circle(3.5, -64.5, 18.5)], 'p': p, 'v': 190, 'g': mark}
