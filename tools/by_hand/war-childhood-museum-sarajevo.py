"""The War Childhood Museum, Sarajevo: a plain white hall off Logavina, with a very low pitched roof whose gable faces the
lane, a dark canopy over the door and a few steps up to it.

Measured: the outline from OpenStreetMap, 22.9 by 14.1 m. Seen in photographs: the south front with the entrance
(Flickr), and the roof from above on Esri's aerial picture.
Estimated: every height, from the door in the photograph; the pitch of the roof. The north and east sides are known from
above only. The flat-roofed building joined to its west end is mapped as a separate one and is left out.

`along` runs east with the lane; `out` runs south, towards it. The origin is the pin.
"""


def draw(h):
    s = h.site(87.4, 43.8619509, 18.428536)
    part = h.part
    roof = part(s.box(-11.5, 11.5, -7.0, 7.0), 0, 7.4, 1.2, 'gabled')
    roof[6] = 1    # the ridge runs across the long side, so the gable is on the lane
    p = [
        roof,
        # The canopy.
        part(s.box(-10.6, 1.6, 7.0, 8.7), 3.0, 3.5),
        # The landing and the steps at the door.
        part(s.box(-3.6, 1.8, 7.0, 8.4), 0, 0.5),
        part(s.box(-3.6, 1.8, 8.4, 8.8), 0, 0.33),
        part(s.box(-3.6, 1.8, 8.8, 9.2), 0, 0.17),
    ]
    outline = s.box(-11.5, 11.5, -7.0, 7.0)
    # Its mark: the two children and their balloon on the wall.
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '#.........#',
            '#.#.#####.#',
            '#.#.......#',
            '#.#######.#',
            '#....##...#',
            '#....##...#',
            '###########']
    # From the lane, looking north and a little east.
    return {'o': [outline], 'p': p, 'v': 22, 'g': mark}
