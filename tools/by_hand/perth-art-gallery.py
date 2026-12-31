"""Perth Art Gallery (formerly Perth Museum and Art Gallery), George Street, Perth.

Two joined parts: the domed rotunda with a pedimented portico, built as a monument to Thomas Hay Marshall, at the north
end; and the long stone gallery front with its flat-roofed rooms behind.
Measured: the outline (OpenStreetMap, which agrees with the Esri aerial) and all roof levels (Scottish Government 1 m
lidar, phase 1, above the pavement at the entrance, 8.0 m above sea; the survey lies about 1.2 m south along the street
from the map and was moved to it): top of the dome 19.6 m, portico gable 15.5 over 14.0, parapet of the front 10.7,
ridge of the roof behind it 11.0, rear rooms 6.4, round roof light 9.9.
Seen: the whole front from both ends and the south end, in photographs; the rear from above only.
Read off the photographs: the four columns, their thickness and the step under them. The height where the dome leaves
its drum (13.6 m) is read from the edge of the survey and may be half a metre out.
The ground falls about 2 m to the yard behind; the drawing stands on the level of the street.
Left out: vents, the low long roof lights at the back (under 1 m high), carving, lettering, windows and banners.

`along` runs north with George Street and `out` east to the street, in metres.
"""


def draw(h):
    b = 19.5
    s = h.site(b, 56.3983, -3.4283)
    part = h.part

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        return q

    rear = [(-15.0, 0.0), (-15.0, -7.6), (-26.7, -12.9), (-23.1, -20.5), (-28.2, -23.2), (-21.5, -36.4), (-15.9, -33.7),
            (-12.1, -40.9), (18.9, -25.2), (11.7, -9.9), (16.8, -9.7), (16.8, 0.1), (12.0, 1.0), (9.0, 4.5), (-15.2, 4.5)]
    p = [
        # The rear rooms, with their roof lights.
        part(s.ring(rear), 0, 6.4),
        part(s.circle(-2.5, -7.8, 4.0, 28), 6.4, 9.9, 2.8, 'cone'),
        box(3.0, 6.2, -3.4, 2.2, 6.4, 9.2),
        box(-12.0, -5.4, -20.4, -14.6, 6.4, 8.0, 1.0, 'hipped'),
        # The front range: walls, the roof, and the parapet along the street and round the south end.
        box(-15.4, 10.6, 4.5, 11.0, 0, 9.4),
        box(-13.6, 8.6, 4.5, 11.0, 9.4, 11.0, 1.6, 'hipped'),
        box(-15.4, 11.2, 11.0, 12.0, 0, 10.7),
        box(-15.4, -13.6, 0.0, 11.0, 0, 10.7),
        # The rotunda and its dome.
        part(s.circle(15.0, 6.2, 6.2, 40), 0, 13.6),
        part(s.circle(15.0, 6.2, 6.0, 40), 13.6, 19.6, 6.0, 'dome'),
        # The portico: the wall behind, step, entablature and gable; the columns follow.
        box(11.2, 19.3, 8.0, 12.2, 0, 14.0),
        box(11.2, 19.3, 12.2, 14.6, 0, 1.6),
        box(11.2, 19.3, 12.2, 14.6, 11.8, 14.0),
        box(11.0, 19.5, 9.0, 14.8, 14.0, 15.5, 1.5, 'gabled', b),
    ]
    p += [part(s.circle(a, 13.8, .48, 12), 1.6, 11.8) for a in (11.9, 14.1, 16.4, 18.6)]
    outline = [(19.3, 14.6), (19.2, 10.2), (20.6, 8.7), (21.2, 6.3), (20.9, 4.0), (19.9, 2.1), (18.2, 0.7), (16.7, 0.1),
               (16.8, -9.7), (11.7, -9.9), (18.9, -25.2), (-12.1, -40.9), (-15.9, -33.7), (-21.5, -36.4), (-28.2, -23.2),
               (-23.1, -20.5), (-26.7, -12.9), (-15.0, -7.6), (-15.4, 12.0), (11.2, 12.0), (11.2, 14.6)]
    mark = ['.......##..',
            '......####.',
            '.....######',
            '......####.',
            '.....######',
            '.....#.##.#',
            '######.##.#',
            '######.##.#',
            '#.#.##.##.#',
            '######.##.#',
            '###########']
    # From George Street, across the road from the entrance.
    return {'o': [s.ring(outline)], 'p': p, 'v': 295, 'g': mark}
