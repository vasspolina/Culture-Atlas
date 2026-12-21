"""Camden Art Centre, Arkwright Road at Finchley Road, London NW3: the former Hampstead Central Library
(Arnold S. Taylor, 1897; extended in the 1920s; refurbished by Tony Fretton Architects, 2004). Grade II.

Sources: OpenStreetMap's footprint (way 306386812, "Camden Arts Centre", two levels), which is a clean 42 by 25 m
rectangle on the corner; Esri aerial imagery of the roofs; and the photographs on Wikimedia Commons from the junction
(geograph 711125 and 1708662, "Camden Arts Centre, London.jpg") and the 1900 view of the library. They show red brick
with stone dressings: a long two-storey front on Arkwright Road under a slate roof, the big cross gable with its
mullioned window and the white lantern on the ridge behind it near the Finchley Road corner, two gabled bays turning
the corner onto Finchley Road, a smaller gable further up the hill, the balustraded entrance porch and a last gable with
a tall chimney at the east end. Behind, on the garden side, the aerial view shows a long, pale, flat roof with a round
end over the rear galleries and a band of rooflights against the back slope of the front range.
No heights are published: eaves about 12 m, ridges about 16 m, the big gable about 18 m and the lantern's tip about
23 m are estimated from the photographs (window and storey proportions); the plan positions come from the footprint and
the aerial view. `along` runs up Arkwright Road (bearing 59) from the Finchley Road corner; `out` runs out of the
building towards Arkwright Road, so the building lies at out = -25 to 0.
The record's pin (51.548, -0.187) is about 430 m south-west of the building, which stands at 51.55118, -0.18356.
"""


def draw(h):
    s = h.site(59, 51.5509928, -0.1836522)
    part, box = h.part, s.box
    p = []
    # The corner onto Finchley Road: two gabled bays side by side, their gables to Finchley Road.
    p.append(part(box(0, 11, -6.5, 0), 0, 16.5, 4.5, 'gabled'))
    p.append(part(box(0.6, 11, -13.5, -6.5), 0, 16.0, 4.5, 'gabled'))
    # The back of the corner block, lower, towards the garden.
    p.append(part(box(0, 11, -25, -13.5), 0, 13.0, 3.5, 'gabled'))
    # The front range along Arkwright Road: two storeys over a raised ground floor, a long slate roof.
    p.append(part(box(11, 42, -11, 0), 0, 16.0, 4.5, 'gabled'))
    # The big cross gable with the mullioned window, standing proud of the front.
    p.append(part(box(11.5, 20.5, -11, 0.8), 0, 18.0, 5.0, 'gabled'))
    # The lantern on the ridge behind it: a square base, the louvred stage and a small spire.
    p.append(part(s.box(14.6, 17.0, -10.0, -7.6), 14.0, 19.0))
    p.append(part(s.circle(15.8, -8.8, 0.9, 8), 19.0, 21.0))
    p.append(part(s.circle(15.8, -8.8, 1.0, 8), 21.0, 23.0, 2.0, 'cone'))
    # The smaller gable further up the hill.
    p.append(part(box(26.5, 31.5, -11, 0.4), 0, 15.5, 3.5, 'gabled'))
    # The entrance porch with its balustrade, and the steps up to it.
    p.append(part(box(32, 39.5, -1, 3.0), 0, 7.0))
    # The east end: a last gable and the tall chimney beside it.
    p.append(part(box(38.5, 42, -11, 0.4), 0, 16.0, 3.5, 'gabled'))
    p.append(part(box(40.0, 41.6, -9.5, -7.5), 12.0, 19.0))
    # The rooflights against the back slope of the front range.
    p.append(part(box(13, 32, -13.5, -11), 9.0, 11.5, 2.0, 'gabled'))
    # The rear galleries on the garden side, and their long pale roof with the round end.
    p.append(part(box(11, 36, -25, -11), 0, 9.0))
    p.append(part(box(36, 42, -25, -11), 0, 13.0, 3.5, 'gabled'))
    p.append(part(box(13, 37, -20.5, -15), 9.0, 10.5))
    p.append(part(s.circle(37.2, -17.75, 2.75, 16), 9.0, 10.5))
    o = box(0, 42, -25, 0)
    # Its mark: the big gable with its window and the lantern, the corner bays at the left, the long front to the right.
    mark = ['....#......',
            '....#......',
            '...###.....',
            '#.#####....',
            '##########.',
            '###.#.#####',
            '###.#.###.#',
            '###########',
            '###########']
    # Seen from the Finchley Road junction, as in the photographs: the camera looks just west of north at the front.
    return {'o': [o], 'p': p, 'v': 350, 'g': mark}
