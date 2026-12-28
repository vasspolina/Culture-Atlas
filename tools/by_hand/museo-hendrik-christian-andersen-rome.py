"""Museo Hendrik Christian Andersen, Via Pasquale Stanislao Mancini 20, Rome: Villa Helene, the sculptor's house, with the low studio wing on its
west side under a roof terrace and a glazed lantern.

Measured: the plan (the region's 1:5,000 map and the city's building volumes; OpenStreetMap agrees to 0.5 m) and two heights from the City of
Rome's building volumes: house 20.6 m, studio 8.5 m. The main cornice (16 m) and the band above the first floor come from fitting the camera of a
photograph of the south-east corner to that plan. The set-back top storey (a long block with a shallow projection in the middle of the east and west
fronts), the stair head and the lantern are placed from the state aerials of 2017 and 2020 and an Esri picture; the lantern's height (about 3 m) and
the stair head's are estimated from the ministry's photograph of the terrace. Seen: south, east and west sides; the north side only from above.
Left out: window surrounds, balconies, chimneys, the garden wall.

`along` runs east-north-east with Via Mancini, `out` towards that street, from 41.91415, 12.47267.
"""


def draw(h):
    s = h.site(73, 41.91415, 12.47267)
    part, box, r = h.part, s.box, s.ring

    def grown(a0, a1, o0, o1, base, top, d=0.8):
        return part(box(a0 - d, a1 + d, o0 - d, o1 + d), base, top)
    house = (-5.2, 19.0, -10.5, 7.6)
    attic = [(-2.2, 14.8, -10.3, 6.7), (-5.0, -2.2, -7.0, 1.5), (14.8, 18.8, -7.0, 1.5)]
    p = [part(r([(-18.6, -10.5), (-5.2, -10.4), (-5.2, 7.5), (-18.5, 7.7)]), 0, 8.5),      # studio, its roof a terrace
         part(box(-13.0, -8.0, -7.8, 1.8), 8.5, 11.4, 1.5, 'hipped'),                      # glazed lantern
         part(box(*house), 0, 15.8),
         grown(*house, 15.8, 16.4)]                                                        # main eaves
    p += [part(box(*a), 16.4, 20.0) for a in attic]
    p += [grown(*a, 20.0, 20.6) for a in attic]
    p.append(part(box(-4.6, 1.0, -10.3, -6.4), 16.4, 22.4))                                # stair head
    o = [r([(-18.6, -10.5), (19.0, -10.5), (19.0, 7.6), (-5.2, 7.5), (-18.5, 7.7)])]
    mark = ['....#####..',
            '...#######.',
            '....#.#.#..',
            '..#########',
            '...#.#.#.#.',
            '...#######.',
            '...#.#.#.#.',
            '##########.',
            '#.##.#.#.#.',
            '##########.']
    # From the corner of Via Mancini, south-east of the house.
    return {'o': o, 'p': p, 'v': 305, 'g': mark}
