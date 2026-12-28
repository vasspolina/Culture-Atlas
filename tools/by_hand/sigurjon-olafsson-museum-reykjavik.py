"""Sigurjon Olafsson Museum (Listasafn Sigurjons Olafssonar), Laugarnestangi 70, Reykjavik.

The sculptor's home and the studio beside it, rebuilt and enlarged after 1984 by his widow, Birgitta Spur, and opened
as a museum on 21 October 1988 (the museum's own site, lso.is). No architect is named there.

Sources: OpenStreetMap way 94552955 (the outline, no heights); the Esri aerial turned into this frame, which lies about
3.4 m west of the OpenStreetMap outline and was shifted to match it; photographs of the south-east side from Visit
Reykjavik and the Icelandic Art Center; The World of Interiors (the leaning south wall seen end on, and the glazed cafe
over the sea). Measured: the plan. Estimated: every height, scaled from the entrance doors taken as 2.1 m: main walls
5.4 m, glass roofs to 6.8 m, canopy 2.9 m, the house on the north about 3.8 m. The south wall leans back about 20
degrees. The house's shore side was not seen in a photograph.

`along` runs east-south-east (bearing 110.5) with the long south wall; `out` runs south-south-west, away from the shore.
"""


def draw(h):
    s = h.site(110.5, 64.15313, -21.887066)
    part = h.part

    def slope(ring, base, top, roof, bearing):
        return [[ring], base, top, roof, 'skillion', bearing, 0]

    south, west, north, east = 200.5, 290.5, 20.5, 110.5
    p = [
        # The main hall behind the leaning wall, and the recess with the glass doors.
        part(s.box(-8.3, 10.6, 3.4, 10.4), 0, 5.2),
        part(s.box(-6.6, 7.8, -2.0, 3.4), 0, 5.2),
        # The leaning south wall with its band of windows, and the leaning end wall beside the recess.
        slope(s.box(-8.3, 6.3, 10.4, 12.3), 0, 5.2, 5.2, south),
        part(s.box(10.6, 13.3, 5.6, 10.4), 0, 5.5),
        slope(s.box(10.6, 13.3, 10.4, 12.3), 0, 5.5, 5.5, south),
        # The raised middle under the glass, and its two glass ridges, stepped in plan.
        part(s.box(-6.2, 7.8, -2.0, 5.2), 5.2, 5.7),
        slope(s.box(-6.2, 1.0, -1.8, 0.4), 5.7, 6.8, 1.1, north),
        slope(s.box(-6.2, 1.0, 0.4, 2.6), 5.7, 6.8, 1.1, south),
        slope(s.box(-1.2, 7.8, 2.6, 4.6), 5.2, 6.8, 1.1, north),
        slope(s.box(-1.2, 7.8, 4.6, 6.6), 5.2, 6.8, 1.6, south),
        # The glazed cafe over the shore.
        slope(s.box(-8.3, -6.6, -3.0, 3.4), 0, 4.2, 1.4, west),
        # The entrance: a wedge of glass and wall under a deep canopy.
        part(s.ring([(7.8, 2.2), (15.4, 2.2), (11.5, 5.6), (7.8, 5.6)]), 0, 2.3),
        part(s.ring([(7.8, 1.6), (17.4, 1.6), (13.5, 6.0), (7.8, 6.0)]), 2.3, 2.9),
        part(s.ring([(14.2, 1.6), (17.4, 1.6), (17.0, 2.1), (14.2, 2.1)]), 0, 2.3),
        # The old house on the north, turned a little, and the link to it.
        part(s.ring([(-1.7, -14.8), (6.9, -12.3), (3.2, -2.0), (-1.8, -4.0), (-4.0, -7.0)]), 0, 3.8),
        part(s.ring([(-1.8, -4.0), (3.2, -2.6), (1.6, 1.0), (-1.8, 0.0)]), 0, 3.8),
    ]
    mark = ['...####....',
            '..#....#...',
            '.#########.',
            '.#########.',
            '.#.#.#.###.',
            '.#.#.#.###.',
            '###########',
            '###########']
    return {
        'o': [s.ring([(-1.7, -14.8), (6.9, -12.3), (3.0, 1.6), (17.4, 1.6), (13.3, 6.0), (13.3, 12.3), (-8.3, 12.3),
                      (-8.3, -3.0), (-1.8, -3.0), (-1.8, -4.0), (-4.0, -7.0)])],
        'p': p, 'v': 325, 'g': mark}
