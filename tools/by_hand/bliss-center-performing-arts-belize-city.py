"""Bliss Centre for the Performing Arts, Southern Foreshore, Belize City: the Bliss Institute of 1955 rebuilt and
enlarged in 2003-04 as the theatre and offices of the National Institute of Culture and History. A two-storey round
foyer stands at the south-east corner, a glazed two-storey front runs north from it to a slab pier that carries the
name, and the concrete theatre rises behind in steps to the stage tower at the north end.

The ground is OpenStreetMap's (way 295592920 and its parts, 1249358015-19), which Esri World Imagery bears out to
about 3 m. The front comes from photographs taken across Haulover Creek and from the Southern Foreshore, all with
"The Bliss" and the centre's mark on the pier (guidetobelize.info, Alamy, ambergriscaye.com, sanpedrosun.com).
Nothing is published for the heights. Read from the photographs: the round foyer and the front, two floors, 9 m
(storeys and parked cars); the pier 10 m; the stage tower a little over twice the front, 19 m to its walls. Estimated:
the two steps of the auditorium roof (15 and 12 m) and the south block (16 m), read from one view across the water;
the west offices from the levels OpenStreetMap gives (3, 2 and 1). Where the steps divide is read from the aerial
picture, to about 2 m. The roofs of the tower and the steps slope (green sheet in the photographs); they are drawn
falling east.

`along` runs east, `out` runs south, both from the pin.
"""
import math


def draw(h):
    s = h.site(90)
    p = []

    def add(pts, z0, z1, roof=0, shape=''):
        p.append(h.part(s.ring(pts), z0, z1, roof, shape))

    def box(a0, a1, o0, o1, z0, z1):
        add([(a0, o0), (a1, o0), (a1, o1), (a0, o1)], z0, z1)

    # The west offices: three floors, two, one.
    add([(-9.0, 21.4), (-23.8, 19.4), (-21.1, -1.0), (-15.0, -0.2), (-16.4, 10.8), (-7.8, 11.9)], 0, 11)
    add([(-15.0, -0.2), (-14.4, -4.0), (-3.9, -2.6), (-5.5, 1.1), (-7.8, 11.9), (-16.4, 10.8)], 0, 7.5)
    add([(-16.5, -0.4), (-15.7, -6.2), (-3.6, -4.5), (-3.9, -2.6), (-14.4, -4.0), (-15.0, -0.2)], 0, 4)

    # The theatre: the stage tower at the north end, the auditorium stepping down south of it, the south block.
    def west(o):        # the slanted west wall
        return -3.0 - (o + 8.0) * 5.9 / 28.9
    tower = [(west(-7.6), -7.6), (12.5, -5.4), (12.5, 2.5), (west(2.5), 2.5)]
    add(tower, 0, 19)
    p.append(s.slope((tower[1], tower[2]), (tower[0], tower[3]), 19, 21.5))
    for o0, o1, z in ((2.5, 8.5, 15), (8.5, 13.5, 12)):
        ring = [(west(o0), o0), (12.5, o0), (12.5, o1), (west(o1), o1)]
        add(ring, 0, z)
        p.append(s.slope((ring[1], ring[2]), (ring[0], ring[3]), z, z + 1.5))
    add([(west(13.5), 13.5), (9.2, 13.5), (8.2, 21.9), (-8.9, 20.9)], 0, 16)
    add([(8.2, 21.9), (9.2, 13.5), (12.5, 13.5), (12.2, 24.2)], 0, 9)

    # The front: two glazed floors between the round foyer and the pier with the name.
    add([(12.5, -5.6), (14.0, -6.4), (21.2, -5.2), (20.2, 8.9), (12.5, 12.5)], 0, 9)
    add([(21.2, -5.2), (22.8, -4.9), (22.1, 1.5), (20.7, 1.4)], 0, 10)
    # The round foyer: the upper floor on fins over a drawn-back ground floor.
    c, r = (19.0, 17.3), 8.3
    p.append(h.part(s.circle(c[0], c[1], r), 3.8, 9))
    p.append(h.part(s.circle(c[0], c[1], 6.6), 0, 3.8))
    for t in range(-40, 151, 19):
        a, o = c[0] + 7.9 * math.cos(math.radians(t)), c[1] + 7.9 * math.sin(math.radians(t))
        box(a - .3, a + .3, o - .3, o + .3, 0, 3.8)

    outline = [s.ring([(-23.8, 19.4), (-9.0, 21.4), (-8.9, 20.9), (12.2, 24.2), (13.1, 23.1), (13.9, 23.9),
                       (16.4, 25.1), (19.2, 25.5), (21.9, 24.9), (24.3, 23.4), (26.0, 21.3), (27.0, 18.7),
                       (27.1, 16.2), (26.5, 13.9), (25.2, 11.8), (23.4, 10.2), (21.2, 9.1), (20.2, 8.9), (21.3, 1.4),
                       (22.1, 1.5), (22.8, -4.9), (14.0, -6.4), (13.9, -5.6), (-3.0, -8.0), (-3.6, -4.5),
                       (-15.7, -6.2), (-16.5, -0.4), (-21.1, -1.0)])]
    # Seen across the creek: the round foyer on the left, the steps rising to the stage tower on the right.
    mark = ['.......####',
            '.....######',
            '...########',
            '.##########',
            '.##########',
            '###########',
            '#.#.#######',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###']
    return {'o': outline, 'p': p, 'v': 285, 'g': mark}
