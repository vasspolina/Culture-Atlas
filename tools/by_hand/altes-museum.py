"""Altes Museum, Berlin (Karl Friedrich Schinkel, 1823 to 1830; burnt out in 1945, rebuilt 1951 to 1966).

OpenStreetMap outlines the museum well (the 87 by 54 m block with its two courts as holes) but stands it as one hipped
block to 24 m with the rotunda's cube as a smaller cross-shaped part to 30.9 m, and no colonnade. Here the mapped
outline and courts are kept; the front is opened into Schinkel's colonnade of eighteen Ionic columns on its plinth,
with the stair to the Lustgarten, and the cube over the rotunda is redrawn from photographs (Wikimedia Commons: the
south front from the Lustgarten, 2011; the colonnade hall, 1939 and 2017; a raised view of the front from before 1854;
Friedrich Thiele's view from the Spree, 1830).

Published: 87 by 55 m, about 20 m high, two storeys (German Wikipedia); eighteen Ionic columns on the Lustgarten front;
a rotunda rising 23 m through both storeys under a coffered dome, hidden inside a square attic block (SMB, Google Arts
& Culture); two courts either side of it.
Estimated from the photographs (front scaled to 87 m): the plinth 3.8 m; the columns 13 m with their capitals, on
centres 4.4 m apart from along = 6 to 81, between two corner piers; the cornice 19 m with a low parapet and roofs to
20.5 m; the colonnade hall 6.5 m deep; the stair 33 m wide, stepping out 6 m in front of the plinth; the attic block
29 by 29 m, centred between the courts, to 27 m (about 7 m above the cornice in the raised view, enough to hold a
rotunda 23 m high from the main floor).

`along` runs east-north-east (57.8 degrees) along the south front, from the south-west corner (along = 0) to the
south-east corner (along = 87); `out` runs square to it, positive towards the Lustgarten, so the building lies at
out = 0 (the column line) to out = -53.8 (the back on the Bodestrasse side). Courts: along 12 to 28 and 59 to 75.
"""


def draw(h):
    s = h.site(57.8, 52.519042, 13.398454)
    part = h.part

    def B(a0, a1, d0, d1):
        """A box between two depths behind the column line (depth = -out)."""
        return s.box(a0, a1, -d0, -d1)

    # The mapped outline and its two courts.
    outline = [[13.398454, 52.519042], [13.398034, 52.519452], [13.399116, 52.519864], [13.399541, 52.519458],
               [13.398454, 52.519042]]
    court_e = [[13.398919, 52.519602], [13.398929, 52.519593], [13.398917, 52.519588], [13.398952, 52.519554],
               [13.399005, 52.519575], [13.399059, 52.519523], [13.399007, 52.519503], [13.399039, 52.519472],
               [13.399052, 52.519477], [13.399062, 52.519468], [13.399233, 52.519535], [13.399227, 52.519541],
               [13.39924, 52.519546], [13.399112, 52.519669], [13.399099, 52.519664], [13.399093, 52.51967],
               [13.398919, 52.519602]]
    court_w = [[13.398343, 52.519367], [13.398332, 52.519363], [13.398449, 52.519248], [13.398462, 52.519253],
               [13.39847, 52.519245], [13.398647, 52.519311], [13.39864, 52.519318], [13.398652, 52.519323],
               [13.398618, 52.519356], [13.398555, 52.519332], [13.398504, 52.519383], [13.398563, 52.519405],
               [13.398531, 52.519436], [13.398518, 52.519431], [13.398509, 52.51944], [13.398336, 52.519374],
               [13.398343, 52.519367]]

    D = 6.5      # depth of the colonnade hall
    BACK = 53.8
    # The block behind the colonnade, to the cornice, around the two courts.
    body = s.ring([(0.0, -D), (87.0, -D), (87.0, -BACK), (0.2, -BACK)])
    p = [[[body, court_w, court_e], 0, 19.0, 0, '', None, 0]]
    # Its low roofs behind the parapet: the front range, the back range, and the two end ranges.
    p.append(part(B(0.5, 86.5, D, 18.4), 19.0, 20.5, 1.5, 'gabled'))
    p.append(part(B(0.5, 86.5, 35.5, BACK - 0.5), 19.0, 20.5, 1.5, 'gabled'))
    p.append(part(B(0.5, 12.0, 18.4, 35.5), 19.0, 20.5, 1.5, 'hipped'))
    p.append(part(B(75.0, 86.5, 18.4, 35.5), 19.0, 20.5, 1.5, 'hipped'))
    # The plinth under the colonnade, and the stair from the Lustgarten, stepping out in front of it.
    p.append(part(B(0, 87, 0, D), 0, 3.8))
    for i, (o0, top) in enumerate([(6.0, 1.3), (4.0, 2.5), (2.0, 3.8)]):
        p.append(part(s.box(27.0, 60.0, o0, o0 - 2.0), 0, top))
    # The two corner piers and the eighteen Ionic columns.
    p.append(part(B(0, 3.0, 0, D), 3.8, 17.0))
    p.append(part(B(84.0, 87.0, 0, D), 3.8, 17.0))
    for i in range(18):
        p.append(part(s.circle(6.0 + 4.4 * i, -0.9, 0.7, 12), 3.8, 17.0))
    # The entablature over the colonnade, to the cornice.
    p.append(part(B(0, 87, 0, D), 17.0, 19.0))
    # The attic block over the rotunda, flat, with its cornice.
    p.append(part(B(29.0, 58.0, 11.5, 40.5), 19.0, 26.3))
    p.append(part(B(28.6, 58.4, 11.1, 40.9), 26.3, 27.0))
    # Its mark: the south front, the attic block over the colonnade on its plinth.
    mark = ['..#######..',
            '..#######..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the Lustgarten, looking north-north-west at the colonnade.
    return {'o': [outline, court_w, court_e], 'p': p, 'v': 328, 'g': mark}
