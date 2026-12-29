"""Oriel Môn, Rhosmeirch, Llangefni, Anglesey: the county museum and gallery opened in 1991 and enlarged in 2008 with a gallery
for Kyffin Williams (the museum's own site). Long slate-roofed white ranges side by side; the middle one ends in a timber
gable open on posts beside the car park.

Measured: the plan, from OpenStreetMap (way 89416668), and all roof heights, from the Welsh Government's open 1 m laser
survey, taken above the forecourt at the south end (45.9 m above sea level). The ground falls about a metre along the east
side and rises to the west; the drawing is level.
Estimated: how deep the timber porch is and where its posts stand; the small gables of the big hipped roof, known only
from the survey and the air.
Seen: the south and east sides in photographs; the west and north only from the air.
Left out: the forecourt wall and stone, terrace and stairs, the detached store on the west.

`along` runs north-north-east (bearing 25.5), `out` runs east-south-east, metres from h.site's point.
"""


def draw(h):
    s = h.site(25.5, 53.2635, -4.3121)
    part, box, ring = h.part, s.box, s.ring

    def cross(r, base, top, roof):                          # a gable whose ridge runs across the range
        return [[r], base, top, roof, 'gabled', 25.5, 0]
    p = [
        part(box(-28.6, 23.6, -14.2, 6.3), 0, 9.8, 5.4, 'hipped'),          # the big west range
        part(box(-6.4, 6.3, -9.6, 1.6), 4, 10.5, 3, 'gabled'),              # raised middle of its roof
        cross(box(-3.6, 3.9, -14.3, -6), 0, 7.9, .5),
        cross(box(-6.4, -2.2, 0, 6.3), 0, 7.4, .7),
        cross(box(1.8, 5.9, 0, 6.3), 0, 7.4, .7),
        part(box(-21.5, 28.5, 6.3, 17.3), 0, 7.4, 2.7, 'gabled'),           # middle range
        [[box(-26.2, -21.5, 6.3, 17.3)], 4.5, 7.4, 2.7, 'gabled', 115.5, 0],       # its open porch
        part(box(-21.3, 23.2, 17.3, 28.3), 0, 5.6, 2.3, 'hipped'),          # east range: cafe, shop and entrance
        cross(box(-3, 1, 23, 30), 0, 4.6, 1.3),
    ]
    p += [part(box(-25.8, -25.4, o - .2, o + .2), 0, 4.5) for o in (6.8, 11.8, 16.8)]
    outline = ring([(-28.6, -14.2), (23.6, -14.2), (23.6, 6.3), (28.5, 6.3), (28.5, 17.3), (23.2, 17.3), (23.2, 28.3), (1, 28.3), (1, 30), (-3, 30),
                    (-3, 28.3), (-21.3, 28.3), (-21.3, 17.3), (-26.2, 17.3), (-26.2, 6.3), (-28.6, 6.3)])
    # The timber gable on its posts, the low white range beside it.
    mark = ['...#.......',
            '..###......',
            '.#####.....',
            '#######.#..',
            '#.#.#######',
            '#.#.#######',
            '#.#.##.#.##',
            '#.#.##.#.##']
    return {'o': [outline], 'p': p, 'v': 352, 'g': mark}
