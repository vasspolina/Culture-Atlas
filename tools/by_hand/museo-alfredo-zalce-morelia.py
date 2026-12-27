"""Museo de Arte Contemporáneo Alfredo Zalce (MACAZ), Avenida Acueducto 18, Morelia: a villa in the park with an
eight-sided corner tower under a steep pointed roof.

The outline is OpenStreetMap's, the roofs, the light court and the later rooms behind are read off Esri's aerial picture, which lies
within 2 m of it. The tower, the loggia with its double stair and the gable beside it come from three Flickr photographs, taken from the north.
No height is published: the tower (eaves 11.2 m, tip 17 m) is scaled from its width of 7.3 m on the map; the house's eaves
follow from the tower in the same photograph, and the rooms behind the house were seen only from above, so theirs are guesses.

`along` runs north-east, towards the avenue, `out` south-east.
"""
import math


def draw(h):
    s = h.site(43, 19.6997422, -101.1798812)
    p = []

    def b(a0, a1, o0, o1, top, base=0, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def oct8(r, top, base):             # the tower's eight sides
        t = [math.radians(22.5 + 45 * k) for k in range(8)]
        p.append(h.part(s.ring([(46.5 + r * math.cos(x), -2.8 + r * math.sin(x)) for x in t]), base, top))

    # The house: its body under a hipped roof, set back behind the loggia.
    b(35.3, 44.2, -3.2, 10, 10.3)
    b(44.2, 47, -3.2, 1, 10.3)
    b(35.0, 47.6, -3.6, 10, 12.8, 10.3, 2.5, 'hipped')
    # The loggia: terrace, upper floor, its rail and posts.
    b(44.2, 47, 1, 10, 2.5)
    b(44.2, 47.2, 1, 10, 6.6, 6.2)
    b(47, 47.2, 1, 10, 7.6, 6.6)
    for o in (3.2, 5.6, 8.0):
        b(46.6, 46.9, o - 0.15, o + 0.15, 6.2, 2.5)
        b(46.6, 46.9, o - 0.15, o + 0.15, 10.3, 7.6)
    # The two arms of the stair.
    for k in range(4):
        z = 2.5 - 0.6 * k
        b(47, 48.4, 4.1 - 0.8 * (k + 1), 4.1 - 0.8 * k, z)
        b(47, 48.4, 7.1 + 0.8 * k, 7.1 + 0.8 * (k + 1), z)
    b(47, 48.4, 4.1, 7.1, 2.5)
    # The long wing, its gable to the avenue.
    b(20.6, 47.6, 10, 16, 13.2, 0, 2.9, 'gabled')
    b(47.6, 47.8, 9.9, 16.1, 2.5)
    b(47.6, 47.9, 11.6, 14.4, 6.6, 6.2)
    # The tower: plinth, two storeys, balcony, eaves, and the roof drawn in to a tip.
    oct8(3.75, 2.6, 0)
    oct8(3.35, 11.0, 2.6)
    oct8(4.2, 6.9, 6.5)
    oct8(4.2, 7.0, 6.9)
    oct8(3.65, 7.7, 7.0)
    oct8(4.25, 11.3, 10.9)
    for r, z in ((3.9, 11.7), (3.3, 12.2), (2.7, 12.8), (2.15, 13.5), (1.7, 14.3), (1.3, 15.2), (0.95, 16.2)):
        oct8(r, z, 11.3)
    oct8(1.15, 16.5, 16.2)
    oct8(0.8, 17.0, 16.5)
    # Behind the house: lower rooms round a narrow light court.
    b(29, 35.3, 0, 10, 9.6)
    b(24.6, 29, 0.2, 4.4, 9.2)
    b(13, 24.6, 1.5, 5.7, 7.6)
    b(8.8, 12.8, 4.6, 16, 7.6)
    b(12.8, 19, 12, 16, 7.6)
    b(8, 18.5, 16, 18.6, 3.6)
    b(-1.5, 7.8, 6, 20.8, 4.6)
    o = [s.ring([(-1.5, 6), (8.8, 4.6), (13, 1.5), (24.6, 0), (35.3, 0), (35.3, -3.2), (43, -3.2), (44, -5.8), (46.6, -6.6), (49.3, -5.6),
                 (50.3, -2.8), (49.3, 0), (47.4, 1), (47.8, 16), (18.5, 16), (18.5, 18.6), (7.8, 18.6), (7.8, 20.8), (-1.5, 20.8)])]
    # Its mark: the tower with its pointed roof and balcony, the loggia at its side.
    mark = ['.......#...',
            '.......#...',
            '......###..',
            '.....#####.',
            '#...#######',
            '##...##.##.',
            '#######.##.',
            '#.#.#######',
            '#.#.###.##.',
            '#######.##.',
            '###########']
    # Seen from the north, across the lawn.
    return {'o': o, 'p': p, 'v': 192, 'g': mark}
