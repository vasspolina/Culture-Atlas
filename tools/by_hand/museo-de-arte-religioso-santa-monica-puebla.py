"""Museo de Arte Religioso, the former convent of Santa Mónica, 18 Poniente 103, Puebla: two-storey ranges round
two garden courts, faced inside with brick and blue tile.

The outline is OpenStreetMap's, which names the museum and its number. The ranges, courts, the shafts in the street range
and the small dome over the south range are read off Esri's aerial picture (good to about 1.5 m). Photographs on the
museum's pages at whichmuseum and Yelp show the street front: two storeys, blue and white, three windows to each side of
a gabled middle with the door and its plaque; it fills the 28.4 m of the outline, between the houses the aerial shows.
Others show the tiled courts, two storeys with a flat top, and the dome just clearing the roof. Heights are scaled from a
person in the doorway and people in the court: 9.5 m for the front, 10.8 m for its middle, 9 m round the courts, good to
about 1 m; the dome (11 m) is an estimate from the one photograph. The church of Santa Monica at the corner of 5 de Mayo,
mapped as its own building, is not drawn.

`along` runs east-south-east with the front on 18 Poniente, `out` into the block.
"""


def draw(h):
    s = h.site(120, 19.051575, -98.1952165)
    p = []
    TOP = 9.0

    def b(a0, a1, o0, o1, top=TOP, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def q(pts, top=TOP, base=0):
        p.append(h.part(s.ring(pts), base, top))

    # The street range, notched by its light shafts, and the gabled middle of its front.
    b(0, 28.4, 0, 5.8, 9.5)
    b(12.0, 16.4, 0, 0.6, 10.8, 9.5)
    b(0, 4, 5.8, 8)
    b(7.2, 10.3, 5.8, 8)
    b(18.2, 21.8, 5.8, 7.8)
    b(25.6, 28.4, 5.8, 8.8)
    b(13, 16.5, 5.8, 11.4)
    b(21.8, 25.4, 5.8, 9.5, 6.5)
    b(10.4, 13, 5.8, 9.8, 6.5)
    # Round the large west court.
    b(-12.9, -6, 10, 36.3)
    b(17, 28.6, 11, 28.2)
    q([(-6, 33.2), (16.6, 33.2), (16.6, 37), (-6, 36.6)])
    q([(-19.4, 38), (-12.9, 36.3), (4, 37), (4, 42.4), (-19.4, 41.4)])
    b(4, 12.2, 37, 40)
    # The small dome.
    p.append(h.part(s.circle(14.3, 38.4, 2.3, 16), 0, 11.0, 1.8, 'dome'))
    # Round the east court, and the range south of it beyond a narrow passage.
    q([(16.6, 28.2), (46, 30.8), (46, 34.2), (16.6, 31.8)])
    q([(16.6, 33.8), (46, 36.2), (46, 40.8), (23, 38), (16.6, 35.4)])
    q([(45.6, 12.6), (48.9, 12.6), (48.4, 34.4), (45.6, 34)])
    b(28.6, 32.4, 11.6, 16.8)
    b(43.4, 45.6, 12.6, 17.6)
    o = [s.ring([(0, 0), (28.4, 0), (28.4, 11), (49, 12.5), (48.2, 41.5), (16.3, 36.7), (14.8, 42), (-13, 42), (-19.5, 41.5),
                 (-19.5, 36.8), (-13, 36.3), (-13, 9.7), (0, 9.7)])]
    # Its mark: the court's tiles laid in diamonds, a niche below.
    mark = ['###########',
            '#.#.#.#.#.#',
            '.#.#.#.#.#.',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '.##.....##.',
            '#.#.....#.#',
            '.##.....##.',
            '#.#.....#.#']
    # Seen from the north, over 18 Poniente into the courts.
    return {'o': o, 'p': p, 'v': 195, 'g': mark}
