"""Art Gallery of Uzbekistan (Fine Arts Gallery of the National Bank of Uzbekistan), 2 Buyuk Turon Street, Tashkent
(opened 2004).

From photographs of the signed south front and the south-east corner (Advantour, Orexca, uzbekistan1.com, Alamy:
"Art Gallery of Uzbekistan" is lettered on the wall behind the columns) and Esri's aerial view. One square block on a
red granite plinth: a ring of tall marble columns between solid corner blocks carries a deep flat entablature; the
walls stand back behind the columns, with the glazed entrance in the middle of the long south side; a shallow glass
dome rises from the middle of the flat roof, and three low rooflight bands run behind the south parapet.

Plan: OpenStreetMap maps the block (way 128164594, named, 69 by 54 m) and the dome; the aerial view agrees and gives
the roof's edge used here, the dome's place (12 m radius) and the rooflights. Height: OpenStreetMap's 15 m, which the
entrance doors in the front photograph bear out (doors about 2.2 m, the front seven times that); plinth 1.6 m,
columns to 11.6 m and entablature above are split by the same photograph. The dome cannot be seen from the street:
its 4.5 m rise is an estimate from its shadow. Columns: ten counted on the south front; the north and west sides are
taken to match the south and east ones, which is all the photographs show.
`along` runs east-south-east with the entrance front, `out` south-south-west towards the forecourt.
"""


def draw(h):
    s = h.site(110)
    part = h.part
    A0, A1, O0, O1 = -32.5, 38.0, -29.5, 24.5
    P, C, E = 1.6, 11.6, 15.0
    p = [part(s.box(A0, A1, O0, O1), 0, P),
         part(s.box(A0 + 4.5, A1 - 4.5, O0 + 4.5, O1 - 4.5), P, C),
         part(s.box(A0, A1, O0, O1), C, E)]
    for a in (A0, A1 - 7):
        for o in (O0, O1 - 7):
            p.append(part(s.box(a, a + 7, o, o + 7), P, C))       # the corner blocks
    n = 10
    for i in range(n):
        a = A0 + 7 + (A1 - A0 - 14) * (i + 1) / (n + 1)
        for o in (O0 + 1.2, O1 - 1.2):
            p.append(part(s.circle(a, o, 0.55, 8), P, C))
    n = 7
    for i in range(n):
        o = O0 + 7 + (O1 - O0 - 14) * (i + 1) / (n + 1)
        for a in (A0 + 1.2, A1 - 1.2):
            p.append(part(s.circle(a, o, 0.55, 8), P, C))
    p.append(part(s.box(-23, 28, 12, 21.5), E, E + 0.8))          # rooflight bands
    p.append(part(s.circle(1.5, -3.5, 12), E, E + 4.5, 4.5, 'dome'))
    mark = ['....###....',
            '..#######..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.box(A0, A1, O0, O1)], 'p': p, 'v': 20, 'g': mark}
