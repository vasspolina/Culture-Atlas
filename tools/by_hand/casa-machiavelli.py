"""Casa di Machiavelli, Via Scopeti 64, Sant'Andrea in Percussina (San Casciano in Val di Pesa): a long stone house on the road, three storeys at
its south-west end and two in the longer part beside it, whose front bends with the road. The plaque to Machiavelli is on the lower part.

Measured, from Tuscany's open data: the plan (building survey of 2009, three units; it agrees with the 2019 aerial) and the roofs (2021 1 m surface
model). Heights count from the road at the front, 261.4 m above the sea: tall part eaves 10.3, ridge 11.1; low part front eaves 7.1, ridge 9.1, rear
eaves 7.7; lean-to at the back 8.1 falling to 7.2.
Photographs seen: the road front from the south-west (bubblyliving.com, ilsole24ore.com), straight on (scuolaguido.altervista.org,
florenceunveiled.com) and from the north-east (gonews.it). No view of the back: it follows the aerial and the surface model.
Taken as the house: the stone front with the plaque, its door and the parts behind it. Left out, as no source seen gives them to the museum: the plastered
house joined to its south-west end, the terrace and sheds behind, and the tavern across the road (the Albergaccio, a restaurant).

Frame: h.site(44.5, 43.68269, 11.19733): `along` runs north-east with the tall part's front, `out` south-east; the front faces `out`.
"""


def draw(h):
    s = h.site(44.5, 43.68269, 11.19733)

    def lean(ring, high, low, falls):
        q = h.part(s.ring(ring), 0, high, high - low, 'skillion')
        q[5] = falls
        return q
    return {
        'o': [s.ring([(-14.6, 4.7), (.8, 4.7), (9.8, 5.1), (25.1, 2.5), (24.6, 0), (22.3, -9.4), (15.4, -7.9), (15.3, -8.9), (-.5, -7.3), (-.1, -4.3), (-15.5, -4.3)])],
        'p': [
            lean([(-14.6, 4.7), (.8, 4.7), (.4, .2), (-15.1, .2)], 11.1, 10.3, 134.5),                                         # three-storey part
            lean([(-15.1, .2), (.4, .2), (-.1, -4.3), (-15.5, -4.3)], 11.1, 10.3, 314.5),
            lean([(.8, 4.7), (9.8, 5.1), (25.1, 2.5), (24.6, 0), (24.1, -2), (.1, -2)], 9.1, 7.1, 134.5),                      # two-storey part, bent front
            lean([(.1, -2), (15.7, -2), (15.3, -8.9), (-.5, -7.3)], 9.1, 7.7, 314.5),
            lean([(15.7, -2), (24.1, -2), (23.4, -5.5), (15.9, -4.3)], 9.1, 8.4, 314.5),
            lean([(15.9, -4.3), (23.4, -5.5), (22.3, -9.4), (15.4, -7.9)], 8.1, 7.2, 314.5),                                   # lean-to behind
        ],
        'v': 280,
        'g': ['#####......',
              '#.#.#######',
              '#####.#.#.#',
              '#.#.#######',
              '#####.#.#.#',
              '##.########',
              '##.########'],
    }
