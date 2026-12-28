"""Buyeo National Museum (the museum moved to this site in 1993).

Four exhibition halls of pale stone, each a low square block under a shallow stepped hip roof, stand round an octagonal
lobby. The entrance is cut across the lobby's south-west corner behind two round columns; a flat-roofed block runs west to
a smaller hall with an eight-sided roof. Plans: OpenStreetMap's outline, with the halls read off the Esri aerial, which lies
about 7 m north of the map here and was moved to fit it. Seen from the ground: the entrance front only (Wikimedia Commons).
No height is published. The entrance (soffit 3.2 m, fascia 4.6 m, lobby wall 5.8 m) is measured off that photograph against
its doors; the lobby roof 8.6 m and the halls' 9.4 m are estimates. Left out: the three-storey Baekje Incense Burner Hall
opened in December 2025, which joins the old building but which no outside photograph, plan or aerial found here shows; the
theatre to the west, a separate building; the store to the south.
`along` runs east-north-east (bearing 81.5) from the pin, `out` runs south-south-east.
"""
import math


def draw(h):
    s = h.site(81.5, 36.276357, 126.918843)
    p = []

    def add(ring, base, top, roof=0, shape=''):
        p.append(h.part(ring, base, top, roof, shape))

    def eight(a, o, r):
        t = [math.radians(22.5 + 45 * i) for i in range(8)]
        return s.ring([(a + r * math.cos(x), o + r * math.sin(x)) for x in t])

    # The four halls: a stone block, the lower slope drawn as a step, the upper roof.
    halls = [(-2.5, 30.5, -30, -6.5), (33.5, 61.5, -24, 0), (31.5, 67, 1, 25), (13, 41.3, 25, 45.2)]
    for a0, a1, o0, o1 in halls:
        add(s.box(a0, a1, o0, o1), 0, 5.8)
        add(s.box(a0 + 1.8, a1 - 1.8, o0 + 1.8, o1 - 1.8), 5.8, 6.5)
        add(s.box(a0 + 4.6, a1 - 4.6, o0 + 4.6, o1 - 4.6), 6.5, 7.2)
        add(s.box(a0 + 6.5, a1 - 6.5, o0 + 6.5, o1 - 6.5), 7.2, 9.4, 2.2, 'hipped')
    # The lobby: glass set back behind the cut corner, two columns, the fascia, the wall above and the eight-sided roof.
    add(s.ring([(-5.5, -6.5), (31.5, -6.5), (31.5, 25), (13, 25), (13, 28), (4, 28), (-5.5, 18.5)]), 0, 3.2)
    for a, o in ((-4.6, 22.6), (-0.4, 26.8)):
        add(s.circle(a, o, 0.55, 12), 0, 3.2)
    add(s.ring([(-7, -6.5), (31.5, -6.5), (31.5, 25), (13, 25), (13, 30), (0.6, 30), (-7, 22.4)]), 3.2, 4.6)
    add(s.ring([(-5, -6.5), (31.5, -6.5), (31.5, 25), (13, 25), (13, 27), (3, 27), (-5, 19)]), 4.6, 5.8)
    for r, z in ((13.4, 6.5), (11.2, 7.2), (9, 7.9)):
        add(eight(15.5, 10, r), 5.8, z)
    add(eight(15.5, 10, 5.4), 7.9, 8.6)
    # The block and the link west of the lobby, and the hall at the west end.
    add(s.box(-33.7, -5.5, -13, 10.9), 0, 5.4)
    add(s.box(-46, -33.7, 6.2, 10.9), 0, 3.6)
    add(s.box(-46, -33.7, -12.5, -9), 0, 3.6)
    add(s.box(-66.4, -46, -10.9, 17.4), 0, 5.4)
    add(s.box(-60.2, -53, 17.4, 21), 0, 3.6)
    for r, z in ((9, 6.2), (7.4, 6.9)):
        add(eight(-56, 3.6, r), 5.4, z)
    add(eight(-56, 3.6, 4.2), 6.9, 7.5)
    o = [(-66.4, -10.9), (-46, -10.9), (-46, 6.2), (-33.7, 6.2), (-33.7, -13), (-2.5, -13), (-2.5, -30), (30.5, -30), (30.5, -24),
         (61.5, -24), (61.5, 1), (67, 1), (67, 25), (41.3, 25), (41.3, 45.2), (13, 45.2), (13, 30), (0.6, 30), (-7, 22.4), (-7, 10.9),
         (-46, 10.9), (-46, 17.4), (-53, 17.4), (-53, 21), (-60.2, 21), (-60.2, 17.4), (-66.4, 17.4)]
    # The entrance: the low roof, the wall with its cut corners, two columns.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 36, 'g': mark}
