"""Yorkshire Sculpture Park, West Bretton: the Visitor Centre (Feilden Clegg Bradley Studios, opened 2008).

The park covers about 500 acres; the record's pin falls in open parkland by the lakes, about 920 m south of any
building. Of the two buildings named for the record, the Visitor Centre at the top of the park, beside the main car
park, is the nearer (920 m against 935 m for the Underground Gallery) and is the park's entrance, so it is the one
drawn here. Its footprint is OpenStreetMap's (way 211687216, building=civic, beside the "Visitor Centre Restaurant").

From Geograph photographs on Wikimedia Commons ("Yorkshire Sculpture Park visitor centre - geograph.org.uk - 2711415",
"Yorkshire Sculpture Park Visitor Centre over parkland - geograph.org.uk - 7922558", and the Underground Gallery view
"- 3092645" with the centre behind): a long two-storey block facing south over the park, cedar below, a glazed restaurant
with a balcony above, under a thin flat roof; a plain sandstone block at its east end stands a little higher; lower wings
run back north towards the car park. No heights are published: the main block's 8 m and the stone block's 10 m are read
from the photographs (two storeys against people on the terrace), the rear wings' 4.5 m is an estimate.

`along` runs east, `out` runs south; positions are metres east and north of a point in the building (the code below
passes north and turns it into `out`).
"""


def draw(h):
    s = h.site(90, 53.6139, -1.5695)
    part = h.part

    def ring(pts):            # (east, north) metres
        return s.ring([(e, -n) for e, n in pts])

    p = []
    # The main two-storey block, its long glazed face to the south over the park.
    p.append(part(ring([(-38.1, 4.1), (-37.7, 6.9), (-36.6, 15.0), (-21.6, 12.9), (-10.2, 12.1), (24.1, 7.1),
                        (23.3, 1.8), (23.3, -11.7), (4.2, -16.3), (-1.2, -1.2), (-35.1, 3.7)]), 0, 8.0))
    # The thin flat roof, a little wider than the walls.
    p.append(part(ring([(-39.0, 3.0), (-37.5, 15.9), (-10.2, 13.0), (24.1, 8.0), (24.1, -12.5), (4.0, -17.3),
                        (-1.8, -2.1), (-35.3, 2.7)]), 7.6, 8.2))
    # The sandstone block at the east end.
    p.append(part(ring([(23.3, 1.8), (32.9, 0.4), (31.6, -6.8), (31.1, -9.8), (23.3, -11.7)]), 0, 10.0))
    # The lower wings behind, towards the car park.
    p.append(part(ring([(-21.6, 12.9), (-10.2, 12.1), (-11.3, 19.4), (-20.9, 17.4)]), 0, 4.5))
    p.append(part(ring([(-28.5, 21.9), (-11.3, 19.4), (-8.8, 21.3), (-0.7, 20.2), (1.5, 35.8), (-8.6, 37.3),
                        (-9.2, 33.5), (-26.5, 35.9)]), 0, 4.5))
    outline = [(-38.1, 4.1), (-37.7, 6.9), (-36.6, 15.0), (-21.6, 12.9), (-20.9, 17.4), (-11.8, 16.1), (-11.3, 19.4),
               (-28.5, 21.9), (-26.5, 35.9), (-9.2, 33.5), (-8.6, 37.3), (1.5, 35.8), (-0.7, 20.2), (-8.8, 21.3),
               (-10.2, 12.1), (24.1, 7.1), (23.3, 1.8), (32.9, 0.4), (31.6, -6.8), (31.1, -9.8), (4.2, -16.3),
               (-1.2, -1.2), (-35.1, 3.7)]
    # Its mark: the long block from the park, the roof's line, the glazed upper floor, the stone block at the right.
    mark = ['........###',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.###',
            '########.##',
            '#.......###',
            '###########']
    # Seen from the park below, as in the photographs: the camera looks north at the south face.
    return {'o': [ring(outline)], 'p': p, 'v': 5, 'g': mark}
