"""Townhouse Gallery, Hussein el-Me'mar Pasha Street at the corner of Nabrawy Street, Downtown Cairo (an 1890s
apartment block; the gallery founded in it by William Wells in 1998; architect not recorded).

The gallery's main building is a plain stuccoed block of the 1890s with tall shuttered windows, on the tree-lined lane
of Hussein el-Me'mar Pasha Street, across the lane from the Rawabet theatre and the Factory. On 6 April 2016 part of it
collapsed (the library, the first-floor extension and offices went), and the authorities began to pull down the rest
until a committee stopped them; the standing part was restored and the gallery reopened in it in April 2018. The wing
that fell stood on the lot to the north-east (OpenStreetMap's no. 10), which the aerial views now show as a parking lot
with a low shed, so it is not drawn.

Sources: OpenStreetMap's outline of the block (way 769165203, named "Townhouse", linked to Wikidata Q3989667), about
40 m north-west of the record's pin; the Esri and Bing aerial views, which show a flat roof with a few small rooftop
rooms and light wells; photographs of the lane front (The Art Newspaper, 13 April 2016; Daily News Egypt, 12 April
2016, by Asmaa Gamal; Apollo, 31 August 2018, a view from the gallery's balcony over the lane). Published: the 1890s
date and "five-storey" (The Art Newspaper, of the building before the collapse). Measured from the mapped outline: 17.8
m of front on the lane, 26 m deep. Estimated: the height, five storeys of about 4 m on a taller ground floor, 19.5 m,
and the two rooftop rooms (2.6 m) from the aerial views. Whether all five storeys still stand after the 2016
demolition is not confirmed by any photograph seen.

`along` runs north-east along the lane front (Hussein el-Me'mar Pasha Street), from the west corner where Nabrawy
Street comes in; `out` runs south-east, from the lane front into the block.
"""


def draw(h):
    # The west corner of the mapped block, on the lane, where Nabrawy Street meets it.
    s = h.site(34.1, 30.0490512, 31.2378572)
    part = h.part
    p = []
    # The block: five storeys under a flat roof.
    p.append(part(s.box(0, 17.8, 0, 26.0), 0, 19.5))
    # A low parapet along the lane front.
    p.append(part(s.box(0, 17.8, 0, 0.5), 19.5, 20.5))
    # Two small rooftop rooms, as the aerial views show: a stair head by the north corner, a room by the south corner.
    p.append(part(s.box(12.0, 17.0, 1.5, 6.0), 19.5, 22.1))
    p.append(part(s.box(2.0, 8.5, 19.0, 25.0), 19.5, 22.1))
    # Its mark: the lane front, five storeys of shuttered windows, a balcony, the door.
    mark = ['...........',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.##.###.##.',
            '.##.###.##.']
    # Looking south-east across the lane at the front.
    return {'o': [s.box(0, 17.8, 0, 26.0)], 'p': p, 'v': 124, 'g': mark}
