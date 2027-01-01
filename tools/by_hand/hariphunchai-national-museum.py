"""Hariphunchai National Museum, Inthayongyot Road, Lamphun, across the road from Wat Phra That Hariphunchai (opened 1979).

Three flat-topped modern blocks round a forecourt with a pond, open to the road on the east: a long two-storey range on the
south, along the side street, its upper floor carrying the museum's name and skirted with sloping bands of clay tiles; its
east end stands on posts as the entrance canopy; a low one-storey block at the back of the forecourt; and a taller hall on the north with a tiled lean-to along its
forecourt side.

Sources: OpenStreetMap maps no building on the plot, so the three outlines are traced from Esri's aerial view (zoom 19,
good to about 2 m). Photographs with the museum's name on the building: the south range from the side street and the
entrance canopy with the low block and the hall behind it from the forecourt (the museum's Facebook page, Lamphun
province's tourism page, review pages).
Heights are read from the photographs by storeys: the south range two storeys, 8.6 m with its tiled skirt; the canopy's
posts 3.6 m; the low block one tall storey, 6 m; the hall about one and a half times that, 9.5 m. The hall's north and
west sides and the back of the south range were not seen.

`along` runs east-south-east down the south range (bearing 106.7), `out` runs south-south-west; the origin is the pin.
"""


def draw(h):
    s = h.site(106.7)
    part, box = h.part, s.box
    p = [
        part(box(-46.0, 1.0, 3.4, 12.0), 0, 8.6, 2.0, 'mansard'),       # the south range
        part(box(1.0, 9.5, 5.0, 12.0), 3.6, 8.6, 2.0, 'mansard'),       # its east end, on posts: the entrance canopy
        part(box(-8.5, 3.5, -13.0, 3.4), 0, 6.0, 1.8, 'mansard'),       # the low block behind the pond
        part(box(-19.5, 16.0, -25.7, -15.5), 0, 9.5),                   # the hall
        part(box(-8.5, 3.5, -15.5, -13.0), 0, 4.0),                     # the link between them
        part(box(3.5, 15.5, -15.5, -11.5), 0, 3.2),                     # the tiled lean-to against the hall, facing the pond
        s.slope(((3.5, -11.5), (15.5, -11.5)), ((3.5, -15.5), (15.5, -15.5)), 3.2, 4.6),
    ]
    for a in (4.0, 8.9):
        for o in (5.3, 11.1):
            p.append(part(box(a, a + 0.5, o, o + 0.5), 0, 3.6))
    outline = [(-46.0, 12.0), (9.5, 12.0), (9.5, 5.0), (3.5, 5.0), (3.5, -11.5), (15.5, -11.5), (15.5, -15.5), (16.0, -15.5), (16.0, -25.7), (-19.5, -25.7),
               (-19.5, -15.5), (-8.5, -15.5), (-8.5, 3.4), (-46.0, 3.4)]
    mark = ['...........',
            '.....######',
            '.....######',
            '.########..',
            '##########.',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': [s.ring(outline)], 'p': p, 'v': 300, 'g': mark}
