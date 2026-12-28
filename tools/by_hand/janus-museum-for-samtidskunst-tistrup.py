"""JANUS, Museum for Contemporary Art, Tistrup: the Janus Building of 2000, designed by Soren Morns (vardekommune.dk).
It stands against the sports hall of Hodde-Tistrup, which is another building and is left out.

A long gallery hall of corrugated sheet under a low gable, and to the south a lower wing with the glazed entrance,
where the roof comes down in two slopes towards the street. Where the two meet, a short steep roof with three windows
leads up to the hall's ridge. A narrow lean-to stands along the back of the hall.

From the map: the outline, about the 9,000 square feet the municipality gives. From a dated aerial (2017): the ridges
and the breaks between the roofs. Estimated from three street photographs, by the door and the container beside it: all
heights. Left out: roof lights, the weather vane, and the stone pillar in front.

`along` runs north (bearing 9) beside the street, `out` runs east towards it.
"""


def draw(h):
    s = h.site(9, 55.72015, 8.60775)
    b, part = s.box, h.part
    W, E = 279, 99          # the ways the roofs fall: back, and to the street

    def slope(a0, a1, o0, o1, low, high, way):
        return [[b(a0, a1, o0, o1)], 0, high, round(high - low, 2), 'skillion', way, 0]

    p = [part(b(-4.7, 25.5, -6.9, 12.2), 0, 6.0, 2.3, 'gabled'),     # the hall
         slope(6.0, 18.8, -9.2, -6.9, 3.1, 3.7, W),                  # the lean-to behind it
         slope(-21.5, -9.6, -6.9, -1.3, 3.7, 5.05, W),               # the entrance wing, back slope
         slope(-21.3, -13.0, -1.3, 5.5, 3.35, 5.05, E),              # and front slope
         slope(-13.0, -9.6, -1.3, 8.3, 2.7, 5.05, E),
         slope(-9.6, -4.7, -6.9, 2.6, 3.7, 6.0, W),                  # beside the hall: the back slope goes on
         slope(-9.6, -4.7, 2.6, 4.6, 3.6, 6.0, E),                   # the steep roof with the windows
         slope(-9.6, -4.7, 4.6, 8.3, 2.7, 3.6, E)]
    outline = s.ring([(-21.5, -6.9), (6.0, -6.9), (6.0, -9.2), (18.8, -9.2), (18.8, -6.9), (25.5, -6.9), (25.5, 12.2),
                      (-4.7, 12.2), (-4.7, 8.3), (-13.0, 8.3), (-13.0, 5.5), (-21.3, 5.5)])
    # Its mark: the hall's gable behind the lower entrance wing.
    mark = ['......#....',
            '.....###...',
            '..#..#####.',
            '.##########',
            '###########',
            '#.#.#######',
            '#.#.#.##.##',
            '#.#.#.##.##']
    # From the street, to the south-east.
    return {'o': [outline], 'p': p, 'v': 312, 'g': mark}
