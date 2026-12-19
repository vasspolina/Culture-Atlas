"""Serpentine Galleries, Kensington Gardens: Serpentine South and Serpentine North, about 385 m apart across the bridge.

Serpentine South: the tea pavilion of 1933-34 by J. Grey West of the Office of Works (Grade II). Its listing gives a
roughly square, single-storey building, nine bays a side, with a two-storey core under a tall hipped roof with a timber
cupola, flat roofs round it, and two service wings at the rear. From the photograph of the east front (Geograph 3924867,
N Chadwick, 2014) and Esri aerial imagery: the square block at the north-north-east end, the hipped core near its
middle, and the service wings to the south-south-west, one two-storey and hipped, the rest low and flat. OpenStreetMap's
outline (way 27186032) fits the aerial view and is kept. Heights are estimates scaled from the photograph, with the
core's width (11 m, measured on the aerial view) as the yardstick: parapet 4.7 m, core walls 6.2 m, roof 10.4 m,
cupola to 14.8 m. `along` runs north-north-east (24 degrees) from the pin, `out` east-south-east.

Serpentine North: the Magazine, a gunpowder store of 1805, converted by Zaha Hadid Architects (opened 2013), with
Hadid's tensile restaurant on its west side. From ZHA's ground plan, north and south elevations and north-south section
(published on ArchDaily), the Dezeen photographs (Luke Hayes) and the aerial view: a walled enclosure 27.6 by 37.2 m
(OpenStreetMap way 161783824, kept) with pyramid-roofed lodges at the four corners, the old courtyard now roofed as a
gallery about 4.5 m high, and in the middle the magazine itself, 16.2 by 14.1 m, its attic to about 8 m with a
pediment to 9 m on the north and south fronts. The restaurant's canopy follows OpenStreetMap's outline (way 645526167);
glass walls stand inside it, five tapered columns lift it into peaks round oval skylights (placed from the aerial view),
and it comes down to the ground at three points (placed from the plan). Published: the canopy's highest point 8.95 m
and the powder rooms 7.5 m to the vault; the other heights are scaled from the elevations. `along` runs north-north-east
(26 degrees) from the enclosure's south corner, `out` east-south-east. The yearly summer pavilion is left out.
"""

SOUTH = [[-0.1750813, 51.5048534], [-0.1751985, 51.5046894], [-0.1751799, 51.5046843], [-0.1751889, 51.5046717],
         [-0.1752135, 51.5046784], [-0.1752521, 51.5046243], [-0.1752403, 51.5046211], [-0.1752482, 51.50461],
         [-0.1752231, 51.5046031], [-0.1752315, 51.5045913], [-0.1752137, 51.5045864], [-0.1752278, 51.5045666],
         [-0.1751492, 51.5045449], [-0.175102, 51.5045319], [-0.1749844, 51.5044995], [-0.1749672, 51.5045236],
         [-0.1749557, 51.5045204], [-0.1749476, 51.5045319], [-0.1749198, 51.5045242], [-0.1749123, 51.5045347],
         [-0.1748844, 51.504527], [-0.1748517, 51.5045729], [-0.1748704, 51.504578], [-0.1748669, 51.5045829],
         [-0.1748452, 51.5045769], [-0.1747192, 51.5047531], [-0.1747389, 51.5047586], [-0.1750813, 51.5048534]]
MAGAZINE = [[-0.1715766, 51.5069695], [-0.1712186, 51.5068602], [-0.1709822, 51.50716], [-0.1713402, 51.5072693],
            [-0.1713564, 51.5072489], [-0.1715361, 51.5070209], [-0.1715766, 51.5069695]]
CANOPY = [[-0.1715361, 51.5070209], [-0.1715722, 51.5070415], [-0.1716006, 51.5070486], [-0.1716518, 51.5070333],
          [-0.1716916, 51.5070097], [-0.1717258, 51.5070049], [-0.1717466, 51.5070156], [-0.1717447, 51.507051],
          [-0.1717125, 51.5071159], [-0.171667, 51.5071856], [-0.1716044, 51.5072564], [-0.1715513, 51.5073036],
          [-0.1715134, 51.5073296], [-0.1714868, 51.5073426], [-0.1714678, 51.5073402], [-0.1714489, 51.5073284],
          [-0.1714375, 51.5072965], [-0.1714318, 51.5072647], [-0.1713939, 51.5072469], [-0.1713564, 51.5072489],
          [-0.1715361, 51.5070209]]


def draw(h):
    part = h.part
    p = []

    # Serpentine South.
    s = h.site(24, 51.5045, -0.1751)
    # The rear: the low service range, OpenStreetMap's outline south of the square block, flat-roofed.
    rear = [(16.5, -14.8), (16.5, -13.4), (15.0, -13.4), (14.9, -15.3), (8.4, -15.3), (8.4, -14.4), (7.0, -14.4),
            (7.0, -12.5), (5.6, -12.5), (5.6, -11.1), (3.2, -11.1), (3.2, 7.3), (6.1, 7.3), (6.1, 8.2), (7.5, 8.2),
            (7.5, 10.3), (8.8, 10.3), (8.8, 12.4), (14.4, 12.4), (14.4, 11.0), (15.0, 11.0), (15.0, 12.6), (16.5, 12.6)]
    p.append(part(s.ring(rear), 0, 4.2))
    # The service wings: a two-storey hipped block and a lower hipped one beside it, to the east.
    p.append(part(s.box(6.0, 16.5, -12.5, 2.5), 0, 9.3, 3.0, 'hipped'))
    p.append(part(s.box(5.0, 14.0, 2.5, 8.5), 0, 7.0, 2.2, 'hipped'))
    # The pavilion: the single storey round the core, flat-roofed behind a parapet.
    p.append(part(s.box(16.5, 36.5, -14.8, 12.6), 0, 4.7))
    # The core: walls with half dormers, the tall hipped roof, the cupola (platform, octagonal drum, lead dome, finial).
    ca, co = 27.0, -1.2
    p.append(part(s.box(ca - 5.5, ca + 5.5, co - 6.0, co + 6.0), 0, 6.2))
    p.append(part(s.box(ca - 5.5, ca + 5.5, co - 6.0, co + 6.0), 6.2, 10.4, 4.2, 'hipped'))
    p.append(part(s.box(ca - 1.3, ca + 1.3, co - 1.3, co + 1.3), 10.0, 10.8))
    p.append(part(s.circle(ca, co, 1.0, 8), 10.8, 12.6))
    p.append(part(s.circle(ca, co, 1.05, 16), 12.6, 13.9, 1.3, 'dome'))
    p.append(part(s.circle(ca, co, 0.2, 8), 13.9, 14.8, 0.9, 'cone'))

    # Serpentine North.
    m = h.site(26, 51.5069695, -0.1715766)
    # The enclosure: outer ranges and the roofed courtyard, one flat roof.
    p.append(part(m.box(0, 37.2, 0, 27.6), 0, 4.4))
    # The four corner lodges, pyramid-roofed.
    for a0 in (0.0, 31.8):
        for o0 in (0.0, 21.4):
            p.append(part(m.box(a0, a0 + 5.4, o0, o0 + 6.2), 0, 5.6, 1.3, 'pyramidal'))
    # The magazine: the two powder rooms under one block, its attic, and the pediments on the north and south fronts.
    p.append(part(m.box(10.2, 24.3, 5.6, 21.9), 0, 8.0))
    p.append(part(m.box(10.2, 24.3, 9.5, 18.0), 8.0, 9.0, 1.0, 'gabled'))
    # The restaurant: glass walls inside the canopy's edge.
    glass = [(8.5, 0), (8.5, -4.0), (5.0, -8.0), (1.5, -10.0), (1.0, -12.0), (4.0, -13.2), (10.5, -14.0), (19.0, -14.6),
             (28.0, -14.2), (34.0, -13.2), (38.2, -11.8), (37.0, -9.0), (33.0, -6.5), (32.0, -3.0), (32.5, 0)]
    p.append(part(m.ring(glass), 0, 3.8))
    # The three places where the canopy comes down to the ground, each a funnel widening upward.
    for a, o in ((32.0, -7.0), (8.5, -7.0), (19.5, -14.0)):
        for r, lo, hi in ((0.8, 0, 1.5), (1.4, 1.5, 3.0), (2.0, 3.0, 4.0)):
            p.append(part(m.circle(a, o, r, 16), lo, hi))
    # The canopy's rim, as OpenStreetMap outlines it.
    p.append(part(CANOPY, 3.8, 4.8))
    # Its five peaks over the columns and skylights; the highest, 8.95 m, beside the old building.
    for a, o, top, r in ((25.7, -2.8, 8.95, 6.0), (17.0, -3.1, 8.6, 6.0), (30.0, -10.4, 7.8, 5.0),
                         (20.8, -11.2, 8.2, 5.0), (11.8, -10.2, 7.6, 5.0)):
        p.append(part(m.circle(a, o, r, 24), 4.8, top, top - 4.8, 'cone'))

    # Its mark: Serpentine South's east front, the cupola on the hipped core above the long single storey.
    mark = ['.....#.....',
            '....###....',
            '....#.#....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen across the lawn from the east, as in the photographs: the camera looks west-north-west at the east front.
    return {'o': [SOUTH, MAGAZINE, CANOPY], 'p': p, 'v': 294, 'g': mark}
