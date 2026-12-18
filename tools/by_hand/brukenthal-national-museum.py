"""Brukenthal Palace, Sibiu (built 1778 to 1788 for Baron Samuel von Brukenthal, late Baroque after Viennese palaces;
architect not recorded). The Brukenthal National Museum's European gallery; its record is Piata Mare 4-5, and the Blue
House at no. 5 next door, also the museum's, is left to its own mapping.

There is no tools/by_hand/mapped file for it. OpenStreetMap maps the palace (relation 6565010, 'Palatul Brukenthal':
26.1 m, mansard) with building parts in good detail; their corners are taken here into metres. The palace is a front
block on the west side of the Piata Mare, 35.5 m along the square and 24 m deep, with a court behind it, closed by two
side wings and a rear wing. The front block's walls stand 14.55 m (OSM; the photographs give about 15 m against the
35.5 m front); over them the tall broken roof of the photographs, three tiers with two rows of dormers: a steep band
to 18.1 m, a second to 20.45 m and a hipped top to 24.1 m, with two chimneys to 26.1 m (OSM heights). The wings stand
13 m with gabled roofs to 18.5 m (OSM). Sources: OSM parts, the views from the square on Wikimedia Commons
(Palatul_Brukenthal_din_Sibiu.jpg, Brukenthalpalais_Hermannstadt.jpg, PiataMareNr4.JPG) and an aerial image, which
shows the front block, the long court and the rear wing as mapped. No height of the palace is published; all heights
are OSM's, checked against the photographs.

`along` runs north-west along the front on the square (bearing 317.7), from its south corner (along -17) to its north
corner (along 18.6); `out` runs out to the square (north-east): the front is at out = 5.7, the rear wing ends at -64.
"""


def draw(h):
    s = h.site(317.66)   # origin at the pin, inside the front block
    part = h.part
    p = []
    outline = [s.ring([(13.7, -64.6), (4.0, -63.5), (-10.7, -62.0), (-18.1, -61.2), (-17.0, 2.8), (-16.9, 5.7),
                       (18.6, 5.7), (18.5, 4.0)]),
               s.ring([(9.1, -18.2), (-6.1, -18.0), (-8.4, -51.3), (6.1, -52.0)])]
    # The front block, to its cornice.
    p.append(part(s.ring([(-16.9, 5.7), (18.6, 5.7), (18.5, 4.0), (17.0, -18.4), (9.1, -18.2), (-6.1, -18.0),
                          (-17.4, -17.7), (-17.0, 2.8)]), 0, 14.55))

    # Its broken roof: each tier a band of four slopes falling outward round a level core, then the hipped top.
    def tier(r0, r1, lo, hi):
        (a0, a1, o0, o1), (b0, b1, q0, q1) = r0, r1
        sides = [([(a0, o1), (a1, o1), (b1, q1), (b0, q1)], 47.66),     # to the square
                 ([(a1, o1), (a1, o0), (b1, q0), (b1, q1)], 317.66),    # north-west end
                 ([(a1, o0), (a0, o0), (b0, q0), (b1, q0)], 227.66),    # to the court
                 ([(a0, o0), (a0, o1), (b0, q1), (b0, q0)], 137.66)]    # south-east end
        for pts, down in sides:
            p.append([[s.ring(pts)], lo, hi, hi - lo, 'skillion', down, 0])
        p.append(part(s.box(b0, b1, q0, q1), lo, hi))
    r0, r1, r2 = (-17.2, 18.6, -18.4, 5.8), (-16.0, 17.4, -17.0, 4.5), (-13.9, 14.8, -14.7, 2.3)
    tier(r0, r1, 14.55, 18.1)
    tier(r1, r2, 18.1, 20.45)
    p.append(part(s.box(*r2), 20.45, 24.1, 3.65, 'hipped'))
    # The two chimneys seen above the ridge from the square.
    p.append(part(s.box(-5.2, -3.8, -6.7, -5.7), 23.3, 26.1))
    p.append(part(s.box(7.9, 9.3, -6.7, -5.7), 23.3, 26.1))

    # The side wings along the court, and the rear wing across its far end.
    p.append(part(s.ring([(-17.4, -17.7), (-6.1, -18.0), (-8.4, -51.3), (-17.9, -50.8)]), 0, 13))
    p.append(part(s.ring([(9.1, -18.2), (17.0, -18.4), (14.6, -52.4), (6.1, -52.0)]), 0, 13))
    rear = [(-17.9, -50.8), (-8.4, -51.3), (6.1, -52.0), (14.6, -52.4), (13.7, -64.6), (4.0, -63.5), (-10.7, -62.0),
            (-18.1, -61.2)]
    p.append(part(s.ring(rear), 0, 13))
    p.append(part(s.ring([(-17.3, -15.8), (-5.9, -15.8), (-8.7, -56.4), (-18.0, -56.4)]), 13, 18.5, 5.5, 'gabled'))
    p.append(part(s.ring([(14.2, -58.1), (5.5, -58.1), (9.2, -16.3), (17.1, -16.3)]), 13, 18.5, 5.5, 'gabled'))
    p.append(part(s.ring(rear), 13, 18.5, 5.5, 'gabled'))

    # Its mark: the front on the square, two chimneys, the tiered roof with dormers, the portal in the middle.
    mark = ['...#...#...',
            '..#######..',
            '.#########.',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '####...####']
    # Seen from the Piata Mare, looking south-west at the front.
    return {'o': outline, 'p': p, 'v': 227.66, 'g': mark}
