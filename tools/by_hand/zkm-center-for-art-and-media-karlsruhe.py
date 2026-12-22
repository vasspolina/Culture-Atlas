"""ZKM | Zentrum für Kunst und Medien, Lorenzstraße 19, Karlsruhe: the Hallenbau (former "Hallenbau A" of the
Deutsche Waffen- und Munitionsfabriken, Philipp Jakob Manz, 1915-18; converted by Schweger + Partner, opened 1997),
with the ZKM's blue glass Kubus (Schweger + Partner, 1997) on its east forecourt.

The record is an organisation, and the building it stands for is the Hallenbau: the ZKM is its namesake and largest
user and the Kubus is the ZKM's own. The hall is shared with the Städtische Galerie (Kunstmuseum Karlsruhe, south
end) and the Staatliche Hochschule für Gestaltung (north half). No other record in the atlas sits in it, and no other
drawing covers it, so the whole hall is drawn here; a later record for the Städtische Galerie or the HfG should reuse
this file.

Sources: OpenStreetMap ways 224089407 (Kunstmuseum), 224089408 (Lichthof 8+9), 224089410 (ZKM), 23855655 (HfG),
224089409 (Lichthof 1+2), all 26 m, and 170002294 "Kubus" (17.3 m). Their joined outline is taken as right: it
measures 314 by 57 m, against the published 312 by 56.4 m and 25.8 m high (ZKM); BLB Karlsruhe gives 312 x 54 x 25 m.
Published (karlsruhe-erleben.de, Heidelberg Denkmalpflege journal): ten glass-roofed light courts in a row between two
long wings, eleven cross ranges, six risalits holding the stairs. Photographs seen: Wikimedia Commons "Hallenbau A,
Karlsruhe 20230828 181229" (north end and east side), "ZKM-Karlsruhe-Panorama-Foto-Achim-Mende" and
"ZKM-Karlsruhe-Außenansicht-Achim-Mende" (Kubus against the east front), "Landappbw 156533 1819 ZKM Karlsruhe" (a
court's pitched glass roof from inside). They show four storeys under a steep red tiled roof with dormers, gabled
pavilions at the four corners, and pedimented five-storey risalits on the east side; the six bumps of 1.8 m on the
mapped east wall, every 60 m, are those risalits. Estimated: eaves 17.5 m, wing ridges 24.5 m, risalit ridges 25.8 m
(the published height), wing depth 13 m (the corner pavilions' mapped width), cross ranges 6 m deep and flat at the
eaves, court glass roofs 17.5 to 21 m, Kubus 26 m square at the mapped 17.3 m (level with the eaves in the photos).
The small wing mapped at the south end (out 38.8-44.2) is drawn as a flat four-storey box. The pin stands on the
Kubus.

Frame: h.site(3.8) at the hall's south-west corner: `along` runs north-north-east up Lorenzstraße (0 at the south
end, 314.4 at the north end), `out` runs east-south-east across the hall (0 at the Lorenzstraße wall, 57.4 at the
east wall), in metres.
"""

LAT, LON, BEARING = 49.000178, 8.383085, 3.8
L, W = 314.4, 57.4           # mapped length and width
D = 13.0                     # wing depth
EAVE, RIDGE, RISALIT = 17.5, 24.5, 25.8
RISALITS = [(0.6, 13.8), (60.9, 74.0), (120.8, 134.0), (181.1, 194.1), (241.1, 254.2), (301.1, 314.3)]


def draw(h):
    s = h.site(BEARING, LAT, LON)
    part = h.part
    p = []
    end = 16.0                                    # corner pavilions' length along
    # Long wings, west (Lorenzstraße) and east, between the corner pavilions: ridges run along.
    for o0, o1 in ((0, D), (W - D, W)):
        p.append(part(s.box(end, L - end, o0, o1), 0, RIDGE, RIDGE - EAVE, 'gabled'))
    # West corner pavilions, 0.6 m proud of Lorenzstraße, gables to the ends (the east corners are risalits).
    for a0, a1 in ((0, end), (L - end, L)):
        p.append(part(s.box(a0, a1, -0.6, D), 0, RISALIT, RISALIT - EAVE - 1.0, 'gabled'))
    # East wing ends behind the corner risalits.
    for a0, a1 in ((0, end), (L - end, L)):
        p.append(part(s.box(a0, a1, W - D, W), 0, RIDGE, RIDGE - EAVE, 'gabled'))
    # End ranges between the pavilions: ridges run across.
    for a0, a1 in ((0, D), (L - D, L)):
        p.append(part(s.box(a0, a1, D, W - D), 0, RIDGE, RIDGE - EAVE, 'gabled'))
    # East risalits: five storeys under a pediment facing the forecourt.
    for a0, a1 in RISALITS:
        p.append(part(s.box(a0, a1, W - D - 2.0, W + 1.8), 0, RISALIT, RISALIT - 20.0, 'gabled'))
    # Ten courts under pitched glass and nine flat cross ranges between them.
    span = 6.0
    court = (L - 2 * D - 9 * span) / 10
    a = D
    for i in range(10):
        p.append(part(s.box(a, a + court, D, W - D), 0, 21.0, 3.5, 'gabled'))
        a += court
        if i < 9:
            p.append(part(s.box(a, a + span, D, W - D), 0, EAVE, 0, 'flat'))
            a += span
    # Small wing on the south end.
    p.append(part(s.box(-3.5, 0, 38.8, 44.2), 0, EAVE, 0, 'flat'))
    # The Kubus and its glass link to the hall.
    kubus = s.box(84.2, 110.6, 62.7, 89.0)
    p.append(part(kubus, 0, 17.3, 0, 'flat'))
    p.append(part(s.box(105.7, 107.9, W, 62.7), 0, 6.0, 0, 'flat'))

    pts = [(0, -0.6), (L, -0.6), (L, W)]
    for a0, a1 in reversed(RISALITS):
        pts += [(a1, W), (a1, W + 1.8), (a0, W + 1.8), (a0, W)]
    pts += [(0, W), (0, 44.2), (-3.5, 44.2), (-3.5, 38.8), (0, 38.8)]
    hall = s.ring(pts)
    o = [hall, kubus]

    # Its mark: the long hall with its pedimented risalits, and the glass cube in front.
    mark = ['...........',
            '.#...#.....',
            '###.###....',
            '#######....',
            '#######.###',
            '#######.###',
            '#######.###',
            '###########']
    # The east front with the Kubus faces east-south-east: the camera looks west-north-west.
    return {'o': o, 'p': p, 'v': 274, 'g': mark}
