"""Mönchehaus Museum Goslar, Mönchestrasse 1 at the corner of Jakobistrasse: a tall half-timbered merchant-farmer's house of 1528 (tourist board and
OpenStreetMap) with its gable to the street under a half-hipped slate roof, a lower tiled wing behind it, and a large barn at the end of the yard.

Measured: plan, Lower Saxony's open LoD2 building model, which joins house, wing and barn as one building, checked on the state's 20 cm aerial; roof
planes, heights above the street at the gable, the state's open 1 m surface model (house: eaves 9.3 m, ridge 18.2; wing 6.6 and 12.2; barn 6.9 and
17.1).
Worked out from photographs of the gable, within about 0.5 m: the floors that jut out over the street (from about 6 m and 9.3 m) and the foot of the
half-hip (12.6 m).
Estimated: the low glazed entrance between wing and barn, seen in one photograph (the model has a wrong high block there, trees in the survey).
That the barn belongs to the museum rests on the state's model, OpenStreetMap's museum area and the museum's sign and door beside it.
The two houses across the garden (Mönchestrasse 1 too) are left out: no photograph of them from the street was found. Dormers are left out.

`along` runs north-east to the gable (bearing 47), `out` runs to Jakobistrasse.
"""
import math


def draw(h):
    B = 47
    s = h.site(B, 51.9071, 10.4243)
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

    E, H, R = 9.3, 12.6, 18.2
    p = [part(r([(-6.4, -1.4), (7.1, 0.0), (4.7, 11.4), (-8.4, 11.8)]), 0, 6.0),
         part(r([(-6.4, -1.6), (7.6, -0.2), (5.2, 11.9), (-8.4, 12.1)]), 6.0, E)]
    # the roof of the house: long slopes, half-hip to the street, hip behind
    a, c, d, e = (-6.7, -2.0), (8.1, -0.6), (5.7, 12.3), (-8.7, 12.4)
    g, k, q0, q1 = (7.66, 1.7), (6.15, 9.85), (-5.8, 5.3), (5.2, 5.6)
    p += [face((*a, E), (*c, E), (*g, H), (*q1, R), (*q0, R)),
          face((*e, E), (*d, E), (*k, H), (*q1, R), (*q0, R)),
          face((*g, H), (*k, H), (*q1, R)),
          part(r([g, k, (5.2, 5.6)]), E, H),
          face((*a, E), (*e, E), (*q0, R))]
    # the wing
    p += [part(r([(-21.2, 3.3), (-7.0, 4.7), (-8.4, 12.0), (-21.9, 12.1)]), 0, 6.6),
          face((-21.2, 2.9, 6.6), (-6.9, 4.3, 6.6), (-7.8, 8.3, 12.2), (-21.5, 7.7, 12.2)),
          face((-21.9, 12.5, 6.6), (-8.4, 12.4, 6.6), (-7.8, 8.3, 12.2), (-21.5, 7.7, 12.2)),
          part(b(-27.6, -21.3, 3.4, 7.8), 0, 3.0)]
    # the barn, its garden slope flatter at the foot
    p += [part(r([(-36.1, -1.6), (-26.9, -0.9), (-28.3, 12.4), (-38.1, 12.5)]), 0, 6.9),
          face((-36.0, -3.0, 6.9), (-26.8, -2.3, 6.9), (-27.0, 0.0, 9.3), (-36.3, -0.7, 9.3)),
          part(r([(-36.3, -0.7), (-27.0, 0.0), (-28.3, 12.4), (-38.1, 12.5)]), 6.9, 7.9),
          face((-36.3, -0.7, 9.3), (-27.0, 0.0, 9.3), (-27.6, 5.6, 17.1), (-37.1, 5.4, 17.1)),
          part(r([(-36.3, -0.7), (-27.0, 0.0), (-27.6, 5.6), (-37.1, 5.4)]), 6.9, 9.3),
          face((-38.2, 13.2, 7.6), (-28.4, 13.1, 7.6), (-27.6, 5.6, 17.1), (-37.1, 5.4, 17.1))]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '.###...###.']
    o = [(-6.4, -1.4), (7.1, 0.0), (4.7, 11.4), (-8.4, 11.9), (-21.9, 12.1), (-21.3, 7.8), (-27.6, 7.8), (-28.3, 12.4), (-38.1, 12.5), (-36.1, -1.6),
         (-26.9, -0.9), (-27.4, 3.4), (-21.2, 3.4), (-7.0, 4.7)]
    # The gable, with the side to Jakobistrasse on its left.
    return {'o': [r(o)], 'p': p, 'v': 253, 'g': mark}
