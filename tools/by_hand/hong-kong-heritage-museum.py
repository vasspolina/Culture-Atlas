"""Hong Kong Heritage Museum, 1 Man Lam Road, Sha Tin (Architectural Services Department; opened 16 December 2000).

A long block on the north bank of the Shing Mun River, laid out like a siheyuan: two rows of tall gallery wings with
orange tiled roofs, joined across the north end by a cross wing and across the south end by lower roofs, round an open
paved court. Each wing ends in a gable over an eave that wraps round it (seen in the river views as triangles over
a skirt). In front of the south end, a glazed ground floor faces the riverside terrace.

Sources: OpenStreetMap's outline (relation 1846636, an outer ring and the court as an inner ring); Esri World Imagery
at zoom 19, resampled into this file's frame, for the roofs: three wings on the west side, three on the east, the
north cross wing, a lower pavilion in front of it, a flat grey block at the north-west corner, two low cross roofs at
the south corners and two lower ones between them; Wikimedia Commons "Hong Kong Heritage Museum Front.jpg" (from Man
Lam Road), "Hong Kong Heritage Museum 01.jpg" and "Shing Mun River Mid Stream Heritage Museum 2013.jpg" (river views
from the east), "HKHM Courtyard 2016.jpg" (the open court, its small tiled porch and the sculpture also seen from
above). No published heights or plan dimensions were found. Plan positions are read from the imagery to about 1 to 2 m;
all heights are estimates from the photographs (four to five storeys): gallery wings 19 m at the eaves and 26 m at the
ridge, the lower end roofs 13 m and 18 m, the middle south roofs lower again, the north-west block 11 m.

`along` runs north-north-west (bearing 338) up the length of the building, from the river front (along = -85) to the
north-west block (along = 57); `out` runs east-north-east across it, from the west side (out = -55) to the east side
(out = 37). The origin is the pin, which stands on the building, on the flat band between the two court areas.
"""


def draw(h):
    s = h.site(338)
    part = h.part
    p = []

    def wing(a0, a1, o0, o1, eave, ridge):
        """A wing with a gabled roof over an eave that projects a little all round."""
        p.append(part(s.box(a0, a1, o0, o1), 0, eave - 0.6))
        p.append(part(s.box(a0 - 1.2, a1 + 1.2, o0 - 1.2, o1 + 1.2), eave - 0.6, eave))
        p.append(part(s.box(a0, a1, o0, o1), eave, ridge, ridge - eave, 'gabled'))

    # The west row of gallery wings, ridges along the building.
    wing(11, 42.5, -54, -30, 19, 26)
    wing(-30, 10, -54.5, -25.5, 19, 26)
    wing(-64, -30, -53.5, -23, 19, 26)
    # The east row.
    wing(14, 44, 9, 31, 19, 26)
    wing(-28, 14, 5.5, 35.5, 19, 26)
    wing(-61, -28, 6, 36.5, 19, 26)
    # The north cross wing between the two rows, ridge across.
    wing(26.5, 44.5, -30, 9, 19, 26)
    # In front of it to the north, the lower pavilion, ridge across.
    wing(44.5, 53, -31, 7, 13, 18)
    # The flat grey block at the north-west corner (the theatre side), under the pavilion's west end.
    p.append(part(s.box(42.5, 57, -56.5, -31), 0, 11))
    # Between the court areas, a flat band; the north court area as a low flat roof.
    p.append(part(s.box(0, 11, -25.5, 5.5), 0, 15))
    p.append(part(s.box(11, 26.5, -30, 9), 0, 5))
    # The open court (along -45 to 0) is left empty but for its small tiled porch on the north side.
    p.append(part(s.box(-5, 0, -13, -7), 0, 4.5, 1.5, 'hipped'))
    # The south end: the lower cross wing closing the court, then two lower roofs at the corners and one between.
    wing(-60, -45, -23, 6, 14, 19)
    wing(-77, -64, -50, -23, 13, 18)
    wing(-73, -61, 6, 36.5, 13, 18)
    wing(-72, -60, -19, 4, 9, 13)
    # The glazed ground floor along the river terrace, and the flat lobby between the corner blocks.
    p.append(part(s.box(-85, -77, -48, -24), 0, 5))
    p.append(part(s.box(-82, -73, 6, 36), 0, 5))
    p.append(part(s.box(-88, -72, -21, 4), 0, 6))

    # The ground: OpenStreetMap's outer ring, in metres east and north of the pin.
    outline = [(-11.7, -97.8), (26.3, -80.4), (70.5, -60.2), (35.8, 11.1), (31.2, 9.0), (15.1, 40.0), (7.1, 36.3),
               (4.3, 42.0), (-28.8, 48.7), (-71.2, 28.5)]
    o = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in outline]
    # The river front: two tall gabled wings over their wrapped eaves, the lower roofs and glazed floor between.
    mark = ['...........',
            '..#.....#..',
            '.###...###.',
            '#####.#####',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.']
    # Seen from the river bank to the south-east, as in the river views: the camera looks north-west.
    return {'o': [o + [o[0]]], 'p': p, 'v': 320, 'g': mark}
