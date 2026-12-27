"""Chiang Mai National Museum, on the superhighway north-west of the old city, Chiang Mai (opened 1973).

A white two-storey hall on a cross plan under steep brown-tiled Lanna roofs: a tall gabled front to the south whose roof
steps down in three tiers, long lower wings to the west and east, and an open car porch standing before the door. From
the Fine Arts Department's panorama and invitation card (finearts.go.th), a Bangkok Post photograph of 2017 and a
visitor's photograph on wongnai.com, all from the south-west, and Esri's satellite picture. The plan follows
OpenStreetMap's outline, with ridges and tiers read off the satellite picture (moved 4 m to fit that outline). No height
is published: 16 m to the front ridge is estimated from people on the terrace. The east wing and the north side are seen
only from above. OpenStreetMap joins an orange-roofed building to the north to this one; it is not drawn.
`along` runs east (78 degrees), `out` runs south to the entrance; the ridge of the front is at along = 12.3.
"""


def draw(h):
    s = h.site(78, 18.81152964, 98.9762485)
    p = []

    def add(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The low terrace in front.
    add(-33, 24, 12, 27, 0, 1.0)
    # The west wing: a lower roof round it, a steep roof above, stepping up towards the middle.
    add(-32.5, 3, -5, 16, 0, 9.0, 2.6, 'hipped')
    add(-28, -7, 0, 12, 7.0, 13.0, 4.8, 'gabled')
    add(-8, 12, -0.6, 12.6, 7.0, 15.0, 5.4, 'gabled')
    # The east wing, longer and plainer, and its flat-roofed end.
    add(21, 50, -5, 12, 0, 8.6, 2.4, 'hipped')
    add(12, 48, 0, 12, 7.0, 13.0, 4.8, 'gabled')
    add(50, 70, -6.5, 8, 0, 6.0)
    # The middle, crossing them: side roofs, then the tall roof in three tiers towards the south.
    add(2.3, 22.3, -6, 19.5, 0, 9.4, 2.6, 'hipped')
    add(6.3, 18.3, -7, 17, 0, 16.0, 6.6, 'gabled')
    add(6.8, 17.8, 17, 22.6, 0, 14.4, 6.2, 'gabled')
    add(7.2, 17.4, 22.6, 31, 0, 11.8, 5.6, 'gabled')
    for q in p[-2:]:
        q[6] = 1        # the ridge runs out to the front, across the long side
    # The car porch: six white pillars and a gabled roof.
    for a in (8.2, 16.4):
        for o in (37, 41.8, 46.6):
            add(a - 0.45, a + 0.45, o - 0.45, o + 0.45, 0, 4.6)
    add(7.2, 17.4, 36, 47.8, 4.6, 9.8, 4.6, 'gabled')
    o = s.ring([(-33, -5.6), (50, -5.6), (50, -6.5), (70.3, -6.5), (70.3, 8.6), (50, 12), (22.3, 12), (22.3, 19.5), (17.4, 31),
                (17.4, 48), (7.2, 48), (7.2, 31), (2.3, 19.5), (-33, 16.4)])
    mark = ['....#.#....',
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.....#.....',
            '...#####...',
            '###########',
            '.####.####.',
            '.####.####.']
    return {'o': [o], 'p': p, 'v': 30, 'g': mark}
