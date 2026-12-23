"""Parrish Art Museum, 279 Montauk Highway, Water Mill, New York (Herzog & de Meuron, opened 10 November 2012).

One long single-storey building under twin pitched roofs of white corrugated metal: two parallel gallery bars, each with
its own gable, meet over a central spine that runs the whole length. The roofs reach well past the concrete walls on
the long sides, making deep porches. At the west end they run on past the walls over an open terrace, carried on white
posts and timber.

Sources: OpenStreetMap way 353079604 "Parrish Art Museum" (architect tag Herzog & de Meuron, one level, no heights). It
is a clean 188 x 31 m rectangle at bearing 77, so the roof's edge is taken from it. Published (parrishart.org,
Architecture page): 615 ft long, 95 ft wide, 32 ft high, footprint 34,400 sq ft, terrace at the south-west end.
Archeyes gives 613 ft and a twin-gabled roof. Photographs seen: Wikimedia Commons "Parrish Art Museum.jpg" (the
west-end terrace under both gables, seen from the south-west) and "Parrish Art Museum, Building Elevation.jpg" (the
long side, a low concrete wall under the overhang, skylights in the roof). Estimated: the eave height (about 3.2 m,
from people under the terrace), the walls' inset under the porches (about 2.5 m), how far the terrace runs before the
walls begin (about 18 m), and where the posts stand. The ridge is the published 32 ft (9.75 m).

Frame: h.site(77.4) at the outline's south-west corner: `along` runs east-north-east down the length, `out` runs
south-south-east, so the building lies at out 0 (south edge) to -31 (north edge), in metres.
"""

LAT, LON = 40.9043538, -72.3666374
LONG = 188.5           # mapped length, roof edge to roof edge
W = 31.0               # mapped width, roof edge to roof edge
RIDGE = 9.75           # 32 ft, published
EAVE = 3.2             # estimated
FASCIA = 0.45          # the roof's edge, a thin band under the slope
INSET = 2.5            # walls set back under the long overhangs
TERRACE = 18.0         # open terrace under the roofs at the west end
EAST_GAP = 2.0         # the walls stop just short of the east roof edge


def draw(h):
    s = h.site(77.4, LAT, LON)
    part = h.part
    p = []
    half = W / 2
    # The enclosed galleries: low concrete walls under the roofs, open terrace to the west.
    p.append(part(s.box(TERRACE, LONG - EAST_GAP, -(W - INSET), -INSET), 0, EAVE - FASCIA))
    # Twin gabled roofs, each over one bar, meeting at the spine.
    for o0, o1 in ((-half, 0.0), (-W, -half)):
        p.append(part(s.box(0, LONG, o0, o1), EAVE - FASCIA, RIDGE, RIDGE - EAVE, 'gabled'))
    # White posts carrying the roofs over the terrace and along the porches at the west end.
    for a in (0.6, 9.0, 17.0):
        for o in (-0.6, -half, -W + 0.6):
            p.append(part(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 0, EAVE - FASCIA))
    o = [s.box(0, LONG, -W, 0)]
    # Its mark: the twin gables end-on over the open terrace, as from the west.
    mark = ['..#.....#..',
            '.###...###.',
            '#####.#####',
            '###########',
            '#.........#',
            '#....#....#',
            '#....#....#']
    # Seen from the south-west, looking north-east at the terrace end and the long south porch.
    return {'o': o, 'p': p, 'v': 45, 'g': mark}
