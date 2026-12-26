"""Galleria d'Arte Moderna, Milan, in the Villa Reale (Villa Belgiojoso Bonaparte), Via Palestro 16 (Leopoldo Pollack,
1790 to 1796).

Plan: OpenStreetMap's outline, a U open to the street: the main block of three floors on the garden, with a pavilion
standing forward at each end, and two wings of two floors either side of a court of honour, which a wall with a gate of
three arches closes on Via Palestro. The floors and the hipped tiled roof with its belvedere are in the Lombardy
heritage record (LMD80-00546); the roofs are also from the straight-down aerial (Esri World Imagery).

No published height was found. The heights are estimated from two level photographs on Wikimedia Commons, scaled by the
mapped widths: the garden front in "Milano - Villa Reale - facciata sud - 01.jpg" (cornice about 16.3 m, balustrade
17.5 m, pediments 20 m, statues above) and the street in "La Villa Reale di Milano, vista generale.jpg" (the wings'
eaves about 12.8 m, gables 16 m, the gate 6.6 m). The PAC pavilion next door is left out.

`along` runs with the garden front, bearing 115 (east-south-east); `out` runs away from the street, to the garden.
"""


def draw(h):
    s = h.site(115, 45.4725, 9.1997)
    part = h.part
    ends = ((-23.8, -13.5), (23.4, 33.7))
    p = [part(s.box(-23.0, 31.2, -6.6, 8.7), 0, 16.3),           # the main block
         part(s.box(-23.0, 31.2, -7.1, 9.2), 16.3, 16.9),
         part(s.box(-3.3, 13.0, 8.7, 10.0), 0, 16.9),            # its middle on the garden
         part(s.box(-1.9, 10.9, -7.4, -6.6), 0, 16.9),           # and on the court
         part(s.box(-13.5, 23.4, 8.5, 9.0), 16.9, 17.8),         # the balustrades
         part(s.box(-3.3, 13.0, 9.6, 10.1), 16.9, 18.0),
         part(s.box(-1.9, 10.9, -7.5, -7.0), 16.9, 18.0),
         part(s.box(-14.0, 24.0, -6.2, 7.6), 16.9, 21.2, 4.3, 'hipped'),
         part(s.circle(4.5, 0.6, 1.7, 16), 19.5, 22.2),          # the belvedere
         part(s.circle(4.5, 0.6, 2.1, 16), 22.2, 22.6)]
    # The two pavilions, their pediments to the garden.
    for (a0, a1), front in zip(ends, (14.0, 12.8)):
        p += [part(s.box(a0, a1, -0.5, front - 0.5), 0, 16.3),
              part(s.box(a0, a1, front - 0.5, front), 0, 5.0),
              part(s.box(a0 - 0.5, a1 + 0.5, -0.8, front + 0.5), 16.3, 17.0),
              part(s.box(a0 - 0.5, a1 + 0.5, -0.8, front + 0.5), 17.0, 20.0, 3.0, 'gabled')]
        n = 4   # the columns of the upper floors
        for i in range(n):
            a = a0 + 0.6 + i * (a1 - a0 - 1.2) / (n - 1)
            p.append(part(s.box(a - 0.45, a + 0.45, front - 0.5, front + 0.1), 5.0, 16.3))
        # The statues at the pediment's peak and corners.
        for a, z in ((a0 + 0.2, 17.2), ((a0 + a1) / 2, 19.7), (a1 - 0.2, 17.2)):
            p.append(part(s.box(a - 0.35, a + 0.35, front - 0.3, front + 0.4), z, z + 2.4))
    # Statues along the garden balustrade.
    for a in (-10.4, -7.0, -2.9, 1.0, 4.9, 8.8, 12.6, 16.8, 20.2):
        q = 9.85 if -3.3 < a < 13.0 else 8.75
        p.append(part(s.box(a - 0.3, a + 0.3, q - 0.3, q + 0.3), 17.8, 19.9))
    # The two wings on the court, gable ends to the street.
    for a0, a1, end in ((-23.4, -10.8, -36.6), (18.8, 31.0, -37.7)):
        p += [part(s.box(a0, a1, end, -6.6), 0, 12.8),
              part(s.box(a0 - 0.5, a1 + 0.5, end - 0.5, -6.6), 12.8, 13.4),
              part(s.box(a0 - 0.5, a1 + 0.5, end - 0.5, -6.6), 13.4, 16.2, 2.8, 'gabled')]
    # The street wall and the gate of three arches in it.
    p += [part(s.box(-10.8, -2.4, -37.0, -36.0), 0, 6.0),
          part(s.box(10.2, 18.8, -37.4, -36.4), 0, 6.0),
          part(s.box(-2.4, 10.2, -38.0, -35.4), 5.0, 6.8)]
    for a0, a1 in ((-2.4, -1.5), (1.7, 2.6), (5.2, 6.1), (9.3, 10.2)):
        p.append(part(s.box(a0, a1, -38.0, -35.4), 0, 5.0))
    o = [s.ring([(-23.8, 14.0), (-13.5, 14.0), (-13.5, 8.7), (-3.3, 8.7), (-3.3, 10.0), (13.0, 10.0), (13.0, 8.7), (23.4, 8.7), (23.4, 12.8),
                 (33.7, 12.8), (33.7, -0.6), (31.2, -0.6), (31.0, -37.7), (18.8, -37.7), (18.8, -6.6), (-10.8, -6.6), (-10.8, -36.6),
                 (-23.4, -36.6), (-23.4, -0.5), (-23.8, -0.5)])]
    # Its mark: the garden front, a pediment at each end, statues between, columns over arches.
    mark = ['.#..#.#..#.',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the lawn of the garden, a little from the west.
    return {'o': o, 'p': p, 'v': 35, 'g': mark}
