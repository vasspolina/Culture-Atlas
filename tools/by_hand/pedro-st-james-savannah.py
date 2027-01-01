"""Pedro St. James, Savannah, Grand Cayman: the Great House of Pedro St. James Castle, built of stone for William
Eden about 1780, the oldest building standing in the Cayman Islands; rebuilt to its state of the 1820s by the
government in the 1990s and kept as a national historic site.

Three storeys: a stone ground floor, and round it a two-tier timber verandah on white pillars, painted green with
red rails, under a skirt roof; the house rises through it to a steep shingled roof with gable ends. Sources:
OpenStreetMap way 460897195 (tourism=museum, Wikipedia tag Pedro St. James; 13.9 m by 13.2 m, verandahs included,
used as the outline), Esri aerial imagery (coarse here) and photographs of the house from the lawn, the flag side
and the stair side captioned Great House, Pedro St. James (dreamstime.com, encirclephotos.com, alamy.com,
welcometocayman.com, eriktravels.com).

Published: three storeys, about 1780. From the mapped outline: the plan. Read from the photographs against the
mapped width and the doors: the verandah floors at about 2.6 m and 5.4 m, its eaves 7.9 m, the house's own eaves
8.6 m and the ridge about 11.5 m; the verandah about 2.4 m deep. The ridge is taken to run with the south front,
which faces the lawn; the aerial picture cannot show it. The white outside stair at the south-west corner and the
timber stair on the gable side are left out.

`along` runs east and `out` south from the record's pin, which is about 13 m east of the mapped house; the house
stands at 19.26706, -81.29192.
"""


def draw(h):
    s = h.site(90)
    ring = [(-18.4, -3.1), (-4.7, -0.7), (-7.1, 12.3), (-20.6, 9.9)]
    p = [h.part(s.ring(ring), 0, 7.9),
         h.part(s.ring(s.inset(ring, 2.4)), 0, 11.5, 2.9, 'gabled')]
    g = [
        '...........',
        '...#####...',
        '..#######..',
        '..#######..',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.###',
        '#.#.#.#.###',
    ]
    return {'o': [s.ring(ring)], 'p': p, 'v': 10, 'g': g}
