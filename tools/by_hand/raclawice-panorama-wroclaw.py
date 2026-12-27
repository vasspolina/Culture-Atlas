"""Raclawice Panorama, ul. Purkyniego, Wroclaw (Ewa and Marek Dziekonski, competition won in 1957; the drum was standing
by 1967, the low pavilions followed after 1980, opened 14 June 1985).

A windowless concrete drum for one round painting, ringed by 24 concrete posts that run on above its edge like a crown,
with a long low entrance pavilion to the east and beside it the Small Rotunda under a copper roof shaped like an upturned
funnel.

Measured: the plan of the drum, its posts and the pavilions, from OpenStreetMap (ways 101138266, 101212491, 101200596).
Published (Agata Gabis in Slaski Kwartalnik Historyczny Sobotka, 2020; Marek Dziekonski in Ochrona Zabytkow, 1984): 24
posts, the edge of the drum not above 17 m, the drum widening upwards, a roof that carries skylights. Estimated from
photographs: the tops of the posts (21 m, from the building-site photograph), the widening, the pavilion (5.6 m, from the
people at its door) and the Small Rotunda (8 m). Seen: the entrance side from the north-east, the drum from the park, the
drum being built, and everything from above (Esri World Imagery), which places the star of folded skylights, the
ventilation tower and the low round structure to the west. The tower's height (10.8 m) comes from its shadow and one
photograph; the rise of the skylights and the round structure's height (2 m) are guesses.

`along` runs north, `out` east, in metres from the record's pin; the drum's middle is at (-0.1, -13.6).
"""
import math


def draw(h):
    s = h.site(0, 51.11013889, 17.04458333)
    part = h.part
    a, o = -.1, -13.6
    p = []
    # The drum, a little wider with each band, and its edge beam.
    for r, z0, z1 in ((20.9, 0, 5.2), (21.2, 5.2, 10.4), (21.5, 10.4, 15.6)):
        p.append(part(s.circle(a, o, r, 48), z0, z1))
    p.append(part(s.circle(a, o, 21.8, 48), 15.6, 17))
    # The roof: a star of folded skylights with a shallow metal cone in the middle.
    star = [(19.3 if i % 2 else 17.6, math.radians(-3 + 7.5 * i)) for i in range(48)]
    p.append(part(s.ring([(a + r * math.cos(t), o + r * math.sin(t)) for r, t in star]), 17, 17.9))
    p.append([[s.circle(a, o, 10, 24)], 17.9, 19, 1.1, 'cone', None, 0])
    # The posts: deep fins to the edge of the roof, narrowing above it.
    for i in range(24):
        t = math.radians(-3 + 15 * i)

        def fin(r0, r1, w):
            c, n = math.cos(t), math.sin(t)
            return s.ring([(a + r * c - q * n, o + r * n + q * c) for r, q in ((r0, -w), (r1, -w), (r1, w), (r0, w))])
        p.append(part(fin(20.6, 22.6, .3), 0, 17.6))
        p.append(part(fin(21.6, 22.6, .25), 17.6, 21))
    # The entrance pavilion: glass below, a deep concrete fascia above that stands out over the door on the north side.
    p.append(part(s.ring([(3.2, 12.6), (16.5, 13.8), (12.9, 52.4), (.7, 51.4), (-12.1, 51), (-8.7, 12.9)]), 0, 3.7))
    p.append(part(s.ring([(4.5, 11.3), (19.1, 12.7), (15.3, 53.7), (.7, 52.4)]), 3.7, 5.6))
    p.append(part(s.ring([(4.4, 13.9), (.7, 52.2), (-12.1, 51), (-8.7, 12.9)]), 3.7, 5))
    # The stone-walled way from the pavilion to the drum.
    p.append(part(s.ring([(3, 6), (12, 3.5), (20, 9), (19.1, 13.2), (3, 12.6)]), 0, 3.6))
    # The Small Rotunda: a stone wall, the funnel of its roof, the skylight at the tip.
    b, q = 24.5, 13.1
    p.append(part(s.circle(b, q, 5.3, 28), 0, 3.6))
    for r, z0, z1 in ((5, 3.6, 3.9), (4.2, 3.9, 4.4), (3.5, 4.4, 5), (2.9, 5, 5.7), (2.3, 5.7, 6.5), (1.8, 6.5, 7.4)):
        p.append(part(s.circle(b, q, r, 28), z0, z1))
    p.append([[s.circle(b, q, 1.5, 20)], 7.4, 8, .6, 'dome', None, 0])

    # The ventilation tower, wider at the top, and the plant on the pavilion's roof beside it.
    for w, z0, z1 in ((1.15, 5, 7), (1.35, 7, 9), (1.55, 9, 10.1), (1.75, 10.1, 10.8)):
        p.append(part(s.box(-4.1 - w, -4.1 + w, 37.8 - w, 37.8 + w), z0, z1))
    p.append(part(s.box(-6.2, -1.2, 41.7, 46.7), 5, 5.8))
    # The low round structure in the grass to the west.
    p.append(part(s.circle(17.5, -46, 6, 32), 0, 2))

    outline = [s.circle(a, o, 22.2, 48), s.circle(17.5, -46, 6, 32),
               s.ring([(4.5, 11.3), (19.6, 11.3), (22.6, 8.2), (24.7, 7.8), (28.4, 9.4), (29.8, 13.4), (27.7, 17.4), (24.4, 18.4), (18.6, 17.9), (15.3, 53.7), (-12.1, 51), (-8.7, 12.9), (4.3, 13.9)])]
    # The drum in its crown of posts, the edge beam across them.
    mark = ['#..#...#..#',
            '#..#...#..#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 222, 'g': mark}
