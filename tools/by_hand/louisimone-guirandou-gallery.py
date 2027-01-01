"""LouiSimone Guirandou Gallery, Cocody, Abidjan (opened 2015): a single-storey flat-roofed box, 11 by 17 m, whose
long west wall stands on the street and is painted with grey and white chevrons; the door is a small recessed
porch near the north end of that wall.

Sources: OpenStreetMap way 1262350102 for the outline (the gallery's own node lies beside it) and the Esri aerial,
which shows the same roof; photographs of the street wall from the gallery's site, artsy.net and baab.ci.

No height is published. Read from the photographs: the wall is a little under twice the doorway, 4.5 m; the porch
is about 2.2 m wide, 1.5 m deep and 2.6 m high, some 3 m from the north end.

along runs east, out runs south (bearing 90) from the pin.
"""


def draw(h):
    s = h.site(90)
    A, B, C, D = (-6.7, -6.7), (4.2, -5.6), (2.4, 11.6), (-8.6, 10.4)
    f = s.front(A, D, B)            # the street wall, from its north end
    foot = [A, B, C, D, f.at(4.9, 0), f.at(4.9, -1.5), f.at(2.7, -1.5), f.at(2.7, 0)]
    return {
        'o': [s.ring([A, B, C, D])],
        'p': [h.part(s.ring(foot), 0, 2.6), h.part(s.ring([A, B, C, D]), 2.6, 4.5)],
        'v': 96,            # from the street, at the painted wall
        'g': ['###########',
              '#.#.#.#.#.#',
              '.#.#.#.#.#.',
              '#..##.#.#.#',
              '#..#.#.#.#.'],
    }
