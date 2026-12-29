"""Museo Barracco, Corso Vittorio Emanuele 166/A, Rome: the Farnesina ai Baullari, built in 1520-1523 for Thomas le
Roy (museobarracco.it) and remodelled by Enrico Guj in 1886-1900 when the Corso was cut (turismoroma.it), with an open loggia on the Corso.

Measured: the eaves height, 17.25 m, and the position (City of Rome building volumes). That map draws the block about 3 m too wide and takes in low
structures behind it, so the size (15.2 m on the Corso, 18 to 20 m deep) is taken from the roof in the state aerials of 2017 and 2020 and in an Esri
picture; fitting the camera of a street photograph to it confirms the width and gives the top of the stone ground storey, 7.3 m. The court open to
the east above that storey, the three hipped wings round it and the terrace with its stair are placed from the same aerials and from photographs of
the east side. Estimated: roof rise, the loggia's depth, the terrace's size and height, wing widths to about 0.5 m, position to about 2 m. Seen: north
and east sides; west and south only from above. Left out: cornices, rustication, balustrades, the low sheds behind.

`along` runs east-south-east with the Corso, `out` away from it (south), from 41.89677, 12.47264.
"""


def draw(h):
    s = h.site(107.5, 41.89677, 12.47264)
    part, box, r = h.part, s.box, s.ring
    w, e, n = -7.6, 7.6, -6.3
    court = -0.6                                # west side of the court
    c0, c1 = n + 9.0, n + 14.5                  # its north and south sides
    back_e, back_w = n + 18.0, n + 20.2
    l0, l1, deep = w + 1.4, w + 6.5, n + 2.8    # loggia in the north front
    ground = r([(w, n), (e, n), (e, back_e), (w, back_w)])
    p = [part(ground, 0, 7.3),
         part(box(l1, e, n, c0), 7.3, 16.6),                                   # north wing
         part(box(w, l1, deep, c0), 7.3, 16.6),
         part(box(w, l0, n, deep), 7.3, 16.6),                                 # pier at the corner of the loggia
         part(box(l0, l1, n, deep), 11.9, 12.9),                               # the loggia's upper floor
         part(box(l0, l1, n, deep), 15.8, 16.6),
         part(r([(w, c0), (court, c0), (court, back_e + 1.2), (w, back_w)]), 7.3, 16.6),
         part(r([(court, c1), (e, c1), (e, back_e), (court, back_e + 1.2)]), 7.3, 16.6)]
    for a in (l0 + 1.4, l1 - 1.4):
        p.append(part(s.circle(a, n + 0.4, 0.28, 10), 7.3, 11.9))
        p.append(part(s.circle(a, n + 0.4, 0.25, 10), 12.9, 15.8))
    d = 0.6
    sw, se = back_w + d, back_e + d
    p += [part(box(w - d, e + d, n - d, c0 + d), 16.6, 18.8, 1.55, 'hipped'),
          part(r([(w - d, n - d), (court + d, n - d), (court + d, back_e + 1.2 + d), (w - d, sw)]), 16.6, 18.8, 1.55, 'hipped'),
          part(r([(w - d, c1 - d), (e + d, c1 - d), (e + d, se), (w - d, sw)]), 16.6, 18.3, 1.05, 'hipped')]
    # terrace on the east side, with its stair down towards the Corso
    p.append(part(box(e, e + 3.6, n + 6.4, back_e), 0, 2.2))
    for i in range(5):
        p.append(part(box(e, e + 2.4, n + 5.6 - 0.8 * i, n + 6.4 - 0.8 * i), 0, round(1.85 - 0.37 * i, 2)))
    o = [r([(w, n), (e, n), (e, n + 2.4), (e + 2.4, n + 2.4), (e + 2.4, n + 6.4), (e + 3.6, n + 6.4), (e + 3.6, back_e), (e, back_e), (w, back_w)])]
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#...#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.##.##',
            '#######...#',
            '#######...#']
    # From the Corso at the corner of Via dei Baullari, north-east of the palace.
    return {'o': o, 'p': p, 'v': 238, 'g': mark}
