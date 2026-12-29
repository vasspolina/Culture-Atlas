"""MAPS, Museum of Art in Public Spaces (until lately KOES), Koege: the former Brochmands School, a three-storey red
brick block on Noerregade, under a tall metal roof
of two curved halves meeting in a point, open at the end as a louvred arch. The roof storey, by Arkitekterne Koege, opened in
2001 to hold Bjoern Noergaard's full-size cartoons for the Queen's tapestries (trap.lex.dk, lex.dk).

Seen in photographs (trap.lex.dk, godelmann.de, urbastyle.com, whichmuseum.com, e-flux.com): the south end and both long sides from the
corners, the street side straight on, an aerial view from the south-west.
Measured: the plan, from OpenStreetMap; it agrees with Esri's aerial, about 2 m to its south.
Estimated: cornice 12.9 m, scaled on the street side by its mapped length; roof top 19.2, from the south end; the curve; the stair
block at the north end, which no photograph shows well (12 m).
Left out: the white terraces of 2014 on the square, lamps, bronze figures, roof hatches.

`along` runs east, square to the street (bearing 103); `out` runs south with the building.
"""


def draw(h):
    s = h.site(103, 55.4588, 12.1834)
    r, b, part = s.ring, s.box, h.part
    WALL, a0, a1, o0, o1 = 12.9, -13.5, 3.5, -20.45, 12.8
    p = [part(r([(-13.3, -20.5), (3.8, -20.5), (3.2, 12.9), (-13.8, 12.6)]), 0, WALL),
         part(b(-7.2, -1.7, -24.0, -20.5), 0, 12.0)]
    # The roof: each half a curve in four straight runs, (distance from the edge, height over the cornice).
    curve = [(0.4, 0.3), (1.6, 2.3), (3.4, 4.2), (5.8, 5.6), (8.5, 6.3)]
    for (d0, z0), (d1, z1) in zip(curve, curve[1:]):
        for x0, x1, fall in ((a0 + d0, a0 + d1, 283), (a1 - d1, a1 - d0, 103)):
            q = part(b(x0, x1, o0, o1), WALL, round(WALL + z1, 2), round(z1 - z0, 2), 'skillion')
            q[5] = fall
            p.append(q)
    outline = r([(-13.3, -20.5), (-7.2, -20.5), (-7.2, -24.0), (-1.7, -24.0), (-1.7, -20.5), (3.8, -20.5), (3.2, 12.9), (-13.8, 12.6)])
    # Its mark: the south end, the pointed arch with its louvres over the brick wall and the tall door.
    mark = ['....###....',
            '..##.#.##..',
            '.##..#..##.',
            '##...#...##',
            '###########',
            '###########',
            '#####.#####',
            '#####.#####',
            '#####.#####',
            '#####.#####']
    # From the square, south-east: the arched end and the street side.
    return {'o': [outline], 'p': p, 'v': 318, 'g': mark}
