"""M+, 38 Museum Drive, West Kowloon Cultural District (Herzog & de Meuron with TFP Farrells and Arup; built 2015-2021,
opened 11 November 2021).

An inverted T. A broad gallery slab, the podium, is lifted over a smaller ground floor and cantilevers out on every
side. A thin slab tower stands across the podium's middle, with its long LED face turned south to Victoria Harbour.
Sources: OpenStreetMap, which maps the podium (way 1001704137, 106 by 127 m) and the tower (way 1001704136, 106 by
11 m) as plain outlines with no usable heights; the M+ audio description of the building; Construction+ Asia; the
Chinese Wikipedia article; Wikimedia Commons photographs "M+ in 2020.jpg" (from the harbour, south-southeast),
"M+, West Kowloon (Hong Kong).jpg" (the podium's corner and the tower's end from below) and "M+, West Kowloon
Cultural District (Hong Kong).jpg" (the cantilever and the ground floor from the east).
Published: the tower 66 m high, 110 m long and about 10 m deep; the podium 12 m thick, about 110 by 130 m; the LED
facade 65 by 110 m; the top 100 mPD, 94 m above the waterfront promenade and 88 m above the avenue. Estimated from
the photographs: the podium's underside at 11 m, the 1 m recessed band under the tower, how far the ground floor is
set back under the cantilever (about 8 m, more at the corners) and the small pavilions on the roof garden.
The footprints of the podium and the tower are OpenStreetMap's, and they agree with the published sizes.
`along` runs east along the harbour face, from the podium's west edge (0) to its east edge (105.8); `out` runs south
from the podium's north edge (0) to its harbour edge (126.7). The frame's origin is the podium's northwest corner.
"""


def draw(h):
    s = h.site(86.15, 22.301338, 114.158605)
    part = h.part
    A, O = 105.8, 126.7            # the podium: along by out
    t0, t1 = 55.3, 66.3            # the tower, from out to out, the full length of the podium
    p = []
    # The ground floor under the cantilever: a glazed hall set back about 8 m, and the concrete cores that reach up to
    # the soffit nearer the edge (the boxes seen at the corners from the promenade and from the east).
    p.append(part(s.ring([(12, 8), (A - 8, 8), (A - 8, O - 12), (A - 16, O - 8), (14, O - 8), (8, O - 16), (8, 14)]), 0, 11.0))
    p.append(part(s.box(5, 16, 20, 34), 0, 11.0))
    p.append(part(s.box(A - 14, A - 5, 30, 44), 0, 11.0))
    p.append(part(s.box(20, 34, O - 12, O - 5), 0, 11.0))
    p.append(part(s.box(A - 30, A - 18, O - 12, O - 5), 0, 11.0))
    # The podium: the galleries, 12 m thick, clad in vertical green fins that stand a little above its roof.
    p.append(part(s.box(0, A, 0, O), 11.0, 23.0))
    p.append(part(s.box(0, A, 0, 1.2), 23.0, 24.0))
    p.append(part(s.box(0, A, O - 1.2, O), 23.0, 24.0))
    p.append(part(s.box(0, 1.2, 1.2, O - 1.2), 23.0, 24.0))
    p.append(part(s.box(A - 1.2, A, 1.2, O - 1.2), 23.0, 24.0))
    # The roof garden's small pavilions and stair heads, either side of the tower.
    p.append(part(s.box(30, 44, 36, 46), 23.0, 27.0))
    p.append(part(s.box(62, 74, 80, 90), 23.0, 26.5))
    # The recessed band the tower stands on, then the tower: 66 m of slatted slab, its broad face to the harbour.
    p.append(part(s.box(1.5, A - 1.5, t0 + 1.0, t1 - 1.0), 23.0, 24.0))
    p.append(part(s.box(0, A, t0, t1), 24.0, 90.0))
    # A low plant screen on the tower's roof.
    p.append(part(s.box(30, 76, t0 + 2.5, t1 - 2.5), 90.0, 92.0))
    o = [s.at(0, 0), s.at(0, O), s.at(A, O), s.at(A, 0)]
    # Its mark: the harbour view, the tall screen over the dark band of the podium on its set-back ground floor.
    mark = ['..#######..',
            '..#######..',
            '..#######..',
            '..#######..',
            '..#######..',
            '..#######..',
            '...........',
            '###########',
            '###########',
            '..#######..']
    # Seen from the harbour, as from Central: the camera looks north-northwest at the LED face.
    return {'o': [o + [o[0]]], 'p': p, 'v': 340, 'g': mark}
