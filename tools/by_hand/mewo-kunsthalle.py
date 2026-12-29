"""MEWO Kunsthalle, Bahnhofstraße 1, Memmingen: the former Royal Bavarian post office beside the station, a free-standing block of red
brick and stone with a hipped metal roof round a glazed court, and a glass lean-to on its south side. A post office of 1901
(museen-in-bayern.de); a house for art since December 2005, on three floors round the covered court (mewo-kunsthalle.de).

Measured: plan and roof planes, Bavaria's open LoD2 building model; heights checked on the state's 0.2 m surface model less its
terrain model: cornice 11 m, foot of the glass roof 12.9 rising to 14.7, lean-to 5.5 falling to 4.5.
Seen: the west, south and north sides (Panoramax street photographs) and the roof from above (state aerial).
Estimated: the entrance steps. The small raised blocks on the cornice at the west corners are left out.

`along` runs east, from the street to the railway, `out` runs south.
"""
import math


def draw(h):
    B, G = 90, 1.5     # G: the ground beside it on the model's scale
    s = h.site(B, 47.98651, 10.186626)
    r, part = s.ring, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height above sea level less the state model's zero)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts) - G, max(p[2] for p in pts) - G
        q = part(r([p[:2] for p in pts]), round(lo, 1), round(hi, 1), round(round(hi, 1) - round(lo, 1), 1), "skillion")
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    NW, NE, SE, SW = (-9.4, -16.3), (12.8, -15.5), (11.6, 15.7), (-10.5, 14.9)
    a, b, c, d = (-4.0, -8.0), (3.8, -7.8), (3.3, 6.6), (-4.5, 6.3)     # the glazed court
    E, F, L, T = 12.5, 14.4, 15.3, 16.2     # cornice, top of the metal roof, eaves and ridge of the glass
    n, m = (-0.2, -4.0, T), (-0.5, 2.6, T)
    p = [part(r([NW, NE, SE, SW]), 0, E - G),
         face(NW + (E,), NE + (E,), b + (F,), a + (F,)),
         face(NE + (E,), SE + (E,), c + (F,), b + (F,)),
         face(SE + (E,), SW + (E,), d + (F,), c + (F,)),
         face(SW + (E,), NW + (E,), a + (F,), d + (F,)),
         part(r([a, b, c, d]), E - G, L - G),
         face(a + (L,), b + (L,), n), face(b + (L,), c + (L,), m, n), face(c + (L,), d + (L,), m), face(d + (L,), a + (L,), n, m),
         # glass lean-to on the south
         part(r([(-4.4, 15.1), (5.6, 15.5), (5.5, 18.7), (-4.6, 18.3)]), 0, 4.5),
         face((-4.4, 15.1, 7.0), (5.6, 15.5, 7.0), (5.5, 18.7, 6.0), (-4.6, 18.3, 6.0))]
    # entrance steps, half round
    for R, z in ((3.4, 0.4), (2.8, 0.8), (2.2, 1.2)):
        p.append(part(r([(-9.95 - R * math.sin(math.pi * k / 10), -0.7 - R * math.cos(math.pi * k / 10)) for k in range(11)]), 0, z))
    mark = ['....###....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The street front from the south-west, with the glass lean-to.
    return {'o': [r([NW, NE, SE, (5.6, 15.5), (5.5, 18.7), (-4.6, 18.3), (-4.4, 15.1), SW])], 'p': p, 'v': 55, 'g': mark}
