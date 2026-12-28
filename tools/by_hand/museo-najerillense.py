"""Museo Najerillense, Najera: the old abbot's palace of the monastery of Santa Maria la Real, on Plaza de Navarra.

One plain block of three storeys, its white front to the square and its stone side to the lane by the monastery, under
a single hipped roof.
Measured: the walls, from the Spanish cadastre and OpenStreetMap (which names the museum), over the state aerial
photograph; the roof, from the state lidar (about 11.2 m at the eaves, 14.2 m at the ridge). Seen: the front and the
lane side, in a photograph on vivecamino.com, from before the works that began in 2025. Left out: the two small
dormers, the balconies, and the houses joined to its east side, which the cadastre keeps separate.

`along` runs east-south-east (bearing 103) with the front; `out` runs south-south-west, to the square.
"""


def draw(h):
    s = h.site(103, 42.41614, -2.73516)
    ring = s.ring([(-12.2, -8.8), (10.1, -9.4), (13.9, 7.9), (-11.6, 8.4)])
    p = [[[ring], 0, 14.2, 3.0, 'hipped', None, 0]]
    # The front: a low roof over three rows of windows, the door in the middle of the lowest.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '#####.#####']
    # From the square, by the corner of the monastery lane.
    return {'o': [ring], 'p': p, 'v': 38, 'g': mark}
