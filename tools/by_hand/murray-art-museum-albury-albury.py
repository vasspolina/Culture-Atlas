"""Murray Art Museum Albury (MAMA), 546 Dean Street, Albury: the former Albury Town Hall (S. S. Oxenham, 1907-08),
Burrows House (the 1860s Crown Lands Office) and the extension that joins them and runs out into QEII Square
(NBRS and Partners, opened October 2015; Alucobond cassette cladding; Matthew Harding's stainless steel
"Degrees of Separation", about 30 m long, on the facade to the square).

Sources: the museum's own architecture page and the Wikipedia article (floor area 832 m2 to 2,036 m2, two gallery
levels); four Wikimedia Commons photographs ("Murray Art Museum Albury, 2022, 01/02/03.jpg", the square front seen
from the lawn, and "Murray Art Museum Albury.JPG", the town hall from across Dean Street with the extension beside it);
Esri aerial imagery; OpenStreetMap way 446934001 (building=museum, 546 Dean Street), whose outline is kept as it is.
From the aerial: Burrows House is the hipped block at the west end, the town hall the block on the Dean Street front
east of it, the extension the larger flat-roofed block behind both, stepping out east past the town hall.
All heights are estimates from the photographs (door heights and storeys): the town hall two storeys, about 11 m to
its cornice, with a pediment, four parapet cupolas and a central mansard tower with an iron-lace platform near 19 m;
the extension about 12.5 m with a deep thin roof that overhangs the square front, a canopy over the ground floor and
plant on top; Burrows House two storeys under a hipped roof.
`along` runs east down Dean Street (bearing 99); `out` runs to the right of that, south towards the street: the Dean
Street front is at out = 18.9, the square front at out = -17.2.
"""


def draw(h):
    s = h.site(99.08, -36.080518, 146.916706)
    part = h.part
    p = []
    # Burrows House: two storeys of red brick under a hipped roof, at the west end.
    p.append(part(s.ring([(-24.7, 15.2), (-22.3, 15.0), (-22.1, 18.9), (-9.2, 18.9), (-9.3, -5.5), (-24.3, -5.9)]), 0, 8.5))
    p.append(part(s.box(-24.4, -9.4, -5.6, 18.6), 8.5, 11.8, 3.3, 'hipped'))
    # A low glazed link between Burrows House and the town hall.
    p.append(part(s.box(-9.2, -6.0, 4.0, 18.9), 0, 8.0))
    # The town hall: two storeys, a low hipped roof, a pediment over the middle of the Dean Street front.
    p.append(part(s.box(-6.0, 19.4, 4.0, 18.9), 0, 11.0))
    p.append(part(s.box(-5.8, 19.2, 4.2, 18.7), 11.0, 13.8, 2.8, 'hipped'))
    p.append(part(s.box(3.2, 10.2, 16.6, 18.9), 11.0, 14.2, 3.2, 'gabled'))
    # Its central tower: a square base, a shingled mansard and the iron-lace platform on top.
    p.append(part(s.box(4.6, 8.8, 12.0, 16.2), 11.0, 14.5))
    p.append(part(s.box(4.6, 8.8, 12.0, 16.2), 14.5, 18.0, 3.5, 'mansard'))
    p.append(part(s.box(5.6, 7.8, 13.0, 15.2), 18.0, 19.2))
    # Four parapet cupolas on the front piers.
    for a in (-4.8, 1.6, 11.8, 18.2):
        p.append(part(s.box(a - 0.8, a + 0.8, 17.3, 18.9), 11.0, 13.2))
        p.append(part(s.circle(a, 18.1, 0.8, 12), 13.2, 15.2, 1.4, 'dome'))
    # The extension: two gallery levels behind both old buildings, stepping out east past the town hall.
    ext = s.ring([(-9.3, -5.5), (-9.2, -13.2), (0.7, -13.2), (0.8, -17.2), (27.5, -17.2), (27.6, -13.5), (30.9, -13.5),
                  (31.0, 0.2), (27.9, 0.4), (28.0, 4.6), (19.3, 4.7), (19.4, 4.0), (-6.0, 4.0), (-9.2, 4.0)])
    p.append(part(ext, 0, 12.0))
    # The thin roof that overhangs the square front, and the canopy over the ground floor there.
    p.append(part(s.box(-1.5, 33.0, -20.0, -12.0), 12.0, 12.6))
    p.append(part(s.box(-9.2, 0.8, -15.0, -12.0), 12.0, 12.6))
    p.append(part(s.box(-0.5, 27.5, -19.2, -17.2), 4.4, 4.9))
    # Plant and clerestory on the roof.
    p.append(part(s.box(2.0, 24.0, -11.0, -3.0), 12.6, 14.0))
    # The ground the building stands on, as OpenStreetMap outlines it.
    o = s.ring([(-24.7, 15.2), (-22.3, 15.0), (-22.1, 18.9), (19.5, 18.9), (19.3, 4.7), (28.0, 4.6), (27.9, 0.4),
                (31.0, 0.2), (30.9, -13.5), (27.6, -13.5), (27.5, -17.2), (0.8, -17.2), (0.7, -13.2), (-9.2, -13.2),
                (-9.3, -5.5), (-24.3, -5.9)])
    # Its mark: the square front, the long thin roof, Harding's zigzag of steel, the canopy and the hedge below.
    mark = ['...........',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.##.#.#.##.',
            '.#########.',
            '###########',
            '.#.......#.',
            '.#########.']
    # Seen from QEII Square, as in most photographs: the camera looks south at the sculpture front.
    return {'o': [o], 'p': p, 'v': 189, 'g': mark}
