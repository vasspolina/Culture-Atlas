"""Acropolis Museum, Athens (Bernard Tschumi with Michael Photiadis, 2009).

Three layers: a trapezoidal base over the Makrygianni excavations, a middle body with saw-toothed ends under a wide
roof slab, and on top the glass Parthenon Gallery, 39 by 84 m (published), turned about 23 degrees to lie parallel to
the Parthenon; the building is 23 m high. OpenStreetMap carries a surveyed 3D model of it (building relation 13221006,
2021), and tools/by_hand/mapped/acropolis-museum.json holds its seven main parts with their heights (base to 4.3 m,
slab to 5.3, middle to 14.8, roof slab to 15.8, gallery to 23), which are kept. What that file lost is the entrance
side: the concrete canopy that reaches 30 m north towards Dionysiou Areopagitou at second-floor height (9.2 to 10.5 m,
with the restaurant terrace on it) and its four round columns, 2 m across. They are added here from the same survey,
read from the OpenStreetMap API, and checked against the view from the Acropolis over the Theatre of Dionysus
(Wikimedia Commons, "Athen Dionysos-Theater und Akropolismuseum RK01.jpg") and a view under the canopy ("Acropolis
museum (48671020907).jpg"). The light shade roof over the terrace is an estimate from the first photograph. The mapped
outline was the middle body alone; the outline here is the whole footprint, canopy included. `along` runs east along
the north front; `out` runs south, away from the Acropolis. The north front is at out = -17, the canopy's tip at -46.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):
        """A ring from metres east and north of the pin, as the survey gives them."""
        return s.ring([(e, -n) for e, n in pts])

    # Base, slabs, middle body and the turned gallery with its core: the surveyed parts as OpenStreetMap maps them.
    p = [list(q) for q in h.mapped['p']]
    # The entrance canopy: a concrete plate at second-floor height, narrowing as it reaches north, the terrace on it.
    canopy = [(-39.9, 14.3), (-39.2, 16.8), (-31.4, 45.8), (-26.1, 46.0), (-15.4, 46.3), (-6.9, 17.1), (-6.1, 14.6)]
    p.append(part(ring(canopy), 9.2, 10.5))
    # Its four round columns.
    for e, n in ((-31.7, 23.0), (-15.5, 17.0), (-13.7, 35.6), (-23.3, 44.7)):
        p.append(part(s.circle(e, -n, 1.0, 16), 0, 9.2))
    # The shade roof over the terrace, held off the north front (estimated).
    p.append(part(ring([(-35.0, 16.9), (-30.0, 38.0), (-17.5, 38.3), (-11.0, 17.0)]), 13.6, 14.0))
    # The ground the building covers, canopy included.
    outline = [(-31.4, 45.8), (-26.1, 46.0), (-15.4, 46.3), (-6.9, 17.1), (-2.2, 17.1), (19.9, 17.3), (40.0, 21.9),
               (41.0, 17.5), (48.8, -16.1), (56.1, -47.9), (-23.1, -33.8), (-27.3, -33.7), (-33.6, -35.2), (-34.2, -32.6),
               (-49.7, -29.9), (-52.9, -29.4), (-40.4, 16.8), (-39.2, 16.8), (-34.3, 35.0), (-32.8, 40.4)]
    # Its mark: the glass box on the wide slab, the body below, and the canopy on its columns reaching out.
    mark = ['..#######..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '.######....',
            '.######....',
            '.##########',
            '.######.#.#',
            '.######.#.#']
    # Seen from the Acropolis side, as in the photographs: the camera looks south-east over the canopy.
    return {'o': [ring(outline)], 'p': p, 'v': 150, 'g': mark}
