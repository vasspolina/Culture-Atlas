"""Museo Escarcega (MUSE), Aguascalientes: a two-storey plastered corner building with a rounded entrance corner.

OpenStreetMap does not map the building. It was found from three things that agree: the place Google gives for Ezequiel A.
Chavez 311 (21.884769, -102.285748, through Wanderlog), the place of a photograph of the front on Wikimedia Commons (31 m
from the record's first pin), and the only rounded corner on this stretch in Esri's aerial picture. The outline is read
off that picture (0.04 m a point, moved about 1.5 m west to fit the street map), good to about 2 m. The photograph shows
the rounded corner alone: the door, a curved canopy with the name, a plain upper wall. No height is published: the canopy
(3.6 m) and the wall (7.8 m) follow from the door and from the shadow in the aerial picture, good to about 1 m.
"""


def draw(h):
    s = h.site(90, 21.884769, -102.285748)
    R = lambda pts: s.ring([((x - 500) * 0.04 - 1.5, (y - 500) * 0.04 - 0.5) for x, y in pts])
    curve = [(440, 412), (412, 430), (392, 454), (384, 482), (390, 510), (406, 538)]
    outline = [(510, 378)] + curve + [(500, 672), (710, 520), (655, 440), (740, 355), (670, 255)]
    p = [h.part(R(outline), 0, 6.9),
         # The taller front round the corner, and its parapet.
         h.part(R([(510, 378)] + curve + [(500, 672), (545, 640), (520, 572), (592, 510)]), 6.9, 7.3),
         h.part(R([(510, 378)] + curve + [(500, 672), (510, 664), (417, 534), (401, 506), (395, 482), (402, 460), (419, 438), (445, 422), (516, 388)]), 7.3, 7.8),
         # The canopy that follows the corner.
         h.part(R([(446, 417), (426, 398), (394, 418), (370, 448), (360, 484), (368, 518), (388, 550), (409, 537), (394, 508), (388, 482), (396, 456), (415, 434)]), 3.6, 3.85),
         # The glazed sign over it.
         h.part(R([(402, 440), (386, 428), (362, 478), (384, 486)]), 4.9, 7.9)]
    mark = ['..#######..',
            '..#.....#..',
            '###.#.#.###',
            '###.###.###',
            '###.....###',
            '###########',
            '...........',
            '###########',
            '####...####',
            '####...####',
            '####...####']
    # Seen from the west, facing the rounded corner.
    return {'o': [R(outline)], 'p': p, 'v': 105, 'g': mark}
