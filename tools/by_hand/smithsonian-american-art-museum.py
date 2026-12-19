"""Smithsonian American Art Museum, Washington: the Old Patent Office Building (Robert Mills, 1836 to 1851, finished by
Thomas U. Walter, 1867; west wing rebuilt by Adolf Cluss after the fire of 1877; courtyard canopy Foster and Partners,
2007). The museum shares the building with the National Portrait Gallery (the Donald W. Reynolds Center).

There is no mapped file for this record; the outline is OpenStreetMap's (way 48041275, "Donald W. Reynolds Center",
alt_name Old Patent Office Building), which is right: a hollow rectangle filling the block between F and G Streets and
7th and 9th Streets NW, 124.6 by 85.3 m without the porticos, against the published 405 by 274 ft (123.4 by 83.5 m).
The covered Kogod Courtyard is OpenStreetMap's indoor area (way 967357942), 79 by 36 m. Published: three storeys,
a gabled roof behind a parapet, a Doric portico on each front, octastyle and two rows deep on F Street (modelled on the
Parthenon), octastyle on G Street, hexastyle on 7th and 9th Streets. Estimated from photographs on Wikimedia Commons
(the F Street front, 2011 panorama; the 7th and F corner from above, 2023; an engraving of about 1880), scaled from the
mapped widths: the podium under the F Street portico 8 m, the columns 10.5 m, the cornice of the corner pavilions
22.5 m and of the F Street links 20.5 m, the pediment apex 26.3 m, the low metal roofs 3.5 m, the canopy at the roof
line. `along` runs east, from 9th Street to 7th Street; `out` runs south, to F Street. The pin, at the American Art
Museum's entrance, sits in the west wing at along = 0, out = 0.
"""

OUTLINE = [
    [-77.0227854, 38.8974155],
    [-77.0227853, 38.8974588],
    [-77.0227852, 38.8975076],
    [-77.0227182, 38.8975075],
    [-77.0226310, 38.8975074],
    [-77.0225125, 38.8975074],
    [-77.0225126, 38.8974706],
    [-77.0224043, 38.8974704],
    [-77.0223802, 38.8974704],
    [-77.0223553, 38.8974703],
    [-77.0222478, 38.8974701],
    [-77.0222468, 38.8977566],
    [-77.0221807, 38.8977565],
    [-77.0221803, 38.8978634],
    [-77.0221800, 38.8979668],
    [-77.0222462, 38.8979670],
    [-77.0222470, 38.8980946],
    [-77.0222469, 38.8981329],
    [-77.0222456, 38.8981823],
    [-77.0222135, 38.8981823],
    [-77.0222134, 38.8982223],
    [-77.0222454, 38.8982224],
    [-77.0222453, 38.8982422],
    [-77.0223528, 38.8982424],
    [-77.0224028, 38.8982423],
    [-77.0225110, 38.8982428],
    [-77.0225111, 38.8982087],
    [-77.0225494, 38.8982087],
    [-77.0225494, 38.8982088],
    [-77.0225835, 38.8982088],
    [-77.0225835, 38.8982089],
    [-77.0226434, 38.8982089],
    [-77.0226709, 38.8982089],
    [-77.0227561, 38.8982092],
    [-77.0227923, 38.8982093],
    [-77.0227922, 38.8982583],
    [-77.0229656, 38.8982586],
    [-77.0231388, 38.8982589],
    [-77.0231390, 38.8982099],
    [-77.0231398, 38.8982099],
    [-77.0234202, 38.8982105],
    [-77.0234201, 38.8982413],
    [-77.0236833, 38.8982419],
    [-77.0236842, 38.8979715],
    [-77.0237466, 38.8979717],
    [-77.0237469, 38.8978691],
    [-77.0237472, 38.8977640],
    [-77.0236849, 38.8977639],
    [-77.0236850, 38.8977069],
    [-77.0236853, 38.8976353],
    [-77.0236854, 38.8975983],
    [-77.0236856, 38.8975401],
    [-77.0237065, 38.8975401],
    [-77.0237065, 38.8975353],
    [-77.0237276, 38.8975354],
    [-77.0237276, 38.8975203],
    [-77.0236998, 38.8975202],
    [-77.0236998, 38.8975178],
    [-77.0236855, 38.8975178],
    [-77.0236857, 38.8974772],
    [-77.0234226, 38.8974766],
    [-77.0234225, 38.8975091],
    [-77.0231497, 38.8975082],
    [-77.0231488, 38.8974161],
    [-77.0230674, 38.8974159],
    [-77.0229712, 38.8974158],
    [-77.0229641, 38.8974158],
    [-77.0228595, 38.8974157],
    [-77.0227854, 38.8974155]
]


def draw(h):
    s = h.site(90)
    part = h.part
    p = []

    def box(x0, x1, y0, y1):
        # x east, y north of the pin, in metres
        return s.box(x0, x1, -y1, -y0)

    def gabled(x0, x1, y0, y1, base, top, roof, across=0):
        q = part(box(x0, x1, y0, y1), base, top, roof, 'gabled')
        q[6] = across
        p.append(q)

    # The four corner pavilions, to the main cornice and attic, under low hipped roofs.
    for x0, x1, y0, y1 in ((-8.3, 14.5, -43.8, -18.2), (-8.1, 14.7, 18.2, 41.4),
                           (93.3, 116.3, -44.5, -18.2), (93.5, 116.5, 18.2, 41.5)):
        p.append(part(box(x0, x1, y0, y1), 0, 26.0, 3.5, 'hipped'))
    # The ranges between them, around the court: Mills's F Street range a little lower.
    gabled(14.5, 93.3, -40.3, -18.2, 0, 24.0, 3.5)
    gabled(14.7, 93.5, 18.2, 37.8, 0, 26.0, 3.5)
    gabled(-8.2, 14.6, -18.2, 18.2, 0, 26.0, 3.5)
    gabled(93.4, 116.4, -18.2, 18.2, 0, 26.0, 3.5)
    # F Street: the Parthenon portico on its podium, eight columns in two rows, and the pediment running back.
    p.append(part(box(38.2, 69.7, -50.6, -40.3), 0, 8.0))
    for y in (-49.6, -46.0):
        for i in range(8):
            p.append(part(s.circle(39.9 + i * 28.1 / 7, -y, 0.95, 12), 8.0, 18.5))
    p.append(part(box(38.2, 69.7, -50.6, -40.3), 18.5, 21.8))
    gabled(38.2, 69.7, -50.6, -25.0, 21.8, 26.3, 4.5, across=1)
    # G Street: eight columns in one row.
    p.append(part(box(39.1, 69.1, 37.8, 43.3), 0, 7.5))
    for i in range(8):
        p.append(part(s.circle(40.6 + i * 27.0 / 7, -42.4, 0.9, 12), 7.5, 18.5))
    p.append(part(box(39.1, 69.1, 37.8, 43.3), 18.5, 21.8))
    gabled(39.1, 69.1, 22.0, 43.3, 21.8, 26.3, 4.5, across=1)
    # 9th Street (the museum's entrance) and 7th Street: six columns each.
    for xc, x0, x1, xp0, xp1 in ((-12.7, -13.6, -8.2, -13.6, 12.0), (121.2, 116.4, 122.1, 96.0, 122.1)):
        p.append(part(box(x0, x1, -12.2, 11.0), 0, 7.5))
        for i in range(6):
            p.append(part(s.circle(xc, -(-10.6 + i * 20.0 / 5), 0.9, 12), 7.5, 18.5))
        p.append(part(box(x0, x1, -12.2, 11.0), 18.5, 21.8))
        gabled(xp0, xp1, -12.2, 11.0, 21.8, 26.3, 4.5)
    # The Kogod Courtyard canopy, a glass wave on eight columns, at the roof line.
    p.append(part(box(15.5, 92.5, -17.3, 17.3), 19.0, 24.0, 3.0, 'round'))
    # Its mark: the F Street front, the pedimented portico between the long wings.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '###########']
    # Seen from F Street, looking north at the Parthenon portico.
    return {'o': [OUTLINE], 'p': p, 'v': 0, 'g': mark}
