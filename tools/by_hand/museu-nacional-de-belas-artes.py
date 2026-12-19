"""Museu Nacional de Belas Artes, Rio de Janeiro (Adolfo Morales de los Rios, 1906 to 1908, built as the Escola Nacional
de Belas Artes; changes by Rodolfo Bernardelli and Archimedes Memoria).

OpenStreetMap outlines the block well (relation 6904053: a rectangle of 72 by 69 m on the Avenida Rio Branco, with the
open Patio Lily e Roberto Marinho inside) but gives no height. The outline is kept and the massing comes from photographs
on Wikimedia Commons: the view from the Camara Municipal across the Theatro Municipal (the Rio Branco front with its two
corner pavilions and the dome), a street view of the south-west corner pavilion, a frontal view of the entrance with the
dome behind, and the 1908 photograph taken from the Morro do Castelo during building (the side and rear ranges, the dome's
frame on its square block); plus Esri satellite imagery for the pavilions, the dome, the court and the skylit galleries.
Published: the plan (OSM, survey), four floors (Wikipedia). Estimated from the photographs, scaled by people and the
main-floor windows: the side and rear ranges 22 m, the Rio Branco range 29 m with its attic, the corner pavilions 30.5 m
with mansards to 37 m, the dome to about 40 m, the galleries round the court 17 m.
`along` runs north-north-west up the Avenida Rio Branco front from the south-west corner (Rua Araujo Porto Alegre) to
the north-west corner; `out` runs east-north-east into the block, towards the Rua Mexico.
"""
import math


def draw(h):
    s = h.site(340.93, -22.9091302, -43.1759708)
    part = h.part
    outline = [[[-43.1753384, -22.9089288], [-43.1759708, -22.9091302], [-43.1762, -22.9085196],
                [-43.1755676, -22.9083182], [-43.1753384, -22.9089288]]]
    A, O = 71.9, 68.6
    p = []
    # The three lower ranges, on the Rua Araujo Porto Alegre, the Rua Heitor de Melo and the Rua Mexico.
    p.append(part(s.box(0, 18, 13, O), 0, 22.0))
    p.append(part(s.box(54, A, 13, O), 0, 22.0))
    p.append(part(s.box(18, 54, 55.5, O), 0, 22.0))
    # Their long glazed roofs over the top-lit galleries.
    p.append(part(s.box(4, 13, 20, 64), 22.0, 24.5, 2.5, 'gabled'))
    p.append(part(s.box(59, 68, 20, 64), 22.0, 24.5, 2.5, 'gabled'))
    p.append(part(s.box(22, 50, 58.5, 65.5), 22.0, 24.5, 2.5, 'gabled'))
    # The cross block behind the front, and the lower galleries either side of the open court (along 26.5 to 44,
    # out 33 to 55.5, left empty).
    p.append(part(s.box(18, 54, 13, 33), 0, 22.0))
    p.append(part(s.box(18, 26.5, 33, 55.5), 0, 17.0))
    p.append(part(s.box(44, 54, 33, 55.5), 0, 17.0))
    # The Avenida Rio Branco range, a storey higher, and its central entrance bay.
    p.append(part(s.box(12, A - 12, 0, 14), 0, 29.0))
    p.append(part(s.box(29, 43, 0, 2.5), 0, 29.5))
    # The two corner pavilions with their clock storeys and steep mansards.
    for a0 in (0, A - 12):
        p.append(part(s.box(a0, a0 + 12, 0, 13), 0, 37.0, 6.5, 'mansard'))

    # The dome on its square block, behind the middle of the front.
    def octagon(a, o, apothem):
        r = apothem / math.cos(math.pi / 8)
        return s.ring([(a + r * math.cos(math.pi / 8 + i * math.pi / 4), o + r * math.sin(math.pi / 8 + i * math.pi / 4))
                       for i in range(8)])
    p.append(part(octagon(36, 21, 10), 0, 31.0))
    p.append(part(octagon(36, 21, 9.5), 31.0, 40.0, 9.0, 'dome'))
    p.append(part(s.circle(36, 21, 3, 16), 39.0, 40.8))
    # Its mark: the Rio Branco front, the dome between the two pavilions, the colonnade, the entrance arches.
    mark = ['....###....',
            '...#####...',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.#.##',
            '###########']
    # Seen from the Avenida Rio Branco, looking east-north-east at the front.
    return {'o': outline, 'p': p, 'v': 71, 'g': mark}
