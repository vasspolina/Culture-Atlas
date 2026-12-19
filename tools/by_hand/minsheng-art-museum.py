"""Minsheng Art Museum, Shanghai: the China Minsheng Bank Building, 48 Weihai Road, Huangpu (completed January 1999;
architect not published).

The museum has moved several times: Red Town on West Huaihai Road (2008), the former French Pavilion of Expo 2010 in
Pudong (2014 to the end of 2018), an old factory at 210 Wenshui Road, Jing'an (2019), and since May 2024 the fifth and
sixth floors of the bank's own office tower at 48 Weihai Road, west of People's Square (record; Yicai, May 2024). This
draws that tower, the building the record's address names; the Expo pavilion and the factory are no longer its home.

The tower is a 25-storey office block in pale stone with tall strips of blue glass, a rectangular slab standing back
from Weihai Road where the road bends north-east to meet Huangpi North Road. Its top steps: the south-west third of the
slab stops a few storeys short of the rest, and at the step, on the Weihai Road face, a glass cylinder rises past the
roof to a white dome on a ring of columns and a mast. It is known from Huangpi North Road, looking west-south-west, with
the turret on the left.

Sources: the building's letting site (25 floors above ground, one below, 3.5 m storeys, standard floor 1,256.7 m2,
completed January 1999) and its photograph taken from Huangpi North Road; OpenStreetMap way 369317468 ("China
Minsheng Banking Corporation Limited Tower"), a 29.4 by 38.1 m rectangle (1,120 m2, which agrees with the published
floor plate), kept as it is; Esri World Imagery, which shows the slab where OSM puts it. No height is published:
the main roof at 90 m (25 storeys of 3.5 m plus a taller ground floor), the lower third at 76 m, the turret glass to
94 m, the dome to 103 m and the mast to 110 m are estimates read off the photograph by counting storeys.

Frame: origin at the slab's south corner (31.230151, 121.465756). `along` runs north-east along the Weihai Road face
(bearing 61.6) to the east corner at 29.4; `out` runs south-east, toward Weihai Road, so the slab lies at out -38.1..0.
"""


def draw(h):
    s = h.site(61.6, 31.230151, 121.465756)
    P = h.part
    parts = []

    whole = s.box(0, 29.4, -38.1, 0)
    # the slab up to the step, then the higher north-east two thirds
    parts.append(P(s.box(0, 9, -38.1, 0), 0, 76))
    parts.append(P(s.box(9, 29.4, -38.1, 0), 0, 90))
    # a thin parapet band capping each roof
    parts.append(P(s.box(0.4, 9, -37.7, -0.4), 76, 77.5))
    parts.append(P(s.box(9.4, 29, -37.7, -0.4), 90, 91.5))

    # the turret on the Weihai Road face at the step: glass cylinder, ring of columns, dome, mast
    parts.append(P(s.circle(9, -0.5, 3.6), 70, 94))
    parts.append(P(s.circle(9, -0.5, 3.9), 94, 95))
    parts.append(P(s.circle(9, -0.5, 3.4), 95, 98.5))
    parts.append(P(s.circle(9, -0.5, 3.6), 98.5, 103, 4.5, 'dome'))
    parts.append(P(s.circle(9, -0.5, 0.25, 8), 103, 110))

    return {
        'o': [whole],
        'p': parts,
        'v': 255,
        'g': [
            '...#.......',
            '..###......',
            '..#.#####..',
            '.##.#####..',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#########.',
        ],
    }
