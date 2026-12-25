"""National History Museum, in the base of the Monumen Nasional (Monas), Merdeka Square, Jakarta (Frederich Silaban and
R. M. Soedarsono; built 1961 to 1975, opened 12 July 1975).

The museum's diorama hall lies in the monument's base, below the terrace and under the ground, so the building drawn is
the monument itself.
Published: 132 m overall and a 45 m square goblet yard (cawan) at 17 m (the monument's virtual tour on Google Arts &
Culture, which names no author); a deck 11 m square at 115 m (the monument's own management office, same site); the terrace at the cup's foot 5 m of steps above the ground, the hall
3 m below it, which together make the 8 m often quoted (Indonesian Wikipedia); the flame 14 m tall and 6 m across, so
its foot is at 118 m.
Photographs: from high up from the south (2022) and on a corner, and from the ground from the Gambir side (east) and
square on. The south and Gambir views were solved together for camera and size: they give the cup's rim at
16.9 m, the terrace at 5.3 m and the deck at 115.1 m, and do not fit OpenStreetMap's 23 m yard at all. From the same
fit, to about half a metre: the cup's curve (23 m wide at its foot, 38 m under its rim), the 3 m deep rim that overhangs
it, the shaft (8.7 m at the yard, 5.0 m at 110 m, straight-sided), the short curved flare under the deck, the roof slab
over the deck and the flame's widest point, about 3.5 m above its foot.
Plan of the terrace, stairs and corner bastions: OpenStreetMap (way 1159084257 and its building:parts), which the
photographs bear out. Estimated: the bastions' height (6 m) and the width of the yard's parapet. The curves, the taper
and the stairs (26 steps in reality) are stepped. The handrails and the roof slab's corner posts are left out.
`along` runs east along the monument's square plan (turned 1.3 degrees from true east as OpenStreetMap maps it), `out`
runs south; both are measured from the middle of the shaft.
"""


def draw(h):
    s = h.site(91.3, -6.1754042, 106.8271669)
    part = h.part
    p = []

    def sq(w):
        return s.box(-w / 2, w / 2, -w / 2, w / 2)

    # The stairs on all four sides, rising from 41 m out to the terrace, 31 m out and 5 m up, with cut corners.
    for i in range(4):
        p.append(part(sq(82.0 - i * 5.0), 0, i + 1.0))
    t, c = 31.0, 5.7
    p.append(part(s.ring([(-t + c, -t), (t - c, -t), (t, -t + c), (t, t - c), (t - c, t), (-t + c, t), (-t, t - c), (-t, -t + c)]), 0, 5.0))
    # The four corner bastions, set diagonally between the stairs.
    for sa, so in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        p.append(part(s.ring([(sa * 31.1, so * 25.4), (sa * 25.3, so * 31.1), (sa * 38.9, so * 45.1), (sa * 44.7, so * 39.3)]), 0, 6.0))
    # The cup: steep at its foot, curving outwards, then the deep rim that overhangs it, and the yard's parapet.
    z = 5.0
    for w, top in ((23.0, 6.5), (24.4, 7.7), (26.4, 8.9), (28.6, 10.1), (31.0, 11.3), (33.4, 12.4), (35.6, 13.4), (37.6, 14.3), (44.0, 15.6), (45.0, 17.0)):
        p.append(part(sq(w), z, top))
        z = top
    e, i = 22.5, 21.5
    for box in ((-e, e, -e, -i), (-e, e, i, e), (-e, -i, -i, i), (i, e, -i, i)):
        p.append(part(s.box(*box), 17.0, 17.7))
    # The obelisk: straight-sided, 8.7 m wide at the yard and 5 m at 110.4 m.
    n = 8
    for k in range(n):
        p.append(part(sq(round(8.7 - 3.7 * (k + 0.5) / n, 2)), round(17.0 + 93.4 * k / n, 2), round(17.0 + 93.4 * (k + 1) / n, 2)))
    # The flare under the deck, the deck with its parapet, its core and the roof slab, which leans outwards.
    z = 110.4
    for w, top in ((5.4, 111.2), (6.4, 112.2), (8.0, 113.1), (10.6, 114.0), (11.0, 116.0), (3.0, 117.0), (9.4, 117.7), (10.6, 118.4)):
        p.append(part(sq(w), z, top))
        z = top
    # The gilded flame, 14 m, its foot sunk in the roof slab: a bulb, then a long point.
    p.append(part(s.circle(0, 0, 2.4, 16), 118.0, 119.5))
    p.append(part(s.circle(0, 0, 3.0, 16), 119.5, 132.0, 9.5, 'cone'))

    q = [(38.9, 45.1), (35.4, 41.0), (-35.4, 41.0), (-38.9, 45.1), (-44.7, 39.3), (-41.0, 35.4), (-41.0, -35.4), (-44.7, -39.3),
         (-38.9, -45.1), (-35.4, -41.0), (35.4, -41.0), (38.9, -45.1), (44.7, -39.3), (41.0, -35.4), (41.0, 35.4), (44.7, 39.3)]
    o = s.ring(q)
    g = ['.....#.....',
         '.....#.....',
         '.....#.....',
         '.....#.....',
         '.....#.....',
         '.....#.....',
         '.....#.....',
         '.#########.',
         '...#####...',
         '....###....',
         '###########']
    return {'o': [o], 'p': p, 'v': 180, 'g': g}
