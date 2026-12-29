"""Hungarian Natural History Museum, Ludovika tér 2-6, Budapest (rebuilt riding hall, first permanent exhibition 1996;
entrance hall by Mányi István Építész Stúdió).

The former riding hall of the Ludovika academy, a long white range under a hipped roof, and the entrance hall beside it:
a lens-shaped drum of red stone under a ribbed metal dome, with a metal arch before its door.

Measured: the riding hall and the drum's curved west side (OpenStreetMap, ways 219006764 and 255628927); the flat-roofed
block at the riding hall's east end, which the map leaves out, the dome's east edge and the round glass roof in the court
(Esri World Imagery). Heights are scaled from the museum's own photographs with the hall's 22.4 m end as the measure:
cornice 14 m, attic 16.3, drum 5.5, dome about 10. The east block's height is judged from the air; the round glass roof
in the court, which lights rooms below ground, is drawn 0.8 m high as a guess. The big Ludovika building to the south, now
a university, and the narrow passage to it are left out.

`along` runs east with the riding hall and `out` south, from the pin, which stands at the edge of the Ludovika building.
"""


def draw(h):
    s = h.site(82.2)
    part = h.part

    def m(*pts):  # points as (east, north) of the pin
        e = [[s.lon + x / s.k, s.lat + y / 111320] for x, y in pts]
        return [s.of(q) for q in e]

    # The riding hall's corners in this frame: about 54.3 by 22.4 m.
    (a0, o1), (a1, o0) = m((-23, 41.9), (27.2, 71.5))
    p = []
    p.append(part(s.box(a0, a1, o0, o1), 0, 3.2))
    p.append(part(s.box(a0 + .3, a1 - .3, o0 + .3, o1 - .3), 3.2, 13.2))
    p.append(part(s.box(a0 - .3, a1, o0 - .3, o1 + .3), 13.2, 14))
    p.append(part(s.box(a0 + .5, a1 - .5, o0 + .5, o1 - .5), 14, 18, 4, 'hipped'))
    # The stepped attic on its west end.
    c = (o0 + o1) / 2
    p.append(part(s.box(a0, a0 + .9, o0 + .6, o1 - .6), 14, 15.2))
    p.append(part(s.box(a0, a0 + .9, c - 6.5, c + 6.5), 15.2, 16.3))
    # The flat-roofed block at the east end, with the wall that stands up between the two.
    p.append(part(s.box(a1 - .6, a1 + .3, o0, o1), 14, 14.8))
    p.append(part(s.box(a1, a1 + 10.6, o0 + 1, o1 - .2), 0, 14))
    # The entrance hall: the drum and its dome.
    west = [(-23, 41), (-26.5, 37), (-29.6, 32.5), (-31.8, 27), (-32.8, 21.5), (-32.2, 16), (-30.6, 11.5), (-28, 8.2)]
    east = [(-24.6, 9), (-21.4, 13), (-19.3, 18.5), (-18.4, 24.5), (-18.8, 31), (-20.4, 37)]
    lens = m(*(west + east))
    ca, co = sum(q[0] for q in lens) / len(lens), sum(q[1] for q in lens) / len(lens)
    p.append(part(s.ring(lens), 0, 5.6))
    p.append(part(s.ring([(ca + (a - ca) * .97, co + (o - co) * .97) for a, o in lens]), 5.6, 10, 4.2, 'dome'))
    # The metal arch before the door: a post that leans over at the top, the stone post beside it and the canopy.
    ((aa, ao),) = m((-34.4, 29.5))
    p.append(part(s.box(aa - 1, aa + .2, ao - .7, ao + .7), 0, 5.2))
    p.append(part(s.box(aa - .6, aa + 1.2, ao - .7, ao + .7), 5.2, 6.6))
    p.append(part(s.box(aa + .4, aa + 3.4, ao - .7, ao + .7), 6.6, 7.8))
    p.append(part(s.box(aa - .6, aa + .6, ao + 3.8, ao + 5), 0, 4.2))
    p.append(part(s.box(aa, aa + 3, ao, ao + 6), 3.6, 4))
    # The round glass roof in the court.
    ((ga, go),) = m((7.5, 30))
    p.append(part(s.circle(ga, go, 7.5, 24), 0, .8))
    outline = s.ring([(a0, o0), (a1 + 10.6, o0), (a1 + 10.6, o1), (a0 + 4, o1)] + m(*(east[::-1] + west[::-1])) + [(a0, o1)])
    # The west side: the hall's white end with its stepped attic, the arch and the low dome.
    mark = ['.###.......',
            '#####......',
            '#####......',
            '#.#.#......',
            '#.#.#.###..',
            '#####.#####',
            '#.#.#.#####',
            '#####.#####',
            '#.#.#.#.###',
            '#####.#.###']
    return {'o': [outline], 'p': p, 'v': 75, 'g': mark}
