"""Museo Civico Amedeo Lia, La Spezia: the former convent of the Minims of San Francesco di Paola, begun in 1616 (Ministry of Culture page), a three-storey
range on Via del Prione with a wing behind it, and beside it the set-back church, now the entrance hall.

Measured, from the Liguria region's map: the plan, the ground (5.0 m above sea) and the roof edges, 15.7 m for the street range and 12.5 m for the
church and the rear wing. Aerials of 2022 and Esri's show the ridges. From photographs of the front, scaled on those heights: the church's ridge 15.2 m,
the street range's about 17.1 m (a low gable), the wall beside the church 7 m. Estimated: how far the rear wing goes back as part of the museum (to 20 m behind
the street range's middle, where the next range begins) and its ridge. The cross range behind and the neighbours are left out.

`along` runs south-south-east down Via del Prione (bearing 158), `out` west to the street.
"""


def draw(h):
    s = h.site(158, 44.10685, 9.818597)
    r, part = s.ring, h.part
    front = [(-10, -6.4), (13.3, -6.1), (14.7, 5.9), (-9.9, 5.8)]
    rear = [(-9.8, -20), (-1.7, -20), (-1.7, -6.1), (-9.8, -6.1)]
    church = [(-19, -19.6), (-9.8, -19.6), (-10, .3), (-19.1, 0)]
    return {
        'o': [r([(-19, -19.6), (-9.8, -19.6), (-9.8, -20), (-1.7, -20), (-1.7, -6.1), (4.4, -6.2), (4.7, -13.3), (11.3, -14), (11.5, -6.1),
                 (13.3, -6.1), (14.7, 5.9), (-9.9, 5.8), (-10, .3), (-19.1, 0)])],
        'p': [
            part(r(front), 0, 7.6),
            part(r(front), 7.6, 15.3),
            part(r([(-10.4, -6.7), (13.5, -6.5), (14.9, 6.5), (-10.4, 6.4)]), 15.3, 15.7),       # eaves cornice
            part(r([(-10.4, -6.7), (13.5, -6.5), (14.9, 6.5), (-10.4, 6.4)]), 15.7, 17.1, 1.4, 'gabled'),
            part(r(rear), 0, 14.2, 1.7, 'gabled'),
            part(r(church), 0, 15.2, 2.7, 'gabled'),
            part(r([(4.4, -6.2), (4.7, -13.3), (11.3, -14), (11.5, -6.1)]), 0, 4),       # glazed room in the yard
            part(r([(-19.1, -.5), (-19.1, 0), (-21.6, -.2), (-21.6, -.7)]), 0, 7),
            part(r([(-19.1, 0), (-9.95, .3), (-9.9, 2.6), (-19.1, 2.3)]), 0, .6),       # steps before the door
            part(r([(-19.1, 2.3), (-9.9, 2.6), (-9.9, 3.4), (-19.1, 3.1)]), 0, .3),
        ],
        'v': 112,
        'g': ['.....######',
              '..#..######',
              '.###.#.#.#.',
              '####.######',
              '#.##.#.#.#.',
              '#.##.######',
              '####.######',
              '#..#.#.##.#',
              '#..#.#.##.#'],
    }
