"""Mandala House, Blantyre: the manager's house of the African Lakes Corporation, built in 1882 and the oldest standing
building in Malawi; a national monument, now the Society of Malawi's library and archive with a gallery and cafe.

Two brick storeys with verandas on both floors along the front and round the north-east end, on timber posts, under
one hipped roof of red iron sheets; the south-west end is a plain brick wall.
The outline is OpenStreetMap's (way 368855097, 25 x 13 m with a lean-to behind); Esri's aerial picture shows the same
roof about 7 m to the north-east, and the drawing stays where OpenStreetMap has it. Photographs seen (Alamy, Wikipedia,
malawitravel.org, each captioned Mandala House; one with the monument's board): the garden front, both front corners.
Read from them, by the doors and the two floors: eaves 6.4 m, ridge 10 m. The back was seen only from above; its
lean-to (3.2 m) is an estimate, and the cafe's roof east of it is left out.
`along` runs north-east (39.4 degrees) with the garden front; `out` runs south-east, to the back.
"""


def draw(h):
    s = h.site(39.4)
    part, box = h.part, s.box
    a0, a1, o0, o1, d = -24.7, 0.5, -3.5, 9.5, 2.2          # under the roof; depth of the verandas
    p = [
        part(box(a0, a1 - d, o0 + d, o1), 0, 6.4),                        # brick house behind the verandas
        part(box(a0, a1, o0, o1), 3.1, 3.4),                              # upper veranda floor
        part(box(a0 - 0.5, a1 + 0.5, o0 - 0.5, o1 + 0.3), 6.4, 10.0, 3.6, 'hipped'),
        part(box(-20.8, 0.5, o1, 14.0), 0, 3.2),                          # lean-to at the back
        part(box(-13.6, -10.6, o0 - 1.6, o0), 0, 0.6),                    # steps up from the garden path
    ]
    n = 6
    for i in range(n):                                                    # posts of the front verandas
        a = a0 + 0.1 + (a1 - a0 - 0.4) * i / (n - 1)
        p.append(part(box(a, a + 0.2, o0, o0 + 0.2), 0, 6.4))
    for o in (o0 + 3.2, o0 + 6.4, o0 + 9.6):                              # and of the north-east end
        p.append(part(box(a1 - 0.2, a1, o, o + 0.2), 0, 6.4))
    outline = [(a0, o0), (a1, o0), (a1, 14.0), (-20.8, 14.0), (-20.8, o1), (a0, o1)]
    # The hipped roof over two floors of veranda posts.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###']
    return {'o': [s.ring(outline)], 'p': p, 'v': 129, 'g': mark}
