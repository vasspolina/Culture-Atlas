"""Museum of Gloucester, Brunswick Road: the Price Memorial Hall by F. S. Waller (1890s, a lecture hall), the city's museum
since 1902, with its first floor put in in 1957-58 (the listing text and the building's history).

A long stone hall on the street: a blank ground floor as a podium, five tall windows above, a parapet, a shaped gable over
the middle bay, an eight-sided cupola at each end of the front and a larger one on the ridge. Behind it a second range with
a ridge of its own. To the left the recessed entrance bay with its hooded doorway, then a flat-roofed wing.

Measured: the outline (OpenStreetMap way 1034092125) and the roof levels (Environment Agency 1 m lidar, moved 1.2 m north-east
to fit the outline), above the Brunswick Road pavement. Estimated from two photographs of the street front: the cupolas,
the gable's top, the cornice lines and the doorway. The back is known only from above. The county library
next door is not drawn.

`along` runs with Brunswick Road to the north-east (bearing 38), `out` towards the street.
"""


def draw(h):
    s = h.site(38.2, 51.8634, -2.2446)
    part, box = h.part, s.box
    p = []

    def roof(a0, a1, o0, o1, base, top, rise, shape):
        p.append(part(box(a0, a1, o0, o1), base, top, rise, shape))

    def oct(a, o, r, base, top, roof=0, shape=''):
        p.append(part(s.circle(a, o, r, 8), base, top, roof, shape))

    # The flat-roofed wing beside the library.
    p.append(part(box(-22.2, -8.8, -10.4, 10.1), 0, 8.6))
    p.append(part(box(-19, -8.8, -2, 2.4), 8.6, 9.3))
    # The entrance bay: walls, what stands behind it, the raised centre with its pediment, the hood over the door.
    p.append(part(box(-8.8, -3.3, -4.6, 9.9), 0, 7.6))
    p.append(part(box(-8.8, -3.3, -4.6, 5.2), 7.6, 9.3))
    p.append(part(box(-7.6, -3.3, -10.2, -4.6), 0, 11.7))
    p.append(part(box(-8.8, -3.3, 9.2, 10), 7.6, 8.3))
    p.append(part(box(-7.8, -4.4, 9.2, 10.3), 0, 8.3))
    p.append(part(box(-7.8, -4.4, 9.2, 10.3), 8.3, 9.3, 1, 'gabled'))
    p[-1][6] = 1    # the pediment faces the street
    p.append(part(box(-7.7, -4.5, 10.3, 11.4), 4.5, 5.6))
    # The hall: podium, upper floor, cornice and parapet.
    p.append(part(box(-3.3, 23.7, -10, 10.4), 0, 5))
    p.append(part(box(-3.3, 23.7, -10, 10.1), 5, 10.3))
    p.append(part(box(-3.4, 23.8, -10, 10.5), 9.4, 9.9))
    p.append([[box(-3.3, 23.7, -1.6, 10.1), box(-2.7, 23.1, -1.2, 9.5)], 10.3, 11.1, 0, '', None, 0])
    roof(-2.6, 23, -1.8, 8.8, 10.3, 15.9, 5.2, 'hipped')
    # The middle gable and the dormer roof behind it.
    p.append(part(box(8, 11.6, 9.3, 10.2), 11.1, 13))
    p.append(part(box(8.8, 10.8, 9.3, 10.2), 13, 14.2, .8, 'gabled'))
    p[-1][6] = 1
    roof(8.4, 11.2, 5, 9.3, 10.6, 13.2, 1.2, 'gabled')
    # The range behind, with raised end walls.
    p.append(part(box(-2.2, 19.6, -10, -2.2), 10.3, 12.4))
    roof(-2.2, 19.6, -9.8, -2.2, 12.4, 15.2, 2.7, 'gabled')
    p.append(part(box(19.6, 23.7, -3, 1.5), 10.3, 12))
    # The cupolas: two at the ends of the front, the large one on the ridge.
    for a in (-2.2, 22.6):
        p.append(part(box(a - 1.1, a + 1.1, 7.9, 10.1), 10.3, 12))
        oct(a, 9, .95, 12, 14.4)
        oct(a, 9, 1.15, 14.4, 15.6, 1.2, 'dome')
    oct(9.9, 3.5, 1.6, 14.6, 16.8)
    oct(9.9, 3.5, 1.1, 16.8, 19)
    oct(9.9, 3.5, 1.35, 19, 20.4, 1.4, 'dome')

    outline = s.ring([(-22.2, -10.4), (23.7, -10), (23.7, 10.4), (-3.3, 10.4), (-3.3, 9.9), (-22.2, 10.1)])
    # The street front: end cupolas, the ridge cupola, the middle gable, tall windows over the blank podium.
    mark = ['.....#.....',
            '#...###...#',
            '#....#....#',
            '#.#######.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '###########']
    # From the street, a little to the left of straight on.
    return {'o': [outline], 'p': p, 'v': 330, 'g': mark}
