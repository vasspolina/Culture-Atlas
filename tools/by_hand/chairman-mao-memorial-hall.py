"""Chairman Mao Memorial Hall, Beijing (the Mausoleum of Mao Zedong, south of the Monument to the People's Heroes on
Tiananmen Square; designed by a state group including Zhao Pengfei, Yuan Jingshi and Shen Bo, built November 1976
to May 1977).

OpenStreetMap maps the hall in good detail (assets/buildings/chairman-mao-memorial-hall.json as it stood before this
file): the two-level platform with its stairs, the 44 pillars of the colonnade, the core, and the two eaves, all at
the right size and place (the pin stands in the middle of it). Its heights are off: the pillars at 24 m from the
ground, a pyramid roof rising to 37 m. Photographs (Wikimedia Commons: a straight night view of the north front,
"Peking Mausoleum Mao Zedong-20110102-RM-210354", and a view from the north-west, "Mausoleum of Mao Zedong
20160826") show flat roofs: a cube with a square colonnade under a wide tiled eave, a set-back attic storey, and a
second, narrower tiled eave on top.

Published (Chinese Wikipedia): the hall 105.5 m square and 33.6 m high, on a platform of two levels 4 m high, its
colonnade of 44 square granite pillars, each 17.5 m tall (so here from 4 m to 21.5 m), and two tiers of glazed
eaves; 12 pillars a side can be counted in the north view. Estimated from the straight view, scaled by the 17.5 m
pillars: the entablature 21.5 to 22.8 m, the lower eave to 24.5 m, the attic to 30.6 m and the upper eave from there
to the top at 33.6 m; the lower platform level 1.5 m. The plan sizes are the mapped ones: platform 105.7 by 105.2 m,
upper platform 89 by 98 m, pillars 2.1 m square on a 78 m square, lower eave 82 m, core and attic 59 m, upper eave
67 m (the straight view gives 66 m). The mapped side stairs are left out; the main north and south flights are kept.

`along` runs north (bearing 358.1, the old city's axis, taken from the mapped core); `out` runs east. The north
front, with the hall's name over the entrance, faces the square and the Gate of Heavenly Peace: the camera looks
south (v = 180).
"""


def draw(h):
    s = h.site(358.1)
    part = h.part
    box = s.box
    p = []
    # The platform: the lower level (105.5 m square) and the upper one, to 4 m.
    p.append(part(box(-53.5, 52.2, -52.5, 52.7), 0, 1.5))
    p.append(part(box(-46.0, 43.2, -48.9, 48.8), 0, 4.0))
    # The main flights north and south: up to the lower level, then the upper.
    p.append(part(box(52.0, 61.0, -15.5, 14.5), 0, 0.8))
    p.append(part(box(-60.2, -53.4, -15.6, 14.4), 0, 0.8))
    p.append(part(box(43.1, 48.7, -9.6, 11.1), 0, 2.7))
    p.append(part(box(-50.9, -45.9, -10.2, 10.5), 0, 2.7))
    # The colonnade: 12 pillars a side, 44 in all, the middle bay wider.
    al = [-39.2, -32.1, -26.0, -19.1, -12.3, -5.3, 3.4, 10.4, 16.9, 23.5, 29.8, 36.4]
    ot = [-36.8, -29.9, -23.9, -16.8, -10.1, -3.5, 5.3, 12.9, 19.3, 25.7, 32.0, 38.5]
    seen = set()
    for a in al:
        for o in ot:
            if a in (al[0], al[-1]) or o in (ot[0], ot[-1]):
                if (a, o) not in seen:
                    seen.add((a, o))
                    p.append(part(box(a - 1.05, a + 1.05, o - 1.0, o + 1.0), 4.0, 21.5))
    # The core behind the colonnade, rising on as the attic storey.
    p.append(part(box(-30.4, 28.6, -30.0, 29.1), 4.0, 30.6))
    # The entablature over the pillars and the wide lower eave.
    p.append(part(box(-40.2, 37.5, -37.8, 39.5), 21.5, 22.8))
    p.append(part(box(-42.2, 39.4, -39.9, 41.6), 22.8, 24.5))
    # The upper eave and the flat roof.
    p.append(part(box(-34.9, 31.9, -32.4, 33.9), 30.6, 33.6))

    o = [s.ring([(10.9, -48.8), (-11.4, -48.9), (-11.4, -52.5), (-53.3, -52.5), (-53.4, -15.6), (-60.1, -15.6),
                 (-60.2, 14.3), (-53.4, 14.4), (-53.5, 52.6), (-10.9, 52.7), (-11.0, 48.8), (11.6, 48.8),
                 (11.6, 52.4), (51.9, 52.6), (52.0, 14.5), (60.9, 14.5), (61.0, -15.5), (52.1, -15.4),
                 (52.2, -52.1), (10.9, -52.3)])]
    g = [
        '..#######..',
        '...#####...',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': o, 'p': p, 'v': 180, 'g': g}
