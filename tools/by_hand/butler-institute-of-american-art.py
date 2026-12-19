"""Butler Institute of American Art, 524 Wick Avenue, Youngstown, Ohio (McKim, Mead & White, 1919; wings 1931, upper
floors 1967-68, West Wing 1987, Beecher Center 2000, Andrews Pavilion 2002, Bacon Wing by C. Robert Buchanan, 2023).

The 1919 block faces south-east onto a lawn above Wick Avenue: a long white marble front, blank to either side of a
loggia of three arches on columns, under a low copper hipped roof. Behind it are the flat-roofed galleries of the
1931 and later wings, two square pavilions under copper pyramids at the back, the Andrews Pavilion at the rear (a
glass gabled atrium, a grey-panelled block and a lantern with a glass pyramid), and the Beecher Center to the
south-west with a glazed strip along its front. A glass skywalk runs north-east to the former First Christian Church,
which the Butler now uses. The church is a separate building and is not drawn.

Sources: OpenStreetMap way 255957034 (the outline, which matches the Bing aerial to about 1 m). Bing and Esri World
Imagery aerials, which show every roof drawn here. Photographs seen: Wikimedia Commons "Butler Institute of American
Art 01", "03", "05", "07" (the front from the lawn) and "ButlerBack" (the Andrews Pavilion). Published: the Bacon Wing
is 30 by 46 ft, two storeys, a 23 ft gallery, its glass wall to Wick Avenue, set back from the old front, on the
south side in front of the Beecher Center (Business Journal, 2023). Neither aerial shows it. It is placed on the
front edge that OpenStreetMap added in December 2024, which gives a 14.5 m frontage. Estimated: every height. The
front's cornice at about 12 m is scaled from the 38 m facade in photograph "07". The rest are judged from the
photographs and from the aerials' shadows.

Frame: h.site(210) at the east corner of the 1919 block. `along` runs south-west down the front, 0 to 38.2 m.
`out` runs north-west, back from the front (out = 0) to the rear (about 70 m).
"""

LAT, LON = 41.1056834, -80.6456835

# The ground the building covers, as OpenStreetMap outlines it, in (along, out); the south corner is the Bacon Wing's.
OUTLINE = [(0.9, 56.8), (0.8, 55.2), (0.1, 55.2), (0.1, 43.8), (1.4, 43.8), (1.5, 39.4), (1.2, 16.3), (0.0, 16.3),
           (0.0, 0.0), (38.2, 0.0), (38.2, 7.4), (52.7, 7.4), (52.7, 9.0), (54.9, 9.0), (54.9, 14.2), (56.1, 14.2),
           (56.2, 15.7), (58.0, 15.6), (58.0, 19.5), (58.5, 19.5), (58.8, 40.6), (57.4, 40.7), (56.2, 44.0),
           (55.2, 46.7), (56.8, 48.5), (56.2, 50.0), (54.5, 50.8), (51.9, 49.8), (48.2, 48.1), (44.6, 47.5),
           (39.8, 44.2), (37.3, 44.2), (37.4, 55.4), (30.7, 55.4), (34.0, 63.5), (25.9, 67.2), (23.6, 67.0),
           (23.7, 69.2), (20.6, 69.5), (20.6, 70.4), (16.9, 70.4), (16.9, 69.5), (13.8, 69.3), (14.0, 66.9),
           (11.4, 67.2), (3.1, 63.4), (5.4, 58.8)]


def draw(h):
    s = h.site(210, LAT, LON)
    part = h.part
    p = []
    # The 1919 block: the marble front under a low copper hipped roof, and the entrance steps before the loggia.
    p.append(part(s.box(0, 38.2, 0, 16.2), 0, 15.0, 3.0, 'hipped'))
    p.append(part(s.box(12.5, 25.7, -3.2, 0), 0, 1.2))
    # The galleries behind it: the north wing and the middle block, flat, with the raised skylight grid.
    p.append(part(s.box(0, 13, 16.2, 45), 0, 10.5))
    p.append(part(s.box(13, 38.2, 16.2, 45), 0, 11.0))
    p.append(part(s.box(13, 23.8, 25, 44.8), 11.0, 12.0))
    # The two rear pavilions under copper pyramids, and the lower block between them.
    p.append(part(s.box(1, 13.2, 45, 54.5), 0, 14.0, 3.5, 'pyramidal'))
    p.append(part(s.box(23.5, 35.5, 45, 54.2), 0, 14.0, 3.5, 'pyramidal'))
    p.append(part(s.box(13.2, 23.5, 45, 56), 0, 10.0))
    # The Andrews Pavilion at the rear: a white block, the glass gabled atrium, the grey block and the lantern.
    p.append(part(s.ring([(1, 54.5), (14, 54.5), (14, 67.0), (11.4, 67.2), (3.1, 63.4), (5.4, 58.8), (1, 56.8)]), 0, 8.5))
    p.append(part(s.box(14, 22.5, 59, 70.4), 0, 10.0, 2.8, 'gabled'))
    p.append(part(s.ring([(22.5, 54.2), (35.5, 54.2), (35.5, 55.4), (30.7, 55.4), (34.0, 63.5), (25.9, 67.2),
                          (22.5, 67.2)]), 0, 9.5))
    p.append(part(s.box(24.7, 30.7, 59, 65), 9.5, 12.0))
    p.append(part(s.box(24.7, 30.7, 59, 65), 12.0, 15.0, 3.0, 'pyramidal'))
    # The Beecher Center to the south-west, its glazed front strip and entrance, and the low wing with a rounded end.
    p.append(part(s.box(38.2, 58.8, 19.2, 40.7), 0, 10.5))
    p.append(part(s.box(41, 58, 14.2, 19.2), 0, 6.5))
    p.append(part(s.box(52.7, 54.9, 9.0, 14.2), 0, 6.5))
    p.append(part(s.ring([(39.8, 40.7), (57.4, 40.7), (56.2, 44.0), (55.2, 46.7), (56.8, 48.5), (56.2, 50.0),
                          (54.5, 50.8), (51.9, 49.8), (44.6, 47.5), (39.8, 44.2)]), 0, 5.0))
    # The Bacon Wing (2023), two storeys in metal panels, set back from the old front.
    p.append(part(s.box(38.2, 52.7, 7.4, 16.5), 0, 9.5))
    # The glass skywalk to the old church, ending at the church's wall.
    p.append(part(s.box(-18.9, 0, 37.8, 41.8), 3.5, 7.5))
    # Its mark: the front, a long marble block under a low roof with three arches in the middle.
    mark = ['.#########.',
            '###########',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # Seen from Wick Avenue: the camera looks north-west at the front.
    return {'o': [s.ring(OUTLINE)], 'p': p, 'v': 300, 'g': mark}
