"""Scottsdale Museum of Contemporary Art (SMoCA), 7374 East 2nd Street, Scottsdale (Will Bruder, opened 1999: a
complete retrofit of a 1976 five-screen cinema; James Turrell's skyspace Knight Rise in the sculpture garden).

The museum has a building of its own, so it is drawn (the organisation rule asks for no drawing only where a record
rents space in someone else's building). Sources: OpenStreetMap way 325279608, tagged with the museum's name and
Wikidata item, whose centre is the record's pin; an Esri World Imagery aerial view (zoom 19), which shows the same
plan: a tall flat-roofed box of about 24 by 49 m where the cinema's auditoria were, a low strip along its west side,
a lower block on its east side with a rounded north end, a lower block south of that, and a round structure with an
open centre at the south-east corner by 2nd Street, the skyspace. Wikipedia and the architect's and museum's own
pages give no dimensions. Plan figures come from the mapped outline, which matches the aerial view to about 2 m. All
heights are estimates (no published figures, no usable photograph of the exterior was found): the auditorium box
8.5 m, typical for a 1970s multiplex, the east blocks 6.5 and 5.5 m, the west strip 4.5 m, the skyspace 4.5 m.

`along` runs east along 2nd Street, `out` runs south towards it; the frame's origin is the pin. 2nd Street's north
kerb is at about out = 37. The camera looks north-north-west (v = 330), at the 2nd Street front and the garden side.
"""


def draw(h):
    s = h.site(90)                # along = east, out = south
    part = h.part

    def box(e0, e1, n0, n1):      # east and north in metres, as the mapped outline was measured
        return s.box(e0, e1, -n1, -n0)

    # The mapped outline (OpenStreetMap way 325279608), corner by corner, in east/north metres from the pin.
    ring = [(-15.1, 22.2), (6.1, 22.1), (7.8, 20.2), (7.8, 13.9), (9.9, 14.0), (9.6, 16.6), (10.5, 18.8),
            (12.2, 20.1), (14.8, 20.5), (16.6, 20.3), (18.3, 19.0), (19.2, 17.3), (20.1, 11.1), (20.8, 2.9),
            (21.0, -6.6), (15.3, -6.7), (15.5, -20.8), (14.3, -21.6), (6.0, -21.5), (6.3, -25.2), (4.8, -26.5),
            (-15.3, -26.5), (-16.7, -25.3), (-16.5, -13.9), (-17.2, -15.0), (-18.1, -15.8), (-19.3, -15.6),
            (-20.2, -15.2), (-20.4, -13.7), (-21.0, -2.9), (-20.6, 5.6), (-16.6, 5.6), (-16.5, 21.1)]
    outline = s.ring([(e, -n) for e, n in ring])

    p = []
    # The former auditoria: one tall plain box, the galleries.
    hall = [(-15.1, 22.2), (6.1, 22.1), (7.8, 20.2), (7.8, -21.5), (6.3, -25.2), (4.8, -26.5), (-15.3, -26.5),
            (-16.7, -25.3), (-16.5, 21.1)]
    p.append(part(s.ring([(e, -n) for e, n in hall]), 0, 8.5))
    # The low service strip along the west side.
    p.append(part(box(-20.8, -16.5, -15.2, 5.6), 0, 4.5))
    # The east block with its rounded north end.
    lobe = [(7.8, -6.6), (21.0, -6.6), (20.8, 2.9), (20.1, 11.1), (19.2, 17.3), (18.3, 19.0), (16.6, 20.3),
            (14.8, 20.5), (12.2, 20.1), (10.5, 18.8), (9.6, 16.6), (7.8, 14.0)]
    p.append(part(s.ring([(e, -n) for e, n in lobe]), 0, 6.5))
    # The lower block south of it, towards 2nd Street.
    p.append(part(box(7.8, 15.4, -21.4, -6.6), 0, 5.5))
    # Knight Rise: a round room open to the sky, in the garden at the south-east corner.
    ka, ko = 13.1, 25.7
    p.append(part(s.arc(ka, ko, 1.6, 3.7, 0, 360, 36), 0, 4.5))

    return {
        'o': [outline, s.circle(ka, ko, 3.7, 24)],
        'p': p,
        'v': 330,
        'g': [
            '...........',
            '...........',
            '######.....',
            '######.....',
            '#######....',
            '#######.###',
            '#######.###',
            '#######.###',
            '#######..##',
            '#######.#.#',
            '###########',
        ],
    }
