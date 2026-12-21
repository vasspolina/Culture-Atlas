"""Misk Art Institute: an organisation, drawn as the one building it runs from, the Prince Faisal bin Fahd Arts Hall
on King Saud Road, Riyadh (opened 1985 as the Fine Arts Hall by royal decree of King Fahd; reopened by the Institute
in December 2019). Architect not found.

Sources: OpenStreetMap way 1151252922 (building) inside way 1151252921 (the site, named Prince Faisal bin Fahd Arts
Hall); Bing aerial imagery at zoom 18 and 19; Arab News (31 Dec 2019) for the 5,600 m2 floor space; a travel page for
"two levels and a basement" with a mezzanine over the main floor. No photograph of the outside was found; the
interior photographs (Google, Al-Jazirah, Arab News) show only galleries.

Published: two levels and a basement, 5,600 m2. From the mapped outline: the block is 55 by 28 m. From the aerial
view: a shaded arcade along the north-west front facing King Saud Road, about 9 m deep and slightly longer than the
block, and a covered entrance walk running out from it to the road, about 5 m wide. Estimated: the block 10 m high
(two storeys, the lower one tall), the arcade 4.5 m, the walk 3.5 m, the rooftop plant 2 m.

Frame: `along` runs north-east (54 degrees) along the front from the block's west corner, `out` runs south-east
into the building, so the front and the arcade lie at negative `out`.
"""


def draw(h):
    s = h.site(54, 24.663724, 46.6898948)          # the mapped block's west corner
    block = s.box(0, 55, 0, 28)
    parts = [
        h.part(block, 0, 10),
        h.part(s.box(-4, 57, -12, -2.5), 0, 4.5),   # the shaded arcade along the front
        h.part(s.box(23, 28, -19, -12), 0, 3.5),   # covered entrance walk to King Saud Road
        h.part(s.box(16, 24, 9, 16), 10, 12),      # rooftop plant
        h.part(s.box(29, 37, 7, 13), 10, 12),
        h.part(s.box(19, 27, 18, 23), 10, 11.5),
    ]
    outline = s.ring([(-4, -12), (23, -12), (23, -19), (28, -19), (28, -12), (57, -12), (57, -2.5),
                      (55, -2.5), (55, 28), (0, 28), (0, -2.5), (-4, -2.5)])
    return {
        'o': [outline],
        'p': parts,
        'v': 144,                                   # looking south-east at the arcaded front
        'g': [
            '...........',
            '..#######..',
            '..#######..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
