"""Musee National du Bardo, Tunis: the beylical palace of the Bardo (Grand Palais, second half of the 19th century,
and the Petit Palais, annexed 1899), made a museum in 1888, and the extension by SCPA Codou-Hindley with Amira Nouira
(works 2009 to 2011, opened 2012), about 8,000 m2 of new building on three levels.

There is no saved mapped file for it. OpenStreetMap maps the museum as one multipolygon (relation 2401476, named for the
museum, outer way 179942885, fetched from the OpenStreetMap API on 18 Dec 2026) with no height but three levels, a block
about 100 by 86 m. That outline agrees with the Esri aerial view (the aerial runs about 5 m north and is drawn a little
longer, as tall roofs lean in it), so it is kept as the outline, and the volumes inside it are placed from the aerial
view: the flat roofs of the new wing along the west and north sides, the courts and skylit halls of the palace in the
middle, the large red-tiled hipped roof of the palace hall on the east side with a smaller one beside it, the paler
roof to the north-east, and the green-tiled pyramid roof at the south-east corner. The parliament (the former throne
and justice halls) is the next building to the south and is not drawn. Photographs seen (Wikimedia Commons, category
Exterior of the Bardo National Museum): the new entrance from the north-west and from the lane to its north, the
entrance under its glass wall, the palace's three-storey east front with its blue balconies, the arcaded south porch,
and the published section of the extension project.

Published: the dates, the architects, 8,000 m2 new, 20,000 m2 in all, three levels. No height is published that I
found. Estimated from the photographs: the new wing's walls 15 m, its entrance block rising to 21 m at the north-west
corner over a porch about 10 m wide and 11 m high (scaled from a person standing in it); the palace's three storeys
13 m; the hall under the red roof 17 m to the eaves and 23 m to the ridge (twice the height of the low parts in the
section drawing); the green pyramid 20 m at its top. Plan sizes are measured on the aerial view.
`along` runs east; `out` runs south. Both are counted from the pin, which sits in the middle of the building, so the
north front of the new wing is at out = -48 and the arcaded palace porch at out = 31.
"""

OUTLINE = [[10.1344349, 36.8096495], [10.1344348, 36.8096754], [10.1337868, 36.8096984], [10.1336907, 36.8097071],
           [10.1336817, 36.8097079], [10.1337107, 36.8089325], [10.1340239, 36.8089327], [10.1340193, 36.8091414],
           [10.1340457, 36.8091413], [10.1340497, 36.8089782], [10.1344898, 36.8089852], [10.1344892, 36.8089477],
           [10.1347398, 36.808949], [10.1347394, 36.8089902], [10.1347364, 36.8091372], [10.1348093, 36.8091384],
           [10.1347998, 36.8093885], [10.1347225, 36.8093882], [10.1347141, 36.8096509], [10.1344349, 36.8096495]]


def draw(h):
    s = h.site(90)
    part = h.part
    p = []

    def west(n):
        # The mapped west wall leans a little: 3 m over its 86 m length.
        return -48.0 - 3.0 * (n + 37.0) / 86.0

    def ring(pts):
        # Points as (east, north) metres from the pin.
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1, base, top, roof=0, shape='', fall=None):
        q = part(ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)]), base, top, roof, shape)
        q[5] = fall
        p.append(q)

    # The whole mapped block, to the height of its lowest parts (the porches and galleries).
    p.append(part(OUTLINE, 0, 6.0))

    # The new wing (2012). Along the west side, its flat-roofed range, 15 m.
    p.append(part(ring([(west(-21), -21), (-33, -21), (-33, 31), (west(31), 31)]), 0, 15.0))
    # Along the north side, to where the palace front begins.
    p.append(part(ring([(-33, 34), (-8, 34), (-8, 47.4), (-33, 47.8)]), 0, 15.0))
    # The atrium behind the north range, under its glass roofs.
    box(-32, -6, 20, 34, 0, 14.0)
    # The entrance block at the north-west corner: the porch cut into it, 10 m wide and 8 m deep, with the corner pier
    # to its west; above the porch the block rises to a point at the corner, its top falling to the south-east.
    p.append(part(ring([(west(31), 31), (-32, 31), (-32, 47.8), (-36, 47.8), (-36, 40), (-46, 40), (-46, 48.6),
                        (west(48.8), 48.8)]), 0, 11.0))
    top = part(ring([(west(31), 31), (-32, 31), (-32, 47.8), (west(48.8), 48.8)]), 11.0, 21.0, 6.0, 'skillion')
    top[5] = 135
    p.append(top)

    # The palace. Its middle, round the courts and the skylit halls, three storeys.
    p.append(part(ring([(-33, -26), (23, -26), (23, 43), (16, 43), (16, 46), (-8, 47.4), (-8, 34), (-6, 34), (-6, 20),
                        (-33, 20)]), 0, 13.0))
    # The lower range at the south-west, between the new wing and the porch.
    box(west(-30), -21, -30, -21, 0, 10.0)
    # The arcaded porch on the south front, the museum's old entrance, and the low range east of it.
    box(-18, 21, -31, -26, 0, 8.0)
    # The east range, three storeys, with the lower terrace that juts out at its middle.
    box(23, 43, -31, 43, 0, 13.0)
    box(43, 49.5, -14, 14, 0, 10.0)
    # The great hall under the red-tiled hipped roof, its ridge running north and south.
    box(24, 45.5, -3, 22.5, 0, 23.0, 6.0, 'hipped')
    # The smaller red roof west of it.
    box(16, 23.5, -3, 13, 0, 17.0, 3.0, 'hipped')
    # The paler hipped roof at the north-east corner.
    box(28, 40, 23, 43, 0, 16.0, 3.0, 'hipped')
    # The green-tiled pyramid at the south-east corner.
    box(27, 42, -26, -12, 0, 20.0, 6.0, 'pyramidal')
    # A small glass pyramid over one of the inner halls.
    box(12, 18, 0, 7, 13.0, 15.5, 2.5, 'pyramidal')

    # Its mark: the new entrance block, rising to its corner, with the tall porch cut into it.
    mark = ['.......#...',
            '......###..',
            '....######.',
            '..#########',
            '###########',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###',
            '###.....###']
    # Seen from the north-west, across the lane, looking at the porch of the new wing with the palace roofs behind.
    return {'o': [OUTLINE], 'p': p, 'v': 150, 'g': mark}
