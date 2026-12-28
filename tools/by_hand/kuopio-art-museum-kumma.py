"""Kuopio Art Museum Kumma, Kauppakatu 35, Kuopio: the former Kansallis-Osake-Pankki bank, a two-storey corner house with a rounded corner.

Built in 1904 to Vilho Penttilä's design; Kauno S. Kallio extended it in 1924-25 and took off its corner tower; an art museum since 1980,
when the city had bought it; the glazed staircase in the yard is of 2003-04 (the museum's page "Talon tarina"). Granite below, plaster above,
an attic band and a metal roof that is steep to the streets and low to the yard. No other user of the house was found.

Measured: every roof slope, ridges (13.2 to 13.4 m), eaves (10.8 to 11.3), the yard wing (8.9), the glazed stair and yard rooms (3.8 to 5.1),
from the National Land Survey of Finland's open laser scan of 2021, above the pavement by the corner door (99.9 m above sea; Kauppakatu
falls about 1 m to the east end). Plan from the scan and OpenStreetMap, which agree within 0.6 m. Estimated: the radius of the rounded corner
(3.5 m, from photographs). Not drawn: roof machinery above the plant room, chimneys, the door canopies, attic hatches.

`along` runs east with the Kauppakatu front (bearing 82); `out` runs south, to that street. Vuorikatu is at the west end.
"""
import math

B = 82


def draw(h):
    s = h.site(B, 62.891944, 27.682778)
    p = []
    def roof(ring, planes, base=0, valley=False):
        """A volume whose roof is the lowest (with valley: the highest) of several planes, each (c, a, o): height = c + a * along + o * out."""
        z = lambda f, q: f[0] + f[1] * q[0] + f[2] * q[1]
        for f in planes:
            poly = ring
            for g in planes:                                  # keep what lies under (over) every other plane
                if g is f or not poly:
                    continue
                out = []
                for i, a in enumerate(poly):
                    b = poly[(i + 1) % len(poly)]
                    da, db = z(g, a) - z(f, a), z(g, b) - z(f, b)
                    if valley:
                        da, db = -da, -db
                    if da >= 0:
                        out.append(a)
                    if da * db < 0:
                        t = da / (da - db)
                        out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
                poly = out
            if len(poly) < 3:
                continue
            lo, hi = min(z(f, q) for q in poly), max(z(f, q) for q in poly)
            fall = (B + math.degrees(math.atan2(-f[2], -f[1]))) % 360
            p.append([[s.ring(poly)], base, round(hi, 2), round(hi - lo, 2), 'skillion', round(fall, 1), 0])

    box = lambda a0, a1, o0, o1: [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    W, S = -8.9, 2.6
    west, south = (17.99, .772, 0), (12.65, 0, -.704)
    r = 3.5
    corner = [(W + r - r * math.cos(t), S - r + r * math.sin(t)) for t in (i * math.pi / 16 for i in range(8, -1, -1))]
    # the wing on Vuorikatu, with the rounded corner; the range on Kauppakatu; the deep part behind their meeting
    roof([(W, -38.2), (5.2, -38.2), (5.2, -4.0), (-3.0, -4.0), (-3.0, S)] + corner, [west, (11.02, -.355, 0), south])
    roof([(W, -4.0), (10.9, -4.0), (10.9, S)] + corner, [west, south, (14.1, 0, .75)])
    roof(box(-7.0, 4.9, -15.5, -.9), [west, (13.46, 0, .16)])
    roof(box(4.9, 13.8, -12.2, -.9), [(17.65, -.674, 0), (21.6, 0, 1.05), (13.46, 0, .16)])
    # the narrower east end of the Kauppakatu front, set back from it
    roof(box(9.0, 16.5, -4.2, 1.4), [(12.16, 0, -.75), (13.6, 0, .7), (21.16, -.6, 0)])
    # the yard: plant room on the roof, yard wing, glazed stair and low rooms
    roof(box(.3, 7.0, -32.1, -24.9), [(32.8, 0, .7), (-6.3, 0, -.7)])
    p.append(h.part(s.box(4.9, 9.8, -31.7, -12.2), 0, 8.9))
    p.append(h.part(s.box(9.8, 12.2, -23.4, -12.2), 0, 4.7))
    p.append(h.part(s.box(9.8, 11.9, -31.5, -23.4), 0, 3.8))
    p.append(h.part(s.box(12.2, 16.5, -15.7, -8.6), 0, 3.9))
    p.append(h.part(s.box(13.8, 16.5, -8.6, -4.2), 0, 5.1))
    outline = [s.ring([(W, -38.2), (5.2, -38.2), (5.2, -31.7), (11.9, -31.7), (12.2, -23.4), (12.2, -15.7), (16.5, -15.7), (16.5, 1.4), (10.9, 1.4),
                       (10.9, S)] + corner)]
    mark = ['....###....', '..#######..', '###########', '###########', '#.#.#.#.#.#', '#.#.#.#.#.#', '###########', '###########', '#.#.....#.#', '#.#.#.#.#.#', '###.###.###']
    return {'o': outline, 'p': p, 'v': 40, 'g': mark}
