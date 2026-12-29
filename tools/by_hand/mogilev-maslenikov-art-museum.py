"""Maslenikov Art Museum, 33 Mironova Street, Mogilev: the former Peasant Land Bank, finished in 1914 (the ministry of
culture and the local guides give 1903-1914 or 1914, and disagree on the architect: P. Kamburov or Alexander Druker).

A long two-storey front over a basement, between two lower wings: a square tower with an octagon and a tent roof on the
right, a balcony over the door and a raised attic in the middle, a bay with an ogee gable under a steep roof on the left,
and a deep hall under one hipped roof behind.

Measured: the outline from OpenStreetMap (way 86762032, front 48 m). Scaled from a straight-on postcard of the front
(kultura.gov.by) against that length: wings 12.9 m, cornice 14.1 m, attic 17.2 m, tower 18.4 m, tent to 25 m, lantern to
27 m. The gable, hidden by a tree there, is from a photograph of today (belarus.travel) and the satellite view. A guess:
the height of the hall behind (its hipped roof is seen from above only). Not seen: the back and the sides.

`along` runs with the front from south-west to north-east, `out` runs south-east to the street; the front is at out = 0.
"""


def draw(h):
    s = h.site(42, 53.9079136, 30.3383724)
    part, box = h.part, s.box

    def roof(ring, base, top, rise, shape, to=None, across=0):
        return [[ring], base, top, rise, shape, to, across]

    p = [
        # The hall behind, its roof hipped at both ends; the outbuilding side is not known.
        part(box(12.4, 35.3, -41.7, -10), 0, 13.2),
        roof(box(12.1, 35.6, -42, -10), 13.2, 18.0, 4.8, 'hipped'),
        # The two wings, with a parapet to the street and a low roof falling back.
        part(box(0, 12.4, -15.8, -.3), 0, 12.3),
        roof(box(0, 7.2, -15.8, -1), 12.3, 13.9, 1.6, 'hipped'),
        part(box(-.2, 7.2, -1, 0), 0, 12.9),
        part(box(35.3, 48, -17.7, -.3), 0, 12.3),
        roof(box(38.4, 48, -17.7, -1), 12.3, 14.1, 1.8, 'hipped'),
        part(box(38.4, 48.2, -1, 0), 0, 12.9),
        # The middle: door bay, cornice, raised attic and its steep roof.
        part(box(16, 30.2, -12, .2), 0, 13.5),
        part(box(16, 30.2, -12, .5), 13.5, 14.1),
        part(box(16, 30.2, -11, 0), 14.1, 15.2),
        part(box(19.1, 27.6, -9, .2), 14.1, 17.2),
        roof(box(18.6, 28.1, -9.4, .5), 17.2, 20.2, 3.0, 'mansard'),
        part(box(21.5, 26.6, .2, 1.5), 6.9, 8.3),
        part(box(22.6, 25.5, .2, 1.4), 0, .5),
        # The left bay: corbelled cornice, ogee gable, steep roof behind it.
        part(box(7.2, 16, -10, .5), 0, 14.1),
        roof(box(7.6, 15.6, -5, .6), 14.1, 18.6, 4.5, 'round', None, 1),
        part(box(11.2, 12, -1, .6), 18.4, 19.3),
        roof(box(7.4, 15.8, -9.6, -1), 14.1, 21.6, 7.5, 'pyramidal'),
        # The tower: square shaft, battlement, octagon, tent, lantern and spike.
        part(box(30.2, 38.4, -8, .7), 0, 16.8),
        part(box(29.9, 38.7, -8.3, 1), 16.8, 18.4),
    ]
    c = (34.3, -3.7)
    p += [
        part(s.circle(*c, 4.0, 8), 18.4, 20.2),
        roof(s.circle(*c, 4.6, 8), 20.2, 25.4, 5.2, 'cone'),
        part(s.circle(*c, .95, 8), 23.7, 26.0),
        roof(s.circle(*c, 1.2, 8), 26.0, 27.2, 1.2, 'cone'),
        part(s.circle(*c, .15, 6), 27.0, 30.0),
        # Chimneys on the hall.
        part(box(29.5, 30.7, -22, -20.6), 15, 18.6),
        part(box(17.5, 18.5, -30, -29), 15, 18.2),
    ]
    outline = s.ring([(0, 0), (48, 0), (48, -17.7), (35.3, -17.7), (35.3, -41.7), (12.4, -41.7), (12.4, -15.8), (0, -15.8)])
    # Its mark: the front, the gable on the left and the tent-roofed tower on the right.
    mark = ['.......#...',
            '.......#...',
            '..#...###..',
            '.###..###..',
            '.######.#..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '####.######']
    return {'o': [outline], 'p': p, 'v': 330, 'g': mark}
