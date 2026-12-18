"""Museum aan de Stroom (MAS), Hanzestedenplaats, Antwerp (Neutelings Riedijk Architecten, 2006 to 2011).

OpenStreetMap outlines the tower as one square, about 39 m a side, at one height (62.7 m), so it stood as a plain block.
The building is a stack of storey-high boxes clad in red Indian sandstone, each turned a quarter turn from the one below,
so that the wavy glass walls of the walking boulevard between them climb the tower in a spiral. Sources: the Wikipedia
articles (60 m tall; 1,350 m2 footprint), the contractor's account (ten floors, each about 6 m and turned 90 degrees
from the next), and two Wikimedia Commons views: "MAS Antwerpen 2016-05 --1.jpg" (from across the dock, two faces)
and "Museum Aan de Stroom Maurice van Bruggen.JPG" (from the square). Published: the height, ten floors of about 6 m,
the quarter turn. Estimated: each box about 25 m deep and the full 39 m long, the glass set back 2.5 m behind the
stone, the turn running clockwise as it climbs, a stone plinth on the south side of the ground floor, and a glass
railing round the roof terrace to the mapped 62.7 m. `along` runs east along the south face; `out` runs south from the
tower's middle, so the north face is at out = -19.4 and the south face at out = 19.4.
"""


def draw(h):
    s = h.site(87.9, 51.228936, 4.404732)
    part = h.part
    H, D = 19.4, 25.0            # half the side; a box's depth
    p = []
    # The glass: the boulevard's wavy curtain wall, set back behind the stone, the full height of the tower.
    p.append(part(s.box(-H + 2.5, H - 2.5, -H + 2.5, H - 2.5), 0, 60.0))
    # The ground floor: a stone plinth along the south side, the entrance hall glazed behind it.
    p.append(part(s.box(-H, H, H - 16, H), 0, 6.0))
    # Nine boxes, each a storey high and turned a quarter turn from the one below: against the north, east, south and
    # west faces in turn, so each face shows stone, then half stone, then glass, then half stone again.
    against = {
        'n': (-H, H, -H, -H + D),
        'e': (H - D, H, -H, H),
        's': (-H, H, H - D, H),
        'w': (-H, -H + D, -H, H),
    }
    for k in range(1, 10):
        a0, a1, o0, o1 = against['nesw'[(k - 1) % 4]]
        p.append(part(s.box(a0, a1, o0, o1), 6.0 * k, 6.0 * k + 6.0))
    # The roof terrace's glass railing, at the edge of the square.
    t = 0.4
    for a0, a1, o0, o1 in ((-H, H, -H, -H + t), (-H, H, H - t, H), (-H, -H + t, -H, H), (H - t, H, -H, H)):
        p.append(part(s.box(a0, a1, o0, o1), 60.0, 62.7))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[4.4044668, 51.2287549], [4.4050202, 51.2287677], [4.4050001, 51.2291185], [4.4049315, 51.2291166],
         [4.4044413, 51.229103], [4.4044668, 51.2287549]]
    # Its mark on the map: the stack of stone boxes, each shifted from the one below, glass between.
    mark = ['...#######.',
            '.########..',
            '.#.....##..',
            '.########..',
            '...########',
            '...#.....##',
            '#########..',
            '#########..',
            '#.......#..',
            '###########',
            '###########']
    # Seen across the Willemdok from the north-north-east, as in the photographs: the camera looks south-south-west.
    return {'o': [o], 'p': p, 'v': 200, 'g': mark}
