"""Oklahoma City Museum of Art (Donald W. Reynolds Visual Arts Center): a windowless stone block with a curved front, split by a
glass entrance between two piers, joined to a lower hall behind the front of the old Centre Theatre; one canopy runs along both.

Measured: the plan and every height come from the open USGS laser survey of 2018 (OK_Panhandle_B1B_2018), read in this frame: block
20.4 m, piers 22.1 m, glass prow 22.2 m, vaulted roof 26.4 m, lower hall 12.4 m, old theatre front 8 m, canopy 3.4 m. The
OpenStreetMap outline agrees to about a metre. Heights are above the drive in front. Estimated: the thickness of the canopy (0.5 m)
and the exact shape of the glass prow, taken from photographs and the survey together.

`along` runs east along Couch Drive (bearing 91.5), `out` south, toward the front; zero is 35.4697, -97.5204, inside the building.
"""


def draw(h):
    s = h.site(91.5, 35.4697, -97.5204)
    p = []
    add = lambda ring, base, top, roof=0, shape='': p.append(h.part(ring, base, top, roof, shape))
    curve = [(-58.2, 12.3), (-54, 13.8), (-50, 15), (-45, 16.2), (-40, 17), (-37.6, 17.4)]
    curve2 = [(-16.6, 17.4), (-12, 16.8), (-8, 15.9), (-4, 14.9), (0, 13.6), (3.8, 12.2)]
    glass = [(-32.4, 17.4), (-32.4, 15.3), (-21.6, 15.3), (-21.6, 17.4)]
    # the tall block, its two piers, the glass prow between them
    block = curve + glass + curve2 + [(3.8, -13.3), (-58.2, -13.5)]
    add(s.ring(block), 0, 20.4)
    add(s.box(-37.6, -32.4, 7.6, 18.2), 0, 22.1)
    add(s.box(-21.6, -16.6, 7.6, 18.2), 0, 22.1)
    add(s.ring([(-30.3, 15.3), (-23.9, 15.3), (-27.1, 18)]), 0, 20.4)
    add(s.ring([(-30.3, 14.8), (-27.1, 12), (-23.9, 14.8), (-27.1, 18)]), 20.4, 22.2, 1.8, 'pyramidal')
    # the glass point on the back
    add(s.ring([(-31, -13.4), (-27.5, -16.4), (-23.8, -13.4)]), 0, 20.2)
    # the vaulted roof set back on the block, and the lift house in front of it
    add(s.box(-49, -4.8, -7.3, 3.2), 20.4, 26.5, 4, 'round')
    p[-1][6] = 1    # its crown runs from front to back
    add(s.box(-32.8, -21.4, 3.2, 6.2), 20.4, 22.6)
    # the lower hall, its shallow roof, and the two plant houses
    add(s.ring([(3.8, -13.3), (52.9, -13.3), (52.9, 12.4), (50, 13.6), (45, 14.9), (40, 16), (34, 17.3), (27, 17.9), (18.4, 17.7),
                (18.4, 12.3), (3.8, 12.3)]), 0, 12.4)
    add(s.box(-8, 32, -12.8, 11.8), 12.4, 14.5, 2.1, 'hipped')
    add(s.box(30.8, 39, -8.8, -4), 12.4, 14.8)
    add(s.box(33, 41.6, 6.4, 10.8), 12.4, 15.1)
    # the front of the old theatre, lower
    add(s.ring([(-11.5, 16.7), (-8, 15.9), (-4, 14.9), (0, 13.6), (3.8, 12.3), (18.4, 12.3), (18.4, 17.4), (-11.5, 17.2)]), 0, 8)
    # the canopy along the front and round the east end
    edge = [(-37.4, 22.9), (-32, 22), (-27, 21.4), (-22, 22), (-17, 22.8), (-16.2, 20.7), (4, 20.6), (16, 21.3), (24, 21.4), (32, 20.6),
            (40, 19.2), (48, 16.8), (55.8, 14)]
    add(s.ring(edge + [(55.8, -13.3), (52.9, -13.3), (52.9, 12.4), (50, 13.6), (45, 14.9), (40, 16), (34, 17.3), (27, 17.9), (18.4, 17.6),
                       (-16.6, 17.2), (-16.6, 18.2), (-21.6, 18.2), (-21.6, 15.3), (-23.9, 15.3), (-27.1, 18), (-30.3, 15.3),
                       (-32.4, 15.3), (-32.4, 18.2), (-37.4, 18.2)]), 2.9, 3.4)
    o = s.ring(curve + [(-37.6, 18.2), (-32.4, 18.2), (-32.4, 15.3), (-30.3, 15.3), (-27.1, 18), (-23.9, 15.3), (-21.6, 15.3), (-21.6, 18.2),
                (-16.6, 18.2), (-16.6, 17.2), (18.4, 17.6), (27, 17.9), (34, 17.3), (40, 16), (45, 14.9), (50, 13.6), (52.9, 12.4),
                (52.9, -13.3), (-23.8, -13.4), (-27.5, -16.4), (-31, -13.4), (-58.2, -13.5)])
    return {'o': [o], 'p': p, 'v': 1.5, 'g': [
        '..##...##..',
        '####.#.####',
        '####.#.####',
        '####.#.####',
        '####.#.####',
        '####.#.####',
        '####.#.####',
        '###########',
        '.##.#.#.##.',
        '.##.#.#.##.']}
