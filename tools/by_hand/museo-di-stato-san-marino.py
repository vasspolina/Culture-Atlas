"""Museo di Stato, San Marino: Palazzo Pergami Belluzzi on Piazzetta del Titano, a seventeenth-century palace restored
for the state museum, which has filled it since 2001.

The front block stands on the piazzetta: three storeys over a basement, five bays of sandstone, under a low hipped tile
roof, with a street arch against its north end. Behind it, towards the cliff, are a wing to the north-west and a large
hall under a shallow metal roof. From photographs of the front with the MUSEO DI STATO tablet beside the door
(sanmarinosite.com, zainoo.com, traveleuropa.ro, alamy.com) and OpenStreetMap's outline (way 766502814, named Palazzo
Pergami Belluzzi), cut into its three roofs as Esri World Imagery shows them. The front's eaves (11.6 m) are read from a
square-on photograph against the mapped front of 21 m and a man at the door; the ridge (14 m) is an estimate. No photograph of the back
was found: the heights of the north-west wing (10 m) and of the rear hall (8 m to the eaves) are guesses from the
aerial view alone. The two turrets with open loggias that rise behind the ends of the front are placed by eye from the
front photographs (tops about 16.5 m, some 5 m over the eaves); the street arch belongs to the street and is left out.
The frame is at the record's pin, on the front block's roof: `along` runs east, `out` south.
"""


def draw(h):
    s = h.site(90)
    a, b = (-1.4, -7.7), (8.7, 11.0)               # the front, on the piazzetta
    a2, b2 = (-12.8, -1.5), (-2.7, 17.2)           # the same wall 13 m behind
    front = [a, b, (6.7, 12.3), (10.0, 19.2), (-2.2, 24.7), (-6.1, 27.2), (-9.5, 21.3), a2]
    wing = [a, (-2.4, -6.8), (-5.2, -10.7), (-7.3, -14.2), (-9.9, -16.3), (-11.4, -14.1), (-18.8, -20.3), (-25.2, -12.9),
            (-23.3, -11.1), (-24.9, -9.6), (-22.2, -6.9), (-20.0, -8.9), (-16.4, -6.1), a2]
    hall = [(-16.4, -6.1), (-31.1, 0.9), (-16.2, 23.4), (-10.5, 19.7), (-9.5, 21.3), a2]
    p = [h.part(s.ring(front), 0, 11.6),
         h.part(s.ring([a, b, b2, a2]), 11.6, 14.0, 2.4, 'hipped'),
         h.part(s.ring(wing), 0, 10.0),
         h.part(s.ring(hall), 0, 8.0),
         h.part(s.ring(hall), 8.0, 9.5, 1.5, 'hipped')]
    u, n = (0.475, 0.88), (-0.88, 0.475)           # along the front southwards, and into the block
    def tower(o, u0, n0):
        q = [(o[0] + u[0] * i + n[0] * j, o[1] + u[1] * i + n[1] * j) for i, j in ((u0, n0), (u0 + 4.5, n0), (u0 + 4.5, n0 + 4.5), (u0, n0 + 4.5))]
        return [h.part(s.ring(q), 0, 15.3), h.part(s.ring(q), 15.3, 16.5, 1.2, 'pyramidal')]
    p += tower(b, 1.5, 0.5) + tower(a, -5.5, 1.5)
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####',
            '#####.#####']
    return {'o': [s.ring([a, b, (6.7, 12.3), (10.0, 19.2), (-2.2, 24.7), (-6.1, 27.2), (-9.5, 21.3), (-10.5, 19.7), (-16.2, 23.4), (-31.1, 0.9), (-16.4, -6.1), (-20.0, -8.9), (-22.2, -6.9), (-24.9, -9.6), (-23.3, -11.1), (-25.2, -12.9), (-18.8, -20.3), (-11.4, -14.1), (-9.9, -16.3), (-7.3, -14.2), (-5.2, -10.7), (-2.4, -6.8)])],
            'p': p, 'v': 242, 'g': mark}
