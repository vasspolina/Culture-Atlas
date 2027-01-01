"""Kenwyn House, Francis Rachel Street, Victoria (Mahé, Seychelles): a timber colonial house of 1855, a national monument
since 1984, restored in 2005 and used as an art gallery.

The living floor stands on an open masonry ground storey and has a verandah all round under the skirt of a big hipped
green roof. In the middle of the street front a double stair on a rubble base climbs to the verandah, and over it a
square bay with a balcony rises through the roof as a little tower. From photographs captioned as Kenwyn House
(en.wikipedia.org's article picture, the house's own page facebook.com/kenwynhouseseychelles, alamy.com: the street
front square-on, and the garden side with the fountain) and OpenStreetMap's outline (way 616378697, beside the node
named Kenwyn House; the only green roof there on Esri World Imagery, which is coarse here, zoom 17). No height is
published: all are read from the square-on front photograph against the mapped front of 16.3 m and the stair of
about thirteen steps: verandah floor 2.4 m, eaves 4.9 m, tower eaves 8.7 m; the ridge (8 m, it stands back) and the
heights of the side bay and the rear addition are estimates.
The frame's origin is the house's north corner, about 24 m north-west of the record's pin, which lies in the garden
beside the house: `along` runs south-east along the street front, `out` south-west into the house.
"""


def draw(h):
    s = h.site(144, -4.626134, 55.453690)
    L, D = 16.3, 13.0
    p = [h.part(s.box(2, L - 2, 2, D - 2), 0, 4.9),                    # the rooms, inside the verandah
         h.part(s.box(0, L, 0, D), 2.2, 2.5),                          # the verandah floor
         h.part(s.box(0, L, 0, D), 4.7, 8.0, 3.3, 'hipped'),
         h.part(s.box(5.9, 10.4, -0.3, 3.6), 4.9, 8.7),                # the balcony bay over the stair
         h.part(s.box(5.7, 10.6, -0.5, 3.8), 8.7, 9.7, 1.0, 'pyramidal'),
         h.part(s.box(3.6, 12.7, -1.8, 0), 0, 1.6),                    # the stair's rubble base
         h.part(s.box(6.6, 9.7, -3.4, -1.8), 0, 0.6),
         h.part(s.ring([(L, 3), (19.1, 8.5), (18.1, 12.8), (L, 12.8)]), 0, 4.9),       # the bay on the garden side
         h.part(s.ring([(L, 3), (19.1, 8.5), (18.1, 12.8), (L, 12.8)]), 4.9, 6.3, 1.4, 'hipped'),
         h.part(s.box(7.6, 14.8, D, 16.2), 0, 4.9),                    # the addition behind
         h.part(s.box(7.6, 14.8, D, 16.2), 4.9, 6.0, 1.1, 'hipped')]
    for a in (0.15, 3.1, 5.9, 10.1, 12.9, L - 0.45):                   # the posts of the street front
        p.append(h.part(s.box(a, a + 0.3, 0.1, 0.4), 0, 4.7))
    for a in (0.15, L - 0.45):
        p.append(h.part(s.box(a, a + 0.3, D - 0.4, D - 0.1), 0, 4.7))
    mark = ['....###....',
            '....#.#....',
            '.####.####.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..##.##..#',
            '#.###.###.#']
    o = [s.ring([(0, -0.5), (L, -0.5), (L, 3), (19.1, 8.5), (18.1, 12.8), (14.8, D), (14.8, 16.2), (7.6, 16.2), (7.6, D), (0, D)])]
    return {'o': o, 'p': p, 'v': 234, 'g': mark}
