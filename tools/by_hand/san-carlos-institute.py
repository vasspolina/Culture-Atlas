"""San Carlos Institute, 516 Duval Street, Key West, Florida (Francisco Centurion, opened 10 October 1924; the facade
partly collapsed in 1981, restored and reopened in January 1992).

A two-storey Cuban baroque block on Duval Street: the upper floor stands over an open arcade of three arches along the
pavement, with the doors in a wall behind it. The front block has a flat roof, higher in the middle; the auditorium
behind it is as wide as the front and has one long gabled roof.

Place: OpenStreetMap puts the name "San Carlos Institute" on way 495116921, which is the plain white one-storey shop
beside it. The Institute is the next building to the north-west, ways 495116917 (front) and 495116920 (auditorium). The
photographs of the front show the white shop on its left and a narrow passage and a grey gabled shop on its right, as the
aerial does; and the laser survey finds the building of the photographs' height there, and only 4.5 m at the other.

Sources: those two ways for the outline, 15.2 m along Duval by 48.5 m deep. Heights measured: USGS 3DEP laser survey (Florida
Keys, NOAA 2019), above the pavement: front wall 12.9 m, terrace behind it 11.9 m, middle roof 13.9 m, the link to the
auditorium 12.2 m, auditorium eaves 12.0 m and ridge 15.8 m. Photographs of the front straight on and from both sides
(imaginoso.com, TripAdvisor, placestogobuildingstosee.blogspot.com, Alamy), scaled on the 15.2 m front: piers, arch heights
4.7 m (drawn with straight heads), upper floor from 5.6 m. Estimated: the depth of the arcade, 3 m. The balcony, urns, scrolled pediment and roof
machinery are left out.

Frame: h.site(145.5) at the east corner of the front, -81.8025606, 24.555386: `along` runs south-east down Duval Street,
so the building lies at along -15.2 to 0; `out` runs south-west into the building, in metres.
"""

LAT, LON = 24.555386, -81.8025606
W, D = -15.2, 48.5
ARCADE = 3.0


def draw(h):
    s = h.site(145.5, LAT, LON)
    part = h.part
    p = [
        part(s.box(W, 0, ARCADE, 19.5), 0, 5.6),           # ground floor behind the arcade
        part(s.box(W, 0, 0.9, 19.5), 5.6, 11.9),           # upper floor, out over the arcade
        part(s.box(W, 0, 0, 0.9), 4.6, 12.9),              # the front wall, from the arches to above the terrace
        part(s.box(-11.6, 0, 3.6, 19.5), 11.9, 13.9),      # the higher middle roof
        part(s.box(-12.4, -2.6, 19.5, 22.5), 0, 12.2),     # the link
        part(s.box(W, 0, 22.5, D), 0, 15.8, 3.8, 'gabled'),  # the auditorium
        part(s.box(W, W + 0.5, 0.9, ARCADE), 0, 5.6),      # end walls of the arcade
        part(s.box(-0.5, 0, 0.9, ARCADE), 0, 5.6),
    ]
    for a0, a1 in ((W, -13.7), (-10.8, -9.0), (-6.2, -4.4), (-1.5, 0)):    # the four piers
        p.append(part(s.box(a0, a1, 0, 0.9), 0, 4.6))
    return {
        'o': [s.box(W, 0, 0, D)],
        'p': p,
        'v': 235.5,
        'g': [
            '....###....',
            '###########',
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
