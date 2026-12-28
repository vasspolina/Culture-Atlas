"""Kunsthalle Rostock, Hamburger Straße 40, Rostock: a square white block over a brick ground floor (planned from 1964, opened in 1969), its flat
roof set with rows of saw-tooth roof lights round one large tilted glass roof; and, joined by a glass link, the Schaudepot of 2018, a lower
square store in green glass with a set-back roof storey.

Measured: plan, the open LoD2 building model, which agrees with the state's 20 cm aerial; heights, the state's open 1 m lidar (edge of the
white block 10.8 m above the entrance forecourt, glass roof to 11.6; Schaudepot edge 9.6, its sunken roof 8.5, roof storey 11.4; link 7.8;
porch 2.8). Position of the roof lights: the aerial.
Worked out from a frontal photograph: top of the brick floor 3.7 m, and where the glazed entrance front begins and ends.
Estimated: depth of the recessed entrance front (2 m), height of the roof lights (0.9 m) and which way the northern and southern rows fall.
Left out: machinery on the roof, the sculptures and the garden. Dates: the Kunsthalle's own page.

`along` runs from the Schaudepot to the entrance front (bearing 115.7), `out` runs to the garden and the pond.
"""


def draw(h):
    s = h.site(115.7, 54.0986, 12.0878)
    r, b, part = s.ring, s.box, h.part

    def tilt(ring, base, top, rise, falls):
        q = part(ring, base, top, rise, 'skillion')
        q[5] = falls % 360
        return q
    east, garden = 115.7, 205.7
    # brick floor with the glazed front set back, and the white block above it
    p = [part(r([(-22.5, -13.3), (14.0, -13.3), (14.0, -6.4), (12.0, -6.4), (12.0, 17.8), (14.0, 17.8), (14.0, 23.2), (-22.5, 23.2)]), 0, 3.7),
         part(b(-22.8, 14.3, -13.6, 23.5), 3.7, 10.8),
         part(b(12.0, 19.8, 11.1, 17.2), 0, 2.8),
         tilt(b(-11, 2.7, -2, 12), 10.8, 11.8, 1.0, east + 180)]
    # roof lights
    for k in range(8):
        o = -6.8 + 3.05 * k
        end = k in (0, 7)
        p += [tilt(b(-19.8, -16.4 if end else -13.4, o, o + 1.7), 10.8, 11.7, .9, garden + 180),
              tilt(b(8 if end else 4.8, 11.2, o, o + 1.7), 10.8, 11.7, .9, garden + 180)]
    for k in range(8):
        a = -15.8 + 3.02 * k
        end = k in (0, 7)
        p.append(tilt(b(a, a + 1.7, 17 if end else 13.9, 20.3), 10.8, 11.7, .9, east + 180))
        if k in (0, 1, 6, 7):
            p.append(tilt(b(a, a + 1.7, -10.6, -7.2 if end else -4.2), 10.8, 11.7, .9, east + 180))
    # glass link and Schaudepot
    p += [part(b(-31.0, -22.8, 16.7, 20.7), 0, 7.8), part(b(-59.1, -31.0, 15.8, 44.9), 0, 8.5)]
    rim = part(b(-59.1, -31.0, 15.8, 44.9), 8.5, 9.6)
    rim[0].append(b(-57.2, -32.9, 17.7, 42.6))
    p += [rim, part(b(-51.8, -38.4, 23.1, 36.1), 8.5, 11.4)]
    mark = ['.....#.#.#.',
            '....#######',
            '....#######',
            '###.#######',
            '###.#######',
            '#####.....#',
            '###.#.###.#',
            '###.#.###.#']
    o = [r([(-22.8, -13.6), (14.3, -13.6), (14.3, 11.1), (19.8, 11.1), (19.8, 17.2), (14.3, 17.2), (14.3, 23.5), (-22.8, 23.5), (-22.8, 20.7),
            (-31, 20.7), (-31, 44.9), (-59.1, 44.9), (-59.1, 15.8), (-31, 15.8), (-31, 16.7), (-22.8, 16.7)])]
    # From the pond side: garden front left, entrance front right.
    return {'o': o, 'p': p, 'v': 345, 'g': mark}
