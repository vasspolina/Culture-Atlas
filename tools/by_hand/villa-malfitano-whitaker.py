"""Villa Malfitano Whitaker, Via Dante, Palermo: the Whitakers' villa of 1886 to 1889 by Ignazio Greco (dates and architect as given by the province's
tourist office and Wikipedia), a U of three storeys round a glazed hall, with a columned porch on the garden side, a deeper columned carriage porch
between the two wings behind, and a low iron and glass winter garden along the south end.

Measured: plan and cornice height (15 m, carriage porch terrace 8.4 m) from the Sicilian region's 1:10,000 map, which gives a height to each corner,
less its 2 m terrain model; roof lines, winter garden and glazed hall from the region's 20 cm aerial of 2019, moved back by its lean (about 2 m).
From photographs, within about 0.5 m: the garden porch (balustrade 7.7 m, slab from 6.2 m), its plinth and steps, the columns.
Estimated: the rise of the low tiled roofs (1.8 m), the winter garden (5.5 m), the skylight and the stair block on the roof terrace.

`along` runs towards the garden front (bearing 72.7), `out` runs to the south end.
"""
import math


def draw(h):
    B = 72.7
    s = h.site(B, 38.1233, 13.3414)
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

    E, R = 15.0, 16.8
    W, F, N, S = -15.2, 11.7, -26.6, 13.8       # rear ends of the wings, garden front, north and south ends
    # walls: garden block, two wings, the middle behind the carriage porch
    p = [part(b(3.2, F, N, S), 0, E), part(b(W, 3.2, N, -14.6), 0, E), part(b(W, 3.2, 2.0, S), 0, E), part(b(-10.9, 3.2, -14.6, 2.0), 0, E)]
    # tiled roofs, set in behind the cornice: the garden slope and the two wings, hipped at their ends
    f, w, n, t = F - 0.8, W + 0.6, N + 0.8, S - 0.8
    ns, ss = -20.7, 7.4                         # ridges of the north and south wing
    p += [face((f, n, E), (f, t, E), (3.2, ss, R), (3.2, ns, R)),
          face((f, t, E), (3.2, ss, R), (-8.5, ss, R), (w, t, E)),
          face((w, t, E), (-8.5, ss, R), (w, 2.6, E)),
          face((w, 2.6, E), (-8.5, ss, R), (-0.8, ss, R), (-0.8, 2.6, E)),
          face((f, n, E), (3.2, ns, R), (-8.5, ns, R), (w, n, E)),
          face((w, n, E), (-8.5, ns, R), (w, -15.2, E)),
          face((w, -15.2, E), (-8.5, ns, R), (-7.6, ns, R), (-7.6, -15.2, E))]
    # roof terrace: skylight of the hall, stair block
    p += [part(b(-7.2, -0.7, -11.0, -2.0), E, 16.0, 0.8, 'hipped'), part(b(-4.0, -0.7, -19.6, -15.6), E, 17.4)]

    # garden porch: plinth, steps, four columns, balcony
    p += [part(b(F, 15.0, -11.7, 1.9), 0, 1.3), part(b(F, 15.0, -11.7, 1.9), 6.2, 7.7)]
    p += [part(b(15.0, 15.0 + 0.9 * i, -7.9, -1.9), 0, 1.3 - 0.33 * (i - 1)) for i in (1, 2, 3)]
    p += [part(s.circle(14.5, o, 0.4, 10), 1.3, 6.2) for o in (-11.1, -7.1, -2.7, 1.3)]
    # carriage porch
    p += [part(b(-19.4, -10.9, -10.8, -1.5), 0, 0.6), part(b(-19.4, -10.9, -10.8, -1.5), 6.5, 8.4)]
    p += [part(s.circle(a, o, 0.45, 10), 0.6, 6.5) for a in (-18.8, -15.4) for o in (-10.2, -7.6, -4.7, -2.1)]
    # winter garden
    p += [part(r([(-13.6, S), (10.2, S), (10.2, 16.2), (8.6, 17.7), (-12.0, 17.7), (-13.6, 16.2)]), 0, 5.5, 1.0, 'skillion')]
    p[-1][5] = round(B + 90) % 360

    mark = ['...........',
            '....###....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '....###....',
            '...........']
    o = [(W, N), (F, N), (F, -11.7), (15.0, -11.7), (15.0, 1.9), (F, 1.9), (F, S), (10.2, S), (10.2, 16.2), (8.6, 17.7), (-12.0, 17.7), (-13.6, 16.2),
         (-13.6, S), (W, S), (W, 2.0), (-10.9, 2.0), (-10.9, -1.5), (-19.4, -1.5), (-19.4, -10.8), (-10.9, -10.8), (-10.9, -14.6), (W, -14.6)]
    # The garden front, square on but for a few degrees so that the winter garden shows.
    return {'o': [r(o)], 'p': p, 'v': 262, 'g': mark}
