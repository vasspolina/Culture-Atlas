"""Sompo Museum of Art, 1-26-1 Nishi-Shinjuku (Taisei Design, lead architect Yasuaki Nakafuji; opened 2020).

The museum's own building, a free-standing slab at the east foot of the Sompo Japan headquarters tower (Uchida Sozo,
1976; the tower is not drawn). Taken from the architect's drawings published by ArchDaily (site plan, 1F and 3-5F plans,
east-west and north-south sections, four elevations) and checked against four Wikimedia Commons photographs ("Sompo
Museum of Art 2024-01-25.jpg" from the northeast, "Sompo shinjuku 240125.jpg" and "Sompo museum 202002.jpg" from the
Shintoshin footbridge to the north-northeast, "Sompo japan museum of arts shinjuku.jpg" from the southeast).
Published: six storeys and a basement; 1FL to the top of the parapet 38.705 m (1F 4.255, 2F 6.65, 3F to 6F 5.5 each,
roof to parapet 5.8); 3,955 m2 of floor; walls of 12 mm steel plate with vertical weld-bead stripes. Measured off the
drawings (scaled by the 38.705 m dimension): 13.6 m deep east to west throughout; about 37 m long at the ground and
43.6 m at mid-height, where the north and south ends bulge out; the top wavy, between about 36.5 and 38.7 m. The
street face (east) is three steel pieces: a tapering blade at each end that stands about 0.4 m proud, and between
them a broad middle piece lifted over the glazed ground floor; the seams between them curve. OpenStreetMap's way
572498043 (about 47 by 24 m) traces the museum's site, with the paved forecourt on its street side; the building
stands in its western part, its west wall about 1 m inside the site line by the tower, as the 1F plan shows.
`along` runs north-northeast up the tower side from the site's south corner; `out` runs east, from the tower side
toward the street.
"""


def draw(h):
    s = h.site(18.5, 35.6924151, 139.6963358)
    part = h.part
    W0, W1 = 0.8, 14.4               # west and east walls (out)
    k, c = 13.5, 1401.5              # drawing pixels per metre, and the pixel of the ground floor's middle
    mid = 25.0                       # the ground floor's middle (along)

    def a(px):
        return mid + (px - c) / k

    def lerp(pts, z):
        for (z0, x0), (z1, x1) in zip(pts, pts[1:]):
            if z0 <= z <= z1:
                return x0 + (x1 - x0) * (z - z0) / (z1 - z0)
        return pts[-1][1] if z > pts[-1][0] else pts[0][1]

    # The outline of the east elevation, as (height m, drawing pixel): south end, the two seams, north end.
    south = [(0, 1158), (5, 1130), (11, 1100), (18.4, 1092), (25.8, 1100), (31.7, 1120), (36.1, 1145), (38.7, 1165)]
    seam1 = [(0, 1158), (5.8, 1150), (9.5, 1165), (14.7, 1190), (21.3, 1215), (29.5, 1235), (38.7, 1240)]
    seam2 = [(0, 1600), (8, 1560), (20, 1565), (38.7, 1580)]
    north = [(0, 1645), (6.5, 1660), (14.7, 1675), (21.3, 1680), (29.5, 1672), (35.4, 1655), (38.7, 1635)]

    p = []
    # The glazed ground floor and cafeteria storey under the middle piece.
    p.append(part(s.box(a(1158), a(1600), W0 + 0.3, W1 - 0.6), 0, 8.0))
    bands = [0, 2.5, 5, 8, 12, 17, 25, 31, 34.5, 36.5]
    for z0, z1 in zip(bands, bands[1:]):
        z = (z0 + z1) / 2
        sa, s1, s2, na = a(lerp(south, z)), a(lerp(seam1, z)), a(lerp(seam2, z)), a(lerp(north, z))
        if s1 - sa > 0.5:                                   # the south blade
            p.append(part(s.box(sa, s1, W0, W1), z0, z1))
        if z0 >= 8:                                         # the middle piece, a little behind the blades
            p.append(part(s.box(s1, s2, W0 + 0.4, W1 - 0.4), z0, z1))
        if na - s2 > 0.5:                                   # the north blade
            p.append(part(s.box(s2, na, W0, W1), z0, z1))
    # The wavy top: the middle piece's crest, and the two blades rising to the parapet's highest points at 38.7 m.
    p.append(part(s.box(a(1250), a(1560), W0 + 0.4, W1 - 0.4), 36.5, 37.4))
    p.append(part(s.box(a(1160), a(1240), W0, W1), 36.5, 38.7))
    p.append(part(s.box(a(1580), a(1645), W0, W1), 36.5, 38.7))

    # The ground it covers, as seen from above: the widest outline, at mid-height.
    o = s.box(a(1092), a(1680), W0, W1)
    # Its mark: the east elevation, two blades round the broad middle piece, lifted over the glazed ground floor.
    mark = ['.#.......#.',
            '##.#####.##',
            '##.#####.##',
            '##.#####.##',
            '##.#####.##',
            '##.#####.##',
            '.#.#####.#.',
            '.#.......#.',
            '..##...##..',
            '..##...##..']
    # Seen across the forecourt from the street, as in the east elevation: the camera looks west.
    return {'o': [o], 'p': p, 'v': 280, 'g': mark}
