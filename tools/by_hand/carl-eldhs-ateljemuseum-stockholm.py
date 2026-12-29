"""Carl Eldh Studio Museum, Logebodavagen 10, Bellevue park, Stockholm: a sculptor's tarred timber studio by Ragnar Ostberg, finished in 1919.

Four parts on one floor: the large studio under a steep broken roof, hipped to the north-west and gabled to the south-east; the lower
workshop in front of it, whose gable runs out over an open portico; a round room under a copper dome; a small dwelling at the back.

Plan and heights: measured on the architect's own drawings with their scale bar (Arkitektur, 1919, on eldhsatelje.se), about 0.2 m:
above the floor, eaves 3.75, workshop ridge 5.75, break of the studio roof 7.15, its ridge 9.0, dome 5.7. The floor is set 0.6 m above
the path at the entrance, read from a photograph of 2020. All heights here are from that path.
Position: OpenStreetMap's outline (way 33265319), whose length and wing agree with the drawings; six dated aerials lean by several metres
either way round it. The outline has no rotunda; that is from the drawing.
Estimated: the dwelling's present roof (eaves 2.9, ridge 4.5) after its extension in the 1960s; its plan is OpenStreetMap's.
Left out: the fall of the rock to the north-west, where the studio stands on posts; chimneys, statues, finial, back stair, fences.

`along` runs south-east, towards the entrance, `out` runs south-west, towards the road; 0, 0 is 59.352918, 18.051571.
"""


def draw(h):
    s = h.site(150, 59.352918, 18.051571)
    P = h.part
    A, J, B, L, R = -4.7, 6.35, 18.9, -3.7, 4.5      # north-west wall, joint of studio and workshop, south-east end, two long sides
    F, W, M = 0.6, 4.35, 0.4                          # floor, eaves, middle line
    e = 0.3

    def slope(pts, low, high, facing):
        q = P(s.ring(pts), low, high, round(high - low, 2), 'skillion')
        q[5] = facing
        return q
    K, T = 7.75, 9.6                                  # break and ridge of the studio roof
    a, b, l, r = A - e, A - e + 2.6, L - e, R + e
    m, n, c = M - 2.2, M + 2.2, A - e + 6.0
    p = [
        # The studio: walls, steep lower slopes round a core, flatter upper slopes.
        P(s.box(A, J, L, R), 0, W), P(s.box(b, J, m, n), W, K),
        slope([(a, r), (J, r), (J, n), (b, n)], W, K, 240), slope([(a, l), (J, l), (J, m), (b, m)], W, K, 60),
        slope([(a, l), (a, r), (b, n), (b, m)], W, K, 330),
        slope([(b, n), (J, n), (J, M), (c, M)], K, T, 240), slope([(b, m), (J, m), (J, M), (c, M)], K, T, 60),
        slope([(b, m), (b, n), (c, M)], K, T, 330),
        # The workshop with its vestibule, and the gabled roof over both and over the portico.
        P(s.box(J, B, L, 1.9), 0, W), P(s.box(J, J + 4.0, 1.9, R), 0, W),
        P(s.ring([(J, l), (B + e, l), (B + e, r), (J, r)]), W - 0.45, 6.35, 2.0, 'gabled'),
        # The portico: floor, step and four posts.
        P(s.box(J + 4.0, B + 1.0, 1.9, R + 0.3), 0, F), P(s.box(J + 4.0, B + 1.4, 1.6, R + 0.7), 0, F / 2)]
    p += [P(s.circle(x, R - 0.2, 0.17, 12), F, W - 0.45) for x in (J + 4.4, J + 7.15, J + 9.9, B - 0.2)]
    # The round room and its dome.
    q = (J - 0.93, R + 1.85)
    p += [P(s.circle(*q, 2.1), 0, W - 0.05), P(s.circle(*q, 2.35), W - 0.05, 6.3, 1.85, 'dome')]
    # The dwelling, its ridge running away from the studio.
    p += [P(s.box(-0.3, 7.0, -11.3, L), 0, 2.9),
          slope([(-0.6, L), (3.35, L), (3.35, -11.6), (-0.6, -11.6)], 2.9, 4.5, 330),
          slope([(7.3, L), (3.35, L), (3.35, -11.6), (7.3, -11.6)], 2.9, 4.5, 150)]
    o = s.ring([(A, L), (-0.3, L), (-0.3, -11.3), (7.0, -11.3), (7.0, L), (B, L), (B, 1.9), (B + 1.0, 1.9), (B + 1.0, R + 0.3),
                (7.4, R + 0.3), (7.5, 6.6), (6.9, 7.8), (5.4, 8.45), (3.9, 7.8), (3.3, 6.35), (3.7, R), (A, R)])
    return {'o': [o], 'p': p, 'v': 350,
            'g': ['......#....',
                  '.....###...',
                  '....#####..',
                  '.#....#....',
                  '###..###...',
                  '###.#####..',
                  '...#######.',
                  '###.#.####.',
                  '###.#.####.',
                  '###.#.####.']}
