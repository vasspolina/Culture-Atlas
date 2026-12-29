"""Museum Gunzenhauser, Stollberger Strasse 2, Chemnitz: the former savings bank, a sharp-edged stone tower of seven storeys at the street corner
with a lower front bay, a glazed ground floor under a wide thin canopy, and a lower wing of four storeys along each of the two streets behind
it, round a court with a glass roof.

Measured: plan, Saxony's open LoD2 building model as served by basemap.de; heights above the street, the state's open surface model read point by
point (tower 29.6 m, its roof 30.5, roof house 32.6, front bay 21.7, canopy 6.4, street wing 18.7 to 21, back wing 18.4 to 19.9, glass roof
9 to 10.2). They agree to about 0.5 m; the state's aerial leans about 4 m at the tower.
Canopy outline and court from OpenStreetMap, which agrees with the model to about 0.3 m. Checked against photographs of the front and both
street sides.
Estimated: thickness of the canopy, edge of the glass roof. The court was seen only from above. Reliefs, railing and lettering are left out.

`along` runs north-east to the front (bearing 47), `out` runs south-east, away from Stollberger Strasse.
"""
import math


def draw(h):
    B = 47
    s = h.site(B, 50.828611, 12.915278)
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

    # the tower under its very low roof, the small house on it, the front bay, the glazed ground floor
    t = [(7.0, -14.7), (30.7, -14.5), (30.4, 2.2), (6.9, 2.1)]
    u, w = (11.1, -5.7, 30.5), (26.7, -5.6, 30.5)
    c = [(*q, 29.6) for q in t]
    p = [part(r(t), 0, 29.6),
         face(c[0], c[1], w, u), face(c[1], c[2], w), face(c[2], c[3], u, w), face(c[3], c[0], u),
         part(b(18.3, 22.2, -6.4, 0.8), 29.6, 32.6),
         part(r([(30.6, -13.0), (33.1, -13.0), (33.0, 0.7), (30.5, 0.7)]), 0, 21.7),
         part(r([(33.1, -12.4), (35.0, -12.3), (35.5, -11.8), (35.4, -0.3), (34.9, 0.3), (33.0, 0.3)]), 0, 5.8)]
    # the canopy round three sides
    p += [part(r([(30.6, -15.5), (36.7, -15.4), (36.5, 3.5), (30.4, 3.4)]), 5.8, 6.4),
          part(r([(7.1, -15.8), (30.6, -15.5), (30.6, -14.5), (7.1, -14.7)]), 5.8, 6.4),
          part(r([(14.5, 2.2), (30.4, 2.2), (30.4, 3.4), (23.6, 3.3), (23.6, 4.0), (20.6, 4.0), (20.6, 5.5), (14.5, 5.4)]), 5.8, 6.4)]
    # the wing on Stollberger Strasse
    p += [part(b(-17.2, 7.0, -14.7, -8.2), 0, 18.7),
          face((-17.2, -14.7, 18.7), (7.0, -14.7, 18.7), (7.0, -11.3, 21.0), (-17.2, -11.3, 21.0)),
          face((-17.2, -8.2, 18.7), (7.0, -8.2, 18.7), (7.0, -11.3, 21.0), (-17.2, -11.3, 21.0))]
    # the link, the court under glass, the back wing and its bent end; their roofs fall to the court
    p += [part(r([(-17.4, -8.2), (-12.4, -8.2), (-12.4, 1.0), (-18.0, 1.0)]), 0, 18.4),
          part(b(-12.4, 7.0, -8.2, 1.0), 0, 8.9),
          face((-12.4, -8.2, 8.9), (7.0, -8.2, 8.9), (7.0, -4.0, 10.2), (-12.4, -4.0, 10.2)),
          face((-12.4, 1.0, 8.9), (7.0, 1.0, 8.9), (7.0, -4.0, 10.2), (-12.4, -4.0, 10.2))]
    wing = [(-18.0, 1.0), (7.0, 1.0), (7.0, 2.2), (14.5, 2.2), (14.5, 6.9), (-16.8, 16.7), (-18.7, 8.2)]
    p += [part(r(wing), 0, 17.9),
          face(*[(a, o, round(19.85 - 0.1164 * (6.9 + (14.5 - a) * 0.3131 - o), 2)) for a, o in wing])]
    end = [(-18.7, 8.2), (-16.8, 16.7), (-35.1, 20.8), (-35.7, 12.5)]
    p += [part(r(end), 0, 19.4),
          face((*end[0], 19.4), (*end[1], 20.2), (*end[2], 20.2), (*end[3], 19.4))]
    mark = ['..######...',
            '..#.#.##...',
            '..######...',
            '..#.#.##...',
            '..######...',
            '..#.#.#####',
            '..######.#.',
            '..#.#.#####',
            '########.#.',
            '..#..######',
            '..#..######']
    o = [(-17.2, -14.7), (30.7, -14.5), (30.6, -13.0), (33.1, -13.0), (33.1, -12.4), (35.0, -12.3), (35.5, -11.8), (35.4, -0.3), (34.9, 0.3),
         (33.0, 0.7), (30.5, 0.7), (30.4, 2.2), (14.5, 2.2), (14.5, 6.9), (-16.8, 16.7), (-35.1, 20.8), (-35.7, 12.5), (-18.7, 8.2), (-18.0, 1.0)]
    # The corner from the north: the front on the left, Stollberger Strasse on the right.
    return {'o': [r(o)], 'p': p, 'v': 178, 'g': mark}
