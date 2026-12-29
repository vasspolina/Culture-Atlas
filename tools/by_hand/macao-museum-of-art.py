"""Macao Museum of Art, Avenida Xian Xing Hai: the long museum block of the Macao Cultural Centre, which opened in 1999.

A thin bar of metal-clad and stone walls under one flat roof slab, its street side split by a tall opening where stairs
and escalators climb to the door, a glass gallery along the plaza side, and a lower tapering end toward the pool.
The plan is OpenStreetMap's (relation 10677169); the glass wedge on the plaza, which it leaves out, is read off Esri
World Imagery, as are the slab's length and the plant on it. The shape comes from photographs on Flickr of the street
side, the plaza side and the north end, one of them from high up to the north. Where the opening falls along the street
is worked out from the row of evenly spaced flagpoles in front. Estimated: the heights. The slab, about 28.5 m, is scaled
from the 23 m wide north wall and from its shadow beside the 20.8 m that OpenStreetMap gives the Handover Gifts Museum;
the glass is about three quarters of it. The auditorium building across the plaza is not the museum and is left out.

`along` runs south with the street front (bearing 157.9), `out` runs west to the street; both from the record's pin.
"""


def draw(h):
    s = h.site(157.9, 22.1888601, 113.5545978)
    b, part = s.box, h.part
    p = []

    def add(a0, a1, o0, o1, z0, z1):
        p.append(part(b(a0, a1, o0, o1), z0, z1))

    # The north wall, clad, with its tall slot near the street.
    add(-38, -35.5, -11.5, 5.5, 0, 28)
    add(-38, -35.5, 5.5, 9.2, 21.5, 28)
    add(-38, -35.5, 9.2, 11.6, 0, 28)
    # The north block, and the clad screen that hangs in front of it on the street.
    add(-35.5, 12, -11.5, 8.6, 0, 27.3)
    add(-33.5, 12, 8.6, 10.6, 4.6, 25)
    # The opening: a bridge of glass across the back, the stairs up to the plaza level, the pier beside them.
    add(12, 28, -11.5, 0, 10, 26)
    add(12, 28, -11.5, 0, 0, 4.5)
    for k in range(6):
        add(14, 24.5, 1.5 * k, 1.5 * (k + 1), 0, 4.5 * (6 - k) / 6.5)
    add(24.5, 25.3, 0, 10, 0, 3.4)
    add(25.6, 27, .5, 3.5, 0, 26.5)
    # The south block, over shop windows set back at street level, then its tapering end over a stone base.
    p.append(part(s.ring([(28, -11.5), (49, -11.5), (49, -6), (84.5, .8), (84.5, 9.5), (28, 9.5)]), 0, 4.6))
    p.append(part(s.ring([(28, -11.5), (49, -11.5), (49, 11.6), (28, 11.6)]), 4.6, 27.2))
    p.append(part(s.ring([(49, -7.2), (86.1, .2), (86.1, 11.6), (49, 11.6)]), 7.5, 26.4))
    p.append(part(s.ring([(49, -5.6), (84.6, 1.8), (84.6, 11.6), (49, 11.6)]), 4.6, 7.5))
    # The parapet round that end, a step above its roof.
    add(49, 86.1, 11, 11.6, 26.4, 27.4)
    add(85.5, 86.1, .4, 11.6, 26.4, 27.4)
    # The roof slab, out over the street side, and the plant on it.
    add(-38, 47, -11.5, 12.8, 27.3, 28.5)
    add(-32, 2, -7, 6.5, 28.5, 30)
    # The glass gallery on the plaza: a wedge, widest at the north end, with the open stair on its corner.
    p.append(part(s.ring([(-36.5, -11.5), (-36.5, -23.4), (47, -12), (47, -11.5)]), 0, 21))
    p.append(part(s.ring([(-36.8, -22.6), (-36.8, -23.8), (47, -12.4), (47, -11.6)]), 21, 21.6))
    add(-39.5, -36.5, -22.6, -19.6, 0, 16.5)
    outline = [s.ring([(-38, 11.6), (-38, -11.5), (-36.5, -11.5), (-36.5, -23.4), (47, -12), (49, -11.5), (49, -7.2), (86.1, .2),
                       (86.1, 11.6)])]
    # The street side: the slab, two clad blocks with their slits, the opening with its stairs between them.
    mark = ['#########..',
            '###########',
            '####..#####',
            '#..#..#...#',
            '####..#####',
            '#..#..#...#',
            '####..#####',
            '.....#.....',
            '#.#.##.#.#.',
            '###########']
    return {'o': outline, 'p': p, 'v': 95, 'g': mark}
