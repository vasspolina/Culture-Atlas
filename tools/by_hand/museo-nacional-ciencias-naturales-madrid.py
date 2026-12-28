"""Museo Nacional de Ciencias Naturales, Madrid: its two parts of the Palacio de las Artes y la Industria (Fernando de
la Torriente and Emilio Boix, 1882 to 1887; the museum moved in in 1909 and 1910).

The museum shares the palace with the Escuela de Ingenieros Industriales, which has the middle: the domed centre, its
front, the north-west gallery and the south-east. The museum's own plan (brochure of March 2026, mncn.csic.es) colours
what it occupies, and OpenStreetMap maps the same division: the zoology area is the whole north range, the east range
behind it and the halls and round room in the north court; the geology area is the south-west gallery with its
entrance block. Only those are drawn, so the dome is left out.
Measured: the walls, from OpenStreetMap and the Spanish cadastre; the heights, from the state lidar: north range
18.3 m at the eaves and 21.8 at the ridge, east range 16.3, south gallery 14.6, round room 9.4. Estimated from
photographs: the corner towers' tops (20 and 18.8 m). The ground is drawn level.

`along` runs east-north-east (bearing 75), in from the Castellana side; `out` runs south-south-east, along the front.
"""


def draw(h):
    s = h.site(75, 40.441030555, -3.690280555)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), 0, top, roof, shape))

    # Zoology: the north range, a hipped roof between four corner towers.
    box(8.3, 77.4, -32.0, -13.8, 18.3)
    p.append(part(s.box(11.5, 74.0, -31.4, -14.2), 18.3, 21.8, 3.5, 'hipped'))
    for a in (7.2, 73.4):
        for o in (-32.4, -18.4):
            box(a, a + 4.9, o, o + 4.5, 20.0)
    for a in (36.0, 45.1):                        # the two turrets of the north front
        box(a, a + 4.0, -35.3, -31.4, 20.0)
    # The east range and the block at its south end.
    p.append([[s.box(58.7, 74.8, -13.8, 51.8)], 0, 16.3, 3.8, 'gabled', None, 0])
    box(74.8, 82.8, 37.0, 52.0, 16.8)
    # The halls in the court, a glazed roof over the middle one, and the round room with the passage to it.
    box(28.0, 58.7, -5.6, 8.2, 18.4)
    box(28.0, 37.4, -13.8, -5.6, 13.0)
    box(47.4, 58.7, -13.8, -5.6, 13.0)
    box(37.4, 47.4, -13.8, -5.6, 20.4, 2.2, 'pyramidal')
    p.append(part(s.circle(43.6, 24.3, 9.6, 32), 0, 9.4))
    box(41.7, 45.3, 8.2, 35.0, 10.2)
    # Geology: the entrance block with its twin towers, the gallery and the low rooms behind.
    box(8.8, 14.5, 82.4, 95.7, 17.6)
    box(7.9, 13.2, 81.7, 86.4, 18.8)
    box(7.9, 13.2, 92.0, 96.4, 18.8)
    p.append([[s.box(12.5, 28.9, 81.7, 148.2)], 0, 14.6, 2.8, 'gabled', None, 0])
    box(28.9, 41.5, 81.7, 88.0, 9.0)
    outline = [s.ring([(7.2, -32.4), (36, -32.4), (36, -35.3), (49.1, -35.3), (49.1, -32.4), (78.3, -32.4),
                       (78.3, -13.8), (74.8, -13.8), (74.8, 37), (82.8, 37), (82.8, 52), (58.7, 52), (58.7, 8.2),
                       (28, 8.2), (28, -13.8), (7.2, -13.8)]),
               s.circle(43.6, 24.3, 9.6, 32),
               s.ring([(7.9, 81.7), (41.5, 81.7), (41.5, 88), (28.9, 88), (28.9, 148.2), (12.5, 148.2), (12.5, 96.4),
                       (7.9, 96.4)])]
    # The entrance: twin towers, three upper windows and the round-arched door.
    mark = ['###.....###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '####...####',
            '###.....###',
            '###.....###',
            '###.....###']
    # From the Castellana side to the north-west: the entrance and the north front, the geology block beyond.
    return {'o': outline, 'p': p, 'v': 108, 'g': mark}
