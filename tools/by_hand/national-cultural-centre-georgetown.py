"""National Cultural Centre, Homestretch Avenue, Georgetown (opened 1976): the big box under its overhanging crown.

One rectangular block, 67 by 39 m, four levels high, whose top level is a heavy band of red-brown panels that leans out
over the walls all the way round; at the east end, towards Mandela Avenue, a low flat entrance canopy for cars stands
out from the front, north of the middle. From photographs captioned as the Centre (National Trust of Guyana, Guyana
Chronicle 2014, an old postcard on the Images Guyana weblog, the Centre's own page) and Esri's satellite picture.
OpenStreetMap's outline, which carries the name, is the roof's edge and agrees with the satellite picture; the walls
under the crown are taken 2.5 m inside it. Heights read from the photographs against the van under the canopy: canopy
about 6 m, underside of the crown about 15 m, top about 18.5 m. The balconies and outside stairs on the front corners,
the low service range along the south side and the small red plant house on the roof are left out.
`along` runs east-south-east with the long sides, `out` runs south-south-west. The front is the end at along = 41.
"""


def draw(h):
    s = h.site(104.7, 6.80261, -58.14002)
    a0, a1, o0, o1 = -25.8, 41.1, -16.2, 22.8
    p = [h.part(s.box(a0 + 2.5, a1 - 2.5, o0 + 2.5, o1 - 2.5), 0, 15),        # the walls
         # the crown: widest at the bottom edge of its slope, leaning back to the roof
         h.part(s.box(a0, a1, o0, o1), 15, 16),
         h.part(s.box(a0 + 0.5, a1 - 0.5, o0 + 0.5, o1 - 0.5), 16, 17.3),
         h.part(s.box(a0 + 1.1, a1 - 1.1, o0 + 1.1, o1 - 1.1), 17.3, 18.5),
         # the entrance canopy on its posts
         h.part(s.box(a1 - 2.5, 50, -8.6, 5.6), 4.5, 6)]
    for a in (44, 49.4):
        for o in (-8, 5):
            p.append(h.part(s.box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 0, 4.5))
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '.#########.',
            '.#.#####.#.',
            '.#########.',
            '.#.#####.#.',
            '.###...###.',
            '.###...###.']
    return {'o': [s.box(a0 + 2.5, a1 - 2.5, o0 + 2.5, o1 - 2.5)], 'p': p, 'v': 285, 'g': mark}
