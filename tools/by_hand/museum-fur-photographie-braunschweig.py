"""Museum für Photographie Braunschweig, Käthe-Buchler-Platz 1: two small plastered gatehouses facing each other across Helmstedter Strasse,
each one storey under a low hipped slate roof, with a loggia of two columns and a low gable in the middle of its front.

Measured: plans, Lower Saxony's open LoD2 building model, which agrees with the state's 20 cm aerial to about 0.5 m; heights above the pavement
at the fronts, the state's open 1 m surface model (edge of the roofs 4.9 m, ridges 7.0, gables 7.1).
Worked out from photographs of the front, within about 0.3 m: columns 3.4 m high, their places, the three openings of the loggia.
Estimated: depth of the loggia, and that the southern house has the same front as the northern one (one distant photograph shows both).

`along` runs east-south-east with the street (bearing 105), `out` runs from the northern house, where the pin stands, across the street.
"""
import math


def draw(h):
    B = 105
    s = h.site(B, 52.263001, 10.5353906)
    r, part = s.ring, h.part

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

    def house(f, d, annex):
        """One gatehouse: front wall at out = f, facing d; annex is the depth of the range behind."""
        def y(o):
            return f - d * o                    # o counts back from the front

        def b(a0, a1, o0, o1):
            return s.box(a0, a1, min(y(o0), y(o1)), max(y(o0), y(o1)))
        E, R, G = 4.9, 7.0, 7.1
        q = [part(b(-8.2, -3.1, 0, 8.3), 0, 4.6), part(b(3.1, 8.0, 0, 8.3), 0, 4.6), part(b(-3.1, 3.1, 2.6, 8.3), 0, 4.6),
             part(b(-3.1, 3.1, 0.1, 2.6), 3.4, 4.6)]
        q += [part(s.circle(a, y(0.6), 0.4, 12), 0, 3.4) for a in (-1.1, 1.1)]
        a0, a1, o0, o1, m, k = -9.0, 8.8, -0.9, 9.1, 4.1, 5.0
        q.append(part(b(a0, a1, o0, o1), 4.6, E))
        c = [(a0, y(o0), E), (a1, y(o0), E), (a1, y(o1), E), (a0, y(o1), E)]
        u, w = (a0 + k, y(m), R), (a1 - k, y(m), R)
        q += [face(c[0], c[1], w, u), face(c[1], c[2], w), face(c[2], c[3], u, w), face(c[3], c[0], u)]
        if annex:
            back = 8.3 + annex
            q += [part(b(-3.7, 3.5, 8.3, back), 0, 4.6), part(b(-4.2, 4.0, 8.3, back + 0.5), 4.6, E)]
            back += 0.5
            for e in (-4.1, 3.9):
                q.append(face((e, y(m), E), (-0.1, y(m), G), (-0.1, y(back), G), (e, y(back), E)))
        # the gable stands on a low upright wall over the loggia
        q.append(part(b(-3.8, 3.6, 0, m), E, 5.7))
        for e in (-4.0, 3.8):
            q.append(face((e, y(-0.2), 5.7), (-0.1, y(-0.2), G), (-0.1, y(m), G), (e, y(m), 5.7)))
        return q

    p = house(5.4, 1, 3.4) + house(34.7, -1, 0)
    mark = ['.....#.....',
            '...#####...',
            '.####.####.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###.#.#.###']
    north = [(-8.2, 5.4), (8.0, 5.4), (8.0, -2.9), (3.5, -2.9), (3.5, -6.3), (-3.7, -6.3), (-3.7, -2.9), (-8.2, -2.9)]
    # Up the street, the front of the northern house to the left.
    return {'o': [r(north), s.box(-8.2, 8.0, 34.7, 43.0)], 'p': p, 'v': 45, 'g': mark}
