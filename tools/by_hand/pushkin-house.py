"""Pushkin House, 5a Bloomsbury Square, London: the corner house of 1744 by Henry Flitcroft (list description of Nos 5, 5A
and 6): dark brick, three storeys and an attic, its long front with a pedimented middle on Bloomsbury Way and a
three-window side on the square. The trust owns the building.

Measured: heights from the Environment Agency's open 1 m laser survey, above the pavement of Bloomsbury Way: parapet
13.2, ridges along both streets 16.6, flat roof between them 14.7. The front to Bloomsbury
Square and the depth are OpenStreetMap's (way 1102574178), checked against the survey, which lies 2 m off it.
OpenStreetMap's outline also takes in the neighbour, 23 Bloomsbury Way (three windows and its own door): the line between
the two is set at along = -5 from the break in the roofs in the survey and the aerial, and agrees with the photographs.
Scaled from photographs: the middle's width (6.2 m), its cornice (12.1) and the tip of its pediment (13.6).
Not seen: the back. Left out: dormers, chimneys, railings.

`along` runs up Bloomsbury Way to the square (bearing 56); `out` runs from the house into Bloomsbury Way.
"""


def draw(h):
    s = h.site(56, 51.5182, -0.1231)
    part, box = h.part, s.box

    def slope(pts, falls):                                  # a slope of the roof and the bearing it falls towards
        return [[s.ring(pts)], 13.2, 16.6, 3.4, 'skillion', falls, 0]
    p = [
        part(box(-5, 13.6, -11.2, 0), 0, 13.2),
        part(box(-4.6, 4.8, -11.2, -5.6), 13.2, 14.7),                      # flat roof at the back
        # Ridged roof in an L, hipped at the street corner: the two slopes to Bloomsbury Way and its back, then the square's
        slope([(-5, -.4), (13.2, -.4), (9, -3.1), (-5, -3.1)], 146),
        slope([(-5, -3.1), (9, -3.1), (4.8, -5.8), (-5, -5.8)], 326),
        slope([(13.2, -.4), (13.2, -11.2), (9, -11.2), (9, -3.1)], 56),
        slope([(9, -3.1), (9, -11.2), (4.8, -11.2), (4.8, -5.8)], 236),
        part(box(1.2, 7.4, -.6, .3), 0, 12.1),                              # pedimented middle
        [[box(1.2, 7.4, -.6, .3)], 12.1, 13.6, 1.5, 'gabled', None, 1],
    ]
    # The pedimented middle of the front: half-round window, tall arched window, arched door.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '####...####',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.###.###.#',
            '#.###.###.#']
    return {'o': [box(-5, 13.6, -11.2, .3)], 'p': p, 'v': 300, 'g': mark}
