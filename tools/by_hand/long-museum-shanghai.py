"""Long Museum Pudong (龙美术馆 浦东馆), No. 210, Lane 2255, Luoshan Road, Pudong, Shanghai (conversion by Zhong Song,
opened 18 December 2012).

The record's pin stands on the Pudong branch, not on the West Bund branch (Atelier Deshaus, 2014, by the Xuhui
riverside about 12 km to the south-west), so the Pudong building is drawn. It is a former commercial building of the
Tomson villa estate, refitted as a museum: a near-square block with light granite walls, three gallery floors above
ground and one below, lit through a large glass roof over a central hall.

Sources: OpenStreetMap way 506740637 "龙美术馆（浦东馆）" (wikidata Q18712414), a four-cornered outline of about
62 by 54 m with no heights, which matches the block on the Esri World Imagery aerial (zoom 18 and 19) to a few metres.
The aerial shows a dark flat roof with a square glass skylight of about 32 m in its middle and south, a lighter
raised block at the north-east corner, rooftop plant to the north, and the pale granite south and east walls in
oblique view. No photograph of the Pudong building could be found (the Wikimedia Commons category holds only West Bund
views). Published: floor area about 10,000 m2 (some reports 12,000 m2), basement plus three floors, granite cladding
(Sotheby's, The Art Newspaper, Jing Daily, travel guides). Estimated: every height. The main block is drawn 20 m (three
tall gallery floors), the north-east core 24 m, the skylight 1.5 m above the roof; the skylight and core positions are
measured off the aerial.

Frame: h.site(79.1) at the outline's north-west corner: `along` runs east-north-east along the north side, `out` runs
south-south-east, square to it, in metres.
"""

NW = (31.2183136, 121.5693507)
# OpenStreetMap way 506740637, [lon, lat], north-west corner first.
RING = [[121.5693507, 31.2183136], [121.5699849, 31.2184179], [121.5700926, 31.2179468],
        [121.5694544, 31.2178338], [121.5693507, 31.2183136]]
TOP = 20.0


def draw(h):
    s = h.site(79.1, *NW)
    part = h.part
    p = [part(RING, 0, TOP)]
    # The glass roof over the central hall, measured off the aerial.
    p.append(part(s.box(13, 45, 19, 50), TOP, TOP + 1.5))
    # The raised block at the north-east corner (stairs, lifts, plant).
    p.append(part(s.box(46, 60, 1, 17), TOP, 24.0))
    # Rooftop plant along the north side.
    p.append(part(s.box(4, 40, 3, 12), TOP, TOP + 1.8))
    # Its mark: a plain granite block with a glass roof rising from its middle.
    mark = ['...........',
            '...#####.##',
            '..#######.#',
            '###########',
            '#.........#',
            '#.###.###.#',
            '#.........#',
            '#.###.###.#',
            '#.........#',
            '###########']
    # Seen from the road junction to the south-east, looking north-north-west at the south and east walls.
    return {'o': [RING], 'p': p, 'v': 335, 'g': mark}
