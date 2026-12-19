"""Museu do Amanhã, Píer Mauá, Rio de Janeiro (Santiago Calatrava, 2010 to 2015; opened 17 December 2015).

From the aerial view over the bay (Wikimedia Commons, "Museu do Amanhã by Diego Baravelli.jpg"), the views of the bay
end across the reflecting pool ("Museu do Amanhã - exterior 2018.jpg", "Museu do amanhã 01.jpg", "Museu do Amanhã ao
anoitecer do Rio.jpg") and the panorama from the west ("Museu do Amanhã Panorâmica.JPG"); figures from the architect's
page and Architect Magazine. Published: the envelope held to 18 m above the pier (for the view from São Bento), two
floors, the upper gallery over 10 m high, the roof's long cantilevers (75 m to the square and 45 m to the sea in one
source, 70 m and 65 m in another). The plan is OpenStreetMap's footprint of the roof, 338 m long and 45 m at its widest,
pointed towards Praça Mauá and cut square at the bay end. Estimated from the photographs: the glazed ground floor at
6 m and about half the roof's width; the louvred sides leaning out in three steps to the roof edge at 15 m; the roof's
scalloped wings rising to 17.5 m either side of a spine at 18 m; the enclosed body from along = -92 to 118 (cantilevers
of 73 m and 54 m, between the two published pairs); the beak over the square sinking to 9 m at its tip, the one over the
bay held level with its underside rising from 6 to 9 m, on V-shaped legs 50 m short of its end.
`along` runs up the pier from the square (south-south-west) to the bay (north-north-east), at a bearing of 20.5;
`out` runs to the east side of the pier. The pin is in the middle of the building.
"""


def draw(h):
    s = h.site(20.5, -22.894068, -43.179404)
    part = h.part

    def lerp(pts, a):
        for (a0, y0), (a1, y1) in zip(pts, pts[1:]):
            if a0 <= a <= a1:
                return y0 + (y1 - y0) * (a - a0) / (a1 - a0)
        return pts[0][1] if a < pts[0][0] else pts[-1][1]
    # The roof's half widths on each side, from OpenStreetMap's footprint.
    west = [(-165.4, 0), (-160.8, 6.9), (-41.5, 21.8), (165.4, 10.7), (172.4, 0.6)]
    east = [(-165.4, 0), (-161.6, 7.1), (-41.5, 23.1), (75.2, 15.5), (165.7, 10.2), (172.4, 0.6)]

    def band(a0, a1, f, n=6):
        """The plan between a0 and a1, at f times the roof's width."""
        st = [a0 + (a1 - a0) * i / n for i in range(n + 1)]
        return s.ring([(a, -f * lerp(west, a)) for a in st] + [(a, f * lerp(east, a)) for a in reversed(st)])
    p = []
    # The body, on the pier: the glazed ground floor, then the louvred sides leaning out to the roof edge.
    A0, A1 = -92.0, 118.0
    p.append(part(band(A0, A1, 0.55, 10), 0, 6.0))
    p.append(part(band(A0, A1, 0.72, 10), 6.0, 9.0))
    p.append(part(band(A0, A1, 0.87, 10), 9.0, 12.0))
    p.append(part(band(A0, A1, 1.0, 10), 12.0, 15.0))
    # The beak over Praça Mauá: narrowing and sinking towards its point.
    cuts = [-165.4, -150, -135, -120, -106, A0]
    for a0, a1 in zip(cuts, cuts[1:]):
        m = (a0 + a1) / 2
        top = 9.0 + 6.0 * (m - cuts[0]) / (A0 - cuts[0])
        low = 4.0 + 2.0 * (m - cuts[0]) / (A0 - cuts[0])
        mid = (low + top) / 2
        p.append(part(band(a0, a1, 0.8, 2), low, mid))
        p.append(part(band(a0, a1, 1.0, 2), mid, top))
    # The beak over the bay: level on top, its underside rising, cut off square.
    cuts = [A1, 132, 146, 160, 172.4]
    for a0, a1 in zip(cuts, cuts[1:]):
        m = (a0 + a1) / 2
        low = 6.0 + 3.0 * (m - A1) / (cuts[-1] - A1)
        mid = low + (15.0 - low) * 0.4
        p.append(part(band(a0, a1, 0.8, 2), low, mid))
        p.append(part(band(a0, a1, 1.0, 2), mid, 15.4))
    # Its V-shaped legs, 50 m short of the end, drawn as two posts.
    for o in (-6.5, 6.5):
        p.append(part(s.box(121, 123, o - 1, o + 1), 0, 7.0))
    # The roof: the wings, scalloped segments either side of the spine, and the spine itself.
    a = -140.0
    while a < 158:
        a1 = min(a + 25, 165.0)
        m = (a + a1) / 2
        base = 15.0 if m >= A0 else 9.0 + 6.0 * (m + 165.4) / (A0 + 165.4)
        # each a shallow barrel across the roof, so that seen from the side the segments read as a row of humps
        p.append(part(band(a, a1, 0.95, 2), base, base + 2.5, 2.5, 'round'))
        a = a1
    p.append(part(band(-100, 168, 0.06, 6), 15.0, 18.0))
    p.append(part(band(-150, -100, 0.06, 2), 12.0, 15.5))
    # The ground the building covers: OpenStreetMap's outline of the roof, in metres along and out.
    outline = [(-165.4, -0.1), (-164.0, -3.9), (-162.6, -5.7), (-160.8, -6.9), (-41.5, -21.8), (165.4, -10.7),
               (172.4, -0.6), (165.7, 10.2), (75.2, 15.5), (-41.5, 23.1), (-161.6, 7.1), (-164.3, 4.3), (-165.1, 2.3)]
    # Its mark: the long side, the wings' scallops on top, the beak sinking to the square, the bay end on its legs.
    mark = ['...#..#..#.',
            '..#########',
            '###########',
            '.########..',
            '...#####.#.',
            '...#####.#.']
    # Seen as from over the bay: the camera looks west-south-west at the east side, the bay end to the right.
    return {'o': [s.ring(outline)], 'p': p, 'v': 250, 'g': mark}
