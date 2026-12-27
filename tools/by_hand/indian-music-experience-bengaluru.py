"""Indian Music Experience, JP Nagar, Bengaluru (Architecture Paradigm, winners of a competition in 2010; open since 2019).

A tall round-nosed wing towards the street, standing on a red-framed glass shop, joined to a long wedge whose concrete
front winds round the trees like a ribbon and is raised on columns over an open garden.
The outline of the roofs is read from Esri World Imagery and moved 5 m east to where OpenStreetMap has the foot of the
walls (way 439843215), as the image leans; the ground-floor plan published by the architects on buildofy.com confirms the
arrangement. Position good to about 3 m. Heights are estimates, within 2 m or so, from a street photograph and the
architects' view (worldarchitecture.org), against people and the gatehouse: shop 9 m, round wing 17, ribbon from 13 to 15.5,
the plant rooms behind it 16.5. The long back wall and the west tip have been seen only from above and in the plan.

`along` runs south-east with the straight back wall (bearing 125), `out` runs south-west, away from the street.
"""


def draw(h):
    s = h.site(125, 12.8918, 77.58358)
    part, p = h.part, []

    def add(pts, z0, z1, roof=0, shape='', to=None):
        """Points as read off the roofs from above, moved to the foot of the walls."""
        q = part(s.ring([(a + 3.7, o - 3.5) for a, o in pts]), z0, z1, roof, shape)
        q[5] = to
        p.append(q)

    def box(a0, a1, o0, o1, z0, z1, *r):
        add([(a0, o0), (a1, o0), (a1, o1), (a0, o1)], z0, z1, *r)

    # The wedge: ground floor at the back and the west, garden left open under the front.
    front = [(-32, 3.4), (-14, -6.3), (-3, -12.4), (-1, -13), (1, -12.4), (5, -9.6), (9, -6.3), (13, -2.6), (15.5, -.2), (18, 1), (25.5, 1)]
    add([(-31, 4), (-12, -6), (-12, 10), (-20, 10), (-31, 8)], 0, 6)
    box(-12, 28, 1.5, 10, 0, 6)
    add([(-33, 4.5)] + front + [(28, 1), (28, 10), (-20, 10), (-32, 8)], 6, 12.6)
    # The ribbon's edge, rising over the bend and dipping either side.
    for i, z in enumerate((13.6, 14.4, 15.4, 15.6, 15.4, 14.8, 14.2, 13.6, 13.2, 13.2)):
        (a0, o0), (a1, o1) = front[i], front[i + 1]
        add([(a0, o0), (a1, o1), (a1, o1 + 1), (a0, o0 + 1)], 12.6, z)
    # The columns of the garden, the widest under the bend.
    for a, o, r in ((-1, -11, .9), (8, -5.6, .5), (14, -.6, .5), (-7, -8.5, .5), (3, -4, .4)):
        p.append(part(s.circle(a + 3.7, o - 3.5, r, 8), 0, 6))
    # On the roof: the raised strip of stairs and plant along the back, two skylights; the glass slope behind it.
    box(-3, 3, 3.8, 10, 12.6, 16.5)
    box(3, 18, 4.6, 9.6, 12.6, 15.2)
    box(18, 28.5, 3.8, 10, 12.6, 16.5)
    box(-20, -15.6, -2.2, 1, 12.6, 13.6)
    box(-20, -15.6, 1.6, 5.2, 12.6, 13.6)
    box(-19, 22, 10, 12.4, 0, 12, 4, 'skillion', 215)

    # The round-nosed wing: straight on its east side, bowed on the garden side.
    wing = [(43, 9.6), (28.6, -18.8), (27.6, -20), (26.2, -20.2), (24.8, -19.3), (23.6, -17), (23, -13.5), (23, -10), (23.8, -6.6),
            (25.4, -3.4), (26, -1), (26, 9.6)]
    add(wing, 8.9, 17)
    add([(42.6, 9.2), (31, -13.6), (24.6, -10), (25.8, 0), (27, 9.2)], 0, 8.9)
    # The shop under it: glass set back at the ground, a red-framed glass box above that reaches out to the street.
    def shop(e0, e1, n0, n1, z0, z1):
        add([(28.6 + .88 * e - .47 * n, -18.8 - .47 * e - .88 * n) for e, n in ((e0, n0), (e1, n0), (e1, n1), (e0, n1))], z0, z1)

    shop(-10, .6, -7, .4, 0, 4)
    shop(-11, 1.4, -8, 2, 4, 4.5)
    shop(-10.6, 1, -8, 1.4, 4.5, 8.3)
    shop(-11, 1.4, -8, 2, 8.3, 8.9)
    shop(-11, -10.5, -8, 2, 4.5, 8.3)
    shop(.9, 1.4, -8, 2, 4.5, 8.3)

    o = s.ring([(a + 3.7, b - 3.5) for a, b in [(-33, 4.5)] + front[:-1] + wing[::-1][2:] + [(43, 9.6), (22, 12.4), (-19, 12.4), (-32, 8)]])
    # From the street: the tall round nose over the shop's glass box, the ribbon running off to the right on its columns.
    mark = ['.###.......',
            '#####......',
            '#####..##..',
            '#####.#####',
            '###########',
            '#######.###',
            '......#..##',
            '#####.#..##',
            '#...#.#..##',
            '#####.#..##']
    return {'o': [o], 'p': p, 'v': 200, 'g': mark}
