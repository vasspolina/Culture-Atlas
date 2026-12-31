"""The Meffan (Meffan Institute), 20 West High Street, Forfar: museum and art gallery, opened in 1898 as library, museum and hall.

A flat two-storey stone front in the row on the street, behind its parapet two parallel slate roofs joined in the middle, and a
lower top-floor gallery with a wide pale roof behind.
Measured: the plan of the walls and all levels (Scottish Government 1 m lidar, phase 1, 2011-12, above the pavement in front,
59.0 m above sea), which agrees with the Esri aerial: parapet 9.6 m, ridges 12.3 and 12.1, valley 8.0, link 10.5, back hall 5.2 at
the eaves and 6.6 at its ridge. OpenStreetMap's outline is right to about 1 m.
Seen: the street front, in three photographs. The back is known from the aerial and the survey only.
A guess: that the small 7.6 m block in the corner between the hall and the west neighbour is the neighbour's, as OpenStreetMap maps
it; it is not drawn.
Left out: the vent turret on the front ridge, chimneys, windows and the doorway's arch.

`along` runs north-east with the front, `out` south-east to West High Street, in metres.
"""


def draw(h):
    b = 62
    s = h.site(b, 56.6441, -2.8895)
    part = h.part

    def box(a0, a1, o0, o1, base, top, roof=0, shape='', falls=None):    # falls: bearing the roof falls towards
        q = part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = falls
        return q

    hall = [(-5.2, -18.2), (6.5, -18.2), (6.5, -4.7), (-4.3, -4.7)]
    p = [
        # The front range behind its parapet, the range behind that, and the roof that joins them.
        box(-8.4, 6.4, 13.9, 14.5, 0, 9.6), box(-8.4, 6.4, 4.5, 13.9, 0, 12.3, 3.6, 'gabled', b + 90),
        box(-8.4, 6.4, -4.7, 4.5, 0, 12.1, 3.6, 'gabled', b + 90),
        box(-3.4, 1.2, 1.5, 7.5, 7.5, 10.5, 2.3, 'gabled', b),
        # The hall at the back.
        part(s.ring(hall), 0, 6.6, 1.4, 'gabled'),
    ]
    p[-1][5] = b
    outline = [(-8.4, 14.5), (-8.4, -4.7), (-4.3, -4.7), (-5.2, -18.2), (6.5, -18.2), (6.5, -4.7), (6.4, -4.7), (6.4, 14.5)]
    mark = ['...........',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '########.##',
            '#.#.#.#...#',
            '#.#.#.#...#',
            '#######...#',
            '...........']
    # From West High Street.
    return {'o': [s.ring(outline)], 'p': p, 'v': 332, 'g': mark}
