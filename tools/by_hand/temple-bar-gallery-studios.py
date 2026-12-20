"""Temple Bar Gallery + Studios, 5-9 Temple Bar, Dublin (McCullough Mulvin Architects, rebuilt from a former shirt
factory and finished in October 1994; Garrett Phelan's roof arch "Our Union Only in Truth", 2013).

A white rendered block on the north-east corner of Temple Bar and Fownes Street Lower: three storeys along Temple Bar,
with big glazed bays to the studios, and at the corner a taller box, framed in dark steel with corner windows and
capped by an overhanging slab. A curved roof light rises over the Temple Bar wing behind its parapet, and Phelan's
circular arch stands on the roof. Sources: the English Wikipedia article (address, architects, dates, the arch),
OpenStreetMap (the gallery node 626129705 at 5-9 Temple Bar, the street lines of Temple Bar and Fownes Street Lower,
the neighbours 325216519 to the west and 1224826047, 41 Wellington Quay, to the north), and the Wikimedia Commons
photograph "Temple Bar Gallery and Studios.jpg", taken from the corner to the south-east. OpenStreetMap maps no
outline of its own (the building is inside the block outline 441055583 with the quay shops), so the outline here is
drawn from the street fronts and the neighbours: 25 m along Temple Bar, 21 m along Fownes Street Lower; the depth of
the western part, 14 m, is an estimate. No heights are published; all are estimates from the photograph by storey
counts: parapet 12 m, the corner box 15.6 m with its slab to 16.2 m, the roof light 14.5 m, the arch top about 19.5 m.

`along` runs east along the Temple Bar front from the building's south-west corner (bearing about 85 degrees); `back`
runs north from that front, into the block.
"""
import math


def draw(h):
    s = h.site(90)                       # along = east, out = south; positions below are metres east/north of the pin
    part = h.part
    sw = (6.8, -17.4)                    # south-west corner, on Temple Bar, against the neighbour 325216519
    d = (25.1 / 25.2, 2.2 / 25.2)        # the Temple Bar front's direction
    nrm = (-d[1], d[0])                  # into the block, northward

    def ring(pts):
        en = [(sw[0] + a * d[0] + b * nrm[0], sw[1] + a * d[1] + b * nrm[1]) for a, b in pts]
        return s.ring([(e, -n) for e, n in en])

    def box(a0, a1, b0, b1):
        return ring([(a0, b0), (a1, b0), (a1, b1), (a0, b1)])

    outline = [(0, 0), (25.2, 0), (25.4, 21.0), (19.5, 20.3), (19.5, 14.0), (-0.6, 14.0), (-0.4, 10.0)]
    p = []
    # The three-storey block over the whole site, to its parapet.
    p.append(part(ring(outline), 0, 12.0))
    # The corner box at Temple Bar and Fownes Street Lower, one storey higher, and its overhanging cap.
    p.append(part(box(15.0, 25.3, 0.0, 12.0), 12.0, 15.6))
    p.append(part(box(14.6, 25.9, -0.6, 12.4), 15.6, 16.2))
    # The curved roof light over the Temple Bar wing, behind the parapet.
    p.append(part(box(2.0, 13.0, 3.0, 12.0), 12.0, 14.5, 2.5, 'round'))
    # Garrett Phelan's arch on the corner box (2013): a thin round-topped frame.
    p.append(part(box(18.0, 22.0, 7.0, 7.3), 16.2, 19.4, 2.0, 'round'))

    mark = ['.......###.',
            '......#...#',
            '....#######',
            '....#.#.#.#',
            '###.#.#.#.#',
            '#.#.#######',
            '#.#.#.....#',
            '###########',
            '#..#..#...#',
            '#..#..#...#']
    # Seen from the corner to the south-south-east, as in the photograph: the camera looks north-north-west.
    return {'o': [ring(outline)], 'p': p, 'v': 330, 'g': mark}
