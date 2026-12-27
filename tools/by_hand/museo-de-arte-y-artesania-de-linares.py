"""Museo de Arte y Artesania de Linares: a long red one-storey house under clay tiles round a court, with a flat new range behind.

The outline is OpenStreetMap's, which names the museum (front 32 m, depth 39 m). Esri's aerial picture agrees with it and
gives the court, the tiled ranges on three sides of it, the front ridge about 4.5 m behind the street and the white flat
roofs at the back. The front comes from photographs in the national museum register and on Wikimedia Commons: a plain wall
with two doors, barred windows and a line of tiles, hipped at the east end.
From the doors in the photographs, good to about 0.5 m: the eaves (4.0 m) and the ridge (6.3 m). Estimated: the eaves in the
court (3.2 m), every height of the flat range, and the places of the doors and windows. The older tiled roof west of
the outline, behind the white neighbour, is not mapped as the museum's and is left out.

`along` runs up the front to the west-north-west from its east corner; `out` runs from it to the street and the Alameda.
"""


def draw(h):
    s = h.site(286.4, -35.8497691, -71.5960668)
    p = []
    box = lambda a0, a1, o0, o1, top, base=0: p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def plane(pts, base, eave, ridge, way):
        p.append([[s.ring(pts)], base, ridge, round(ridge - eave, 2), 'skillion', way % 360, 0])
    L, W, r = 31.9, 286.4, 6.3
    c0, c1, cb = 7.9, 21.6, -12.2          # the court: its east, west and street sides
    # Walls: the street range, the east wing, the west wing.
    box(0, L, -4.8, 0, 4.0)
    box(0, L, cb + 0.6, -4.8, 3.2)
    box(0, c0 - 0.6, -19.5, cb, 3.2)
    box(c1 + 0.6, L, -27, cb, 3.2)
    # The street range's roof: hipped at the east end, running into the neighbour at the west.
    plane([(-0.5, 0.7), (L, 0.7), (L, -4.5), (4.2, -4.5)], 3.8, 4.0, r, W + 90)
    plane([(4.2, -4.5), (L, -4.5), (L, cb), (c0, cb)], 3.0, 3.2, r, W - 90)
    # The east wing, then the west wing.
    plane([(-0.5, 0.7), (4.2, -4.5), (4.2, -19.5), (-0.5, -19.5)], 3.0, 3.6, r, W + 180)
    plane([(4.2, -4.5), (c0, cb), (c0, -19.5), (4.2, -19.5)], 3.0, 3.2, r, W)
    plane([(c1, cb), (26.6, -4.5), (26.6, -27), (c1, -27)], 3.0, 3.2, r, W + 180)
    plane([(26.6, -4.5), (L, -4.5), (L, -27), (26.6, -27)], 3.0, 3.6, r, W)
    # The flat range behind the court, its raised box, its lower strip at the back.
    box(0, L, -36.5, -26.8, 4.4)
    box(0, c0, -26.8, -19.5, 4.2)
    box(22.8, 30.6, -36.0, -30.4, 5.4)
    box(9.5, 18.0, -32.0, -30.8, 4.9, 4.4)
    box(0.5, L - 5, -38.8, -36.5, 3.4)
    # The two doors with the boards over them, and the grilles of the windows.
    for a in (10.9, 19.2):
        box(a - 0.95, a + 0.95, 0, 0.08, 3.1)
    for a in (3.5, 7.6, 14.8, 23.1):
        box(a - 0.65, a + 0.65, 0, 0.18, 2.6, 0.8)
    o = [s.box(0, L, -39, 0), s.box(c0, c1, -26.8, cb)]
    mark = ['.#########.',
            '###########',
            '###########',
            '...........',
            '###########',
            '#.#..#.#..#',
            '#.#..#.#..#',
            '###..###..#',
            '###..###..#']
    # Seen from the north-east, from the Alameda.
    return {'o': o, 'p': p, 'v': 215, 'g': mark}
