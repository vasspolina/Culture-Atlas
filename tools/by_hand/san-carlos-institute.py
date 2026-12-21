"""San Carlos Institute, 516 Duval Street, Key West, Florida (Francisco Centurion, opened 10 October 1924; the facade
partly collapsed in 1981, restored and reopened in January 1992).

A two-storey Cuban baroque block on Duval Street: a three-bay front with three arches on the ground floor, a wrought
iron balcony across the first floor, a deep cornice, and over the middle bay a scrolled pediment carrying the Cuban arms,
flanked by two pedestals with urns, with plain pedestals at the corners. The 375-seat auditorium lies behind the front.

Sources: OpenStreetMap way 495116921 "San Carlos Institute" (wikidata Q22058823), a clean rectangle 16.2 m along Duval
by 28.5 m deep, taken as the outline. Photographs seen: Wikimedia Commons "San Carlos Institute Exterior 1.jpg" (the
whole Duval front, straight on) and "San Carlos Institute Exterior 2.jpg" (the pediment and urns). Published: two
storeys, the dates, the 375 seats (Wikipedia, institutosancarlos.org, hmdb.org). Estimated: every height, scaled from
the front photograph on the 16.2 m frontage: cornice 12.5 m, corner pedestals 13.8 m, pediment 14.3 m, urns 14.6 m,
balcony at 7 m. No photograph of the back or an aerial with shadows was seen: the depth of the two-storey front range
(9 m) and the auditorium roof behind it (flat, 11 m) are guesses.

Frame: h.site(145.5) at the north corner of the front, -81.8025606, 24.555386: `along` runs south-east down Duval
Street along the front, `out` runs south-west into the building, in metres.
"""

LAT, LON = 24.555386, -81.8025606
W, D = 16.2, 28.5


def draw(h):
    s = h.site(145.5, LAT, LON)
    part = h.part
    p = [
        part(s.box(0, W, 0, 9), 0, 12.5),                # two-storey front range to the top of the cornice
        part(s.box(0.2, W - 0.2, 9, D), 0, 11.0),        # auditorium behind (height estimated)
        part(s.box(-0.3, W + 0.3, -0.6, 1.0), 11.8, 12.6),   # the deep cornice
        part(s.box(0.2, W - 0.2, -1.0, 0), 7.0, 7.3),    # balcony slab across the first floor
        part(s.box(0.2, W - 0.2, -1.0, -0.9), 7.3, 8.3),  # its railing
        part(s.box(6.2, 10.0, -0.3, 0.8), 12.5, 13.7),   # scrolled pediment over the middle bay
        part(s.box(7.0, 9.2, -0.3, 0.8), 13.7, 14.3, 0.6, 'gabled'),  # its crest with the arms
    ]
    for a in (5.1, 11.1):                                 # pedestals flanking the pediment, with urns
        p.append(part(s.box(a - 0.5, a + 0.5, -0.4, 0.6), 12.5, 13.8))
        p.append(part(s.circle(a, 0.1, 0.35, 16), 13.8, 14.6, 0.5, 'dome'))
    for a in (0.6, W - 0.6):                              # plain corner pedestals
        p.append(part(s.box(a - 0.6, a + 0.6, -0.4, 0.8), 12.5, 13.8))
    return {
        'o': [s.box(0, W, 0, D)],
        'p': p,
        'v': 235.5,
        'g': [
            '....#.#....',
            '...#####...',
            '#.#######.#',
            '###########',
            '#.#..#..#.#',
            '#.#..#..#.#',
            '###########',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#',
        ],
    }
