"""Museo Antropológico y de Arte Contemporáneo (MAAC), Malecón Simón Bolívar, Guayaquil (opened 30 July 2003, Malecón 2000;
called Centro Cultural Libertador Simón Bolívar from 2009 to 2018). No architect is named in the sources found.

The MAAC is a complex at the north end of the Malecón 2000, below Las Peñas, and the record stands for all of it: a long
stone-clad gallery building running north-south with a reflecting pool along its west side, a curved building on the
river to its east (the one OpenStreetMap names "MAAC"), and between them the stepped open-air amphitheatre under a white
tensile canopy. Both building outlines are OpenStreetMap's (ways 1055019878 and 1055019879) and match Esri World Imagery
closely. Sources: that imagery (z19), and Wikimedia Commons photographs: "Museo Antropologico y de Arte Contemporaneo.jpg"
(a tall cube lettered MAAC, from the east), "Museo Antropologico y de Arte Contemporaneo (entrada).jpg" (from the pool:
a two-storey base between two taller cubes), "Centro Cultural Libertador Simón Bolívar.JPG" and "... de Guayaquil.jpg"
(a cube beside the amphitheatre steps) and "Guayaqil MuseoAntropologicoydeArteContemporaneo.JPG" (the east side and its
entrance canopy). Published: a built area of 13,526 m2 (Primicias), two to three floors. Estimated from the photographs:
the cubes 18 m, the base between them 9.5 m, the curved building 12 m with its glazed west band at 9 m, the canopy
14 m at its peak. The cubes' places along the building are read from their roofs in the imagery.
`along` runs north from the pin, `out` runs east.
"""


def clip(pts, a, b):
    """The part of a polygon (along, out pairs) on the left of the line from a to b."""
    def side(p):
        return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
    out = []
    for i, p in enumerate(pts):
        q = pts[(i + 1) % len(pts)]
        sp, sq = side(p), side(q)
        if sp >= 0:
            out.append(p)
        if (sp >= 0) != (sq >= 0):
            t = sp / (sp - sq)
            out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out


def draw(h):
    s = h.site(0)
    part = h.part
    p = []
    # The gallery building: OpenStreetMap's outline, 18 m wide and 95 m long; a two-storey base over its whole length.
    w0, w1 = -54.5, -36.5
    long_ring = [(18.2, -54.5), (-76.8, -54.2), (-76.8, -45.7), (-76.7, -36.4), (18.2, -36.7), (18.2, -48.4)]
    p.append(part(s.ring(long_ring), 0, 9.5))
    # Three tall stone cubes stand on it, at the north end, in the middle and towards the south end.
    for a0, a1 in ((-0.5, 16.0), (-37.5, -21.9), (-71.6, -56.6)):
        p.append(part(s.box(a0, a1, w0, w1), 0, 18.0))
    # The curved building on the river: a straight west side facing the amphitheatre, a round east end.
    curved = [(20.8, -24.5), (-32.3, -9.8), (-23.6, 16.7), (-19.1, 15.4), (-14.6, 21.3), (-7.8, 24.6), (0.3, 26.0),
              (9.7, 24.6), (14.1, 22.4), (18.7, 18.3), (22.9, 12.7), (25.6, 4.5), (26.9, -2.3)]
    # The west side runs from (20.8, -24.5) to (-32.3, -9.8); a line 10 m inside it splits off the lower glazed band.
    import math
    da, do = -32.3 - 20.8, -9.8 + 24.5
    n = math.hypot(da, do)
    na, no = -do / n, da / n          # square to the west side, pointing into the building (east)
    if na * 0 + no < 0:
        na, no = -na, -no
    a, b = (20.8 + 10 * na, -24.5 + 10 * no), (-32.3 + 10 * na, -9.8 + 10 * no)
    def area(q):
        return abs(sum(q[i][0] * q[i - 1][1] - q[i - 1][0] * q[i][1] for i in range(len(q)))) / 2
    body, band = sorted((clip(curved, a, b), clip(curved, b, a)), key=area, reverse=True)
    p.append(part(s.ring(body), 0, 12.0))
    p.append(part(s.ring(band), 0, 9.0))
    # Between the two buildings, the amphitheatre: wide steps that climb north-north-east from the stage, their treads
    # the diagonal stripes of the imagery, to the upper plaza at about 4.8 m.
    tiers = [(18.2, -36.5), (20.8, -26.0), (-32.3, -11.0), (-50.0, -6.0), (-70.0, -25.0), (-76.7, -36.4)]
    ca, co = math.cos(math.radians(34)), math.sin(math.radians(34))
    lo, hi, k = -84.0, 3.0, 8

    def cut(q, d):
        # the part of q where (along, out) . (ca, co) >= d, as a half-plane clip
        return clip(q, (d * ca - co * 100, d * co + ca * 100), (d * ca + co * 100, d * co - ca * 100))
    for i in range(k):
        d = lo + (hi - lo) * i / k
        band_i = cut(tiers, d)
        if len(band_i) >= 3 and area(band_i) > 1:
            p.append(part(s.ring(band_i), 0, round(0.6 * (i + 1), 2)))
    # The canopy over the amphitheatre's stage, a white tent on masts by the river.
    p.append(part(s.ring([(-73 + 17 * math.cos(math.radians(d)), -7 + 17 * math.sin(math.radians(d)))
                          for d in range(18, 378, 72)]), 4.0, 14.0, 10.0, 'pyramidal'))
    o = [s.ring(long_ring), s.ring(curved)]
    # Its mark: the gallery building's three cubes over the long base, as seen from the pool.
    mark = ['###.###.###',
            '###.###.###',
            '###.###.###',
            '###########',
            '###########',
            '###########']
    # Seen from the plaza and pool to the west, looking east-south-east, with the curved building behind on the left.
    return {'o': o, 'p': p, 'v': 110, 'g': mark}
