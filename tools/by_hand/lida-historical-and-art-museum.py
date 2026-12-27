"""Lida Historical and Art Museum, vulica Pieramohi 37A, Lida: a square two-storey block, its upper floor carried out over a
colonnade on red piers, with a taller entrance bay and a barrel-vaulted glass canopy over the steps.

The outline, 36 by 33 m with a low link to the shop next door at number 37, is OpenStreetMap's and agrees with Esri's
satellite picture, which also gives the rooflights. The east front is drawn from two photographs (belarus.travel and a
visitor's on Yandex Maps); its place on the east side follows from the nine-storey flats seen to its right. The heights
are scaled from the doors: terrace 1.1 m, upper floor from 3.9 m, roof edge about 8.4 m, entrance bay 9.3 m. The other
three sides, the link's height and the rooflights' are estimated. `along` runs south-south-east with the front (164.7
degrees), `out` runs west-south-west, away from the plaza.
"""


def draw(h):
    s = h.site(164.7, 53.8916047, 25.2959127)
    part, box = h.part, s.box
    f = -3.8     # the line of the front
    p = [
        # Terrace, ground floor set back behind the piers, upper floor out to the front.
        part(box(-16.7, 15.9, f - 3.6, f + 2.8), 0, 1.1),
        part(box(-16.7, 15.9, f + 2.6, 32.7), 0, 3.9),
        part(box(-16.7, 15.9, f, 32.7), 3.9, 8.4),
        # The entrance bay, its raised middle and the wall behind the doors.
        part(box(-9, -1, f - 0.7, f + 2.6), 3.9, 9.3),
        part(box(-6.7, -3.3, f - 0.7, f + 1.5), 9.3, 9.7),
        # The canopy on the steps.
        part(box(-7.5, -2.5, f - 4.8, f - 0.7), 4.3, 5.9, 1.6, 'round'),
        part(box(-7.4, -7.2, f - 4.7, f - 4.5), 0.3, 4.3),
        part(box(-2.8, -2.6, f - 4.7, f - 4.5), 0.3, 4.3),
        part(box(-7.3, -2.7, f - 4.4, f - 3.6), 0, 0.75),
        part(box(-7.3, -2.7, f - 5.2, f - 4.4), 0, 0.4),
        # The rooflights in the middle of the roof.
        part(box(-9.5, 3.5, 10, 23), 8.4, 8.8),
        part(box(-7.5, -2.8, 11, 20), 8.8, 9.6),
        part(box(-1.2, 2.2, 11, 17), 8.8, 9.6),
        # The low link to the building next door.
        part(box(15.9, 31.6, -0.2, 17), 0, 4.2),
    ]
    p[5][5] = 254.7   # the vault runs out over the steps
    # The piers: red below, white to above the roof edge.
    for a0, a1 in ((14.9, 15.9), (10.2, 11.6), (4.3, 5.7), (-1.6, -0.6), (-9.4, -8.4), (-16.7, -14.8)):
        p.append(part(box(a0, a1, f - 0.2, f + 0.8), 1.1, 3.9))
        if not -10 < a0 < 0:
            p.append(part(box(a0, a1, f - 0.2, f + 0.8), 3.9, 8.75))
    # The taller entrance bay with its arch, the solid upper floor, the piers.
    mark = ['......###..',
            '##########.',
            '###########',
            '#.#.#.#.#.#',
            '######...##',
            '#####.###.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    ring = s.ring([(-16.7, f), (15.9, f), (15.9, -0.2), (31.9, -0.2), (31.9, 17), (14.8, 17), (14.8, 32.7), (-16.7, 32.7)])
    return {'o': [ring], 'p': p, 'v': 270, 'g': mark}
