"""Appleton Museum of Art, Ocala, Florida: a square of galleries round a court, a bowed porch on six columns in front.

Measured: plan and heights come from the open USGS laser survey of 2018 (Florida state scans), read in this frame: main walls 9.4 m,
the raised roof behind the porch 10.4 m, the half-round wing on the left 5.0 m at its edge and 6.0 m inside, the east block 7.0 m,
the small round room 5.0 m. Photographs show the same roofs today. The plan was not compared with OpenStreetMap or an aerial
picture, so it may sit about a metre off the map.
Estimated from photographs: the column positions and the underside of the porch roof (7.2 m); the depth of the porch is a guess. The
court's roof overhangs on columns in photographs; its inner walls are drawn at the roof edge.

`along` runs with the front (bearing 54.5, north-east), `out` runs towards the drive and Silver Springs Boulevard. The zero is
29.20665, -82.07707. Heights are above the drive in front of the steps.
"""
import math


def draw(h):
    s = h.site(54.5, 29.20665, -82.07707)
    p = []
    add = lambda pts, base, top: p.append(h.part(s.ring(pts), base, top))
    main = [(-42.2, -24.8), (-30, -25), (-30, -27.6), (5.2, -28), (5.2, -43.2), (20.1, -43.3), (20.6, 32.7), (-4.6, 32.7), (-4.6, 30),
            (-6.2, 30), (-29.6, 30), (-31.4, 30), (-31.4, 32.9), (-41.6, 32.9)]
    r = h.part(s.ring(main), 0, 9.4)
    r[0].append(s.ring([(-28.6, -5), (-28.6, 16.8), (-7, 16.8), (-7, -5)]))
    p.append(r)
    p.append(h.part(s.box(-29.7, -6, 21.2, 28.8), 9.4, 10.4))
    # the half-round wing
    half = lambda rad: [(-42, 5.7 - rad)] + [(-44.4 - rad * math.sin(math.pi * k / 16), 5.7 - rad * math.cos(math.pi * k / 16)) for k in range(17)] + [(-42, 5.7 + rad)]
    add(half(14.8), 0, 5.1)
    add(half(12.4), 5.1, 6)
    # the east block and the small round room beside it
    p.append(h.part(s.box(20.4, 31.9, -21.8, 17.4), 0, 7))
    add([(20.5, 17.4)] + [(22 + 7 * math.cos(math.radians(t)), 22.6 + 7 * math.sin(math.radians(t))) for t in range(-45, 103, 12)] + [(20.5, 29.4)], 0, 5.1)
    # the bowed porch: floor, columns, roof, two steps
    c = -17.9
    bow = lambda a: 35.1 - 1.6 * ((a - c) / 11.7) ** 2
    edge = [c - 11.7 + 11.7 * k / 7 for k in range(15)]
    add([(edge[0], 30)] + [(a, bow(a)) for a in edge] + [(edge[-1], 30)], 7.2, 9.4)
    p.append(h.part(s.box(c - 11.7, c + 11.7, 30, 38), 0, .9))
    p.append(h.part(s.box(c - 11.7, c + 11.7, 38, 38.8), 0, .6))
    p.append(h.part(s.box(c - 11.7, c + 11.7, 38.8, 39.6), 0, .3))
    for d in (-10.7, -6.6, -3.7, 3.7, 6.6, 10.7):
        p.append(h.part(s.circle(c + d, bow(c + d) - .8, .42, 12), .9, 7.2))
    o = s.ring(main[:6] + [(20.4, -21.8), (31.9, -21.8), (31.9, 17.4), (27.5, 17.4), (29, 22.6), (26.5, 28), (20.5, 29.4), (20.6, 32.7),
                           (-4.6, 32.7), (-6.2, 39.6), (-29.6, 39.6), (-31.4, 32.9), (-41.6, 32.9), (-41.6, 20.5)] + half(14.8)[::-1])
    return {'o': [o], 'p': p, 'v': 324, 'g': [
        '..#######..',
        '###########',
        '###########',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '###########']}
