"""Halosenniemi, Tuusula: the log-built studio home of the painter Pekka Halonen, designed by him with his brother Antti Halonen (finished 1902).

One tall log house under a steep saddle roof that stands far out over the entrance gable, a balcony hung under it, and a cross gable on the
north-east side over the big studio window.

Measured: the roofs, from the National Land Survey of Finland's open laser scans (2018 and 2020), above the forecourt by the north-east wall
(42.6 m above sea): ridge 12.7 m, eaves 6.7, cross gable 11.3; also the roof's length (20 m), width (16 m) and place. OpenStreetMap's outline is
4 m off to the south-east; its length (17.6 m) is kept for the walls. The ground is about 1 m higher at the entrance gable and 1 m lower behind.
Estimated from photographs: how far the roof stands out (1.5 m at the entrance, 0.8 elsewhere), the balcony. The space under the roof's
overhang is drawn closed. Architects and year from the museum pages of Visit Tuusulanjarvi and Aalto University. Not drawn: chimneys, the porch
cut into the rear corner. `along` runs south-east along the ridge towards the entrance gable, `out` south-west.
"""


def draw(h):
    s = h.site(137.5, 60.435548, 25.054675)
    ne = 47.5
    p = [h.part(s.box(-5.0, 12.6, -5.1, 9.5), 0, 6.9),
         # the saddle roof, wider than the walls
         [[s.box(-5.8, 14.1, -5.9, 10.3)], 6.7, 12.7, 6.0, 'gabled', ne, 0],
         # the studio's cross gable
         h.part(s.box(-1.0, 4.7, -5.6, -5.0), 0, 7.0),
         [[s.box(-1.7, 5.3, -6.4, 0.4)], 6.9, 11.3, 4.4, 'gabled', 137.5, 0],
         # the balcony on the entrance gable
         h.part(s.box(12.6, 13.9, 1.5, 9.5), 3.6, 4.7)]
    mark = ['....#......', '...###.....', '..#####..#.', '.#########.', '###########', '.##.####.#.', '.#######.#.', '.##.####.#.', '.#########.']
    return {'o': [s.box(-5.0, 12.6, -5.6, 9.5)], 'p': p, 'v': 280, 'g': mark}
