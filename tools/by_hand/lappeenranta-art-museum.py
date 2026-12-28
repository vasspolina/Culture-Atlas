"""Lappeenranta Art Museum, Kristiinankatu 8-10, in the fortress: two long one-storey yellow plastered barracks under hipped sheet-metal
roofs, side by side with their ends to the street, joined across the yard by a flat glazed passage that holds the entrance.
(The city's tourist pages call them barracks; no date for them was found in a source that names these two houses.)

Measured: every roof height and edge, from the National Land Survey's open laser scan of 2020, above the street in front of the end walls
(95.1 m above sea): eaves 4.8 m, ridges 9.5, passage 4.0. The yard lies 0.3 m higher than the street, up to 0.6 m at the back.
The plan is the scan's; OpenStreetMap's outline agrees with it to within about a metre (it lies half a metre further east).
Estimated: how far the eaves overhang the walls (0.45 m), from photographs.
Left out: chimneys, the small half-round roof vents, drainpipes, the sign, the green storehouse next door.

`along` runs east with the houses, towards the street (bearing 83.4), `out` south.
"""
B = 83.4


def draw(h):
    s = h.site(B, 61.064734, 28.182972)
    p = []
    e = .45
    for a0, a1, o0, o1 in ((-21.1, 21.8, -39.7, -23.2), (-21.1, 21.9, -9, 7.4)):
        p.append(h.part(s.box(a0 + e, a1 - e, o0 + e, o1 - e), 0, 4.5))
        p.append(h.part(s.box(a0, a1, o0, o1), 4.5, 9.5, 4.7, 'hipped'))
    # the glazed passage under its thin roof
    p.append(h.part(s.box(-2.4, 3.1, -23.65, -8.55), 0, 3.8))
    p.append(h.part(s.box(-2.7, 3.4, -23.65, -8.55), 3.8, 4))
    o = [(-20.65, -39.25), (21.35, -39.25), (21.35, -23.65), (3.1, -23.65), (3.1, -8.55), (21.45, -8.55), (21.45, 6.95), (-20.65, 6.95),
         (-20.65, -8.55), (-2.4, -8.55), (-2.4, -23.65), (-20.65, -23.65)]
    return {'o': [s.ring(o)], 'p': p, 'v': 280,
            'g': ['..#.....#..',
                  '.###...###.',
                  '#####.#####',
                  '###########',
                  '#.#.###.#.#',
                  '#.#.#.#.#.#',
                  '#####.#####']}
