"""Australian Museum, Sydney (Mortimer Lewis, Long Gallery wing on William Street, 1846 to 1857; Alexander Dawson and
James Barnet, College Street wing facing Hyde Park, 1861 to 1868; W. L. Vernon, south wing, 1896 to 1910, third storey
1927; Parkes/Farmer eastern wing on William Street, Joseph van der Steen under Edward Farmer, 1959 to 1963; Collections
and Research Building, JPW Architects, 2008; Crystal Hall entrance, Neeson Murcutt, 2015).

OpenStreetMap outlines the block well (way 16748926, traced from imagery; its corners lie square to William Street) but
stands it at one flat 9.6 m. Here the mapped outline is kept, copied into this frame, and split into the wings the
museum's own history of its buildings names, placed from the Esri World Imagery of the block and from photographs on
Wikimedia Commons: two views from Sydney Tower (2019 and an undated one, looking south-east over Hyde Park at both
streets), the William Street front with the Crystal Hall, and the corner of College and William Streets. The tall
striped Collections and Research Building on William Street, beside the Parkes/Farmer wing, is mapped as a separate
two-level building (way 556396388); it is drawn from that outline, carried west to meet the wing as the photographs show.

Published: the storey counts (Lewis wing raised to three storeys in 1890 to 1892; the College Street wing three storeys
with an extra storey in the central pediment; the south wing three storeys from 1927; the Parkes/Farmer wing six storeys,
two of them below ground). Estimated from the photographs: every height in metres (College Street wing to its balustrade
18.5 m, its pedimented centre 22 m at the eaves and 26 m at the ridge; Lewis wing 17.5 m under a low copper roof;
Parkes/Farmer wing 22 m; Collections and Research Building 27 m; Crystal Hall 10 m), the extent of the hall roof and
the glazed roof behind it, and the heights of the flat-roofed infill inside the block.

`along` runs east-south-east down William Street from the museum's north-west corner, at College Street; `out` runs
south-south-west from the William Street front, down College Street towards Sydney Grammar School. The College Street
front lies at along = 0, its pedimented centre between out = 20.4 and out = 39.
"""


def draw(h):
    s = h.site(99.5, -33.8740044, 151.2127396)
    part = h.part
    p = []

    def block(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The mapped outline of the block (OSM way 16748926), in this frame.
    museum = s.ring([(0, 0), (10.3, 0), (10.3, 1.7), (44.5, 1.7), (44.5, -8.6), (65.4, -8.6), (65.4, 1.7),
                     (107.2, 1.7), (107.2, 60.4), (17.4, 60.4), (17.4, 61.8), (-0.1, 61.8), (-0.1, 47.6),
                     (2.5, 47.6), (2.5, 39.0), (-3.2, 39.0), (-3.2, 20.4), (1.8, 20.4), (1.8, 8.0), (0, 8.0)])
    tower = s.box(107.2, 120.3, -8.5, 16.4)

    # College Street wing (Barnet): the north flank at the corner of William Street, and the south flank,
    # three storeys to the balustrade under low copper roofs.
    block([(0, 0), (10.3, 0), (10.3, 1.7), (12, 1.7), (12, 20.4), (1.8, 20.4), (1.8, 8.0), (0, 8.0)], 0, 18.5)
    box(1.0, 11.0, 1.5, 19.4, 18.5, 20.5, 2.0, 'hipped')
    block([(2.5, 39.0), (24, 39.0), (24, 42.4), (17.4, 42.4), (17.4, 61.8), (-0.1, 61.8), (-0.1, 47.6), (2.5, 47.6)],
          0, 18.5)
    box(1.0, 16.4, 40.0, 60.8, 18.5, 20.5, 2.0, 'hipped')
    # Its centre: the pedimented front on College Street, and behind it the hall under one gabled roof whose
    # pediment faces the park.
    box(-3.2, 24, 20.4, 39.0, 0, 26.0, 4.0, 'gabled')
    # The glazed roof behind the hall.
    box(24, 34, 20.1, 40.0, 17.0, 21.5, 3.0, 'gabled')

    # Lewis wing on William Street: three storeys behind a balustrade, low copper roofs above it.
    box(12, 44.5, 1.7, 20.1, 0, 17.5)
    box(13, 43.5, 2.7, 19.1, 17.5, 19.5, 2.0, 'hipped')

    # Flat-roofed galleries and plant filling the middle of the block.
    block([(24, 20.1), (44.5, 20.1), (44.5, 22), (79.4, 22), (79.4, 42.4), (24, 42.4)], 0, 16.0)
    box(34, 79.4, 20.1, 42.4, 16.0, 17.0)

    # South wing (Vernon), along the school's boundary, under a long copper roof.
    box(17.4, 79.4, 42.4, 60.4, 0, 19.0, 4.0, 'gabled')

    # Parkes/Farmer wing: the blank sandstone-clad box on William Street, and the block behind its east end.
    box(44.5, 107.2, 1.7, 22, 0, 22.0)
    box(79.4, 107.2, 22, 40, 0, 22.0)
    box(79.4, 107.2, 40, 60.4, 0, 12.0)

    # Crystal Hall: the glass entrance hall standing out into William Street.
    box(44.5, 65.4, -8.6, 1.7, 0, 10.0)

    # Collections and Research Building, the striped tower at the east end of the William Street front.
    p.append(part(tower, 0, 27.0))

    # Its mark: the College Street front, the pediment over the columns of its centre between the two flanks.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########']
    # Seen from Hyde Park at the corner of College and William Streets, looking south-east, as from Sydney Tower.
    return {'o': [museum, tower], 'p': p, 'v': 125, 'g': mark}
