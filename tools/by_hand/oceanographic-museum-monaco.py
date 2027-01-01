"""Oceanographic Museum of Monaco: Paul Delefortrie's palace for Prince Albert I, opened in 1910, a hundred-metre range on
the edge of the Rock with a middle block that steps forward to the avenue and a pedimented pavilion over the sea.

Plan: OpenStreetMap's outline (way 23715051, "Musée Océanographique"), 102.5 m long and 18.5 m deep with a middle block
28.4 m wide reaching 11 m further to avenue Saint-Martin; the Esri aerial matches it.
Photographs: the museum's own pages (oceano.org) and captioned stock and film-location pictures of the sea front and of
the west end from the gardens.
Published: the front is about 100 m long and stands 85 m above the sea. Only what stands above the avenue is drawn: the
lower floors and the substructure go down the cliff face on the sea side, where the map has no ground to show them.
No height above the avenue is published. Read from the photographs: two tall storeys and a parapet, about 23 m (the
shadow on the avenue in the aerial agrees). Estimated: the middle block and the end pavilions 1 m above the wings, the
pediment 2.5 m more.
Left out: the entrance steps, the statues and cartouches, the roof terrace's fittings.
`along` runs north-east (bearing 51.85) with the range, `out` runs south-east to the sea.
"""


def draw(h):
    s = h.site(51.85)
    p = [
        h.part(s.box(-51.6, -14.7, -5.2, 11.5), 0, 23),          # the south-west wing
        h.part(s.box(13.7, 50.9, -7, 11.5), 0, 23),              # the north-east wing
        h.part(s.box(-51.6, -44, -5.2, 11.5), 0, 24),            # the end pavilions
        h.part(s.box(43.3, 50.9, -7, 11.5), 0, 24),
        h.part(s.box(-14.7, 13.7, -17.8, 12.5), 0, 24),          # the middle block, from the avenue to the sea
        [[s.box(-7, 7, 8, 12.5)], 24, 26.5, 2.5, 'gabled', None, 0],   # the pediment over the sea
    ]
    o = [(-14.7, -5.2), (-14.7, -17.8), (13.7, -17.8), (13.7, -7), (50.9, -7), (50.9, 11.5), (13.7, 11.5), (13.7, 12.5),
         (-14.7, 12.5), (-14.7, 11.5), (-51.6, 11.5), (-51.6, -5.2)]
    # The sea front: the long arcaded range with the pediment in the middle.
    mark = ['.....#.....',
            '....###....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 322, 'g': mark}
