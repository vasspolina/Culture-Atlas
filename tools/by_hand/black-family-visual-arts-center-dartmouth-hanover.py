"""Black Family Visual Arts Center, 22 Lebanon Street, Hanover NH (Machado and Silvetti Associates, opened 2012).

Sources: OpenStreetMap's outline (way 262924500, named "Black Family Visual Arts Center", 3 levels), and the
architects' photographs on machado-silvetti.com (Anton Grassl/Esto): the Lebanon Street front seen from the southwest
with the Hood Museum and the Hopkins Center to its left, the southeast corner, and the glass entrance volume on the Arts
Plaza at the west side. Published: three storeys round a three-storey atrium (the Arts Forum), 105,000 sq ft, slate
and precast ground floor, fritted glass volumes on the upper floors. Estimated from the photographs: ground storey
6 m, slate parapet 15 m, the metal band on the east wing 16.6 m, the two glass volumes 17.5 m, the atrium skylight
18 m. The tall brick chimney seen behind the building belongs to the college heating plant to the northeast and is
not drawn.

The footprint is OpenStreetMap's (about 59 m on Lebanon Street by 54 m deep). `along` runs east along Lebanon Street
from the building's southwest corner; `out` runs south, square to it, so the street front is at out = 0 and the back
at out = -54.
"""


def draw(h):
    s = h.site(86.3, 43.7010992, -72.2872097)
    part = h.part
    p = []
    outline = [(0, 0), (59.4, 0), (59.4, -34.3), (55.4, -34.3), (55.4, -52.1), (31.4, -52.1), (31.4, -49.9),
               (22.6, -49.9), (22.6, -54.0), (3.7, -54.0), (3.7, -25.8), (0, -25.7)]
    o = s.ring(outline)
    G, T, M, X = 6.0, 15.0, 16.6, 17.5   # ground storey, slate parapet, metal band, glass volumes

    # The ground storey over the whole lot: glass and precast on the street, set back a little under the slate box.
    p.append(part(s.ring([(0, -1.0), (46, -1.0), (46, 0), (59.4, 0), (59.4, -34.3), (55.4, -34.3), (55.4, -52.1),
                          (31.4, -52.1), (31.4, -49.9), (22.6, -49.9), (22.6, -54.0), (3.7, -54.0), (3.7, -25.8),
                          (0, -25.7)]), 0, G))
    # The slate box on Lebanon Street: two upper storeys, the west two thirds of the front.
    p.append(part(s.box(0, 36, 0, -20), G, T))
    # The glass conference volume between the slate box and the east wing, standing above both.
    p.append(part(s.box(36, 46, -0.5, -14), G, X))
    # The east wing: three storeys with a metal band on top, two slate bays standing out on the street.
    p.append(part(s.box(46, 59.4, 0, -34.3), G, T))
    p.append(part(s.box(46.6, 58.8, -0.6, -33.7), T, M))
    p.append(part(s.box(47.5, 51.5, 0.6, 0), G + 0.4, M - 0.6))
    p.append(part(s.box(53.5, 57.5, 0.6, 0), G + 0.4, M - 0.6))
    # The studios behind, round the atrium: west and north ranges, and the range against the east wing.
    p.append(part(s.box(3.7, 22, -20, -54), G, T))
    p.append(part(s.box(22, 31.4, -36, -49.9), G, T))
    p.append(part(s.box(31.4, 55.4, -34.3, -52.1), G, T))
    p.append(part(s.box(36, 46, -14, -20), G, T))
    p.append(part(s.box(0, 3.7, -20, -25.7), G, T))
    # Metal bands over the studio ranges, set back from the slate (seen over the plaza front).
    p.append(part(s.box(4.5, 21, -38, -53), T, M))
    p.append(part(s.box(32, 54.5, -35, -51.3), T, M))
    # The Arts Forum: the atrium, roofed by a raised skylight over the middle of the block.
    p.append(part(s.box(22, 36, -20, -36), G, T))
    p.append(part(s.box(24, 34, -22, -34), T, 18.0, 2.4, 'gabled'))
    # The entrance on the Arts Plaza: the glass volume on the west side, over a canopy and the lobby doors.
    p.append(part(s.box(1.2, 9, -26.5, -36.5), G - 1.0, X))
    p.append(part(s.box(-1.5, 3.7, -26.0, -40.0), 3.6, 4.2))

    mark = ['.......###.',
            '########.##',
            '#.#.#.##.##',
            '#.#.#.##.##',
            '########.##',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Lebanon Street at the corner of the Arts Plaza, as in the photographs: the camera looks northeast.
    return {'o': [o], 'p': p, 'v': 35, 'g': mark}
