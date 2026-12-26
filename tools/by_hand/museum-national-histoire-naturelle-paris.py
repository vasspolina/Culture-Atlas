"""Muséum national d'histoire naturelle, Paris: the galleries round the Jardin des Plantes.

The record is the whole museum, so its five public buildings in the garden are drawn: the Grande Galerie de l'Évolution
(Louis-Jules André, 1889) with the central library beside it, the great glasshouses (Rohault de Fleury's pair of 1836 and
the tropical house of 1937), the Galerie de Minéralogie (Rohault de Fleury, 1837), the Galerie de Botanique (1935) and
the Galerie de Paléontologie (Ferdinand Dutert, 1898). Its offices, laboratories and the menagerie are left out.

Measured: positions from OpenStreetMap's outlines and the IGN aerial photograph; every height from IGN's open lidar surface
model (LiDAR HD, height above ground, half-metre cells). Seen in photographs (Wikimedia Commons): the Grande Galerie from
the garden, the palaeontology gallery's entrance front, the mineralogy gallery's portico, the glasshouses from the
esplanade, the botany gallery at an angle. Estimated: the slopes, drawn as steps between measured heights.

The garden runs west-south-west to east-north-east; `along` runs down it to the east-north-east, `out` to the
south-south-east. Each building has its own frame because they stand a degree out of line with one another.
"""


def draw(h):
    part = h.part
    p = []

    def steep(s, a0, a1, o0, o1, base, eave, knee, top, inset):
        """Walls, a steep lower roof in three steps, and a shallow hipped cap."""
        p.append(part(s.box(a0, a1, o0, o1), base, eave))
        for i in range(3):
            d = inset * (i + 0.5) / 3
            p.append(part(s.box(a0 + d, a1 - d, o0 + d, o1 - d), eave + (knee - eave) * i / 3, eave + (knee - eave) * (i + 1) / 3))
        p.append(part(s.box(a0 + inset, a1 - inset, o0 + inset, o1 - inset), knee, top, top - knee, 'hipped'))

    # Grande Galerie: the wide block, the glass-roofed nave standing out of it, the garden wing between two domes.
    g = h.site(69.5, 48.842122, 2.356246)
    gge = g.ring([(-31, -49), (31, -49), (31, -39.5), (34.5, -39.5), (34.5, -29.5), (33, -29.5), (33, 25), (34.5, 25),
                  (34.5, 34.8), (32.5, 34.8), (32.5, 44), (-31, 44), (-31, 46), (-42, 45)])
    p.append(part(gge, 0, 20.4))
    p.append(part(g.box(-21, 21, -40, 38), 20.4, 21.8))
    p.append(part(g.box(-15, 15, -31, 28), 21.8, 29.8, 6.0, 'gabled'))
    p.append(part(g.box(-15, 15, 28, 37), 21.8, 23.7))
    p.append(part(g.box(22, 33, -29.5, 25), 20.4, 22.8))
    p.append(part(g.box(22.8, 32, -29.5, 25), 22.8, 25.4))
    p.append(part(g.box(23.8, 31, -29.5, 25), 25.4, 27.2))
    for o in (-34.5, 29.9):
        p.append(part(g.box(24.5, 34.5, o - 5, o + 5), 20.4, 24.6))
        p.append(part(g.circle(29.5, o, 4.7, 20), 24.6, 30.4, 5.2, 'dome'))
    lib = g.ring([(-22, -74), (12, -74), (12, -49), (-24, -49)])
    p.append(part(lib, 0, 13.6))
    # The glasshouses: the low gallery, the pair with their hipped roofs and lanterns, the tropical house.
    low = g.box(9, 57.5, -84, -74)
    p.append(part(low, 0, 3.8, 1.2, 'gabled'))
    p.append(part(g.box(57.5, 62, -84, -74), 0, 7.5))
    for a0, a1, r0, r1, back in ((62, 82, 66, 79, 7.6), (97, 117, 101, 121, 8.0)):
        p.append(part(g.box(r0, r1, -89, -83), 0, back))
        p.append(part(g.box(a0, a1, -83, -70), 0, 13.0, 4.6, 'hipped'))
        p.append(part(g.box(a0 + 5, a1 - 5, -77.7, -74.3), 11.6, 14.5))
    p.append(part(g.box(121, 176, -89.3, -69.8), 0, 17.9, 8.2, 'hipped'))
    p.append(part(g.box(121, 176, -69.8, -65), 0, 3.9))
    p.append(part(g.box(176, 181, -86, -73), 0, 12.3))
    serres = [low, g.ring([(57.5, -84), (66, -84), (66, -89), (79, -89), (79, -83), (82, -83), (82, -70), (57.5, -70)]),
              g.ring([(97, -83), (101, -83), (101, -89.3), (176, -89.3), (176, -86), (181, -86), (181, -73), (176, -73),
                      (176, -65), (121, -65), (121, -70), (97, -70)])]
    # Mineralogy: one long roof crossed by two pedimented porticoes.
    m = h.site(68.67, 48.841791, 2.357676)
    p.append(part(m.box(-83, 95.5, -7.8, 8.2), 0, 15.5, 3.1, 'gabled'))
    for a, top in ((-49, 15.6), (61.5, 16.3)):
        for half, o0, o1 in ((5.7, -11, 0.4), (9, 0.4, 12.6)):
            q = part(m.box(a - half, a + half, o0, o1), 0, top, 3.0, 'gabled')
            q[5] = 68.7    # the roof falls to the two sides, so the pediments face the garden and the street
            p.append(q)
    mine = m.box(-83, 95.5, -7.8, 8.2)
    # Botany: a long range between two broader pavilions, all under tall slate roofs.
    b = h.site(68.68, 48.842441, 2.360156)
    bot = b.ring([(-58, -11.2), (-37, -11.2), (-37, -6.8), (37, -6.8), (37, -11.3), (58.3, -11.3), (58.3, 10.6), (37, 10.6),
                  (37, 6.4), (-37, 6.4), (-37, 10.3), (-58, 10.3)])
    steep(b, -42, 42, -6.8, 6.4, 0, 21, 27.6, 29.2, 2.8)
    steep(b, -58, -37, -11.2, 10.3, 0, 20.5, 26, 28.6, 3)
    steep(b, 37, 58.3, -11.3, 10.6, 0, 20.5, 26, 28.6, 3)
    # Palaeontology: the long nave with its ridge, a cross wing at each end, the bulbous slate dome over the entrance.
    q = h.site(68.65, 48.843140, 2.362878)
    pal = q.ring([(-52.8, -12.2), (-39.5, -12.2), (-39.5, -8.6), (-6, -8.6), (-6, -13.6), (0.3, -13.6), (0.3, -8.6), (38, -8.6),
                  (38, -14.3), (52, -14.3), (52, -6.3), (53.6, -5), (53.6, 5), (52, 6.2), (52, 13.7), (38, 13.7), (38, 8),
                  (-39.5, 8), (-39.5, 12.3), (-52.8, 12.3)])
    p.append(part(q.box(-39.5, 38, -8.6, 8), 0, 25.0, 4.8, 'gabled'))
    p.append(part(q.box(-52.8, -39.5, -12.2, 12.3), 0, 22.2, 3.2, 'hipped'))
    p.append(part(q.box(-6, 0.3, -13.6, -8), 0, 22))
    p.append(part(q.box(-6, 0.3, 8, 13.6), 0, 10))
    p.append(part(q.box(38, 52, -14.3, 13.7), 0, 20.1))
    p.append(part(q.box(39, 53.6, -6.3, 6.2), 0, 22.6))
    p.append(part(q.box(39.6, 53, -5.9, 5.8), 22.6, 32.7, 10.1, 'dome'))

    # Its mark: the Grande Galerie from the garden, the long roof between its two domes.
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Up the garden from the Seine end, to the front of the Grande Galerie.
    return {'o': [gge, lib] + serres + [mine, bot, pal], 'p': p, 'v': 250, 'g': mark}
