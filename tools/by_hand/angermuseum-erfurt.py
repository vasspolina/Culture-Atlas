"""Angermuseum, Anger 18, Erfurt: the baroque weigh and packing house of the Mainz electors (1711, OpenStreetMap: Maximilian von Welsch) at
the corner of Anger and Bahnhofstrasse: three tall storeys under a steep red roof hipped at both ends, a gabled bay in the middle of the
front, a small stone gateway to its right, and two wings and a low rear building round a court; the wing on the side street carries a
dark slatted storey added on its old walls.

Measured: plans and ridges (main roof 26.3 m, side-street wing 14.6, tiled court wing 7.6 to 11.8, gateway 6, rear building 9.5), Thuringia's open LoD2
building model as served by basemap.de, laid over the state's 20 cm aerial; it agrees to about 0.5 m.
Worked out from a frontal photograph (tur4all.com), within about 0.7 m: main cornice 17.6 m, break of the roof 23.2, gable of the bay 23 to 26.3.
Estimated: the line between old wall and slatted storey (8.8 m); depth of the gateway. The model's tall block behind the gateway is
not on the aerial and is left out. Dormers, chimneys, balustrade figures and the balcony are left out. Court side seen only from above.

`along` runs south-west with the front on Anger (bearing 222.3), `out` runs to the street.
"""
import math


def draw(h):
    B = 222.3
    s = h.site(B, 50.97573, 11.03424)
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

    C, K, R = 17.6, 23.2, 26.3          # cornice, break of the roof, ridge
    main = [(-24.7, 8.3), (20.1, 8.2), (22.7, -8.3), (-19.8, -7.9)]
    brk = [(-19.4, 4.2), (16.9, 4.1), (18.2, -4.3), (-17.0, -4.0)]
    ends = [(-13.8, 0.1), (13.8, -0.1)]
    p = [part(r(main), 0, C)]
    for i in range(4):
        j = (i + 1) % 4
        p.append(face((*main[i], C), (*main[j], C), (*brk[j], K), (*brk[i], K)))
    p.append(part(r(brk), C, K))
    a, z = (*ends[0], R), (*ends[1], R)
    m = [(*q, K) for q in brk]
    p += [face(m[0], m[1], z, a), face(m[1], m[2], z), face(m[2], m[3], a, z), face(m[3], m[0], a)]
    # the front's middle, a little forward under a parapet, and the gabled bay
    p += [part(b(-12.2, 7.4, 7.9, 8.6), 0, 18.7),
          part(b(-6.9, 1.1, 2.0, 9.1), 0, 23.0),
          face((-7.3, 9.4, 23.0), (-2.9, 9.4, R), (-2.9, 0.4, R), (-7.3, 0.4, 23.0)),
          face((1.5, 9.4, 23.0), (-2.9, 9.4, R), (-2.9, 0.4, R), (1.5, 0.4, 23.0))]
    # the gateway beside it
    p += [part(r([(20.1, 8.3), (26.9, 8.8), (27.6, 0.0), (21.4, -0.3)]), 0, 6.0),
          part(r([(20.1, 8.3), (26.9, 8.8), (26.95, 8.3), (20.2, 7.8)]), 6.0, 7.0)]
    # the wing on the side street, with its slatted upper storey
    wing = [(-19.8, -7.9), (-10.5, -7.9), (-2.2, -35.7), (-10.8, -38.3)]
    p += [part(r(wing), 0, 8.8), part(r([(-19.5, -7.9), (-10.5, -7.9), (-2.2, -35.7), (-10.5, -38.2)]), 8.8, 14.6)]
    # the tiled wing across the court and the low rear building
    w = [(15.5, -8.3), (22.7, -8.4), (24.9, -24.2), (18.0, -25.0)]
    p += [part(r(w), 0, 7.6),
          face((*w[0], 7.6), (19.1, -8.3, 11.8), (21.6, -23.4, 11.8), (*w[3], 7.6)),
          face((*w[1], 7.6), (19.1, -8.3, 11.8), (21.6, -23.4, 11.8), (*w[2], 7.6)),
          face((*w[2], 7.6), (*w[3], 7.6), (21.6, -23.4, 11.8)),
          part(r([(-4.6, -27.3), (29.3, -24.2), (30.0, -30.5), (17.5, -32.2), (4.2, -34.6), (-2.2, -35.7)]), 0, 9.5)]
    mark = ['.....#.....',
            '..#######..',
            '.####.####.',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    o = r([(-24.7, 8.3), (20.1, 8.3), (26.9, 8.8), (27.6, 0.0), (21.4, -0.3), (22.7, -8.4), (24.9, -24.5), (29.3, -24.2), (30.0, -30.5),
           (17.5, -32.2), (4.2, -34.6), (-2.2, -35.7), (-10.8, -38.3), (-19.8, -7.9)])
    # From Anger, with the side street on the left.
    return {'o': [o], 'p': p, 'v': 165, 'g': mark}
