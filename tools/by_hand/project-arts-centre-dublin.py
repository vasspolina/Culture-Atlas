"""Project Arts Centre, 39 East Essex Street, Temple Bar, Dublin (Shay Cleary Architects, built on the site of the
former Dollard printing works and opened on 12 June 2000).

A four-storey block painted electric blue on the south side of East Essex Street, with the Olympia Theatre directly
behind it. The front reads in three pieces: at the east end a tall blue block with a long window band and a deep
recessed opening at the top; in the middle a lower stretch with a box oriel (the bar) and a glazed, set-back top
storey behind a balustrade; at the west end a lower blue block beside the small entrance under a metal canopy. Behind
the front rises the grey metal-clad box of the main auditorium, the Space Upstairs, on the first floor over the
gallery and offices.

Sources: the National Inventory of Architectural Heritage entry 50020053 (four storeys, flat roof, recessed central
bays on the upper floors, oriel, metal cladding), the English Wikipedia article (architect, dates, two auditoriums),
an Irish Times article on the building (Olympia immediately behind; gallery about 4.5 m high; auditorium on the first
floor), OpenStreetMap (the centre's node at the pin; the street line of East Essex Street from the block outline
441055590, which holds this building and its neighbours together; the Olympia Theatre 230143023 behind), the
Wikimedia Commons photograph "Project Arts Centre, Temple Bar.JPG", taken along the street from the east, and Esri
World Imagery for the frontage and the roof. No dimensions are published: the frontage (about 27 m) and the depth
back to the Olympia (21 to 24 m) are measured from the aerial view and the mapped neighbours; every height is an
estimate from the photograph by storey counts: east block 17 m, middle front 11.5 m with the glazed storey to 14.5 m,
west block 14 m, the auditorium box 18 m, the rear parts 12 m.

`along` runs east-north-east along the East Essex Street front (bearing 78.7 degrees), 0 at the pin; `out` runs
south, into the block: the street front is at out -10.4.
"""


def draw(h):
    s = h.site(78.7)
    part = h.part
    F = -10.4                                   # the street front
    a0, a1 = -5.0, 22.0                          # west and east ends of the frontage
    outline = s.ring([(a0, F), (a1, F), (a1, 11.0), (8.0, 11.0), (8.0, 14.0), (a0, 14.0)])
    p = []
    # The body over the whole site, behind the front, to its parapet.
    p.append(part(s.ring([(a0, F + 3.0), (a1, F + 3.0), (a1, 11.0), (8.0, 11.0), (8.0, 14.0), (a0, 14.0)]), 0, 12.0))
    # The front: west block, middle stretch with its set-back glazed storey, the tall east block.
    p.append(part(s.box(a0, 2.0, F, F + 3.0), 0, 14.0))
    p.append(part(s.box(2.0, 13.0, F, F + 3.0), 0, 11.5))
    p.append(part(s.box(2.0, 13.0, F + 1.5, F + 6.0), 11.5, 14.5))
    p.append(part(s.box(13.0, a1, F, F + 10.0), 0, 17.0))
    # The bar's box oriel on the middle front, standing proud of the wall.
    p.append(part(s.box(4.0, 11.0, F - 1.0, F), 5.0, 8.5))
    # The entrance canopy at the west end.
    p.append(part(s.box(-3.0, 3.0, F - 1.5, F), 3.6, 3.9))
    # The metal-clad box of the Space Upstairs, set back behind the middle front.
    p.append(part(s.box(-2.0, 13.0, F + 8.0, 9.0), 0, 18.0))

    mark = ['####.......',
            '#..#.......',
            '####.......',
            '#..#.###...',
            '####.#.#...',
            '#..#.#.#.##',
            '#.#########',
            '#...####..#',
            '#.........#',
            '#..#..#...#',
            '###########']
    # Seen from the street, east block on the left: the front faces north-north-west, the camera looks
    # south-south-east at it.
    return {'o': [outline], 'p': p, 'v': 168.7, 'g': mark}
