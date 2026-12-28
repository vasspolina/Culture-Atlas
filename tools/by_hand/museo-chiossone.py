"""Museo d'Arte Orientale Edoardo Chiossone, Genoa (Mario Labo; designed from 1948, built 1953-71, says the city's museums site and the national catalogue):
a long exhibition hall under a low green roof on a bastion of the Villetta Di Negro park, over a lower storey that runs on as a flat-roofed entrance block.

Measured, from the City of Genoa's survey (1:1,000 map and building volumes) and the Liguria region's map, which agree to 0.5 m: the plan (hall 26 by 16 m,
entrance block 15 by 15 m), ground 59.55 m above sea, terrace roof 64.8, hall eaves 73.1, top of the hall roof 74.1. So 5.2, 13.5 and 14.5 m above the
walk in front.
From the city's 10 cm aerial and photographs of the south-west front: a roof of two shallow slopes with the ridge along the middle, overhanging about
0.8 m; a slab across the front at the terrace level. Estimated: slab thicknesses. The hill rises behind, so the north-east side shows less.
Left out: the grilles, the railing, the steps to the door and the park's bastion.

`along` runs south-east (bearing 134), `out` south-west; the front over the city is `+out`, the entrance is on the `+along` end.
"""


def draw(h):
    s = h.site(134, 44.41121, 8.93624)
    r, part = s.ring, h.part
    def q(a0, a1, o0, o1):       # the walls run 3.7 degrees off the frame
        k = .065
        return r([(a - k * o, o + k * a) for a, o in ((a0, o0), (a1, o0), (a1, o1), (a0, o1))])
    return {
        'o': [q(-29.4, 10.7, -8.6, 6.8)],
        'p': [
            part(q(-29.4, 10.7, -8.6, 6.8), 0, 4.8),
            part(q(-4, 11.7, -8.6, 7.7), 4.8, 5.2),       # flat roof of the entrance block
            part(q(-29.4, -4, 6.8, 7.7), 4.8, 5.2),       # its slab carried along the front
            part(q(-29.4, -4, -8.6, 6.8), 4.8, 13.1),
            part(q(-30.2, -3.2, -9.4, 7.6), 13.1, 14.5, 1.0, 'gabled'),
        ],
        'v': 25,
        'g': ['#########..',
              '#########..',
              '#.#.#.#.#..',
              '#.#.#.#.#..',
              '#########..',
              '#########..',
              '###########',
              '###########',
              '###########'],
    }
