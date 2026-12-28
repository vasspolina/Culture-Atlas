"""Farnham Maltings, Bridge Square, Farnham: a brick brewery and maltings on the River Wey, on the site of an 18th-century tannery beside
Red Lion Lane (the Farnham Trust and Wikipedia's account; bought by residents in the late 1960s and run as an arts centre since).

A crowd of two-storey brick ranges round a yard open to the south-east. On the car park side: a long gabled malthouse with two kiln cowls
behind it, two hipped roofs with a tall narrow brick tower between them, a second tower beside the glazed entrance porch, a flint-fronted
range and the South West Kiln with its steep slate roof on the corner of the lane. Along the river two more gables and a long bent range
run to Bridge Square, where another kiln roof and a rounded corner end it.

Sources: photographs of the car park front, the lane corner, the yard and the river side (the arts centre, the Farnham Society, stock,
Geograph thumbnails), Esri aerials of six dates, Environment Agency 1 m lidar, OpenStreetMap's outline. Measured in the lidar, above the
car park and yard: ranges 5 to 7 m at the eaves and 8 to 10 at the ridge, tower between the hipped roofs 12.9, cowls 12.9, kiln in the
yard corner 12, kiln by the bridge 11, South West Kiln about 9.9, porch 6.4. The second tower (11.3) is measured on a photograph, as the
lidar only grazes it. Estimated: eaves of the kilns, the inner valleys, the roof slopes at the rounded corner. Left out: the white hoist
bay, dormers, stairs, the separate houses in the yard (12 Bridge Square and its neighbours).

Frame: h.site(62) at 51.2119, -0.7978: `along` runs east-north-east from the car park to Bridge Square, `out` south-south-east from the
river to Red Lion Lane, in metres.
"""


def draw(h):
    s = h.site(62, 51.2119, -0.7978)
    P, b, r = h.part, s.box, s.ring
    G = 2.8                                               # ground in the lidar's own scale, which the figures below use

    def roof(ring, eaves, ridge, down, shape='gabled', base=G):
        q = P(ring, round(base - G, 2), round(ridge - G, 2), round(ridge - eaves, 2), shape)
        q[5] = down                                       # 62: ridge runs with `out`; 152: with `along`
        return q

    p = [roof(b(-25.9, -18.3, -18.5, 6), 9.2, 11.5, 62), roof(b(-18.3, -12.4, -15, 6), 9, 11.4, 62),
         roof(r([(-12.4, -14), (-3.8, -7.5), (-3.8, -1), (-12.4, -1)]), 9, 11, 62), roof(r([(-3.8, -7.5), (3.6, -3.5), (3.6, 0), (-3.8, 0)]), 9, 11.6, 62),
         roof(r([(-12.6, 8.6), (-11.1, -4.1), (16.9, -.6), (15.4, 12.1)]), 9.2, 12.8, 159, 'hipped'),
         roof(r([(16.5, -.6), (45.5, 7.8), (42.6, 17.9), (13.6, 9.5)]), 7.7, 10.4, 168),
         roof(r([(29.2, 11.5), (38.8, 14.3), (36.6, 21.8), (27, 19)]), 8.4, 13.8, 168, 'hipped'),
         roof(b(-26.3, -12.6, 6, 11.3), 9.7, 11.9, 152, 'hipped'), roof(b(-26.6, -12.8, 11.3, 19.7), 9.9, 11.9, 152, 'hipped'),
         roof(b(-23.4, -13, 19.7, 36.5), 8.3, 10.8, 62, 'hipped'), roof(b(-29.9, -23.4, 22.4, 41), 8.3, 10.8, 62),
         roof(b(-34.8, -26, 17.2, 22.4), 7.5, 9.2, 152),  # glazed porch
         P(b(-29.9, -6, 36.5, 43.6), 0, 5.9), roof(b(-6, 8.5, 36.8, 43.4), 8.4, 10.8, 152), P(b(3, 8.2, 34.4, 36.8), 0, 5.9)]
    for o in (-5, 1.5):                                   # cowls over the old kilns
        p += [roof(b(-18.2, -12.8, o - 2.9, o + 2.9), 9.6, 14.6, 62, 'pyramidal'), P(b(-16.6, -14.4, o - 1.1, o + 1.1), 9, 11.4), roof(b(-17.3, -13.7, o - 1.8, o + 1.8), 14.2, 15.7, None, 'pyramidal', 14.2)]
    p += [roof(b(-21.6, -18.4, 9.9, 11.9), 14.6, 15.7, 152), roof(b(-28.4, -25.9, 17.4, 19.9), 13.1, 14.1, 152),     # brick towers
          roof(b(-12.9, -8.2, 31.3, 36.9), 9.2, 14.8, 62, 'hipped')]
    # South West Kiln, its roof cut off short
    k = lambda i: b(-37.1 + i, -29.9 - i, 36.4 + i, 43.4 - i)
    p += [P(k(0), 0, 5.4)] + [P(k(.25 + .5 * i), round(5.4 + .9 * i, 2), round(5.4 + .9 * (i + 1), 2)) for i in range(5)]
    # rounded end at Bridge Square
    e = [(38.8, 14.3), (45.5, 7.8), (48, 8.6), (50.2, 13), (52, 20), (51.6, 26), (36.6, 21.8)]
    p.append(P(r(e), 0, 4.8))
    for i, z in ((.12, 5.6), (.26, 6.3), (.42, 6.9)):
        p.append(P(r([(a + (46.2 - a) * i, o + (17 - o) * i) for a, o in e]), p[-1][2], z))
    o = [(-25.9, -18.5), (-18.3, -18.5), (-18.3, -15), (-12.4, -14), (-3.8, -7.5), (3.6, -3.5), (3.6, -2.3), (16.9, -.6), (45.5, 7.8), (48, 8.6), (50.2, 13), (52, 20), (51.6, 26), (36.6, 21.8),
         (27, 19), (28.6, 13.8), (15.4, 9.9), (15.4, 12.1), (-12.6, 8.6), (-13, 31.3), (-8.2, 31.3), (-8.2, 36.5), (3, 36.8), (3, 34.4), (8.2, 34.4), (8.5, 43.4), (-37, 43.4), (-37, 36.6),
         (-29.9, 36.6), (-29.9, 22.4), (-34.8, 22.4), (-34.8, 17.2), (-26.6, 17.2)]
    return {'o': [r(o)], 'p': p, 'v': 38, 'g': [
        '..#........',
        '..#..#.....',
        '..#..#...#.',
        '.###.#..###',
        '#####.#.###',
        '####.######',
        '#.#.##.#.##',
        '####.###.##',
        '#.#.#.#.###']}
