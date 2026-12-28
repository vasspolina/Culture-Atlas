"""Narodni muzej Toplice, Ratka Pavlovica 31, Prokuplje: a one-storey corner building with a domed tower on the corner.

Two wings run back along the two streets from an eight-sided tower with a dome and a small open lantern. Each wing has, about half way,
a short bay under a stepped, curved gable with a cross roof behind it. The yard between the wings is roofed over.

Plan: OpenStreetMap way 486370164, 24.5 by 24.4 m, which fits the 2025 Esri aerial and the street lines.
Heights: solved from two photographs of the corner together (zzsknis.rs, muzejtoplice.org.rs) with the photographer's eye at 1.6 m,
good to about 0.5 m: wing eaves 7.8, tower eaves 9.5, top of dome 12.4, lantern 14.9, gables about 11.6; ridges of the wings 9.8. A
man standing by the wall gives the same eaves. Heights are from the pavement at the corner; the main street climbs about 1 m beyond it.
Estimated: the roof over the yard and the back wall, which no photograph shows; the far bays of the side wing.
Left out: roof lights, balls and pinnacles, the door steps, the stonework.

`along` runs north-east up Ratka Pavlovica, `out` runs towards that street; 0, 0 is the street corner, 43.2357097, 21.5899025.
"""
import math


def draw(h):
    s = h.site(57, 43.2357097, 21.5899025)
    P, B = h.part, s.box

    def roof(box, eave, top, shape, facing):
        q = P(B(*box), eave, top, round(top - eave, 2), shape)
        q[5] = facing
        return q

    def eight(r):
        # An eight-sided ring round the tower's middle, one face square to the corner; r is to the middle of a face.
        k = r / math.cos(math.pi / 8)
        return s.ring([(1.7 + k * math.cos(math.radians(a)), -1.7 + k * math.sin(math.radians(a))) for a in [22.5 + 45 * i for i in range(8)]])
    p = [
        # The two wings.
        P(B(0, 24.5, -9.6, 0), 0, 7.8), roof((0, 24.8, -10.0, 0.4), 7.8, 9.8, 'gabled', 147),
        P(B(0, 9.6, -24.4, -9.6), 0, 7.8), roof((-0.4, 10.0, -24.6, 0), 7.8, 9.8, 'gabled', 57),
        # The gabled bay on the main street.
        P(B(10.2, 17.8, -0.6, 0.2), 0, 8.6), P(B(12.0, 16.0, -0.6, 0.2), 8.6, 10.3), P(B(12.7, 15.3, -0.6, 0.2), 10.3, 11.6),
        roof((10.4, 17.6, -5.0, -0.6), 7.8, 10.3, 'gabled', 57),
        # The gabled bay on the side street.
        P(B(-0.2, 0.6, -17.8, -10.2), 0, 8.6), P(B(-0.2, 0.6, -16.0, -12.0), 8.6, 10.3), P(B(-0.2, 0.6, -15.3, -12.7), 10.3, 11.6),
        roof((0.6, 5.0, -17.6, -10.4), 7.8, 10.3, 'gabled', 147),
        # The roofed yard.
        P(B(9.6, 24.5, -24.4, -9.6), 0, 6.3), roof((9.6, 24.5, -24.4, -9.6), 6.3, 8.0, 'gabled', 147),
        # The tower, its dome and lantern.
        P(eight(2.7), 0, 9.2), P(eight(2.95), 9.2, 9.5), P(eight(2.7), 9.5, 12.4, 2.9, 'dome'),
        P(eight(0.65), 12.0, 13.8), P(eight(0.95), 13.8, 14.9, 1.1, 'dome')]
    o = s.ring([(0, 0), (0, -24.4), (24.5, -24.4), (24.5, 0)])
    return {'o': [o], 'p': p, 'v': 15,
            'g': ['.....#.....',
                  '.....#.....',
                  '....###....',
                  '...#####...',
                  '.#.#####.#.',
                  '###.###.###',
                  '###########',
                  '#.#.#.#.#.#',
                  '#.#.#.#.#.#',
                  '#####.#####',
                  '#####.#####']}
