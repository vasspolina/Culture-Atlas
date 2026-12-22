"""National Museum of Singapore, 93 Stamford Road (J. F. McNair after Henry McCallum, 1887; extension W Architects, 2006).

From OpenStreetMap's outline and parts (way 32342169 and its building:parts, traced square and true to the satellite
view), an Esri satellite view (long red-roofed range, the domed entrance block and two red-roofed wings in front of it,
the glass roof, a white-roofed block and the dark round roof of the Glass Rotunda behind), and Wikimedia Commons
photographs from Stamford Road ("2016 Singapur, Museum Planning Area, Narodowe Muzeum Singapuru (02).jpg",
"National Museum of Singapore 3, Dec 06.JPG"). Published: the dome rises to 27 m (the museum's own page); the Glass
Rotunda is 24 m across and 16 m tall; the new building stays below the dome's springing (Architectural Record). Estimated
from the photographs: two storeys with the balustrade at 16.5 m, red hipped roofs to about 19.5 m, pediments to 21 m,
the drum from 16.5 to 20.5 m, the glass roof at 12 m, the white back block at 10 m. All plan positions are OpenStreetMap's.
`along` runs from the north-west end of the range down Stamford Road to the south-east end; `out` runs away from the
road, towards Fort Canning: the 1887 front is at negative out, the 2006 extension at positive out.
"""


def draw(h):
    s = h.site(140.3)
    part = h.part
    p = []
    # The 1887 range: two storeys behind a balustrade, a red hipped roof; slightly projecting end pavilions with pediments.
    p.append(part(s.box(-71.6, 95.8, -23.1, -9.9), 0, 19.5, 3.0, 'hipped'))
    for a0, a1 in ((-71.6, -59.5), (84.2, 95.8)):
        p.append([[s.box(a0, a1, -24.6, -9.9)], 0, 20.5, 4.0, 'gabled', None, 0])
    p.append(part(s.box(-59.5, 84.2, -24.6, -23.1), 0, 16.5))
    # The two wings in front of the range, either side of the entrance block, with a pediment to the road.
    for a0, a1 in ((-24.5, 1.2), (23.1, 49.2)):
        p.append(part(s.box(a0, a1, -52.5, -38.7), 0, 19.5, 3.0, 'hipped'))
        p.append([[s.box(a0 + 4, a1 - 4, -52.5, -50.0)], 0, 21.0, 4.5, 'gabled', None, 1])
    # Links from the wings back to the range.
    p.append(part(s.box(-24.4, -12.7, -38.8, -37.4), 0, 16.5))
    p.append(part(s.box(36.8, 49.2, -38.7, -37.3), 0, 16.5))
    # The entrance block, its links to the range and the arcaded porch on Stamford Road.
    p.append(part(s.box(1.2, 23.3, -55.7, -33.8), 0, 16.5))
    p.append(part(s.box(1.1, 7.8, -33.8, -23.0), 0, 16.5))
    p.append(part(s.box(16.7, 23.1, -33.9, -23.1), 0, 16.5))
    p.append(part(s.box(7.8, 16.7, -33.8, -23.0), 0, 12.0))
    p.append(part(s.box(4.8, 19.7, -62.3, -55.7), 0, 15.0))
    # The rotunda: a windowed drum, the fish-scale zinc dome and its finial, to 27 m.
    ra, ro = 12.5, -45.0
    p.append(part(s.circle(ra, ro, 8.2), 16.5, 18.0))
    p.append(part(s.circle(ra, ro, 7.4), 18.0, 21.0))
    p.append(part(s.circle(ra, ro, 7.4), 21.0, 26.2, 5.2, 'dome'))
    p.append(part(s.circle(ra, ro, 0.9, 12), 26.2, 27.0, 0.8, 'dome'))
    # The 2006 extension behind: the glass roof over the passage along the back of the range, the white block,
    # its low annex on the hill, and the Glass Rotunda.
    p.append(part(s.box(-24.5, 48.6, -9.9, 3.6), 0, 12.0))
    p.append(part(s.box(2.2, 37.0, 3.6, 18.6), 0, 12.0))
    p.append(part(s.box(-58.1, 2.2, 3.1, 23.0), 0, 10.0))
    p.append(part(s.box(-48.2, -32.7, 23.0, 36.6), 0, 4.0))
    p.append(part(s.circle(48.0, 11.3, 12.3), 0, 16.0))
    # The ground the building covers, as OpenStreetMap outlines it, in metres along and out.
    outline = [(-71.6, -9.9), (-24.5, -9.8), (-24.5, 3.5), (-57.9, 3.1), (-58.2, 22.6), (-48.1, 22.8), (-48.2, 36.6),
               (-32.8, 36.7), (-32.6, 23.0), (2.1, 23.4), (2.1, 18.5), (37.5, 18.8), (39.5, 20.9), (43.6, 23.3),
               (48.5, 24.0), (53.8, 22.5), (57.7, 19.1), (59.9, 14.9), (60.4, 10.5), (59.1, 5.5), (55.7, 1.3),
               (52.3, -0.6), (48.6, -1.4), (48.6, -9.9), (95.8, -9.9), (95.9, -24.4), (84.2, -24.5), (84.2, -23.0),
               (49.2, -23.1), (49.2, -24.7), (37.1, -24.8), (37.2, -23.1), (16.7, -23.2), (16.8, -33.9),
               (23.1, -33.8), (23.1, -38.7), (36.8, -38.6), (36.8, -37.4), (49.2, -37.3), (49.2, -52.5),
               (36.7, -52.5), (36.7, -51.0), (23.4, -51.1), (23.4, -55.7), (19.6, -55.6), (19.7, -62.3),
               (4.8, -62.3), (4.8, -55.7), (1.3, -55.7), (1.2, -51.0), (-12.7, -51.1), (-12.6, -52.5),
               (-24.5, -52.5), (-24.4, -37.4), (-12.7, -37.4), (-12.7, -38.8), (1.2, -38.8), (1.1, -33.8),
               (7.8, -33.8), (7.7, -23.0), (-36.5, -23.1), (-36.5, -30.3), (-48.0, -30.4), (-48.1, -23.2),
               (-59.5, -23.2), (-59.4, -24.6), (-71.5, -24.6)]
    o = [s.ring(outline)]
    # Its mark: the dome over the entrance, pediments either side.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '###########',
            '##.#.#.#.##',
            '###########']
    # Seen from Stamford Road: the camera looks south-west at the 1887 front.
    return {'o': o, 'p': p, 'v': 230, 'g': mark}
