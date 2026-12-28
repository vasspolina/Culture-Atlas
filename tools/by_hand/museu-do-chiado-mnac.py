"""Museu Nacional de Arte Contemporanea do Chiado, Rua Serpa Pinto 4, Lisbon: part of the old convent of Sao Francisco da Cidade,
used by the museum since 1911 and rebuilt by Jean-Michel Wilmotte, reopened in 1994.

From south to north along the street: the entrance block behind its flat parapet, the sculpture garden behind a blank wall, and the
long tiled street range; behind the garden the galleries, with a glazed barrel roof and the open stair down to the garden.
Plan: OpenStreetMap's outline of the museum; roofs, ridges and the garden off the aerials (Esri, six dates, corrected for their lean).
Heights are estimated from photographs of the street front and the garden (Wilmotte, Visit Lisboa) by storeys and doors: entrance block
11.5 m, garden wall 6 m, stair frame 9.4 m, galleries 9.5 m at the eaves and 12.5 m at the ridge. A guess: the ranges north-east of the
garden, seen only from above. Left out: the sculptures, banners and lamps, and the wing on Rua Capelo that the museum opened in 2015, a
separate building at the north end of the convent whose museum part could not be marked off.
`along` runs almost north up the street (bearing 353.6), `out` runs almost east, away from it, from 38.708871 N, 9.141107 W.
"""

WEST, NORTH = 263.6, 353.6      # the way a slope falls


def draw(h):
    s = h.site(353.6, 38.7088705, -9.14110745)
    p = []
    # The entrance block: its street part rising to a row of roof lights, a lower part behind
    q = h.part(s.box(-52, -33.5, -19.7, -6), 0, 12.8, 1.3, 'skillion')
    q[5] = WEST
    p += [q, h.part(s.box(-52, -33.5, -6, .5), 0, 10)]
    # The parapets that hide its roof from the street and the garden
    p += [h.part(s.box(-52, -33.5, -19.8, -19.2), 0, 12), h.part(s.box(-34.1, -33.5, -19.7, -6), 0, 12)]
    # The garden wall on the street; the garden behind it is open
    p.append(h.part(s.box(-33.5, 2, -19.7, -19), 0, 6))
    # The open stair down to the garden: a frame of two walls and a slab
    p += [h.part(s.box(-32.6, -32.2, -9.6, -7), 0, 9), h.part(s.box(-28.4, -28, -9.6, -7), 0, 9), h.part(s.box(-32.6, -28, -9.6, -7), 9, 9.4)]
    # The barrel-roofed gallery and the long gallery behind the garden
    p += [h.part(s.box(-33.5, -26, -7, 4.5), 0, 9.5), h.part(s.box(-32, -26, -7, 4.5), 9.5, 11, 1.5, 'round')]
    p.append(h.part(s.box(-26, -20, -5, 4.5), 0, 8.5))
    p.append(h.part(s.box(-20, 16, -6, 4), 0, 12.5, 3, 'hipped'))
    p.append(h.part(s.box(-3, 7, -11, -1), 0, 12.3, 2.8, 'pyramidal'))
    p.append(h.part(s.box(16, 33, -8, 4.5), 0, 10.5, 1.2, 'hipped'))
    # The street range north of the garden and the flat roof beyond it
    p += [h.part(s.box(2, 34, -19.7, -8), 0, 12, 2.4, 'hipped'), h.part(s.box(34, 55, -19.7, -7), 0, 9)]
    # The small ranges on the court behind
    p += [h.part(s.box(-12.5, -1, 4.5, 13.5), 0, 10.5, 2, 'hipped'), h.part(s.box(12, 17, 4, 25), 0, 9.5, 1.5, 'gabled'), h.part(s.box(17, 25.3, 4.5, 26), 0, 7.5)]

    o = [(-52.1, -19.7), (55.1, -19.8), (55.1, -6.8), (25.5, -7.7), (25.4, 26.4), (12, 26), (12, 4), (-1, 4), (-1, 13.5), (-12.5, 13.5), (-12.5, 4.5), (-33.5, 4.5), (-33.5, .5), (-52.1, .5)]
    # The garden wall with its round openings, and the entrance block with its door.
    mark = ['.....######',
            '.....######',
            '.....#.#.##',
            '.....######',
            '######.#.##',
            '###########',
            '#.#.#######',
            '#######.###',
            '#######.###']
    return {'o': [s.ring(o)], 'p': p, 'v': 120, 'g': mark}
