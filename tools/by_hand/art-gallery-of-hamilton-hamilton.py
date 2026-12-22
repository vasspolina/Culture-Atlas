"""Art Gallery of Hamilton, 123 King Street West, Hamilton, Ontario (Trevor Garwood-Jones, opened October 1977;
renewed 2003 to 2005 by KPMB Architects, Bruce Kuwabara, with a new skin of gold steel panels and frosted glass over
the old concrete, and a pavilion and the Irving Zucker Sculpture Garden on Commonwealth Square to the south).

The gallery fills the west end of the block between King Street West, Summers Lane and Main Street West; the
Convention Centre and FirstOntario Concert Hall fill the rest. OpenStreetMap maps the whole block as one multipolygon
(relation 15446423, tagged 123 King Street West, no height) and the gallery has no outline of its own there, so the
outline here is traced from the Esri World Imagery aerial (zoom 19), whose roof edges match that relation's west and
north sides to a metre or two. The OSM node "Art Gallery of Hamilton" and the record's pin both sit on the roof.

Sources: Wikipedia (dates, about 7,000 m2), KPMB's project page ("building around a building", gold panels), the Esri
aerial (plan), Wikimedia Commons "Art Gallery of Hamilton.JPG" and "Art Gallery of Hamilton (23583539318).jpg" (the
King Street front from the north-east: a frosted glass box at the east corner, on Summers Lane, over a glazed
entrance floor, a taller gold box, a dark grey shaft carrying the AGH sign on a mast, then a lower gold block with the
Convention Centre parking door at the west end, beside the surface car park). The mast shows on the aerial too. Published: nothing on heights. Estimated from the photographs (door and floor heights): glass box
13 m, gold box 16.5 m, grey shaft 18.5 m, west block 14.5 m, the gallery body behind about 12 m; the white roof strip
on the aerial (a lower skylit hall) 9 m; the pavilion on the square 6 m. The planned four-storey extension toward Main
Street is not built and not drawn.

Frame: h.site(107) at the north-west roof corner on King Street: `along` runs east-south-east along King Street,
`out` runs south-south-west into the block, in metres.
"""

LAT, LON = 43.257522, -79.872677

# (along0, along1, out0, out1), base, top
BOXES = [
    ((38, 51.8, 0, 28.5), 0, 13.0),  # frosted glass box at the corner of King Street and Summers Lane
    ((28, 38, 0, 16), 0, 16.5),      # gold box
    ((22, 28, 0, 14), 0, 18.5),      # dark grey shaft with the sign mast
    ((0, 22, 0, 14), 0, 14.5),       # west gold block over the parking door
    ((0, 20, 14, 65.5), 0, 12.0),    # west galleries (1977 body)
    ((20, 38, 14, 29), 0, 12.0),     # middle, behind the front boxes
    ((20, 25, 29, 65.5), 0, 12.0),   # strip west of the skylit hall
    ((25, 33, 29, 66.5), 0, 9.0),    # skylit hall (white roof on the aerial)
    ((33, 42.5, 29, 66.5), 0, 12.0), # east galleries along the garden court
]
PAVILION = (-1, 18.5, 67, 91)        # pavilion on Commonwealth Square, by the sculpture garden


def draw(h):
    s = h.site(107, LAT, LON)
    part = h.part
    p = [part(s.box(*b), base, top) for b, base, top in BOXES]
    p.append(part(s.box(*PAVILION), 0, 6.0))
    # The sign mast leaning from the grey shaft, drawn as a thin post.
    p.append(part(s.box(25, 26, 5, 6), 18.5, 24.0))
    o = [s.ring([(0, 0), (51.8, 0), (51.8, 28.5), (42.5, 28.5), (42.5, 66.5), (25, 66.5), (25, 65.5), (0, 65.5)]),
         s.box(*PAVILION)]
    # Its mark: the King Street front as seen from the north-east: the glass corner box on the left, the gold box,
    # the taller grey shaft with the sign mast, the lower west block on the right.
    mark = ['........#..',
            '.......#...',
            '.....##....',
            '...####....',
            '###########',
            '###########',
            '###########']
    # Seen from King Street to the north-east, looking south-west along the front, as the photographs are taken.
    return {'o': o, 'p': p, 'v': 215, 'g': mark}
