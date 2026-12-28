"""Labirinto della Masone, Strada Masone 121, Fontanellato (Pier Carlo Bontempi for Franco Maria Ricci, opened 2015).

Two brick buildings on one axis: the entrance block round a court, with its belvedere and stair drum, between two low
service wings; and, in the middle of the bamboo maze (not drawn), the porticoed court with its gate and the pyramid
chapel on a terrace between two pavilions. Sources: the project's photographs in the brick review CIL (laterizio.it),
an air view from the west (finestresullarte.info) and one from the south (ad-italia.it), the Esri aerial of 11 Apr 2025.

Plan: OpenStreetMap's outlines corrected on the aerial (the north-east pavilion is missing on the map; the east wing of
the entrance block is about 2 m deeper than mapped). Heights: no survey is open for this place, so they are measured by
fitting the camera of the western air view to 28 points of the plan (errors within 3 pixels): entrance block 9 m
outside and 9.8 m at its court, belvedere eaves 11.9 and top 14.7, front range of the inner court 6.1, gate 7.8,
pavilion eaves 7, pyramid 13.2, terrace wall 5, first wall 2.4, service wings 3.6, stair drum about 9.3. Head-on
photographs scaled by the plan give 9.6 for the court wall and 7.5 for the gate. Estimated: roof slopes, terrace floor
(4 m), pillar sizes, the pavilions' ridges, the low rooms at the corners and the round stair behind the pyramid.
Left out: the arcades inside the first court (their number is not clear), garden sheds, balls on the gate, planting.
`along` runs east-south-east down the axis from the entrance, `out` to the south-south-west.
"""


def draw(h):
    s = h.site(96.8, 44.854030, 10.144950)
    b, P = s.box, h.part
    p = []

    def lean(box, low, high, falls, base=0):
        q = P(b(*box), base, high, high - low, 'skillion')
        q[5] = falls
        p.append(q)
    N, S = 6.8, 186.8
    # The entrance block: side wings whose roofs fall outwards, front and back ranges between them.
    lean((-14.6, 26, -31.5, -17.7), 9, 9.8, N)
    lean((-14.6, 26, 6.7, 20.1), 9, 9.8, S)
    p += [P(b(-14.6, -5.9, -17.7, 6.7), 0, 9.6), P(b(17.7, 26, -17.7, -10.3), 0, 9.6), P(b(17.7, 26, -.8, 6.7), 0, 9.6)]
    # The belvedere over the passage to the maze: open loggia on brick piers, tiled roof.
    p += [P(b(17.4, 26.6, -10.3, -7.1), 0, 9.9), P(b(17.4, 26.6, -4, -.8), 0, 9.9), P(b(17.4, 26.6, -7.1, -4), 3.4, 9.9)]
    for a in (17.4, 25.6):
        for o in (-10.3, -6.05, -1.8):
            p.append(P(b(a, a + 1, o, o + 1), 9.9, 11.9))
    p += [P(b(16.8, 27.2, -10.9, -.2), 11.9, 14.7, 2.7, 'pyramidal'), P(s.circle(30.3, -.5, 2.7, 24), 0, 9.3)]
    # The two low service wings.
    p += [P(b(-14.3, 21.9, -47, -39.6), 0, 3.6), P(b(-14.3, 21.9, 28.9, 36.3), 0, 3.6)]
    # The inner court. X, Y: from its own centre to the frame.
    X, Y = 122.2, -8.1

    def box(a0, a1, o0, o1): return (X + a0, X + a1, Y + o0, Y + o1)
    def c(a0, a1, o0, o1): return b(*box(a0, a1, o0, o1))
    p += [P(c(-36.7, -29.2, -23.7, -2.9), 0, 6.1), P(c(-36.7, -29.2, 7.3, 28), 0, 6.1)]                 # front range
    p += [P(c(-29.2, -21.5, -23.7, -19), 0, 3.6), P(c(-29.2, -21.5, 23.1, 28), 0, 3.6),                   # low corner rooms
          P(c(-42.3, -36.7, -23.7, -17.9), 0, 3.3), P(c(-42.3, -36.7, 22.2, 28), 0, 3.3)]
    p += [P(c(-29.2, -25.3, -19, -2.9), 0, 3.7), P(c(-29.2, -25.3, 7.3, 23.1), 0, 3.7)]                   # rooms behind the portico
    lean(box(-29.2, -21.5, -11.2, -2.9), 6, 6.5, 276.8, 3.7)
    lean(box(-29.2, -21.5, 7.3, 15.5), 6, 6.5, 276.8, 3.7)
    lean(box(-29.2, 15.2, -19, -11.2), 5.8, 6.5, N, 3.7)
    lean(box(-29.2, 15.2, 15.5, 23.1), 5.8, 6.5, S, 3.7)
    for k in range(8):                                                                                    # portico pillars
        a = -21.5 + 4.55 * k
        for o in (-19, -12.2, 15.5, 22.1):
            p.append(P(c(a - .5, a + .5, o, o + 1), 0, 3.7))
    for o in (-7.6, 10.9):
        p.append(P(c(-22.5, -21.5, o, o + 1), 0, 3.7))
    p += [P(c(10.8, 15.2, -19, -11.2), 0, 3.7), P(c(10.8, 15.2, 15.5, 23.1), 0, 3.7)]
    # The gate: two tall fronts and a vaulted passage 3 m wide between them.
    p += [P(c(-36.9, -21, -2.9, .7), 0, 5.2), P(c(-36.9, -21, 3.7, 7.3), 0, 5.2), P(c(-36.9, -21, -2.9, 7.3), 5.2, 6.4),
          P(c(-36.9, -34.7, -2.9, 7.3), 6.4, 7.8), P(c(-23.6, -21, -2.9, 7.3), 6.4, 7.8), P(c(-34.7, -23.6, -.2, 4.6), 6.4, 7.3)]
    # The two pavilions with low hipped roofs.
    for o0, o1 in ((-23.4, -7.6), (12, 28)):
        p += [P(c(15.2, 30.6, o0, o1), 0, 7), P(c(15.2, 30.6, o0, o1), 7, 8.6, 1.6, 'hipped')]
    # The terrace with its two walls, the pyramid, its porch, and the round stair behind.
    p += [P(c(11.2, 11.7, -7.4, .7), 0, 2.4), P(c(11.2, 11.7, 3.7, 11.9), 0, 2.4),
          P(c(13.3, 30.6, -6.2, 10.6), 0, 4), P(c(13.3, 13.8, -6.2, 10.6), 4, 5), P(c(13.8, 30.6, -6.2, -5.7), 4, 5),
          P(c(13.8, 30.6, 10.1, 10.6), 4, 5),
          P(c(19, 30.4, -3.5, 7.9), 4, 13.2, 9.2, 'pyramidal'), P(c(19.3, 21.6, .9, 3.5), 4, 7.6),
          P(s.circle(X + 31.4, Y + 2.2, 2.6, 24), 0, 5.5)]
    o = [b(-14.6, 26, -31.5, 20.1), b(-14.3, 21.9, -47, -39.6), b(-14.3, 21.9, 28.9, 36.3),
         s.ring([(X + a, Y + o) for a, o in [(-36.7, -23.7), (-21.5, -23.7), (-21.5, -19), (15.2, -19), (15.2, -23.4), (30.6, -23.4),
                                             (30.6, 28), (15.2, 28), (15.2, 23.1), (-21.5, 23.1), (-21.5, 28), (-36.7, 28)]])]
    # Its mark: the pyramid above its two walls.
    g = ['.....#.....', '....###....', '....###....', '...#####...', '..#######..', '..###.###..', '.####.####.',
         '...........', '.#########.', '...........', '#####.#####']
    return {'o': o, 'p': p, 'v': 96.8, 'g': g}
