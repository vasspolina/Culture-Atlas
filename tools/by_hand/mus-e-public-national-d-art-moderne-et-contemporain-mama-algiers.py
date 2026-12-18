"""Musée Public National d'Art Moderne et Contemporain (MAMA), 25 Rue Larbi Ben M'hidi, Algiers: the former Galeries
de France department store (neo-Moorish; built 1901-1914 by most accounts, opened in the autumn of 1914; Henri Petit
is the architect usually named, a 1914 trade article names Toudoire; converted to the museum by Halim Faidi, 2006-07).

Sources: OpenStreetMap way 271099555 (named, wikidata Q663776), whose outline matches the Esri aerial view; the aerial
view itself (grey terrace roof, a raised strip down the middle with three low glazed pyramids over the atrium, two
more glazed pyramids in the north-west wing, and the minaret's shadow thrown across the roof from the corner); the
photographs on Wikimedia Commons ("Musée d'art moderne d'Alger.jpg", "LookUp.jpg", "Mama alger.jpg", "MaMa2012.jpg"),
which show the square clock tower standing over the cut-off corner of Rue Larbi Ben M'hidi and Rue du Colonel Mohand
Oualhadj, the corner bay rising a little above the crenellated parapets on either side; and a July 1914 article on the
store (entreprises-coloniales.fr), which gives the published figures: 36 m of frontage on the Rue d'Isly (now Larbi
Ben M'hidi), basement, ground floor and three storeys, a minaret 18 m above the terrace and 38 m above the ground
(so the terrace at 20 m), a clock 2.5 m across. Estimated from the photographs: the tower about 5 m square (twice the
clock), the corner bay 1.5 m above the terrace, the crown and the lantern with its small dome, the atrium strip and
the pyramids (sizes from the aerial view, heights guessed).

`along` runs down Rue Larbi Ben M'hidi (bearing 168) from the north-east corner of the building; `out` runs west,
away from the street, into the block. The street front is out = 0, the cut corner from along = 28.3 to 34.8.
"""


def draw(h):
    s = h.site(168, 36.7774892, 3.0578981)       # the north-east corner on Rue Larbi Ben M'hidi
    part = h.part
    p = []
    # The ground the store covers, as OpenStreetMap outlines it: the street front, the cut corner, the long south side,
    # the west side on Rue Hariched Ali and the north-west wing.
    outline = s.ring([(-12.5, 57.8), (-12.6, 48.9), (-28.0, 48.0), (-27.5, 30.1), (-0.8, 30.2), (0.0, 0.0), (28.3, -0.1),
                      (34.8, 5.7), (34.7, 15.0), (30.3, 15.5), (29.9, 49.2), (34.9, 48.7), (35.1, 57.1), (30.8, 61.5),
                      (21.8, 62.1), (21.5, 56.7)])
    # The body: four floors over the basement, to the terrace at 20 m.
    p.append(part(outline, 0, 20.0))
    # The atrium roof: a raised strip down the middle of the terrace with three low glazed pyramids in a row.
    p.append(part(s.box(4.5, 19.5, 14.0, 50.0), 20.0, 21.2))
    for o in (19.5, 32.0, 44.0):
        p.append(part(s.box(7.0, 17.0, o - 5.0, o + 5.0), 21.2, 23.6, 2.4, 'pyramidal'))
    # The second light well, in the north-west wing: two more glazed pyramids on the terrace.
    for a in (-20.5, -8.5):
        p.append(part(s.box(a - 4.5, a + 4.5, 35.0, 44.0), 20.0, 22.4, 2.4, 'pyramidal'))
    # The corner: the bay over the cut corner stands above the parapets, and the minaret rises from it, its clock face
    # to the crossing. A frame on the cut corner: `along` runs with its face (bearing 210), `out` into the building.
    c = h.site(210, *reversed(s.at(31.55, 2.8)))
    p.append(part(c.box(-4.4, 4.4, 0.0, 7.0), 20.0, 21.5))
    p.append(part(c.box(-2.5, 2.5, 0.8, 5.8), 21.5, 35.0))
    p.append(part(c.box(-2.7, 2.7, 0.6, 6.0), 35.0, 36.4))          # the tiled band and the crenellated crown
    p.append(part(c.box(-0.75, 0.75, 2.55, 4.05), 36.4, 37.2))       # the lantern on the roof of the tower
    p.append(part(c.circle(0.0, 3.3, 0.7, 16), 37.2, 38.0, 0.8, 'dome'))
    # Its mark on the map: the minaret with its clock over the parapet and the horseshoe arch of the corner bay.
    mark = ['.....#.....',
            '....###....',
            '...#.#.#...',
            '...#####...',
            '...##.##...',
            '...#####...',
            '#.#.###.#.#',
            '###########',
            '####...####',
            '###.....###',
            '####...####']
    # Seen from the crossing to the south-east, as in the photographs: the camera looks north-west at the corner.
    return {'o': [outline], 'p': p, 'v': 300, 'g': mark}
