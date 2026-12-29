"""Musée national Eugène-Delacroix, Paris: the painter's studio in its garden.

The studio is a small free-standing block behind the rue de Furstemberg, with one tall window in the middle of the front it
turns to the garden. The museum also holds the painter's rooms in the five-storey house beside it; that house is shared, so
it is left out, and so is the landing that crosses to it.

Measured: the outline from OpenStreetMap (French cadastre); the heights from IGN's open lidar surface model (LiDAR HD, height
above ground, half-metre cells). Seen in photographs: the garden front of the studio (the museum's own card, on Flickr), and
the whole from above on IGN's aerial photograph.

`along` runs east-south-east, along the studio's front; `out` runs from the studio into the garden, to the south-south-west.
"""


def draw(h):
    s = h.site(116.5, 48.8546, 2.3354)
    part = h.part
    p = [
        # The studio, its roof falling towards the garden, and the lower bay beside it.
        [[s.box(-17.9, -9.8, -17.9, -9.8)], 0, 9.2, 1.6, 'skillion', 206.5, 0],
        part(s.box(-9.8, -6.6, -17.9, -9.9), 0, 5.8),
    ]
    studio = s.ring([(-17.9, -17.9), (-6.6, -17.9), (-6.6, -9.9), (-17.9, -9.8)])
    # Its mark: the front of the studio, with its tall window.
    mark = ['###########',
            '#.........#',
            '#..#####..#',
            '#..#.#.#..#',
            '##.#####.##',
            '##.#.#.#.##',
            '##.#####.##',
            '#.........#',
            '###########',
            '#.#..#..#.#',
            '###########']
    # From the garden, at the studio.
    return {'o': [studio], 'p': p, 'v': 35, 'g': mark}
