"""Party Founding Museum, Haebangsan, Pyongyang (built 1923 under the Japanese administration as the South Pyongan
provincial products exhibition hall; architect not recorded; party headquarters from 1945; museum since October 1970).

OpenStreetMap maps the building by name (way 116110751, two levels, built 1923), and the pin lies on it. Its outline
is right and is kept: a bar 50.4 m long and 14.3 m deep with a middle block 14 m wide that steps 2.5 m forward on both
long sides. It stood as one gabled block, without the tower the building is known by. The massing here is from the one
photograph found, the Wikimedia Commons view of the entrance front and the east end (File:Party Foundation Museum.jpg):
two tall storeys on a stone base under a slate roof whose ridge runs the length of the bar, a middle block that crosses
it under a low pediment, and behind the pediment a square tower with an open columned stage and a stepped pyramid roof
(Wikipedia, after Corfield, says the roof follows the Diet Building in Tokyo). The rear was not seen; the outline is
the same on both sides, so the middle block is drawn alike front and back.

Published: the date, the two storeys, the plan (as mapped). Estimated from the photograph, by counting against the
14.3 m end wall: eaves 10.5 m, ridge 14 m, pediment 13.6 m, the tower 6.6 m square, its cornice near 18 m and the tip
of its roof 21.6 m; the porch.

`along` runs east (bearing 87) with the long fronts; `out` runs south, to the entrance front and its two lawns.
"""

OUTLINE = [[[125.743186, 39.012097], [125.743188, 39.012076], [125.743028, 39.012069], [125.743026, 39.012091],
            [125.742814, 39.012082], [125.742806, 39.01221], [125.743018, 39.012218], [125.743016, 39.012242],
            [125.743176, 39.012249], [125.743178, 39.012225], [125.743388, 39.012233], [125.743397, 39.012106],
            [125.743186, 39.012097]]]


def draw(h):
    s = h.site(87.0, 39.012158, 125.743101)
    part = h.part
    p = []
    # The bar: two storeys to the eaves at 10.5 m, the ridge along its length.
    p.append(part(s.box(-25.2, 25.2, -7.15, 7.15), 0, 14.0, 3.5, 'gabled'))
    # The middle block crosses it, its pediment to the front (and, as the outline has it, to the back).
    p.append(part(s.box(-7.0, 7.0, -9.7, 9.7), 0, 13.6, 2.8, 'gabled'))
    # The tower behind the pediment: shaft, open stage with columns, cornice, stepped pyramid roof.
    p.append(part(s.box(-3.3, 3.3, -3.3, 3.3), 0, 14.6))
    p.append(part(s.box(-3.0, 3.0, -3.0, 3.0), 14.6, 17.2))
    p.append(part(s.box(-3.5, 3.5, -3.5, 3.5), 17.2, 18.0))
    p.append(part(s.box(-3.1, 3.1, -3.1, 3.1), 18.0, 21.6, 3.6, 'pyramidal'))
    # The porch over the door, in the middle of the south front.
    p.append(part(s.box(-2.2, 2.2, 9.7, 11.6), 0, 3.6))
    # Its mark: the entrance front, the pediment and the tower with its pyramid roof.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '....#.#....',
            '...#####...',
            '..#######..',
            '###########',
            '#.#.###.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the south, looking at the entrance front.
    return {'o': OUTLINE, 'p': p, 'v': 357, 'g': mark}
