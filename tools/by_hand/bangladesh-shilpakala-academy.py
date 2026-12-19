"""Bangladesh Shilpakala Academy, Segunbagicha, Dhaka: the National Art Gallery building (Jatiya Chitrashala).

The record's pin stands in the trees in the middle of the academy's walled campus, on no building. The building drawn is
the National Art Gallery, the academy's gallery block on the west side of the campus, where the Dhaka Art Summit is held
(OpenStreetMap way 297636209, six levels, with the node "National Art Gallery" inside it). The other blocks on the
campus (Jatiyo Natyashala, the national theatre, to the east; the music, recitation and dance centre to the south) are
not drawn. No architect or date found.

Sources: OpenStreetMap's outline (taken as it is: the ground the building covers); Esri World Imagery at zoom 19, which
shows a flat roof with a raised block in its northeast quarter, a band of four north-light skylights in its south half
and a small machine room, and the east facade with ribbon windows; two photographs on Wikimedia Commons ("জাতীয়
চিত্রশালা.jpg", "জাতীয় চিত্রশালা ৭.jpg"): a plain white concrete block with ribbon windows and a set-back roof storey,
and on the south front a chamfered block of three storeys bridging the drive on two columns, the gallery's name on it.
No height is published; all heights are estimates: the main block 21 m (OpenStreetMap's six levels), the roof storey to
25 m, the bridge block from 5 m to 17 m (three storeys over the passage, below the main roof in the photograph), the
half-round bay on the west side 9 m (it leans less than the main block in the aerial view).

`along` runs east along the south front from the southwest corner (bearing 95); `out` runs south, so the main block
lies at out -62 to 2 and the bridge block projects south to out 12.
"""


def draw(h):
    s = h.site(95, 23.7343655, 90.4040487)
    part = h.part
    p = []
    # The main block, as OpenStreetMap outlines it without the bridge and the west bay.
    p.append(part(s.ring([(0, 0), (23.0, 0.6), (36.7, 1.9), (63.0, 1.7), (62.6, -58.1), (56.3, -62.6), (50.3, -62.6),
                          (45.5, -59.2), (1.6, -60.4), (1.0, -40.1), (0.6, -22.9)]), 0, 21.0))
    # The half-round bay on the west side.
    p.append(part(s.ring([(1.0, -40.1), (-3.4, -39.0), (-5.7, -36.2), (-6.7, -30.6), (-4.9, -25.3), (0.6, -22.9)]), 0, 9.0))
    # The bridge block on the south front: three storeys with chamfered outer corners over the drive, on two columns.
    p.append(part(s.ring([(23.0, 0.6), (22.9, 8.0), (26.4, 12.2), (33.7, 12.1), (36.8, 7.7), (36.7, 1.9)]), 5.0, 17.0))
    for a in (26.5, 33.5):
        p.append(part(s.box(a - 0.5, a + 0.5, 9.8, 10.8), 0, 5.0))
    # The set-back roof storey in the northeast quarter, its southwest corner cut on the diagonal.
    p.append(part(s.ring([(31.5, -55.4), (56.0, -56.0), (55.0, -29.0), (44.7, -29.0), (31.5, -46.0)]), 21.0, 25.0))
    # Four north-light skylights in the south half of the roof, rising to the south.
    for i in range(4):
        o = -23.5 + 5.0 * i
        p.append(part(s.box(27.0, 48.0, o, o + 5.0), 21.0, 23.2, 2.2, 'skillion'))
    # The machine room beside them.
    p.append(part(s.box(19.8, 26.5, -13.5, -5.5), 21.0, 24.0))
    o = [s.at(a, b) for a, b in [(0, 0), (23.0, 0.6), (22.9, 8.0), (26.4, 12.2), (33.7, 12.1), (36.8, 7.7), (36.7, 1.9),
                                 (63.0, 1.7), (62.6, -58.1), (56.3, -62.6), (50.3, -62.6), (45.5, -59.2), (1.6, -60.4),
                                 (1.0, -40.1), (-3.4, -39.0), (-5.7, -36.2), (-6.7, -30.6), (-4.9, -25.3), (0.6, -22.9)]]
    # Its mark: the white block with its ribbon windows and roof storey, the bridge over the drive in front.
    mark = ['......####.',
            '.#########.',
            '.#.......#.',
            '.#########.',
            '.#.......#.',
            '.#########.',
            '...#####...',
            '...#...#...',
            '...#...#...']
    # Seen from the campus to the southeast: the south front with the bridge and the long east side.
    return {'o': [o + [o[0]]], 'p': p, 'v': 330, 'g': mark}
