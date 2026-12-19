"""Lviv National Art Gallery, 3 Stefanyka Street, Lviv (Filip Pokutynskyi, 1872 to 1873; Lozinski's gallery from 1914).

The main building of the gallery is the former palace of Countess Izabella Dzieduszycka, built in 1872-1873 in the
Italian Neo-Renaissance manner to Pokutynskyi's design (Ukrainian Wikipedia, Stefanyka Street article); Wladyslaw
Lozinski owned it from 1894 and left it with his collection to the city. OpenStreetMap maps it (way 166224256, named
for the gallery, Wikidata Q2391444) as one block of 3 levels with no height. The outline is that way, read from the
OSM API: a front block on the street with two rear wings round a garden court. Esri imagery shows the same shape, a
sloping tin roof on the street front and low roofs on the wings.

Photographs seen (Wikimedia Commons, category 3 Stefanyka Street, Lviv): the street front from the south-west, a
two-storey palazzo of about eleven bays over a low basement, one even cornice, an arched entrance under a pedimented
window, no tower or dome. Heights are estimates from those photographs (storeys against the entrance arch): cornice
15 m, low hipped roof to 17.5 m; the rear wings, seen only from above, 13 m to the eaves and 15 m to the ridge. Plan
dimensions come from the mapped outline: street front 49 m, front block 17 m deep, wings 30 to 37 m back from the street.

`along` runs south-east down Stefanyka Street from the building's west corner; `out` runs square to it towards the
street (south-west), so the building lies at out < 0.
"""


def draw(h):
    s = h.site(128.7, 49.8371947, 24.0250452)
    part = h.part
    # The mapped outline (OSM way 166224256), in along/out.
    o = s.ring([(42.4, -20.1), (46.1, -37.0), (53.5, -36.0), (51.5, -19.2), (49.2, 0.0), (24.2, 0.0), (0.0, 0.0),
                (1.5, -12.1), (2.4, -18.8), (3.0, -24.0), (3.9, -30.7), (10.7, -30.3), (9.9, -20.1), (13.6, -20.2),
                (13.5, -16.8), (27.4, -16.9), (27.4, -20.1)])
    p = []
    # The front block on Stefanyka Street: two tall storeys over a basement, under a low hipped tin roof.
    p.append(part(s.ring([(0.0, 0.0), (49.2, 0.0), (51.2, -16.9), (2.0, -16.9), (1.5, -12.1)]), 0, 17.5, 2.5, 'hipped'))
    # The north-west wing, along the neighbour at 21 Kopernyka Street.
    p.append(part(s.ring([(2.0, -16.9), (13.5, -16.9), (13.6, -20.2), (9.9, -20.1), (10.7, -30.3), (3.9, -30.7),
                          (3.0, -24.0), (2.4, -18.8)]), 0, 15.0, 2.0, 'hipped'))
    # The south-east wing, the longer one, reaching back to the Palace of Arts.
    p.append(part(s.ring([(41.8, -16.9), (51.2, -16.9), (51.5, -19.2), (53.5, -36.0), (46.1, -37.0), (42.4, -20.1)]),
                  0, 15.0, 2.0, 'hipped'))
    # The deeper stretch of the front block between the court and the south-east wing.
    p.append(part(s.box(27.4, 41.8, -20.1, -16.9), 0, 13.0))
    # Its mark: the palazzo front, pediment over the middle window, two rows of windows, the arched gate.
    mark = ['....###....',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#####.#####',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    # The street front faces south-west, so the camera looks north-east.
    return {'o': [o], 'p': p, 'v': 39, 'g': mark}
