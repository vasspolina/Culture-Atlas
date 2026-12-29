"""ArtHaus Central, Bartolome Mitre 434, Buenos Aires: the former Banco de Italia y Rio de la Plata, later Banco Supervielle.

The bank's old front was kept and the rest rebuilt behind it: a gallery of square piers at street level, a stone bay with a tall
arched window at each end, a wall of glass between them three storeys high, and a bracketed attic under the cornice.
On the roof, a terrace and glass pavilions. (History, the 2021-2023 conversion by Berdichevsky & Asociados, the seven floors,
the atrium and the seventh-floor terrace: the city's tourism page.)

Measured: the outline and the full height, 26.2 m, from OpenStreetMap (way 239759679). The volumes on the roof are placed from
Esri's aerial view, moved back for its lean.
Estimated: the levels of the front (gallery 6.5 m, glass 7.5 to 19 m, cornice 23.4 m), scaled from one photograph taken
along the street during the works of 2010. The far end bay is taken to match the near one. The heights of the
separate roof volumes, and the depth of the two wells, are guesses.
Seen: the front from the east (2010), the entrance, the terrace, the aerial view.

`along` runs east with Bartolome Mitre (bearing 85), `out` runs south from the street; the front's west corner is 0, 0.
"""


def draw(h):
    s = h.site(85, -34.6069288 + 17.0 / 111320, -58.3729099 - 23.1 / 91630)
    part, box, ring = h.part, s.box, s.ring
    W, F = 43.5, 22.0
    p = [
        # The body behind the front, round the wells.
        part(box(0, W, 4, 16), 0, F),
        part(ring([(0, 16), (20, 16), (20, 32), (-0.7, 30.6)]), 0, F),
        part(box(20, W, 16, 31), 0, F),
        part(ring([(30, 31), (W, 31), (W, 41), (30, 41)]), 0, F),
        part(ring([(17.7, 32), (20, 31), (30, 31), (30, 41), (17.7, 41)]), 0, 14),
        # The front: upper storeys over the open gallery.
        part(box(0, W, 1, 4), 6.5, F),
        part(box(0, W, 0, 1), 6.5, 7.5),
        part(box(-0.0, W, -0.5, 1), 6.3, 6.9),
        # Attic and cornice.
        part(box(0, W, 0.2, 1), 19, 22.4),
        part(box(-0.3, W + 0.3, -0.3, 1), 19, 19.6),
        part(box(-0.5, W + 0.5, -0.9, 1.4), 22.4, 23.4),
        # The wall of glass, a little forward.
        part(box(7.8, W - 7.8, 0.35, 1), 7.5, 19),
    ]
    # The end bays, each with its arched window left as a recess.
    for a0 in (0, W - 7.8):
        p += [part(box(a0, a0 + 2.8, 0, 1), 7.5, 19), part(box(a0 + 5.0, a0 + 7.8, 0, 1), 7.5, 19),
              part(box(a0 + 2.8, a0 + 5.0, 0, 1), 17.4, 19), part(box(a0 + 2.8, a0 + 3.3, 0, 1), 16.8, 17.4),
              part(box(a0 + 4.5, a0 + 5.0, 0, 1), 16.8, 17.4)]
    # The piers of the gallery, and the brackets of the attic.
    for k in range(7):
        a = 0.2 + k * (W - 1.6) / 6
        p.append(part(box(a, a + 1.2, 0.1, 1.3), 0, 6.5))
    for k in range(13):
        a = 0.9 + k * (W - 2.6) / 12
        p.append(part(box(a, a + 0.8, -0.3, 0.2), 19.6, 22.4))
    # The roof: the white block, the grey one, the terrace between them, the glass pavilion.
    p += [
        part(box(7, 19, 6, 29), F, 26.2),
        part(box(20, 30, 16.5, 29), F, 25.4),
        part(box(30.5, W - 0.5, 16, 40), F, 25.6),
        part(box(30.5, W - 0.5, 3.5, 4), 24.8, 25.2), part(box(30.5, W - 0.5, 9, 9.5), 24.8, 25.2),
    ]
    for a in (30.5, 34.6, 38.7, 42.6):
        p.append(part(box(a, a + 0.4, 3.5, 16), 24.8, 25.2))
        p.append(part(box(a, a + 0.4, 3.5, 3.9), F, 24.8))
    outline = ring([(0, 0), (W, 0), (W, 41), (17.7, 41), (17.7, 32), (-0.7, 30.6)])
    # Its mark: the arched window at each end, the glass between, the piers below.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.....#.#',
            '#.#.....#.#',
            '#.#.....#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # The front looks north; from the street's east side, as photographed.
    return {'o': [outline], 'p': p, 'v': 200, 'g': mark}
