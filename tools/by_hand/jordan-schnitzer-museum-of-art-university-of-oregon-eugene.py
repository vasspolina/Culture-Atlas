"""Jordan Schnitzer Museum of Art, University of Oregon, 1430 Johnson Lane, Eugene.

A brick museum round a court. A long windowless block, 16 m high, faces the lawn to the west with a gabled portal in its
middle; two square towers of the same height stand at the back corners, and between them lies a lower square block round
a narrow cloistered court with a pool. An arcade on the north side joins the tower to the front block.

Sources: Oregon's state laser survey (DOGAMI, 0.9 m cells): every height, and the plan to about 0.5 m, above the ground at
the front (137.9 m above sea). OpenStreetMap relation 2084414 has the same shape but is 2 m short at the north end; the
survey and Esri's aerial agree at 57.4 m. Photographs of the front, the north side and the court (University of Oregon
news, Alamy, Dreamstime, Tripadvisor, Oregon Encyclopedia).
Measured: front block and towers 16.0 to 16.1 (wall tops), low block 11.8, portal about 8 at the eaves and 12.1 at the
peak, north arcade 5.4, court roofs 9.1 to 10.6, cloister 4.6, room at the end of the court 5.8.
Estimated from photographs: the arcade's six openings and the height of their arches. The cloister round the court is
open below, drawn closed. The wall on the south side is drawn plain: no photograph shows it.
Left out: brick patterns, cornice, grilles, roof machinery.

`along` runs north with the front, `out` runs east, away from it.
"""


def draw(h):
    s = h.site(0, 44.044167, -123.077222)
    p = []

    def flat(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def slope(a0, a1, o0, o1, base, low, high, falls):
        q = h.part(s.box(a0, a1, o0, o1), base, high, round(high - low, 1), 'skillion')
        q[5] = falls
        p.append(q)

    # front block, its back stepping round two small low roofs
    front = [(-15.7, -7), (41.7, -7), (41.7, 6.8), (33.7, 6.8), (33.7, 2), (26.7, 2), (26.7, 4), (-1.1, 4), (-1.1, 2), (-6.3, 2), (-6.3, 6.8), (-15.7, 6.8)]
    p.append(h.part(s.ring(front), 0, 16.1))
    flat(-6.3, -1.1, 2, 5.3, 12.4)
    flat(27.6, 33.7, 2, 6, 12.6)
    # portal
    slope(9.6, 13, -8.3, -7, 0, 8, 12.1, 180)
    slope(13, 16.4, -8.3, -7, 0, 8, 12.1, 0)
    flat(9.6, 16.4, -10.4, -8.3, 0.7)
    flat(9.6, 16.4, -10.9, -10.4, 0.35)
    # low block round the court
    q = h.part(s.ring([(-7.8, 6.8), (-6.3, 6.8), (-6.3, 2), (-1.1, 2), (-1.1, 4), (26.7, 4), (26.7, 2), (33.7, 2), (33.7, 6.8), (33.9, 6.8), (33.9, 26.7), (32.6, 26.7),
                       (32.6, 40.1), (-6.5, 40.1), (-6.5, 26.7), (-7.8, 26.7)]), 0, 11.8)
    q[0].append(s.box(2.8, 23.3, 10.3, 29))
    p.append(q)
    # inside it: roofs sloping to the court, the cloister, the room at its end
    slope(2.8, 8.7, 10.3, 29, 0, 9.1, 10.3, 0)
    slope(18.3, 23.3, 10.3, 29, 0, 9.3, 10.6, 180)
    flat(8.7, 11.2, 10.3, 29, 4.6)
    flat(15.5, 18.3, 10.3, 29, 4.6)
    flat(11.2, 15.5, 23.3, 29, 5.8)
    # towers
    flat(-15.7, -6.5, 26.6, 40.1, 16.0)
    flat(32.6, 41.7, 26.6, 40.1, 16.0)
    # south wall, north arcade
    flat(-15.7, -14.5, 6.8, 26.6, 5.4)
    n, w = 6, 1.15
    pitch = (28.6 - 5.2 - w) / n
    for i in range(n + 1):
        flat(41.1, 42.6, round(5.2 + i * pitch, 2), round(5.2 + i * pitch + w, 2), 3.7)
    flat(41.1, 42.6, 5.2, 28.6, 5.4, 3.7)
    o = [(-15.7, -7), (9.6, -7), (9.6, -10.9), (16.4, -10.9), (16.4, -7), (41.7, -7), (41.7, 5.2), (42.6, 5.2), (42.6, 28.6), (41.7, 28.6), (41.7, 40.1), (-15.7, 40.1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 90, 'g': [
        '###########',
        '#.........#',
        '###########',
        '###########',
        '#####.#####',
        '####.#.####',
        '###.###.###',
        '###.#.#.###',
        '###.#.#.###',
        '###.#.#.###']}
