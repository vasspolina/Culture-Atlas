"""Aceh Tsunami Museum (Museum Tsunami Aceh), Jalan Iskandar Muda, Banda Aceh (Ridwan Kamil, opened 2009).

An oval drum in a patterned screen, lifted off the ground on columns like a Rumoh Aceh. The wall is two curved bands that
pass each other at the ends, like a wave; inside them an oval glass roof over the court, and the conical shaft of the chamber
of names standing up through it. A low, curved building with a striped roof runs out to the north-west.

Sources: OpenStreetMap way 212381907 for the place and the overall size; an Esri World Imagery view from above, from which the
bands, the skylight, the shaft and the low wing are traced; an aerial photograph from the north (indonesia.travel) and a
photograph from the street (viva.co.id). No height is published that agrees with the photographs (a travel page gives the
shaft 30 m). Estimated from them: the underside at 5 m, the top of the screen at 18 m, the shaft at 27.5 m, the low wing at
4.5 m. `along` runs north and `out` runs east from the pin.
"""


def smooth(pts, n=4):
    """An open curve through the points."""
    out = []
    q = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1:i + 3]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t
                                    + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return out + [pts[-1]]


def draw(h):
    s = h.site(0)
    part = h.part

    def m(*pts):        # points of the aerial view (900 px = 150 m) as (north, east) of the pin
        return [((450 - y) / 6 - 1, (x - 450) / 6 + 2) for x, y in pts]

    # The northern band, from the west round to its cut end in the east, and the southern one, the other way about.
    n_out = smooth(m((255, 500), (262, 455), (300, 400), (350, 365), (410, 340), (480, 328), (560, 326), (640, 338), (715, 362), (781, 400)))
    n_in = smooth(m((743, 469), (690, 435), (625, 408), (550, 398), (480, 404), (400, 432), (345, 470), (322, 505)))
    s_out = smooth(m((695, 450), (690, 490), (655, 535), (600, 572), (530, 602), (450, 618), (370, 620), (290, 607), (225, 580), (182, 552)))
    s_in = smooth(m((222, 484), (270, 515), (330, 535), (400, 545), (480, 545), (555, 528), (610, 495), (632, 455)))
    p = []
    # The columns and the core under the drum.
    core = smooth(m((330, 480), (400, 430), (480, 408), (560, 410), (620, 440), (620, 480), (560, 520), (480, 540), (400, 540), (345, 520)))
    p.append(part(s.ring(core), 0, 5.0))
    for x, y in ((275, 470), (320, 405), (400, 362), (490, 346), (580, 345), (665, 362), (735, 400), (672, 495), (610, 550),
                 (530, 583), (440, 600), (350, 600), (270, 585), (215, 550)):
        a, o = m((x, y))[0]
        p.append(part(s.circle(a, o, 0.7, 8), 0, 5.0))
    # The two bands.
    p.append(part(s.ring(n_out + n_in), 5.0, 18.0))
    p.append(part(s.ring(s_out + s_in), 5.0, 18.0))
    # The lower roof between them, and the oval skylight.
    p.append(part(s.ring(smooth(m((262, 490), (300, 440), (400, 380), (500, 360), (620, 370), (690, 440), (660, 510), (580, 560), (450, 590), (330, 575), (275, 530)))), 5.0, 15.5))
    lens = smooth(m((330, 490), (350, 455), (410, 422), (480, 404), (550, 402), (605, 418), (626, 450), (610, 490), (560, 522), (490, 540), (410, 543), (350, 525), (330, 490)))
    p.append(part(s.ring(lens[:-1]), 15.5, 18.6, 2.4, 'dome'))
    # The shaft of the chamber of names, narrowing upwards.
    a, o = m((572, 446))[0]
    for r, z0, z1 in ((3.6, 15.5, 19.5), (3.2, 19.5, 23.5), (2.8, 23.5, 26.7), (3.1, 26.7, 27.5)):
        p.append(part(s.circle(a, o, r, 24), z0, z1))
    # The low wing: a round head, and a neck that runs in under the drum; the small round building at the east end.
    p.append(part(s.ring(smooth(m((370, 385), (330, 372), (280, 352), (225, 330), (200, 300), (205, 265), (235, 250), (265, 255),
                                  (300, 290), (365, 352), (400, 372)))), 0, 4.5))
    a, o = m((724, 517))[0]
    p.append(part(s.circle(a, o, 6.0, 24), 0, 4.0))
    outline = s.ring(n_out + m((743, 469), (706, 450)) + s_out + m((222, 484)))
    mark = ['.......##..',
            '.......##..',
            '...######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '#.#.#.#.#.#',
            '###########',
            '..#..#..#..',
            '..#..#..#..']
    # Seen from the north, from Jalan Iskandar Muda, as in the aerial photograph.
    return {'o': [outline], 'p': p, 'v': 170, 'g': mark}
