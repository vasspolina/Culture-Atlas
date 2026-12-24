"""Black Gold Museum, Riyadh: the former Research Library of KAPSARC (Zaha Hadid Architects, completed 2017; turned into
the museum by DaeWha Kang Design, opened April 2026).

KAPSARC's Research and Office Complex is five buildings under one honeycomb of faceted cells round a canopied courtyard;
OpenStreetMap maps all of it as one outline. The museum holds one of the five, the Research Library (e-architect,
e-flux, Gulf Construction: "former research library"; 6,800 m2 over four levels on a 5,585 m2 site). Which cells are the
library: in ZHA's site plan (ArchDaily) LIBRARY is the wing between the courtyard's two western arms; the museum's
published photographs (e-architect, List magazine) show its long cantilevered facade behind a stepped plaza with palms,
the courtyard canopy on its left. On Esri satellite imagery that plaza and its steps lie north of the north-western
cluster, between the arm that runs north-west from the courtyard and the one that runs west. The five cells of that
cluster, traced from the imagery, cover about 6,000 m2, close to the published site area.

Published: GFA, site area, four levels. Estimated from the photographs: the outer walls and cantilevered roof edge at
about 10 m, the glazed ground floor set back under the north overhang, and each cell's roof rising to a faceted peak of
16 to 20 m (the north-facing clerestories are the dark slots on the satellite image). Positions are in metres east and
north of the record's pin, which sits in the middle of the courtyard, about 110 m south-east of the library.
`along` runs north and `out` runs east (a frame at bearing 0 on the pin).

The frame stays at the record's former pin (24.8752459, 46.7220524), which the offsets below are measured from; the pin
itself now sits on the building.
"""


def draw(h):
    s = h.site(0, 24.8752459, 46.7220524)
    part = h.part

    def P(e, n):
        return (n, e)

    def ring(pts):
        return s.ring([P(e, n) for e, n in pts])

    def shrink(pts, f, de=0.0, dn=0.0):
        ce = sum(e for e, n in pts) / len(pts) + de
        cn = sum(n for e, n in pts) / len(pts) + dn
        return [(ce + (e - ce) * f, cn + (n - cn) * f) for e, n in pts]

    # The five cells, east and north of the pin, as the satellite image shows them.
    A = [(-117.0, 88.4), (-60.3, 82.3), (-56.2, 63.4), (-83.2, 58.0), (-110.3, 70.1)]       # north cell, the facade on the plaza
    B = [(-142.0, 64.7), (-110.3, 70.1), (-83.2, 58.0), (-86.0, 43.8), (-108.2, 37.7), (-140.0, 48.5)]
    C = [(-83.2, 58.0), (-56.2, 63.4), (-40.0, 56.0), (-36.0, 39.7), (-56.2, 30.3), (-74.5, 33.6), (-86.0, 43.8)]
    D = [(-168.4, 39.7), (-140.0, 48.5), (-108.2, 37.7), (-109.6, 20.1), (-144.0, 20.8), (-164.3, 24.9)]
    E = [(-108.2, 37.7), (-86.0, 43.8), (-74.5, 33.6), (-56.2, 30.3), (-60.3, 20.8), (-88.6, 16.1), (-109.6, 20.1)]

    p = []
    # The north cell: the glazed ground floor set back about 4 m under the overhang, the perforated wall and roof edge above.
    A_ground = [(-114.0, 84.6), (-61.0, 78.9), (-56.2, 63.4), (-83.2, 58.0), (-110.3, 70.1)]
    p.append(part(ring(A_ground), 0, 4.5))
    p.append(part(ring(A), 4.5, 10.5))
    # The other four cells: perforated walls to the roof edge.
    for c, eave in ((B, 10.0), (C, 9.5), (D, 9.5), (E, 9.0)):
        p.append(part(ring(c), 0, eave))
    # The roofs: each cell rises to a faceted crystal, its peak pushed toward the north-facing clerestory.
    for c, eave, peak, f, dn in ((A, 10.5, 19.0, 0.78, 3.0), (B, 10.0, 20.0, 0.78, 3.0), (C, 9.5, 17.0, 0.72, 2.0),
                                 (D, 9.5, 18.0, 0.78, 3.0), (E, 9.0, 16.0, 0.70, 2.0)):
        p.append(part(ring(shrink(c, f, 0.0, dn)), eave, peak, round(peak - eave - 1.5, 1), 'pyramidal'))
    # A low step round each peak where the clerestory band sits.
    for c, eave in ((A, 10.5), (B, 10.0), (D, 9.5)):
        p.append(part(ring(shrink(c, 0.9, 0.0, 1.0)), eave, eave + 1.2))

    outline = [(-117.0, 88.4), (-60.3, 82.3), (-56.2, 63.4), (-40.0, 56.0), (-36.0, 39.7), (-56.2, 30.3), (-60.3, 20.8),
               (-88.6, 16.1), (-109.6, 20.1), (-144.0, 20.8), (-164.3, 24.9), (-168.4, 39.7), (-140.0, 48.5),
               (-142.0, 64.7), (-110.3, 70.1)]
    o = ring(outline)
    # Its mark: the long cantilevered front with the perforated wall below and the crystal roofs rising behind.
    mark = ['.....#.....',
            '....###.#..',
            '..#######..',
            '.##########',
            '###########',
            '###########',
            '.#.##.#.###',
            '.##.#.##.##',
            '.#########.']
    # Seen from the stepped plaza to the north-north-west, as in the museum's photographs.
    return {'o': [o], 'p': p, 'v': 165, 'g': mark}
