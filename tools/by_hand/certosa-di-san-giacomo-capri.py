"""Certosa di San Giacomo, Capri: a low charterhouse of vaulted roofs round two cloisters, its church on the east side.

The outer line and the two cloisters are OpenStreetMap's (relation 3031544). The Esri pictures of this terraced slope
disagree with each other by up to 20 m, so the place was settled with five Sentinel-2 images of September 2025 laid over each
other: the bright block of the monastery and the hotel beside it fall on the mapped lines. The ranges inside are
traced from a drone picture taken straight down on the great cloister and from the Esri picture released on 4 September
2025, both fitted to the mapped cloisters. Photographs from the air on every side show the shapes: vaulted bays that make a
row of arched gables along the church, a clock tower with a curved cap, a flat-roofed block before it, the
arcaded great cloister with cells outside it, and a long wing running west to the terrace.
Estimated: all heights. An arch of the great cloister is about 3.7 m wide on the plan, which makes the arcade 6.2 m high in the
photographs; the church stands a little over twice that, 13.5 m, and the tower 17.5 m. The bays of the arcade (13 by 12) are
counted roughly. The site is drawn level, though the ground drops to the south and west.
`along` runs east-north-east, `out` south-south-east towards the sea; the great cloister's garden is at along -33 to 16.
"""


def draw(h):
    s = h.site(62, 40.5477, 14.2452)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', across=0):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[6] = across
        p.append(q)

    def ring(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring(pts), base, top, roof, shape))

    # The great cloister: a gallery on arches round the garden, the outer wall behind it.
    W, E, N, S, g = -33.0, 16.4, 18.5, 63.4, 4.4
    p.append([[s.box(W - g, E + g, N - g, S + g), s.box(W, E, N, S)], 4.7, 6.2, 0, '', None, 0])
    p.append([[s.box(W - g, E + g, N - g, S + g), s.box(W - g + .5, E + g - .5, N - g + .5, S + g - .5)], 0, 4.7, 0, '', None, 0])
    r = 0.35
    for i in range(14):
        a = W - r + (E - W + 2 * r) * i / 13
        for o in (N - r, S + r):
            box(a - r, a + r, o - r, o + r, 0, 4.7)
    for i in range(1, 12):
        o = N - r + (S - N + 2 * r) * i / 12
        for a in (W - r, E + r):
            box(a - r, a + r, o - r, o + r, 0, 4.7)
    # The cells outside it, small vaulted houses, on the east and on the south.
    for o in (17.0, 27.5, 38.0, 48.5, 59.0):
        box(E + g, 28.0, o, o + 7.0, 0, 6.6, 1.6, 'round')
    box(-24.6, -8.0, S + g, 77.0, 0, 8.8, 1.2, 'round')
    box(-46.0, -30.5, S + g, 76.5, 0, 6.4, 1.4, 'round')
    box(-6.0, 13.0, S + g, 76.2, 0, 5.0)
    # The church: three vaulted bays with arched gables to both sides, the choir, and low chapels along the east.
    for o in (-27.5, -17.5, -7.5):
        box(15.2, 25.6, o, o + 10.0, 0, 13.5, 3.0, 'round')
    box(15.2, 25.6, 2.5, 4.0, 0, 12.0)
    ring([(15.2, 4.0), (25.6, 4.0), (28.5, 6.5), (28.5, 11.0), (25.6, 14.1), (16.4, 14.1), (15.2, 12.0)], 0, 10.5)
    p.append(h.part(s.circle(21.8, 8.6, 4.4, 24), 10.5, 12.3, 1.8, 'dome'))
    for i in range(5):
        box(25.6, 30.4, -28.0 + 6.4 * i, -21.6 + 6.4 * i, 0, 6.8, 1.6, 'round', 1)
    # The flat-roofed block before the church, and the clock tower with its curved cap.
    box(2.7, 13.7, -40.8, -28.0, 0, 8.5)
    box(3.0, 15.2, -28.0, -20.5, 0, 6.0)
    box(8.6, 12.2, -20.5, -16.9, 0, 13.0)
    box(8.2, 12.6, -20.9, -16.5, 13.0, 13.5)
    box(9.0, 11.8, -20.1, -17.3, 13.5, 14.8, 1.0, 'mansard')
    box(9.6, 11.2, -19.5, -17.9, 14.8, 17.5, 1.6, 'dome')
    # The small cloister: a low gallery round its court.
    p.append([[s.box(-9.2, 15.2, -16.5, 7.5), s.box(-5.2, 7.9, -12.1, 3.5)], 0, 5.0, 0, '', None, 0])
    # The vaulted hall on its west side, three bays, and the lower rooms round it.
    for o in (-15.0, -6.6, 1.8):
        box(-22.0, -9.2, o, o + 8.4, 0, 8.6, 2.6, 'round')
    box(-21.4, 3.0, -27.7, -16.5, 0, 5.2)
    box(-36.4, -22.0, -24.0, -7.5, 0, 5.0)
    box(-36.4, -22.0, -7.5, 14.1, 0, 5.6)
    # The vaulted rooms between the two cloisters.
    box(6.0, 15.2, 7.5, 14.1, 0, 8.6, 1.2, 'round')
    box(-6.0, 3.5, 7.5, 14.1, 0, 7.4, 2.0, 'round')
    box(-22.0, -6.0, 10.2, 14.1, 0, 5.6)
    box(-32.0, -23.0, 5.5, 14.1, 5.6, 7.4, 1.8, 'round')
    # The long low building to the north-west.
    ring([(-56.6, -41.9), (-21.5, -44.9), (-21.4, -27.7), (-36.4, -24.1), (-51.1, -23.6), (-51.3, -32.3), (-56.4, -32.6)], 0, 5.0)
    # The prior's rooms on the west: a long vaulted passage, vaulted houses with small open courts between them.
    box(-57.0, -50.5, -6.9, 31.0, 0, 7.6, 1.4, 'round')
    box(-50.5, -37.4, -6.9, 14.1, 0, 5.4)
    box(-47.0, -37.4, 18.8, 26.8, 0, 7.6, 2.0, 'round')
    box(-50.5, -47.0, 14.1, 31.0, 0, 5.0)
    box(-47.0, -37.4, 32.0, 39.2, 0, 7.6, 2.0, 'round')
    box(-52.5, -47.0, 31.0, 46.8, 0, 8.4)
    # The wing to the west, along the terrace.
    ring([(-91.8, 23.7), (-57.0, 31.0), (-52.5, 31.0), (-52.5, 46.3), (-65.4, 38.9), (-81.1, 35.7), (-93.7, 30.5)], 0, 7.4)
    outline = [s.ring([(30.1, -28.7), (13.8, -27.9), (13.7, -40.8), (2.7, -40.8), (2.7, -27.7), (-21.4, -27.7), (-21.5, -44.9),
                       (-56.6, -41.9), (-56.4, -32.6), (-51.3, -32.3), (-51.1, -23.6), (-36.4, -24.1), (-36.3, -7.5), (-55.9, -6.9),
                       (-56.2, 31.1), (-91.8, 23.7), (-93.7, 30.5), (-81.1, 35.7), (-65.4, 38.9), (-51.7, 46.5), (-45.9, 47.1),
                       (-46.0, 77.0), (13.0, 76.2), (13.0, 68.7), (28.1, 68.1), (27.9, 14.7), (30.8, 7.6)]),
               s.box(W, E, N, S), s.box(-5.2, 7.9, -12.1, 3.5)]
    # Its mark: the row of arched gables of the church and the clock tower.
    mark = ['........#..',
            '.......###.',
            '.......#.#.',
            '.......###.',
            '.#..#..#.#.',
            '#######.##.',
            '########.#.',
            '#########..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the garden side on the north-west, over the church and tower to the great cloister.
    return {'o': outline, 'p': p, 'v': 145, 'g': mark}
