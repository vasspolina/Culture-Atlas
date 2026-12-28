"""Kunsthaus Apolda Avantgarde, Bahnhofstrasse 42, Apolda: a light plastered villa in the Italian manner on a slope above the street: two storeys
on a stone base under a low hipped roof with a wide cornice, and in the middle of the front a taller bay under a flat pediment.

Measured: plan and eaves (11.5 m), Thuringia's open LoD2 building model as served by basemap.de, which agrees with the state's 20 cm aerial
to about 0.3 m; hips, valley and bay are placed from the aerial.
Worked out from a frontal photograph (outdooractive.com) and one from the air (julietravels.de), within about 0.6 m: ridge 13.3 m, eaves of
the bay 13.9, top of its pediment 15.2 (the model has one plain gable of 13.8 m instead).
Estimated: overhang of the cornices, roof of the shallow projection at the back; the back was seen only from above. The ground falls to
the street; the drawing stands on one level. Chimney, steps and garden wall are left out.

`along` runs south-west with the front on Bahnhofstrasse (bearing 215.7), `out` runs to the street.
"""
import math


def draw(h):
    B = 215.7
    s = h.site(B, 51.02716, 11.52027)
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

    C, E, R = 11.0, 11.5, 13.3          # under the cornice, eaves, ridge
    walls = [(-9.7, 6.7), (9.0, 6.7), (9.0, -7.6), (2.6, -7.6), (2.6, -6.7), (-9.7, -6.7)]
    eaves = [(-10.2, 7.2), (9.5, 7.2), (9.5, -8.1), (2.1, -8.1), (2.1, -7.2), (-10.2, -7.2)]
    p = [part(r(walls), 0, C), part(r(eaves), C, E)]
    x, y = (-3.2, 0.0, R), (3.0, 0.0, R)
    p += [face((-10.2, 7.2, E), (9.5, 7.2, E), y, x),
          face((-10.2, -7.2, E), (9.5, -7.2, E), y, x),
          face((-10.2, 7.2, E), (-10.2, -7.2, E), x),
          face((9.5, 7.2, E), (9.5, -7.2, E), y),
          face((2.1, -8.1, E), (9.5, -8.1, E), (5.8, -4.4, 12.4)),
          face((2.1, -8.1, E), (2.1, -7.2, E), (5.8, -4.4, 12.4))]
    # the taller bay with its pediment
    p += [part(b(-3.7, 3.8, 0.0, 7.2), 0, 13.4),
          part(b(-4.1, 4.2, -0.2, 7.7), 13.4, 13.9),
          face((-4.1, 7.7, 13.9), (0.05, 7.7, 15.2), (0.05, -0.2, 15.2), (-4.1, -0.2, 13.9)),
          face((4.2, 7.7, 13.9), (0.05, 7.7, 15.2), (0.05, -0.2, 15.2), (4.2, -0.2, 13.9))]
    mark = ['....###....',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '#.#######.#',
            '#.##...##.#',
            '#.##...##.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########']
    # From the street, the entrance path on the left.
    return {'o': [r(walls[:1] + [(-3.7, 6.7), (-3.7, 7.2), (3.8, 7.2), (3.8, 6.7)] + walls[1:])], 'p': p, 'v': 150, 'g': mark}
