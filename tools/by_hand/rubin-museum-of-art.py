"""Rubin Museum of Art, 142-154 West 17th Street, Chelsea (former museum building; the museum closed it on 6 October 2024
and put it up for sale in 2026).

A row of townhouses and neighbouring buildings of about 1915 that Barneys New York joined into its women's store (opened
1986); Donald and Shelley Rubin bought it in 1998, and Beyer Blinder Belle remodelled it as a museum (opened 2004) around
Andree Putman's oval steel-and-marble staircase. Atelier Imrey Culbert's dark stepped frame, called mandala-shaped,
turned the one-storey shop door into a three-storey entrance. Six storeys (published); about 52,000 sq ft (JLL, 2026).
The 138-140 lot, a taller apartment block, stands next door and is not drawn.

Sources: photographs of the 17th Street front (Wikimedia Commons, "Rubin Museum of Art.jpg", 2006, and "The Rubin Museum of
Art (49051574333).jpg", 2019), the Wikipedia article, the 2026 sale listing (JLL, Commercial Observer) and OpenStreetMap's
lot outlines and heights (New York City's surveyed footprints). The roof heights are OpenStreetMap's: 17.5 m over 142-148,
23 m over 150-152, 28.6 m over 154. Whether 142-148 really stand lower or the front runs at one height is not settled by
the photographs, which show only the lower storeys. The entrance frame's size and the shopfront band are estimated
from the photographs (the door taken as 2.6 m).

`along` runs down 17th Street toward Sixth Avenue (bearing 119), from the west front corner of 154; `out` runs from the
street front (out = 0) south into the block, 27.6 m deep.
"""


def draw(h):
    s = h.site(118.975, 40.7401975, -73.9978685)
    part = h.part
    p = []
    # The row, lot by lot as surveyed: 142-148 at 17.5 m, 150-152 at 23 m, 154 at 28.6 m with a narrow strip behind it.
    p.append(part(s.box(18.4, 48.5, 0, 27.6), 0, 17.5))
    p.append(part(s.box(6.1, 18.4, 0, 27.6), 0, 23.0))
    p.append(part(s.box(0, 6.1, 0, 27.5), 0, 28.6))
    p.append(part(s.box(0, 3.7, 27.5, 37.7), 0, 28.6))
    # The dark band over the shop windows, the length of the front.
    p.append(part(s.box(0, 48.5, -0.4, 0), 3.8, 4.6))
    # The entrance at 150: a stepped dark frame, wide to the second floor, narrower to the third, set out from the front.
    c = 15.4
    p.append(part(s.box(c - 2.9, c + 2.9, -0.6, 0), 0, 9.5))
    p.append(part(s.box(c - 1.9, c + 1.9, -0.6, 0), 9.5, 13.0))
    outline = [(0, 0), (48.5, 0), (48.5, 27.6), (3.7, 27.5), (3.7, 37.7), (0, 37.7)]
    # Its mark: the cream front with its window rows and the stepped entrance frame in the middle.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '####...####',
            '#.#.....#.#',
            '###.....###',
            '###########',
            '#..#...#..#',
            '#..#...#..#']
    # Seen from across 17th Street: the front faces north-northeast, so the camera looks south-southwest.
    return {'o': [s.ring(outline)], 'p': p, 'v': 209, 'g': mark}
