"""National Museum of Libya, in the Red Castle (as-Saraya al-Hamra), Tripoli.

The outline and the main roofs are OpenStreetMap's, checked and corrected against the Esri satellite view (0.25 m to the
pixel). English Wikipedia gives the castle's sides (115 m to the lake, 140 m to the square) and says that the arches on the
eastern bastion are Armando Brasini's, 1922-23. The bastion, the sweep between its two arcades, the lower wall along the
lake and the red block behind it follow photographs from the lake (north-east and east), at the foot of the bastion and
at the museum's gate (Wikimedia Commons). Estimated: every height. The bastion's 18 m and the lake wall's 12.5 m are
scaled in the straight view across the lake from the length of that side; the buildings inside are judged from their
shadows. The side to the square south of the gate was seen only from above.
Points are (east, north) in metres from the pin.
"""


def draw(h):
    s = h.site(0)
    p = []

    def ring(pts):
        return s.ring([(n, e) for e, n in pts])

    def add(pts, base, top, roof=0, shape=''):
        p.append(h.part(ring(pts), base, top, roof, shape))

    def strip(a, b, w, f0=0.0, f1=1.0, off=0.0):
        """A wall w thick from a to b, its outer face `off` inside the line; inside is to the right of a to b."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = (dx * dx + dy * dy) ** 0.5
        nx, ny = dy / d, -dx / d
        q = lambda f, o: (a[0] + dx * f + nx * o, a[1] + dy * f + ny * o)
        return [q(f0, off), q(f1, off), q(f1, off + w), q(f0, off + w)]

    outline = [(-159.2, 32.1), (-147.5, 20.0), (-149.0, 18.5), (-139.9, 8.9), (-132.9, 14.0), (-70.5, -58.6), (-75.3, -62.6),
               (-56.8, -92.7), (-31.1, -53.3), (-39.2, -47.5), (-12.9, -3.9), (-2.4, 5.1), (4.0, 0.1), (14.1, 12.1),
               (12.7, 26.2), (19.2, 31.2), (18.2, 38.7), (21.6, 51.4), (1.8, 61.5), (-0.5, 67.9), (-8.7, 65.6), (-28.6, 68.7),
               (-47.9, 81.7), (-45.5, 84.9), (-60.4, 95.6), (-64.2, 91.6), (-84.0, 105.4), (-89.1, 99.6), (-94.1, 103.3),
               (-107.0, 88.1), (-102.3, 84.3), (-112.5, 71.9), (-110.8, 70.5), (-124.9, 52.2), (-132.1, 57.4)]

    # The eastern bastion: a battered stone base, narrowing in three steps, and a terrace on it.
    mid = (0.0, 34.0)
    bastion = [(-10.0, -1.0), (-2.4, 5.1), (4.0, 0.1), (14.1, 12.1), (12.7, 26.2), (19.2, 31.2), (18.2, 38.7), (21.6, 51.4), (1.8, 61.5), (-9.0, 45.0)]

    def drawn_in(pts, m):
        r = []
        for e, n in pts:
            d = ((e - mid[0]) ** 2 + (n - mid[1]) ** 2) ** 0.5
            r.append((e + (mid[0] - e) * m / d, n + (mid[1] - n) * m / d))
        return r
    add(bastion, 0, 3.5)
    add(drawn_in(bastion, 0.9), 3.5, 7)
    top = drawn_in(bastion, 1.7)
    add(top, 7, 10.5)

    # Brasini's arcaded screen on the bastion: parapet, piers, and the wall over the arches with its merlons.
    def arcade(a, b, arches, sill, spring, crown):
        """A screen from a to b (inside on the left) with arches at the given (from, to) fractions."""
        b, a = a, b
        flip = sorted((1 - y, 1 - x) for x, y in arches)
        add(strip(a, b, 1.6), 10.5, sill)
        at = 0.0
        for x, y in flip + [(1.0, 1.0)]:
            add(strip(a, b, 1.6, at, x), sill, spring)
            at = y
        add(strip(a, b, 1.6), spring, crown)
    arcade(top[2], top[3], [(0.34, 0.68)], 11.4, 15.6, 18.0)               # over the museum's gate
    arcade(top[3], top[4], [(0.2, 0.45), (0.68, 0.84)], 11.4, 15.6, 18.0)
    arcade(top[4], top[5], [], 11.4, 12.6, 14.5)                           # swept down between the two arcades
    arcade(top[5], top[6], [(0.35, 0.85)], 11.4, 15.6, 18.0)
    arcade(top[6], top[7], [(0.25, 0.6)], 11.4, 15.6, 18.0)
    arcade(top[7], top[8], [(0.14, 0.32), (0.58, 0.76)], 11.4, 15.6, 18.0)
    # The corners of the screen, a little higher, and the small tower where it ends on the lake.
    for i, w, z in ((3, 1.4, 18.8), (5, 1.4, 18.8), (7, 1.4, 18.8), (8, 2.4, 18.8)):
        e, n = top[i]
        e, n = e + (mid[0] - e) * 0.06, n + (mid[1] - n) * 0.06
        add([(e - w, n - w), (e + w, n - w), (e + w, n + w), (e - w, n + w)], 10.5, z)

    # The side to the square: the plain wall from the bastion down to the southern bastion.
    add(strip((-2.4, 5.1), (-39.2, -47.5), 4.5), 0, 10)
    add([(-75.3, -62.6), (-70.5, -58.6), (-55.0, -44.0), (-39.2, -47.5), (-31.1, -53.3), (-56.8, -92.7)], 0, 11)
    add([(-69.0, -64.5), (-57.9, -57.3), (-41.8, -48.9), (-33.5, -53.8), (-53.2, -84.2), (-56.8, -84.8)], 11, 13.5)

    # The low wall along the lake, the wall along the old town, and the north-western corner.
    lake = [(1.8, 61.5), (-8.7, 65.6), (-28.6, 68.7), (-47.9, 81.7), (-60.4, 95.6), (-84.0, 105.4), (-107.0, 88.1)]
    for a, b in zip(lake, lake[1:]):
        add(strip(b, a, 4.5), 0, 12.5)
    town = [(-70.5, -58.6), (-132.9, 14.0), (-147.5, 20.0), (-159.2, 32.1), (-132.1, 57.4), (-124.9, 52.2)]
    for a, b in zip(town, town[1:]):
        add(strip(a, b, 2.5), 0, 9)

    # Inside: the museum's long flat-roofed hall behind the lake wall, with its two round roof lights.
    add([(-82.8, 77.2), (-72.7, 89.0), (-51.3, 73.9), (-12.6, 37.4), (-23.3, 25.2), (-11.8, 14.9), (-19.9, 5.1), (-25.7, 10.0),
         (-29.7, 4.9), (-69.3, 37.7), (-60.6, 47.6), (-69.1, 54.9), (-64.0, 60.9)], 0, 17)
    for e, n in ((-45.5, 58.5), (-29.0, 34.0)):
        add([(e - 1.6, n - 1.6), (e + 1.6, n - 1.6), (e + 1.6, n + 1.6), (e - 1.6, n + 1.6)], 17, 17.8)
    # The house round a square court to the west, as four wings and its arm towards the old town.
    add([(-105.6, 66.8), (-77.2, 46.2), (-86.0, 36.0), (-113.5, 56.5)], 0, 14)
    add([(-86.0, 36.0), (-77.2, 46.2), (-100.2, 17.2), (-107.5, 24.5)], 0, 14)
    add([(-91.5, 41.0), (-82.5, 40.0), (-100.2, 17.2), (-107.0, 25.0)], 0, 14)
    add([(-107.0, 25.0), (-99.5, 33.0), (-117.0, 46.0), (-124.0, 38.0)], 0, 14)
    add([(-126.5, 17.5), (-107.0, 25.0), (-117.0, 46.0), (-105.6, 66.8), (-120.8, 46.1), (-127.1, 50.9), (-144.6, 34.8)], 0, 13)
    # The other ranges and the block with two light wells.
    add([(-106.9, 67.8), (-92.3, 85.3), (-64.0, 60.9), (-77.2, 46.2)], 0, 13)
    add([(-79.2, 43.5), (-57.3, 20.3), (-61.3, 16.7), (-69.3, 25.4), (-101.8, -0.9), (-119.8, 22.9), (-111.9, 29.8), (-105.5, 22.0),
         (-96.5, 11.0), (-71.0, 28.5), (-83.0, 40.0)], 0, 12)
    add([(-101.8, -0.9), (-69.3, 25.4), (-60.3, 15.5), (-84.5, -4.5), (-76.1, -16.2), (-90.0, -18.0)], 0, 11)
    add([(-71.1, 1.0), (-50.4, 20.0), (-38.0, 6.3), (-48.6, -2.1), (-51.7, 1.5), (-63.6, -8.3)], 0, 14)
    add([(-50.0, -8.0), (-38.0, 3.0), (-27.5, -12.0), (-41.0, -22.0)], 0, 10)
    add([(-78.0, -26.0), (-70.0, -21.0), (-53.0, -42.0), (-62.0, -50.0)], 0, 8)
    # Its mark: the arched bastion over the lower wall that runs away beside it.
    mark = ['#.#.#.#....',
            '#######....',
            '#..#..#....',
            '#..#..#####',
            '###########',
            '###########',
            '###########']
    # From the lake, north-east of it, as in the best-known photographs.
    return {'o': [ring(outline)], 'p': p, 'v': 245, 'g': mark}
