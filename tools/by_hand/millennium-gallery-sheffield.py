"""Millennium Gallery, Arundel Gate, Sheffield (Pringle Richards Sharratt, opened April 2001): a long white concrete building roofed
with ten parallel barrel vaults that run across it, one behind the other from the street up to the Winter Garden, with a low glass
entrance at the north end of the front.

Date and structure: the architects' own page.
Measured: walls, vaults, gutters and terrace, from the Environment Agency's open 1 m laser survey (first return), moved 1 m along
and 2.5 m north to fit OpenStreetMap's outline (way 103907952). Heights are above the pavement of Arundel Gate (74.6 m above sea
level); the ground behind is about 4.5 m higher, so the back shows one storey less than drawn.
Estimated: the height at which the vaults spring, and the edges of the low roofs against the hotel next door.
Left out: the Winter Garden (the glasshouse at the back, a public garden of its own), the block of cafe and shops at 90 Surrey
Street that OpenStreetMap joins to the gallery, the hotel, the banner masts, the louvres and the sign.

`along` runs down the length of the building to Arundel Gate (bearing 119.2), `out` runs south-west, metres from h.site's point.
"""


def draw(h):
    s = h.site(119.2, 53.379615, -1.467258)
    part, box = h.part, s.box

    def vault(a0, a1, o0, o1, top):                         # ridge across the building
        return [[box(a0 + .35, a1 - .35, o0, o1)], 10.5, top, round(top - 10.5, 2), 'round', 119.2, 0]
    body = [(-46.3, -9.9), (-21.2, -9.9), (-21.2, -8), (13, -8), (13, -9.6), (30.2, -9.6), (30.2, 28.8), (22.2, 28.8),
            (22.2, 21.3), (7.8, 21.3), (7.8, 13.4), (-46.3, 13.4)]
    p = [
        part(s.ring(body), 0, 10.5),
        part(box(-48.6, -46.3, -9.9, 13.4), 0, 11.9),                       # link to the Winter Garden
        part(box(30.2, 35.5, -9.5, -1.3), 0, 5.4),                          # entrance, with a terrace on it
        part(s.ring([(-6, 13.4), (7.8, 13.4), (7.8, 21.8)]), 0, 10.4),      # low roofs towards the hotel
        part(s.ring([(7.8, 21.3), (22.2, 21.3), (22.2, 28.3), (19, 28.3), (7.8, 21.8)]), 0, 8.6),
        vault(-46.3, -36.1, -9.6, -3, 13.55),                               # the last bay, wider and in two heights
        vault(-46.3, -36.1, -3, 13.3, 14.2),
    ]
    edges = [-36.1, -28.4, -21.2, -14, -6.7, .5, 7.8, 15, 22.2, 29.4]
    for a0, a1 in zip(edges, edges[1:]):
        o0 = -9.7 if a1 <= -21 else -9.4 if a0 > 14 else -7.8
        p.append(vault(a0, a1, o0, 28.6 if a0 > 22 else 21.1 if a0 > 7 else 13.3, 13.55))
    outline = s.ring([(-48.6, -9.9), (-21.2, -9.9), (-21.2, -8), (13, -8), (13, -9.6), (35.5, -9.5), (35.5, -1.3), (30.2, -1.3), (30.2, 28.8),
                      (22.2, 28.8), (19, 28.3), (7.8, 21.8), (-6, 13.4), (-48.6, 13.4)])
    # The street front from its south end: the arch of the first vault, the long louvred wall over the glazed ground floor.
    mark = ['.###.......',
            '#...#######',
            '#...#######',
            '#####......',
            '#...#######',
            '#...#......',
            '#...#######',
            '###########',
            '#.#.#..#..#',
            '#.#.#..#..#']
    return {'o': [outline], 'p': p, 'v': 325, 'g': mark}
