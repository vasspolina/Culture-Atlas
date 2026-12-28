"""Worcester City Art Gallery and Museum, Foregate Street: the front building of the Victoria Institute, by J. W. Simpson
and Milner Allen, opened in 1896 as museum and library (the listing text).

Red brick and terracotta, and nowhere symmetrical. On the street: a tall gable over the arched entrance, to its left a range
under a roof parallel to the street, to its right a lower three-storey bay with a flat top, and an eight-sided tower on
the corner of Taylor's Lane. Behind, long and cross ranges with steep, partly glazed roofs stand round a small light court.

Measured: the outline (OpenStreetMap way 271835824) and the roof levels (Environment Agency 1 m lidar, noisy over the
glazed roofs), above the Foregate Street pavement. The tower's height comes from three street photographs, set against
the measured gable: about 17 m to the top of its cap, good to a metre or so. The roofs behind are read from the satellite
picture. The stone lodge on the north side belongs to the Shire Hall and is not drawn; nor are the chimney stack and finials.

`along` runs away from Foregate Street down Taylor's Lane (bearing 69.6), `out` across it to the south.
"""


def draw(h):
    s = h.site(69.6, 52.1963, -2.2224)
    part, box = h.part, s.box
    p = []

    def block(a0, a1, o0, o1, top, base=0):
        p.append(part(box(a0, a1, o0, o1), base, top))

    def roof(a0, a1, o0, o1, eaves, top, shape='gabled', across=0):
        q = part(box(a0, a1, o0, o1), 0, top, round(top - eaves, 2), shape)
        q[6] = across
        p.append(q)

    def parapet(a0, a1, o0, o1, base, top):
        p.append([[box(a0, a1, o0, o1), box(a0 + .4, a1 - .4, o0 + .4, o1 - .4)], base, top, 0, '', None, 0])

    def oct(r, base, top, roof=0, shape=''):
        p.append(part(s.circle(-6, 6.2, r, 8), base, top, roof, shape))

    # The street front: the left range, the entrance gable, the flat-topped bay on the right.
    block(-6.8, -.6, -16.3, -7.6, 11.6)
    parapet(-6.9, -.6, -16.3, -7.6, 11.6, 12.4)
    roof(-6.2, -.9, -16, -7.6, 11.6, 15)
    roof(-7.4, 5, -7.6, 1, 12, 16)
    block(-7.1, -1.8, 1, 7.6, 9)
    parapet(-7.1, -1.8, 1, 7.6, 9, 10.9)
    # The corner tower: shaft, corbelled stage, belfry, cap.
    oct(1.8, 0, 11)
    oct(2.05, 4.6, 7.2)
    oct(1.35, 11, 13.6)
    oct(1.55, 13.6, 15.2)
    oct(1.35, 15.2, 17, 1.8, 'dome')
    # Along Taylor's Lane: the long roof and two gabled cross bays.
    block(-1.8, 28.4, 1, 8.2, 11.4)
    roof(-1.8, 21.5, 1.4, 7.8, 11.6, 15.2)
    roof(2.2, 7.8, 3, 9, 11.8, 15)
    roof(21.6, 27.8, -6.5, 8.8, 11.8, 14.6)
    # Behind: the long top-lit range on the north, the cross ranges, the links between them.
    block(-.6, 13.7, -15.6, -7, 12.2)
    roof(-.6, 13.7, -14.8, -7.4, 12.2, 14.6)
    roof(13.7, 21, -16.6, 1, 12.2, 16)
    block(5, 13.7, -7, 1, 9.8)
    block(21, 27.8, -15.2, -6.5, 11.2)
    roof(27.6, 35.8, -16.5, -.6, 12.3, 15.6)
    block(28.4, 35.5, -.6, 6.5, 11)

    outline = s.ring([(-6.8, -16.3), (36.6, -16.3), (35.6, 6.6), (28.5, 6.3), (28.4, 8.9), (-7.7, 7.6)])
    # The street front: the entrance gable with its arch, the lower bay, the corner tower and its cap.
    mark = ['.........#.',
            '...#....###',
            '..###...#.#',
            '.#####..###',
            '#######.###',
            '###########',
            '#.#.#######',
            '#.#.###.#.#',
            '###########',
            '###..####.#',
            '###..######']
    # From Foregate Street at the corner of Taylor's Lane.
    return {'o': [outline], 'p': p, 'v': 48, 'g': mark}
