"""Keswick Museum, Station Road, Keswick: a slate house of gables in Fitz Park, opened in 1898 (the museum's own date), with a
glazed entrance and a rear cafe room added in the works finished in 2014.

Measured: the ridges, eaves and flat roofs and their places, from the Environment Agency's open 1 m lidar (first return). Heights
are counted from the pavement in Station Road (85.1 m above sea). The park behind lies about 2.6 m lower, so the lowest storey
of the back is not seen in the drawing.
The OpenStreetMap outline (way 141635180) sits about 3 m too far north-west: lidar and aerial agree with each other, not with
it, so the plan here follows them. It may still be off by about 1 m.
Seen in photographs: the three street gables, the two timber porches and the corner porch, the stone bay, the glazed entrance,
and the two gables towards the park.
Estimated: porch floors and posts, the depth of the porches and of the bay (each within about 0.5 m).
Left out: chimneys, the metal roof vents, dormers, and the bay windows that hang from the walls.
`along` runs at 28.9 degrees (north-east, up Station Road), `out` at 118.9 degrees (towards the road).
"""


def draw(h):
    s = h.site(28.9, 54.6031, -3.1329)
    P = h.part
    B = lambda a0, a1, o0, o1, b, t, r=0, k='': P(s.box(a0, a1, o0, o1), b, t, r, k)

    def roofed(fall, *a):
        q = B(*a)
        q[5] = fall
        return q
    across, down = 28.9, 118.9      # ridge square to the road; ridge along the road
    p = [
        # south-west block, ridge along the road, and its small street gable
        roofed(down, -17.8, -7, -3, 5.6, 0, 8.6, 4.1, 'gabled'),
        roofed(across, -15.2, -10.2, 1.3, 6.7, 0, 7.6, 2.8, 'gabled'),
        # middle wing, from the street gable to the park gable
        roofed(across, -10.8, -3.2, -9.4, 5.6, 0, 8.8, 4.2, 'gabled'),
        # link between the wings
        roofed(down, -7, 7, -4.1, 2.7, 0, 7.9, 3, 'gabled'),
        # north-east wing, from street to park, and the short roof on its far side
        roofed(across, 2.2, 11.8, -10.3, 7.3, 0, 9.3, 4.7, 'gabled'),
        roofed(down, 7, 13.6, -2.4, 1.6, 0, 6.5, 1.9, 'gabled'),
        # additions of 2014: glazed entrance, strip behind the link, low room towards the park
        B(-3.4, 2.4, 2.7, 6.2, 0, 3.6),
        B(-2, 0.9, 6.2, 7.5, 0, 3.6),
        B(-3.4, 2.4, -5.5, -4.1, 0, 3.9),
        B(-16.6, -10.8, -7.6, -3, 0, 0.8),
        # stone bay under the small gable
        roofed(down, -14.1, -10.5, 6.7, 7.6, 0, 4.4, 0.7, 'skillion'),
    ]
    # timber porches: floor, posts, lean-to roof
    for a0, a1, o0, o1, n in ((-10.3, -3.3, 5.6, 7.2, 4), (3.3, 10.8, 7.3, 8.9, 5), (-17.8, -15.2, 5.6, 7, 2)):
        p.append(B(a0, a1, o0, o1, 0, 0.9))
        p.append(roofed(down, a0, a1, o0, o1, 3.3, 4.5, 0.9, 'skillion'))
        for i in range(n):
            a = a0 + 0.15 + (a1 - a0 - 0.3) * i / (n - 1)
            p.append(B(a - 0.13, a + 0.13, o1 - 0.3, o1 - 0.04, 0.9, 3.3))
    outer = [(-17.8, -3), (-16.6, -3), (-16.6, -7.6), (-10.8, -7.6), (-10.8, -9.4), (-3.2, -9.4), (-3.2, -5.5), (2.2, -5.5),
             (2.2, -10.3), (11.8, -10.3), (11.8, -2.4), (13.6, -2.4), (13.6, 1.6), (11.8, 1.6), (11.8, 7.3), (10.8, 7.3),
             (10.8, 8.9), (3.3, 8.9), (3.3, 7.3), (2.2, 7.3), (2.2, 6.2), (0.9, 6.2), (0.9, 7.5), (-2, 7.5), (-2, 6.2),
             (-3.3, 6.2), (-3.3, 7.2), (-10.5, 7.2), (-10.5, 7.6), (-14.1, 7.6), (-14.1, 6.7), (-15.2, 6.7), (-15.2, 7),
             (-17.8, 7)]
    return {'o': [s.ring(outer)], 'p': p, 'v': 318,
            'g': ['...........',
                  '........#..',
                  '..#....###.',
                  '.###..#####',
                  '###########',
                  '#.#.###.#.#',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#']}
