"""National Car Museum of Iran (Iran Historical Car Museum), Tehran, km 11 of the Karaj special road: a row of ten old
warehouses of 30 by 30 m that RMJM made into a museum (divisare.com, e-architect.com), reopened in October 2021. A tall
pale entrance block with leaning walls stands at the south end; the long pink-roofed halls run north behind it; a
stone-clad gatehouse with a slanting tip lies on the street in front.

Sources: a photograph from the street at the south-east (kojaro.com), Esri World Imagery for the whole plan, OpenStreetMap
ways 555380113 (the site) and 712012245 (the warehouses, 300 by 31.8 m), RMJM's description. RMJM's published pictures are
renderings of an earlier design and were not followed.

Measured, on the satellite view, which agrees with the mapped site walls: every outline, the roof plant and the five
machine stands on the halls. Estimated: every height. The block's 11 m is scaled from a man near it in the photograph;
the halls, the low link behind the block and the gatehouse follow from it. The west and north sides are seen only from
above.

`along` runs north with the halls (bearing 13.1), `out` runs east to the side street, both from the record's first pin.
"""


def draw(h):
    s = h.site(13.1, 35.714611111, 51.222027777)
    part = h.part
    block = s.ring([(18.8, -20.6), (20.6, 11.6), (17.0, 15.6), (-18.6, 15.4), (-18.4, -21.2)])
    halls = s.ring([(31.6, -16.4), (31.2, 6.0), (47.5, 13.4), (290.4, 13.4), (289.5, -17.0)])
    link = s.box(19.0, 32.0, -17.0, 12.0)
    side = s.ring([(20.0, 13.4), (290.4, 13.4), (290.4, 15.4), (20.0, 15.4)])
    gate = s.ring([(-78.0, 13.0), (-77.2, 19.0), (-37.0, 18.4), (-37.0, 9.8), (-55.5, 13.0)])
    p = []
    # the block: the east wall leans in as it rises
    for i in range(5):
        x = 4.0 * i / 4
        p.append(part(s.ring([(18.8, -20.6), (20.0, 11.6), (17.0 + 0.6 * i, 15.6 - x), (-18.5, 15.4 - x), (-18.4, -21.2)]),
                      i * 2.2, (i + 1) * 2.2))
    p += [
        part(s.box(-12.5, 14.5, -14.0, 4.5), 11.0, 11.9),                                # roof plant
        part(s.ring([(-18.4, -21.2), (-18.5, 12.6), (-21.0, 13.2), (-20.6, -21.2)]), 6.6, 7.8),   # canopy over the entrance
        part(link, 0, 5.0),
        part(s.ring([(31.6, -16.4), (31.2, 6.0), (47.5, 13.4), (47.5, -16.4)]), 0, 9.4),          # the first hall's cut corner
        part(s.ring([(47.5, -16.4), (47.5, 13.4), (290.4, 13.4), (289.5, -17.0)]), 0, 10.0, 1.4, 'gabled'),
        part(side, 0, 5.0),
        # the gatehouse, its north end hanging out over the forecourt
        part(s.ring([(-78.0, 13.0), (-77.2, 19.0), (-60.0, 19.2), (-60.0, 13.4)]), 0, 4.6),
        part(s.ring([(-60.0, 13.4), (-60.0, 19.2), (-46.0, 18.8), (-46.0, 11.4), (-55.5, 13.0)]), 0, 6.0),
    ]
    for i in range(4):
        p.append(part(s.ring([(-46.0, 11.4), (-46.0, 18.8), (-43.7 + 2.2 * i, 18.6), (-43.7 + 2.2 * i, 11.2 - 0.45 * i)]),
                      i * 1.5, (i + 1) * 1.5))
    # a slab that leans out to meet the canopy at the street corner
    for i in range(4):
        p.append(part(s.box(-20.4, -18.4, 1.0 + 2.6 * i, 5.0 + 2.6 * i), i * 1.65, (i + 1) * 1.65))
    for a in (46.0, 75.5, 104.8, 133.6, 164.0):
        p.append(part(s.box(a - 4.0, a + 4.0, -16.4, -12.0), 8.6, 10.8))                 # machine stands
    return {
        'o': [block, link, halls, side, gate],
        'p': p,
        'v': 330,
        'g': [
            '...........',
            '...######..',
            '...#######.',
            '##.########',
            '###########',
            '###..######',
            '##....#####',
            '#..##..####',
            '#.####..###',
            '###########',
        ],
    }
