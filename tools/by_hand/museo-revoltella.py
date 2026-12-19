"""Museo Revoltella, Trieste: Palazzo Revoltella (Friedrich Hitzig, 1853 to 1858) and the joined Palazzo Brunner and
Palazzo Basevi, rebuilt inside to Carlo Scarpa's design from 1963 and finished by Franco Vattolo and Giampaolo Bartoli
in 1991.

The museum fills one narrow block between Piazza Venezia (south-west), Via Cadorna (north-west), Via San Giorgio
(north-east) and Via Diaz (south-east, the entrance at no. 27). OpenStreetMap maps it as one building, a rectangle of
about 87 by 19.7 m at 27 m (way 36414868); the outline matches the satellite view and is kept here. Sources: that
outline; Esri satellite imagery (the old palace's light roofs and courts in the south-west half, the dark glazed roofs,
a long strip along Via Diaz and a wood-coloured box in the north-east half); Wikimedia Commons photographs of the
Piazza Venezia front and the long side (IT-TS-Trieste033, 034 and the 2026 views); the Atlante dell'architettura
contemporanea entry on Scarpa's work (roof of terraces at several levels, Brunner's court turned into a skylit atrium,
a wood-clad sixth-floor gallery lit from above, photographed on the roof).

Published: the outline (OSM), 27 m (OSM tag), the floors of Palazzo Brunner (galleries on the third to sixth floors).
Estimated: everything else. Palazzo Revoltella stands 19 m to its cornice and 20.5 m to its balustrade (three tall
floors and the frieze, against its five-storey neighbours) and runs about 43 m along the streets (its five-bay front is
the block's width, and the satellite view changes there); its inner court is filled at 9 m. Brunner and Basevi stand 24
m to Scarpa's terraces, a little lower along Via Diaz and at the Via San Giorgio end; the atrium skylight rises above
them, and the wood-clad gallery at 28.5 m. The split between Brunner and Basevi is not drawn: they read as one block
from outside.

`along` runs north-east along Via Cadorna from the corner on Piazza Venezia (the front is at along 0, Via San Giorgio
at along 87); `out` runs south-east, from Via Cadorna (out 0) to Via Diaz (out 19.7).
"""


def draw(h):
    s = h.site(47.3, 45.6469133, 13.7628294)
    part = h.part
    W = 19.7
    outline = [s.box(0, 86.9, 0, W)]
    p = []
    # Palazzo Revoltella: the front range on Piazza Venezia and the two long ranges, round an inner court.
    p.append(part(s.box(0, 14, 0, W), 0, 19.0))
    p.append(part(s.box(14, 43, 0, 6), 0, 19.0))
    p.append(part(s.box(14, 43, 13.5, W), 0, 19.0))
    p.append(part(s.box(14, 43, 6, 13.5), 0, 9.0))
    # Its balustrade above the cornice, round the three street fronts.
    p.append(part(s.box(0, 0.6, 0, W), 19.0, 20.5))
    p.append(part(s.box(0.6, 43, 0, 0.6), 19.0, 20.5))
    p.append(part(s.box(0.6, 43, W - 0.6, W), 19.0, 20.5))
    # Palazzo Brunner and Palazzo Basevi under Scarpa's roof: the main mass to the terraces, lower along Via Diaz.
    p.append(part(s.box(43, 80, 0, 14), 0, 24.0))
    p.append(part(s.box(80, 86.9, 0, 14), 0, 22.5))
    p.append(part(s.box(43, 86.9, 14, W), 0, 22.5))
    # The atrium's skylight over Brunner's old court.
    p.append(part(s.box(50, 68, 4, 12), 24.0, 25.5))
    # The wood-clad sixth-floor gallery on the roof, and the stair and lift head by Via Diaz.
    p.append(part(s.box(70, 80, 2.5, 13), 24.0, 28.5))
    p.append(part(s.box(77, 82, 14, 18.5), 22.5, 27.0))
    # Its mark: the Piazza Venezia front, statues on the balustrade, the three arched windows of the piano nobile.
    mark = ['.#..#.#..#.',
            '###########',
            '#.........#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#..#..#.#',
            '#.#.###.#.#',
            '###########']
    # Seen from Piazza Venezia, looking up the block with the Via Cadorna side in view.
    return {'o': outline, 'p': p, 'v': 35, 'g': mark}
