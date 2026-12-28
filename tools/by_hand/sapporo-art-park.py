"""Sapporo Art Park, drawn as its main building: the Sapporo Art Museum, blocks of pale brick along the edge of a pond.

The park spreads several halls, workshops and a sculpture garden over a wooded hill; the art museum is the building shown for it.
Plan traced on the aerials of Japan's mapping agency and Esri, which OpenStreetMap's outline matches within a metre. The city's 3D model
(Project PLATEAU, 2020) gives 8.5 m as the general roof height and 9.8 m as the highest point, taken for the roof lantern. A
square-on photograph across the pond agrees (the big gallery block 26 m wide, 8.7 m high) and gives the open corner 3.7 m of
clear height. Estimated: the entrance block 7.8 m and the pergola 4.6 m (photographs from the forecourt), the low roofs behind
4.3 to 5.3 m (shadows). The back, on the hill side, was seen only from the air. Left out: the triangular skylight, the
footbridge, the deck on the water, the passage to the neighbouring hall.
`along` runs south-east to the pond (bearing 135.1), `out` runs south-west along the shore.
"""


def draw(h):
    s = h.site(135.1, 42.942015, 141.342392)
    p = [
        # The big gallery block, and its corner by the water: open below, and open to the sky inside its walls.
        h.part(s.ring([(-20.6, 10), (20.3, 10), (20.3, 30), (9.6, 30), (9.6, 35.8), (-20.6, 35.8)]), 0, 8.5),
        h.part(s.box(9.6, 20.3, 35.2, 35.8), 3.7, 8.5),
        h.part(s.box(19.5, 20.3, 30, 35.2), 3.7, 8.5),
        h.part(s.box(19.3, 20.3, 34.8, 35.8), 0, 3.7),
        h.part(s.box(13.6, 14.6, 35, 35.8), 0, 3.7),
        # The block behind it and the entrance block at the other end.
        h.part(s.box(-26.6, -10, -18, 11.5), 0, 8.2),
        h.part(s.box(1.6, 14.7, -41.7, -17.4), 0, 7.8),
        # The low roofs between them.
        h.part(s.box(-14.9, 1.6, -35.6, -18), 0, 4.3),
        h.part(s.box(-10, 6.7, -18, 5), 0, 5),
        h.part(s.box(-10, 14.8, 5, 10), 0, 5.3),
        h.part(s.ring([(9.6, 5), (17.4, -3.2), (20, -0.5), (14.8, 5)]), 0, 3.8),
        # The porch at the footbridge.
        h.part(s.box(14.7, 19, -27.5, -21.5), 0, 4),
        h.part(s.box(18.2, 19.6, -33.5, 9), 3.9, 4.6),       # the pergola along the water
    ]
    # The lanterns on the gallery roof: four low ones and a taller one towards the pond.
    for a, o in ((-13, 19), (-7, 19), (-13, 25), (-7, 25)):
        p.append(h.part(s.box(a - 2.2, a + 2.2, o - 2, o + 2), 8.5, 9.2))
    p.append(h.part(s.box(5.6, 10, 17, 21), 8.5, 9.8))
    for o in (-33, -18, -13.5, -9, -4.5, 3, 8.4):
        p.append(h.part(s.box(18.3, 19.5, o - 0.4, o + 0.4), 0, 3.9))
    o = [(-20.6, 35.8), (20.3, 35.8), (20.3, 10), (14.8, 10), (14.8, 5), (20, -0.5), (17.4, -3.2), (9.6, 5), (6.7, 5), (6.7, -17.4),
         (14.7, -17.4), (14.7, -21.5), (19, -21.5), (19, -27.5), (14.7, -27.5), (14.7, -41.7), (1.6, -41.7), (1.6, -35.6),
         (-14.9, -35.6), (-14.9, -18), (-26.6, -18), (-26.6, 11.5), (-20.6, 11.5)]
    # The block over the water with its open corner, the pergola beside it.
    mark = ['..##.......',
            '#######....',
            '#######....',
            '#######.###',
            '#######.###',
            '#..########',
            '#..###.#.#.',
            '#..###.#.#.',
            '###########']
    return {'o': [s.ring(o)], 'p': p, 'v': 330, 'g': mark}
