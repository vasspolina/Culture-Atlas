"""Thielska galleriet, the Thiel Gallery, Blockhusudden, Stockholm (Ferdinand Boberg for the banker Ernest Thiel, 1904
to 1907).

A white plastered villa with top-lit picture halls. On the garden front, to the southwest, two plain windowless halls
stand either side of a tower under a green dome; small turrets with golden globes mark the corners. At the southeast end
a larger hall lies across, with curved gables, a lower room with a balustrade before it and a round bay at the corner.
On the entrance side, to the northeast, lower wings with green mansard roofs and a taller tower with a pediment.

Sources: OpenStreetMap way 143603510 (outline only); an aerial view (Esri World Imagery) for the halls, roofs and dome;
photographs on tengbom.se (garden front, entrance front) and thielskagalleriet.se (garden front in snow). Architect and
dates: thielskagalleriet.se.

No height is published. Estimated from the photographs, scaled by people on the entrance steps and by the width of the
dome: halls 12 m, dome tower 14 m to its cornice and 16.6 m to the top, pediment tower 15.6 m, mansard wings 10 m. The
ground falls about 3 m from the garden to the entrance court; it is drawn level, midway. The place of the pediment tower
is read from a leaning aerial view and may be a metre out. The former stable to the north is not drawn.

`along` runs southeast down the garden front (bearing 140.5), `out` runs southwest to the garden, from the record's pin.
"""


def draw(h):
    D = 140.5
    s = h.site(D)
    part, b = h.part, s.box

    def hall(a0, a1, o0, o1, top):
        """A windowless hall: its parapet, and the low glazed roof behind it."""
        return [part(b(a0, a1, o0, o1), 0, top), part(b(a0 + 0.9, a1 - 0.9, o0 + 0.9, o1 - 0.9), top, top + 0.9, 0.9, 'hipped')]

    def mansard(a0, a1, o0, o1, eave, top):
        r = [part(b(a0, a1, o0, o1), 0, eave)]
        for i in range(3):
            d = 0.25 + 0.4 * i
            r.append(part(b(a0 + d, a1 - d, o0 + d, o1), eave + (top - eave) * i / 3, eave + (top - eave) * (i + 1) / 3))
        return r

    def cut(a, o, r, c):
        """A square of half-side r with its corners cut by c."""
        return s.ring([(a - r + c, o - r), (a + r - c, o - r), (a + r, o - r + c), (a + r, o + r - c), (a + r - c, o + r),
                       (a - r + c, o + r), (a - r, o + r - c), (a - r, o - r + c)])

    p = hall(-19.6, -7.9, -7.8, 0.5, 12.0) + hall(-1.7, 8.8, -7.8, 0.5, 12.0)
    p.append(part(b(-7.9, -1.7, -7.8, 0.5), 0, 11.0))
    # The hall across the southeast end, its roof and the curved gables at both ends.
    p.append(part(b(8.8, 20.2, -22.3, -2.8), 0, 12.2))
    q = part(b(10.0, 19.0, -20.5, -3.6), 12.2, 13.2, 1.0, 'gabled')
    p.append(q)
    for o in (-22.3, -3.4):
        p += [part(b(10.6, 18.4, o, o + 0.6), 12.2, 12.9), part(b(11.8, 17.2, o, o + 0.6), 12.9, 13.5), part(b(13.0, 16.0, o, o + 0.6), 13.5, 13.9)]
    # The room with the balustrade, and the round bay at the corner.
    p.append(part(b(7.8, 20.2, -2.8, 3.6), 0, 8.4))
    p += [part(b(7.8, 20.2, 3.2, 3.6), 8.4, 9.4), part(b(7.8, 8.2, 0.5, 3.2), 8.4, 9.4), part(b(19.8, 20.2, -2.8, 3.2), 8.4, 9.4)]
    p.append(part(s.circle(19.9, 3.7, 3.0, 28), 0, 7.8))
    # The dome tower: body, upper stage, cornice, dome and flagpole; its balcony; the low round terrace before it.
    A, O = -4.8, 2.0
    p.append(part(cut(A, O, 3.8, 1.2), 0, 11.0))
    p.append(part(cut(A, O, 3.6, 1.3), 11.0, 13.4))
    p.append(part(cut(A, O, 3.9, 1.4), 13.4, 13.9))
    p.append(part(s.circle(A, O, 3.4, 24), 13.9, 16.6, 2.7, 'dome'))
    p.append(part(s.circle(A, O, 0.12, 8), 16.4, 21.5))
    p.append(part(b(A - 2.2, A + 2.2, 5.8, 6.9), 6.4, 7.4))
    p.append(part(s.ring([(-13.4, 0.5), (-13.4, 3.3), (-12.4, 5.7), (-10.4, 7.9), (-7.8, 8.6), (-4.7, 8.1), (-2.2, 6.2), (-0.9, 3.5), (-0.7, 0.5)]), 0, 2.2))
    # The turrets with the golden globes on the corners of the two halls.
    for a, o in ((-18.8, -0.3), (-18.8, -7.0), (-8.7, -7.0), (8.0, -0.3), (8.0, -7.0)):
        p.append(part(b(a - 0.75, a + 0.75, o - 0.75, o + 0.75), 12.0, 13.6))
        p.append(part(s.circle(a, o, 0.35, 8), 13.6, 14.3))
    # The entrance side: two mansard wings, the recess between them, the bay by the door, the tower with its pediment.
    p += mansard(-20.1, -13.9, -16.0, -7.8, 7.6, 10.0) + mansard(1.3, 8.8, -15.6, -7.8, 7.6, 10.0) + mansard(-13.9, 1.3, -12.7, -7.8, 7.2, 9.6)
    p.append(part(b(-14.3, -8.7, -13.4, -7.8), 0, 15.6, 1.2, 'gabled'))
    p[-1][5] = D
    p.append(part(s.circle(-9.6, -12.2, 3.0, 24), 0, 6.4))
    p.append(part(b(-6.4, -3.0, -15.6, -12.7), 0, 1.5))
    # The low rooms at the northwest end.
    p.append(part(b(-26.8, -19.6, -4.0, 3.7), 0, 5.2))
    p.append(part(b(-22.4, -19.6, -8.8, -4.0), 0, 7.6))
    outline = s.ring([(-26.9, 3.7), (-26.7, -4.0), (-22.5, -4.0), (-22.4, -8.8), (-20.2, -8.8), (-20.1, -16.0), (-13.9, -15.9),
                      (-13.9, -12.8), (1.3, -12.6), (1.3, -15.6), (8.1, -15.5), (8.1, -22.5), (20.2, -22.3), (20.2, 1.0),
                      (22.7, 2.6), (22.7, 4.9), (20.8, 6.6), (18.8, 6.5), (17.0, 4.6), (17.0, 3.6), (7.8, 3.4), (7.7, 0.7), (-0.7, 0.8),
                      (-0.9, 3.5), (-2.2, 6.2), (-4.7, 8.1), (-7.8, 8.6), (-10.4, 7.9), (-12.4, 5.7), (-13.4, 3.3), (-13.4, 0.4),
                      (-19.6, 0.3), (-19.6, 3.8)])
    # Its mark: the dome on its tower between two blank halls with turrets.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '#..#####..#',
            '####.#.####',
            '###########',
            '####.#.####',
            '###########',
            '#.##.#.##.#',
            '###########']
    # From the garden south of the house, looking up at the dome.
    return {'o': [outline], 'p': p, 'v': 25, 'g': mark}
