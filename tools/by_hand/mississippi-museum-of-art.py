"""Mississippi Museum of Art, 380 South Lamar Street / 201 East Pascagoula Street, Jackson, Mississippi.

The museum moved in 2007 into the city's Mississippi Arts Pavilion, a single-storey exhibition hall of about 54,000 sq ft
(Dale and Associates' project page), converted by Madge Bemiss Architect (now Baskervill) of Richmond with Dale and
Associates of Jackson. The conversion added the front porch, a deep flat canopy on brick piers along the entrance, and
raised the roof over the entrance into a glazed public room. The Art Garden (2011) on its west and north is not a
building and is not drawn; neither is Thalia Mara Hall, which stands against its north side.

Sources: OpenStreetMap way 129792570 (outline traced from Bing, a few metres east of the building); the Esri World
Imagery aerial, from which the positions here are measured: a long flat box, a raised block at its north-west corner
with a lighter band (the canopy) along its west and north sides, and a low service strip on the east end. Photographs
seen: Wikimedia Commons "Jackson December 2018 50 (Mississippi Museum of Art)" and "Mississippi Museum of Art and The
Art Garden at the Mississippi Museum of Art", and Baskervill's night view of the porch (archinect). They show the entrance
facing the garden to the west-north-west, the glazed room over the porch with a projecting flat roof, the canopy
wrapping its corner, and the brick hall running on to the south at about canopy height.
Published: the floor area. Estimated: every height, from the photographs (storefront and piers for scale): canopy top
about 5.4 m, the hall's parapet about 7 m, the glazed room's roof about 10.5 m; plan sizes from the aerial
(hall about 112 by 47 m, glazed room about 30 by 23 m).

Frame: h.site(9) at the hall's south-west corner: `along` runs north-north-east up the entrance front, `out` runs
east-south-east into the building, in metres.
"""

LAT, LON = 32.296127, -90.186285


def draw(h):
    s = h.site(9, LAT, LON)
    part = h.part
    p = []
    # The exhibition hall: one long flat brick box.
    p.append(part(s.box(0, 47.3, 0, 112), 0, 7.0))
    # Low service strip and dock on the east end.
    p.append(part(s.box(18.5, 40.5, 112, 117.5), 0, 4.0))
    # The raised public room over the porch, glazed, under a flat roof that overhangs it.
    p.append(part(s.box(28.5, 51.5, -1.5, 29), 0, 9.8))
    p.append(part(s.box(27.3, 52.7, -2.7, 30.2), 9.8, 10.5))
    # The porch: a deep flat canopy wrapping the room's west and north sides, on brick piers.
    p.append(part(s.box(20, 58, -8.5, -1.5), 4.8, 5.4))
    p.append(part(s.box(51.5, 58, -1.5, 33), 4.8, 5.4))
    for a in (21.5, 33, 44.5, 56):
        p.append(part(s.box(a - 0.6, a + 0.6, -8.0, -6.8), 0, 4.8))
    for o in (10, 21, 31.5):
        p.append(part(s.box(56.2, 57.4, o - 0.6, o + 0.6), 0, 4.8))
    o = [s.ring([(0, 0), (0, 112), (18.5, 112), (18.5, 117.5), (40.5, 117.5), (40.5, 112), (47.3, 112),
                 (47.3, 29), (51.5, 29), (51.5, -1.5), (28.5, -1.5), (28.5, 0)])]
    # Its mark: the porch canopy on piers, the glazed room above it under its flat roof.
    mark = ['..#######..',
            '...#.#.#...',
            '...#####...',
            '###########',
            '.#...#...#.',
            '.#...#...#.',
            '###########']
    # Seen from the garden, looking east-south-east at the porch and its glazed room.
    return {'o': o, 'p': p, 'v': 110, 'g': mark}
