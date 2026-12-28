"""National Roman Legion Museum, High Street, Caerleon.

A Greek Doric portico of 1850 (H. F. Lockwood, by the listing notes and Wikipedia) kept in front of a museum building of 1987: a flat-roofed
stone-faced block, blank to the street, with one higher square part behind the portico. The white house next door and the low
curved wing behind it are left out: OpenStreetMap gives them the museum's postcode, but nothing else says they are the museum's.

Seen: two photographs of July 2021 from High Street (British Listed Buildings: the portico; the long wall), dated satellite pictures.
Measured in the Welsh Government's 1 m lidar, above the pavement: main block 5.7 m, higher part 7.8, portico ridge 6.8. The plan is OpenStreetMap's, checked on the aerial. Estimated: the eaves of the portico, the depth of the
columns, the glazed link between portico and wall. Left out: the rebuilt barrack room and garden at the back, which stand apart.

Frame: h.site(147) at 51.610248, -2.955117: `along` runs south-south-east down High Street, `out` west-south-west to the street, in metres.
"""


def draw(h):
    s = h.site(147, 51.610248, -2.955117)
    P, b, r = h.part, s.box, s.ring

    def roof(ring, base, eaves, ridge, down, shape='gabled'):
        q = P(ring, base, ridge, round(ridge - eaves, 2), shape)
        q[5] = down
        return q

    main = [(-11.5, 15), (10.6, 15), (15.1, 23.8), (2.6, 28.3), (0.4, 26.2), (-12, 26.2)]
    p = [P(r(main), 0, 5.7), P(b(-11.3, -2.9, 15.2, 26), 5.7, 7.8),
         P(r([(-2.7, 26.2), (0.4, 26.2), (1.6, 27.4), (0.6, 29.2), (-2.7, 29.2)]), 0, 5),       # glazed link
         P(b(-10.2, -2.7, 26.2, 33), 0, .6), P(b(-9.9, -3, 26.2, 30.4), .6, 5.2),
         roof(b(-10.3, -2.6, 26.2, 32.7), 4.5, 5.3, 6.8, 147)]
    for i in range(4):
        p.append(P(s.circle(-9.6 + 2.1 * i, 32.1, .45, 10), .6, 4.5))
    o = [(-11.5, 15), (10.6, 15), (15.1, 23.8), (2.6, 28.3), (0.6, 29.2), (-2.7, 29.2), (-2.7, 33), (-10.2, 33), (-10.2, 26.2), (-12, 26.2)]
    return {'o': [r(o)], 'p': p, 'v': 35, 'g': [
        '......####.',
        '...#..####.',
        '..###.####.',
        '.#########.',
        '###########',
        '#.#.#.#####',
        '#.#.#.#####',
        '#.#.#.#####',
        '###########']}
