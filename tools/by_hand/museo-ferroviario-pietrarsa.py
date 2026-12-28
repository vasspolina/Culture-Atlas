"""Museo Nazionale Ferroviario di Pietrarsa: the halls of the Bourbon locomotive works on the shore between Naples and Portici.

The plans are OpenStreetMap's (ways 173992514, 173992545, 734278662, 173992537 and 173992522), checked against the Esri
satellite picture of 26 December 2025. Drawn: the long hall by the railway with its flat-roofed block at the north-west end,
the hall with three gables by the sea, the one called the Cathedral with its two taller ends, the steam locomotive hall
with three gables to the sea, and the small gabled house between them. Seen on drone photographs from the sea (ficpi.org,
metour.it), on one across the garden towards the gables (viaggi.corriere.it) and on one of the locomotive hall
(napolike.it).
Estimated: all heights. The widths known from the plan give the scale of the photographs, and the shadow of the locomotive
hall on the satellite picture agrees: eaves 11 m and ridges 14.3 to 14.8 m on the halls with three gables; eaves 8 m, ridge
13.9 m on the long hall; its flat block 14 m; the Cathedral's ends 12.5 m and 16.4 m, its middle 9.9 m and 14.4 m.
Left out: the station beside the railway, the open canopies, the arch in the garden, the wagons and the roof lights.
`along` runs south-east down the shore, `out` towards the sea; both start at the record's pin, in the garden.
"""


def draw(h):
    s = h.site(134.5, 40.8217, 14.3205)
    p = []

    def hall(a0, a1, o0, o1, eaves, ridge, along=True):
        q = h.part(s.box(a0, a1, o0, o1), 0, ridge, ridge - eaves, 'gabled')
        # The ridge follows the long side unless `across` is set.
        q[6] = int(along != (a1 - a0 > o1 - o0))
        p.append(q)

    # The long hall by the railway and its flat block with a parapet.
    hall(-175.5, -68.1, -49.0, -22.6, 8.0, 13.9)
    block = [(-223.2, -48.3), (-175.5, -48.7), (-175.5, -22.2), (-223.0, -21.9)]
    p.append(h.part(s.ring(block), 0, 13.3))
    p.append(h.part([*s.ring(block)], 13.3, 14.0))
    p[-1][0].append(s.box(-222.6, -176.1, -47.8, -22.6))
    # The hall with three gables; the one by the sea is shorter.
    hall(-181.8, -84.6, -10.4, 4.2, 11.0, 14.3)
    hall(-181.8, -84.6, 4.2, 19.0, 11.0, 14.3)
    hall(-150.1, -84.4, 19.0, 33.8, 11.0, 14.3)
    # The Cathedral: a long middle between two taller ends.
    hall(-37.7, -19.3, -49.7, -30.3, 12.5, 16.4)
    hall(-19.3, 21.0, -49.7, -30.7, 9.9, 14.4)
    hall(21.0, 41.9, -50.0, -30.8, 12.5, 16.4)
    # The steam locomotive hall, three gables wide.
    hall(62.4, 78.6, -61.1, 49.8, 11.0, 14.8, False)
    hall(78.6, 94.8, -61.1, 49.8, 11.0, 14.8, False)
    hall(94.8, 111.0, -61.1, 49.8, 11.0, 14.8, False)
    # The small house at the end of the long hall.
    hall(-62.2, -49.5, -36.2, -23.6, 6.6, 10.0, False)
    o = [s.ring(block[:1] + [(-175.5, -49.0), (-68.1, -49.0), (-68.1, -22.6), (-175.5, -22.6)] + block[3:]),
         s.ring([(-181.8, -10.4), (-84.6, -10.4), (-84.4, 33.8), (-150.1, 33.8), (-150.1, 19.0), (-181.8, 19.0)]),
         s.box(-37.7, 41.9, -49.8, -30.5), s.box(62.4, 111.0, -61.1, 49.8), s.box(-62.2, -49.5, -36.2, -23.6)]
    # Its mark: three gables in a row, each with its door.
    mark = ['.#...#...#.',
            '###.###.###',
            '###########',
            '###########',
            '#.###.###.#',
            '#.###.###.#']
    # From the sea, with the gables of the locomotive hall to the right.
    return {'o': o, 'p': p, 'v': 60, 'g': mark}
