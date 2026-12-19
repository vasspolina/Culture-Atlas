"""Guangdong Museum, 2 Zhujiang East Road, Zhujiang New Town, Guangzhou (Rocco Design Architects, Rocco Yim; built
December 2004 to 2010, opened May 2010).

The museum is one dark square box, the "lacquer box" of the design, lifted off the ground and carved on every face with
recesses lined in red. Under it a set-back glazed hall and a low podium sit in the undulating landscape deck that runs
west to the central axis of Zhujiang New Town and the Guangzhou Opera House; the main entrance and the projecting white
box with the museum's name face that way, west. The roof is flat, with a square glazed atrium in the middle.

Sources: the two sections and the site plan published by the architects on ArchDaily (project 127122), the photograph
of the west front there (the entrance and the name box, the slopes of the deck either side), and the architects' aerial
rendering of the roof. OpenStreetMap outlines the box (way 240896442, "Guangdong Museum", wikidata Q5613644) as a near
square of 112 by 114 m, which is the box's width in the sections, and that ring is the outline here.

Published: five storeys; the roof at 45.25 m (SkyscraperPage, from the Guangdong Province architectural institute).
Measured from the sections, scaled by the 112 m width: the box's underside at about 11.5 m, the podium roof at about
6 m, the central hall under the box about 58 m square. Estimated from the photograph of the west front: the notches in
the top edge about 4 m wide and 6.75 m deep (the top band of the facade), the name box 14 m wide, from 19.5 to 31.5 m,
standing 4 m proud; the notches on the other three faces are placed as the rendering shows them, not measured.

`along` runs north up the west front (bearing 0.9, the line of the mapped west and east sides); `out` runs east, away
from the entrance. The origin is the middle of the box; the west front is at out = -56, the east side at out = 56, the
south side at along = -57, the north side at along = 57. The pin stands on the box, 28 m east of its middle.
"""

# OpenStreetMap's outline of the box, [lon, lat]
RING = [[113.3208811, 23.1179329], [113.3208698, 23.1175495], [113.3208648, 23.1174371], [113.3208669, 23.1173638],
        [113.3208637, 23.1169103], [113.3219521, 23.1168969], [113.3219819, 23.117925]]


def draw(h):
    clon = sum(p[0] for p in RING) / len(RING)
    clat = sum(p[1] for p in RING) / len(RING)
    s = h.site(0.9, clat, clon)
    part = h.part
    A0, A1, O0, O1 = -57.0, 57.0, -56.0, 56.0      # the box
    UNDER, BAND, TOP = 11.5, 38.5, 45.25            # underside, foot of the top band, roof
    SKIN = 3.0                                      # depth of the carved facade
    p = []

    # The podium under the box, 6 m, set in from the box's edge; on the west it is cut open for the entrance.
    p.append(part(s.box(A0 + 4, A1 - 4, O0 + 18, O1 - 4), 0, 6.0))
    p.append(part(s.box(A0 + 4, -15, O0 + 4, O0 + 18), 0, 6.0))
    p.append(part(s.box(15, A1 - 4, O0 + 4, O0 + 18), 0, 6.0))
    # The hall under the box, glazed, from the entrance up to the box's underside.
    p.append(part(s.box(-29, 29, O0 + 10, 29), 0, UNDER))

    # The box: its body to the foot of the top band, and the roof inside the carved skin.
    p.append(part(s.box(A0, A1, O0, O1), UNDER, BAND))
    p.append(part(s.box(A0 + SKIN, A1 - SKIN, O0 + SKIN, O1 - SKIN), BAND, TOP))

    # The top band of the skin, broken by notches 4 m wide on each face.
    def band(fixed0, fixed1, lo, hi, notches, along_side):
        cuts = sorted(notches)
        edges = [lo] + [x for c in cuts for x in (c - 2.0, c + 2.0)] + [hi]
        for a, b in zip(edges[0::2], edges[1::2]):
            if along_side:
                p.append(part(s.box(a, b, fixed0, fixed1), BAND, TOP))
            else:
                p.append(part(s.box(fixed0, fixed1, a, b), BAND, TOP))

    band(O0, O0 + SKIN, A0, A1, (-46, -22, 9, 31), True)            # west, the entrance front
    band(O1 - SKIN, O1, A0, A1, (-38, -5, 24, 44), True)            # east
    band(A0, A0 + SKIN, O0 + SKIN, O1 - SKIN, (-30, 4, 36), False)  # south
    band(A1 - SKIN, A1, O0 + SKIN, O1 - SKIN, (-41, -12, 20), False)  # north

    # The white box with the museum's name, standing out of the west front left of the entrance.
    p.append(part(s.box(-7, 7, O0 - 4, O0 + 1), 19.5, 31.5))

    o = [[round(x, 6), round(y, 6)] for x, y in RING]
    # Its mark: the west front, the carved box with its notched top, lifted over the hall and the slopes of the deck.
    mark = ['##.####.###',
            '###########',
            '#.####..###',
            '#.##.##.#.#',
            '####.####.#',
            '###########',
            '###########',
            '...........',
            '..#######..',
            '.###...###.',
            '####...####']
    # The camera looks east at the west front and its entrance.
    return {'o': [o + [o[0]]], 'p': p, 'v': 90, 'g': mark}
