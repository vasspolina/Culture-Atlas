"""Asian Art Museum, San Francisco: the former Main Library, 200 Larkin Street (George Kelham, 1914-17; converted
by Gae Aulenti, 1996-2003; the Akiko Yamazaki and Jerry Yang Pavilion on the Hyde Street side, wHY / Kulapat
Yantrasast, opened 2021).

OpenStreetMap (way 24588037) outlines the block well, from the Larkin Street front to Hyde Street with the notch at
the McAllister-Hyde corner, but stands all of it at one height of 46 m. The outline is kept; the massing comes from
the Esri World Imagery view of the roofs, the drone photograph "Aerial view of Asian Art Museum,, Memorial Day 2020
(cropped).jpg" (the Fulton Street side and the roofs behind it) and "SFAsianArtMuseum.jpg" (the Larkin front),
both Wikimedia Commons, and the San Francisco Planning Department's certificate of appropriateness for the pavilion
(case 2016-007523COA).

Published: the pavilion's floor about 10 ft (3 m) above the curb on the 1998 one-storey wing, its flat roof 29 ft 6 in
(9.0 m) above the curb, the building there 36 ft 1 in (11 m) with its parapet, rooftop plant adding about 13 ft (4 m)
at the north edge; the old library is a three-storey Beaux-Arts block (four with the attic) with an attic under the
cornice. Estimated from the photographs: the cornice about 19.5 m above the street, the metal roof sloping back from
it about 6 m to a flat top at 25 m round all four ranges; the Larkin loggia's ten Ionic columns (one, four pairs,
one) set in a recess between the end pavilions, about 12.5 m wide each; the skylit courts at about 12 m either side of
the barrel-vaulted grand stair hall (about 21 m); the former reading room block (Samsung Hall) at the east end of the
old building, its sloping roof rising from 20 to 25 m; the freight elevator tower north of the pavilion (about 17 m).
The curved canopy over the roof terrace shown in the 2016 drawings is not drawn: no view seen shows it built.

`along` runs north up Larkin Street from the building's south-west corner (Larkin and Fulton), `out` runs east from
the Larkin front toward Hyde Street. The old library is along 0 to 55, out 0 to 69, its Fulton wing running on to out
92; the pavilion is along 13 to 39, out 69 to 105.
"""

# OpenStreetMap's outline of the block (way 24588037), [lon, lat].
OUTLINE = [[-122.4166302, 37.7804564], [-122.4165794, 37.7801888], [-122.4165385, 37.7800189],
           [-122.4165264, 37.7799687], [-122.4164734, 37.7799748], [-122.4160105, 37.7800287],
           [-122.4154879, 37.7800896], [-122.4155083, 37.7802051], [-122.4153738, 37.7802213],
           [-122.4153648, 37.7802224], [-122.4154056, 37.7804551], [-122.4158179, 37.7804076],
           [-122.4158251, 37.7804451], [-122.4159074, 37.7804353], [-122.415924, 37.7805223],
           [-122.4164421, 37.7804608], [-122.4164454, 37.7804783], [-122.4166302, 37.7804564]]

W, S, N_, E_ = 261.6, 171.6, 351.6, 81.6   # bearings the four sides face
CORNICE, TOP, SL = 19.5, 25.0, 6.0         # cornice, flat roof top, depth of the roof slope


def draw(h):
    s = h.site(351.6, 37.7799687, -122.4165264)
    part = h.part
    p = []

    def slope(pts, face):
        return [[s.ring(pts)], CORNICE, TOP, TOP - CORNICE, 'skillion', face, 0]

    # The Larkin range (west front): rusticated base, end pavilions, the loggia recessed between them under the
    # attic and cornice.
    p.append(part(s.box(0, 55, 0, 17), 0, 7.0))
    p.append(part(s.box(0, 12.5, 0, 17), 7.0, CORNICE))
    p.append(part(s.box(42.5, 55, 0, 17), 7.0, CORNICE))
    p.append(part(s.box(12.5, 42.5, 2.5, 17), 7.0, 15.5))
    p.append(part(s.box(12.5, 42.5, 0, 17), 15.5, CORNICE))
    for d in (-14.1, -9.8, -8.3, -3.8, -2.3, 2.3, 3.8, 8.3, 9.8, 14.1):
        p.append(part(s.circle(27.5 + d, 1.0, 0.55, 12), 7.0, 15.5))
    # The Fulton range along the south, on to the end of the old wing, and the shorter McAllister range.
    p.append(part(s.box(0, 14, 17, 92.4), 0, CORNICE))
    p.append(part(s.box(43, 53.1, 17, 61.5), 0, CORNICE))
    # The metal roof round the ranges: sloping back from the cornice to a flat top.
    p.append(slope([(0, 0), (53.1, 0), (53.1 - SL, SL), (SL, SL)], W))
    p.append(slope([(0, 0), (SL, SL), (SL, 92.4 - SL), (0, 92.4)], S))
    p.append(slope([(53.1, 0), (53.1, 61.5), (53.1 - SL, 61.5 - SL), (53.1 - SL, SL)], N_))
    p.append(slope([(0, 92.4), (SL, 92.4 - SL), (14, 92.4 - SL), (14, 92.4)], E_))
    p.append(slope([(53.1, 61.5), (43, 61.5), (43, 61.5 - SL), (53.1 - SL, 61.5 - SL)], E_))
    p.append(part(s.box(SL, 53.1 - SL, SL, 17), CORNICE, TOP))
    p.append(part(s.box(SL, 14, 17, 92.4 - SL), CORNICE, TOP))
    p.append(part(s.box(43, 53.1 - SL, 17, 61.5 - SL), CORNICE, TOP))
    # The north-west corner pavilion stands 1.9 m proud of the McAllister front.
    p.append(part(s.box(53.1, 55, 0, 15.3), 0, CORNICE))
    # Inside: the two skylit courts and the grand stair hall between them, on the Larkin-Fulton axis.
    p.append(part(s.box(14, 43, 17, 43), 0, 12.0))
    p.append(part(s.box(23, 32, 17, 43), 12.0, 21.0))
    # The former reading room (Samsung Hall) closing the east end of the old building, its roof sloping up to a flat top.
    p.append(part(s.box(14, 43, 43, 68.8), 0, 20.0))
    p.append(part(s.box(14, 43, 43, 68.8), 20.0, TOP, 5.0, 'mansard'))
    # The pavilion on the 1998 wing toward Hyde Street, its roof terrace, and the plant screened at its north edge.
    p.append(part(s.box(13, 39.2, 68.8, 105.3), 0, 9.0))
    p.append(part(s.box(34.5, 39.2, 70, 100), 9.0, 13.0))
    # The freight elevator tower beside the McAllister Street entrance, north of the pavilion.
    tower = s.box(44, 50, 68.8, 75)
    p.append(part(tower, 0, 17.0))

    # Its mark: the Larkin front, the metal roof over the cornice, the columns of the loggia between the end pavilions.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '##.......##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '###########']
    # Seen from Civic Center Plaza across Larkin Street: the camera looks east at the front.
    return {'o': [OUTLINE, tower], 'p': p, 'v': 81.6, 'g': mark}
