"""Turkmenistan Museum of Fine Arts, Ashgabat (opened 2005): a white dome with a spire over a colonnaded front.

The outline and the dome's place are OpenStreetMap's; the three steps of the roof, the set-back front and the skylights
are from Esri's aerial picture and two photographs of the north-east front (Flickr "Ashgabat - Museum of Fine Arts";
eurasia.travel). No height is published where I looked. The front block, about 19.5 m, is scaled in the photograph from
the mapped width; the two lower blocks behind, 15 and 11.5 m, from how far each roof leans in the aerial picture against
that one; the dome's crown, about 35.5 m, and the spire, about 47 m, from the photograph, allowing for their distance.
The back was seen only from above. `along` runs north-east toward the front (bearing 61), `out` runs south-east.
"""


def draw(h):
    s = h.site(61, 37.9352, 58.3746)
    part = h.part
    m = 3.3                                   # the middle line, through the dome
    p = []
    # The three blocks, each lower than the one before it.
    p.append(part(s.box(-47.5, -29.2, -22.2, 27.7), 0, 11.5))
    p.append(part(s.box(-29.4, -8, -27.2, 33.0), 0, 15.0))
    p.append(part(s.box(-10.9, -5.5, -33.2, 39.3), 0, 19.0))
    # The front block: its base, the hall set back behind the columns, and the roof that reaches over them.
    p.append(part(s.ring([(-5.8, -39.1), (37.2, -39.1), (37.2, -32.9), (45.5, -32.9), (45.5, 39.7), (36.9, 39.7), (36.9, 45.5), (-5.8, 45.5)]), 0, 2.4))
    p.append(part(s.ring([(-5.8, -37.5), (35.5, -37.5), (35.5, -31.5), (40.5, -31.5), (40.5, m - 14.5), (33, m - 14.5), (33, m + 14.5), (40.5, m + 14.5),
                          (40.5, 38), (35.5, 38), (35.5, 44), (-5.8, 44)]), 2.4, 17.2))
    p.append(part(s.ring([(-5.8, -40), (38, -40), (38, -34), (46.8, -34), (46.8, 40.8), (38, 40.8), (38, 46.4), (-5.8, 46.4)]), 17.2, 19.5))
    # The curved glass over the entrance, in the wide middle bay: the doors stand back under it.
    for r, a, b in ((9.5, 2.4, 6.6), (13.5, 6.6, 17.2)):
        p.append(part(s.arc(31.5, m, 0.5, r * 0.8, -90, 90, 16), a, b))
    for d in (14.5, 22, 29.5, 35.4):
        for o in (m - d, m + d):
            p.append(part(s.box(43.4, 44.9, o - 0.8, o + 0.8), 2.4, 17.2))
    for i in range(3):                        # the stairs
        p.append(part(s.box(45.5 + 2 * i, 47.5 + 2 * i, m - 15, m + 15), 0, 1.8 - 0.6 * i))
    # The four pyramid skylights.
    for a in (-1.5, 32.5):
        for o in (m - 27, m + 27):
            p.append(part(s.box(a - 2.7, a + 2.7, o - 2.7, o + 2.7), 19.5, 21.8, 2.3, 'pyramidal'))
    # The dome on its low drum, and the spire.
    p.append(part(s.circle(16.2, m, 19.4), 19.5, 22.6))
    p.append(part(s.circle(16.2, m, 19.0), 22.6, 35.5, 12.9, 'dome'))
    p.append(part(s.circle(16.2, m, 1.3, 12), 35.2, 37.0))
    p.append(part(s.circle(16.2, m, 0.7, 8), 37.0, 47.0, 10.0, 'cone'))
    o = s.ring([(-47.5, -22.2), (-29.2, -22.2), (-29.2, -27.2), (-10.8, -27.2), (-10.8, -33.2), (-5.5, -33.2), (-5.5, -39.2), (37.4, -39), (37.4, -32.9),
                (45.6, -32.9), (45.6, m - 15), (51.5, m - 15), (51.5, m + 15), (45.6, m + 15), (45.4, 39.7), (36.9, 39.7), (36.9, 45.6), (-5.8, 45.4),
                (-5.8, 39.3), (-11.2, 39.3), (-11.2, 33), (-29.6, 33), (-29.6, 27.8), (-47.5, 27.7)])
    # The spire, the dome, and the flat roof on its columns with the wide bay in the middle.
    mark = ['.....#.....',
            '.....#.....',
            '...#####...',
            '..#######..',
            '..#######..',
            '###########',
            '#.#.....#.#',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########']
    return {'o': [o], 'p': p, 'v': 241, 'g': mark}
