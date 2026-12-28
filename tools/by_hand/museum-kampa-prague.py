"""Museum Kampa, Prague: Sova's Mills on the Vltava, a medieval mill site rebuilt in the 19th century (Josef Kranner's river part
of 1836, a Neo-Gothic front by Josef Schulz), turned into the museum in 2000-01 by Helena Bukovanska of Atelier 8000, with
glass pieces by Vaclav Cigler and Marian Karel (museumkampa.cz, mapamatky.cz).

Three sides of a court. On the river the tall mill, with a stepped gable and corner turrets at both ends; at right angles to
it, on the park, a slightly lower wing with a stepped gable to the west; to the south a low flat-roofed gallery with a
terrace on top and a glass footbridge running out from it. A glass stair with a tilted glass roof stands in the corner of the
court. The low L-shaped house by the gate closes the court on the west.

Measured: the outlines (OpenStreetMap ways 30286897 to 30286900) and the roof heights (CUZK 0.5 m surface model). Zero is the court; the
river lies about 3.5 m lower. From photographs of the south gable, the river side, the park side and the stair: the stepped
gables, the turrets, the glass stair and its roof (about a metre either way), the thickness of the footbridge. The far end of
the park wing is seen only small, with turrets; its steps are assumed equal to the west end's. Left out: roof lights, the
crenels, the chair on the breakwater, the quay with its umbrellas.

`along` runs north down the river (bearing 0), `out` runs east from the park to the river.
"""


def draw(h):
    s = h.site(0, 50.08384, 14.40855)
    b, part = s.box, h.part
    p = [part(b(-4.9, 19.5, 8.5, 20.7), 0, 17.4, 4.3, 'gabled'),                                            # the mill on the river
         part(s.ring([(16.3, -21.1), (24.7, -18.4), (24.7, 7.2), (16.1, 7.2)]), 0, 15.4, 1.5, 'gabled'),    # the park wing
         part(b(10.7, 16.3, 2.1, 8.6), 0, 14.0)]                                                           # the joint between them
    # Stepped gables: wall k steps in from the turrets, a post on top.
    def steps(c, half, z0, z1, n, wall, box):
        w = half / (n + .4)
        for k in range(n):
            x = half - k * w
            p.append(part(box(c - x, c + x), wall if k == 0 else z0 + (z1 - z0) * (k - 1) / (n - 1), z0 + (z1 - z0) * k / (n - 1)))
        p.append(part(box(c - .4, c + .4), z1, z1 + 1.3))
    for a0, a1 in ((-5.0, -4.3), (18.9, 19.6)):
        steps(14.6, 5.0, 15.9, 19.4, 6, 12, lambda x, y, a0=a0, a1=a1: b(a0, a1, x, y))
        for o in (8.4, 19.6):
            m = a0 if a0 < 0 else a1 - 1.2
            p.append(part(b(m, m + 1.2, o, o + 1.2), 12, 17.6))
    for f in (lambda a: -21.1 + (a - 16.3) * .32, lambda a: 6.5):
        q = lambda x, y, f=f: s.ring([(x, f(x)), (y, f(y)), (y, f(y) + .7), (x, f(x) + .7)])
        steps(20.5, 3.2, 14.9, 17.4, 5, 13, q)
        for a in (16.2, 23.7):
            p.append(part(q(a, a + 1), 13, 16.4))
    # The glass stair in the corner of the court, its tilted glass roof on two posts.
    p.append(part(b(5.8, 10.7, 3.3, 8.6), 0, 7.0))
    p.append(part(b(6.1, 10.7, 3.6, 8.6), 7.0, 13.3))
    p += [part(b(6.1, 10.4, 3.0 + k * .9, 3.9 + k * .9), 14.5 + k * .45, 15.0 + k * .45) for k in range(5)]
    p += [part(b(a, a + .3, 6.4, 6.7), 13.3, 16.0) for a in (6.3, 9.9)]
    # The low gallery with its terrace, the glass footbridge, the lower part by the gate.
    low = [(-23.3, -0.7), (-20.5, -2.2), (-6.1, 2.8), (-6.1, 8.6), (-4.9, 8.6), (-4.9, 20.3), (-6.2, 20.3), (-25.0, 11.5)]
    p.append(part(s.ring(low), 0, 5.1))
    p.append(part(b(-30.2, -6.2, 9.8, 12.6), 4.4, 5.6))
    p.append(part(s.ring([(-29.0, -2.6), (-23.1, -0.7), (-24.8, 9.8), (-28.6, 9.8)]), 0, 2.1))
    # The low piece at the west end of the park wing, and the house by the gate.
    p.append(part(s.ring([(10.1, -14.1), (12.3, -22.3), (16.3, -21.1), (16.3, -12.2)]), 0, 3.4))
    p.append(part(s.ring([(-24.0, -32.3), (8.3, -23.4), (6.1, -15.5), (-25.5, -25.7)]), 0, 6.4, 2.8, 'hipped'))
    p.append(part(s.ring([(-24.4, -31.5), (-18.4, -30.0), (-21.7, -12.8), (-27.7, -14.0)]), 0, 6.0, 2.4, 'hipped'))
    main = s.ring([(-23.3, -0.7), (-20.5, -2.2), (-6.1, 2.8), (-6.1, 8.5), (5.8, 8.5), (5.8, 3.3), (10.7, 3.3), (10.7, 2.1), (16.2, 2.1), (16.3, -12.2),
                   (10.1, -14.1), (12.3, -22.3), (24.7, -18.4), (24.7, 7.2), (19.5, 7.2), (19.5, 20.7), (-6.2, 20.5), (-25.0, 11.5)])
    gate = s.ring([(-24.0, -32.3), (8.3, -23.4), (6.1, -15.5), (-19.6, -23.8), (-21.7, -12.8), (-27.7, -14.0)])
    # Its mark: the stepped gable with its post and corner turrets, the round window.
    mark = ['.....#.....',
            '#...###...#',
            '#..#####..#',
            '#.#######.#',
            '#####.#####',
            '####...####',
            '#####.#####',
            '###########',
            '##.##.##.##',
            '###########',
            '##.##.##.##']
    # Across the water, from the south-east: the south gable and the long river side.
    return {'o': [main, gate], 'p': p, 'v': 305, 'g': mark}
