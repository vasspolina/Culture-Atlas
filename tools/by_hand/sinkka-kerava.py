"""Art and Museum Centre Sinkka, Kultasepankatu 2, Kerava: a two-storey brick block under one broad tiled roof with clipped (half-hipped) ends,
cut across the middle by a glazed cross gable that shows on both long sides; the street door is beside it under a glass canopy.

Measured: every roof, from the National Land Survey of Finland's open laser scans (2018 and 2020), above the pavement of Kultasepankatu (42.6 m
above sea): ridge 10.6 m, eaves 7.2, clipped ends 9.3, cross gable 10.5, canopy 3.8, the low strip at the back 3.4. OpenStreetMap's outline has the
right size and lies within 1 m. Estimated from photographs: the depth of the eaves (0.6 m). Architect and year: not found.
Not drawn: the covered walk that leads from the back to the house next door, roof vents, the painted walls.

`along` runs north with the street front (bearing 10), `out` east, towards the street.
"""


def draw(h):
    s = h.site(10, 60.400949, 25.108663)
    p = [h.part(s.box(-29.6, 9.3, -8.0, 11.2), 0, 7.4),
         [[s.box(-30.2, 9.9, -8.6, 11.8)], 7.2, 10.6, 3.4, 'half-hipped', 100, 0],
         # the glazed cross gable, its ridge running from front to back
         h.part(s.box(-14.2, -6.6, -8.2, 11.4), 0, 8.0),
         [[s.box(-14.6, -6.2, -8.8, 12.0)], 7.9, 10.5, 2.6, 'gabled', 10, 0],
         # the low strip along the back, and the canopy over the door
         h.part(s.box(-19.0, -0.8, -10.0, -8.0), 0, 3.4),
         h.part(s.box(-5.8, -0.8, 11.2, 12.8), 3.5, 3.8)]
    mark = ['....###....', '.#########.', '###########', '###########', '#.#.#.#.#.#', '#.#.#.#.#.#', '#####.#####', '#...#.#...#', '#...#.#...#']
    return {'o': [s.box(-29.6, 9.3, -10.0, 11.2)], 'p': p, 'v': 245, 'g': mark}
