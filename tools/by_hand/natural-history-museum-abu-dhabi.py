"""Natural History Museum Abu Dhabi, Saadiyat Cultural District (Mecanoo, opened 22 November 2025).

A white museum of about 35,000 sq m (published) on four floors (published), shaped as a rock formation: a crowd of
pentagonal prisms in white concrete panels, low at the edges and piled up to a peak, with planted terraces in between
and a central courtyard with a pool. Sources: Mecanoo's opening photographs (the peak behind the entrance plaza; the
courtyard), the Ossip van Duivenbode photographs on e-architect (the whole skyline seen across the channel from the
south-west, a tall cluster left of the middle and a second tall block at the south-east end) and Esri satellite imagery
(the pentagonal roofs, the courtyard, the large flat roof of the eastern hall, and the long shadows that put the peak in
the western wing). OpenStreetMap's outline (way 1389945174, about 200 by 150 m with its planted terraces) is kept as the
ground. No heights are published: the peak (38 m), the entrance block (24 m), the eastern hall (20 m, 27 m at its south-east
end), the terraces (6 m) and every other height are estimates from the photographs, against the doors and the palms; the places and sizes of the prisms are read from the satellite view and
are fewer and larger than the real ones. `along` runs south-east, parallel to the waterfront; `out` runs south-west,
towards the water; (0, 0) is the pin.
"""
import math


def draw(h):
    s = h.site(124)
    part = h.part
    p = []

    def pent(a, o, r, rot=0):
        return s.ring([(a + r * math.cos(math.radians(rot + 72 * i)), o + r * math.sin(math.radians(rot + 72 * i)))
                       for i in range(5)])

    # The ground floor and the planted terraces, round the courtyard (along 14..38, out -28..-2), left open.
    p.append(part(s.ring([(-100, 44), (-96, 4), (-60, -14), (-10, -8), (14, -2), (40, -2), (40, 20), (78, 22),
                          (84, 50), (60, 62), (-60, 62)]), 0, 6))
    p.append(part(s.ring([(-60, -14), (-34, -70), (-4, -74), (10, -40), (14, -2), (-10, -8)]), 0, 6))
    p.append(part(s.ring([(10, -40), (-4, -74), (60, -74), (90, -46), (86, -2), (40, -2), (38, -28), (14, -28)]), 0, 6))
    # The north-west fringe: low terraces among the trees, towards the shore path.
    p.append(part(s.ring([(-104, 2), (-108, -24), (-96, -62), (-66, -70), (-34, -70), (-60, -14), (-96, 4)]), 0, 4))

    def inside(pt, poly):
        x, y, c = pt[0], pt[1], False
        for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
            if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0):
                c = not c
        return c

    def pile(zone, peak, top, fall, low, step=17, row=14.5, r=10.5):
        """Pentagonal prisms packed over a zone, each standing to a height that falls away from the peak in steps
        of 4 m, so that together they read as one rock rising to its top."""
        o0 = min(q[1] for q in zone)
        a0, a1 = min(q[0] for q in zone), max(q[0] for q in zone)
        o1 = max(q[1] for q in zone)
        j = 0
        o = o0 + 4
        while o < o1:
            a = a0 + 4 + (step / 2 if j % 2 else 0)
            while a < a1:
                if inside((a, o), zone):
                    d = math.hypot(a - peak[0], o - peak[1])
                    z = max(low, top - 4 * int(fall * d / 4))
                    p.append(part(pent(a, o, r, (a * 7 + o * 13) % 72), 6, z))
                a += step
            o += row
            j += 1

    # The western wing, piled up to the peak (38 m) a little north of its middle.
    pile([(-98, 44), (-96, 0), (-80, -16), (-10, -16), (6, 0), (6, 54), (-70, 58)], (-46, 8), 34, 0.55, 12, step=19, row=16, r=11.5)
    # The crown of the peak: a tight cluster of taller prisms over the tallest cells, as seen behind the plaza.
    p.append(part(pent(-46, 8, 9, 12), 6, 38))
    p.append(part(pent(-36, 14, 8, 40), 6, 35))
    p.append(part(pent(-54, 18, 8, 30), 6, 34))
    p.append(part(pent(-40, -2, 8, 0), 6, 34))
    # The entrance block on the north-east side, over the lobby, rising to a tall white prism at its corner.
    pile([(-22, -14), (-22, -64), (10, -72), (14, -30), (10, -14)], (-6, -60), 24, 0.3, 14, step=15, row=14, r=9.5)
    # The eastern hall: one large flat roof running from the entrance side down towards the south-east end, where it
    # stands up as the tall block seen at the right of the skyline from the water.
    p.append(part(s.ring([(14, -66), (30, -72), (50, -59), (46, -40), (24, -46)]), 6, 20))
    p.append(part(s.ring([(46, -40), (50, -59), (78, -40), (76, -26), (60, -22)]), 6, 27))
    # South of the courtyard: lower prisms that step down towards the water and the south-east end.
    pile([(16, 4), (82, 4), (84, 46), (60, 56), (16, 50)], (48, 10), 20, 0.25, 12, step=19, row=16, r=11)
    # Two lower prisms on the courtyard's east side.
    p.append(part(pent(50, -10, 9, 50), 6, 16))
    p.append(part(pent(70, -12, 8, 15), 6, 14))

    # The ground: OpenStreetMap's outline of the building with its terraces.
    o = [[54.403323, 24.529281], [54.403389, 24.529353], [54.403615, 24.529355], [54.404549, 24.528771],
         [54.404625, 24.528589], [54.404429, 24.528314], [54.404155, 24.52795], [54.404181, 24.527883],
         [54.403917, 24.527733], [54.403803, 24.527597], [54.402595, 24.528349], [54.402499, 24.528596],
         [54.402436, 24.528683], [54.4026, 24.528831], [54.402786, 24.52866], [54.402867, 24.528838],
         [54.402717, 24.529055], [54.402758, 24.529224], [54.402862, 24.52921], [54.402862, 24.529122],
         [54.402994, 24.529051], [54.403095, 24.529124], [54.402976, 24.529309], [54.403103, 24.529434],
         [54.403323, 24.529281]]

    # Its mark: the skyline from the water, the peak left of the middle and the tall hall at the right.
    mark = ['...........',
            '...##......',
            '..####.....',
            '..####...##',
            '.######..##',
            '.#######.##',
            '###########',
            '###########',
            '...........']
    # Seen from across the channel to the south-west, as in the photographs: the camera looks north-east.
    return {'o': [o], 'p': p, 'v': 34, 'g': mark}
