"""Igongo Cultural Centre, Biharwe, on the Mbarara to Masaka road: the museum building, Eriijukiro (opened 2011).
The country hotel's blocks north of it are separate buildings and are not drawn.

From photographs of the front with "ERIIJUKIRO" on the porch (Inside Lake Mburo, Africa Safaris Tours, Flash Uganda
News) and OpenStreetMap's outline (way 392751711, unnamed, at the pin), which Esri's coarse aerial view bears out:
a middle block with a half-round porch of six stone columns bowing south under a cone of dark roofing sheets, and a
lower hipped wing on either side.

Heights from the front photograph, scaled by the porch roof's 15.5 m width: steps 0.9 m, columns 3.7 m, fascia
0.7 m, so 5.3 m at the porch eaves; the cone's point and the ridges behind (8.9 m, wings 7 m) are estimates from the
roof pitch seen in the same picture.
`along` runs east with the front, `out` south towards the lawn.
"""
import math


def draw(h):
    s = h.site(90)
    part = h.part
    ca, co = 3.9, -2.0
    p = [
        part(s.box(-3.6, 10.0, -21.2, -2.0), 0, 8.9, 3.6, 'hipped'),     # middle block
        part(s.box(-11.3, -3.6, -16.4, -2.0), 0, 7.0, 2.6, 'hipped'),    # west wing
        part(s.box(10.0, 19.2, -17.3, -3.0), 0, 7.0, 2.6, 'hipped'),     # east wing
        part(s.circle(ca, co, 6.9, 24), 0, 0.9),                         # the porch floor
        part(s.circle(ca, co, 5.0, 24), 0.9, 4.6),                       # the round wall behind the columns
        part(s.box(0.4, 7.4, 4.9, 6.9), 0, 0.45),                        # steps
        part(s.circle(ca, co, 7.7, 24), 4.6, 8.9, 3.6, 'cone'),          # fascia and cone
    ]
    for deg in (15, 45, 75, 105, 135, 165):
        a, o = ca + 6.4 * math.cos(math.radians(deg)), co + 6.4 * math.sin(math.radians(deg))
        p.append(part(s.circle(a, o, 0.3, 8), 0.9, 4.6))
    o = s.ring([(-2.5, 1.1), (-2.7, -2.2), (-10.8, -1.9), (-11.5, -16.2), (-3.5, -16.6), (-3.7, -20.9), (9.9, -21.5),
                (10.1, -17.1), (18.8, -17.5), (19.4, -3.2), (10.9, -2.8), (11.0, 0.5), (9.3, 2.9), (6.8, 4.5),
                (3.9, 5.0), (1.1, 4.3), (-1.3, 2.6)])
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}
