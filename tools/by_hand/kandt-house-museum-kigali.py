"""Kandt House Museum, Kigali: the house of Richard Kandt, the first German Resident, from about 1908; a long
one-storey house under a hipped tile roof, with a square upper room rising through the roof in the middle and a
glazed veranda on brick piers along the entrance side.

The outline is OpenStreetMap's (way 173293813, named for the museum): 26.5 by 12.7 m with a small room at each end;
an Esri aerial picture at zoom 19 shows the same and the upper room in the middle. Photographs of both long sides
(image search: Alamy, Getty, iStock and Dreamstime pictures captioned Kandt House; the veranda front and the garden
side with its steps) show the rest. No height is published: from the garden door with its fanlight, about 3 m, the
eaves are about 3.3 m, the ridge about 5.2 m, and the upper room about 6.2 m at its eaves and 7.3 m at the top.
The upper room is about 7.5 m wide by the window bays; its depth, 6.5 m, is an estimate. Which long side carries the
veranda was read from the aerial picture (the roof runs unbroken past the upper room on the east); that is the least
sure point.
`along` runs south with the house (189 degrees), `out` runs west, to the garden side.
"""


def draw(h):
    s = h.site(189, -1.94663, 30.05322)
    part, box = h.part, s.box
    p = [
        part(box(-14, 12.5, -6.5, 6.2), 0, 5.2, 1.9, 'hipped'),
        # The small rooms at the ends.
        part(box(12.5, 16.3, -2.9, 3.1), 0, 4.2, 0.9, 'hipped'),
        part(box(-17.5, -14, -3.9, 1.5), 0, 4.2, 0.9, 'hipped'),
        # The upper room, flush with the garden wall.
        part(box(-4.5, 3, -0.3, 6.2), 0, 7.3, 1.1, 'hipped'),
        # The garden steps.
        part(box(-4, 2.5, 6.2, 8), 0, 0.8),
        part(box(-4, 2.5, 8, 9.2), 0, 0.4),
    ]
    mark = ['...........',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    o = [s.ring([(12.5, -2.9), (16.3, -2.9), (16.3, 3.1), (12.5, 3.1), (12.5, 6.2), (-14.0, 6.2), (-14.0, 1.5),
                 (-17.5, 1.5), (-17.5, -3.9), (-14, -3.9), (-14, -6.5), (12.5, -6.5)])]
    return {'o': o, 'p': p, 'v': 279, 'g': mark}
