"""Scuola Grande di San Rocco, Venice (Bartolomeo Bon, Sante Lombardo and Antonio Scarpagnino, 1517 to 1560).

Plan: OpenStreetMap's outline, whose steps on the campo side are the front's own columns. Heights: read off "Scuola
Grande di San Rocco (Venice).jpg" (Wikimedia Commons, square on to the front) with the outline's column spacing as the
scale: the cornice at about 19.5 m, the gable's apex about 3 m above it. The roofs (the long hall's ridge, gabled at the
campo and hipped at the canal; the hipped wing behind the front's west bays; the smaller grey-roofed block west of the
hall) are from satellite imagery, and the smaller block's height (18.5 m to the eave) is an estimate.
`along` runs from the canal, Rio de San Pantalon, to the campo; `out` runs east-southeast, to the left of the front.
"""


def draw(h):
    s = h.site(28, 45.4365, 12.32535)
    part = h.part
    p = []
    # The hall: one long lead roof, a gable behind the campo front, a hip over the canal front.
    p.append(part(s.box(-23, 6, -10.9, 8.9), 0, 22.5, 3.5, 'hipped'))
    p.append(part(s.box(-8, 22.4, -9.9, 9.6), 0, 22.5, 3.5, 'gabled'))
    # The wing that carries the front on to the west.
    p.append(part(s.box(8.3, 22.4, -20.9, -2), 0, 22.3, 3.3, 'hipped'))
    # The front: a plinth, two orders with a cornice on each, columns standing before the wall.
    p.append(part(s.box(22, 23.6, -21, 10), 0, 2.2))
    p.append(part(s.box(22.2, 22.9, -20.9, 9.8), 2.2, 19))
    p.append(part(s.box(22.2, 24, -21.2, 10.3), 10.2, 11))
    p.append(part(s.box(22.2, 24, -21.4, 10.5), 18.6, 19.5))
    for o in (9.8, 3.8, -2.8, -8.7, -14.4):
        p.append(part(s.box(22.6, 23.8, o - .6, o + .6), 0, 18.6))
        p.append(part(s.box(22.4, 24.4, o - 1.1, o + 1.1), 18.8, 20.2))
    # The canal front's cornice, and the smaller block beside the hall.
    p.append(part(s.box(-23.6, -22.6, -11.2, 9.2), 18.6, 19.5))
    p.append(part(s.ring([(-11.5, -10.4), (-10.7, -25.6), (3.3, -24.9), (2.5, -9.6)]), 0, 21, 2.5, 'hipped'))
    o = s.ring([(-23.3, 8.7), (-22.8, -10.9), (-11.5, -10.4), (-10.7, -25.6), (3.3, -24.9), (2.5, -9.5), (8.2, -9.5), (8.4, -20.6),
                (23.6, -21.2), (23.9, -8.1), (23.7, -2.3), (22.4, 0.5), (23.4, 4.4), (23.1, 10.5)])
    # Its mark: the gable over two storeys, five bays with the door off centre.
    mark = ['....##.....',
            '..######...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#...#.#.#',
            '###...#####']
    # Seen from the campo, looking south-southwest at the front.
    return {'o': [o], 'p': p, 'v': 208, 'g': mark}
