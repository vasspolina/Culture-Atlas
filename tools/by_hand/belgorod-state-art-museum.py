"""Belgorod State Art Museum, ul. Pobedy 77, Belgorod: the building the museum moved into in 2007.

A long buff and mosaic-faced range beside the street, ending at the crossing in a square entrance pavilion under a tall
green hipped roof. A round turret with a yellow and green cone stands in the angle where the long range steps back.

Measured: the plan, from OpenStreetMap (way 102522473), checked against satellite imagery. Estimated: every height,
scaled from two photographs (a person by the entrance corner, the known plan widths): eaves 15 m, pavilion roof 20.5 m,
cone 20 m, south porch 11 m. The roofs' ridges are placed from the satellite picture. Moving date: culture.ru.
Seen: the north-east corner, the whole east side, and from above; not the west side.

`along` runs north-north-east with the long range (bearing 12.7), `out` runs east, towards the street.
"""


def draw(h):
    s = h.site(12.7, 50.59305556, 36.58666667)
    part, box = h.part, s.box
    p = [
        # The long range and its roof, with the cross roof on the west side.
        part(box(-65.7, 2.2, -8.8, 17.5), 0, 14.5),
        part(box(-65, -8, -8.6, 17.3), 14.5, 17.2, 2.7, 'hipped'),
        part(box(-27, -17, -8.6, 8), 14.5, 17.4, 2.9, 'hipped'),
        # The three-storey wing on the north street, with its two hipped roofs.
        part(box(-10, 5.3, -3.2, 16.5), 0, 14.7),
        part(box(-10, 5.3, -3.2, 7), 14.7, 17.8, 3.1, 'hipped'),
        part(box(-10, 5.3, 6, 16.5), 14.7, 18, 3.3, 'hipped'),
        # The lower projecting piece with the oval window, flat behind a railing.
        part(box(-28.8, -14.4, 14, 26.9), 0, 14.4),
        part(box(-28.6, -14.4, 26.2, 26.7), 14.4, 15.1),
        part(box(-28.6, -28.1, 19, 26.7), 14.4, 15.1),
        # The entrance pavilion: cornice, then the tall roof.
        part(box(-14.3, 2.4, 14, 29.7), 0, 14.4),
        part(box(-14.7, 2.8, 13.6, 30.1), 14.4, 15),
        part(box(-14.7, 2.8, 11, 30.1), 15, 20.5, 5.5, 'hipped'),
        part(box(-11.4, -.6, 29.7, 30.3), 0, 9.4),
        part(box(-12.5, .5, 29.7, 32), 0, .8),
        # The dormers on the pavilion's east and north slopes.
        part(box(-7.8, -4.2, 26.6, 29.2), 15, 17.2, 1.3, 'round'),
        part(box(-1, 1.9, 20.2, 23.8), 15, 17.2, 1.3, 'round'),
        # The round turret in the angle.
        part(s.circle(-30, 19.2, 4.9), 0, 16.8),
        part(s.circle(-30, 19.2, 5.2), 16.8, 20, 3.2, 'cone'),
        # The south end: the porch with its raised slab, and the box above the roof.
        part(box(-68.3, -54.6, 11.3, 21.2), 0, 10.2),
        part(box(-69, -57, 11, 22.2), 10.2, 11),
        part(box(-65.7, -60, 8, 14.5), 14.5, 19),
    ]
    p[14][6] = p[15][6] = 1     # the dormers' arches face outwards
    outline = s.ring([(2.2, -8.8), (-65.7, -8.8), (-65.7, 11.3), (-68.4, 11.3), (-68.4, 21.2), (-54.6, 21.2), (-54.6, 17.5),
                      (-28.8, 17.5), (-28.8, 26.9), (-14.4, 26.9), (-14.4, 29.7), (2.4, 29.7), (2.4, 16.5), (5.3, 16.5),
                      (5.3, -3.2), (2.2, -3.2)])
    # The entrance front: the tall roof, three round windows, the arch.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '#.........#',
            '#.#..#..#.#',
            '#.........#',
            '#...###...#',
            '#..#...#..#',
            '#..#...#..#',
            '####...####']
    return {'o': [outline], 'p': p, 'v': 238, 'g': mark}
