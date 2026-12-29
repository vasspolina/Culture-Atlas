"""Sunaparanta, Goa Centre for the Arts, Altinho, Panaji: a blue and white house on a high basement, four tiled wings round
a court, with many-sided pavilions at the corners of the garden fronts and a double stair down to the lawn.

Sources: the garden view on sgcfa.org (the amphitheatre front and the lawn front together), six photographs on Wikipedia
(court, lawn stair, and the views out from the lawn veranda), Esri from above (coarse: about 0.6 m a pixel), and
OpenStreetMap. Its building (way 1155891454, a single "retail" gable) covers only the north-west wing and part of the court;
the plan here is traced from the aerial view instead, to about 1.5 m, and moved 1.5 m west and 2 m south, the shift that
the house to the south-east needs. The photographs are placed by the road junction beyond the gate at the west corner, which
puts the lawn north-west and the amphitheatre north-east.
Estimated: all heights, from the basement door (2.4 m) in the garden view: main floor 2.9 m, eaves 7.4 m, ridges to 9.8 m.
The south-west and south-east sides were seen only from above. The amphitheatre and the garden walls are left out.

`along` runs north-north-east (bearing 27), from the south-west wing to the amphitheatre front; `out` runs east-south-east,
away from the lawn.
"""
import math


def draw(h):
    s = h.site(27, h.pin[0] - 2.0 / 111320, h.pin[1] - 1.5 / 107270)
    part = h.part
    p = []

    def wing(a0, a1, o0, o1, shape, eave=7.0, top=9.4):
        p.append(part(s.box(a0, a1, o0, o1), 0, eave))
        p.append(part(s.box(a0 - 0.6, a1 + 0.6, o0 - 0.6, o1 + 0.6), eave, top, top - eave - 0.15, shape))

    wing(-9.2, -2.2, -2.0, 20.0, 'hipped')                  # south-west
    wing(12.6, 19.6, -1.0, 18.4, 'hipped')                  # north-east, to the amphitheatre
    wing(-2.2, 12.6, 17.0, 20.0, 'gabled', 5.6, 6.8)        # south-east, narrow and lower
    # North-west: rooms, and the open veranda over the lawn between the two pavilions.
    p.append(part(s.box(-2.2, 12.6, 0.9, 7.4), 0, 6.5))
    p.append(part(s.box(-2.2, 12.6, -1.4, 0.9), 0, 2.9))
    for i in range(6):
        a = -1.2 + i * 2.48
        p.append(part(s.box(a - 0.12, a + 0.12, -1.3, -1.06), 2.9, 6.3))
    p.append(part(s.box(-2.2, 12.6, -1.4, -1.3), 2.9, 3.8))
    p.append(part(s.box(-2.8, 13.2, -1.9, 7.9), 6.3, 9.0, 2.5, 'gabled'))
    p.append(part(s.box(-2.2, 12.6, 7.4, 17.0), 0, 2.4))     # the court lies a little below the main floor

    def pavilion(a, o, r, eave, top):
        ring = lambda q: s.ring([(a + q * math.cos(math.radians(22.5 + 45 * i)), o + q * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])
        p.append(part(ring(r), 0, eave))
        p.append(part(ring(r + 0.2), 2.6, 3.0))
        p.append(part(ring(r + 0.2), eave - 0.5, eave))
        p.append(part(ring(r + 0.7), eave, top, top - eave - 0.1, 'pyramidal'))

    pavilion(16.6, -1.2, 4.2, 7.4, 9.9)                     # the north corner, the one in the photographs
    pavilion(-5.8, -1.8, 3.9, 7.4, 9.7)                     # the west corner, by the gate
    pavilion(18.6, 16.4, 2.7, 7.2, 9.0)                     # the smaller bay at the far end of the amphitheatre front
    # The balcony on that front and its stair, going down towards the north corner.
    p.append(part(s.box(19.6, 21.2, 8.4, 14.2), 0, 2.9))
    p.append(part(s.box(21.0, 21.2, 8.4, 14.2), 2.9, 3.8))
    for i in range(6):
        p.append(part(s.box(19.6, 21.2, 7.5 - 0.9 * i, 8.4 - 0.9 * i), 0, 2.45 - 0.42 * i))
    # The stair to the lawn: a landing, then a flight to each side.
    p.append(part(s.box(4.0, 6.4, -4.4, -1.4), 0, 2.0))
    for i in range(4):
        for a0, a1 in ((6.4 + 0.9 * i, 7.3 + 0.9 * i), (3.1 - 0.9 * i, 4.0 - 0.9 * i)):
            p.append(part(s.box(a0, a1, -4.4, -2.4), 0, 1.6 - 0.4 * i))
    mark = ['...#.......',
            '..###......',
            '.##########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#####.#.###',
            '#.##.....##',
            '#.#.......#']
    o = [(-9.7, -2.0), (-7.0, -5.6), (-4.4, -5.6), (-2.2, -3.4), (-2.2, -1.4), (12.6, -1.4), (12.6, -3.0), (15.0, -5.2), (18.2, -5.2), (20.6, -3.0),
         (20.6, 0.4), (19.6, 1.4), (19.6, 3.0), (21.2, 3.0), (21.2, 17.8), (19.6, 19.0), (12.6, 19.0), (12.6, 20.0), (-9.2, 20.0)]
    # From the garden at the north, where the corner pavilion stands between the two fronts.
    return {'o': [s.ring(o)], 'p': p, 'v': 165, 'g': mark}
