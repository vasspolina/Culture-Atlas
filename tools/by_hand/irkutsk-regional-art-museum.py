"""Irkutsk Regional Art Museum (V. P. Sukachev), ul. Lenina 5: the main building, once the men's classical gymnasium.

A two-storey brick block looks west to ul. Lenina over a front garden: five tall arched windows between two pedimented
end bays, a name panel standing over the cornice, and an arched portal. A lower wing stands back at each side, and
behind are ranges with red hipped roofs around a court.

The outline and the court are OpenStreetMap's; the roofs are read from an Esri satellite picture, in which the front
wall can be seen leaning out of the roof. Photographs seen: the front, 1979 to 1989 (four on pastvu.com). No height is
published: the cornice (13 m) and the name panel (14.8 m) are scaled from those photographs against the mapped width of
the front (32.4 m). The heights of the side wings and of the court ranges are estimates from the satellite picture.
`along` runs south with the front (176 degrees), `out` west, towards ul. Lenina.
"""


def draw(h):
    s = h.site(176, 52.283889, 104.281667)
    part, box = h.part, s.box
    p = [part(box(-26.5, 5.9, 9.5, 23.0), 0, 6.0),
         part(box(-26.3, 5.7, 9.5, 22.7), 6.0, 12.3),
         part(box(-26.9, 6.3, 9.3, 23.4), 12.3, 13.0),              # the cornice
         part(box(-26.3, 5.7, 10.0, 21.8), 13.0, 15.2, 2.2, 'hipped'),
         part(box(-16.4, -4.2, 22.0, 22.9), 13.0, 14.8),            # the name panel
         part(box(-16.9, -15.7, 21.8, 23.1), 13.0, 15.2),
         part(box(-4.9, -3.7, 21.8, 23.1), 13.0, 15.2)]
    for a in (-26.9, 0.8):                                          # the end bays
        p += [part(box(a + 0.3, a + 5.2, 19.8, 23.3), 0, 12.3),
              part(box(a, a + 5.5, 16.8, 23.5), 13.0, 14.5, 1.5, 'gabled'),
              part(box(a + 0.4, a + 5.1, 18.6, 21.0), 13.0, 14.6)]
    p += [part(box(-12.6, -8.0, 23.0, 24.2), 0, 4.6),               # the portal
          part(box(-12.9, -7.7, 22.9, 24.3), 4.6, 5.8, 1.2, 'round'),
          part(box(-36.7, -26.5, 4.0, 18.2), 0, 9.2),               # the side wings
          part(box(-36.9, -26.5, 3.8, 18.4), 9.2, 9.7),
          part(box(-36.0, -26.9, 4.6, 17.0), 9.7, 10.8, 1.1, 'hipped'),
          part(box(5.9, 19.4, 4.8, 18.4), 0, 9.2),
          part(box(5.9, 19.6, 4.6, 18.6), 9.2, 9.7),
          part(box(6.3, 18.8, 5.4, 17.4), 9.7, 10.8, 1.1, 'hipped')]
    # The ranges round the court.
    p += [part(box(-29.1, -14.7, -25.0, 9.5), 0, 9.0),
          part(box(-14.7, 7.3, -25.0, -16.6), 0, 9.0),
          part(box(-4.0, 7.3, -16.6, 9.5), 0, 9.0),
          part(box(-14.7, -4.0, 1.9, 9.5), 0, 9.6),
          part(box(-8.8, -4.0, -4.6, 1.9), 0, 9.0),
          part(box(-29.5, -17.0, -25.4, 12.0), 9.0, 12.2, 3.2, 'hipped'),
          part(box(-29.5, 7.7, -25.4, -16.2), 9.0, 11.8, 2.8, 'hipped'),
          part(box(-4.2, 7.7, -25.4, 12.0), 9.0, 12.2, 3.2, 'hipped'),
          part(box(7.3, 13.7, -24.8, -12.6), 0, 5.0)]
    mark = ['...#####...',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '#.##.#.##.#',
            '####.#.####']
    outline = [s.ring([(-26.5, 23.0), (5.9, 23.4), (5.9, 18.4), (19.4, 18.4), (19.4, 4.8), (7.3, 4.8), (7.3, -12.6),
                       (13.7, -12.6), (13.7, -24.8), (-29.1, -25.0), (-29.1, 4.0), (-36.7, 4.0), (-36.7, 18.2), (-26.5, 18.2)]),
               ]
    return {'o': outline, 'p': p, 'v': 86, 'g': mark}
