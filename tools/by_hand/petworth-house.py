"""Petworth House, West Sussex: the long stone west front between two pavilions, looking over the park. Built in 1688 for
the 6th Duke of Somerset and altered in the 1870s by Anthony Salvin (Wikipedia). Behind it stand the older chapel range,
the sculpture gallery at the north end and, across the yard, the Servants' House, joined by a covered passage.

Sources: OpenStreetMap's outlines (ways 853698681, 5363773 and 853698680); the Environment Agency's 1 m lidar surface;
photographs of the west front (Flickr 16581107652, 47934948871, 51859884234, 52676868116) and of the east side
(53566128772); Esri's aerial view.
Measured by lidar, above the lawn to the west: parapet 17.0 m, roofs 20 m, the east range's eaves 13.5 m, sculpture gallery
7.8 m with skylights to 10.6 m, Servants' House ridge 10 m and eaves 6.2 m, kitchens about 7 m, passage 5 m.
Estimated: chimneys (22.2 m, lidar catches them only in part) and the cornice bands. The brick tower seen behind the roof in
photographs is the parish church's; it is left out, as are the stables.
`along` runs up the west front to the north (bearing 12.9); `out` runs through the house to the yard and the town, east.
"""
A, O = 12.9, 102.9


def draw(h):
    s = h.site(A)
    p = []

    def add(ring, base, top, roof=0, shape='', down=None):
        q = h.part(ring, base, top, roof, shape)
        q[5] = down
        p.append(q)

    # walls, up to the parapet
    add(s.box(-44.4, -28.4, -13.7, 10.7), 0, 17.0)                         # south pavilion and wing
    add(s.box(-28.4, 39.8, -11.4, 5.0), 0, 17.0)                           # the west front between the pavilions
    add(s.box(39.8, 55.2, -13.2, 14.4), 0, 17.0)                           # north pavilion
    add(s.box(-28.4, -9.6, 5.0, 11.9), 0, 17.0)                            # chapel range
    add(s.box(-9.6, 39.8, 5.0, 11.2), 0, 17.0, 3.4, 'skillion', O)         # its low eaves on the yard side
    # cornices: under the attic, and at the parapet
    for a0, a1, o in ((-44.7, -28.1, -14.05), (-28.1, 39.5, -11.75), (39.5, 55.5, -13.55)):
        add(s.box(a0, a1, o, o + 0.6), 12.6, 13.2)
        add(s.box(a0, a1, o, o + 0.6), 16.5, 17.2)
    for a in (-44.7, 54.9):
        add(s.box(a, a + 0.6, -13.7, 10.7), 16.5, 17.2)
    add(s.box(-1.0, 12.4, -11.7, -11.4), 0, 16.5)                          # the pale three bays with the door
    # roofs: steep slopes to flats
    add(s.ring([(-43.0, -12.4), (-29.6, -12.4), (-29.6, 10.0), (-43.0, 10.0)]), 17.0, 18.6, 1.6, 'mansard')
    add(s.box(-41.6, -28.0, -10.6, 8.6), 17.0, 20.0)
    add(s.box(-28.4, -15.6, -8.0, 8.6), 17.0, 20.0)
    add(s.box(-15.6, -3.0, -8.0, 7.8), 17.0, 18.6)
    add(s.box(-28.4, 40.4, -10.8, -3.0), 17.0, 20.0, 3.0, 'gabled', O)     # the ridge seen from the park
    add(s.box(41.0, 54.0, -12.2, 13.2), 17.0, 18.8, 1.8, 'mansard')
    add(s.box(42.0, 52.4, -10.8, 11.8), 17.0, 20.2)
    # sculpture gallery to the north, with its skylights
    add(s.box(55.2, 62.0, -12.6, 13.6), 0, 7.6)
    add(s.box(62.0, 72.2, -5.7, 5.3), 0, 8.0)
    add(s.box(62.6, 68.0, -2.4, 2.8), 8.0, 10.7)
    for o in (-6.8, 0.6, 8.0):
        add(s.box(56.2, 59.8, o - 2.6, o + 2.6), 7.6, 9.9)
    # chimneys
    for a, o in ((-38.6, 7.0), (-29.6, 7.2), (-23.0, 7.4), (-12.4, 7.0), (-38.4, -3.6), (-20.0, -5.0), (-10.4, -5.0), (-2.8, -5.0),
                 (11.8, -5.2), (19.4, -5.2), (33.0, -4.6)):
        add(s.box(a - 1.0, a + 1.0, o - 0.7, o + 0.7), 17.0, 22.2)
    add(s.box(9.2, 10.8, 5.8, 7.2), 15.0, 20.0)
    add(s.box(29.4, 32.0, 10.0, 12.6), 0, 13.0)                            # chimney breast on the yard side
    add(s.box(29.8, 31.6, 9.4, 11.0), 13.0, 19.6)
    # the passage, the kitchens and the Servants' House
    add(s.box(-19.2, -13.9, 11.9, 34.6), 0, 5.0)
    add(s.box(-19.2, -1.0, 34.6, 47.0), 0, 7.2, 2.4, 'hipped', O)
    add(s.box(-29.2, -6.0, 47.0, 56.0), 0, 6.6, 2.0, 'hipped', O)
    add(s.box(-6.0, 2.9, 38.1, 53.6), 0, 3.2)
    add(s.box(-42.5, -29.4, 56.6, 67.4), 0, 5.2, 1.2, 'hipped', A)
    add(s.box(2.9, 61.7, 37.6, 54.4), 0, 6.0)
    add(s.box(3.5, 61.1, 38.2, 53.8), 6.0, 10.1, 4.1, 'hipped', O)
    o = [(-44.4, -13.7), (-28.4, -13.7), (-28.4, -11.4), (39.8, -11.4), (39.8, -13.2), (61.8, -13.2), (61.8, -5.7), (72.2, -5.7), (72.2, 5.3), (62.3, 5.3),
         (62.3, 14.5), (39.2, 14.4), (39.3, 11.1), (-9.6, 11.1), (-9.6, 11.9), (-13.9, 11.9), (-13.8, 34.2), (-1.2, 33.3), (-0.8, 37.9), (3.0, 37.4),
         (61.7, 37.9), (61.6, 54.6), (2.8, 54.1), (-28.8, 56.6), (-29.6, 67.4), (-42.6, 67.5), (-42.5, 56.5), (-34.9, 56.5), (-29.4, 47.6), (-22.1, 46.9), (-22.1, 38.6),
         (-19.2, 38.4), (-19.2, 11.9), (-23.2, 11.9), (-23.2, 10.7), (-44.4, 10.7)]
    mark = ['..#..#..#..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 102.9, 'g': mark}
