"""National History Museum, in the base of the Monumen Nasional (Monas), Merdeka Square, Jakarta (Frederich Silaban and
R. M. Soedarsono; built 1961 to 1975, opened 12 July 1975).

The museum's diorama hall lies in the monument's base, below the terrace, so the building drawn is the monument itself.
Sources: the English Wikipedia article on the monument (132 m overall; a 45 m square goblet yard at 17 m; the obelisk
8 m wide at its base; the observation deck at 115 m; the bronze flame 14 m tall and 6 m across on a 3 m goblet, its tip
17 m above the deck) and OpenStreetMap's detailed parts (way 1159084257 and its building:parts), whose plan is taken
for the terrace, the corner bastions, the four stairs, the cup's narrow stem (24 m) and the deck (about 11 m square).
OpenStreetMap sets the yard at 23 m; the published 17 m is used here, and the cup's flare between the stem and the
yard is stepped in estimated widths. The shaft's taper (8 m at the yard to 6 m near 100 m, then flaring to the deck)
is estimated. Photographs could not be downloaded in this session (Wikimedia refused the requests).
`along` runs east along the monument's square plan (turned 1.3 degrees from true east as OpenStreetMap maps it), `out`
runs south; both are measured from the middle of the shaft.
"""


def draw(h):
    s = h.site(91.3, -6.1754042, 106.8271669)
    part = h.part
    p = []

    def sq(w):
        return s.box(-w / 2, w / 2, -w / 2, w / 2)

    # The terrace, 6 m high, with chamfered corners, over the museum.
    t, c = 31.0, 6.0
    p.append(part(s.ring([(-t + c, -t), (t - c, -t), (t, -t + c), (t, t - c), (t - c, t), (-t + c, t), (-t, t - c), (-t, -t + c)]), 0, 6.0))
    # The four corner bastions, set diagonally, and the four stairs up to the terrace, each in three steps.
    for sa, so in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        p.append(part(s.ring([(sa * 30.0, so * 26.3), (sa * 23.9, so * 31.7), (sa * 37.5, so * 46.7), (sa * 44.1, so * 41.3)]), 0, 6.5))
    for i, z in enumerate((2.0, 4.0, 6.0)):
        a0, a1 = 42.0 - i * 3.7, 31.0
        for sgn in (1, -1):
            p.append(part(s.box(sgn * a1, sgn * a0, -35, 35) if sgn > 0 else s.box(-a0, -a1, -35, 35), 0, z))
            p.append(part(s.box(-35, 35, a1, a0) if sgn > 0 else s.box(-35, 35, -a0, -a1), 0, z))
    # The cup: a narrow stem, then a stepped flare out to the 45 m goblet yard at 17 m, with its parapet.
    p.append(part(sq(24.0), 6.0, 10.0))
    z = 10.0
    for w in (26.0, 29.0, 33.0, 37.0, 41.0, 45.0):
        p.append(part(sq(w), z, z + 7.0 / 6))
        z += 7.0 / 6
    p.append(part(s.ring([(-22.5, -22.5), (22.5, -22.5), (22.5, 22.5), (-22.5, 22.5), (-22.5, -22.5)]), 17.0, 18.0))
    # The obelisk: 8 m at its foot, tapering to 6 m, then flaring under the observation deck at 115 m.
    z, levels = 17.0, ((8.0, 38.0), (7.5, 59.0), (7.0, 80.0), (6.5, 100.0), (6.0, 108.0), (7.5, 111.0), (9.5, 113.5), (11.0, 115.5))
    for w, top in levels:
        p.append(part(sq(w), z, top))
        z = top
    # The flame: its goblet, 3 m, and the gilded bronze flame to 132 m.
    p.append(part(s.circle(0, 0, 2.0, 16), 115.5, 116.5))
    p.append(part(s.circle(0, 0, 3.0, 16), 116.5, 118.0))
    p.append(part(s.circle(0, 0, 3.0, 16), 118.0, 132.0, 11.0, 'cone'))

    o = s.ring([(-41, -46), (-34, -46), (-35, -42), (35, -42), (34, -46), (41, -46), (46, -41), (42, -35), (42, 35), (46, 41),
                (41, 46), (34, 46), (35, 42), (-35, 42), (-34, 46), (-41, 46), (-46, 41), (-42, 35), (-42, -35), (-46, -41)])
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
