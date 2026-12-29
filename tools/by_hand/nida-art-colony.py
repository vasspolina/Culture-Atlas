"""Nida Art Colony of the Vilnius Academy of Arts, E. A. Jonuso g. 3, Nida: two old brick warehouses remade as dark timber
sheds with three steep gables side by side.

The west shed (first phase, 2011) has its gables to the road, three rows of roof running back from them, a roof terrace
where the middle row stops, and slatted verandas with red walls along both sides. The east shed (second phase, 2015)
repeats the three rows, with an open court on the side towards the first. A plank deck runs between them.

From OpenStreetMap (ways 616755141 and 616755142): both outlines, 34 x 35 m and 26 x 34 m.
From an aerial photograph of the west shed (Nida Art Colony, Flickr): the glazed joint behind the gables, the terrace.
From Esri's aerial photograph: the east shed's roofs and court.
Estimated from photographs by people, steps and storeys: eaves 7.2 m, ridges 11.4 m, terrace 4.7 m, deck 0.9 m. The east
shed is given the same heights; no photograph from the ground was found of it in its present state.
Seen: the gables and the south veranda from two ends, the deck, both sheds from above.

`along` runs east-north-east with the ridges (bearing 64.2), `out` runs to the south-south-east side.
"""


def draw(h):
    b = 64.2
    s = h.site(b, 55.29977, 20.985969)
    part, box = h.part, s.box
    eave, ridge, deck = 7.2, 11.4, .9
    down, up = (b + 90) % 360, (b + 270) % 360
    rows = [(-17.4, -5.8), (-5.8, 5.8), (5.8, 17.4)]
    p = []

    def shed(a0, a1, o0, o1, base=0, e=eave, r=ridge):
        m = (o0 + o1) / 2
        p.append([[box(a0, a1, o0, m)], base, r, round(r - e, 2), 'skillion', up, 0])
        p.append([[box(a0, a1, m, o1)], base, r, round(r - e, 2), 'skillion', down, 0])

    # West shed: the front of three gables, the glazed joint, then two long rows and the short middle one.
    for o0, o1 in rows:
        shed(-17.1, -9, o0, o1, 4.7 if o0 != -5.8 else 0)
        shed(-9, -7.8, o0 + .4, o1 - .4, 4.7 if o0 != -5.8 else 0, eave - .2, ridge - .5)
        shed(-7.8, 17.1 if o0 != -5.8 else -2, o0, o1, 4.7 if o0 != -5.8 else 0)
    # Under the outer rows the walls stand back behind a plinth and slats.
    p.append(part(box(-17.1, 17.1, -17.4, 17.4), 0, deck))
    p.append(part(box(-17.1, 17.1, -15.4, -5.8), deck, 4.7))
    p.append(part(box(-17.1, 17.1, 5.8, 15.4), deck, 4.7))
    p.append(part(box(-2, 17.1, -5.8, 5.8), 0, 4.7))
    for k in range(12):
        a = -16.9 + k * 3.05
        for o in (-17.3, 17.0):
            p.append(part(box(a, a + .3, o, o + .3), deck, 4.7))

    # The deck between, with its steps, and the east shed.
    p.append(part(box(17.1, 19.3, -16.6, 17.4), 0, deck))
    p.append(part(box(15.6, 19.3, 17.4, 18.9), 0, .45))
    for o0, o1 in ((-16.6, -5.2), (-5.2, 6.2), (6.2, 17.6)):
        shed(19.3 if o0 != -5.2 else 29.6, 44.8, o0, o1)
    p.append(part(box(19.3, 29.6, -5.2, 6.2), 0, deck))

    outline = s.ring([(-17.1, -17.4), (17.1, -17.4), (17.1, -16.6), (44.8, -16.6), (44.8, 17.6), (19.3, 17.6), (19.3, 18.9), (15.6, 18.9), (15.6, 17.4), (-17.1, 17.4)])
    # The three gables and their small windows.
    mark = ['.#...#...#.',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [outline], 'p': p, 'v': 35, 'g': mark}
