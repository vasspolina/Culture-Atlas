"""Naoshima New Museum of Art, 3299-73 Naoshima-cho, Honmura (Tadao Ando, opened 31 May 2025).

Ando's tenth building for Benesse Art Site Naoshima, on the hilltop above Honmura harbour. Published: three floors, one
at ground level and two dug into the hill (Benesse; designboom), floor area 3,176 m2 on a 6,018 m2 site (designboom),
a stepped atrium about 35 ft (10.7 m) high that runs down into the ground (Architectural Record), the cafe at the north
end looking over the Seto Inland Sea. Seen: Shigeo Ogawa's two aerial photographs in Architectural Record (one from
the south end towards the sea, one at the cafe end looking back towards the village) and designboom's photographs of
the cafe end and of the approach ramp along the west wall. Only the ground floor stands above the hill, under one long
dark metal roof whose ridge runs on the diagonal: at the cafe end it sits near the west side, with the long slope to
the east and a smaller, lower gable beside it on the west; at the south end it sits near the east side, with the long
slope to the west, cut by triangular skylights. Two low flat concrete boxes with planted or gravel roofs stand past the
south end. The footprint is OpenStreetMap's outline of the museum (way 1465161307), about 58 by 26 m, which the
aerials agree with. Estimated from the photographs: eaves about 4.5 m, the main ridge about 9.5 m, the lower west
gable 3.5 to 7 m, the boxes 3 to 4 m; the ground is taken as level, though the hill falls away north of the terrace.

`along` runs up the building's length, bearing 20 (south end to the cafe at the north end); `out` runs east, so the
west wall is at out = -17 and the east wall at out = 9.4.
"""

BEARING = 20


def draw(h):
    s = h.site(BEARING, 34.4579024, 133.9987355)
    part = h.part
    p = []
    a_s, a_n = -24.0, 31.0          # the roof from the south end to the cafe end
    o_w, o_e = -17.0, 9.4           # west and east eaves
    eave, ridge = 4.5, 9.5

    # The walls under the roof: the galleries' top floor and the cafe, set back from the north end for the terrace.
    p.append(part(s.ring([(-27.0, -16.5), (-28.0, -6.1), (-21.3, 9.0), (25.5, 9.0), (25.5, -16.5)]), 0, eave))
    # The terrace in front of the cafe and the concrete piers that carry the roof's north end.
    p.append(part(s.box(25.5, 31.5, -16.5, 9.0), 0, 0.6))
    p.append(part(s.box(29.0, 31.0, -9.0, -7.0), 0, 6.2))
    p.append(part(s.box(29.0, 30.6, 7.6, 9.2), 0, eave))
    p.append(part(s.box(29.0, 30.6, -16.6, -15.0), 0, 3.5))

    # The main roof: the ridge runs on the diagonal, near the west side at the cafe end and near the east at the south.
    # Built in strips, each strip two skillions falling east (bearing 110) and west (290) from its ridge.
    n = 7
    for i in range(n):
        a0 = a_s + (a_n - a_s) * i / n
        a1 = a_s + (a_n - a_s) * (i + 1) / n
        mid = (a0 + a1) / 2
        r = 5.0 + (-5.0 - 5.0) * (mid - a_s) / (a_n - a_s)
        west = -8.0 if mid > 18 else o_w           # the lower west gable takes over at the cafe end
        p.append([[s.box(a0, a1, r, o_e)], eave - 0.4, ridge, ridge - eave + 0.4, 'skillion', (BEARING + 90) % 360, 0])
        p.append([[s.box(a0, a1, west, r)], eave - 0.4, ridge, ridge - eave + 0.4, 'skillion', (BEARING + 270) % 360, 0])

    # The lower gable on the west side of the cafe end, under the main roof's west eave.
    p.append(part(s.box(18.0, a_n, o_w, -8.0), 0, 7.0, 3.5, 'gabled'))

    # Past the south end: a gravel-roofed box to the east and a low planted one to the west.
    p.append(part(s.box(-31.0, -22.0, 0.0, 10.0), 0, 4.0))
    p.append(part(s.box(-31.0, -26.0, -17.0, -7.0), 0, 3.0))

    o = s.ring([(30.3, 9.4), (31.8, -17.0), (-27.1, -16.5), (-28.0, -6.1), (-21.3, 9.3)])
    # The cafe end as one sees it from the terrace: the big gable, its ridge off to one side, and the small gable beside it.
    mark = ['.......#...',
            '.....####..',
            '...######..',
            '.########.#',
            '##########.',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The camera looks south at the cafe end, with the long east side on its left.
    return {'o': [o], 'p': p, 'v': 210, 'g': mark}
