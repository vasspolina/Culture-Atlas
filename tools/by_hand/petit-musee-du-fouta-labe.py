"""Petit Musée du Fouta Djallon (Suudu Martaba Fuuta), Labé: the round two-storey house on the main road.

A ten-sided drum: a ground floor of painted brick with the museum's door under a small arched hood, an open gallery on
posts all round the upper floor, and a low wide roof over both. From photographs that show the museum's sign on the
gallery rail (the museum's own site, Fouta News, a travel weblog's view from the road, a hotel's page). OpenStreetMap
maps the round outline, 14 m across, with the museum's name on it; no satellite picture of the town could be had, so the
outline is taken as mapped and read as the roof's edge. Heights read from the photographs against the door and the
people in it: gallery floor 3.1 m, eaves 5.9 m, roof point about 7.6 m. The outside stair on the east side, the hood over
the door and the red brick house next door to the west are left out.
`along` runs east, `out` runs south, towards the road.
"""
import math


def draw(h):
    s = h.site(90)
    n, turn = 10, math.radians(18)

    def ring(r):
        return s.ring([(r * math.sin(turn + 2 * math.pi * i / n), r * math.cos(turn + 2 * math.pi * i / n)) for i in range(n)])

    p = [h.part(ring(6.3), 0, 3.1),                    # the brick ground floor
         h.part(ring(4.7), 3.1, 5.9),                  # the upper rooms, behind the gallery
         h.part(ring(7.1), 5.9, 7.6, 1.7, 'cone')]     # the roof
    for i in range(n):                                 # gallery posts
        a, o = 6.0 * math.sin(turn + 2 * math.pi * i / n), 6.0 * math.cos(turn + 2 * math.pi * i / n)
        p.append(h.part(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 3.1, 5.9))
    mark = ['...#####...',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#########.',
            '.###...###.',
            '.###...###.']
    return {'o': [ring(6.3)], 'p': p, 'v': 0, 'g': mark}
