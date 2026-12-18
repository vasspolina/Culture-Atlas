"""Esplanade, Theatres on the Bay, 1 Esplanade Drive, Singapore (DP Architects with Michael Wilford & Partners; opened
12 October 2002).

Two long, rounded glass shells clad in some 7,000 triangular aluminium sunshades (the "durians"), the Concert Hall by
the water to the southwest and the Theatre to the northwest, standing on a low podium of foyers, studios, the round
roof terrace and the mall that wraps the plaza by Marina Bay. Sources: OpenStreetMap's outlines of the podium, the
Concert Hall and the Theatre (ways 97582570, 256163011, 256163012), which match Esri satellite imagery to within a few
metres; the views from Esplanade Bridge, from Anderson Bridge and from Marina Bay Sands (Wikimedia Commons:
"Esplanade Singapore from Esplanade Bridge.jpg", "Anderson Bridge view N to Esplanade Theatres.jpg", "Singapore
Esplanade - Theatres by the Bay viewed from Marina Bay Sands 1.jpg"). Opening date, architects and sunshade count are
published (Wikipedia). No dome height is published that I found: the plan sizes (Concert Hall shell about 96 by 63 m,
on an axis at 73 degrees; Theatre shell about 108 by 64 m, at 157 degrees) are measured from the outlines; the shells'
tops at about 40 m, their lower edge at 9 m over a glazed foyer, the podium at 13 m (OpenStreetMap's figure) and the
roof-terrace drum at 17 m are estimated from the photographs, scaled against the shells' widths.
For each shell `along` runs with its long axis and `out` across it, from the shell's middle; the podium and the drum
are given in metres east and north of the pin.
"""
import math

# Concert Hall and Theatre: middle (lat, lon), axis bearing, length, width, height of the top.
SHELLS = [((1.289374, 103.855176), 73, 96.0, 63.0, 40.0),
          ((1.290217, 103.855552), 157, 106.0, 62.0, 40.0)]
SPRING = 9.0      # the shells' lower edge, over the glazed foyer
WIDEST = 14.0     # where the shells bulge out furthest

# OpenStreetMap's outlines, in metres east and north of the pin.
PODIUM = [(44.6, -46.1), (46.9, -46.4), (47.9, -25.9), (49.6, 6.7), (49.9, 10.9), (50.2, 17.3), (53.0, 17.6), (52.2, 25.4),
          (49.0, 36.1), (44.6, 42.8), (39.9, 47.8), (37.2, 49.9), (30.7, 55.0), (21.1, 59.1), (19.3, 55.7), (15.3, 57.2),
          (9.6, 59.3), (3.5, 59.2), (-1.4, 74.4), (-15.2, 69.8), (-6.7, 36.1), (-6.8, 29.7), (-8.8, 25.0), (-11.7, 22.0),
          (-20.7, 15.8), (-30.2, 11.7), (-41.4, 9.4), (-50.2, 10.6), (-56.4, 14.5), (-59.3, 19.6), (-78.4, 64.1),
          (-86.1, 56.9), (-93.9, 48.6), (-101.3, 37.0), (-105.8, 28.3), (-107.3, 24.3), (-111.2, 11.6), (-112.1, -4.7),
          (-64.2, 6.9), (-56.6, 7.0), (-51.2, 4.2), (-45.5, -3.3), (-41.4, -11.4), (-37.4, -24.3), (-37.3, -31.4),
          (-40.0, -39.3), (-44.4, -44.3), (-71.4, -54.6), (-69.8, -56.9), (-74.1, -60.0), (-68.4, -65.7), (-65.1, -62.3),
          (-61.1, -65.2), (-58.6, -66.4), (-55.5, -67.7), (-52.0, -68.8), (-48.6, -69.2), (-44.3, -69.1), (-41.1, -68.7),
          (-38.1, -68.1), (-34.9, -66.8), (-32.3, -65.6), (-30.4, -64.5), (-28.5, -63.2), (-24.8, -59.3), (-22.8, -57.1),
          (-21.2, -54.7), (-19.8, -51.7), (-18.6, -48.1), (-17.7, -44.7), (-17.2, -40.6), (-6.2, -41.3), (2.0, -31.8),
          (0.0, -30.6), (-1.2, -29.5), (-1.9, -28.4), (-2.6, -26.7), (-3.2, -25.1), (-3.6, -23.3), (-3.4, -21.1),
          (-3.1, -19.1), (-2.2, -16.9), (-1.5, -15.3), (-0.4, -14.1), (0.6, -13.1), (1.8, -12.3), (3.2, -11.4), (4.9, -10.7),
          (6.9, -10.2), (8.7, -10.2), (10.6, -10.5), (12.4, -10.9), (13.8, -11.4), (15.3, -12.4), (16.7, -13.7),
          (17.8, -15.0), (18.5, -16.0), (19.1, -17.1), (19.7, -18.7), (20.1, -21.2), (20.1, -22.6), (19.9, -24.1),
          (19.4, -26.4), (18.3, -28.1), (16.8, -30.4), (15.0, -31.9), (13.5, -32.7), (20.8, -44.2)]
CONCERT = [(-71.4, -54.6), (-83.5, -60.2), (-92.6, -64.3), (-95.6, -65.4), (-98.9, -66.2), (-103.5, -66.8), (-107.8, -66.8),
           (-111.2, -66.2), (-114.1, -65.4), (-118.3, -63.7), (-126.0, -56.2), (-130.3, -49.7), (-133.2, -37.7),
           (-132.7, -27.1), (-129.4, -18.7), (-123.0, -10.2), (-118.5, -7.9), (-112.1, -4.7), (-64.2, 6.9), (-56.6, 7.0),
           (-51.2, 4.2), (-45.5, -3.3), (-41.4, -11.4), (-37.4, -24.3), (-37.3, -31.4), (-40.0, -39.3), (-44.4, -44.3)]
THEATRE = [(-78.4, 64.1), (-82.0, 72.3), (-84.8, 78.5), (-84.9, 88.2), (-81.4, 96.9), (-77.2, 104.1), (-70.4, 111.6),
           (-62.4, 115.0), (-51.8, 116.9), (-42.5, 115.2), (-33.2, 110.0), (-26.6, 103.7), (-22.2, 93.5), (-15.2, 69.8),
           (-6.7, 36.1), (-6.8, 29.7), (-8.8, 25.0), (-11.7, 22.0), (-20.7, 15.8), (-30.2, 11.7), (-41.4, 9.4),
           (-50.2, 10.6), (-56.4, 14.5), (-59.3, 19.6)]


def loaf(s, a, b, n=40, e=3.0):
    """A rounded oblong, half-length a along and half-width b out, about the frame's middle."""
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        c, d = math.cos(t), math.sin(t)
        pts.append((a * math.copysign(abs(c) ** (2 / e), c), b * math.copysign(abs(d) ** (2 / e), d)))
    return s.ring(pts)


def draw(h):
    part = h.part
    lat, lon = h.pin
    k = math.cos(math.radians(lat)) * 111320
    def ll(ring):
        r = [[round(lon + e / k, 6), round(lat + n / 111320, 6)] for e, n in ring]
        return r + [r[0]]
    p = []
    # The podium: foyers, studios and the mall round the plaza, with the round court cut out on the waterfront side.
    p.append(part(ll(PODIUM), 0, 13.0))
    # The roof-terrace drum beside the plaza.
    t = h.site(0, lat + 15 / 111320, lon + 11 / k)
    p.append(part(t.circle(0, 0, 16.0), 13.0, 17.0))
    # The two shells: a glazed foyer under each, then the sunshade skin, bulging out a little above its lower edge and
    # closing over in a long rounded top.
    for (c, bearing, length, width, top) in SHELLS:
        s = h.site(bearing, c[0], c[1])
        a, b = length / 2, width / 2
        p.append(part(loaf(s, a - 3.5, b - 3.5), 0, SPRING))
        p.append(part(loaf(s, a - 1.2, b - 1.2), SPRING, 11.0))
        p.append(part(loaf(s, a, b), 11.0, 17.0))
        z, steps = 17.0, 7
        cap = top - 4.0
        for i in range(steps):
            z1 = 17.0 + (cap - 17.0) * (i + 1) / steps
            q = ((z + z1) / 2 - WIDEST) / (top - WIDEST)
            d = b * (1 - (1 - q ** 2.0) ** (1 / 2.0))
            p.append(part(loaf(s, a - 0.85 * d, b - d), z, z1))
            z = z1
        q = (cap - WIDEST) / (top - WIDEST)
        d = b * (1 - (1 - q ** 2.0) ** (1 / 2.0))
        p.append(part(loaf(s, a - 0.85 * d, b - d), cap, top, top - cap, 'dome'))
    # The mark: the two shells side by side over the podium, as seen across the bay.
    mark = ['...........',
            '.###...###.',
            '#####.#####',
            '#####.#####',
            '###########',
            '.#.#.#.#.#.',
            '###########']
    # Seen from Marina Bay, the camera looking north-northwest: the Concert Hall on the left by the water, the Theatre on
    # the right behind the plaza.
    return {'o': [ll(PODIUM), ll(CONCERT), ll(THEATRE)], 'p': p, 'v': 340, 'g': mark}
