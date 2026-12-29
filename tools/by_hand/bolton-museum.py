"""Bolton Museum, Art Gallery, Library and Aquarium: the south end of Le Mans Crescent, with the Ionic portico in the hollow of the
curve and a plain attic standing over it.

The crescent is one long front of several buildings. Only the museum and library is drawn, as OpenStreetMap divides it;
the offices and the arches that carry the curve on to the north are left out.
Measured: plan from OpenStreetMap's outline; every roof from the Environment Agency's 1 m lidar surface model, above the
paving of the crescent (95 m; the south end stands on ground about 2 m higher).
Estimated from photographs (Flickr 13967194828, 26556966461, 6522513307, 8016682051): the portico's recess, columns and steps.
Two frames share the pin: in `s`, `along` runs up the long east wall to the north-north-west (bearing 349) and `out` east;
in `t`, `along` runs across the portico (bearing 116) and `out` runs back into the building, so the street is at minus.
"""


def draw(h):
    s, t = h.site(349), h.site(116)
    part = h.part
    p = []

    def box(f, a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(f.box(a0, a1, o0, o1), base, top, roof, shape))
    # South range, its roof lit by one long lantern.
    p.append(part(s.ring([(-42.7, -8.0), (-39.3, -12.4), (-33, -12.5), (-33, 31.2), (-35.2, 31.3), (-39.7, 27.1), (-41.4, 4.9)]), 0, 14.3))
    box(s, -39.8, -35.4, -10.5, 28.0, 14.3, 15.8, 0.8, 'hipped')
    # East range on the street, with its raised middle and the parapet in front of it.
    p.append(part(s.ring([(-33, 13.8), (2, 13.8), (9, 22), (10.7, 28.1), (8.2, 29.9), (5.9, 30.6), (-33, 31.2)]), 0, 14.0))
    box(s, -32.0, 0.0, 19.7, 26.0, 14.0, 15.9, 0.6, 'hipped')
    box(s, -36.5, 6.0, 27.4, 28.8, 14.0, 15.1)
    # West galleries under two ridges, the glazed middle, and the light well beside it.
    box(s, -33, -0.5, -12.7, 3.2, 0, 11.3)
    box(s, -33, 7.6, -12.8, -10.3, 0, 12.7)
    box(s, -33, -0.5, -10.3, -5.8, 11.3, 13.6, 2.0, 'gabled')
    box(s, -33, -0.5, -5.4, 3.0, 11.3, 13.1, 1.8, 'gabled')
    box(s, -33, -2.5, 3.2, 8.4, 0, 9.2)
    box(s, -33, -2.5, 8.4, 11.3, 0, 10.8)
    box(s, -33, -2.5, 11.3, 13.8, 0, 5.8)
    # The link round the small yard on the north side.
    box(s, -0.5, 0.6, -12.8, 3.2, 0, 12.5)
    box(s, 0.6, 2.5, -10.3, 3.2, 0, 10.5)
    box(s, 2.5, 7.6, -10.3, -6.2, 0, 10.9)
    box(s, 2.5, 7.6, -2.2, 3.2, 0, 10.2)
    p.append(part(t.ring([(-3.2, -0.7), (-6.3, -4.8), (-3.3, -7.2), (-2.7, -12.6), (3, -12.6), (3, -3)]), 0, 13.2))
    p.append(part(t.circle(5.2, -8.2, 5.6, 28), 0, 15.0))              # the round hall behind the entrance
    # The entrance block on the curve, open in the middle for the portico.
    p.append(part(t.ring([(-4.4, -26.2), (-0.5, -25.7), (2.7, -25.35), (2.7, -12.6), (-4.6, -12.6)]), 0, 14.3))
    p.append(part(t.ring([(9.3, -25.0), (16, -24.8), (18.5, -23.9), (20.4, -22.7), (25, -16.5), (20, -12.6), (9.3, -12.6)]), 0, 14.3))
    box(t, 2.7, 9.3, -22.3, -12.6, 0, 14.3)
    box(t, 2.7, 9.3, -25.2, -22.3, 11.9, 14.3)
    box(t, 2.7, 9.3, -25.6, -22.3, 0, 1.4)
    box(t, 2.0, 10.0, -26.6, -25.6, 0, 0.9)
    box(t, 2.0, 10.0, -27.4, -26.6, 0, 0.4)
    for a in (3.6, 8.4):
        p.append(part(t.circle(a, -24.5, 0.55, 12), 1.4, 11.3))
        box(t, a - 0.8, a + 0.8, -25.1, -23.9, 11.3, 11.9)
    box(t, -4.2, 16.0, -24.4, -22.3, 14.3, 15.3)                       # the blocking course under the attic
    outer = [(-3.6, -22.6), (14.2, -22.2), (15.4, -12.6), (-4.4, -12.7)]
    p.append(part(t.ring(outer), 14.3, 17.1))
    rim = part(t.ring(outer), 17.1, 18.7)
    rim[0].append(t.ring([(-2.8, -21.8), (13.4, -21.4), (14.5, -13.4), (-3.5, -13.5)]))
    p.append(rim)
    box(t, 0.3, 9.3, -20.0, -15.2, 17.1, 18.6, 1.0, 'hipped')
    o = [(7.6, -12.9), (7.5, -6.2), (2.5, -6.2), (2.5, -2.2), (7.6, -2.2), (7.8, 1.7), (11.2, 5.0), (14.1, 2.0), (24.3, 12.8), (18.5, 18.6),
         (13.6, 24.4), (10.7, 28.1), (8.2, 29.9), (5.9, 30.6), (-35.2, 31.3), (-39.7, 27.1), (-41.4, 4.9), (-42.7, -8.0), (-39.3, -12.4)]
    mark = ['..#######..',
            '..#.....#..',
            '###########',
            '#.........#',
            '###########',
            '#.##...##.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########']
    # From the crescent by the town hall: the portico, with the long east wall running away on the left.
    return {'o': [s.ring(o)], 'p': p, 'v': 222, 'g': mark}
