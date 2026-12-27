"""Museum of Belize, Belize City: the old gaol, two storeys, the lower white and the upper of bare brick, between two
gabled end pavilions, with its gatehouse on Gabourel Lane.

The plan is OpenStreetMap's: a body 25.5 m by 13 m between pavilions 16.6 m by 8.6 m, and a gatehouse 5 m square. Esri's
aerial picture agrees with it and shows the roof: a low ridge down the body and one across each pavilion. The rest comes from
six photographs of the west front, the north and south pavilions, and the street gate. No height is published. The eaves
(7.8 m) follow from the mapped width of a pavilion front in a photograph, the gatehouse walls (3.7 m) from a person at the
door, the gate wall from its width; the ridges (9.6 m) follow from the slope of the pediments. All good to about 1 m.

`along` runs down the building to the south; `out` runs from its door towards Gabourel Lane. Zero is the pin.
"""


def draw(h):
    s = h.site(169, 17.4981288, -88.1834796)
    p = []
    box = lambda a0, a1, o0, o1, top, base=0: p.append(h.part(s.box(a0, a1, o0, o1), base, top))
    # The body and its low roof.
    box(-7.9, 17.7, -6.5, 6.6, 7.8)
    p.append([[s.box(-8.2, 18.0, 0, 7.2)], 7.6, 9.5, 1.7, 'skillion', 259, 0])
    p.append([[s.box(-8.2, 18.0, -7.1, 0)], 7.6, 9.5, 1.7, 'skillion', 79, 0])
    # The two end pavilions, gabled to the street and to the back.
    for a0, a1 in ((-16.5, -7.9), (17.7, 26.3)):
        c = (a0 + a1) / 2
        box(a0, a1, -8.4, 8.3, 7.8)
        p.append([[s.box(a0 - 0.6, c, -9.0, 8.9)], 7.6, 9.6, 1.8, 'skillion', 349, 0])
        p.append([[s.box(c, a1 + 0.6, -9.0, 8.9)], 7.6, 9.6, 1.8, 'skillion', 169, 0])
        # The white string course between the storeys.
        box(a0 - 0.12, a1 + 0.12, -8.5, 8.42, 4.3, 4.0)
    box(-7.9, 17.7, -6.62, 6.72, 4.3, 4.0)
    # The door.
    box(4.0, 6.0, 6.6, 6.9, 3.3)
    # The gatehouse with its lantern.
    box(2.7, 3.2, 14.7, 19.6, 3.7)
    box(7.2, 7.7, 14.7, 19.6, 3.7)
    box(2.7, 7.7, 14.7, 19.6, 3.7, 3.1)
    p.append([[s.box(2.5, 7.9, 14.5, 19.6)], 3.7, 5.5, 1.8, 'pyramidal', None, 0])
    box(4.75, 5.65, 16.7, 17.6, 5.9, 5.0)
    p.append([[s.box(4.5, 5.9, 16.45, 17.85)], 5.9, 6.4, 0.5, 'pyramidal', None, 0])
    # The gate wall on the street: the arch's sides and head, two brick piers, the wings.
    box(2.4, 3.4, 19.6, 20.1, 5.3)
    box(7.0, 8.0, 19.6, 20.1, 5.3)
    box(3.4, 7.0, 19.6, 20.1, 5.3, 3.6)
    for a in (2.4, 8.0):
        box(a - 0.6, a + 0.6, 19.4, 20.4, 5.6)
        p.append([[s.box(a - 0.75, a + 0.75, 19.25, 20.55)], 5.6, 6.3, 0.7, 'pyramidal', None, 0])
    for a0, a1, top in ((0.2, 1.8, 4.8), (-1.2, 0.2, 4.1), (8.6, 10.2, 4.8), (10.2, 11.6, 4.1)):
        box(a0, a1, 19.6, 20.1, top)
    o = [s.ring([(-16.5, 8.3), (-16.5, -8.4), (-7.9, -8.4), (-7.9, -6.5), (17.7, -6.5), (17.7, -8.4), (26.3, -8.4), (26.3, 8.3),
                 (17.7, 8.3), (17.7, 6.6), (-7.9, 6.6), (-7.9, 8.3)]), s.box(2.4, 8.0, 14.7, 20.1)]
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the south-west, along the front past the south pavilion.
    return {'o': o, 'p': p, 'v': 48, 'g': mark}
