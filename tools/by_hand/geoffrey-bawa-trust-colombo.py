"""The Bawa Space, 42/1 Horton Place, Colombo 7, seat of the Geoffrey Bawa Trust: the Kannangara House, built 1959 to 1961
to Geoffrey Bawa's design. Two storeys round a court that starts at the first floor, over a ground floor that is mostly one
long living room, which runs on eastwards under an open roof terrace.

Sources: the ground-floor and first-floor plans in the Open House Colombo leaflet of May 2023 (geoffreybawa.com), which
also shows the concrete beams and sun breakers; the entrance court, the terrace and the rooms on geoffreybawa.com; Esri
from above; OpenStreetMap (way 477623199, named).
Measured: the plan, from the leaflet's drawings scaled to OpenStreetMap's 20 m square (the living room then comes out 9 m
wide, as the leaflet says). The drawings carry no north point: they are turned so that the court, the garage roof and the
terrace match the aerial view, with the terrace to the east. The tiled roof over the upper rooms is from the aerial view.
Estimated: all heights (terrace 3.7 m, eaves 6.4 m, ridge 8.4 m), from doors in the photographs.

`along` runs east, `out` south from the pin; X() and Y() turn the leaflet's drawing units into both.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    p = []
    X = lambda x: (x - 108) * 0.0407 - 16.6
    Y = lambda y: (y - 530) * 0.0388 - 9.9

    def box(x0, x1, y0, y1, *z):
        p.append(part(s.box(X(x0), X(x1), Y(y0), Y(y1)), *z))

    # Ground floor: the square under the rooms, the living room running east, the garage, the stores on the west wall.
    box(108, 600, 530, 1042, 0, 3.7)
    box(600, 867, 677, 895, 0, 3.7)
    box(455, 600, 373, 530, 0, 3.7)
    box(57, 108, 490, 1042, 0, 3.2)
    # The balconies that hang over the gardens, and the terrace with its parapets and its flower trough.
    box(108, 455, 495, 530, 3.4, 4.5)
    box(108, 600, 1042, 1078, 3.4, 4.5)
    box(600, 634, 495, 677, 3.4, 3.7)
    for x0, x1, y0, y1 in ((600, 810, 925, 931), (600, 810, 674, 680), (455, 600, 373, 379), (455, 461, 373, 495), (594, 600, 373, 495)):
        box(x0, x1, y0, y1, 3.7, 4.4)
    box(600, 867, 895, 931, 3.4, 3.7)
    box(810, 867, 677, 931, 3.7, 4.3)
    # The living room's beams run out through the wall and carry the sun breakers.
    for x in (672, 742, 812):
        box(x - 4, x + 4, 645, 677, 3.0, 3.5)
        box(x - 4, x + 4, 931, 960, 3.0, 3.5)
    box(634, 850, 645, 653, 2.9, 3.5)
    box(634, 850, 952, 960, 2.9, 3.5)
    # First floor: two rows of rooms and the hall between them at the east end, open to the west; the pool's light well.
    box(108, 600, 530, 677, 3.7, 6.4)
    box(108, 600, 895, 1042, 3.7, 6.4)
    box(455, 600, 677, 895, 3.7, 6.4)
    box(262, 374, 695, 808, 3.7, 4.2)
    box(108, 180, 685, 826, 6.1, 6.4)
    for y in (685, 822):
        box(108, 112, y, y + 4, 3.7, 6.1)
        box(176, 180, y, y + 4, 3.7, 6.1)
    # The tiled roof, with the wide gutters round it.
    box(90, 622, 508, 704, 6.4, 8.4, 1.8, 'hipped')
    box(90, 622, 868, 1064, 6.4, 8.4, 1.8, 'hipped')
    p.append(part(s.box(X(436), X(622), Y(606), Y(966)), 6.4, 8.4, 1.8, 'gabled'))
    mark = ['..#####....',
            '.#######...',
            '#########..',
            '.#.#.#.#...',
            '.#.#.#.#...',
            '###########',
            '###########',
            '.#..#..#..#',
            '.#..#..#..#',
            '.#..#..#..#']
    o = [(57, 490), (108, 490), (108, 530), (455, 530), (455, 373), (600, 373), (600, 677), (867, 677), (867, 895), (600, 895), (600, 1042), (57, 1042)]
    # From the entrance court, over the terrace.
    return {'o': [s.ring([(X(x), Y(y)) for x, y in o])], 'p': p, 'v': 225, 'g': mark}
