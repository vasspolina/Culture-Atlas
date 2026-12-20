"""SculptureCenter, 44-19 Purves Street, Long Island City, Queens (a trolley repair shop of 1908, bought in 2001 and
converted by Maya Lin; renovated and extended by Andrew Berman Architect, 2013 to 2014).

The old shop is a red brick hall on Purves Street: a two-storey front with a cornice, an arched carriage door and a
row of five windows, and behind it one tall hall under steel trusses, its gabled roof carrying a glazed monitor along
the middle. North of it, on the lot that was its open yard, Berman put a wall of Cor-Ten panels on the street, a small
entry court behind it, a one-storey addition (lobby, bookshop, stair down to the basement galleries) and a walled
sculpture court at the back. Sources: OpenStreetMap way 281342900 (44-19 Purves Street; outline, height 14.5 m),
Metalocus's photographs of the street front and the hall and the architect's axonometric of old and new, the
Architectural Record and Metalocus texts.

Published: the Cor-Ten panels 16 ft (4.9 m) high, the addition one storey of about 2,000 sq ft, the court about
1,500 sq ft. From OpenStreetMap: the hall's outline (14.6 m on the street, 30.5 m deep) and the top of 14.5 m, taken
as the monitor's ridge. Estimated from the street photograph (scaled by the Cor-Ten panels): the front's cornice at
10.8 m, the hall's eaves at 9 m and ridge at 12.5 m, the monitor 5 m wide. Estimated from the axonometric: the yard as
wide as OpenStreetMap's step to the north (10.6 m) and as deep as the hall, the addition in its middle third, 5.5 m
high; the court walls at the Cor-Ten's height. OpenStreetMap's narrow strip on the yard side (out 9 to 14) is taken
as part of the addition, which is drawn deeper than that strip.

`along` runs north-north-west along Purves Street (bearing 335) from the hall's south-west corner; `out` runs
east-north-east, away from the street into the block. The pin stands on the hall.
"""

W = 14.6       # the hall's front on Purves Street
D = 30.5       # its depth
YARD = 25.2    # the north edge of the yard


def draw(h):
    s = h.site(335, 40.7467993, -73.9409375)
    part = h.part
    p = [
        # The hall, brick walls to the eaves and a gabled roof running back from the street.
        part(s.box(0, W, 0, D), 0, 12.5, 3.5, 'gabled'),
        # The street front, its parapet and cornice standing above the eaves.
        part(s.box(0, W, 0, 3.0), 0, 10.8),
        # The glazed monitor along the ridge.
        part(s.box(4.8, 9.8, 3.0, D - 1.5), 11.0, 14.5, 1.5, 'gabled'),
        # Berman's addition in the middle of the yard.
        part(s.box(W, YARD, 6.0, 18.0), 0, 5.5),
        # The Cor-Ten wall on Purves Street, and the walls of the sculpture court behind the addition.
        part(s.box(W, YARD, 0, 0.4), 0, 4.9),
        part(s.box(YARD - 0.4, YARD, 0, D), 0, 4.9),
        part(s.box(W, YARD, D - 0.4, D), 0, 4.9),
    ]
    outline = s.ring([(0, 0), (W, 0), (W, 6.0), (YARD, 6.0), (YARD, 18.0), (W, 18.0), (W, D), (0, D)])
    g = [
        '...........',
        '###########',
        '#.........#',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#.........#',
        '#....#....#',
        '#.#.###.#.#',
        '#.#.###.#.#',
        '#.#.###.#.#',
        '###########',
    ]
    return {'o': [outline], 'p': p, 'v': 65, 'g': g}
