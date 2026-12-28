"""Fondazione Magnani-Rocca, Mamiano di Traversetolo, near Parma: the villa where Luigi Magnani kept his pictures, a square block of four storeys under a
wide hipped roof whose middle is raised, with a low wing of orangery and galleries round a court to the east and a glass-roofed hall between the two.

Measured: the outlines, from Emilia-Romagna's building survey (as EUBUCCO publishes it; the 2021 and 2025 aerials agree, while OpenStreetMap's copy
lies about 3 m to the north-west).
The survey gives one height, 10 m, for the whole group, so the heights are read from photographs: the villa's front, 28 m long in the survey, sets the scale of
a square-on view (eaves 16.3 m, raised middle 17.8, arcade at its left 7.6, hall at least 8.5), and a camera fitted to a second view gives the
same villa eaves within 0.5 m, 6.9 for the low wing and about 21 for the ridge.
Estimated: the roofs of the low wing beyond its front, the raised roof near its far corner, the small house in its court (6 m in the survey).
Left out: the old barn to the north, joined by a passage, which the map does not count as the museum and whose roof is half stripped in the latest aerials;
the houses at the gate; chimneys, balcony, garden.

`along` runs east-south-east with the villa's front (bearing 116.7), `out` south-south-west to the lawn.
"""


def draw(h):
    s = h.site(116.7, 44.667245, 10.349581)
    r, b, part = s.ring, s.box, h.part
    E, W, S, N = 116.7, 296.7, 206.7, 26.7

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    # villa, its raised middle, the arcade at its left, the steps
    e, z, C, D = 16.2, 20.6, (-27, 3.5), (-17.6, 3.5)
    p = [part(b(-36.3, -8.3, -5.7, 12.8), 0, e),
         lean([(-37.7, 14.2), (-26.2, 14.2), (-26.2, 3.5), C], e, z, S), lean([(-6.9, 14.2), (-18.4, 14.2), (-18.4, 3.5), D], e, z, S),
         lean([(-37.7, 14.2), C, (-37.7, -7.1)], e, z, W), lean([(-6.9, 14.2), D, (-6.9, -7.1)], e, z, E), lean([(-37.7, -7.1), C, D, (-6.9, -7.1)], e, z, N),
         part(b(-26.2, -18.4, 3, 12.8), e, 17.8), part(b(-28.1, -16.5, 1, 14.4), 17.8, 21, 3.2, 'hipped'),
         part(b(-45.5, -36.3, -5.7, 7.6), 0, 7.6),
         part(b(-27.1, -17.5, 12.8, 14.3), 0, 2.9)]
    p += [part(b(-24.7, -19.9, 14.3 + i * .9, 15.2 + i * .9), 0, round(2.4 - i * .5, 2)) for i in range(5)]
    # hall between villa and wing
    p += [part(r([(-8.3, -.6), (8.1, -1.2), (8.5, 7.1), (-8.3, 7.4)]), 0, 8.6), part(b(-7, 6.3, .8, 5.2), 8.6, 9.3, .7, 'gabled')]
    # low wing: walls
    H, R = 6.9, 8.9
    p += [part(r([(-1.8, 7.4), (3.2, 7.1), (3.4, 15.9), (24.8, 16), (24.8, 25.3), (-1.9, 25.2)]), 0, H),
          part(b(24.8, 49, 16, 25.3), 0, H), part(r([(49, 5), (58.6, 4.7), (58.5, 25.3), (49, 25.3)]), 0, H),
          part(b(25, 49, 10.7, 16), 0, 5.2), part(r([(42.8, -2.1), (49.1, -1.9), (49.1, 10.7), (43, 10.7)]), 0, 5.2)]
    # its roofs: end wing, long front, far wing
    A, B = (1.4, 20.6), (53.8, 20.6)
    p += [lean([(-2.3, 25.7), (59, 25.7), B, A], H, R, S), lean([(-2.3, 25.7), A, (1.4, 7.3), (-2.3, 7.4)], H, R, W),
          lean([A, (1.4, 7.3), (3.7, 7.1), (3.8, 15.6)], 7.5, R, E), lean([A, (24.8, 20.6), (24.8, 15.6), (3.8, 15.6)], H, R, N),
          lean([(24.8, 20.6), (49, 20.6), (49, 10.3), (24.8, 10.3)], 5.2, R, N),
          lean([(59, 25.7), B, (53.8, 4.7), (59, 4.4)], H, R, E), lean([B, (53.8, 4.7), (48.6, 4.8), (48.6, 20.6)], H, R, W),
          lean([(49.1, -2.3), (49.1, 10.7), (42.5, 10.7), (42.4, -2.4)], 5.2, 6.8, W),
          part(b(43, 50.6, 16.6, 22), H, 9.2), part(b(42.6, 51, 16.2, 22.4), 9.2, 10.2, 1, 'hipped')]
    # small house in the court
    p += [part(r([(21.4, -4.1), (30.9, -4.1), (31.3, 3.3), (14.9, 3.9), (14.9, -.9), (21, -1.1)]), 0, 5), part(r([(14.6, -1.2), (31.2, -1.4), (31.6, 3.6), (14.6, 4.2)]), 5, 6, 1, 'gabled')]
    o = [(-45.5, -5.7), (-8.3, -5.7), (-8.3, -.6), (8.1, -1.2), (8.5, 7.1), (3.2, 7.1), (3.4, 15.9), (24.8, 16), (25, 10.7), (43, 10.7), (42.8, -2.1), (49.1, -1.9), (49, 5), (58.6, 4.7), (58.5, 25.3),
         (-1.9, 25.2), (-1.8, 7.4), (-8.3, 7.4), (-8.3, 12.8), (-36.3, 12.8), (-36.3, 7.6), (-45.5, 7.6)]
    return {'o': [r(o), r([(21.4, -4.1), (30.9, -4.1), (31.3, 3.3), (14.9, 3.9), (14.9, -.9), (21, -1.1)])], 'p': p, 'v': 12,
            'g': ['...#####...',
                  '###########',
                  '.#########.',
                  '.#.#.#.#.#.',
                  '.#########.',
                  '.#.#.#.#.#.',
                  '.#########.',
                  '.#.#####.#.',
                  '.#.##.##.#.',
                  '.####.####.',
                  '....###....']}
