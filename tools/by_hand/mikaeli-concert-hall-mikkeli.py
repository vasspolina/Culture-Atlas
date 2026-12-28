"""Mikaeli concert and congress hall, Mikkeli, by the Pankalampi pond (Arto Sipinen, opened 1988): white stepped blocks climbing to the big
hall, and on the pond side the glazed foyer, with two glass rooms standing in front of it on columns: the cafe with its wavy outline and the
square one with a covered terrace on top. (Architect and date: finnisharchitecture.fi.)

Measured: every roof height and edge, from the National Land Survey's open laser scan of 2023, above the paving at the pond front
(91.75 m above sea). Heights are to the top of the parapets: hall 20.0 m, block beside it 17.5, foyer 14.5, its front bay 12.7, east
annex 15.1, terrace roof 11.7, terrace 9.2, west wing and cafe 9.7, the saw-tooth skylights 11.6, link at the back 5.9, canopy 3.2. The
ground rises 1 to 2 m behind the building, so the walls there show that much less.
The west wing, foyer and glass rooms follow OpenStreetMap's outline, which agrees with the scan; the east annex is missing there.
Estimated from photographs: the undersides of the glass rooms (3.5 m) and of the west wing (3.1 m), the recessed ground floors, the number
and places of the columns. Left out: roof plant, flagpoles, railings, the outside stair behind the trees on the east side.

`along` runs east-south-east with the pond front (bearing 107), `out` south-south-west, towards the pond.
"""
B = 107


def draw(h):
    s = h.site(B, 61.69093, 27.25336)
    p = []

    def flat(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def poly(r, base, top):
        p.append(h.part(s.ring(r), base, top))

    # the big hall with its stepped front, the block beside it, the east annex
    poly([(3.4, -29.5), (25.3, -29.5), (25.5, 11), (23, 12.6), (22, 14.5), (13, 14.5), (8.2, 12.9), (7.8, 9.6), (.5, 8.3), (.5, -23.6),
          (3.4, -23.6)], 0, 20)
    poly([(-13.8, -12.7), (.5, -12.7), (.5, 4.5), (-1.9, 4.5), (-1.9, 7.3), (-13.8, 7.3)], 0, 17.5)
    flat(25.5, 33.6, 4.4, 9.1, 0, 15.1)
    # the link at the back
    flat(-6.5, 3.4, -25.6, -16.5, 0, 5.9)
    flat(-6.5, .5, -16.5, -12.7, 0, 9.7)
    # the foyer and its front bay, which turns off at a slant behind the terrace
    flat(-13.4, 25.6, 4.5, 17.9, 0, 14.5)
    poly([(-.3, 17.9), (17.6, 17.9), (17.6, 19.1), (12, 22.6), (-.3, 22.4)], 0, 12.7)
    # the west wing, its front part standing out over the ground floor, and the skylights
    flat(-23, -6.5, -33.5, -14, 0, 9.7)
    flat(-23, -13.4, -14, 18.7, 3.1, 9.7)
    flat(-20, -13.4, -14, 16, 0, 3.1)
    for o in (-29, -25.5, -21.9, -18.3, 3.9, 7.4, 11):
        q = h.part(s.box(-21.8, -15.6, o - 2.4, o), 9.6, 11.6, 1.9, 'skillion')
        q[5] = (B + 270) % 360
        p.append(q)
    # the canopy along the west side
    flat(-27.8, -23, -14, 19.6, 2.8, 3.2)
    flat(-23, -20.3, 18.7, 19.6, 2.8, 3.2)
    for i in range(6):
        o = -13.5 + 6.5 * i
        flat(-27.7, -27.4, o, o + .3, 0, 2.8)
    # the cafe on its columns
    c = [(-15.1, 17.9), (-15.2, 20.6), (-16.3, 20.8), (-16.7, 21.3), (-16.9, 22.5), (-17.5, 23.5), (-19.2, 23.9), (-19.9, 25), (-20, 26.2),
         (-18.6, 28.4), (-18.3, 29.4), (-18.4, 30.7), (-17.9, 31.9), (-16.9, 32.2), (-15.6, 32.3), (-13.6, 31.5), (-11.3, 30.6), (-9.6, 30.3),
         (-6.7, 30.2), (-5.1, 29.8), (-4.1, 29.1), (-3.8, 27.9), (-3.9, 26.5), (-4.9, 24.5), (-6.9, 23.4), (-6.9, 17.9)]
    poly(c, 3.5, 9.7)
    for a, o in ((-18.8, 25), (-17.3, 31), (-11.3, 29.9), (-5, 28.6), (-7.5, 22.8), (-15.8, 22)):
        p.append(h.part(s.circle(a, o, .3, 10), 0, 3.5))
    # the square glass room, its terrace and the terrace roof
    poly([(8.3, 22.5), (12, 22.6), (17.6, 19.1), (17.6, 17.9), (21.6, 17.9), (21.6, 25.6), (8.3, 25.6)], 3.5, 9.2)
    poly([(8.3, 22.5), (12, 22.6), (17.6, 19.1), (17.6, 17.9), (21.6, 17.9), (21.6, 25.6), (8.3, 25.6)], 11.5, 11.7)
    for a, o in ((8.7, 25.2), (14.9, 25.2), (21.2, 25.2), (21.2, 18.3)):
        for lo, hi in ((0, 3.5), (9.2, 11.5)):
            p.append(h.part(s.circle(a, o, .25, 10), lo, hi))
    o = [(-23, -33.5), (-6.5, -33.5), (-6.5, -25.6), (3.4, -25.6), (3.4, -29.5), (25.3, -29.5), (25.4, 4.4), (33.6, 4.4), (33.6, 9.1), (25.5, 9.1),
         (25.6, 17.9), (21.6, 17.9), (21.6, 25.6), (8.3, 25.6), (8.3, 22.4), (-.3, 22.4), (-.3, 17.9)] + c[::-1][:-1] + [(-15.1, 18.7), (-23, 18.7)]
    return {'o': [s.ring(o)], 'p': p, 'v': 35,
            'g': ['.....#####.',
                  '..########.',
                  '..########.',
                  '.##########',
                  '###########',
                  '#.#.###.#.#',
                  '#.#.###.#.#',
                  '#######.#.#',
                  '.#..#######',
                  '.#..##.#..#']}
