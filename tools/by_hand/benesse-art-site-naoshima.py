"""Benesse House Museum, Naoshima (Tadao Ando, 1988-1992; opened 1992), the building of Benesse Art Site Naoshima.

The record stands for the whole art site; OpenStreetMap tags this building (way 1357191882, wikidata Q11337011, the
art site's own item) as its museum, so it is the one drawn. The Chichu Art Museum and the Benesse House Oval, which
belong to the same site, are not part of it (Chichu has its own file, chichu-art-museum.py; the Oval stands 140 m
north-east up the hill and is not drawn here).

The museum is set into the hillside above the south coast, hotel rooms over the galleries. What shows:
- the long wing, running nearly north-south, its west front glazed on two storeys between thick concrete end walls
  and seen from the sea (the famous view); a solid end block closes its south end;
- the cylindrical gallery, sunk in the hill east of the wing's south end, its rim standing a little above the paved
  terrace round it, a small glass pyramid of skylight at its centre;
- the walled terrace west of the wing's foot (curved floor, tall walls with small square openings);
- the sunken square court at the end of the lawn-roofed gallery that runs south-west from the cylinder.
The buried galleries are not drawn as volumes; the outline `o` is the ground they lie under.

Sources: the Japanese government orthophoto (GSI seamlessphoto, zoom 18) for the place, size and turn of every part;
photographs on Wikimedia Commons ("Benesse Art House (6900628038).jpg", the museum and the Oval seen from the sea to
the west; "150505 Benesse House Museum ..." for the terrace walls). Published: the date and the architect only; one
source gives one floor below ground and three above. Measured from the orthophoto: the wing (40.5 by 11 m, turned 7
degrees east of north), the cylinder (20.5 m across), the square court (8 m). Estimated from the sea photograph's
proportions: the wing's height (10.5 m on its downhill face; the end block 11.5 m), the cylinder rim (3 m) and the
pyramid (3.6 m wide, top at 6.5 m), the terrace walls (4 m) and the court parapets (1.1 m). The hill falls to the west
and south; the drawing stands everything on one ground, so heights are those of the downhill faces.

Positions are metres east (e) and north (n) of a point at 34.4453 N, 133.9906 E, just west of the wing's foot. The
record's pin (34.457, 133.986) is rounded and lies about 1.35 km north-north-west, in the hills; it is not used.
OpenStreetMap's footprint (from MLIT's 2006 public-facility data) misses the cylinder's east half and is not used.
"""
import math

LAT, LON = 34.4453, 133.9906


def draw(h):
    s = h.site(0, LAT, LON)            # along = north, out = east
    part = h.part

    def P(e, n):
        return s.at(n, e)

    def ring(pts):
        r = [P(e, n) for e, n in pts]
        return r + [r[0]]

    def band(e0, n0, e1, n1, width):
        L = math.hypot(e1 - e0, n1 - n0)
        ue, un = (e1 - e0) / L, (n1 - n0) / L
        we, wn = un * width / 2, -ue * width / 2
        return [(e0 - we, n0 - wn), (e1 - we, n1 - wn), (e1 + we, n1 + wn), (e0 + we, n0 + wn)]

    def square(ce, cn, side, az):
        d = side / math.sqrt(2)
        return [(ce + d * math.sin(math.radians(az + 45 + 90 * i)), cn + d * math.cos(math.radians(az + 45 + 90 * i)))
                for i in range(4)]

    def walls(pts, t, top):
        ce = sum(p[0] for p in pts) / len(pts)
        cn = sum(p[1] for p in pts) / len(pts)
        out = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            ne, nn = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
            if ne * (ce - mid[0]) + nn * (cn - mid[1]) < 0:
                ne, nn = -ne, -nn
            q = [a, b, (b[0] + ne * t, b[1] + nn * t), (a[0] + ne * t, a[1] + nn * t)]
            out.append(part(ring(q), 0, top))
        return out

    p = []
    # the long wing: axis from its south end (3.85, -8.3) to its north end (8.75, 32.1), 11 m wide
    s0, s1 = (3.85, -8.3), (8.75, 32.1)
    L = math.hypot(s1[0] - s0[0], s1[1] - s0[1])
    ue, un = (s1[0] - s0[0]) / L, (s1[1] - s0[1]) / L

    def on(t):
        return (s0[0] + ue * t, s0[1] + un * t)

    end = on(9.0)
    p.append(part(ring(band(*end, *s1, 11.0)), 0, 10.5))                  # glazed rooms, two storeys over the base
    p.append(part(ring(band(*s0, *end, 11.6)), 0, 11.5))                  # solid south end block
    # the thick frame of the west front: roof slab edge and north end wall
    p.append(part(ring(band(*on(L - 1.2), *s1, 11.6)), 0, 11.0))

    # the cylinder, its rim above the terrace, and the glass pyramid at its centre
    ce, cn = 21.1, -6.6
    p.append(part(s.circle(cn, ce, 10.3, 48), 0, 3.0))
    p.append(part(ring(square(ce, cn, 3.6, 7)), 3.0, 6.5, 3.5, 'pyramidal'))

    # the walled terrace west of the wing's foot
    p.append(part(ring(band(-12.9, 2.0, -21.8, -9.4, 0.6)), 0, 4.0))
    p.append(part(ring(band(-12.9, 2.0, -6.0, -2.5, 0.6)), 0, 4.0))

    # the sunken square court at the end of the buried gallery
    court = square(-22.2, -46.0, 8.0, 40)
    p += walls(court, 0.3, 1.1)

    o = ring([(3.3, 32.8), (14.2, 31.5), (12.5, 14.0), (23.5, 12.8), (42.3, -4.4), (34.4, -16.3),
              (-15.5, -51.5), (-22.2, -57.3), (-28.0, -46.5), (-24.7, -13.3), (-21.8, -9.4), (-12.9, 2.0),
              (-6.0, -2.5), (-1.9, -7.2)])

    g = ['...........',
         '...........',
         '.........#.',
         '........###',
         '#######....',
         '#.#.#.##...',
         '#######....',
         '#.#.#.#####',
         '###########']
    return {'o': [o], 'p': p, 'v': 80, 'g': g}
