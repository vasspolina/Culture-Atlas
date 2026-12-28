"""Marabouparken konsthall, Sundbyberg: the former cocoa laboratory of the Marabou chocolate factory, by Arthur von
Schmalensee, the park's art hall since 2010.

A plain brick house under a low hipped tile roof with wide eaves, its entrance on a walled garden to the south-east,
and across that garden the low glazed pavilion that lights the stair down to the exhibition hall. The hall itself lies
under the lawn and is not drawn.

Plan: OpenStreetMap's outline (26.2 x 13.4 m) is the edge of the roof, as a near-vertical satellite picture shows, so
the walls are set in 1.2 m at the ends and 0.6 m at the sides (23.8 x 12.2 m). The pavilion is not mapped: its place
and size (2.6 x 8.2 m) are read off two leaf-off satellite pictures of 2023 and 2024, good to about 1.5 m. No open
height survey was found. A photograph of the garden front, its camera solved from these plans with errors of about
ten pixels, gives eaves of 7.1 m and a ridge of 10.3 m above the garden (used: 7.0 and 10.2, good to about half a
metre) and 2.9 m for the pavilion; a man beside the pavilion in another picture gives it 3.1 to 3.3 m (used: 3.2).
The ground falls behind the house, where the park side shows a third storey below garden level; heights are from the garden and the drop is not drawn. Chimneys, the garden walls, the
pergola and the sculptures are left out.

`along` runs north-east with the garden front, `out` south-east into the garden, both from the middle of the house.
"""


def draw(h):
    b = 42
    s = h.site(b, 59.36431, 17.95731)
    part, p = h.part, []
    p.append(part(s.box(-11.9, 11.9, -6.1, 6.1), 0, 6.8))
    # The hipped roof with its eaves: four slopes to a ridge 10.7 m long.
    x, y, e, top = 12.7, 6.9, 6.8, 10.2
    A, B, C, D = (-x, y), (x, y), (x, -y), (-x, -y)
    r0, r1 = (-5.4, 0), (5.3, 0)
    for ring, down in (((A, B, r1, r0), b + 90), ((B, C, r1), b), ((C, D, r0, r1), b + 270), ((D, A, r0), b + 180)):
        q = part(s.ring(ring), e, top, round(top - e - .2, 2), 'skillion')
        q[5] = down % 360
        p.append(q)
    # The glazed pavilion over the stair to the hall under the lawn.
    p.append(part(s.box(11.3, 13.9, 23.5, 31.7), 0, 3.2))
    house = s.box(-11.9, 11.9, -6.1, 6.1)
    pavilion = s.box(11.3, 13.9, 23.5, 31.7)
    # Its mark: the hipped roof over two rows of windows with the door in the middle.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.']
    # From the garden, looking north-west at the entrance front.
    return {'o': [house, pavilion], 'p': p, 'v': 325, 'g': mark}
