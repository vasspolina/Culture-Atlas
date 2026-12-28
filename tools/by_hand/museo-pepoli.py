"""Museo Regionale Agostino Pepoli, Via Conte Agostino Pepoli 180, Trapani: the former Carmelite convent beside the sanctuary of the Annunziata,
begun in the 13th century and rebuilt and enlarged until the 18th (artsupp and the region's pages); the museum was founded in 1906. A cloister of two
open storeys, a taller hall range east of it, a pavilion to the south, and two long ranges round a second court.

Measured: plan and eaves from the Sicilian region's 1:10,000 map (a height for each corner) less its 2 m terrain model, checked on OpenStreetMap, which
agrees within about 2 m, and on the region's 20 cm aerial of 2019: cloister roof 12.3 m, outer ranges 12.7 to 13.
Worked out from one oblique air photograph, whose camera was found from eight corners of the plan (within about 1 m): eaves and ridge of the hall range
(14.3 and 16.6 m), top of the pavilion (16.5), ridge of the east range (14.8), upper floor of the cloister (7.4).
Estimated: number of arches (counted in photographs only on the east side), ridge of the south range, the low buildings of the second court.
Left out: the sanctuary, its domed chapels and the flat-roofed rooms on the street east of them. No source read says who uses the east range today;
OpenStreetMap maps it as the museum.

`along` runs east-south-east with the cloister (bearing 98.7), `out` runs south, away from the church.
"""
import math


def draw(h):
    B = 98.7
    s = h.site(B, 38.0189, 12.5424)
    r, b, part = s.ring, s.box, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts), max(p[2] for p in pts)
        q = part(r([p[:2] for p in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    # cloister: two open galleries on columns round the garden
    inner = [(-49.9, 1.9), (-18.8, -2.8), (-19.6, 28.2), (-49.9, 33.2)]
    outer = [(-54.0, -1.4), (-14.5, -7.2), (-15.2, 32.0), (-54.0, 37.6)]
    p = []
    for i in range(4):
        j = (i + 1) % 4
        q = r([outer[i], outer[j], inner[j], inner[i]])
        p += [part(q, 6.4, 7.4), part(q, 11.2, 12.3)]
        for n in range(10):
            t = n / 10
            a, o = (inner[i][k] + (inner[j][k] - inner[i][k]) * t for k in (0, 1))
            p.append(part(s.circle(a + (-0.35 if a < -34 else 0.35), o + (-0.35 if o < 15 else 0.35), 0.3, 6), 0, 11.2))
    p += [part(b(-54.7, -54.0, -1.6, 22.4), 0, 12.3), part(r([(-54.0, -1.4), (-14.5, -7.2), (-14.5, -7.7), (-54.0, -1.9)]), 0, 12.3),
          # ranges south and south-west of it, with the long skylight
          part(r([(-59.7, 22.5), (-54.0, 22.4), (-54.0, 37.6), (-15.2, 32.0), (-15.2, 39.9), (-20.0, 40.4), (-59.3, 44.2)]), 0, 12.7),
          part(r([(-51.5, 38.8), (-19.5, 35.8), (-19.4, 39.0), (-51.3, 42.0)]), 12.7, 14.1, 1.4, 'gabled')]
    # hall range
    n, w = (2.6, -5.9), 14.3
    p += [part(r([(-14.5, -7.2), (-8.5, -6.7), (-8.5, 39.0), (-15.2, 39.0)]), 0, w), part(r([(-8.5, -6.7), n, (2.6, 27.5), (-3.0, 38.8), (-8.5, 39.0)]), 0, 12.4),
          face((-14.5, -7.2, w), (-15.2, 39.0, w), (-8.8, 35.0, 16.6), (-8.5, -1.0, 16.6)),
          face((-14.5, -7.2, w), (*n, 12.4), (-8.5, -1.0, 16.6)),
          face((*n, 12.4), (2.6, 33.0, 12.4), (-8.8, 35.0, 16.6), (-8.5, -1.0, 16.6)),
          face((-15.2, 39.0, w), (-3.0, 38.8, 12.4), (-8.8, 35.0, 16.6))]
    # pavilion and the small block beside it
    p += [part(r([(-20.4, 39.6), (-3.4, 38.8), (-3.3, 49.6), (-20.2, 50.0)]), 0, 16.5, 3.8, 'hipped'),
          part(b(-3.3, 3.9, 37.0, 46.4), 0, 14.7, 1.8, 'hipped')]
    # south range of the second court: gabled gallery between two lower strips
    p += [part(b(-3.0, 38.0, 27.5, 34.8), 0, 13.2),
          face((-3.0, 34.8, 13.2), (38.0, 34.8, 13.2), (41.0, 31.2, 15.4), (-6.0, 31.2, 15.4)),
          face((-3.0, 27.5, 13.2), (38.0, 27.5, 13.2), (41.0, 31.2, 15.4), (-6.0, 31.2, 15.4)),
          part(b(3.0, 38.0, 34.8, 38.4), 0, 12.9),
          face((-0.5, 21.9, 11.0), (29.5, 21.9, 11.0), (29.5, 27.5, 12.6), (-0.5, 27.5, 12.6)), part(b(-0.5, 29.5, 21.9, 27.5), 0, 11.0)]
    # east range along the street, and the lower rooms on its court side
    p += [part(r([(27.3, -36.0), (37.6, -36.0), (49.8, 38.4), (37.4, 38.6), (36.4, 21.0)]), 0, 13.0),
          face((27.3, -36.0, 13.0), (37.0, 25.0, 13.0), (41.0, 31.2, 14.8), (31.0, -36.0, 14.8)),
          face((36.0, -36.0, 13.0), (48.0, 38.4, 13.0), (41.0, 31.2, 14.8), (31.0, -36.0, 14.8)),
          face((37.4, 38.6, 13.0), (48.0, 38.4, 13.0), (41.0, 31.2, 14.8)),
          part(r([(23.6, -14.0), (30.9, -14.0), (36.4, 21.0), (36.6, 27.5), (29.5, 27.5), (28.6, 21.9)]), 0, 10.2),
          part(b(2.6, 12.4, 10.5, 20.0), 0, 6.3), part(b(2.6, 8.4, -5.0, 9.4), 0, 6.3)]
    mark = ['...........',
            '...........',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...........']
    o = [(-54.7, -1.8), (-14.5, -7.7), n, (8.4, -5.0), (8.4, 9.4), (12.4, 10.5), (12.4, 21.9), (28.6, 21.9), (23.6, -14.0), (30.9, -14.0),
         (27.3, -36.0), (37.6, -36.0), (49.8, 38.4), (3.9, 38.4), (3.9, 46.4), (-3.3, 46.4), (-3.3, 49.6), (-20.2, 50.0), (-20.2, 40.4), (-59.3, 44.2),
         (-59.7, 22.5), (-54.7, 22.4)]
    # From the entrance side in the west, a little south of the church.
    return {'o': [r(o)], 'p': p, 'v': 64, 'g': mark}
