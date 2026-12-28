"""Lansmuseet Gavleborg, Sodra Strandgatan 20, Gavle: the county museum's brick house on the river Gavlean.

Sven Wraner, 1938-40, opened as Gavle Museum (museum's own site); the block at the back was added later: a photograph of
the new building shows a straight back wall, today's floor plans and the satellite picture show the block.
No open measured heights reach Gavle (Lantmateriet's surface model needs an account). Heights come from three photographs
solved together against the mapped corners (two drone pictures from the river side and one from across the river):
eaves 14.0 m above the ground in front of the wings, court 1.2 m higher than that ground, foot of the metal roofs on the
wings 17.0, their ridges about 18.5, main ridge 21.2, pediment 17.7. The three agree to about half a metre.
Plan: OpenStreetMap, set against the satellite picture.
ESTIMATED: the roof of the back block. The satellite picture shows metal running unbroken from the main ridge to the
block's far eaves, and a photograph shows those eaves at the height of the rest; its slope follows from that.
The curved ramp in the court, chimneys, balcony and signs are left out.
`along` runs with the main front, about east-north-east (bearing 62); `out` runs away from the river.
"""


def draw(h):
    s = h.site(62, 60.67368, 17.15)
    E, B = 14.0, 17.0      # eaves; the break between the steep tiles and the metal roof
    P = []

    def add(pts, top, roof=0, shape='', facing=None):
        q = h.part(s.ring(pts), 0, top, roof, shape)
        q[5] = facing
        P.append(q)

    def mansard(a0, a1, o0, o1, ridge, sides, d=1.1):
        """Steep tiled skirt on the sides named, low hipped roof inside it."""
        i0, i1, j0, j1 = a0 + d, a1 - d, o0 + d, o1 - d
        strips = {'n': ([(a0, o0), (a1, o0), (i1, j0), (i0, j0)], 332), 's': ([(i0, j1), (i1, j1), (a1, o1), (a0, o1)], 152),
                  'w': ([(a0, o0), (i0, j0), (i0, j1), (a0, o1)], 242), 'e': ([(i1, j0), (a1, o0), (a1, o1), (i1, j1)], 62)}
        for k in sides:
            add(strips[k][0], B, B - E, 'skillion', strips[k][1])
        add([(i0, j0), (i1, j0), (i1, j1), (i0, j1)], ridge, ridge - B, 'hipped')

    mansard(-16.3, 29, -10.3, 5, 21.2, 'nsew')
    mansard(18.9, 28.6, -25.4, -6, 18.5, 'new')
    mansard(-16, -6, -25.2, -6, 18.5, 'new')
    # middle of the front, under the pediment
    add([(1.1, -11.2), (11.4, -11.2), (11.4, -7), (1.1, -7)], 17.7, 3.7, 'gabled', 62)
    # the later block at the back, roofed down from the main ridge
    add([(-1.1, -2.6), (13.9, -2.6), (13.9, 13.1), (-1.1, 13.1)], 21.2, 7.2, 'skillion', 152)
    add([(-2.1, 4), (-1.1, 4), (-1.1, 13.1), (-2.1, 13.1)], 15.5, 1.5, 'skillion', 242)
    add([(13.9, 4), (14.9, 4), (14.9, 13.1), (13.9, 13.1)], 15.5, 1.5, 'skillion', 62)

    o = s.ring([(-16, -25.2), (-6, -25.2), (-6, -10.3), (1.1, -10.3), (1.1, -11.2), (11.4, -11.2), (11.4, -10.3), (18.9, -10.3),
                (18.9, -25.4), (28.6, -25.4), (29, 5), (14.9, 5), (14.9, 13.1), (-2.1, 13.1), (-2.1, 5), (-16.3, 5)])
    return {'o': [o], 'p': P, 'v': 152, 'g': [
        '...#####...',
        '.#########.',
        '###..#..###',
        '###.###.###',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.##.#.##.#',
        '#####.#####',
        '###.....###',
        '###.....###']}
