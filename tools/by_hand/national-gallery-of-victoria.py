"""National Gallery of Victoria: NGV International, 180 St Kilda Road, Melbourne (Roy Grounds, commissioned 1959,
completed December 1967, opened 20 August 1968; interior rebuilt by Mario Bellini, 1999-2003, keeping the exterior,
the central court and the Great Hall).

The record names two buildings; its pin stands on NGV International on St Kilda Road (the Ian Potter Centre at
Federation Square, 1 km north, is not drawn here). Sources: the Wikipedia article (Grounds, Bellini, dates, bluestone,
moat, water wall and arched entrance); the NGV's Great Hall factsheet; the heritage summary (a rectangular block with
three internal courts); OpenStreetMap ways 1245720294 ("NGV International"), 518551116 ("NGV Library") and 518551120
("NGV Garden Restaurant"); four Wikimedia Commons photographs ("National Gallery of Victoria ext 01.JPG" and
"ext 02.JPG", "NGV International Melbourne.jpg", "NGV Melbourne 2019.jpg"), which show a windowless bluestone box with
a recessed clerestory band of stepped fins under a thin flat roof slab that overhangs all round; and Esri satellite
imagery, which shows the roof with two grey raised courts north and south and a glazed one in the middle, a low white
annex against the rear wall, and the triangular pavilion with a pyramid roof south-west of the main block.

The block's plan (154.6 by 67.7 m) is OpenStreetMap's outline, which matches the roof seen from above and is taken as
the roof slab's edge. Estimated: the wall about 14 m high (about twice the entrance arch, scaled against people in
the 2019 photograph), the clerestory to 16 m, the slab to 17.2 m, the walls about 3 m in from the slab's edge, the
raised courts' size and height, and the heights of the low parts at the rear (6 to 7 m) and of the pyramid (13 m).
The Fox: NGV Contemporary, under construction west of the garden, is left out. `along` runs south-south-east down
St Kilda Road from the block's north-east corner; `out` runs west-south-west, into the building.
"""


def draw(h):
    s = h.site(160.2, -37.821923, 144.968966)    # the roof slab's north-east corner, on St Kilda Road
    part = h.part
    L, W = 154.6, 67.7                           # the slab, as OpenStreetMap maps the block
    p = []
    # The bluestone box, set back about 3 m under the slab.
    p.append(part(s.box(3.0, L - 3.0, 3.0, W - 3.0), 0, 14.0))
    # The clerestory band of glass and stepped fins on the wall's top.
    p.append(part(s.box(4.0, L - 4.0, 4.0, W - 4.0), 14.0, 16.0))
    # The thin roof slab overhanging all round.
    p.append(part(s.box(0, L, 0, W), 16.0, 17.2))
    # The three courts: grey raised roofs north and south, a glazed roof over the middle one.
    for a0, a1 in ((18.0, 48.0), (106.6, 136.6)):
        p.append(part(s.box(a0, a1, 18.9, 48.9), 17.2, 19.0))
    p.append(part(s.box(60.3, 94.3, 16.9, 50.9), 17.2, 17.8))
    # Low parts against the rear wall: the white annex and the link to the south-west pavilion.
    p.append(part(s.box(68.0, 97.0, W - 3.0, 82.0), 0, 6.0))
    p.append(part(s.box(110.7, 127.5, W - 3.0, 77.7), 0, 6.0))
    # The triangular pavilion with its pyramid roof (OpenStreetMap's "NGV Library").
    tri = s.ring([(89.7, 77.8), (118.2, 126.9), (148.4, 77.6)])
    p.append(part(tri, 0, 13.0, 6.0, 'pyramidal'))
    # The long low range along the road at the south end.
    strip = s.ring([(110.8, 167.6), (92.8, 155.9), (107.7, 131.2), (118.3, 137.4), (141.9, 98.4), (157.0, 75.0),
                    (161.9, 77.6), (160.4, 83.7), (132.7, 130.7)])
    p.append(part(strip, 0, 6.0))
    # The garden restaurant pavilion north of the rear garden.
    rest = s.ring([(31.1, 88.3), (21.4, 79.4), (21.4, 67.6), (40.9, 67.6), (40.3, 80.1)])
    p.append(part(rest, 0, 5.0))
    o = [s.box(0, L, 0, W), tri, strip]
    # Its mark: the St Kilda Road front, the slab and its fins over the bluestone wall and the arch.
    mark = ['###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.####.####.',
            '.###...###.',
            '.###...###.']
    # Seen from St Kilda Road, square to the long front, which faces east-north-east: the camera looks west-south-west.
    return {'o': o, 'p': p, 'v': 250, 'g': mark}
