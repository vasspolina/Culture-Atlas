"""Misk Art Institute: an organisation, drawn as the one building it runs from, the Prince Faisal bin Fahd Arts Hall
on King Saud Road, Riyadh (opened 1985 as the Fine Arts Hall by royal decree of King Fahd; reopened by the Institute
in December 2019). Architect not found.

Two storeys of brick and glass stand back under a thick, flat white roof that reaches out on every side. A flat canopy
covers the door in the middle of the front; a footbridge leads to it over a sunken yard that lights the basement.

Sources: OpenStreetMap way 1151252922 (building) inside way 1151252921 (the site, named Prince Faisal bin Fahd Arts
Hall); the Esri World Imagery aerial, which shows the white roof, the bridge and the yard; Arab News (31 Dec 2019) for
the 5,600 m2. Photographs: the institute's own site, its events site (the north-west front and a corner), a picture
with the hall's name on the roof edge of one end, and Destination KSA. The dark band along the front that an earlier
drawing took for an arcade is the yard in shadow.
Measured: the roof, 55 by 28 m (the mapped outline). Scaled from the head-on photograph of the end, with the roof at
28 m: walls about 3 m in from the roof edge, the roof's edge 1.8 m deep, the top 9.8 m above the terrace. Estimated: the
canopy's width and height, and the overhang at the two ends. The plant on the roof, the yard and the bridge are left out.

Frame: `along` runs north-east (54 degrees) along the front from the roof's west corner, `out` runs south-east
into the building.
"""


def draw(h):
    s = h.site(54, 24.663724, 46.6898948)          # the mapped block's west corner
    roof = s.box(0, 55, 0, 28)
    return {
        'o': [roof],
        'p': [
            h.part(s.box(3, 52, 3, 25), 0, 8),          # two storeys of brick and glass
            h.part(roof, 8, 9.8),                       # the overhanging roof
            h.part(s.box(21.8, 30.8, -1, 3), 3.1, 3.7),   # the canopy over the door
        ],
        'v': 120,                                   # the front and the south-west end, as in the photographs
        'g': [
            '...........',
            '###########',
            '###########',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.#########.',
            '.#.##.##.#.',
            '.#.##.##.#.',
        ],
    }
