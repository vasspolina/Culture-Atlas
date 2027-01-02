"""Musée Petiet, promenade du Tivoli, Limoux (Aude): the former studio of the Petiet family of painters, given to the town about 1880.

One pink range along the promenade, mapped by OpenStreetMap as a single building (way 65531076): the entrance pavilion with the
museum's name over the door, a lower middle with a flat terrace on top, and a second tall part that runs back, downhill,
to the street behind.

Sources: IGN LiDAR HD for the heights, the mapped outline for the walls (the two agree), the IGN aerial, and photographs: the
front with its sign (whichmuseum.com, musees-occitanie.fr) and the whole street front (Panoramax, 14 April 2026).
Measured, all above the pavement in front (the ground falls 3.5 m to the back, so heights above the local ground mislead): pavilion
eaves 8.5, ridge 10.2; terrace 5.9, level from front to back; south part eaves 7.6 in front, ridge 9.9, 5.5 behind. The photograph of
the front gives the same: terrace edge 6.0, south eaves 7.7; from the street the roofs hardly show.
Left out: the terrace's balustrade, the urns, the roof lights and the small stair at the door.

`along` runs south-east along the promenade, `out` south-west towards it, from the pin, which lies in the road 9 m in front.
"""


def draw(h):
    s = h.site(135, 43.05336, 2.2144)
    F = -5.05
    p = [h.part(s.ring([(-7.9, F), (4.6, F), (4.6, -12.5), (-7.9, -12.5)]), 0, 10.2, 1.7, 'hipped')]
    # the middle, under its terrace
    p.append(h.part(s.ring([(4.6, F), (17.6, -5.15), (17.6, -16), (12.9, -15.8), (13.1, -11.9), (4.6, -12.1)]), 0, 5.9))
    # south part, through to rue Petiet
    p.append(h.part(s.ring([(17.6, -5.15), (28.1, -5.6), (26.9, -25.4), (17.1, -25.7)]), 0, 5.5))
    p.append(h.part(s.ring([(17.6, -5.15), (28.1, -5.6), (27.8, -11.2), (17.6, -11.2)]), 5.5, 7.6))
    p.append(s.slope([(17.6, -5.15), (28.1, -5.6)], [(17.6, -11.2), (27.8, -11.2)], 7.6, 9.9))
    p.append(s.slope([(17.1, -25.7), (26.9, -25.4)], [(17.6, -11.2), (27.8, -11.2)], 5.5, 9.9))
    o = [(-7.7, F), (15.7, F), (28.1, -5.6), (26.9, -25.4), (17.1, -25.7), (17.7, -16), (12.9, -15.8), (13.1, -11.9), (-7.4, -12.5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 50, 'g': [
        '.###.......',
        '#####......',
        '#####...###',
        '#.#.#...###',
        '###########',
        '###########',
        '##.###.#.##',
        '##.###.#.##',
    ]}
