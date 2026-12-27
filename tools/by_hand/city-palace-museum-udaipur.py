"""City Palace Museum, Udaipur: the Mardana Mahal (the men's palace, north) and the Zenana Mahal (the women's, south).

From photographs of the east front across Manek Chowk, of the north end over the city, and of the whole palace from the
lake and from the hill to the south (Flickr), and the Esri aerial. The outline and the courts are OpenStreetMap's; its
street line measures 244 m, the length published for the front. The published height, 30.4 m, is given to the pavilion
over the entrance (Wikipedia, Lonely Planet); every other height is read against it in the photographs and is an estimate,
as is the inner half of the palace, which the photographs show only from afar. The palace stands on a ridge falling to the
lake: here the ground is flat, so the lake side is lower than in life. The family's Shambhu Niwas on the lake
and the hotels Shiv Niwas and Fateh Prakash to the south are not the museum and are left out.
`along` runs up the street front from its south end to its north end, `out` runs east, towards the street, whose edge is
at out = 0; the inner parts are placed in metres east and north of 24.5762, 73.6835 (E, N).
"""
import math


def draw(h):
    lat, lon = 24.5762, 73.6835
    k = math.cos(math.radians(lat)) * 111320
    s = h.site(354.85, lat - 89 / 111320, lon + 34 / k)
    p = []
    ll = lambda pts: [[round(lon + e / k, 6), round(lat + n / 111320, 6)] for e, n in pts + pts[:1]]

    def add(ring, base, top, roof=0, shape='', holes=()):
        q = h.part(ring, base, top, roof, shape)
        q[0] += [ll(x) for x in holes]
        p.append(q)

    def en(pts, base, top, holes=()):
        add(ll(pts), base, top, holes=holes)

    def rect(e0, e1, n0, n1):
        return [(e0, n0), (e1, n0), (e1, n1), (e0, n1)]

    def kiosk(a, o, r, base, top, n=8):
        """A domed pavilion."""
        add(s.circle(a, o, r, n), base, top, (top - base) * 0.5, 'dome')

    def at(e, n):
        return s.of([lon + e / k, lat + n / 111320])

    # --- The Zenana Mahal: wings round one great court.
    court = [(23, -67), (-10, -68), (-11, -61), (-7, -61), (-10, -2), (20, 0)]
    en([(-29, 4), (-7, 5), (-8, 9), (13, 10), (13, 22), (18, 22), (28, -78), (-25, -78), (-27, -47)], 0, 15.5, [court])
    en([(-25, -78), (30, -78), (31, -91), (13, -90), (14, -94), (9, -94), (10, -100), (-2, -100), (-3, -94), (-10, -95), (-10, -86), (-17, -86), (-18, -78)], 0, 11.0)
    en([(-27, -78), (27, -78), (27, -69), (-26, -69)], 0, 18.0)
    add(s.box(9, 112, -9.5, -2.8), 0, 17.0)
    add(s.box(9, 92, -15, -9.5), 0, 15.5)
    # Its street front: eight tall bays, and a line of domes on the roof behind them and along the south wing.
    for i in range(8):
        a = 21.5 + 10.1 * i
        add(s.box(a - 3.0, a + 3.0, -4, 0), 0, 21.0, 3.0, 'pyramidal')
    for i in range(7):
        kiosk(16 + 10 * i, -12.2, 2.3, 15.5, 20.5)
    for e in (-26, -15.6, -5.4, 2.5, 12):
        kiosk(*at(e, -73.5), 2.3, 18.0, 22.5)
    # The white pavilion in the middle of the court's south side.
    en(rect(1, 11, -57, -49), 0, 6.0)
    # The domed corner tower where the Zenana meets the gate to Manek Chowk.
    add(s.circle(101, -5.5, 5.0, 12), 0, 19.0)
    kiosk(101, -5.5, 4.0, 19.0, 24.5)
    add(s.box(108, 128, -17, -9), 0, 16.5)

    # --- The Mardana Mahal, inner parts: two lower quarters towards the lake, the high palace along the ridge.
    en([(-29, 4), (-78, 2), (-80, 51), (-20, 53), (-20, 5)], 0, 13.0, [rect(-64, -57, 13, 31), rect(-65, -59, 37, 44)])
    en([(-80, 51), (-76, 52), (-78, 121), (-36, 122), (-34, 52)], 0, 16.5, [rect(-65, -51, 97, 114), [(-62, 60), (-64, 90), (-44, 92), (-42, 61)]])
    en([(-34, 52), (-36, 122), (-18, 122), (-15, 52)], 0, 18.0, [[(-39, 118), (-21, 119), (-18, 71), (-35, 70)]])
    en([(-20, 6), (-7, 6), (-8, 21), (11, 22), (8, 64), (-22, 62)], 0, 17.0, [[(-10, 25), (-11, 36), (3, 37), (4, 26)], [(-20, 43), (-21, 59), (-3, 61), (-2, 44)]])
    en([(-18, 62), (7, 64), (2, 124), (-20, 122)], 0, 24.0, [rect(-4, 4, 72, 86)])
    # The street front of the Mardana, over a long low terrace.
    add(s.box(128, 211, -10.5, 0), 0, 3.6)
    add(s.box(127.5, 133.5, -14, -8.5), 0, 17.5)
    kiosk(130.5, -11, 2.8, 17.5, 21.5)
    add(s.box(133.5, 154, -17, -10.5), 0, 17.5)
    # The entrance tower: the three-arched pavilion at 30.4 m between two smaller ones.
    add(s.box(154, 176, -18, -9.2), 0, 24.0)
    add(s.box(161.8, 168.8, -14.5, -8.0), 0, 27.4)
    add(s.box(161.3, 169.3, -15, -7.6), 27.4, 30.4, 3.0, 'round')
    kiosk(156.5, -11.2, 1.9, 24.0, 28.4)
    kiosk(173.8, -11.2, 1.9, 24.0, 28.4)
    add(s.box(176, 184, -18, -10.2), 0, 22.0)
    add(s.box(184, 197, -18, -8.4), 0, 24.0)
    kiosk(190.5, -11, 2.8, 24.0, 27.5)
    # The round towers of the north end.
    add(s.box(197, 226, -24, -10.8), 0, 26.0)
    for a in (205, 215.5, 225):
        add(s.circle(a, -10.5, 3.3, 12), 0, 26.5)
        kiosk(a, -10.5, 3.0, 26.5, 30.6)
    # The north front above the city: one broad tower between two slender ones, a lower domed wing to the west.
    en([(-31, 121), (3, 123), (-3, 148), (-31, 147)], 0, 24.0)
    en(rect(-23.3, -13.7, 144, 152), 0, 27.5)
    add(ll(rect(-23.8, -13.2, 143.5, 152.5)), 27.5, 31.5, 4.0, 'round')
    for e in (-29, -8):
        a, o = at(e, 148.5)
        add(s.circle(a, o, 3.1, 8), 0, 26.8)
        kiosk(a, o, 2.9, 26.8, 31.3)
    en(rect(-3, 10, 123, 154), 0, 8.0)
    en(rect(-47, -31, 128, 148), 0, 15.5)
    for e in (-43.5, -34):
        kiosk(*at(e, 145), 2.6, 15.5, 20.0)
    o = [ll([(12, 155), (14, 122), (13, 96), (19, 96), (21, 56), (20, 23), (28, 23), (34, -89), (23, -92), (13, -90), (10, -100), (-2, -100), (-3, -94),
             (-10, -95), (-10, -86), (-17, -86), (-18, -78), (-25, -78), (-27, -47), (-29, 4), (-78, 2), (-80, 51), (-76, 52), (-78, 121), (-36, 123),
             (-47, 128), (-47, 148), (-30, 153)])]
    # The entrance tower between its two kiosks, with the round tower to its right and the galleries to its left.
    mark = ['....#......',
            '...###.....',
            '.#.#.#.#.#.',
            '.#.###.#.##',
            '.#########.',
            '.#########.',
            '.##.#.#.##.',
            '.#########.',
            '.####.####.',
            '.####.####.',
            '###########']
    return {'o': o, 'p': p, 'v': 290, 'g': mark}
