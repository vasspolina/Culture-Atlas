"""National Visual Arts Gallery (Balai Seni Visual Negara), 2 Jalan Temerloh, Kuala Lumpur (Mir Shariman, Arkitek MAA,
opened 2000), beside Istana Budaya.

Sources: OpenStreetMap way 428954061 (named, wikidata Q3294835), which outlines only the western third of the building,
and its loose building=roof facets to the east; Esri World Imagery at zoom 19, from which the whole roof was traced; the
photographs on Wikimedia Commons "Balai Seni Negara.jpg" (the south-east front from Jalan Temerloh, after the roof was
re-clad in dark shingles, two lattice masts on the ridge) and "Balai Seni Lukis Negara 2007 13 pano.jpg" and
"... 2007 1.jpg" (the steep hip end with its glazed triangle, lower side roofs in front). No dimensions are published:
everything is measured from the imagery (plan) or estimated from the photographs (heights): eaves about 11 m (three
storeys), the ridge about 30 m, the masts to about 38 m. The roof is one great hipped roof about 92 m by 68 m whose
25 m ridge runs between the two masts; lower flat-roofed wings ring it on the north-west, the two ends and the front.
`along` runs with the ridge towards the north-east (bearing 53); `out` runs square to it, towards Jalan Temerloh
(south-east). The origin is the middle of the ridge, halfway between the masts.
"""


def draw(h):
    s = h.site(53, 3.173812, 101.705192)
    part = h.part
    p = []
    # The great roof over the galleries and the spiral ramp: walls to the eaves, then the hipped roof to the ridge.
    p.append(part(s.box(-46, 46, -34, 34), 0, 30.0, 19.0, 'hipped'))
    # The lower wing along the north-west side, under a flatter roof.
    p.append(part(s.ring([(-41, -37.5), (-14.7, -50.3), (29.2, -36.8), (44, -33), (-44, -33)]), 0, 8.0))
    # The two ends beyond the hips.
    p.append(part(s.ring([(45, -24), (56, -20.3), (52.6, 23.8), (45, 27)]), 0, 9.0))
    p.append(part(s.ring([(-45, -28), (-45.9, -26.2), (-51.7, 19.8), (-45, 30)]), 0, 9.0))
    # The front on Jalan Temerloh: the block with the name and its glazed upper floor, the entrance lobby and its
    # glass canopy, and the low white range to the north-east.
    p.append(part(s.box(-33, -17, 33, 45), 0, 10.5))
    p.append(part(s.box(-17, -6, 33, 44), 0, 7.0))
    p.append(part(s.box(-19, 2, 44, 54), 5.6, 6.2))
    p.append(part(s.box(4, 36, 33, 39), 0, 5.0))
    # The lattice masts at the two ends of the ridge.
    for a in (-12.5, 12.5):
        p.append(part(s.box(a - 1.0, a + 1.0, -1.0, 1.0), 28.0, 38.0, 4.0, 'pyramidal'))
    outline = [(-41, -37.5), (-14.7, -50.3), (29.2, -36.8), (56, -20.3), (52.6, 23.8), (24.6, 36.2), (5, 40), (2, 44),
               (2, 54), (-19, 54), (-19, 45), (-33, 45), (-44, 34), (-51.7, 19.8), (-45.9, -26.2)]
    # Its mark: the steep dark roof with a mast at each end of the ridge, the front block low beneath it.
    mark = ['..#.....#..',
            '..#.....#..',
            '..#######..',
            '.#########.',
            '.#########.',
            '###########',
            '###########',
            '.#.#...#.#.',
            '.#.#...#.#.']
    # Seen from Jalan Temerloh, as in the photographs: the camera looks north-west at the front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 323, 'g': mark}
