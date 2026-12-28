"""Palazzo Fava, Via Manzoni 2, Bologna: five tall arches on columns along the street, two rows of windows over them, and behind the cornice a
higher roof set back 1.7 m from the front.

Measured, from the city's open map: the plan with its light well, the eaves over the street (18.9 m) and the eaves of the higher roof (22.3), both
counted from the street, 56.5 m above the sea. Dated aerials (Esri World Imagery and its archive) show the step between the two roofs, the ridge
and the well.
Photographs seen: the front straight on and from both ends (viaggiart.com, portici.comune.bologna.it, italia.it, studioleonardo.it). No view of the back.
Estimated: the ridge (25 m, from a tiled roof's usual slope), the depth of the portico (3.6 m), its floor and the height of its columns (scaled from
the front). The low glass-roofed hall behind is a separate building on the maps and is left out, as no source says it is the museum's.

Frame: h.site(104, 44.4963716, 11.3423527): `along` runs east down the street, `out` south, away from it; the front stands at out = -7.4.
"""


def draw(h):
    s = h.site(104, 44.4963716, 11.3423527)

    def lean(pts, base, high, low, falls):
        q = h.part(s.ring(pts), base, high, high - low, 'skillion')
        q[5] = falls
        return q
    outline = [(-9.3, -7.4), (8.3, -7.4), (8.3, -5.7), (7.7, 3.4), (8, 12.7), (-7.8, 13.3), (-8.4, 4.4), (-3.1, 4.1), (-3.4, 0), (-8.7, .1), (-9.1, -5.7)]
    p = [h.part(s.ring([(-9.3, -7.4), (8.3, -7.4), (8.2, -3.8), (-9, -3.8)]), 0, 1.2),      # floor of the portico
         h.part(s.ring([(-9, -3.8), (8.2, -3.8), (7.7, 3.4), (8, 12.7), (-7.8, 13.3), (-8.4, 4.4), (-3.1, 4.1), (-3.4, 0), (-8.7, .1)]), 0, 22.2),
         h.part(s.ring([(-9.3, -7.4), (8.3, -7.4), (8.3, -5.7), (-9.1, -5.7)]), 6.3, 18.8),
         h.part(s.ring([(-9.1, -5.7), (8.3, -5.7), (8.2, -3.8), (-9, -3.8)]), 6.3, 22.2),
         lean([(-9.4, -8), (8.4, -8), (8.3, -5.7), (-9.1, -5.7)], 18.7, 19.6, 18.9, 14),
         lean([(-9.1, -6.3), (8.3, -6.3), (7.7, 3.5), (-3.1, 3.5), (-3.4, 0), (-8.7, .1)], 22.1, 25, 22.2, 14),
         lean([(-8.4, 3.5), (7.7, 3.5), (8, 13.3), (-7.8, 13.9)], 22.1, 25, 22.2, 194)]
    for i in range(6):
        a = -8.9 + i * 3.36
        p.append(h.part(s.circle(a, -7, .36, 12), 1.2, 6.3))
    return {
        'o': [s.ring(outline)],
        'p': p,
        'v': 222,
        'g': ['###########',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '##.##.##.##',
              '#..#..#..#.',
              '#..#..#..#.',
              '###########'],
    }
