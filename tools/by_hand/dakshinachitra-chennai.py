"""DakshinaChitra, Muttukadu, near Chennai: a museum village of houses brought from four southern states and rebuilt.

Which building is which comes from the museum's own map board (photographed on casualwalker.com). OpenStreetMap maps the
western half; the rest, chiefly the Kerala houses in the east, is read off Esri World Imagery, to about 2 m, and checked
against the museum's drone picture (dakshinachitra.net). Roof shapes are as seen from above. Heights are estimates from
photographs of a weaver's house, the Brahmin street, the merchant's house and the tall Kerala house, by their doors:
tiled houses 3 m to the eaves, the street 7 m, the three-tiered house from Kozhikode about 10.5. That house is placed by
the map board at the north-east corner. Houses never seen from the ground are given the common height. Sheds, toilets, and a
few small roofs under the trees are left out.

Frames: `e`, `n` are metres east and north of the middle of the village; `t` runs with the entrance building (bearing 54.7).
"""
import math


def draw(h):
    la, lo = 12.82255, 80.2424
    g, t = h.site(0, la, lo), h.site(54.7, la, lo)
    part, p, o = h.part, [], []

    def roof(ring, eave, ridge, shape='hipped'):
        p.append(part(ring, 0, ridge, round(ridge - eave, 2), shape))

    def turned(e, n, length, width, bearing):
        b = math.radians(bearing)
        u, v = (math.sin(b), math.cos(b)), (math.cos(b), -math.sin(b))
        return g.ring([(n + x * u[1] + y * v[1], e + x * u[0] + y * v[0]) for x, y in
                       ((-length / 2, -width / 2), (length / 2, -width / 2), (length / 2, width / 2), (-length / 2, width / 2))])

    def house(e, n, length, width, bearing, eave=3, ridge=5.2, shape='hipped'):
        r = turned(e, n, length, width, bearing)
        roof(r, eave, ridge, shape)
        o.append(r)

    # The entrance: reception and craft shop, tiled ranges round two small courts.
    for box, eave, ridge, shape in (((-21.8, -9, -68.6, -48.4), 3.4, 6.4, 'hipped'), ((-9, -.5, -68.6, -61.3), 3.4, 5.6, 'gabled'),
                                    ((-9, -.5, -57, -48.4), 3.4, 5.6, 'gabled'), ((-.5, 3.5, -68.6, -50), 3.4, 5.2, 'gabled'),
                                    ((3.5, 12.2, -68.7, -62), 3.4, 5.4, 'gabled'), ((3.5, 12.2, -57.5, -53.6), 3.4, 4.8, 'gabled'),
                                    ((12.2, 19.5, -68.7, -53.6), 3.4, 6, 'hipped')):
        roof(t.box(*box), eave, ridge, shape)
    o.append(t.ring([(-21.8, -68.6), (19.5, -68.7), (19.5, -53.6), (1.8, -53.6), (1.8, -48.4), (-21.8, -48.4)]))
    # The restaurants and halls west of it, round a yard.
    for box in ((-41.7, -33.9, -86.5, -65), (-33.9, -24.7, -79, -65), (-52, -41.7, -87, -68), (-52, -41.6, -68, -52.4), (-61.3, -52, -68, -45)):
        roof(t.box(*box), 3.2, 5.4)
        o.append(t.box(*box))
    p.append(part(t.box(-39.7, -20.8, -46.4, -39.9), 0, 3))
    o.append(t.box(-39.7, -20.8, -46.4, -39.9))
    # The amphitheatre: a round stage, brick seats rising on the west.
    p.append(part(g.circle(43, 10, 6.5, 28), 0, .4))
    for r, z in ((8, .6), (9.8, 1.1), (11.6, 1.6)):
        p.append(part(g.arc(43, 10, r, r + 1.8, 235, 360), 0, z))
    o.append(g.circle(43, 9, 13, 28))

    # Tamil Nadu. The merchant's house: a square of parapeted ranges round a pillared court.
    for box in ((44.3, 66.4, 13.4, 21), (44.3, 66.4, 34, 35.2), (44.3, 49, 21, 34), (61.5, 66.4, 21, 34)):
        p.append(part(t.box(*box), 0, 5.2))
    for box in ((49, 61.5, 21, 23), (49, 61.5, 32, 34), (49, 51, 23, 32), (59.5, 61.5, 23, 32)):
        p.append(part(t.box(*box), 2.6, 3.4))
    o.append(t.box(44.3, 66.4, 13.4, 35.2))
    # The farmer's house, the potter's and basket weavers' houses.
    house(47.7, -3, 18.2, 13, 142, 3, 6)
    house(28.8, -1.9, 9, 8.8, 66, 2.8, 4.8)
    # The Brahmin street: five houses in a row, two floors, white party walls standing above the tiles, porches to the street.
    row = turned(63, -16, 26, 9.8, 64)
    roof(row, 5.4, 7.2, 'gabled')
    o.append(row)
    b = math.radians(64)
    for k in range(6):
        x = -12.8 + 5.12 * k
        p.append(part(turned(63 + x * math.sin(b), -16 + x * math.cos(b), .5, 10, 64), 0, 7.4))
    p.append(part(turned(63 - 5.9 * math.cos(b), -16 + 5.9 * math.sin(b), 26, 2.2, 64), 2.4, 3.2))
    house(46, -21.5, 8.4, 6.4, 156, 3.4, 4.6, 'gabled')
    # The textile hall and weaver's house: two long roofs side by side.
    house(31.6, -25, 22.6, 8.2, 156, 3.4, 5.8)
    house(38.8, -21.8, 22.6, 7, 156, 3.4, 5.4, 'gabled')
    house(23.5, -32, 9.5, 11, 70, 3, 4.6)
    house(11, -34.5, 14, 6, 82, 3, 4.8)
    house(-15.5, -38.5, 21, 8, 84, 3, 5)

    # Karnataka: the stone Muslim trader's house from Chikmagalur, flat-roofed, and the weavers' house from Ilkal.
    chik = g.ring([(n, e) for e, n in ((-48.5, 3.2), (-41.3, -8.9), (-44.4, -10.6), (-49.7, -2), (-55.9, -3.4), (-53.3, -13.9), (-62.2, -16.1),
                                       (-65.9, -1.1))])
    p.append(part(chik, 0, 4.4))
    o.append(chik)
    house(-28.9, -5.6, 14, 10.7, 71, 3, 5.4)
    house(-18.5, -18.3, 15, 7.5, 96, 3, 5)
    # Andhra Pradesh: the ikat weaver's house round its small court, and the round thatched chuttillu.
    house(-97, 2, 9.5, 8.4, 60, 2.8, 5)
    house(-93, -3.5, 11.5, 9, 150, 2.8, 5)
    p.append(part(g.circle(15, -106.6, 4.9, 24), 0, 5.6, 3.8, 'cone'))
    o.append(g.circle(15, -106.6, 4.9, 24))
    # The big hipped hall and the staff houses round a court, in the south-west.
    house(-74.5, -23, 19, 14, 82, 3.4, 7)
    for e0, e1, n0, n1 in ((-114, -108, -54, -33), (-96, -90, -54, -33), (-108, -96, -39, -33), (-108, -96, -54, -48)):
        roof(g.box(n0, n1, e0, e1), 3.4, 5.6, 'gabled' if e1 - e0 > 10 else 'hipped')
    o.append(g.box(-54, -33, -114, -90))

    # Kerala. The tall house from Kozhikode: verandah roof, upper floor with its own, and a small raised roof on top.
    k = g.box(40.5, 52.5, 128.5, 142.5)
    roof(k, 3, 4.6)
    o.append(k)
    roof(g.box(41.8, 51.2, 130, 141), 6.4, 8.4)
    roof(g.box(44, 49, 132.8, 138.2), 9, 10.5)
    house(107, 41.5, 14, 9.5, 82, 2.8, 5.4)
    house(136, 21, 15, 14.5, 90, 3.4, 6.6)
    house(135, 0, 9.4, 12, 90, 3, 5.6)
    house(108, -6.5, 17, 7.6, 100, 3, 5.6)
    # The six-sided activity hall with a raised lantern.
    a = [g.at(-26 + 6 * math.cos(math.radians(x)), 105 + 6 * math.sin(math.radians(x))) for x in range(0, 360, 60)]
    p.append(part(a + [a[0]], 0, 5.2, 2.2, 'pyramidal'))
    o.append(a + [a[0]])
    a = [g.at(-26 + 2 * math.cos(math.radians(x)), 105 + 2 * math.sin(math.radians(x))) for x in range(0, 360, 60)]
    p.append(part(a + [a[0]], 4, 6.4, 1, 'pyramidal'))
    # Guest houses in the south-east, one of them bent.
    house(80, -41.7, 17.5, 10.8, 138, 3, 5.4)
    house(97, -49.5, 13, 8.6, 105, 3, 5)
    house(126, -36, 13, 7.5, 18, 3, 5.2)
    house(117.5, -48.5, 15, 7.5, 58, 3, 5.2)

    # A tiled house: the ridge, the sweep of the roof, wooden pillars along the verandah.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '...........',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    return {'o': o, 'p': p, 'v': 180, 'g': mark}
