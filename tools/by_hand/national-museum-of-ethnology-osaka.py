"""National Museum of Ethnology (Minpaku), Suita: square tiled blocks round courts, linked under one raised square with four round towers.

By Kisho Kurokawa, 1977, planned to grow block by block (an early aerial photograph shows it without the round exhibition hall). The ground plan and the
courts are OpenStreetMap's. The raised square, the inner blocks on the west, the round towers and the drum are measured on two aerials that lean
opposite ways, taking the middle of the two. No heights are published where this was looked for: they are estimated from shadows in
the national aerial (the shadow of the nearby 70 m Tower of the Sun gives the scale) and from the photograph at the main gate: 12 m for the
blocks, 21.5 m for the raised square, 26 m for its towers, 23 m for the drum. These may be off by 2 or 3 m. The lower floors stand back
under the blocks, as an aerial photograph from the north-east shows; by how much is estimated. Left out: the separate stores on the north
and south-west, roof plant, the canopy over the path and the ramp and stone sign at the gate.
`along` runs east, towards the gate; `out` runs south.
"""


def draw(h):
    s = h.site(90, 34.81286, 135.52968)

    def court(a0, a1, o0, o1, c0, c1, d0, d1):
        """A block round a court, as one ring with a cut from the west side to the court."""
        m = (d0 + d1) / 2
        return s.ring([(a0, o0), (a1, o0), (a1, o1), (a0, o1), (a0, m + .02), (c0, m + .02), (c0, d1), (c1, d1), (c1, d0), (c0, d0), (c0, m - .02), (a0, m - .02)])
    p = []
    # The blocks round courts: the gallery floor, and the ground floor set back beneath it.
    for a0, a1, o0, o1, c0, c1, d0, d1 in ((-53.1, -13.5, -66.1, -25.5, -42, -22.4, -55, -35.7), (-9.8, 30.8, -65.2, -25.5, .7, 20.4, -55.6, -36.3),
                                           (-51.9, -15, -8.2, 34.6, -42, -22.3, 2.1, 21.4),
                                           (-51.5, -10.5, 35.5, 75.5, -41.7, -22, 45.4, 64.6), (-9, 31.3, 35.5, 75.4, 1.1, 20.8, 45.2, 64.5),
                                           (48.7, 88.7, 34.7, 75.4, 65.6, 78.5, 44.4, 64.8)):
        p += [h.part(court(a0 + 2, a1 - 2, o0 + 2, o1 - 2, c0, c1, d0, d1), 0, 4.5), h.part(court(a0, a1, o0, o1, c0, c1, d0, d1), 4.5, 12)]
    # The western blocks, with a higher part inside, their round stairs and the bridge between them.
    for o0, o1, i0, i1, co, r in ((-66, -26.6, -59, -31, -24.4, 6), (-7.9, 32.7, -1, 28, 33, 5.5)):
        p += [h.part(s.box(-94.3, -54.8, o0, o1), 0, 12), h.part(s.box(-90, -60.5, i0, i1), 12, 16), h.part(s.circle(-74, co, r, 24), 0, 19)]
    p.append(h.part(s.box(-75.6, -72.4, -19, -7.9), 8, 11.5))
    # The hall at the north-east, with its curved side.
    p.append(h.part(s.ring([(48.9, -66), (57.8, -66.1), (57.9, -61.2), (61.8, -60.6), (65.5, -59.3), (69, -57.2), (72.2, -54.5), (75.7, -53.9), (78.9, -52.9),
                            (81.5, -51.7), (83.8, -49.8), (87.9, -49.9), (88.2, -26.3), (48.9, -26.1)]), 0, 12.5))
    # The entrance block: two arms on piers either side of the way in.
    ent = [(50, -15.8), (88.1, -15.8), (88.1, -4.6), (78.1, -4.6), (78, -6), (67.2, -6), (67.2, 14), (78.4, 14), (78.4, 12.8), (88.5, 12.8), (88.5, 24.3), (50, 24.3)]
    p += [h.part(s.box(50, 66, -14, 22.5), 0, 4.5), h.part(s.ring(ent), 4.5, 12)]
    p += [h.part(s.box(a, a + 1.4, o, o + 1.4), 0, 4.5) for a in (75, 85) for o in (-14.5, -8, 15, 21.5)]
    # The raised square round the central court, and its four towers.
    p += [h.part(court(-16.5, 54, -29.3, 40.5, .3, 35.7, -13.3, 22.4), 0, 14), h.part(court(-18.5, 56, -31.3, 42.5, .3, 35.7, -13.3, 22.4), 14, 21.5)]
    p += [h.part(s.circle(a, o, 4.8, 24), 21.5, 26) for a in (-11.3, 46.3) for o in (-23.3, 34)]
    # The special exhibition hall: a drum on a low base.
    p += [h.part(s.box(90.8, 130.2, 34.2, 75.2), 0, 5), h.part(s.circle(110.5, 56, 17.3, 48), 5, 23)]
    o = s.ring([(-94.7, -66), (48.9, -66), (57.8, -66.1), (57.9, -61.2), (65.5, -59.3), (72.2, -54.5), (78.9, -52.9), (83.8, -49.8), (87.9, -49.9), (88.4, 34.2),
                (130.2, 34.2), (130.2, 75.2), (-51.5, 75.5), (-51.5, 35.6), (-68.8, 35.5), (-74, 38.9), (-78.7, 32.7), (-93.8, 32.7)])
    mark = ['.##........',
            '####..#..#.',
            '####.######',
            '####.######',
            '####.######',
            '###########',
            '###########',
            '##.##.##.##']
    return {'o': [o], 'p': p, 'v': 262, 'g': mark}
