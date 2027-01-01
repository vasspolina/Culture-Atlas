"""Iranian House of Cartoon, 44 Golnabi Street, Tehran: the city's cartoon centre since 1996.

A white two-storey front on the south side of the street, topped by a free-standing parapet of three low gables between two
end piers, the eastern gable larger. Behind it lies a low flat front range, then higher plain blocks back to the trees.

Seen: the whole street front, in the centre's own photograph of January 2022 and a visitor's of 2011 (Wikimedia Commons, both
geotagged at the door, 35.75137, 51.44233), and the roofs from above (Esri). OpenStreetMap does not map the house. The
plan is read from the aerial view: a front of 11.8 m between a garden on the east and the next house on the west, which
agrees with the photograph, where the door then measures 2.2 m. Measured on the photograph at that scale: the wall at the
foot of the gables 7.1 m, the gables 8.1 and 7.65 m, the piers 8.2 and 8 m. The blocks behind, 8.7 to 9.3 m, are worked out
from how far they show over the parapet across the street, to about a metre; the rearmost is hidden in the photographs,
so its height is the least sure, and that it belongs to the house is taken from the plot.

`along` runs east with the street (bearing 80); `out` runs south, away from it, so the front is at -5.7.
"""


def draw(h):
    s = h.site(80, 35.751267, 51.442401)
    part, box = h.part, s.box

    def gable(a0, a1, top):
        return [[box(a0, a1, -5.7, -5.3)], 0, top, round(top - 7.1, 2), 'gabled', None, 1]

    p = [
        # The front range, its roof just below the parapet.
        part(box(-5.2, 6.6, -5.3, 0), 0, 6.8),
        # The parapet: three gables between two piers.
        gable(2.45, 5.95, 8.1),
        gable(-.8, 2.45, 7.65),
        gable(-4.75, -.8, 7.65),
        part(box(5.95, 6.6, -5.7, -5), 0, 8.2),
        part(box(-5.2, -4.75, -5.7, -5), 0, 8),
        # The higher blocks behind.
        part(box(1.3, 6.5, -3.2, -.2), 0, 9.1),
        [[box(-5, -1, -4.1, 0)], 0, 9.3, .6, 'skillion', 80, 0],
        part(box(-5.2, 2, 0, 5), 0, 9.3),
    ]
    outline = s.ring([(-5.2, -5.7), (6.6, -5.7), (6.6, 0), (2, 0), (2, 5), (-5.2, 5)])
    # Three gables over two rows of windows, the door on the left.
    mark = ['#.#.......#',
            '##.#.#..#.#',
            '#...#.##.##',
            '#.........#',
            '#.##.##.#.#',
            '#.##.##.#.#',
            '#.........#',
            '#####.#.#.#',
            '#.#.#.....#',
            '#.#.#.....#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 190, 'g': mark}
