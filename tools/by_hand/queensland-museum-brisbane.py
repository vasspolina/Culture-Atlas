"""Queensland Museum, corner of Grey and Melbourne Streets, South Brisbane (Robin Gibson with the Queensland Department
of Public Works, 1986; the Cultural Centre's Stage Three; glazed entrance hall on Melbourne Street added later).

From the views of the Melbourne Street front on Wikimedia Commons ("Facade of Queensland Museum 01.jpg" and "02.jpg",
"Queensland Museum & Science Centre - Joy of Museums - External.jpg", "Queensland Museum-Sciencentre.JPG"), a view
from Victoria Bridge ("Queensland-Museum-and-Art-Gallery.jpg"), Esri World Imagery of the roof, and the description in
the Wikipedia article on the Queensland Cultural Centre: a closed concrete box of six or seven storeys, the main
entrance on Melbourne Street up a wide stair through a three-storey glazed hall under a wedge-shaped canopy, office
floors with garden balconies on the north-east side, the Whale Mall between the museum and the Art Gallery lit by
barrel-vaulted skylights, and a tall freestanding service building beside the museum to the north. No height is
published. Estimated: the box at 26 m above Grey Street, from the Melbourne Street photographs (front about 40 m wide
by about 22 m above the forecourt, which is some 3 m above the street) and the storeys; the plant box on its roof
3.5 m; the glazed hall 18 m; the Whale Mall 10 to 15 m with vaults to 17.5 m; the service building 20 m and its plant
yard 9 m. The ground is OpenStreetMap's outline of the museum (relation 18157403), which the roof in the imagery
follows; the slot of the garden balconies, the skylights and the service building's extent are read from the imagery.
`along` runs up Grey Street (bearing 328.6) from the museum's south-west corner at Melbourne Street; `out` runs away
from Grey Street towards the Art Gallery; the Melbourne Street front is at along = 0, the Whale Mall's far side at
out = 52.
"""


def draw(h):
    s = h.site(328.6, -27.473378, 153.018087)
    part = h.part
    box = s.box
    p = []
    # The box: one closed block up Grey Street, with a slot down to the level-5 terraces on its north-east side.
    p.append(part(s.ring([(0, 0), (65.1, 0), (91.2, 1.1), (91.3, 27.7), (0, 27.7)]), 0, 26.0))
    p.append(part(box(0, 22, 27.7, 39), 0, 26.0))
    p.append(part(box(70, 91.3, 27.7, 39), 0, 26.0))
    p.append(part(box(22, 70, 27.7, 39), 0, 19.0))
    # On the roof: the long low lantern near Grey Street, its raised north end, and the plant box behind the front.
    p.append(part(box(22, 70, 9.5, 17.3), 26.0, 27.2))
    p.append(part(box(70, 78, 9.5, 17.3), 26.0, 28.5))
    p.append(part(box(2, 8, 17, 23), 26.0, 29.5))
    # The Melbourne Street entrance: the glazed hall, its wedge canopy out to the pylon, and the pylon.
    p.append(part(box(-15, 0, 24.5, 41.2), 0, 18.0))
    p.append(part(s.ring([(0, 24.5), (-15, 24.7), (-23.8, 41.6), (0, 41.4)]), 17.0, 18.8))
    p.append(part(box(-23.0, -21.0, 37.0, 41.0), 0, 17.0))
    # The Whale Mall between the museum and the Art Gallery: a terrace at its south end, then the tall mall with two
    # runs of barrel-vaulted skylights.
    p.append(part(box(-5.9, 12, 39, 52), 0, 10.0))
    p.append(part(box(12, 91.3, 39, 52), 0, 15.0))
    p.append(part(box(15, 35, 40.5, 50.5), 15.0, 17.5, 2.5, 'round'))
    p.append(part(box(62, 80, 40.5, 50.5), 15.0, 17.5, 2.5, 'round'))
    # North of the box: the low link, the service building and its plant yard by the loading dock on Grey Street.
    p.append(part(box(91.3, 99.5, 27.7, 52), 0, 12.0))
    p.append(part(box(99.5, 136.2, 27.7, 52), 0, 20.0))
    p.append(part(box(99.5, 136.0, 11.6, 25), 0, 9.0))
    # The ground the building stands on, as OpenStreetMap outlines it, in metres along and out.
    outline = [(0, 0), (65.1, 0), (91.2, 1.1), (91.3, 27.7), (116.8, 27.8), (116.8, 25.0), (99.4, 25.2), (99.6, 11.6),
               (135.8, 11.8), (136.1, 25.6), (136.3, 50.0), (124.1, 50.1), (124.1, 52.0), (89.0, 52.0), (-5.9, 51.9),
               (-5.9, 41.2), (-23.8, 41.6), (-20.8, 36.0), (-21.8, 33.4), (-19.5, 33.4), (-16.8, 28.3), (-15.0, 24.7),
               (0, 24.5)]
    # Its mark: the Melbourne Street front, the plant box on the roof, office windows top right, the glazed hall below.
    mark = ['...##......',
            '##########.',
            '######.#.#.',
            '##########.',
            '######.#.#.',
            '###########',
            '#####.#.#.#',
            '#####.#.#.#',
            '###########']
    # Seen from the Melbourne Street forecourt, as in the photographs: the camera looks north-north-west up Grey Street.
    return {'o': [s.ring(outline)], 'p': p, 'v': 329, 'g': mark}
