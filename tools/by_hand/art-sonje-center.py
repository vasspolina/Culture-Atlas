"""Art Sonje Center, 87 Yulgok-ro 3-gil, Sogyeok-dong, Bukchon, Seoul (Kim Jong-sung, opened 1998).

A granite-clad gallery building on a street corner, known for its curved front: a quarter drum of stone with a row of
small square windows under the cornice, wrapping the north-east corner, and the entrance on the east side under a glass
canopy, beside a glazed stair tower. Behind it, to the south, the hanok garden; a garden on the roof.

Sources: OpenStreetMap way 610146665 (named, wikidata Q4801558, four levels, no height), Wikimedia Commons
"ArtSonje_Center_November_2015.jpg" (the east entrance and the drum), the centre's own photograph of the flat west
wall, Esri World Imagery (the quarter-circle roof, a lighter band along the west side and the south side, the roof
garden inside), and the centre's facilities page (three floors and a basement; galleries on the second and third
floors, 456 and 466 m2, 3.9 m clear height). The outline is the mapped one; its curved side fits a circle of
radius 23.5 m about (along 4, out -7), drawn here as a smooth arc. Estimated: the drum's cornice at 17.5 m (from the
door height in the photograph and three high gallery floors over a tall ground floor), the main roof behind its
parapet at 16.5 m, the raised west and south bands at 17.8 m, the glass stair tower at 16 m.

`along` runs east (bearing 96) along the south wall from its west corner; `out` runs south, so the building lies at
out = 0 (south wall, on the garden) to out = -30 (north), the street front at along = 27.3. The pin is on the building.
"""


def draw(h):
    s = h.site(96, 37.5793734, 126.9817068)
    part = h.part
    ca, co, r = 4.0, -7.0, 23.5         # the drum's centre and radius
    import math
    arc = [(ca + r * math.cos(math.radians(-d)), co + r * math.sin(math.radians(-d))) for d in range(0, 91, 6)]
    outline = s.ring([(0, 0), (18.7, 0.1), (18.7, -1.1), (27.3, -1.5)] + [(27.5, -7.0)] + arc[1:] + [(4.0, -28.7), (-0.5, -28.5)])
    inner = [(ca + (r - 1.2) * math.cos(math.radians(-d)), co + (r - 1.2) * math.sin(math.radians(-d))) for d in range(0, 91, 6)]
    p = []
    # The whole block to the main roof.
    p.append(part(outline, 0, 16.5))
    # The stone drum's parapet, a band 1.2 m deep round the curve, to the cornice.
    band = s.ring(arc + list(reversed(inner)))
    p.append(part(band, 16.5, 17.5))
    # The raised bands seen on the roof: along the west wall and along the south wall (plant and stair heads).
    p.append(part(s.box(-0.3, 6.0, -28.5, 0), 16.5, 17.8))
    p.append(part(s.box(0, 18.7, -6.0, 0), 16.5, 17.8))
    # The glazed stair tower beside the entrance, at the south-east corner, a little lower.
    p.append(part(s.box(18.7, 27.3, -6.9, -1.2), 0, 16.0))
    # The glass canopy over the entrance, on the east side where the drum begins.
    p.append(part(s.box(27.3, 29.3, -12.0, -7.0), 4.2, 4.6))
    mark = [
        '...........',
        '.##.#####..',
        '.##.######.',
        '.##.#.#.##.',
        '.##.######.',
        '.##.######.',
        '.##.##.###.',
        '.##.######.',
        '.##.##.###.',
        '.##.######.',
        '...........',
    ]
    return {'o': [outline], 'p': p, 'v': 275, 'g': mark}
