"""Museo de Arte de Lima (MALI), in the Palacio de la Exposicion, Parque de la Exposicion, Lima (Antonio Leonardi,
built 1870 to 1872 for the Lima International Exhibition of 1872; restored by Hector Velarde and Jose Garcia Bryce,
1956 to 1959).

OpenStreetMap outlines the palace well (way 40301549, "Museo de Arte de Lima", 86 m north to south by 64 m, with a
25 m frontispiece projecting 6 m on the north front, to Paseo Colon, and another on the south), but stands it as one
30 m block. Here that outline is kept and the palace stands at the heights two Wikimedia Commons photographs show:
the north entrance front, looked at square (three arched doors under three arched windows, the central block's
balustrade a little above the wings'), and the south-east corner from across the avenue (the long east front of
about thirteen bays, a crest on the attic of the south front, and the modern sail-like roofs over the court rising
above the cornice). Published: architect, dates, two storeys, a neo-Renaissance palace on an iron frame. Estimated
from the photographs, by people and doors: wings 17.5 m to the top of the balustrade, the two frontispieces 19.5 m,
the south crest 23 m; the court (about 58 by 36 m, ranges about 14 m deep) and its roof at 17 to 20 m are guessed,
as no plan was found. The planned underground extension is not drawn. `along` runs north-north-west along the long
axis, from the south front (along = -47) to the north entrance (along = 51); `out` runs east-north-east, to Paseo de
la Republica.
"""


def draw(h):
    s = h.site(355.3)
    part = h.part
    # The mapped outline, corner by corner, in along/out.
    ring = s.ring([(45.1, -31.8), (-41.0, -31.9), (-41.1, -11.7), (-46.6, -11.7), (-46.6, 13.1), (-41.0, 13.1),
                   (-41.0, 31.8), (45.0, 31.9), (45.0, 12.1), (50.8, 12.1), (50.9, -12.9), (45.1, -12.9)])
    p = []
    # The four ranges round the court, to the top of the balustrade.
    a0, a1, o0, o1 = -41.0, 45.0, -31.9, 31.9
    c0, c1, d0, d1 = -27.0, 31.0, -18.0, 18.0
    top = 17.5
    p.append(part(s.box(c1, a1, o0, o1), 0, top))      # north range
    p.append(part(s.box(a0, c0, o0, o1), 0, top))      # south range
    p.append(part(s.box(c0, c1, o0, d0), 0, top))      # west range
    p.append(part(s.box(c0, c1, d1, o1), 0, top))      # east range, to Paseo de la Republica
    # The frontispieces: the north entrance (three arches) and the south front, a little higher.
    p.append(part(s.box(38.0, 50.9, -12.9, 12.1), 0, 19.5))
    p.append(part(s.box(-46.6, -34.0, -11.7, 13.1), 0, 19.5))
    # The crest on the south attic.
    p.append(part(s.box(-46.6, -43.6, -4.0, 5.4), 19.5, 23.0, 2.0, 'gabled'))
    # The modern roofs over the court, two low ridges rising above the cornice.
    p.append(part(s.box(c0, 2.0, d0, d1), 16.5, 20.0, 3.0, 'gabled'))
    p.append(part(s.box(2.0, c1, d0, d1), 16.5, 20.0, 3.0, 'gabled'))
    # Its mark: the entrance front, the higher centre with three arched doors between the wings.
    mark = ['...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Paseo Colon, looking south at the entrance front.
    return {'o': [ring], 'p': p, 'v': 180, 'g': mark}
