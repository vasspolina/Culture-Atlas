"""Museum für Ostasiatische Kunst, Universitätsstraße 100, Köln: low flat-roofed cubes in brown brick round a Japanese
garden court, on the west bank of the Aachener Weiher.

By Kunio Maekawa, opened in December 1977, with the garden court by Masayuki Nagare; listed in 2012 (the museum's own page
on its architecture). A broad concrete roof edge runs over the glazed foyer towards the pond.

Measured on North Rhine-Westphalia's state aerial and 0.5 m surface heights, above a ground taken at 47.8 m above sea; the
street side lies about 0.9 m higher and the pond about 1 m lower: range on the street 3.2 m, main roof 4.4 m, the two
cubes 6.0 and 6.5 m, the north block 9.1 m, its skylights up to 10.8 m. Outline from the state aerial and OpenStreetMap,
which agree. Estimated from the photographs: the depth of the roof edge and how far the glass stands back under it; the
skylights are drawn as plain ridges.
Photographs: the museum's page (1977 view over the Universitätsstraße; from the pond; the terrace), and the aerial.

`along` runs north, `out` runs east, to the pond; measured from 50.9352, 6.92554, which is on the building.
"""


def draw(h):
    s = h.site(0, 50.9352, 6.92554)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # the low range along the street and the link beside the court
    box(-29.2, 21.9, -23.0, -12.9, 0, 3.2)
    box(-12.9, 15.4, -12.9, -10.4, 0, 3.2)
    box(6.2, 15.4, -10.4, 5.7, 0, 3.2)
    # the rooms under the main roof
    box(-37.8, -12.9, -12.0, 8.4, 0, 3.5)
    box(-43.6, -14.5, 8.4, 13.6, 0, 3.5)
    box(-14.5, 21.0, 6.5, 13.0, 0, 3.5)
    box(4.0, 21.0, 13.0, 31.2, 0, 3.5)
    box(-5.2, 21.0, 31.2, 40.1, 0, 3.5)
    # the main roof with its broad edge
    p.append(h.part(s.ring([(-39.4, -12.9), (-12.9, -12.9), (-12.9, 5.7), (21.4, 5.7), (21.4, 40.5), (-5.6, 40.5), (-5.6, 31.2),
                            (4.0, 31.2), (4.0, 13.0), (-14.5, 13.0), (-14.5, 16.5), (-46.6, 16.5), (-46.6, 8.4), (-39.4, 8.4)]),
                    3.5, 4.4))
    # the two brick cubes that stand up through it
    box(-47.8, -35.0, -4.8, 8.4, 0, 6.5)
    box(-14.5, 4.0, 13.0, 31.2, 0, 6.0)
    # the north block: walls round a lower roof, skylights in the middle
    box(15.4, 36.9, 4.8, 10.8, 0, 9.1)
    box(15.4, 36.9, -10.3, -5.7, 0, 7.8)
    box(15.4, 36.9, -10.8, -10.3, 0, 8.8)
    box(15.4, 33.2, -5.7, 4.8, 0, 9.8)
    box(33.2, 36.4, -5.7, 4.8, 0, 4.5)
    box(36.4, 36.9, -10.3, 4.8, 0, 8.8)
    for i in range(5):
        box(20.0 + 2.5 * i, 22.5 + 2.5 * i, -5.3, 4.4, 9.8, 10.8, 1.0, 'gabled')
    box(24.6, 32.8, 10.8, 13.3, 0, 3.5)      # the low porch on the yard

    outline = [s.ring([(-29.2, -23.0), (21.9, -23.0), (21.9, -10.8), (36.9, -10.8), (36.9, 10.8), (32.8, 10.8), (32.8, 13.3),
                       (24.6, 13.3), (24.6, 10.8), (21.4, 10.8), (21.4, 40.5), (-5.6, 40.5), (-5.6, 31.2), (-14.5, 31.2),
                       (-14.5, 16.5), (-46.6, 16.5), (-46.6, 8.4), (-47.8, 8.4), (-47.8, -4.8), (-39.4, -4.8),
                       (-39.4, -12.9), (-29.2, -12.9)])]
    # The mark: the plan, flat rooms round the garden court.
    mark = ['...######..',
            '...#....#..',
            '.#########.',
            '.#..#..#.##',
            '##..#..#.##',
            '##..####.##',
            '##......###',
            '######..#..',
            '.....#..#..',
            '.....####..']
    return {'o': outline, 'p': p, 'v': 118, 'g': mark}
