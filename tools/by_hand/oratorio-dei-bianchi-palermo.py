"""Oratorio dei Bianchi, Piazzetta dei Bianchi, Palermo: the corner pavilion on rusticated arches, the white strip of rooms along Via Santa Teresa,
the tall oratory hall behind it and, at the north-west end, the high white front of the church below the oratory.

Sources: Sicily's open 20 cm aerial (2019) and 1:10,000 map with eaves levels (pavilion about 20 m, end front 17.4 to 18.3 m above the street), the
city's outlines in OpenStreetMap, and photographs of three sides plus one from a drone (Bing image search thumbnails; pages in sources.txt).
Heights solved from two street photographs with those plans: pavilion eaves 19.5, its balcony 8.8, strip 15 then 12.6 then 8.4, hall eaves 21.8.
Estimated: ridges, the depth of the open arcade, the block between pavilion and hall, the church roof. The arches are drawn as square openings.
Left out: the broken arch at the south-west corner, the fenced yard and the low modern roofs behind, the cross and statues on the front.

Frame: h.site(310, 38.115423, 13.372059): `along` runs north-west up Via Santa Teresa, `out` north-east; the long side faces `+out`.
"""


def draw(h):
    s = h.site(310, 38.115423, 13.372059)
    r = lambda pts, *a: h.part(s.ring(pts), *a)
    b = lambda a0, a1, o0, o1, *a: h.part(s.box(a0, a1, o0, o1), *a)
    pav = [(.6, -1.5), (12.7, -.4), (13.4, -13.2), (1.6, -14)]
    P = [
        r([(5, -4.8), (12.6, -4.2), (13.2, -13.2), (5.8, -13.8)], 0, 7),                # rooms behind the arcade
        r([(.6, -1.5), (2.6, -1.3), (2.8, -4), (.8, -4.1)], 0, 7),                      # piers: the corner, along the street, along the square
        r([(6, -1), (7.6, -.9), (7.7, -2.6), (6.1, -2.7)], 0, 7),
        r([(11.1, -.5), (12.7, -.4), (12.8, -2.3), (11.2, -2.4)], 0, 7),
        r([(1, -7.2), (2.8, -7.1), (2.9, -8.8), (1.1, -8.9)], 0, 7),
        r([(1.4, -12.4), (3.2, -12.3), (3.3, -14), (1.6, -14.1)], 0, 7),
        r([(1.9, -17.6), (3.7, -17.5), (3.8, -19.2), (2, -19.3)], 0, 7),
        r([(1.6, -14), (4, -13.8), (4.4, -19.1), (2, -19.3)], 7, 8.8),                  # third arch, open above
        r(pav, 7, 8.8),
        r(pav, 8.8, 23, 3.5, 'hipped'),
        r([(12.7, -.4), (17.4, 0), (18.2, -13.8), (13.4, -13.2)], 0, 15),               # strip beside the pavilion
        r([(17.4, 0), (37, 2.1), (37.3, -3), (17.6, -4.2)], 0, 12.6),                   # strip under the hall's windows
        r([(37, 2.1), (53.4, 3.9), (53.7, -1.4), (37.3, -2.6)], 0, 8.4),                # low end of the strip
        r([(17.7, -4.2), (22.1, -4), (23, -15), (18.2, -14.6)], 0, 18.6),               # block at the hall's end
        r([(22, -3.3), (44.1, -1.9), (45, -14.2), (23, -16)], 0, 24.8, 3, 'hipped'),    # oratory hall
        r([(44.1, -1.9), (57.6, -1.3), (58, -12.9), (45, -14.2)], 0, 17.2, 2.2, 'gabled'),   # church
        r([(57.6, -1), (58.6, -.9), (59, -13), (58, -13.1)], 0, 17.4),                  # its front, with the raised middle
        r([(57.7, -4.9), (58.7, -4.8), (58.9, -9.2), (57.9, -9.3)], 17.4, 18.7),
    ]
    w = r([(52.6, 3.8), (53.4, 3.9), (53.7, -1.4), (52.9, -1.5)], 8.4, 13.4, 5, 'skillion')   # the wall that slopes down from the front
    w[5] = 40
    P.append(w)
    return {
        'o': [s.ring([(.6, -1.5), (17.4, 0), (53.4, 3.9), (53.7, -1.2), (58.6, -.9), (59, -13), (45, -14.2), (23, -16), (13.4, -13.2), (4, -13.8), (4.4, -19.1), (2, -19.3)])],
        'p': P,
        'v': 260,
        'g': ['.###.......',
              '#####.####.',
              '#####.####.',
              '#.#.#######',
              '#.#.##.#.#.',
              '###########',
              '#####.#.#.#',
              '#.#.#######',
              '#.#.##.#.#.',
              '#.#.#######'],
    }
