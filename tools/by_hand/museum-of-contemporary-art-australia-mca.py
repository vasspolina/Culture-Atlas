"""Museum of Contemporary Art Australia, 140 George Street, The Rocks, Sydney: the former Maritime Services Board
building (W. H. Withers, Government Architect's office; begun 1939, halted 1940 to 1944, opened 1952; converted to the
museum 1991) and the Mordant Wing on its north side (Sam Marshall, built 2010, opened December 2011 to March 2012).

Sources: OpenStreetMap way 16599528 "Museum of Contemporary Art" (the outline, kept as it is) and its building parts
(the tower and the two penthouse halves); Bing aerial imagery at zoom 20, which matches the outline, shows the east
pavilions standing forward of the main front with the cafe awnings between them, and shows the tower and the two
white penthouse roofs; photographs on Wikimedia Commons: "Museum of Contemporary Art (30698581125).jpg" (the east front
seen square from the water), "The Museum of Contemporary Art, Sydney.jpg" (the front from the north-east),
"(1)Museum of Contemporary Art-1.jpg" (the Mordant Wing's stacked white and black boxes from the north-east) and
"Museum of Contemporary Art Australia (6867642498).jpg" (the wing on George Street). Wikipedia: six storeys,
17 bays, a central clock tower, a glass-faced penthouse on the roof; west pavilions with modern shops between them.

Published: six storeys (both buildings); the plan, from OpenStreetMap. Estimated from the square photograph (scaled by
the 77 m front): the main front 23 m to its parapet, the end pavilions a little lower at 21.5 m, the penthouse to 26.5 m,
the tower to 31.5 m with the small lantern under the flagpole to 35 m; the west pavilions taken at the east pavilions'
height and the shop infill between them at 8 m (not seen in a photograph); the Mordant Wing's boxes (a white podium
to 14 to 17.5 m, black and white boxes and the cafe floor above, to 24 to 25 m) from the two photographs of it.

`along` runs north (bearing 4.7) up Circular Quay West from the south-east corner of the old building; `out` runs east
toward the water, so the main east front is out = 0, the east pavilions stand forward to out = 9.2, the George Street
side lies at out = -24 to -28, the old building runs from along = 0 to 75 and the Mordant Wing from 75 to 114.
"""


def draw(h):
    s = h.site(4.7, -33.860426, 151.209061)
    part = h.part
    box = s.box
    p = []
    # --- The Maritime Services Board building ---
    # The main slab behind the east front, six storeys and a parapet.
    p.append(part(box(-1.4, 75.0, -14.7, 0.0), 0, 23.0))
    # The two east pavilions, standing forward of the front, a little lower.
    p.append(part(box(0.0, 14.2, 0.0, 9.2), 0, 21.5))
    p.append(part(box(60.9, 74.8, 0.0, 9.3), 0, 21.5))
    # The two west pavilions on George Street and the shops between them.
    p.append(part(box(0.2, 15.1, -23.9, -14.7), 0, 21.5))
    p.append(part(box(61.0, 75.0, -23.5, -14.7), 0, 21.5))
    p.append(part(box(15.1, 61.0, -28.0, -14.7), 0, 8.0))
    # The glass penthouse on the roof either side of the tower, under its overhanging white slab.
    p.append(part(box(8.0, 30.9, -14.0, -0.6), 23.0, 25.8))
    p.append(part(box(7.4, 30.9, -14.4, 0.0), 25.8, 26.5))
    p.append(part(box(44.0, 67.0, -14.0, -0.6), 23.0, 25.8))
    p.append(part(box(44.0, 67.6, -14.4, 0.0), 25.8, 26.5))
    # The clock tower over the entrance, through the slab's full depth, and the lantern on top.
    p.append(part(box(30.9, 44.0, -14.2, 1.7), 0, 31.5))
    p.append(part(box(36.2, 38.7, -3.0, -0.5), 31.5, 35.0))
    # --- The Mordant Wing ---
    # The podium: the wing's whole plan (OpenStreetMap), less the entrance block's overhang.
    pod = s.ring([(74.8, 0.0), (76.0, 0.1), (76.0, 6.4), (80.6, 6.5), (80.6, 15.0), (93.9, 14.7), (111.6, 15.0),
                  (111.8, -0.6), (113.8, -0.5), (113.6, -7.5), (106.7, -7.5), (106.8, -9.4), (91.9, -10.9),
                  (91.4, -28.1), (78.0, -27.9), (78.0, -13.5), (75.0, -13.5)])
    p.append(part(pod, 0, 14.0))
    # The long white face to the forecourt, rising higher.
    p.append(part(box(93.9, 111.6, -9.4, 15.0), 0, 17.5))
    # The entrance block at the corner with the old building: glass at the ground, white boxes cantilevered toward
    # the quay with a glass band between them, and a black box with a window on top.
    p.append(part(box(80.6, 93.8, 6.5, 13.0), 0, 5.0))
    p.append(part(box(80.3, 93.8, 6.5, 20.8), 5.0, 9.0))
    p.append(part(box(81.0, 93.0, 6.5, 18.0), 9.0, 11.5))
    p.append(part(box(80.3, 93.8, 6.5, 20.8), 11.5, 16.0))
    p.append(part(box(78.0, 93.8, 2.0, 17.0), 16.0, 24.0))
    # Above the white face: a black box, and the glazed cafe floor on the sculpture terrace under a grey box.
    p.append(part(box(98.5, 105.5, 3.0, 15.0), 17.5, 25.0))
    p.append(part(box(105.5, 111.6, -6.0, 11.0), 17.5, 21.5))
    p.append(part(box(105.0, 111.0, 3.0, 13.0), 21.5, 24.5))
    # The black box cantilevered at the north-east corner.
    p.append(part(box(108.0, 114.5, 7.0, 15.0), 11.0, 21.0))
    # On George Street: a black box over the shop and the sign box, and a rust-coloured box over the white base.
    p.append(part(box(78.0, 85.5, -27.9, -11.0), 14.0, 24.0))
    p.append(part(box(85.5, 91.6, -28.1, -11.0), 14.0, 24.0))
    # The outline OpenStreetMap draws for the whole museum.
    o = s.ring([(91.9, -10.9), (106.8, -9.4), (106.7, -7.5), (113.6, -7.5), (113.8, -0.5), (111.8, -0.6),
                (111.6, 15.0), (93.9, 14.7), (93.8, 20.6), (80.3, 20.8), (80.6, 6.5), (76.0, 6.4), (76.0, 0.1),
                (74.8, 0.0), (74.8, 9.3), (60.9, 9.3), (60.9, 0.0), (44.1, 0.0), (44.0, 1.7), (30.9, 1.6), (30.8, -0.2),
                (14.2, -0.1), (14.2, 9.1), (0.0, 9.2), (0.0, 0.0), (-1.4, 0.0), (-1.4, -14.7), (0.1, -14.8),
                (0.2, -23.9), (15.1, -23.9), (15.1, -28.1), (61.0, -28.0), (61.1, -23.6), (74.9, -23.5), (75.0, -13.5),
                (78.0, -13.5), (78.0, -27.9), (91.4, -28.1)])
    # Its mark: the east front, the clock tower and lantern over the penthouse and the six-storey slab.
    mark = ['.....#.....',
            '....###....',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    # Seen from the water, as in the photographs: the camera looks west at the east front.
    return {'o': [o], 'p': p, 'v': 275, 'g': mark}
