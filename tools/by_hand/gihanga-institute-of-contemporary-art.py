"""Gihanga Institute of Contemporary Art (GICA), KN 14 Av 28, Kimihurura, Kigali (Amin Gafaranga; first planned as a
private lodge, opened as an art centre in December 2025).

Sources: the OpenStreetMap way named "Gica.art" (alt_name Gihanga Institute of Contemporary Art), on which the pin sits;
Esri World Imagery at zoom 19; the institute's exterior photograph on gica.art ("GICA Building Exterior") and the
Elephant review's photographs of the side passage and roof. Published: three levels of bare concrete with a roof
terrace and a windowed room opening onto it (Elephant), 777 square metres (Nataal). The photographs show only the side
passage: flat roofs, a lower floor glazed full height, an upper floor of tall black-framed windows, a stair climbing
between the building and a retaining wall, and a concrete beam crossing the stair at roof level.
Estimated from the aerial view: a main block about 21 by 9.5 m (OpenStreetMap maps it a little shorter, 16 by 9 m),
a lighter strip at its east end read here as the roof room, a second block about 11.5 by 13 m across a 3 m gap to the
south (an untagged OpenStreetMap building), counted as part of the same lot. Heights are estimates: storeys of about
3.6 m, parapets 0.4 m, the roof room one storey more. A pale slab west of the second block, which could be a terrace
or a low roof, is left out.
`along` runs east-north-east (bearing 63) with the main block's long sides; `out` runs south-south-east from the
pin, across the stair passage to the second block.
"""


def draw(h):
    s = h.site(63)
    part = h.part
    p = []
    # The main block: two storeys above the lowest ground, a parapet round the roof terrace.
    p.append(part(s.box(-10.0, 11.0, -4.2, 5.3), 0, 3.6))
    p.append(part(s.box(-10.0, 11.0, -4.2, 5.3), 3.6, 7.2))
    p.append(part(s.box(-10.0, 11.0, -4.2, 5.3), 7.2, 7.6))
    # The windowed room on the roof, at the east end.
    p.append(part(s.box(7.6, 11.0, -4.2, 5.3), 7.6, 10.6))
    # The beam that crosses the stair passage at roof level.
    p.append(part(s.box(-0.5, 0.6, 5.3, 8.3), 6.8, 7.4))
    # The second block across the passage: two storeys, flat.
    p.append(part(s.box(-4.0, 7.5, 8.3, 21.5), 0, 3.6))
    p.append(part(s.box(-4.0, 7.5, 8.3, 21.5), 3.6, 7.0))
    o = [s.box(-10.0, 11.0, -4.2, 5.3), s.box(-4.0, 7.5, 8.3, 21.5)]
    # Its mark: the long concrete block with its glazed floors and the room on the roof.
    mark = ['####.......',
            '#..#.......',
            '###########',
            '##..#..#..#',
            '##..#..#..#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The camera looks south-east at the main block's long north-west side, the roof room at its left end.
    return {'o': o, 'p': p, 'v': 140, 'g': mark}
