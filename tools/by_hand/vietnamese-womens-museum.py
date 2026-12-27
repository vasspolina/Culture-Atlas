"""Vietnamese Women's Museum, 36 Ly Thuong Kiet, Hanoi: a white block at the back of its forecourt, two towers with tall
strip windows either side of the front, a deep canopy over the steps, and a long white wing down the west side.

The plan is OpenStreetMap's outline (way 704147279); Esri World Imagery shows the same shapes and gives the red roof with
its long skylight. The front, the canopy, the steps and the forecourt side of the wing come from three photographs on
Flickr. Estimated: every height, scaled from the front against its mapped width of about 20 m and the 17 steps (towers
22 m, wing 20); the canopy's depth; and the end of the wing on the street, seen only from above and drawn at the height
of the rest.

`along` runs with the front (bearing 106.5), `out` runs south from it to the street; both from the record's pin.
"""


def draw(h):
    s = h.site(106.5, 21.0233506, 105.8515958)
    b, part = s.box, h.part
    p = []

    def add(a0, a1, o0, o1, z0, z1, roof=0, shape='', fall=None):
        q = part(b(a0, a1, o0, o1), z0, z1, roof, shape)
        q[5] = fall
        p.append(q)

    # The block, its top floor set back behind a balustrade, the red roof and the skylight on it.
    add(-3, 17.2, -40, -18.8, 2.6, 18.2)
    add(-3, 17.2, -40, -24, 0, 2.6)
    add(.8, 13.4, -18.9, -18.5, 18.2, 19.2)
    add(-2.6, 16.8, -39, -20.6, 18.2, 21)
    add(-3, 17.2, -39.6, -19.8, 21, 21.5)
    add(-2, 15.6, -37.5, -20.4, 21.5, 24.4, 2.9, 'hipped')
    add(5.4, 9, -33, -24.5, 23.4, 25)
    # The towers, each with a cap, and the stair head behind the right one.
    for a0, a1, w in ((-3, .8, -1.9), (13.4, 17.2, 14.5)):
        add(a0, a1, -24, -18, 0, 21.4)
        add(a0 - .3, a1 + .3, -24, -17.7, 21.4, 22)
        add(w, w + 1.6, -18, -17.7, 3.5, 19.4)
    add(13.2, 16.6, -26, -21.5, 21.5, 24)
    # The steps, the terrace they reach, the columns and the canopy with its cut corners.
    add(-1, 15.2, -18.8, -12.6, 0, 2.6)
    for k in range(5):
        add(0, 14.2, -12.6, -12.6 + 1.1 * (5 - k), 2.6 * k / 6, 2.6 * (k + 1) / 6)
    for a in (-.6, 14.8):
        for o in (-16.6, -12.6):
            p.append(part(s.circle(a, o, .5, 12), 0 if o > -13 else 2.6, 7.8))
    p.append(part(s.ring([(-3, -18), (-3, -13.6), (-1.2, -11.6), (15.4, -11.6), (17.2, -13.6), (17.2, -18)]), 7.8, 9.5))
    # The link to the wing, set back from the front, then the wing itself, down to the street.
    add(-8, -3, -40, -20.6, 0, 19.4)
    add(-8, -3, -40, -20.4, 19.4, 19.9)
    add(-16.5, -8, -36, -2.5, 0, 20)
    add(-16.5, -7.6, -36, 13.6, 20, 20.5)
    add(-21.1, -8, -2.5, 13.6, 0, 20)
    add(-21.1, -8, -.5, 13.6, 20.5, 22.5, 2, 'hipped')
    add(-8, -7.6, -20, 13.6, 4.2, 4.7)
    outline = [s.ring([(17.2, -40), (17.2, -13.6), (15.4, -11.6), (14.2, -7.1), (0, -7.1), (-1.2, -11.6), (-3, -13.6), (-3, -20.6),
                       (-8, -20.6), (-8, 13.6), (-21.1, 13.6), (-21.1, -2.5), (-16.5, -2.5), (-16.5, -36), (-14.2, -36), (-14.2, -40)])]
    # The front: two towers with their strip windows, the coloured windows between, the canopy over the steps.
    mark = ['###.....###',
            '###########',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '..#.....#..',
            '..#######..',
            '.#########.']
    return {'o': outline, 'p': p, 'v': 352, 'g': mark}
