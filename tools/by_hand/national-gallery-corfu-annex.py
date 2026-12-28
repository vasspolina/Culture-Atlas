"""National Gallery, Corfu Annex: the Castellino building, Kato Korakiana, Corfu (annex opened 1993).

A long three-storey rendered house with a slim square tower at its eastern end, under a wide overhanging roof, and a low
wing beyond the tower. The annex also has a second house, the Castelletto; no photograph found shows which building that
is, so it is left out.

Plan: OpenStreetMap (ways 507744635 and 507744634), which the Esri aerial confirms within 2 m; the Hellenic Cadastre's
older aerial lies about 8 m to the south-east of both. The tower's width is read from the gallery's own photograph.
Heights: no survey is open here. They are scaled on that photograph, taken square to the front, from the mapped lengths:
house eaves 11.9 m, tower eaves 15.2 m and wing eaves 4.4 m above the door's level; the door stands 1.2 m above the paved
court (eight steps). Allow about 5 per cent. Estimated: the slopes of the roofs, seen only at a low angle and from above;
the back, which no photograph shows.

`along` runs east-north-east with the front (bearing 78), `out` runs south-south-east into the court.
"""


def draw(h):
    s = h.site(78, 39.688667, 19.831539)
    part, box = h.part, s.box
    p = []
    D = 1.2

    def roof(ring, base, top, rise, shape):
        p.append([[ring], base, top, rise, shape, None, 0])

    # The house.
    p.append(part(box(-20.1, 1.6, -5.4, 6.2), 0, D + 11.9))
    roof(box(-20.5, 1.7, -5.8, 6.6), D + 11.9, D + 14, 1.9, 'hipped')
    # The tower, set a little back from the house front.
    p.append(part(box(1.6, 6.3, -2, 3.4), 0, D + 15.2))
    roof(box(.5, 7.4, -3.1, 4.5), D + 15.2, D + 16.6, 1.2, 'pyramidal')
    # The low wing.
    p.append(part(box(1.6, 18.4, -5.6, -2), 0, D + 4.4))
    p.append(part(box(6.3, 18.4, -2, 3.4), 0, D + 4.4))
    roof(box(6.3, 18.7, -5.9, 3.7), D + 4.4, D + 6, 1.6, 'hipped')
    # The terrace before the door, with its flight of steps.
    p.append(part(box(-10.6, -6.3, 6.2, 9.4), 0, D))
    p.append(part(box(-2.8, 1.5, 6.2, 9.4), 0, D))
    p.append(part(box(-6.3, -2.8, 6.2, 7.6), 0, D))
    p.append(part(box(-6.3, -2.8, 7.6, 8.5), 0, .8))
    p.append(part(box(-6.3, -2.8, 8.5, 9.4), 0, .4))

    outline = s.ring([(-20.1, -5.4), (1.6, -5.6), (18.4, -5.6), (18.4, 3.4), (1.6, 3.4), (1.6, 9.4), (-10.6, 9.4), (-10.6, 6.2), (-20.1, 6.2)])
    # From the court: the long house, the tower under its wide roof, the low wing.
    mark = ['......#####',
            '.......###.',
            '.......#.#.',
            '##########.',
            '#.#.#.####.',
            '##########.',
            '#.#.#.####.',
            '###########',
            '#.#.#.#####',
            '###########']
    return {'o': [outline], 'p': p, 'v': 348, 'g': mark}
