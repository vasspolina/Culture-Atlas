"""Costas Tsoclis Museum, Kampos, Tinos: the village's old primary school, turned into a museum, on a walled terrace, and new galleries
below it. Up on the terrace stand the white school, a two-storey stone house against its front and a small stone block; curved steps go
down from there to a lower court, closed by a stone-faced gallery under a flat roof and a lower white wing.

OpenStreetMap does not map it. Plan: the Hellenic Cadastre's orthophoto (2007-2009) for the school and its terrace; Esri's aerial for
everything built since, moved 3.2 m west and 2.2 m north in the drawing's frame, which is how far it lies off the cadastre's.
Heights: solved from four photographs, scaled by those plans: school 5.9 m above its terrace, stone house 7.1, small block 4.2 with a
5.5 m piece behind it, gallery 5.2 above the lower court, wing 3.7; good to about 0.3 m.
Estimated: the drop from the terrace to the court (5.0 m; the photographs allow 4.5 to 5.9), the length of the small block, how the steps
divide, and the terrace's south edge. The hillside is drawn flat at the lower court, so the terrace shows its full height all round.
Left out: parapets, garden walls, the snake sculpture and the relief, the strip along the gallery's east side.

Upper frame: `along` runs south-east with the school's front (bearing 131.4), `out` south-west, from the front's visible left end.
Lower frame: bearing 119.
"""


def draw(h):
    b = h.site(119, 37.57800, 25.14935)
    c = b.at(-5.95, 7.4)
    s = h.site(131.4, c[1], c[0])
    n = h.site(119, 37.5779, 25.1497)
    Z = 5.0
    P = h.part

    def low(pts):
        return n.ring([(a - 3.2, o - 2.2) for a, o in pts])
    terrace = [(-5.3, -22.7), (10.5, -23.7), (11.5, -2.5), (16, -2.5), (16, 10.5), (10, 13.5), (-.1, 13.5), (-.1, 6.4), (-5, 6.4)]
    p = [P(s.ring(terrace), 0, Z),
         P(s.box(-4.0, 6.4, -10.5, 0), Z, Z + 5.9),                    # the school
         P(s.box(-4.5, -.1, -.5, 5.9), Z, Z + 7.1),                    # the stone house
         P(s.box(6.1, 8.7, -14.0, -6.8), Z, Z + 4.2),                  # the small stone block and the higher piece behind it
         P(s.box(6.9, 8.4, -13.0, -9.8), Z, Z + 5.5)]
    # the steps down to the lower court
    k = 9
    for i in range(k):
        a = 16 + i * 1.05
        p.append(P(s.box(a, a + 1.05, -2.0, 10.0), 0, round(Z * (k - i) / (k + 1), 2)))
    # the gallery and the lower wing
    hall = [(-.8, 10), (1.4, 28.6), (15.7, 27.1), (13.5, 8.5)]
    west = [(-6.2, 3), (4.5, 1.6), (5.4, 9.3), (-.8, 10), (-5.4, 10.6)]
    east = [(4.5, .6), (17.2, -.9), (18.2, 8), (13.5, 8.5), (5.4, 9.3)]
    p += [P(low(hall), 0, 5.2), P(low(west), 0, 3.7), P(low(east), 0, 3.7)]
    steps = [(16, -2.5), (16, -2), (25.45, -2), (25.45, 10), (16, 10)]
    o1 = terrace[:3] + steps + terrace[4:]
    o2 = [(-6.2, 3), (4.5, 1.6), (4.4, .6), (17.2, -.9), (18.2, 8), (13.5, 8.5), (15.7, 27.1), (1.4, 28.6), (-.8, 10), (-5.4, 10.6)]
    return {'o': [s.ring(o1), low(o2)], 'p': p, 'v': 330,
            'g': ['.###.......',
                  '.###.......',
                  '.#######...',
                  '.#######.##',
                  '.#######.##',
                  '###########',
                  '...........',
                  '###########',
                  '#..#.#.#..#',
                  '#..#.#.#..#']}
