"""South Street Arts Centre, 21 South Street, Reading: brick street block, two halls behind it and the new white foyer.

OpenStreetMap way 61283804 gives the plan but lies 1 to 3 m off in places, so the walls are taken from the Environment
Agency 1 m lidar, laid on the surrounding map with a shift of 2.8 m. All heights are measured from the pavement of South
Street: street block 6.9 m to the eaves and 11.1 m to the ridge, west hall 6.7 m, east hall 6.5 m, point of the white
foyer about 6 m, its low eaves 3.1 m. The yard and the ground behind the halls lie about 2.5 to 3 m lower than the
street; the drawing has level ground. The foyer's folded roof is read from the lidar and two photographs of its front.
Solar panels, the foyer's canopy, chimneys and railings are left out.
`along` runs east-north-east along the street, `out` runs south-south-east, towards it.
"""


def draw(h):
    s, p = h.site(75, 51.452377, -0.966354), h.part

    def hall(a0, a1, o0, o1, eaves, top, side, back, front):        # low walls, sloping roof cut off flat at the top
        b0, b1, q0, q1 = a0 + side, a1 - side, o0 + back, o1 - front
        r = [p(s.box(a0, a1, o0, o1), 0, eaves), p(s.box(b0, b1, q0, q1), eaves, top),
             s.slope([(a0, o0), (a0, o1)], [(b0, q0), (b0, q1)], eaves, top),
             s.slope([(a1, o0), (a1, o1)], [(b1, q0), (b1, q1)], eaves, top),
             s.slope([(a0, o1), (a1, o1)], [(b0, q1), (b1, q1)], eaves, top)]
        if back:
            r.append(s.slope([(a0, o0), (a1, o0)], [(b0, q0), (b1, q0)], eaves, top))
        return r

    parts = hall(-6.9, 4.8, -17.7, 4.2, 3.8, 6.7, 3.4, 3.4, 3.4) + hall(18.6, 29.2, -7.7, 4.3, 3.8, 6.5, 2.6, 0, 3.4) + [
        p(s.box(1.2, 21.6, 3.2, 10.7), 0, 11.1, 4.2, 'hipped'),                     # street block
        p(s.box(2.6, 10, 0.1, 7), 0, 10.6, 3.7, 'hipped'),                          # its wing to the back
        p(s.box(10, 19.6, 0.1, 3.4), 0, 7.1),
        p(s.ring([(21.6, 4.3), (30.2, 4.3), (28.6, 10.4), (21.6, 10.4)]), 0, 3.1),   # white foyer, its roof folded up to one corner
        s.slope([(21.6, 10.4), (30.2, 4.3)], [(28.4, 10.4), (28.65, 10.22)], 3.1, 6),
    ]
    return {'o': [s.ring([(-6.9, -17.7), (4.8, -17.7), (4.8, 0.1), (18.6, 0.1), (18.6, -7.7), (29.2, -7.7), (29.2, 4.3), (30.2, 4.3), (28.6, 10.4), (21.6, 10.4), (21.6, 10.7), (1.2, 10.7), (1.2, 4.2), (-6.9, 4.2)])],
            'p': parts, 'v': 318,
            'g': ['..#####....',
                  '.#######...',
                  '#########..',
                  '#.#.#.#.#..',
                  '#########.#',
                  '#.#.#.#.###',
                  '#.#.#.#.###',
                  '#########.#',
                  '#########.#']}
