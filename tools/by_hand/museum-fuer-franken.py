"""Museum fuer Franken, Festung Marienberg, Wuerzburg: the New Armoury (Neues Zeughaus) of the fortress, where the museum
has been since 1946-47, with the pavilion that joins it to the fore-castle, the Echterbastei.

Two long wings under one slate roof meet at an angle round the armoury court; a short three-storey wing (the
Kommandantenbau) stands out from the west wing beside the museum's door; the Echterbastei ends the south wing under a
pyramid roof. The rest of the fortress is left out: the fore-castle, the guard house and the main castle, where the
museum no longer shows its collection.

Measured: Bavaria's open LoD2 building model (DEBY_LOD2_564764, 564765, 564766) for plan, eaves and ridges, checked
against the state's 20 cm surface model and aerial. Heights count from 261.5 m above sea, a mean level: the court lies
at about 263.6 m, the foot of the short wing at 260.4 m. Armoury eaves 14.8 m outside and 15.7 m on the court, ridge
21.7 m; short wing 15.7 and 18 m; Echterbastei 17 and 25.3 m.
From sources: museum in the Zeughaus and adjoining Echterbastei, opened 1947 (landeskunde-online.de). That the short wing
belongs to it is judged from the museum's banner on its end wall. Left out: arches, cornices, roof windows.
Seen: the short wing with the court front beside it, the museum door, distant aerials; not the outer sides close up.

Frame: h.site(90, 49.789914, 9.917663): `along` runs east, `out` south.
"""


def draw(h):
    s = h.site(90, 49.789914, 9.917663)
    P = []

    def slope(pts, eave, top, way):
        P.append([[s.ring(pts)], 0, top, round(top - eave, 2), 'skillion', way, 0])

    n0, n1, r0, r1 = (-9.7, -18.4), (8.3, -19.7), (-.1, -10.8), (0, 37.6)
    k, w, e0, e1, e2 = (8.3, 32.5), (-9.4, 43), (69.4, 48.3), (67, 56), (64.3, 64.7)
    slope([n0, r0, r1, w], 14.8, 21.7, 270)                       # west wing
    slope([n1, k, r1, r0], 15.7, 21.7, 90)
    slope([n0, n1, r0], 14.8, 21.7, 355.9)
    slope([r1, k, e0, e1], 15.4, 21.7, 15)                        # south wing
    slope([r1, e1, e2, w], 14.8, 21.7, 196)
    slope([(8.3, -13.6), (26.5, -13.6), (21.6, -8.7), (5.1, -8.7)], 15.7, 18, 0)      # Kommandantenbau
    slope([(8.3, -3.7), (26.5, -3.8), (21.6, -8.7), (5.1, -8.7)], 15.7, 18, 180)
    slope([(26.5, -13.6), (26.5, -3.8), (21.6, -8.7)], 15.7, 18, 90)
    P.append(h.part(s.ring([(69.8, 48.7), (63, 69.2), (84.8, 68.7), (85.6, 54.5)]), 0, 25.3, 8.3, 'pyramidal'))    # Echterbastei
    return {'o': [s.ring([n0, n1, (8.3, -13.6), (26.5, -13.6), (26.5, -3.8), (8.3, -3.7), k, (69.8, 48.7), (85.6, 54.5), (84.8, 68.7),
                          (63, 69.2), e2, w])],
            'p': P, 'v': 235,
            'g': ['.......###.',
                  '.......###.',
                  '#######.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '.#.#.##.#.#',
                  '.#.#.######',
                  '.#.#.##.#.#',
                  '###########']}
