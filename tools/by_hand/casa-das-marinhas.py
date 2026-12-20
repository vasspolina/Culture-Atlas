"""Casa das Marinhas, Rua 24 de Junho, Marinhas, Esposende (Alfredo Viana de Lima, 1954-57; now the Casa Museu Viana de Lima).

OpenStreetMap maps only the walled lot (way 240850389, "Casa Museu Viana de Lima"), no building. The house was placed
from satellite imagery, where its grey flat roof shows through the trees about 6 to 11 m north-north-east of the pin,
and drawn from photographs: the west front (Iconic Houses, "Casa-das-Marinhas.jpg"), the cylinder from the south-west
and from the east (Wikimedia Commons, "Casa das marinhas em esposende.jpg" and "Casa das marinhas.jpg"), and the
municipal description: two storeys, a double-height living room glazed to the sea (west), the roof slab and the granite
north wall carried past the glass as a frame, the north wall carried on east as a shelter for an outdoor corner, and a
white cylinder, the rebuilt ruin of an old mill, as the entrance and stair, topped by a low glazed skylight.
No dimensions are published; all are estimates from the photographs (storeys about 3 m, the block about 11 by 7.5 m,
the cylinder about 5.6 m across and a little taller than the block). `along` runs north-north-west (bearing 338) along
the west front, parallel to the road and the lot; `out` runs east-north-east, away from the front, which is at out = 3.
"""


def draw(h):
    s = h.site(338)
    part = h.part
    p = []
    # The main block: two storeys behind the glass, under a thin roof slab that runs forward over the west terrace.
    p.append(part(s.box(1.0, 11.6, 3.0, 10.5), 0, 6.2))
    p.append(part(s.box(0.6, 12.4, 1.8, 10.8), 6.2, 6.7))
    # The granite north wall, carried past the west front and on east as the shelter of the outdoor dining corner.
    p.append(part(s.box(11.6, 12.4, 1.8, 10.5), 0, 6.2))
    p.append(part(s.box(11.6, 12.4, 10.5, 15.0), 0, 3.0))
    # The granite pier at the south-west corner of the frame.
    p.append(part(s.box(0.6, 1.4, 1.8, 3.0), 0, 6.2))
    # A low single-storey wing behind the north wall.
    p.append(part(s.box(12.4, 15.5, 3.5, 9.0), 0, 2.8))
    # The cylinder: the old mill, white, with its stone cornice and the low glazed pyramid on top.
    ca, co = -1.6, 7.6
    p.append(part(s.circle(ca, co, 2.8), 0, 6.6))
    p.append(part(s.circle(ca, co, 3.0), 6.6, 7.0))
    p.append(part(s.box(ca - 1.6, ca + 1.6, co - 1.6, co + 1.6), 7.0, 7.7, 0.7, 'pyramidal'))
    # The granite base walls and concrete hoods around the cylinder's foot on its east side.
    p.append(part(s.box(-4.6, -0.6, 9.6, 11.4), 0, 2.9))
    o = s.box(-4.6, 15.5, 1.8, 15.0)
    # Its mark: the west front, the two-storey frame with the cylinder beside it.
    mark = ['...........',
            '#######.###',
            '#.....#####',
            '#.....##..#',
            '#.....##..#',
            '#######...#',
            '#.....#...#',
            '#.....#...#',
            '###########']
    # Seen from the garden on the west, as in the photographs: the camera looks east-north-east at the glazed front.
    return {'o': [o], 'p': p, 'v': 68, 'g': mark}
