"""Nan National Museum, Pha Kong Road, Nan: the Ho Kham, the palace built in 1903 for the ruler of Nan, a museum since 1973.

A two-storey, T-shaped house of yellow-washed brick under Thai tiled roofs: a long range lying north to south and, from
its middle, a wing reaching east to end in the tall gable with the white carved pediment, above a one-storey porch that
carries the balcony terrace. The front looks east over the lawn to the statue of the ruler.

Sources: the outline from OpenStreetMap (way 246667329, "Nan National Museum"), 18.7 by 46.7 m with a front wing 16.2 m
wide; Esri's aerial view (the pale terrace over the porch at the east end); photographs of the front from the lawn, from
the south-east corner and from a drone, on the museum's own pages (finearts.go.th/nanmuseum, its Facebook page) and
travel pages, all captioned as the museum.
Heights are measured on a square-on photograph of the front against its 16.2 m width: the eaves 9.2 m, the front gable
16 m, the porch 4.4 m; the long range's ridge, lower than the front gable in the drone view, is put at 14.4 m. The long range's roof is drawn as one gable; the photographs show it
stepping down slightly towards each end. The west side was not seen.

`along` runs east, `out` runs south; the origin is the pin.
"""


def draw(h):
    s = h.site(90)
    part, box = h.part, s.box
    EAVE = 9.2
    p = [
        part(box(-25.4, -6.7, -24.6, 22.1), 0, 14.4, 14.4 - EAVE, 'gabled'),      # the long range
        part(box(-16.0, 6.8, -8.3, 7.9), 0, 16.0, 16.0 - EAVE, 'gabled'),         # the front wing, gable to the east
        part(box(6.8, 11.5, -6.2, 5.8), 0, 4.4),                                  # the porch under the balcony terrace
        part(box(11.5, 13.3, -2.6, 2.2), 0, 0.9),                                 # the steps
    ]
    outline = [(-25.4, -24.6), (-6.7, -24.6), (-6.7, -8.3), (6.8, -8.3), (6.8, -6.2), (11.5, -6.2), (11.5, 5.8),
               (6.8, 5.8), (6.8, 7.9), (-6.7, 7.9), (-6.7, 22.1), (-25.4, 22.1)]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '###########',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(outline)], 'p': p, 'v': 270, 'g': mark}
