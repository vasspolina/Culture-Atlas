"""Katuaq, Greenland's cultural centre, Imaneq 21, Nuuk (Schmidt Hammer Lassen, competition 1992, opened 15 February 1997).

From the architects' photographs published by Dezeen (2017) and ArchiTravel: the long front elevation seen square on,
two oblique views along the front at dusk, and a close view of the screen's top. Published: 4,800 m2 of floor; a
triangular dark body behind a wavy, backward-leaning screen of larch that faces the town's central square, with a
band of roof glazing along its top; inside, a tall white foyer between screen and body. Estimated from the square-on
photograph, scaled by the screen's length on OpenStreetMap (about 90 m): a glazed ground floor about 3.8 m high under
the screen; the timber to about 14 m and the roof glazing to 14.5 m at the ends, rising to about 15.5 m mid-length;
the dark body behind at about 12.5 m (no photograph of the back was found, so its height is a guess, kept just
under the screen as the front views show nothing above it).

The footprint is OpenStreetMap's (way 252790933, "Katuaq"): a triangle whose wavy west side is the screen. The model
is laid out in metres east and north of the pin; the screen follows that wavy side, resampled to ten pieces, each
in three tiers stepped back to show its lean. The pin lies inside the building.
"""
import math

OUTLINE = [(-22.7, 44.2), (27.0, 26.5), (2.3, -43.9), (-0.6, -39.6), (-1.7, -40.3), (-4.5, -35.4), (-5.7, -32.5),
           (-6.5, -29.5), (-7.3, -26.7), (-8.5, -23.9), (-10.1, -21.6), (-12.0, -18.8), (-14.1, -15.7), (-15.7, -12.3),
           (-16.6, -9.4), (-17.4, -6.4), (-17.9, -2.7), (-17.5, 2.8), (-17.0, 6.8), (-17.4, 12.3), (-18.2, 17.7),
           (-19.6, 22.0), (-21.5, 25.9), (-22.4, 29.5), (-23.4, 33.4), (-23.6, 40.0), (-22.7, 39.8)]


def resample(line, n):
    d = [0.0]
    for a, b in zip(line, line[1:]):
        d.append(d[-1] + math.dist(a, b))
    out, j = [], 0
    for i in range(n + 1):
        t = d[-1] * i / n
        while j < len(d) - 2 and d[j + 1] < t:
            j += 1
        f = (t - d[j]) / max(d[j + 1] - d[j], 1e-9)
        a, b = line[j], line[j + 1]
        out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
    return out


def draw(h):
    s = h.site(0)
    part = h.part
    def ring(pts):
        r = [s.at(n, e) for e, n in pts]      # bearing 0: along = north, out = east
        return r + [r[0]]
    p = [part(ring(OUTLINE), 0, 12.5)]       # the dark body and the foyer
    # The screen: the wavy west side from the south corner to the north, resampled.
    west = resample(OUTLINE[2:] + [OUTLINE[0]], 10)
    for i, (a, b) in enumerate(zip(west, west[1:])):
        ln = math.dist(a, b)
        ne, nn = (b[1] - a[1]) / ln, -(b[0] - a[0]) / ln        # normal to the right: into the building
        def quad(d0, d1):
            return ring([(a[0] + ne * d0, a[1] + nn * d0), (b[0] + ne * d0, b[1] + nn * d0),
                         (b[0] + ne * d1, b[1] + nn * d1), (a[0] + ne * d1, a[1] + nn * d1)])
        mid = (i + 0.5) / 10
        top = round(14.4 + 1.0 * math.sin(math.pi * mid) + 0.25 * math.sin(3 * math.pi * mid), 2)
        p.append(part(quad(0.0, 1.4), 3.8, 7.3))
        p.append(part(quad(0.7, 2.1), 7.3, 10.7))
        p.append(part(quad(1.4, 2.8), 10.7, top - 0.5))
        # The roof glazing along the screen's top, sloping back down to the body's roof.
        p.append(part(quad(1.6, 6.5), 12.5, top, top - 12.5, 'skillion'))
    o = [s.at(n, e) for e, n in OUTLINE]
    # Its mark: the long screen on its slanting legs, the glazing riding along its wavy top.
    mark = ['...........',
            '....#####..',
            '.###.....##',
            '.#########.',
            '.#########.',
            '.#########.',
            '##########.',
            '#.#.#.#.#.#']
    # The screen faces west onto the square: the camera looks east-northeast at it.
    return {'o': [o + [o[0]]], 'p': p, 'v': 74, 'g': mark}
