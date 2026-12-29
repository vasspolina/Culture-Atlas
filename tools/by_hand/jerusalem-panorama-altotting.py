"""Jerusalem Panorama, Gebhard-Fugel-Weg 10, Altoetting: the twelve-sided rotunda built in 1902-03 for the panorama of the
Crucifixion (Georg Voelkl, with the painter Gebhard Fugel; the canvas is 95 m round and 12 m high; panorama-altoetting.de).

Measured: Bavaria's open LoD2 building model (DEBY_LOD2_7334719): walls 12.2 m, a first roof slope to 17.3 m, a step of
0.4 m, a flatter slope to 20 m, a lantern 23.7 m with a cap to 25 m, and the gabled porch, eaves 5.1 m and ridge 7.1 m.
Bavaria's 20 cm aerial and OpenStreetMap way 113156438 agree with its outline to within 1 m. Photographs seen: altoetting.de,
innjournal.de, familienausflug.info, quermania.de and jeanmathieu.de, all of the porch side (west-north-west); the back
only from the air. Left out: the cross on the lantern, the crucifix, the lettering, the piers against the porch. The band of glass in the roof is
the step drawn at 17.3 m, which the aerial places about 3 m further out.

Frame: h.site(90, 48.22598, 12.679625): `along` runs east, `out` runs south, in metres from the record's pin.
"""
import math


def draw(h):
    s = h.site(90, 48.22598, 12.679625)
    c = (1.5, .75)
    wall = [(3.6, -15.1), (11.3, -11.9), (16.2, -5.4), (17.3, 3.0), (14.0, 10.6), (7.5, 15.6), (-0.6, 16.7), (-8.4, 13.4),
            (-13.3, 6.8), (-14.4, -1.2), (-11.2, -9.1), (-4.6, -14.1)]
    inner = [(c[0] + (a - c[0]) * .535, c[1] + (o - c[1]) * .535) for a, o in wall]
    P = [h.part(s.ring(wall), 0, 12.2)]
    for i in range(12):
        a, b = wall[i], wall[(i + 1) % 12]
        q = h.part(s.ring([a, b, inner[(i + 1) % 12], inner[i]]), 12.2, 17.3, 5.1, 'skillion')
        q[5] = round(math.degrees(math.atan2((a[0] + b[0]) / 2 - c[0], -((a[1] + b[1]) / 2 - c[1]))) % 360, 1)
        P.append(q)
    P.append(h.part(s.ring(inner), 12.2, 20.8, 3.1, 'pyramidal'))
    P.append(h.part(s.circle(*c, 2.2, 12), 18, 23.7))
    P.append(h.part(s.circle(*c, 2.5, 12), 23.7, 25, 1.3, 'cone'))
    P.append(h.part(s.ring([(-23.3, -5.1), (-20.1, -12.8), (-9.5, -8.4), (-12.7, -.7)]), 0, 7.1, 2, 'gabled'))
    return {
        'o': [s.ring([(-14.5, -1.4), (-23.3, -5.1), (-20.1, -12.8), (-11.3, -9.1)] + [wall[11]] + wall[:10])],
        'p': P,
        'v': 113,
        'g': ['.....#.....',
              '....###....',
              '...#####...',
              '.#########.',
              '###########',
              '#.........#',
              '#....#....#',
              '#...###...#',
              '#..#####..#',
              '#..#.#.#..#',
              '####.#.####'],
    }
