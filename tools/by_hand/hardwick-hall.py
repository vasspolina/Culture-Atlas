"""Hardwick Hall, near Chesterfield, Derbyshire (Robert Smythson for Bess of Hardwick, 1590 to 1597).

Measured: plan and heights are both read from the Environment Agency's 1 m lidar surface model (ground 177 m above
datum): the house to 20.4 m, its six towers to 27.5 m, the two colonnades to 5.4 m, the low north-east wing to 6.6 m.
OpenStreetMap's outline agrees in shape but was traced from a leaning satellite image and lies up to 8 m too far east
on that side, so the lidar's position is used. Shapes are from photographs on Wikimedia Commons (the west front, the
south-west, the garden side, one from the air). Estimated: the carved crests on the towers (2 m), the chimneys, the number of
columns. `along` runs through the house from the west front to the garden, `out` runs south along it.
"""


def draw(h):
    s = h.site(97, 53.168777, -1.308742)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    # The house: three storeys, each taller than the one below, with a shallow bay in the middle of each long side.
    box(-10.0, 9.6, -25.0, 27.8, 0, 20.3)
    box(-11.6, -10.0, -4.5, 8.3, 0, 20.3)
    box(9.6, 10.6, -2.3, 10.6, 0, 20.3)
    box(-3.2, 1.8, -23, 26, 20.3, 21.2)
    # Six towers, each a storey higher than the roof, with the carved crest (E S for Elizabeth Shrewsbury) on every side.
    towers = [(-16.0, -9.3, -20.4, -11.6), (9.0, 14.8, -20.4, -11.6), (-15.8, -8.8, 14.3, 23.2), (8.9, 15.0, 13.8, 22.8),
              (-4.6, 3.7, -32.4, -24.0), (-3.7, 4.6, 26.2, 34.0)]
    for a0, a1, o0, o1 in towers:
        box(a0, a1, o0, o1, 0, 27.4)
        am, om = (a0 + a1) / 2, (o0 + o1) / 2
        for a in (a0 + 0.3, a1 - 0.3):
            box(a - 0.2, a + 0.2, om - 2.6, om + 2.6, 27.4, 29.4)
        for o in (o0 + 0.3, o1 - 0.3):
            box(am - 2.2, am + 2.2, o - 0.2, o + 0.2, 27.4, 29.4)
    # The colonnades between the towers on the west front and the garden side: a flat roof on columns.
    box(-15.9, -10.0, -11.6, 14.3, 4.2, 5.5)
    box(9.6, 14.9, -11.6, 13.8, 4.2, 5.5)
    for i in range(8):
        o = -9.6 + i * 3.15
        for a in (-15.3, 14.3):
            p.append(part(s.circle(a, o, 0.35, 8), 0, 4.2))
    # Chimneys along the roof, in pairs.
    for a, o in ((-5.5, -12), (-5.5, -7), (-5.5, 11), (-5.5, 16), (4.5, -10), (4.5, 13)):
        box(a - 0.5, a + 0.5, o - 0.9, o + 0.9, 20.3, 23.6)
    # The low service wing at the north-east corner.
    box(7.0, 16.8, -43.5, -23.5, 0, 6.6)
    outline = [(-10, -25), (-4.6, -25), (-4.6, -32.4), (3.7, -32.4), (3.7, -25), (7, -25), (7, -43.5), (16.8, -43.5), (16.8, -23.5),
               (9.6, -23.5), (9.6, -20.4), (14.9, -20.4), (15.0, 22.8), (9.6, 22.8), (9.6, 27.8), (4.6, 27.8), (4.6, 34),
               (-3.7, 34), (-3.7, 27.8), (-10, 27.8), (-10, 23.2), (-16, 23.2), (-16, -20.4), (-10, -20.4)]
    # Its mark: the west front, the crested towers standing over a wall that is nearly all windows.
    mark = ['.#.......#.',
            '###.....###',
            '#.#.....#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    # Seen from the forecourt: the camera looks east at the west front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 97, 'g': mark}
