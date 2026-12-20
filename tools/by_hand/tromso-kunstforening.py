"""Tromsø Kunstforening: Gammelmuseet, Muségata 2 (Lars Solberg, built 1892-94 for Tromsø Museum; rebuilt for the
kunstforening 1981 by Wilhelmsens Arkitektkontor with Richard Kirkpatrick).

The record is an organisation, and the building it stands for is its home since 1981, the old museum building in
Muségata. (The record's pin is on Hvilhaug at Inga Sparboes veg, about 700 m to the southwest, where OpenStreetMap
tags the kunstforening: its temporary venue during the restoration begun in 2023.) Sources: OpenStreetMap way
95531313 ("Gammelmuseet", architect Lars Solberg), whose outline is kept as it is: a brick block 32.9 by 14.5 m with a
centre risalit 9.7 m wide standing 1.05 m proud of the southeast front; photographs on lokalhistoriewiki.no (the front
in 2017, the back corner in 2017, the 1894 jubilee view) and the UiT architecture guide (two storeys over a raised
basement, a symmetrical front with a pedimented centre and a monumental flight of steps). Esri aerial imagery shows
the low hipped roof. No heights are published: the eaves (12.2 m), the pediment's apex (15.0 m), the ridge (15.5 m)
and the steps are estimated from the front photograph, scaled by the mapped width of the front.

`along` runs up the front from its south corner to its east corner (bearing 41.9); `out` runs out of the front
towards Muségata (southeast), the main wall at out = 0, the back at out = -14.5.
"""


def draw(h):
    s = h.site(41.9, 69.6454181, 18.9470055)
    part = h.part
    p = []
    # The main block: raised basement and two storeys under a low hipped roof.
    p.append(part(s.box(0, 32.9, -14.48, 0), 0, 15.5, 3.3, 'hipped'))
    # The centre risalit and its pediment: a gable on the front, its ridge running back into the main roof.
    p.append(part(s.box(11.61, 21.29, -9.5, 1.05), 0, 15.0, 2.8, 'gabled'))
    # The flight of steps up to the door, two runs meeting over the arched basement entrance.
    p.append(part(s.box(12.0, 20.9, 1.05, 5.2), 0, 1.0))
    p.append(part(s.box(14.2, 18.7, 1.05, 3.6), 1.0, 2.2))
    # One chimney on the roof, right of the pediment.
    p.append(part(s.box(23.5, 24.4, -4.6, -3.7), 13.0, 16.6))
    o = s.ring([(0, 0), (11.61, 0), (11.61, 1.05), (21.29, 1.05), (21.29, 0), (32.9, 0), (32.9, -14.48), (0, -14.48)])
    # The front: pediment over the risalit, the eaves line, two rows of windows, the steps.
    mark = ['.....#.....',
            '....###....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '....###....']
    # The front faces southeast onto Muségata: the camera looks northwest at it.
    return {'o': [o], 'p': p, 'v': 312, 'g': mark}
