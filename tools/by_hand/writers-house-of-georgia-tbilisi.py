"""The Writers' House of Georgia, 13 Machabeli Street, Tbilisi: the mansion of David Sarajishvili, 1903-1905, by Karl Zaar
with Aleksander Ozerov and Korneli Tatishev.

Two houses in one. On the street stands a stone front of two storeys over a half-sunk ground floor, its middle raised in a
curved gable with a round window, over a balcony and an arched door, under a high red roof with small dormers. Behind it
a garden wing reaches west: white walls, a wooden balcony of arches carried on brackets round its upper floor, and a
timbered gable; beside it, against the next house, a smaller wing with a gable of its own, and in the corner on the other
side a glazed veranda with steps down to the garden.

Measured: the outline from OpenStreetMap (way 163798516) and the plan of the roofs from satellite imagery, 2020 to 2026.
Estimated from photographs: every height, from the doors and the storeys. Seen: the garden side from three points
(advantour.com, eurasia.travel, atinati.com) and the street front in the photograph taken when it was new (atinati.com).
The street roof was tiled and steeper at the foot then; it is drawn as the plain metal roof of today.

`along` runs north with the street (bearing 357); `out` runs east, towards the street; the street front is at +14.6.
"""


def draw(h):
    s = h.site(357, 41.6902025, 44.7996791)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # The street house: plinth, cornices, and the roof in two slopes, the garden one from a higher wall.
    house = [(-10.3, 2.6), (15.8, 2.6), (19.9, 14.6), (-10.3, 14.6)]
    p.append(part(s.ring(house), 0, 11.2))
    p.append(part(s.ring([(-10.3, 14), (19.7, 14), (20, 14.9), (-10.3, 14.9)]), 0, 1.8))
    p.append(part(s.ring([(-10.3, 14), (19.7, 14), (20, 15.1), (-10.3, 15.1)]), 11.2, 11.8))
    p.append(part(s.ring([(-10.3, 2.6), (15.8, 2.6), (16.7, 5), (-10.3, 5)]), 11.2, 12.8))
    roof(s.ring([(-10.3, 8.2), (17.7, 8.2), (19.9, 14.7), (-10.3, 14.7)]), 11.5, 15.8, 4.2, 'skillion', 87)
    roof(s.ring([(-10.3, 2.2), (15.7, 2.2), (17.7, 8.2), (-10.3, 8.2)]), 11.5, 15.8, 3, 'skillion', 267)
    # The middle of the front: the door bay, the balcony, the curved gable.
    m = 4.6
    p.append(part(box(m - 2.6, m + 2.6, 13, 15.1), 0, 12))
    p.append(part(box(m - 2.4, m + 2.4, 14.6, 16.2), 6.3, 7.3))
    for w, z0, z1 in ((2.6, 12, 13), (2.2, 13, 13.7), (1.5, 13.7, 14.3), (.6, 14.3, 15)):
        p.append(part(box(m - w, m + w, 13.6, 14.9), z0, z1))
    # The dormers to the street.
    for a in (-6.4, -1.2, 10.4, 15):
        p.append(part(box(a - .7, a + .7, 11.6, 13.8), 12, 13.4))
        roof(box(a - .9, a + .9, 11.4, 14), 13.4, 14.1, .7, 'gabled')
    # The garden wing: walls, the balcony round two sides with its posts, the eaves over it, the gable above.
    p.append(part(box(-5.4, 9, -13.2, 2.6), 0, 9.4))
    p.append(part(box(-7, 9, -14.8, 2.6), 4.9, 6.1))
    posts = [(a, -14.7) for a in (-6.9, -3, .9, 4.8, 8.8)] + [(-6.9, o) for o in (-11, -7.3)]
    for a, o in posts:
        p.append(part(box(a - .15, a + .15, o - .15, o + .15), 6.1, 9))
    p.append(part(box(-7.3, 9.2, -15.1, 2.6), 9, 9.5))
    roof(box(-7.3, 9.2, -15.1, 4), 9.5, 14.6, 5, 'half-hipped')
    p.append(part(box(-2.1, 4, -13.6, -8), 9.5, 11.6))
    roof(box(-2.8, 4.7, -14.4, -6), 11.6, 14.2, 2.6, 'gabled')
    # The smaller wing against the next house, with its gable to the garden.
    small = [(9, -12), (14.9, -11.3), (17.4, -.3), (16.2, 2.6), (9, 2.6)]
    p.append(part(s.ring(small), 0, 10))
    roof(s.ring(small), 10, 12.6, 2.6, 'skillion', 267)
    p.append(part(box(10, 13.6, -11.6, -4), 10, 11.4))
    roof(box(9.7, 13.9, -11.9, -1), 11.4, 13.2, 1.8, 'gabled')
    # The veranda in the south corner, glazed below, a balcony of arches above, and the terrace and steps before it.
    p.append(part(box(-10.2, -5.4, -4.7, 2.6), 0, 6))
    for a, o in ((-10, -4.5), (-8.6, -4.5), (-7, -4.5)):
        p.append(part(box(a - .15, a + .15, o - .15, o + .15), 6, 9))
    p.append(part(box(-10.2, -5.4, -1.8, 2.6), 6, 9))
    p.append(part(box(-10.3, -5.4, -4.9, 2.6), 9, 9.5))
    p.append(part(box(-10.2, -5.6, -7.2, -4.7), 0, 1.4))
    p.append(part(box(-9.6, -6.4, -8.6, -7.2), 0, .7))

    outline = s.ring([(-10.3, 14.6), (19.9, 14.6), (17.4, -.3), (14.9, -11.3), (9, -12), (9, -14.8), (-7, -14.8), (-7, -7.2),
                      (-10.2, -7.2)])
    # The garden wing: the timbered gable over the balcony of arches.
    mark = ['.....#.....',
            '....###....',
            '...#.#.#...',
            '..#######..',
            '###########',
            '#..#..#..#.',
            '#..#..#..#.',
            '###########',
            '.##.##.##..',
            '.##.##.##..',
            '.########..']
    # From the garden, looking north-east.
    return {'o': [outline], 'p': p, 'v': 60, 'g': mark}
