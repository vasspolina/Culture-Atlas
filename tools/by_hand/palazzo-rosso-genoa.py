"""Palazzo Rosso (Palazzo Brignole Sale), Via Garibaldi 18, Genoa (Pietro Antonio Corradi, 1671 to 1677; the street
front given its red stucco dress by Francesco Maria Cantone, 1746).

Plan: OpenStreetMap's outline and light court: a block 26 m wide and 29 m deep, its street front to the north, the
court near the south end, closed there by a lower screen of loggias between two wings. The roof is from the
straight-down aerial (Esri World Imagery): one broad hipped roof over the street range, two narrower ones over the
wings. No published height was found: the heights are estimated from the front, scaled by its width, as seen level from
the hill in "Palazzo Rosso - veduta con città.jpg" (Wikimedia Commons): eaves about 28 m, the balconies of the two
main floors at about 8.5 and 18 m. The south side (two wings an attic taller than the loggias between them) is from
"Palazzo Rosso - facciata interna - foto 1.jpg" there. The neighbours (Palazzetto Rosso, Palazzo delle Torrette) and
the small bridge to the west are left out.

`along` runs with the street front, bearing 108 (east-south-east); `out` runs away from the street, to the south.
"""


def draw(h):
    s = h.site(108.1, 44.41118, 8.93205)
    part = h.part
    a0, a1, front, back = -9.9, 16.2, -10.7, 18.4
    court = [(-1.4, 5.5), (7.6, 5.5), (7.6, 14.2), (-1.4, 14.2)]
    eave = 28.0
    p = [
        part(s.box(a0, a1, front, 5.5), 0, eave),            # the range on the street
        part(s.box(a0, -1.4, 5.5, back), 0, eave),           # west wing
        part(s.box(7.6, a1, 5.5, back), 0, eave),            # east wing
        part(s.box(-1.4, 7.6, 14.2, 17.9), 0, 25.0),         # the loggias between the wings
        part(s.box(-1.7, 7.9, 14.0, 18.5), 25.0, 25.5),      # and their eaves
        part(s.box(-2.2, 8.4, 17.9, 19.2), 9.0, 10.0),       # the lower loggia's balcony
        part(s.box(-1.6, 7.8, 17.9, 19.0), 18.4, 19.4),      # the upper one's
    ]
    # The street front: the plinth course, the two long balconies and the cornice.
    p += [
        part(s.box(a0 - 0.3, a1 + 0.3, front - 0.4, front), 7.6, 8.4),
        part(s.box(-2.0, 8.3, front - 1.1, front), 8.4, 9.4),
        part(s.box(a0 - 0.3, a1 + 0.3, front - 0.4, front), 17.2, 17.8),
        part(s.box(-2.8, 9.1, front - 1.1, front), 17.8, 18.8),
        part(s.box(a0 - 0.7, a1 + 0.7, front - 0.9, 5.8), eave, eave + 0.7),
        part(s.box(a0 - 0.7, -0.9, 5.5, back + 0.6), eave, eave + 0.7),
        part(s.box(7.1, a1 + 0.7, 5.5, back + 0.6), eave, eave + 0.7),
    ]
    # Slate roofs.
    p += [
        part(s.box(a0 - 0.4, a1 + 0.4, front - 0.6, 5.7), eave + 0.7, eave + 7.0, 6.3, 'hipped'),
        part(s.box(a0 - 0.4, -1.2, -4.0, back + 0.4), eave + 0.7, eave + 4.2, 3.5, 'hipped'),
        part(s.box(7.4, a1 + 0.4, -4.0, back + 0.4), eave + 0.7, eave + 4.2, 3.5, 'hipped'),
    ]
    # The row of dormers over the street.
    for a in (-1.2, 2.0, 4.6, 7.6):
        p.append(part(s.box(a - 0.7, a + 0.7, -8.2, -5.6), eave + 1.2, eave + 3.6, 0.7, 'gabled'))
    o = [s.ring([(a0, front), (a1, front), (a1, back), (a0, back)]), s.ring(court)]
    # Its mark: the hipped roof over two tall main floors, each with its attic, and the door.
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    # From Palazzo Bianco across the street.
    return {'o': o, 'p': p, 'v': 200, 'g': mark}
