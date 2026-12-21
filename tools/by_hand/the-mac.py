"""The MAC (Metropolitan Arts Centre), 10 Exchange Street West, St Anne's Square, Belfast (Hackett Hall McKnight,
competition won 2007, built 2009 to 2012, opened 19 April 2012).

A wedge-shaped site between Exchange Street West (the long straight north-west side) and St Anne's Square. Two brick
blocks of in-situ concrete stand either side of a long, narrow, top-lit atrium: the regular north-east block holds the
350-seat theatre with galleries and two dance studios stacked above it; the irregular south-west block, turned off the
street line, holds the 120-seat studio theatre, Gallery Two and a plant floor. Where the site's corner meets the square
stands the basalt-clad tower, topped by a glass lantern.

Sources: OpenStreetMap way 182844121 "The MAC" (no heights), whose outline matches the Esri World Imagery aerial and
the architects' plans to 1 to 3 m, and is kept as the outline; the architects' ground to sixth floor plans
(Archiseek), which give the block, atrium and tower layout (scaled here so the street front is OSM's 66.5 m);
Dezeen's photographs by Christian Richters (the tower and lantern from the square; the tower from the lane); Wikipedia.
Published: the atrium rises through seven storeys; the tower is seven storeys of basalt capped by a three-storey
glass lantern (AJ Buildings Library). Plans show seven floors (ground to sixth) in the north-east block and the tower.
Estimated: every height in metres (blocks 29 m, atrium roof 27 m, podium 10 m, basalt tower 33 m, lantern to 45 m),
from storey counts and the photographs; the lantern's footprint, drawn as the tower's shrunk by a fifth.

Frame: h.site(29.4) at the south-west tip of the outline on Exchange Street West: `along` runs north-east along the
street front, `out` runs south-east into the building, toward the square, in metres.
"""

LAT, LON = 54.6033226, -5.9278886
S = 14.2  # plan pixels per metre (street front 945 px = 66.5 m)


def pl(x, y):
    """A point on the architects' plans (street at the bottom, y = 460; south-west tip at x = 975) in the frame."""
    return ((975 - x) / S, (460 - y) / S)


def draw(h):
    s = h.site(29.4, LAT, LON)
    part = h.part
    tower_pt = (37.9, 28.0)    # the tower's point on the square, from OSM
    outline = s.ring([(0.0, 0.0), (66.5, 0.0), (66.2, 23.5), (46.0, 23.5), tower_pt, (21.9, 18.7), (0.3, 6.2)])
    p = []
    # The glazed ground and first floors under everything: foyers, café, the entrance from the square.
    p.append(part(outline, 0, 10))
    # North-east brick block: the 350-seat theatre, Gallery Three, dance studios on the sixth floor.
    ne =[(66.5, 0.0), pl(510, 460), pl(510, 125), (66.2, 23.5)]
    p.append(part(s.ring(ne), 0, 29))
    # The atrium between the blocks and the foyer along the street front, under rooflights.
    atrium = [pl(510, 460), (0.0, 0.0), (0.3, 6.2), pl(805, 410), pl(555, 320), pl(655, 148), pl(510, 148)]
    p.append(part(s.ring(atrium), 0, 27))
    # South-west brick block, turned off the street: studio theatre, Gallery Two, plant on top.
    sw = [pl(555, 320), pl(655, 148), (1.5, 7.0), pl(805, 410)]
    p.append(part(s.ring(sw), 0, 29))
    # The basalt tower on the square, and its glass lantern.
    tower = [pl(370, 140), tower_pt, pl(545, 80), pl(540, 145)]
    p.append(part(s.ring(tower), 0, 33))
    ca = sum(a for a, _ in tower) / 4
    co = sum(o for _, o in tower) / 4
    lantern = [(ca + (a - ca) * 0.8, co + (o - co) * 0.8) for a, o in tower]
    p.append(part(s.ring(lantern), 33, 45))
    # Its mark: the stone tower and lantern rising over the brick blocks.
    mark = ['....###....',
            '....###....',
            '....###....',
            '...#####...',
            '...#####...',
            '##.#####.##',
            '###########',
            '###########',
            '###########']
    # Seen from St Anne's Square, looking north-west at the tower.
    return {'o': [outline], 'p': p, 'v': 300, 'g': mark}
