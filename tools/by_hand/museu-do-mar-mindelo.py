"""Museu do Mar, Mindelo, Sao Vicente, Cape Verde: the replica of Lisbon's Torre de Belem on the Avenida Marginal,
built from 1918 to 1921 as the port captain's office, restored in 2002 and reopened as the Museu do Mar (Instituto do
Patrimonio Cultural) in January 2023.

A square rendered tower of three tall storeys under a corbelled cornice with battlements, and a smaller top storey
set back behind them, also battlemented; a loggia balcony on the seaward side and the door up a flight of steps.
Sources: OpenStreetMap way 194996000 (named Torre de Belem, building=tower; 11.7 m by 12.3 m, used as the outline)
and photographs of the tower from the beach, the avenue and the fish market (observador.pt and dnoticias.pt of 27 Dec
2021 on the museum in the replica, expressodasilhas.cv of 23 Jan 2023 on the reopening, mindelosempre.blogspot.com,
alamy.com).

Published: none of the dimensions. From the mapped outline: the plan. Read from the photographs against the tower's
mapped width and a person at the door: the cornice 15 m, the battlements 16 m, the top storey about 8.5 m square to
19.5 m. The corner turrets and pinnacles are left out. A low battlemented service wing of one storey joins the tower;
Esri's aerial picture here is too coarse to place it, so it is not drawn.

`along` runs east and `out` south from the record's pin, which is on the tower.
"""


def draw(h):
    s = h.site(90)
    body = [(-7.2, 4.0), (-2.7, -7.4), (8.1, -3.0), (3.6, 8.3)]
    p = [h.part(s.ring(body), 0, 16),
         h.part(s.ring(s.inset(body, 1.8)), 15, 19.5)]
    g = [
        '...#.#.#...',
        '...#####...',
        '...##.##...',
        '.#.#####.#.',
        '.#########.',
        '..###.###..',
        '..#######..',
        '..#.###.#..',
        '..#######..',
        '..###.###..',
        '..###.###..',
    ]
    return {'o': [s.ring(body)], 'p': p, 'v': 100, 'g': g}
