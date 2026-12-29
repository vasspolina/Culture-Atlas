"""Ishikawa Nanao Art Museum (completed 1994, opened 1995): a long hillside building under a row of shallow vaults.

By Shozo Uchii's office; the museum's page on itself gives the architect and dates, and a second store and a backstage wing added
in 2011. The vaults stand for the seven ridges of the castle hill (museum.or.jp). Vaults, terraces, drum and
added blocks are placed by the aerial picture of Japan's mapping agency, within a metre or two of OpenStreetMap's outline. The
museum's photograph shows the garden side only; the street side and the drum at the south-west end are known from above alone.
No height is published. Estimated from that photograph: garden rooms 5.5 m, main roof 9 m, tops of the vaults 11.6 m, drum 8.4 m.
The ground is drawn flat at the level of the garden, though the street behind lies higher.
`along` runs south-east (133.8 degrees), towards the garden; `out` runs south-west along the row of vaults.
"""

def draw(h):
    s = h.site(133.8, 37.044888, 136.953759)
    ALONG, OUT = 133.8, 223.8

    def vault(ring, base, top, across):            # `across`: the bearing the arch spans
        q = h.part(ring, base, top, round(top - base - 0.4, 2), 'round')
        q[5] = across
        return q

    p = []
    # The main floors, stepping in and out under the vaults.
    p += [
        h.part(s.box(-11.5, 3.6, -37, 6), 0, 9),
        h.part(s.box(-7.7, 7.2, 6, 31), 0, 9),
        h.part(s.ring([(-7.3, -49.3), (18.4, -51.4), (19, -39), (-6.6, -36.6)]), 0, 9),
    ]
    # Three vaults over the galleries, two over the entrance hall, two more turned the other way at the north-east end.
    for o0, o1 in ((-30.5, -18.6), (-18.6, -6.4), (-6.4, 6)):
        p.append(vault(s.box(-10.7, 1.2, o0, o1), 9, 11.6, OUT))
    for o0, o1 in ((6, 18.3), (18.3, 30.8)):
        p.append(vault(s.box(-6.8, 6.3, o0, o1), 9, 11.6, OUT))
    p += [
        vault(s.ring([(-6.7, -49), (5.9, -50), (6.4, -38.3), (-6, -37.1)]), 9, 11.4, ALONG),
        vault(s.ring([(5.9, -50), (18, -51), (18.6, -39.5), (6.4, -38.3)]), 9, 11.4, ALONG),
    ]
    # The garden rooms below, in three steps, with terraces on them.
    p += [
        h.part(s.box(3.6, 7, -26, -5.6), 0, 5.5),
        h.part(s.box(3.6, 12.2, -5.6, 7.5), 0, 5.5),
        h.part(s.box(7.2, 17.8, 7.5, 21), 0, 5.5),
        h.part(s.box(7.2, 14.8, 21, 25.5), 0, 5.5),
    ]
    # The fan-shaped room at the north-east end: its wall stands out over a glazed foot.
    p += [
        h.part(s.ring([(9, -38), (18.9, -39), (18.7, -35.6), (17.2, -31.6), (14.8, -28.4), (12.6, -27.2)]), 2.8, 5.8),
        h.part(s.ring([(9, -38), (17.6, -39), (17.4, -35.8), (16, -32), (14, -29.4), (12.4, -28.6)]), 0, 2.8),
    ]
    # The drum of the hall at the south-west end, with its own vault, and the piece that joins it on.
    p += [
        h.part(s.box(-4.5, 4.8, 31, 36.5), 0, 8),
        h.part(s.circle(-1.5, 44.1, 11.4, 40), 0, 7.4),
        h.part(s.circle(-1.5, 44.1, 9.7, 40), 7.4, 8.4),
        vault(s.box(-7.7, 4.6, 36.5, 49), 8.4, 11, OUT),
    ]
    # The lower blocks on the street side: the later store and backstage wing, and the flat roof by the drum.
    p += [
        h.part(s.box(-20, -11.5, -19.2, 5.6), 0, 6),
        h.part(s.box(-12, -4.5, 23, 35), 0, 4),
        h.part(s.ring([(-21.2, 41), (-12.5, 41), (-12.2, 48), (-6, 54.5), (-6, 61), (-18, 61), (-18, 53.5), (-21.6, 53.5)]), 0, 5),
    ]
    row = [(-7.3, -49.3), (18.4, -51.4), (18.9, -39), (18.7, -35.6), (17.2, -31.6), (14.8, -28.4), (12.6, -27.2), (9, -36.5), (3.6, -36.8), (3.6, -26), (7, -26), (7, -5.6), (12.2, -5.6),
           (12.2, 7.5), (17.8, 7.5), (17.8, 21), (14.8, 21), (14.8, 25.5), (7.2, 25.5), (7.2, 31), (4.8, 31), (4.8, 34.6), (8.5, 38.7), (9.9, 44.1), (8.5, 49.5), (4.2, 54), (-1.5, 55.5),
           (-6, 54.6), (-6, 61), (-18, 61), (-18, 53.5), (-21.6, 53.5), (-21.2, 41), (-12.5, 41), (-12, 23), (-7.7, 23), (-7.7, 6), (-20, 5.6), (-20, -19.2), (-11.5, -19.2), (-11.5, -37), (-6.6, -37)]
    mark = ['.##..##..##',
            '####.######',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..##..##..',
            '#..##..##..']
    return {'o': [s.ring(row)], 'p': p, 'v': 300, 'g': mark}
