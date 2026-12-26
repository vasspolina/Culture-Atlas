"""Rubenshuis, Antwerp: the painter's house and studio round their court on the Wapper, the stone screen and the garden with
its pavilion, and the new building at Hopland 13 (Robbrecht en Daem, opened August 2024), where visitors now enter.

Measured: plan from OpenStreetMap; heights of the old house from the 1 m surface model of Flanders (DHMV II): north range
13 m, front range 10.5 to 14 m, studio roof 19 m, screen 9 m, garden pavilion about 8 m. The new building is later than
that model: its height, 22.5 m, is worked out from a straight-on photograph of its front and its mapped width of 18.5 m,
and agrees with the 23 m neighbour it meets; its low garden terrace, 5 m, is estimated. Estimated from the photographs of
the Flemish heritage inventory: eaves, the stepped gable, the two statues on the screen. The Kolveniershof at the far end
of the garden is left out.
`along` runs south with the front on the Wapper, `out` runs west to the Wapper; the origin is the pin.
"""


def draw(h):
    s = h.site(174, 51.2170082, 4.4096355)
    p = []

    def b(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def r(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring(pts), base, top, roof, shape))
    # The studio: two tall floors under a steep hipped roof, a finial at each end of the ridge.
    b(-3.3, 7.5, 10.6, 30.8, 0, 13)
    b(-3.9, 8.1, 10.0, 31.0, 13, 19, 5.5, 'hipped')
    for o in (16.5, 24.6):
        b(1.9, 2.3, o - .2, o + .2, 18, 20.2)
    # The narrow strip between it and the next house.
    b(7.5, 11, 12, 26, 0, 8)
    b(7.5, 10.6, 26, 30.7, 0, 11.5)
    # The screen between court and garden, with its two gods.
    b(-18.3, -3.3, 10.2, 13.8, 0, 8.6)
    b(-18.3, -3.3, 10.2, 10.7, 8.6, 9.4)
    for a in (-12.6, -9.0):
        b(a - .4, a + .4, 12.8, 13.6, 8.6, 11.8)
    # The dwelling house: the front on the Wapper in two heights, and the range along the north side of the court.
    b(-12.0, -3.3, 25.4, 30.8, 0, 14, 5, 'hipped')
    b(-19.8, -12.0, 25.2, 30.7, 0, 10.5, 3, 'gabled')
    b(-25, -19.8, 10, 30.5, 0, 13, 4.5, 'gabled')
    # Its stepped gable on the street.
    for i in range(5):
        b(-25 + .5 * i, -19.8 - .5 * i, 30.0, 30.8, 8.5 + 1.3 * i, 9.8 + 1.3 * i)
    # Dormers with small stepped gables on the front.
    b(-17.2, -15, 28.6, 30.8, 7.5, 10.6)
    b(-14.6, -12.6, 28.6, 30.8, 7.5, 10.6)
    # The wing on the garden and the round sculpture room.
    b(-26.8, -18.2, 4.8, 10, 0, 12.8, 4.2, 'hipped')
    b(-32.8, -25, 8, 13.4, 0, 8.5)
    p.append(h.part(s.circle(-28.6, 9, 4.1, 20), 0, 9.6, 2.2, 'dome'))
    # The garden pavilion with the raised niche on its front.
    b(-12.8, -6.4, -30.5, -25.2, 0, 7.6, 3.4, 'pyramidal')
    b(-11.4, -7.8, -25.9, -25.2, 4.2, 6.2)
    b(-10.5, -8.7, -25.9, -25.2, 6.2, 8.2)
    # The new building on the Hopland: five white floors, one low one towards the garden.
    r([(17.9, -31.2), (23.2, -31.4), (23.8, -12.7), (19.2, -12.5), (18, -28.9)], 0, 5)
    r([(23.2, -31.4), (39.4, -31.9), (40.2, -13.2), (23.8, -12.7)], 0, 21.7)
    r([(22.9, -31.5), (39.7, -32), (40.5, -13.1), (23.5, -12.6)], 21.7, 22.5)
    o = [s.ring([(-32.8, 5.5), (-28.5, 4.8), (-18.2, 4.7), (-18.2, 10.1), (7.5, 10.6), (7.5, 11.9), (11, 12), (10.6, 30.8), (-25, 30.6), (-24.6, 13.4), (-32.9, 13.4)]),
         s.box(-12.8, -6.4, -30.5, -25.2),
         s.ring([(17.9, -31.2), (39.4, -31.9), (40.2, -13.2), (19.2, -12.5), (18, -28.9)])]
    # Its mark: the screen with its three arches and two statues, the studio at the left.
    mark = ['..#........',
            '.###.......',
            '#####.#.#..',
            '#.#.#.#.#..',
            '###########',
            '#.#.#######',
            '#####.#.#.#',
            '#.#.#.#.#.#',
            '#####.#.#.#']
    # Seen from the garden, looking to the screen and the studio.
    return {'o': o, 'p': p, 'v': 255, 'g': mark}
