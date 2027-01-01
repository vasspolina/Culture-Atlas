"""The Erin Arts Centre, Port Erin: a stone Methodist chapel with a corner tower, turned into an arts centre in 1971, and the
low slate-roofed rooms with an eight-sided red lantern added beside its door.

Plan: OpenStreetMap's outline (way 79396353, named Erin Arts Centre, from the island government's aerial imagery), 21 by 43 m,
which the Esri aerial matches; the lantern's place is from the aerial.
No height is published. Read from the photographs of the entrance yard (the centre's own site, Visit Isle of Man, Manx
Shopfronts), against a man standing by the bronze door: the door about 4 m, the chapel's eaves about 7.5 m and its gable
about 12.5 m, the tower a little higher with its cap (14.5 m), the low rooms 3.2 m to the eaves and 5.5 m to the ridge, the
lantern about 8 m. Estimated: the rooms north of the chapel (6.5 m), seen only in the aerial.
Left out: the ridge tiles, the yard walls and steps.
`along` runs east, `out` runs south to the entrance yard; Victoria Square's street is on the north side.
"""


def draw(h):
    s = h.site(90)

    def roof(a0, a1, o0, o1, base, top, rise, shape):
        return [[s.box(a0, a1, o0, o1)], base, top, rise, shape, None, 0]
    p = [
        roof(-9.5, 6, -9.3, 9.8, 0, 12.5, 5, 'gabled'),           # the chapel, its gable and door to the south
        h.part(s.box(6, 9.2, -9.3, 5), 0, 5),                      # its east side
        h.part(s.box(5, 9.6, 5, 9.6), 0, 12.5),                    # the tower
        roof(4.8, 9.8, 4.8, 9.8, 12.5, 14.5, 2, 'pyramidal'),
        h.part(s.box(-5.9, 1.7, 9.3, 11.7), 0, 4.5),               # round the bronze door
        roof(-9.9, 6.8, -17.5, -9.3, 0, 6.5, 2.5, 'hipped'),       # the rooms to the north
        roof(2, 11, 9.8, 24.2, 0, 5.5, 2.3, 'hipped'),             # the low rooms
        [[s.circle(6.5, 17, 1.9, 8)], 5, 8, 1, 'cone', None, 0],    # the lantern
    ]
    o = [(11.1, 24.0), (10.6, 9.2), (9.7, 9.2), (9.0, -9.3), (6.9, -9.2), (6.7, -15.1), (5.5, -15.0), (5.3, -18.4), (1.7, -18.2),
         (1.8, -17.5), (-5.4, -17.2), (-5.4, -16.1), (-9.9, -15.9), (-9.0, 9.4), (-6.0, 9.3), (-5.9, 11.7), (1.7, 11.4), (2.2, 24.4)]
    # The chapel gable and tower, the lantern on the low roof beside them.
    mark = ['...#.......',
            '..###.##...',
            '.#####.#...',
            '#######.#..',
            '###.#####..',
            '##...####.#',
            '##...#####.',
            '##...######',
            '##...######']
    return {'o': [s.ring(o)], 'p': p, 'v': 20, 'g': mark}
