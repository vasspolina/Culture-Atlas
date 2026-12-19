"""Stavanger kunstmuseum (until 2010 Rogaland kunstmuseum), Henrik Ibsens gate 55, at the south end of Mosvannsparken
(Per Faltinsen; the museum moved in in 1992).

A low brick building on the west shore of Mosvatnet, along Henrik Ibsens gate: a long wing on the road, a block of
top-lit galleries behind it with a curved east side, and, at the north end facing the park, two round pieces: the
glass dome of the foyer (cafe, reception and shop) and a larger octagonal hall with a glazed roof. Sources: the
museum's own photographs of the dome from the park side ("Stavanger-kunstmuseum-Elisabeth-Tonnessen.jpg" and
"Stavanger-kunstmusem-Mosvannsparken-LokenAarstad.jpg" on stavangerkunstmuseum.no), the interior of the dome on
Wikimedia Commons ("Rogaland Kunstmuseum.jpg"), and Esri World Imagery from straight above, which shows the octagon,
the dome with its white cap, a glazed spine running south-east from the dome, and eight square roof lights in rows
over the galleries. No dimensions are published.

Plan positions come from OpenStreetMap's outline (way 87989792, "Stavanger kunstmuseum"), which fits the aerial view;
the octagon was redrawn as a regular octagon from the aerial view (13.3 m to its corners), about 3 m south-east of
where the mapped outline puts it, which then meets the mapped corner where the octagon joins the road wing. The dome's
circle (9.2 m radius) is the curve of the mapped outline. Estimated from the photographs, taking the revolving door
at about 2.8 m: the dome 10 m high, rising nearly upright for its first 3 m; the low wings beside it 5.5 m; the road
wing and the galleries 7.5 m, with roof lights 1.2 m above; the glazed spine 9 m; the octagon's brick walls 9 m,
with a sloping glazed ring and a low glass top to about 13 m (the octagon is seen only from above and at the edge of
one photograph, so its heights are the least certain).

`along` runs south-south-east (bearing 151.5) down Henrik Ibsens gate, from the park end to the south end; `out` runs
west-south-west, towards the road. The road wing's face is at out = 28.3; the north end of the main block at
along = -32.4 and the south end at 32.6. The pin stands on the building, in the link behind the dome.
"""
import math

WING = 7.5     # the road wing and the galleries
LOW = 5.5      # the link round the dome


def draw(h):
    s = h.site(151.5)
    part = h.part
    p = []

    # The octagon: middle and corners from the aerial view.
    oa, oo, R = -36.0, 5.6, 13.3
    def octagon(r):
        return s.ring([(oa + r * math.cos(math.radians(168.5 - 45 * k)), oo + r * math.sin(math.radians(168.5 - 45 * k)))
                       for k in range(8)])
    # The dome's circle, from the mapped outline.
    da, do, dr = -10.8, -6.2, 9.2

    # The ground the building covers: the mapped outline, with the octagon redrawn.
    outline = s.ring([
        (-4.2, -12.5), (-5.2, -13.5), (-7.2, -14.6), (-9.7, -15.3), (-10.9, -15.4), (-12.0, -15.3), (-13.4, -15.0),
        (-14.5, -14.6), (-16.6, -13.5), (-18.3, -11.8), (-19.1, -10.6), (-19.6, -9.6), (-20.2, -7.1), (-20.2, -5.2),
        (-28.65, -5.49), (-38.65, -7.43), (-47.09, -1.74), (-49.03, 8.25), (-43.34, 16.69), (-33.35, 18.63),
        (-32.4, 18.0), (-32.4, 24.8), (-32.3, 28.4), (32.7, 28.2), (32.7, 16.5), (32.6, -2.3), (32.4, -4.5),
        (34.1, -6.2), (32.5, -8.0), (32.4, -26.3), (32.1, -27.6), (28.1, -29.0), (25.4, -29.5), (22.7, -29.9),
        (19.9, -29.8), (17.0, -29.4), (13.9, -28.6), (10.3, -27.3), (7.8, -26.1), (6.0, -24.8), (4.1, -23.2),
        (1.8, -20.8), (0.5, -19.2), (-2.5, -14.6)])

    # The road wing, the whole length of Henrik Ibsens gate.
    p.append(part(s.box(-32.4, 32.7, 16.5, 28.3), 0, WING))
    # The galleries: from the road wing to the curved east side.
    p.append(part(s.ring([
        (2.0, 16.5), (32.6, 16.5), (32.5, -8.0), (32.4, -26.3), (32.1, -27.6), (28.1, -29.0), (25.4, -29.5),
        (22.7, -29.9), (19.9, -29.8), (17.0, -29.4), (13.9, -28.6), (10.3, -27.3), (7.8, -26.1), (6.0, -24.8),
        (4.1, -23.2), (2.0, -21.0)]), 0, WING))
    # The low link round the dome, between the octagon and the galleries.
    p.append(part(s.ring([
        (-32.4, 16.5), (2.0, 16.5), (2.0, -21.0), (0.5, -19.2), (-2.5, -14.6), (-4.2, -12.5), (-20.2, -5.2),
        (-28.6, -5.5), (-32.4, -6.0)]), 0, LOW))
    # The glazed spine running south-east from the dome over the galleries, on the dome's axis.
    p.append(part(s.box(-2.0, 32.6, -7.5, -2.5), 0, 9.0, 1.5, 'round'))
    # The eight roof lights over the galleries, in rows 10 m apart.
    for a, o in ((8.0, 2.1), (18.0, 2.1), (28.3, 2.1), (7.6, 12.8), (17.5, 12.8), (28.3, 12.8), (18.8, -12.2),
                 (29.0, -12.2)):
        p.append(part(s.box(a - 2.4, a + 2.4, o - 2.4, o + 2.4), WING, WING + 1.2))

    # The foyer's glass dome: nearly upright for 3 m, then curving to a flattened top at 10 m.
    p.append(part(s.circle(da, do, dr), 0, 3.0))
    p.append(part(s.circle(da, do, dr - 0.2), 3.0, 10.0, 7.0, 'dome'))

    # The octagonal hall: brick walls, a flat edge, a sloping glazed ring stepping in, and a low glass top.
    p.append(part(octagon(R), 0, 9.0))
    p.append(part(octagon(10.6), 9.0, 10.2))
    p.append(part(octagon(9.6), 10.2, 11.3))
    p.append(part(octagon(8.6), 11.3, 12.2))
    p.append(part(octagon(8.0), 12.2, 13.2, 1.0, 'pyramidal'))

    # Its mark: the glass dome between its low wings, as seen from the park.
    mark = ['...........',
            '....###....',
            '..#######..',
            '.#.#.#.#.#.',
            '.#########.',
            '##.#.#.#.##',
            '###########',
            '####...####',
            '####...####']
    # Seen from the park to the north-east, as in the photographs: the camera looks south-west at the dome.
    return {'o': [outline], 'p': p, 'v': 210, 'g': mark}
