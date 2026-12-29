"""Kluge-Ruhe Aboriginal Art Collection of the University of Virginia, 400 Worrell Drive, Charlottesville: a white country house with grey
gabled roofs, its middle block two storeys high, lower links on both sides, and at each end a wing coming forward around the front lawn.

Measured, from the USGS laser scan of 2015 (VA_ChesapeakeBaySouth_2015), in metres above the lawn at the front door: the plan, and
middle block eaves 7.0, ridge 11.0; north link eaves 6.0, ridge 8.1; south link ridge 7.9; south cross wing ridge 7.9; the low wing before it
ridge 4.55; north wing eaves 5.4, ridge 7.95; flat corridors 4.2 to 4.3; the round room at the north-west corner 4.0, its cone 5.2.
The plan was moved 0.4 m to sit on OpenStreetMap's outline (way 1072443278), which it matches.
Taken from photographs: the porch's two columns, the links' dormers (their places and size), the south link's eaves (4.8).
The low wing's eaves (1.3) are measured at the lawn; on its far side the ground drops 2.8 m, which is left out, as are all chimneys.
Seen: the front only, from several places; the back only in the scan and from the air.

`along` runs east-south-east, out of the front door to the lawn (bearing 107.7); `out` runs south; 0, 0 is 38.025306, -78.442606.
"""


def draw(h):
    s = h.site(107.7, 38.025306, -78.442606)

    def box(a0, a1, o0, o1):
        return s.box(a0 - .4, a1 - .4, o0 - .2, o1 - .2)

    def part(ring, base, top, roof=0, shape='', across=0):
        q = h.part(ring, base, top, roof, shape)
        q[6] = across
        return q
    p = [
        part(box(-8.2, 2, -2.3, 14.4), 0, 11, 4, 'gabled'),              # the middle block
        part(box(-5.2, 1.2, -7.9, -2.3), 0, 8.1, 2.1, 'gabled', 1),      # north link, and the flat strip behind it
        part(box(-7.6, -5.2, -10.5, -2.3), 0, 4.3),
        part(s.circle(-6.3, -12.7, 3.1, 20), 0, 5.2, 1.2, 'cone'),       # the round room
        part(box(-4.4, 6.6, -14.6, -10.8), 0, 4.2),                      # corridor to the north wing
        part(box(-5.2, -3.6, -10.8, -7.9), 0, 4.2),
        part(box(6.6, 17.2, -15.4, -9.7), 0, 7.95, 2.55, 'gabled'),      # north wing
        part(box(-5.2, 1.3, 14.4, 22.2), 0, 7.9, 3.1, 'gabled'),         # south link
        part(box(-5.2, 4.4, 22.2, 28.2), 0, 7.9, 3.1, 'gabled'),         # south cross wing
        part(box(4.4, 13.3, 22.6, 28.3), 0, 4.55, 3.25, 'gabled'),       # the low wing before it
        # The porch: step, two columns, gable.
        part(box(2, 3.3, 5.1, 7.5), 0, .45),
        part(box(2, 3.4, 4.9, 7.7), 3, 4.4, .75, 'gabled', 1),
    ]
    for o in (5.3, 7.3):
        p.append(part(s.circle(2.7, o - .2, .16, 10), .45, 3))
    # Dormers of the two links.
    for o, z in ((-6.6, 6), (-4, 6), (17.7, 4.8), (19.6, 4.8)):
        p.append(part(box(-1.6, 1, o - .7, o + .7), z, z + 1.75, .6, 'gabled'))
    r = [(-8.2, -2.3), (-7.6, -2.3), (-7.6, -9.9), (-8.9, -11.2), (-9.3, -12.9), (-8.6, -14.6), (-6.8, -15.7), (-4.8, -15.5), (-4, -14.6),
         (6.6, -14.6), (6.6, -15.4), (17.2, -15.4), (17.2, -9.7), (6.6, -9.7), (6.6, -10.8), (-3.6, -10.8), (-3.6, -7.9), (1.2, -7.9),
         (1.2, -2.3), (2, -2.3), (2, 5.1), (3.3, 5.1), (3.3, 7.5), (2, 7.5), (2, 14.4), (1.3, 14.4), (1.3, 22.2), (4.4, 22.2), (4.4, 22.6),
         (13.3, 22.6), (13.3, 28.3), (4.4, 28.3), (4.4, 28.2), (-5.2, 28.2), (-5.2, 14.4), (-8.2, 14.4)]
    # The front: a long roof over two storeys and a small porch, lower links at the sides.
    mark = ['...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [s.ring([(a - .4, o - .2) for a, o in r])], 'p': p, 'v': 262, 'g': mark}
