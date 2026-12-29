"""Bayard-Condict Building, 65 Bleecker Street, New York (Louis Sullivan with Lyndon P. Smith, 1899): the Andy Warhol
Foundation has its seventh floor.

The plan is OpenStreetMap's outline, about 25 by 30 m, which agrees with the lot on Wikipedia: 83 ft on the street, 100 ft
deep. Published there: 162 ft (49 m) and 13 storeys, the top two behind one arch in each bay; five bays between piers, each
bay halved by a thin mullion above the second floor; a base two storeys high with no piers; the arched entrance in the
westernmost bay; a heavy cornice above the thirteenth floor. Photographs: Historic American Buildings Survey NY-5485, Commons.
Estimated: how far the piers, the entrance and the cornice stand out, and the storey heights within the 49 m.
`along` runs southeast with Bleecker Street from the west corner, `out` runs towards the street.
"""
import math


def draw(h):
    s = h.site(123, 40.726313, -73.995206)
    part, W, D = h.part, 24.8, 14.4
    base, arch, under, top = 8.6, 39.6, 46.2, 49.0
    ring = h.mapped['o'][0]
    p = [part(ring, 0, 4.8), part(ring, 4.8, base)]
    floors = 9                                   # storeys 3 to 11, one part to each
    z = [round(base + (arch - base) * i / floors, 1) for i in range(floors + 1)]
    p += [part(ring, a, b) for a, b in zip(z, z[1:])]
    p.append(part(ring, arch, under))            # storeys 12 and 13, one tall storey from the street
    p.append(part(ring, under, 48.0))
    # The street front: six piers, a mullion in each bay, the arches between the piers.
    bay = (W - 1.3) / 5
    for i in range(6):
        p.append(part(s.box(i * bay, i * bay + 1.3, 0, 0.7), base, under))
    for i in range(5):
        a = i * bay + 1.3
        mid = a + (bay - 1.3) / 2
        p.append(part(s.box(mid - 0.2, mid + 0.2, 0, 0.35), base, 42.2))
        n, r = 6, (bay - 1.3) / 2
        for j in range(n):                       # the arch, in steps: what is left of the wall above the curve
            x0, x1 = -r + 2 * r * j / n, -r + 2 * r * (j + 1) / n
            x = min(abs(x0), abs(x1)) if x0 * x1 > 0 else 0
            p.append(part(s.box(mid + x0, mid + x1, 0, 0.45), round(42.2 + math.sqrt(r * r - x * x), 1), under))
    p.append(part(s.box(0, W, 0, 0.8), base - 0.5, base))                    # the sill the piers stand on
    p.append(part(s.box(0.3, 5.6, 0, 0.9), 0, 4.6))                          # the entrance
    p.append(part(s.box(0.9, 5.0, 0, 0.9), 4.6, 6.8, 2.2, 'round'))
    p.append(part(s.box(-0.3, W + 0.3, -1.0, 2.2), under, 47.2))             # the cornice
    p.append(part(s.box(0, W, -0.6, 1.0), 47.2, top))
    mark = ['###########',
            '###########',
            '.#..#..#..#',
            '.#.##.##.##',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '###########']
    return {'o': h.mapped['o'], 'p': p, 'v': 20, 'g': mark}
