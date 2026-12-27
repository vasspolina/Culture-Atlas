"""Nizhny Novgorod State Art Museum: its main building, the former house of the military governor, Kremlin building 3.

A long three-storey white house on a basement, built from 1837 to 1841, with a projecting middle under a pediment and an
iron porch roof on thin posts before the door. The authorship is given differently from source to source, so no
architect is named here.

Measured: the plan, from OpenStreetMap (relation 2917120), which lies on the satellite picture; the hipped roof with a
cross gable, and the size of the porch roof, from the satellite picture. Estimated: the heights, scaled from a frontal
photograph against the mapped width of the front (58 m): eaves 19.4 m, pediment and ridge 24 m, porch roof 8 m.
Seen: the south front straight on, the front and its east end at an angle, and from above. The back is seen only from
above; a small raised or sunken piece in the roof over the back is left out.

`along` runs east-south-east with the front (bearing 103.6), `out` runs to the square in front of the house.
"""

B = 103.6


def draw(h):
    s = h.site(B, 56.32956, 44.0064)
    part, box = h.part, s.box
    p = [
        part(box(-28.4, 29.6, -10.4, 12.9), 0, 18.5),
        # The cornice, then the hipped roof above it.
        part(box(-29, 30.2, -11, 13.5), 18.5, 23.8, 4.4, 'hipped'),
        # The ledge over the ground floor, which runs round the house.
        part(box(-28.6, 29.8, -10.6, 13.1), 7.6, 7.9),
        # The middle, a metre forward, front and back.
        part(box(-10.7, 12.6, 12, 14), 0, 18.5),
        part(box(-11.8, 13, -11.8, -9), 0, 18.5),
    ]
    # The cross gable: its pediment stands over the front, and its other end over the back.
    g = part(box(-11.4, 13.3, -12.4, 14.6), 18.5, 24, 4.6, 'gabled')
    g[5] = B
    p.append(g)
    # The ledge that divides the middle under the top row of windows.
    p.append(part(box(-10.9, 12.8, 13.8, 14.3), 12.4, 12.8))
    # The iron porch: a flat roof on posts, with the steps under it.
    p.append(part(box(-4.8, 6, 14, 20.4), 7.3, 8))
    for a in (-4.4, -.9, 2.1, 5.6):
        p.append(part(box(a - .15, a + .15, 19.8, 20.1), 0, 7.3))
    p.append(part(box(-1.2, 2.4, 14, 16), 0, .7))
    outline = s.ring([(-28.4, 12.9), (-10.7, 12.9), (-10.7, 14), (12.6, 14), (12.6, 12.9), (29.6, 12.9), (29.6, -10.4),
                      (13, -10.4), (13, -11.8), (-11.8, -11.8), (-11.8, -10.4), (-28.4, -10.4)])
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 0, 'g': mark}
