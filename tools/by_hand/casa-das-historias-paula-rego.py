"""Casa das Historias Paula Rego, Cascais: low red concrete blocks round a taller hall, and the two blunt pyramids over the shop
and the cafe.

Plan: OpenStreetMap's outline, with the inner blocks read from the aerial (Esri), moved about 1.5 m to sit on that outline.
Heights are estimated from photographs of the south and south-west sides, scaled on the pyramids' 10.6 m sides: walls 5.5 m,
pyramids 16 m with a flat top about 2.9 m wide, tall hall 10 m, north-west block 7 m. The north side was seen only from above and
on the architect's wooden model shown in the museum. The open yards beside the cafe and in the middle are left open.
`along` runs east-north-east (bearing 75.3) with the entrance front, `out` runs south to the lawn.
"""


def draw(h):
    s = h.site(75.3, 38.695277, -9.424088)
    p = [h.part(s.box(-13.6, 18, 14.5, 31.5), 0, 5.5),                      # south galleries
         h.part(s.box(9.5, 18, -4.3, 14.5), 0, 5.5),                        # east galleries
         h.part(s.ring([(-18, 14), (-13.6, 14), (-13.6, 29), (-11.3, 31.4), (-14.8, 34.8), (-18.2, 31.4)]), 0, 5.4),   # entrance
         h.part(s.box(1.7, 9.5, -14.6, 14.5), 0, 5),
         h.part(s.box(-13.6, -9.2, -14.6, 14.5), 0, 4.6),
         h.part(s.box(-13.6, 8.4, -21.4, -14.6), 0, 5),                     # north range
         h.part(s.box(8.4, 16, -22.3, -4.3), 0, 6.5),                       # north-east block
         h.part(s.box(16, 20, -22.3, -4.3), 0, 4.5),                        # its walled plant yard
         h.part(s.box(-22.8, -13.6, -26.2, -3.5), 0, 7),                    # north-west block
         h.part(s.ring([(-22.7, -22.5), (-26, -26), (-22.2, -30), (-18.6, -26.2), (-22.7, -26.2)]), 0, 3),
         h.part(s.box(-9.2, 1.7, -9, 14), 0, 10)]                           # the tall hall
    for o in (14, 26):
        p.append(h.part(s.box(-28.6, -18, o - 5.4, o + 5.4), 0, 5.5))
        w, z = 5.3, 5.5
        for up in (5.05, 3.3, 2.15):                                        # one straight slope, in three lengths
            p.append(h.part(s.box(-23.3 - w, -23.3 + w, o - w, o + w), z, z + up, up, 'mansard'))
            w, z = w * .65, z + up
    o = s.ring([(-28.6, 31.4), (-28.6, 8.6), (-13.6, 8.6), (-13.6, -3.5), (-22.8, -3.5), (-22.7, -22.5), (-26, -26), (-22.2, -30),
                (-18.6, -26.2), (-13.6, -26.2), (-13.6, -21.4), (8.4, -21.4), (8.4, -22.3), (20, -22.3), (20, -4.3), (18, -4.3),
                (18, 31.5), (-11.3, 31.5), (-14.8, 34.8), (-18.2, 31.4)])
    return {'o': [o], 'p': p, 'v': 20, 'g': [
        '...#.......',
        '..###......',
        '..###.#....',
        '.######....',
        '.#######...',
        '.#######...',
        '#########..',
        '###########',
        '##...######',
        '##...######']}
