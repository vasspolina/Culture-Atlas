"""National Archaeological Museum, Athens (Ludwig Lange's plan of 1860, built 1866 to 1889 by Panagis Kalkos with
Armodios Vlachos and Ernst Ziller; east wing by Anastasios Metaxas in the early 20th century, a two-storey building by
Georgios Nomikos 1932 to 1939, the Epigraphical Museum's extension by Patroklos Karantinos 1953 to 1960).

The museum fills the block between Patision (28is Oktovriou) Street, Tositsa, Bouboulinas and Vasileos Irakleiou, its
long neoclassical front facing west across the garden to Patision. There is no tools/by_hand/mapped file for it; the
outline is OpenStreetMap's multipolygon (relation 2828, "Εθνικό Αρχαιολογικό Μουσείο", building=museum, three levels,
no heights), fetched from the OSM API and squared in the frame below: the 102.6 m west front with its two end
pavilions, the old building's two courts, and the deeper eastern wings (out 78 to 126) round two more courts, with the
block's south-east part stepping 13 m further south. The mapped outline matches the museum's floor plan on Wikimedia
Commons (Floor_plan_NAM_Athens.svg). The parts are new, from photographs on Wikimedia Commons: the west front head on
(Archäologisches_Nationalmuseum_Athen.jpg; National_Archaeological_Museum_Athens_building.jpg), the portico close up
(Musée national archéologique d'Athènes - Portique.jpg) and the south wing's colonnade with its pedimented end
pavilion (Musée national archéologique d'Athènes - Galerie latérale Sud.jpg). No heights are published. Estimated
from the near-orthographic front view, scaled by the mapped front length (102.6 m) and by visitors at the door: the
wings' cornice 14.8 m above the terrace the building stands on, their low tiled roofs to 18 m, the portico's attic
20.5 m, the pediments of the end pavilions 19 m, the stepped flight before the portico 3 m. The portico's width
(28.5 m) and projection (2 m) are read from the same photographs; the mapped outline does not show the projection.
The court ranges, the central hall and the eastern wings are not seen in any photograph used: their heights (14 to
19 m for the old building, 12 m flat for the 20th-century wings) are estimates. The garden extension now being
designed is underground and not drawn.

`along` runs north-north-east (bearing 10.9) along the Patision front, from its south-west corner; `out` runs
east-south-east into the block, from the front (out = 0) to Bouboulinas Street (out = 126).
"""


def draw(h):
    s = h.site(10.86, 37.9887141, 23.7318334)
    part = h.part
    # The mapped outline in along/out: the front with its pavilions, the two courts of the old building, the two courts
    # of the eastern wings.
    outline = [s.ring([(0, 0), (12.6, 0), (12.6, 0.6), (89.9, 0.5), (89.9, 0), (102.6, 0), (102.6, 11.4),
                       (101.2, 11.4), (101.2, 38.5), (102.4, 38.5), (102.4, 49.7), (101.0, 49.7), (101.0, 78.4),
                       (99.4, 78.4), (99.4, 87.6), (103.2, 87.6), (103.2, 126.4), (78.5, 126.2), (78.7, 123.7),
                       (9.4, 124.3), (9.4, 125.8), (-13.1, 125.9), (-13.2, 86.9), (2.7, 86.9), (2.7, 78.2),
                       (1.1, 78.2), (1.1, 49.1), (0.4, 49.1), (0.4, 38.1), (1.3, 38.1), (1.3, 11.5), (0, 11.5)]),
               s.ring([(12.2, 19.1), (40.5, 19.1), (40.5, 25.3), (44.8, 25.3), (44.8, 67.0), (12.2, 67.0)]),
               s.ring([(62.1, 19.6), (89.9, 19.5), (89.9, 67.2), (57.7, 67.3), (57.5, 24.9), (62.1, 24.9)]),
               s.ring([(11.5, 83.5), (44.2, 83.4), (44.3, 107.1), (11.2, 107.3)]),
               s.ring([(58.0, 83.4), (90.6, 83.7), (90.5, 107.6), (57.8, 107.4)])]
    p = []

    def box(a0, a1, o0, o1, top, roof=0.0, shape='', base=0.0):
        p.append(part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    EAVE, RIDGE = 14.8, 18.0
    # The west front: the two colonnaded wings either side of the portico, one range deep, under low tiled roofs.
    box(12.6, 37.0, 0.5, 19.0, RIDGE, RIDGE - EAVE, 'hipped')
    box(65.5, 89.9, 0.5, 19.0, RIDGE, RIDGE - EAVE, 'hipped')
    # The end pavilions, standing a little forward, each with a pediment to the west (ridge running into the block).
    for a0, a1 in ((0, 12.6), (89.9, 102.6)):
        box(a0, a1, 0, 19.0, 19.0, 4.2, 'gabled')
    # The portico: four Ionic columns between antae under a tall plain attic, standing 2 m forward of the wings.
    box(37.0, 65.5, -2.0, 10.0, 20.5)
    # The entrance hall behind it.
    box(40.5, 62.1, 10.0, 25.0, 18.5, 2.5, 'hipped')
    # The flight of steps before the portico, rising 3 m from the terrace.
    for i, (o0, top) in enumerate(((-11.0, 1.0), (-8.0, 2.0), (-5.0, 3.0))):
        box(40.0 + i, 62.5 - i, o0, -2.0, top)
    # The side ranges along Tositsa (south) and Vasileos Irakleiou (north) and the back range of the old building.
    box(0.5, 12.2, 19.0, 78.2, 17.0, 3.0, 'hipped')
    box(89.9, 101.5, 19.0, 78.4, 17.0, 3.0, 'hipped')
    box(12.2, 89.9, 67.0, 78.3, 17.0, 3.0, 'hipped')
    # Between the two courts: the long central hall (the Mycenaean hall and its neighbours), lit from above.
    box(44.8, 57.6, 25.0, 67.0, 19.0, 3.5, 'hipped')
    # The 20th-century eastern wings, two storeys round two courts, flat-roofed.
    WING = 12.0
    box(-13.1, 103.2, 78.3, 83.5, WING)      # the range against the old building
    box(-13.1, 103.2, 107.3, 125.0, WING)    # the range on Bouboulinas
    box(-13.1, 11.4, 83.5, 107.3, WING)      # the south range on Tositsa, stepping out beyond the old front
    box(44.2, 58.0, 83.5, 107.3, WING)       # the range between the courts
    box(90.5, 103.2, 83.6, 107.3, WING)      # the north range
    # Its mark: the west front, the portico's attic over the colonnades, the steps.
    mark = ['...#####...',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...#####...',
            '..#######..']
    # From the garden on Patision, looking east-south-east at the front.
    return {'o': outline, 'p': p, 'v': 101, 'g': mark}
