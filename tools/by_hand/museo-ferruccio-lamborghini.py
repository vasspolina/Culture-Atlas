"""Museo Ferruccio Lamborghini, Funo di Argelato: a former oil-hydraulics works, one wide shed under a sawtooth roof.

Eleven roof teeth with their glass to the north stand behind a low flat-roofed front range with a white canopy, towards the
Galliera road. The museum has held the works since 2014 (Ruoteclassiche, 2014).

Plan: OpenStreetMap (the front, and the stepped south-west corner), checked against Esri's aerial picture of 28 October 2023,
which gives the teeth: one every 8.0 m, a slope of about 6 m and a leaning glass strip of about 2 m. The street photographs
show the same teeth above the front, rising to the north. Heights: the canopy (4.2 m) is scaled from a man at the door in
Ruoteclassiche's photograph; the ridges (8.2 m) are worked out from the far teeth in a second one, to within about a metre;
the gutters (5.8 m) are estimated. The regional map gives 6 and 10 m, which the photographs do not bear out.
Left out: the sign, the grey concrete screens and machines on the front roof, and the works that join it on the south.

`along` runs south (192 degrees) with the street front; `out` runs west, from the front to the back.
"""


def draw(h):
    s = h.site(192, 44.607896, 11.368517)
    part, box = h.part, s.box
    gutter, ridge = 5.8, 8.2
    f = 3.3                                   # where the shed begins, behind the front range
    tops = [-18.4] + [-8.3 + 8.02 * k for k in range(11)]     # the high edge of each tooth
    back = lambda a: 62.3 if a < -10 else 70.6 if a < 60 else 43.2 if a < 69 else 23.6
    p = [part(s.ring([(-18.4, f), (80.9, f), (80.9, 23.6), (72.0, 23.6), (72.0, 43.2), (63.1, 43.2), (63.1, 70.6),
                      (-10.3, 70.6), (-10.3, 62.3), (-18.4, 62.3)]), 0, gutter),
         part(s.ring([(-18.4, -3.4), (87.1, -3.4), (87.1, 8.2), (80.9, 8.2), (80.9, f), (-18.4, f)]), 0, 4.2),
         part(box(-18.4, 87.1, -4.6, -3.4), 3.4, 4.2)]        # the canopy
    for i, a in enumerate(tops):
        end = tops[i + 1] - 2.0 if i + 1 < len(tops) else 80.9
        p.append([[box(a, end, f, back(a))], gutter, ridge, ridge - gutter, 'skillion', 192, 0])
        if i:
            p.append([[box(a - 2.0, a, f, back(a - 2.0))], gutter, ridge, ridge - gutter, 'skillion', 12, 0])
    ring = s.ring([(-18.4, -4.6), (87.1, -4.6), (87.1, 8.2), (80.9, 8.2), (80.9, 23.6), (72.0, 23.6), (72.0, 43.2),
                   (63.1, 43.2), (63.1, 70.6), (-10.3, 70.6), (-10.3, 62.3), (-18.4, 62.3)])
    # Its mark: the teeth of the roof over the long low front and its windows.
    mark = ['..#...#...#',
            '.##..##..##',
            '###.###.###',
            '###########',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [ring], 'p': p, 'v': 250, 'g': mark}
