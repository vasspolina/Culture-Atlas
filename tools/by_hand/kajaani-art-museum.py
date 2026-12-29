"""Kajaani Art Museum, Linnankatu 14: the former police station by Eino Pitkanen (1935), white functionalist blocks of three heights: the tall
block on the corner with a cross arm behind, lower rooms beside the framed door and in the rear corner, and a one-storey annex to the east.

Measured: roof heights, from the National Land Survey of Finland's open laser scan (2020), above the pavement at the door (142.5 m above sea):
tall block 10.0 m, lower rooms 7.9 falling to 7.4, their front parapet 8.3, door frame 6.6, annex 3.5 rising to 4.1. The scan is thin here (one
point every 1.5 to 2 m), so wall lines are good to about half a metre. OpenStreetMap's outline slants the west wall, which the aerial shows
straight, and puts the front 0.6 m too far out; the plan is the scan's and the aerial's.
Estimated: how far the door frame stands out (0.6 m). Left out: the lattice sign and aerials on the roof, chimney, the garden wall.
Architect and year from finnisharchitecture.fi.

`along` runs north-east with the front on Linnankatu (bearing 47), `out` south-east, to the street.
"""
B = 47


def draw(h):
    s = h.site(B, 64.22680556, 27.7275)
    p = []

    def flat(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def lean(a0, a1, o0, o1, low, high, turn):
        q = h.part(s.box(a0, a1, o0, o1), 0, high, round(high - low, 2), 'skillion')
        q[5] = (B + turn) % 360
        p.append(q)

    # the tall block: the length of the west side, wider at the front, and the arm across
    flat(-9.8, -3.4, -11.6, -4.7, 0, 10)
    flat(-9.8, -.6, -4.7, 7.5, 0, 10)
    flat(-.6, 7.4, -4.7, 0, 0, 9.9)
    # the lower rooms, behind and at the front, and the front parapet
    lean(-3.4, 5, -11.6, -4.7, 7.4, 8.1, 0)
    lean(-.6, 5, 0, 7, 7.4, 7.9, 0)
    flat(-.6, 5, 7, 7.5, 0, 8.3)
    # the door frame
    flat(-3.6, -2.9, 7.5, 8.1, 0, 6)
    flat(-.8, -.1, 7.5, 8.1, 0, 6)
    flat(-3.6, -.1, 7.5, 8.1, 6, 6.6)
    # the annex
    lean(5, 13.2, -.9, 8, 3.5, 4.1, 270)
    o = [(-9.8, -11.6), (5, -11.6), (5, -4.7), (7.4, -4.7), (7.4, -.9), (13.2, -.9), (13.2, 8), (5, 8), (5, 7.5), (-.1, 7.5), (-.1, 8.1),
         (-3.6, 8.1), (-3.6, 7.5), (-9.8, 7.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 298,
            'g': ['######.....',
                  '######.....',
                  '#########..',
                  '####...##..',
                  '####.#.####',
                  '#..#.#.####',
                  '####.#.####',
                  '####.#.####']}
