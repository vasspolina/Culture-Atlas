"""Johannesburg Art Gallery, Joubert Park (Edwin Lutyens, designed 1910, supervising architect Robert Howden; central
block opened 1915; the south-west and south-east wings opened 1940; north galleries, semi-basement and the present
north front by Meyer Pienaar and Associates, 1986 to 1987).

OpenStreetMap (way 472092336) outlines the gallery well, with its parts, but at 1, 6, 9 and 12 m with flat roofs. Its
outline and part rings are kept here, written out in metres, and the heights and roofs come from what the photographs
and the satellite view show. Sources: the south portico photographed head-on and from the south-west (Wikimedia
Commons, Category:Johannesburg Art Gallery); the 2017 Conservation Management Plan by Jonathan Stone Architect (its
photographs of the copper barrel vaults over the semi-basement, seen from Joubert Park and from on top, and its
sketches of the north side); the Lutyens Trust's account of the plan; and Esri World Imagery, which shows the tiled
hipped roofs of the main gallery and the two south wings, the green copper barrel roofs of the north blocks, the
planted court and the paved terrace over the semi-basement.

No dimensions are published. Plan sizes are OpenStreetMap's. Heights are estimates from the photographs: the portico
measured against its door (about 2.8 m), so its columns are about 6.7 m on a podium of about 1.5 m and its pediment
peaks near 13 m; the blank sandstone flanks stop at about 9 m, at the level of the column capitals; the main gallery's
tiled roof stays below the pediment; the 1940 wings are lower (the Lutyens Trust: later galleries set lower), and the
Meyer Pienaar blocks rise no higher than the Lutyens floor. The copper vaults over the semi-basement stand about 4 m
above the park.

`along` runs east (bearing 82.7) from the gallery's north-west corner, along the park front; `out` runs south, from the
park (out = 0) to the Lutyens portico (out = 68), which faces the railway cutting.
"""


def draw(h):
    s = h.site(82.7, -26.196744, 28.046487)
    p = []

    def add(pts, base, top, roof=0, shape=''):
        p.append(h.part(s.ring(pts), base, top, roof, shape))

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The semi-basement along the park: a deck about 1.2 m up, with its two half-round light wells, and on it, west and
    # east, two pairs of copper barrel vaults over brick walls; between them the paved terrace of the north entrance.
    add([(0.0, 0.0), (104.9, 0.0), (104.9, 15.8), (84.0, 15.8), (83.8, 17.8), (82.9, 19.5), (81.1, 21.2), (78.8, 22.1),
         (77.1, 22.0), (76.7, 19.5), (75.5, 17.5), (73.7, 16.3), (71.4, 15.8), (69.1, 16.3), (67.3, 17.7), (65.9, 19.8),
         (65.3, 22.1), (63.6, 22.1), (63.6, 19.6), (41.0, 19.7), (41.0, 22.2), (39.4, 22.2), (38.8, 19.8), (37.5, 17.9),
         (35.6, 16.6), (33.3, 15.9), (31.0, 16.5), (29.3, 18.0), (28.1, 19.9), (27.4, 22.2), (25.5, 22.2), (23.4, 21.4),
         (22.1, 20.1), (21.0, 18.2), (20.8, 15.8), (0.0, 15.7)], 0, 1.2)
    for a0, a1 in ((2, 29), (76, 103)):
        box(a0, a1, 1, 13, 0, 2.0)
        box(a0, a1, 1, 7, 0, 4.0, 2.0, 'round')
        box(a0, a1, 7, 13, 0, 4.0, 2.0, 'round')
    # The screen of the north entrance, on the terrace in front of the north hall.
    box(40.1, 64.8, 14.6, 16.5, 0, 9.0)

    # Meyer Pienaar's north-west and north-east blocks, two floors under green copper barrel roofs.
    add([(25.6, 32.2), (21.9, 32.3), (22.0, 30.5), (0.0, 30.5), (0.0, 15.7), (20.8, 15.8), (21.0, 18.2), (22.1, 20.1),
         (23.4, 21.4), (25.5, 22.2)], 0, 7.0)
    box(3, 22, 17, 29, 0, 9.5, 2.5, 'round')
    add([(83.1, 30.5), (83.1, 32.3), (78.8, 32.3), (78.8, 22.1), (81.1, 21.2), (82.9, 19.5), (83.8, 17.8), (84.0, 15.8),
         (104.9, 15.8), (104.9, 30.5)], 0, 7.0)
    box(83, 102, 17, 29, 0, 9.5, 2.5, 'round')
    # Low links to the south wings.
    box(21.9, 25.6, 32.2, 46.8, 0, 5.0)
    box(78.8, 83.1, 32.3, 46.2, 0, 5.0)

    # The sandstone ranges round the planted court, flat roofs with lanterns, about 9 m; the north hall under its
    # copper barrel roof.
    add([(25.5, 22.2), (41.0, 22.2), (41.0, 19.7), (63.6, 19.6), (63.6, 22.1), (78.8, 22.1), (79.0, 59.7), (63.8, 59.8),
         (63.9, 32.5), (40.8, 32.5), (40.9, 59.9), (25.8, 60.0)], 0, 9.0)
    box(41.0, 63.6, 19.7, 32.5, 0, 11.5, 2.5, 'round')
    # Lutyens's barrel-vaulted main gallery on the south side of the court, under a tiled hipped roof.
    box(40.8, 63.8, 47.8, 58.1, 0, 12.5, 3.5, 'hipped')
    # The portico and its vestibule: piers and two Tuscan columns in antis under a pediment, ridge running north-south.
    box(45.4, 59.3, 52.0, 68.2, 0, 13.0, 2.8, 'gabled')
    # Its broad flight of steps.
    box(42.0, 62.7, 68.2, 71.5, 0, 1.0)

    # The 1940 south-west and south-east wings, lower, under tiled hipped roofs.
    add([(22.2, 59.7), (21.1, 61.3), (20.4, 63.3), (0.1, 63.3), (0.2, 48.5), (22.0, 48.5), (22.0, 46.8), (25.6, 46.8),
         (25.7, 58.2), (23.8, 58.6)], 0, 7.0)
    box(0.5, 21.5, 48.8, 63.0, 0, 9.5, 2.5, 'hipped')
    add([(82.4, 59.4), (79.0, 58.0), (79.0, 46.3), (83.1, 46.2), (83.2, 48.0), (105.0, 48.0), (105.1, 62.7),
         (84.3, 62.9)], 0, 7.0)
    box(83.6, 104.7, 48.3, 62.5, 0, 9.5, 2.5, 'hipped')

    outline = [s.ring([(104.9, 0.0), (104.9, 30.5), (83.1, 30.5), (83.2, 48.0), (105.0, 48.0), (105.1, 62.7), (84.3, 62.9),
                       (82.4, 59.4), (79.0, 58.0), (79.0, 59.7), (63.8, 59.8), (63.9, 58.0), (59.3, 58.0), (59.3, 68.2),
                       (45.5, 68.2), (45.4, 58.0), (40.8, 58.1), (40.9, 59.9), (25.8, 60.0), (25.7, 58.2), (23.8, 58.6),
                       (22.2, 59.7), (21.1, 61.3), (20.4, 63.3), (0.1, 63.3), (0.2, 48.5), (22.0, 48.5), (22.0, 30.5),
                       (0.0, 30.5), (0.0, 0.0)])]
    # Its mark: the Lutyens portico, pediment over piers and two columns, between the blank flanks, on its steps.
    mark = ['.....#.....',
            '...##.##...',
            '.##.....##.',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The portico faces south-south-east: the camera looks north-north-west at it, the park beyond.
    return {'o': outline, 'p': p, 'v': 353, 'g': mark}
