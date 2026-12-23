"""Design Museum, 224-238 Kensington High Street: the former Commonwealth Institute (Robert Matthew, Johnson-Marshall
and Partners, engineers A. J. and J. D. Harris, 1960-62; converted for the Design Museum by John Pawson with OMA and
Allies and Morrison, opened 2016). Only the exhibition building is drawn, not the Holland Green flats beside it.

Sources: OpenStreetMap's outline of the building (way 640554759, a square of 54 m whose sides run 21 degrees off the
compass); Wikipedia ("Commonwealth Institute", "Design Museum"); ENR on the roof's repair (published: the roof is
55.8 m square, a central prestressed hyperbolic-paraboloid shell 28.3 m square framed by four warped surfaces down to
the perimeter trusses; hip rafters carry the high points and fork to the ground outside the walls; the first floor
cantilevers 2 m beyond the ground-floor wall); and photographs on Wikimedia Commons: geograph 5246509 (the entrance
front from the high street), geograph 4880684 (from Holland Green Place, the strut in line under a peak), and the
"Commonwealth Institute, Kensington, London" set (the roof from Holland Park, one peak with a long flat eave).
The photographs put the shell's two high corners on the south-east and north-west diagonal; the low corners sit
near eave height. Estimated from the photographs: the brick ground floor 4.5 m, the glazed upper floors to 15 m,
the fascia to 16 m, the peaks at about 29 m, the low corners at about 17 m. The roof is drawn as terraces of 1 m,
each the part of the surface higher than its middle.
`along` runs east-south-east along the high-street front (bearing 111); `out` runs towards the street (201);
both from the middle of the square.
"""
import math


def draw(h):
    s = h.site(111.1, 51.499888, -0.200174)
    part = h.part
    G, B, W, C = 27.1, 25.1, 27.9, 14.15        # glass, brick base, eave, central shell: half-widths
    E, L, H = 16.0, 17.0, 29.0                   # eave, low corners, high corners
    mean, k = (H + L) / 2, (H - L) / 2

    def inner(a, o):
        return mean + k * (a / C) * (o / C)     # high where a and o share a sign: south-east and north-west

    def z(a, o):
        d = max(abs(a), abs(o))
        if d <= C:
            return inner(a, o)
        if d > W:
            return -1
        return E + (inner(a * C / d, o * C / d) - E) * (W - d) / (W - C)

    def blob(level, ca, co, n=96):
        pts = []
        for i in range(n):
            t = 2 * math.pi * i / n
            r = 0.0
            while z(ca + (r + 0.25) * math.cos(t), co + (r + 0.25) * math.sin(t)) >= level:
                r += 0.25
            pts.append((round(ca + r * math.cos(t), 2), round(co + r * math.sin(t), 2)))
        return s.ring(pts)

    p = []
    p.append(part(s.box(-B, B, -B, B), 0, 4.5))           # the brick ground floor, set in under the cantilever
    p.append(part(s.box(-G, G, -G, G), 4.5, 15.0))        # the blue-grey glazed upper floors
    p.append(part(s.box(-W, W, -W, W), 15.0, E))          # the concrete fascia of the perimeter trusses
    t = E
    while t < H - 0.5:                                    # the copper roof, in terraces
        level = t + 0.5
        if level < mean:
            p.append(part(blob(level, 0, 0), t, t + 1))
        else:
            for c in (C, -C):
                p.append(part(blob(level, c, c), t, t + 1))
        t += 1
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '.#########.',
            '.#########.']
    # The high-street front, seen from Holland Green Place as in the photographs, with the south-east peak.
    return {'o': [s.box(-G, G, -G, G)], 'p': p, 'v': 355, 'g': mark}
