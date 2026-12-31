"""Berlaymont, Rue de la Loi 200, Brussels (Lucien De Vestel, Jean Gilson, André and Jean Polak, 1967; new facades 2004).

The plan is OpenStreetMap's: a cross of four curved arms (way 940586849), the low building between them (way 117777680) and
the oval room on the end of the southeast arm (way 117837712). Published: 55 m high, 14 storeys above the ground
(structurae.net). Photographs: Wikimedia Commons, "Berlaymont building" (from the Schuman roundabout, from Rue de la Loi, and
the ground floor): the arms stand clear of the ground on set-back walls, a screen of glass louvres stands off each curved side
and runs on past the end walls and over the roof, a dark strip goes up the middle of each end wall.
Estimated: storey heights (one size, 3.4 m), the depth of the open ground floor, how far the screens stand off, the height of
the low building (5 m), the split of the 55 m into 50 m of arms and 5 m of oval room, from the photographs' proportions.
`along` runs north and `out` east from the office's point.
"""
import math

ARMS = [[(-75.2, 43.7), (-56.1, 28.7), (-46.2, 20.8), (-38.3, 14.6), (-33, 7.9), (-29.4, 1.7), (-27.5, -3.7), (-26.8, -8), (-26.6, -11.9), (-27.1, -16.1), (-28.2, -21.3), (-29.6, -26.4), (-47.2, -87.5)],
        [(-24.7, -94.6), (-7.9, -36.6), (-4.3, -26.5), (0.1, -15.5), (8, -9.5), (17.6, -8.5), (65.3, -21.1)],
        [(73.3, 2.4), (31.6, 18.1), (32, 24.6), (30.7, 30.2), (25.9, 34.5), (52.1, 63.6)],
        [(33.6, 77), (8.7, 47.8), (2.6, 40.7), (0.5, 38.2), (-1.3, 36.7), (-4.2, 35), (-7.9, 33.8), (-12.8, 33.5), (-17.2, 34.7), (-20.8, 36.5), (-54.3, 58), (-61.9, 62.8)]]
OVAL = [(-45.3, 39.2), (-44.6, 42.5), (-44.8, 45.9), (-46.2, 49.8), (-49.3, 53.7), (-53.6, 56.9), (-57.6, 59), (-61, 60.4), (-64.8, 61.2), (-69.2, 61.4), (-72.3, 60), (-74.8, 57.2), (-75.5, 53.4), (-74.9, 50.7), (-73.3, 46.4), (-71.5, 42.5), (-68.1, 39), (-63.6, 35.8), (-58.7, 33.7), (-54.1, 33.3), (-50.6, 34.3), (-47, 36.3)]
LOW = [[(75.1, -1.9), (59.3, 46.1), (56.8, 45.3), (52.1, 60), (27.5, 34.5), (32, 30.2), (33.2, 24.6), (33, 19), (73.3, 4)],
       [(66, -23), (67.3, -28.6), (48.3, -23.4), (28.1, -30.5), (25.9, -24.3), (2, -32.3), (-0.6, -39.3), (-6, -37), (-2.8, -27), (1.5, -17), (8.6, -11.2), (17.6, -10.3)]]


def beside(path, d):
    """The path moved d metres to its left, corner by corner."""
    out = []
    for i, (x, y) in enumerate(path):
        ns = []
        for a, b in ((i - 1, i), (i, i + 1)):
            if a >= 0 and b < len(path):
                ux, uy = path[b][0] - path[a][0], path[b][1] - path[a][1]
                n = math.hypot(ux, uy)
                ns.append((-uy / n, ux / n))
        nx, ny = sum(n[0] for n in ns) / len(ns), sum(n[1] for n in ns) / len(ns)
        k = d / (nx * nx + ny * ny)
        out.append((x + nx * k, y + ny * k))
    return out


def longer(path, d):
    """The path run on d metres past both its ends."""
    def past(p, q):
        n = math.hypot(p[0] - q[0], p[1] - q[1])
        return (p[0] + (p[0] - q[0]) * d / n, p[1] + (p[1] - q[1]) * d / n)
    return [past(path[0], path[1])] + path[1:-1] + [past(path[-1], path[-2])]


def draw(h):
    s, part, p = h.site(0), h.part, []
    middle = (0.0, 10.0)
    whole = [q for a in ARMS for q in a]
    # Which side of the arms' line the building is on: `into` moves a path towards it.
    side = lambda a, d: beside(a, d)
    into = 1 if math.dist(side(ARMS[0], 1)[5], middle) < math.dist(ARMS[0][5], middle) else -1
    for low in LOW:
        p.append(part(s.ring(low), 0, 5))
    foot = [q for a in ARMS for q in side(longer(a, -7), into * 4)]
    p.append(part(s.ring(foot), 0, 5.8))
    ring, n = s.ring(whole), 13
    for i in range(n):
        p.append(part(ring, round(5.8 + 44.2 * i / n, 1), round(5.8 + 44.2 * (i + 1) / n, 1)))
    # The louvre screens: off the wall, past its ends, over the roof.
    for a in ARMS:
        a = longer(a, 2.2)
        p.append(part(s.ring(side(a, -into * 1.9) + side(a, -into * 1.1)[::-1]), 6.6, 52.4))
    # The dark strip up each end wall.
    for i in range(4):
        a, b = ARMS[i][-1], ARMS[(i + 1) % 4][0]
        n = math.dist(a, b)
        u = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        v = (-u[1], u[0])
        if math.dist((m[0] + v[0], m[1] + v[1]), middle) < math.dist(m, middle):
            v = (-v[0], -v[1])
        at = lambda x, y: (m[0] + u[0] * x + v[0] * y, m[1] + u[1] * x + v[1] * y)
        p.append(part(s.ring([at(-3.4, -1), at(3.4, -1), at(3.4, 0.8), at(-3.4, 0.8)]), 4.6, 50.6))
    c = (sum(q[0] for q in OVAL) / len(OVAL), sum(q[1] for q in OVAL) / len(OVAL))
    grown = lambda k: s.ring([(c[0] + (x - c[0]) * k, c[1] + (y - c[1]) * k) for x, y in OVAL])
    p += [part(grown(0.86), 50, 51.4), part(grown(0.94), 51.4, 53.4), part(grown(1.0), 53.4, 55)]
    mark = ['....###....',
            '...#####...',
            '...#.#.#...',
            '####.#.####',
            '#.##.#.##.#',
            '####.#.####',
            '#.##.#.##.#',
            '####.#.####',
            '...#.#.#...',
            '....###....']
    return {'o': [s.ring(whole)] + [s.ring(low) for low in LOW], 'p': p, 'v': 315, 'g': mark}
