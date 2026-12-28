"""Tikanoja Art Museum, Hovioikeudenpuistikko 4, Vaasa: a plastered two-storey town house of the early 1860s on a street corner.

Among the first stone houses of the new Vaasa, designed by the church builder Erkki Kuorikoski (a City of Vaasa text on the museum). A low
hipped roof with a raised attic storey standing on it towards the street and another towards the garden, a lower garden wing, a taller block
with a steep roof at the west end, and beside it, on the street, the arched porch that is the museum's entrance.

Measured: every roof slope, the ridge (12.7 m), the eaves (9.6), attics (11.8 to 12.9), garden wing (9.3), porch (5.1), from the National
Land Survey of Finland's open laser scans of 2018 and 2021, above the pavement on Hovioikeudenpuistikko (12.1 m above sea). Plan from
OpenStreetMap, shifted at most 0.4 m to fit the scans. Estimated from photographs: the arch of the porch (drawn as a square opening), the cut
corner of the west block. Not drawn: chimneys, the small roof hatch, the fence.

`along` runs east-north-east with the street front (bearing 68); `out` runs away from that street, into the garden.
"""
import math

B = 68


def draw(h):
    s = h.site(B, 63.094619, 21.6065)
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
    # the house: a hipped roof, open at its west end where the taller block stands
    roof(box(-11.4, 7.7, -3.0, 10.4), [(11.0, 0, .46), (14.4, 0, -.46), (13.71, -.516, 0)])
    # the raised attics, to the street and to the garden
    roof(box(-5.9, 2.9, -2.7, 3.4), [(12.2, 0, .131)])
    roof(box(-11.4, 3.0, 2.9, 10.2), [(13.49, 0, -.159)])
    # the garden wing, and the west block with its steep roof
    roof(box(-6.9, 3.4, 10.2, 12.6), [(10.72, 0, -.136)])
    roof([(-14.8, .9), (-11.4, .9), (-11.4, 11.0), (-12.9, 12.1), (-14.8, 10.6)], [(7.3, 0, 1.361), (12.95, 0, -.15)])
    # the porch: two piers, a side wall and the roof over them
    p.append(h.part(s.box(-15.0, -14.4, -3.0, .9), 0, 4.1))
    p.append(h.part(s.box(-11.9, -11.4, -3.0, -2.4), 0, 4.1))
    p.append(h.part(s.box(-15.0, -11.4, -3.0, .9), 4.1, 5.1))
    outline = [s.ring([(-15.0, -3.0), (7.7, -3.0), (7.7, 10.4), (3.4, 10.4), (3.4, 12.6), (-6.9, 12.6), (-6.9, 10.4), (-11.4, 10.4),
                       (-11.4, 11.0), (-12.9, 12.1), (-14.8, 10.6)])]
    mark = ['...######..', '...#.#.##..', '.##########', '.##########', '.#.#.#.#.##', '.##########', '####.#.#.##', '#.#########', '#.##.#.#.##', '#.#########']
    return {'o': outline, 'p': p, 'v': 195, 'g': mark}
