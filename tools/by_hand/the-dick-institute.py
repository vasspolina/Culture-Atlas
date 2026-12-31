"""The Dick Institute, Elmbank Avenue, Kilmarnock: museum, galleries and library run as one (East Ayrshire Leisure).

Opened 1901. A two-storey stone front with a tall columned portico between two end wings, two long hipped wings running back
from it, and top-lit galleries between them.
Measured: the plan of the walls and all levels (Scottish Government 50 cm lidar, phase 4, above the drive in front, 36.65 m
above sea), which agrees with the Esri aerial: parapets 11.5 to 12.3 m, ridges of the wings 14.3, long roof behind the front
13.9, dome over the entrance 15.6, gallery 11.8. OpenStreetMap's outline lies 2 to 3 m too far east and is drawn 2 degrees off.
Read off the photographs: the four columns, their height (about 10.3 m) and the gable of the portico (13.6 m).
A guess: the round shape and width of the dome, which only shows as a low cap in the photographs.
Left out: the statues, the balustrade, windows, chimneys, roof lights and the bushes.

`along` runs from the front (west-north-west) to the back, `out` south-south-west, in metres.
"""


def draw(h):
    b = 120
    s = h.site(b, 55.60833, -4.48962)
    part = h.part

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):    # falls: bearing the roof falls towards
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        return q

    p = [
        # The two long wings.
        box(-18.7, 21.1, -24.2, -15.0, 0, 11.6), box(-18.2, 20.6, -23.7, -15.0, 11.6, 14.3, 2.7, 'hipped'),
        box(-18.7, 16.0, 9.2, 18.4, 0, 11.6), box(-18.2, 15.5, 9.2, 17.9, 11.6, 14.3, 2.7, 'hipped'),
        # The front between them: parapet, the long roof behind it, a second lower one.
        box(-16.0, 1.6, -15.0, 9.2, 0, 11.4), box(-16.0, -15.2, -15.0, 9.2, 11.4, 12.3),
        box(-15.2, -5.0, -17.5, 11.5, 11.4, 13.9, 2.5, 'gabled', b),
        box(-5.0, 1.6, -15.0, 9.2, 11.4, 12.6, 1.2, 'gabled', b),
        part(s.circle(-10.0, -3.0, 2.9, 32), 12.0, 14.2), part(s.circle(-10.0, -3.0, 2.9, 32), 14.2, 15.6, 1.4, 'dome'),
        # The galleries behind.
        box(1.6, 17.6, -15.0, -8.7, 0, 10.8),
        box(1.6, 22.2, -8.7, 2.6, 0, 11.8, 2.9, 'gabled', b + 90),
        box(1.6, 15.8, 2.6, 9.2, 0, 9.9), box(17.6, 21.6, -14.4, -8.7, 0, 4.9),
        box(15.8, 22.2, 2.6, 9.2, 0, 5.0), box(16.2, 22.0, 9.2, 24.2, 0, 4.8, 1.7, 'gabled', b),
        # The portico: steps, what the columns carry, its gable.
        box(-19.8, -16.0, -8.6, 2.6, 0, .4), box(-19.2, -16.0, -8.0, 2.0, .4, .9),
        box(-18.9, -16.0, -7.8, 1.8, 10.3, 11.8), box(-19.0, -14.0, -7.9, 1.9, 11.8, 13.6, 1.8, 'gabled', b + 90),
    ]
    p += [part(s.circle(-18.3, o, .5, 14), .9, 10.3) for o in (-7.1, -4.4, -1.6, 1.1)]
    outline = [(-18.7, -24.2), (21.1, -24.2), (21.1, -15.0), (21.6, -14.4), (21.6, -8.7), (22.2, -8.7), (22.2, 9.2),
               (22.0, 24.2), (16.2, 24.2), (16.0, 18.4), (-18.7, 18.4), (-18.7, 9.2), (-16.0, 9.2), (-16.0, 2.6),
               (-19.8, 2.6), (-19.8, -8.6), (-16.0, -8.6), (-16.0, -15.0), (-18.7, -15.0)]
    mark = ['...........',
            '.....#.....',
            '...#####...',
            '###########',
            '##.......##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '...........']
    return {'o': [s.ring(outline)], 'p': p, 'v': 120, 'g': mark}
