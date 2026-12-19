"""Milwaukee Art Museum, 700 N Art Museum Drive: the Milwaukee County War Memorial Center (Eero Saarinen, 1957), the
Kahler Building (David Kahler, 1975), the Quadracci Pavilion (Santiago Calatrava, 2001) and the East End entrance (HGA,
James Shields, 2015).

Sources: OpenStreetMap's outlines of the three buildings and of the pavilion's parts (ways 403894584, 403895414,
446874803, 446876829, 700599320, 446876830 and the two Burke Brise Soleil wings 700599344/5), which an Esri aerial shows
to be right; photographs on Wikimedia Commons ("Milwaukee Museum from south-west.jpg" with the wings open, "Milwaukee
Boat Line tour July 2022 31" from the lake with the wings shut, "Milwaukee Art Museum from the North IMG 4149", and
"Milwaukee July 2022 076 (Milwaukee County War Memorial)" from the south); the Quadracci Pavilion's Wikipedia article.
Published: Windhover Hall 27.4 m from floor to glass, the brise soleil's wingspan 66 m, its fins 8 to 32 m long. The
plan of the wings and the spine is OpenStreetMap's. Estimated from the photographs: the galleria 9 m, the pavilion's base
and prow 10.5 m, the glass hall's stepped tent, the spine rising eastward from 18 m to 30 m with its spike to 37 m, the
open wings rising about 8 m to their tips, the War Memorial's podium 14 m with its cantilevered square ring of two
storeys from 18 to 27.5 m around the memorial court, the Kahler Building 10.5 m.

`along` runs east, with the Wisconsin Avenue axis that the Reiman bridge, the hall and the spine follow (bearing 86);
`out` runs south along the lakefront, square to it; the pin is the origin. The galleria runs from out = -48 (the War
Memorial) to out = 50 (the hall); the spine lies at out = 58.5. The Reiman bridge and its mast are not drawn.
"""


def draw(h):
    s = h.site(86)
    part = h.part
    k = s.k
    lat, lon = s.lat, s.lon

    def en(pts):
        r = [[round(lon + e / k, 6), round(lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    # OpenStreetMap's outlines, in metres east and north of the pin.
    quadracci = [(-23.0, 46.4), (16.6, 49.3), (16.9, 46.1), (22.7, -38.2), (24.0, -38.1), (24.6, -48.5), (29.8, -48.9),
                 (38.7, -50.4), (43.9, -51.6), (48.8, -53.1), (52.1, -55.2), (50.0, -57.5), (44.2, -60.3), (37.9, -62.7),
                 (29.7, -65.2), (25.9, -66.2), (26.7, -77.7), (26.7, -81.1), (12.7, -107.6), (10.8, -110.7), (8.6, -111.8),
                 (6.2, -111.7), (4.2, -109.9), (-5.3, -96.7), (-11.8, -87.8), (-14.0, -83.1), (-14.3, -77.8), (-14.9, -69.3),
                 (-22.0, -69.2), (-28.5, -67.7), (-34.2, -65.8), (-36.4, -64.6), (-36.8, -59.1), (-34.7, -58.0),
                 (-29.4, -55.3), (-24.9, -53.4), (-21.1, -52.2), (-16.2, -51.6), (-22.4, 38.1)]
    memorial = [(-44.0, 51.4), (-46.8, 56.3), (-49.5, 92.9), (-47.1, 93.0), (-46.7, 103.7), (-33.4, 104.7), (-33.0, 99.1),
                (-27.2, 99.5), (-27.5, 103.3), (-3.1, 105.1), (-3.3, 108.0), (8.3, 108.9), (12.7, 49.0), (-23.0, 46.4),
                (-43.6, 44.9)]
    kahler = [(12.7, 49.0), (8.3, 108.9), (58.0, 112.5), (57.8, 115.7), (74.0, 116.9), (78.9, 50.6), (62.6, 49.3),
              (62.4, 52.7), (12.7, 49.0)][:-1]
    galleria = [(-16.2, -51.6), (24.6, -48.5), (24.0, -38.1), (22.7, -38.2), (16.9, 46.1), (16.6, 49.3), (-23.0, 46.4),
                (-22.4, 38.1)]
    # The pavilion's base under the hall: the bridge landing to the west, the prow to the east, as a lens.
    lens = [(-16.2, -51.6), (24.6, -48.5), (29.8, -48.9), (38.7, -50.4), (43.9, -51.6), (48.8, -53.1), (52.1, -55.2),
            (50.0, -57.5), (44.2, -60.3), (37.9, -62.7), (29.7, -65.2), (25.9, -66.2), (-14.9, -69.3), (-22.0, -69.2),
            (-28.5, -67.7), (-34.2, -65.8), (-36.4, -64.6), (-36.8, -59.1), (-34.7, -58.0), (-29.4, -55.3), (-24.9, -53.4),
            (-21.1, -52.2)]
    south = [(24.5, -66.3), (25.2, -74.4), (23.2, -78.0), (15.5, -91.4), (12.5, -95.4), (8.5, -98.7), (5.2, -99.4),
             (0.8, -96.8), (-1.2, -95.0), (-14.3, -77.8), (-14.9, -69.3)]

    p = []
    # The Quadracci Pavilion: the galleria running north to the War Memorial, the lens-shaped base with its prow, the
    # low pointed wing to the south and the terrace round it.
    p.append(part(en(quadracci[15:28]), 0, 1.5))
    p.append(part(en(galleria), 0, 9.0))
    p.append(part(en(lens), 0, 10.5))
    p.append(part(en(south), 0, 8.0))
    # Windhover Hall: the glass tent over the base, stepping in to its peak under the east end of the spine.
    for z0, z1, a0, a1, o0, o1 in ((10.5, 14, -24, 34, 50.5, 66.5), (14, 18, -16, 26, 52, 65), (18, 22, -8, 20, 54, 63),
                                   (22, 25, -1, 15, 55.5, 61.5), (25, 28, 4, 12, 57, 60)):
        p.append(part(s.box(a0, a1, o0, o1), z0, z1))

    # The Burke Brise Soleil, open: a spine rising eastward along the ridge, and a wing to each side whose fins grow
    # from about 4 m at the west end to 33 m at the east end (OpenStreetMap's plan), rising to their tips.
    so = 58.5

    def zs(a):
        return 18.0 + (a + 11.5) * 0.6

    for a0, a1 in ((-11.5, -6.5), (-6.5, -1.5), (-1.5, 3.5), (3.5, 9.0)):
        p.append(part(s.box(a0, a1, so - 1, so + 1), zs(a1) - 2.2, zs(a1)))
    for a0, a1, z0, z1 in ((9.0, 10.5, 29.0, 32.0), (10.5, 12.0, 31.0, 34.5), (12.0, 13.2, 33.5, 37.0)):
        p.append(part(s.box(a0, a1, so - 0.6, so + 0.6), z0, z1))
    fan = [(-11.5, 4), (-7.5, 12), (-2.0, 20.5), (2.3, 26.3), (5.5, 30.5), (9.0, 33)]

    def reach(a):
        for (x0, y0), (x1, y1) in zip(fan, fan[1:]):
            if x0 <= a <= x1:
                return y0 + (y1 - y0) * (a - x0) / (x1 - x0)
        return 0

    rise = 0.42                   # the wings' rise, metres per metre out from the spine
    for d0, d1 in ((1, 7), (7, 13), (13, 19), (19, 26), (26, 33)):
        xs = [-11.5 + 20.5 * i / 16 for i in range(17)]
        top = [(a, min(d1, reach(a))) for a in xs if reach(a) > d0 + 0.5]
        if reach(9.0) > d0 + 0.5 and top[-1][0] < 9.0:
            top.append((9.0, min(d1, reach(9.0))))
        base = zs((top[0][0] + top[-1][0]) / 2) - 2.0 + rise * d0
        for side in (-1, 1):
            pts = [(a, so + side * d) for a, d in top] + [(top[-1][0], so + side * d0), (top[0][0], so + side * d0)]
            p.append(part(s.ring(pts), round(base, 2), round(base + rise * (d1 - d0) + 0.8, 2)))

    # The War Memorial Center: the stone podium, and over it, on piers, the cantilevered square ring of two storeys
    # round the memorial court; the west side stands on a glazed storey, the south and east arms on piers.
    p.append(part(en(memorial), 0, 14.0))
    A0, A1, O0, O1 = -43.0, 16.0, -107.0, -49.5
    ca0, ca1, co0, co1 = -16.0, 4.0, -94.5, -75.0
    for box in ((A0, ca0, O0, O1), (ca1, A1, O0, O1), (ca0, ca1, O0, co0), (ca0, ca1, co1, O1)):
        p.append(part(s.box(*box), 18.0, 27.5))
    p.append(part(s.box(-42.0, -18.0, -105.0, -51.5), 14.0, 18.0))
    for a, o in ((-8, -51), (2, -51), (12, -51), (14.5, -62), (14.5, -78), (14.5, -94)):
        p.append(part(s.box(a - 0.7, a + 0.7, o - 0.7, o + 0.7), 14.0, 18.0))
    # The Kahler Building, east of it toward the lake, with the 2015 entrance at its east end.
    p.append(part(en(kahler), 0, 10.5))

    # Its mark: the pavilion seen from the west, the two wings spread over the low base.
    mark = ['#.........#',
            '##.......##',
            '.##.....##.',
            '..##...##..',
            '...##.##...',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '###########']
    # Seen from the Cudahy Gardens to the south-west, as in the photographs: the camera looks north-east.
    return {'o': [en(quadracci), en(memorial), en(kahler)], 'p': p, 'v': 45, 'g': mark}
