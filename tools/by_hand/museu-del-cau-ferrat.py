"""Museu del Cau Ferrat, Sitges: two fishermen's houses joined and rebuilt in 1893-94 by the architect Francesc Rogent
as the house and studio of the painter Santiago Rusinol (heritage map of the Diputacio de Barcelona).

A white block between the street and the sea: a tiled strip falling to the street, the main house behind it under a
flat roof with a parapet, and on the sea corner the thin round stair turret that leads to the roof.
Measured: the plan (Spanish cadastre); the roof is about 21 m above the sea in the state surface model, and the street
at the door about 10 m. Estimated from photographs (Diputacio de Barcelona; the sea front after the works of 2014):
the eaves on the street, the parapet and the turret. The model stands on the street; on the sea side the walls go some
5 m further down to the rocks, which are left out.

`along` runs north-east with the coast and `out` to the sea, in metres from a point shared with Museu de Maricel,
which touches this house on its south-west side.
"""


def draw(h):
    s = h.site(50, 41.235, 1.8126)
    part = h.part

    def poly(pts, base, top, roof=0, shape='', falls=None):
        q = part(s.ring(pts), base, top, roof, shape)
        q[5] = falls
        return q

    front = [(9.2, 4.2), (9.2, 2.8), (18.9, 0.3), (19.6, 0.9), (19.7, 3.9)]
    main = [(9.2, 4.2), (19.7, 3.9), (19.6, 11.3), (19.3, 20.7), (9.6, 20.8), (9.5, 13.3)]
    ROOF, TOP = 10.7, 11.3
    p = [
        poly(front, 0, 9.8, 1.6, 'skillion', 320),
        poly(main, 0, ROOF),
        # The parapet: the sea front, the long north-east wall, the edge above the street strip.
        poly([(9.6, 20.3), (19.3, 20.2), (19.3, 20.7), (9.6, 20.8)], ROOF, TOP),
        poly([(19.3, 3.9), (19.7, 3.9), (19.6, 11.3), (19.3, 20.7), (18.9, 20.7), (19.2, 11.3)], ROOF, TOP),
        poly([(9.2, 4.2), (19.7, 3.9), (19.7, 4.3), (9.2, 4.6)], ROOF, TOP),
        # The stair turret.
        part(s.circle(9.45, 20.95, 0.95, 20), 0, 12.6),
    ]
    outline = [s.ring([(9.2, 2.8), (18.9, 0.3), (19.6, 0.9), (19.7, 3.9), (19.6, 11.3), (19.3, 20.7), (9.6, 20.8), (9.5, 13.3)])]
    # From the sea: the turret, the balustrade and the great studio windows.
    mark = ['##.........',
            '##.........',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    # From the sea, looking west.
    return {'o': outline, 'p': p, 'v': 275, 'g': mark}
