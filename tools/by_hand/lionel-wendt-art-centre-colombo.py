"""Lionel Wendt Art Centre, Guildford Crescent (Premasiri Khemadasa Mawatha), Colombo 7: the gallery block of 1959 on the
street and, behind it, the theatre of 1953. The centre's website gives the gallery to a design by W. J. G. Beling with
Jane B. Drew's advice on light, drawn by Edwards, Reid and Begg with Geoffrey Bawa as consultant.

Sources: the street front on Wikipedia and Time Out, the lettering close up (i-discoverasia.com), Esri from above, and
OpenStreetMap (ways 528915401, named, and 528915402, unnamed, behind it). That the unnamed one is the theatre is a reading:
its roof widens like a fan towards the front and ends in a separate roof at the back, it touches the named block, and
the named block (24 x 23 m) is too small for a hall of 600 to 700 seats.
Measured, to about 1 m: the plan, traced from the aerial view and moved 4 m north to fit OpenStreetMap. Estimated: all
heights. On the street front they come from the doors under the porch (2.3 m); behind it, where no photograph reaches,
from shadows only, and the stage house (11.5 m) is the least certain.

`along` runs east, `out` south from the pin; Q() turns the aerial view's pixels into both.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    p = []

    def Q(*pts):
        return s.ring([((x - 500) * 0.096 - 0.1, (y - 500) * 0.096 + 23.4) for x, y in pts])

    # The gallery block: an open porch on slim posts, the white band with the name, a strip of windows, a thin low roof.
    p.append(part(s.box(-12.0, 11.3, -5.2, 5.0), 0, 2.9))
    for i in range(5):
        a = -10.0 + i * 5.27
        p.append(part(s.box(a - 0.2, a + 0.2, -7.4, -7.0), 0, 2.9))
    p.append(part(s.box(-10.2, 11.3, -7.5, 5.0), 2.9, 4.5))
    p.append(part(s.box(-12.0, -10.2, -5.2, 5.0), 2.9, 4.5))
    p.append(part(s.box(-10.2, 11.3, -7.1, 5.0), 4.5, 5.8))
    p.append(part(s.box(-12.2, 11.6, -7.9, 6.2), 5.8, 7.0, 1.0, 'gabled'))
    # Behind it: a flat light roof, the passage to the theatre, and a low roof in the corner.
    p.append(part(s.box(-8.7, -0.1, 5.0, 13.5), 0, 6.2))
    p.append(part(s.box(0.0, 7.1, 5.0, 15.8), 0, 6.6, 1.0, 'gabled'))
    p.append(part(s.box(-9.0, -0.1, 13.5, 17.5), 0, 3.5))
    # The theatre: the hall, wider towards the front, with a low aisle on each side.
    p.append(part(Q((368, 487), (530, 458), (549, 700), (430, 715)), 0, 9.0, 1.4, 'gabled'))
    p.append(part(Q((337, 487), (368, 487), (430, 715), (420, 742), (315, 740)), 0, 4.8))
    p.append(part(Q((530, 425), (672, 425), (665, 520), (610, 610), (542, 610)), 0, 5.0))
    p.append(part(Q((542, 610), (610, 610), (606, 697), (549, 700)), 0, 5.6))
    p.append(part(Q((430, 715), (549, 700), (575, 700), (585, 712), (388, 752), (420, 742)), 0, 7.5))
    # The stage house and the dressing rooms behind it.
    p.append(part(Q((388, 752), (585, 712), (600, 825), (420, 855)), 0, 11.5, 1.5, 'gabled'))
    p.append(part(Q((325, 760), (388, 752), (412, 852), (325, 850)), 0, 4.0))
    p.append(part(Q((445, 860), (605, 830), (607, 895), (470, 922)), 0, 4.6))
    mark = ['###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#....#....#',
            '#....#....#',
            '#....#....#']
    o1 = s.box(-12.0, 11.3, -7.5, 17.5)
    o2 = Q((337, 487), (530, 425), (672, 425), (665, 520), (610, 610), (606, 697), (585, 712), (607, 895), (470, 922), (412, 852), (325, 850), (315, 740))
    # From the crescent, as in the photograph: the east end nearer.
    return {'o': [o1, o2], 'p': p, 'v': 205, 'g': mark}
