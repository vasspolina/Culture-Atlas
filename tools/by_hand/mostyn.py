"""Mostyn, 12 Vaughan Street, Llandudno (G. A. Humphreys, Mostyn Estate architect, 1901, for Lady Augusta Mostyn;
Grade II listed; restored and extended by Ellis Williams Architects, reopened May 2010).

A red brick and terracotta front of three storeys on Vaughan Street, under a slate roof with pedimented dormers; at
its north-east end the entrance bay rises as a small gabled tower, and over it stands the 2010 spire, a slender square
pyramid clad in gold anodised metal like the remade canopy. Behind the front range lie the top-lit galleries: the two
lantern galleries of 1901 with a new cubic gallery between them, a board-marked concrete stair tube along the
north-east party wall, and the new rear block with the cafe, workshop and offices facing Garage Street.

Sources: Wikipedia (Mostyn (gallery)); the Design Commission for Wales and Ellis Williams pages on the 2010 scheme
(spire, lantern galleries, concrete tube, rear block); Wikimedia Commons "Mostyn - view from NW.jpg" and geograph
4758681 (the street front, frontal); Esri World Imagery for the roofs. OpenStreetMap way 468146004 outlines the
building (three levels, no heights), and its outline is used as it is. The front is 20.4 m wide, published only
through that outline. All heights are estimates from the frontal photographs, scaled by three storeys to a main
cornice of about 14 m: dormers 17 m, the tower gable 18.6 m, the spire's tip about 24.5 m. The rear heights (lantern
galleries 11 m with a glazed lantern on top, the stair tube 12.5 m, the lower flat roofs 9 m) are read from the
aerial view and are rough.

`along` runs north-east along Vaughan Street (bearing 52) from the south-west front corner (the party wall with
No. 10); `out` runs south-east, away from the street, to Garage Street at out = 41. The left two terracotta bays seen
in photographs, north-east of the tower, are the neighbouring building and are not drawn. The pin stands about 60 m
west of the building, in the street; the building's middle is at about 53.32117, -3.82492.
"""

CORNICE = 14.0


def draw(h):
    s = h.site(52, 53.3212498, -3.8252852)
    part = h.part
    outline = s.ring([
        (0.0, 0.0), (20.4, 0.0), (20.4, 19.3), (23.8, 19.3), (23.8, 33.2), (30.0, 33.2), (30.1, 41.4), (1.8, 40.6),
        (1.9, 26.3), (-2.0, 26.1), (-2.0, 23.3), (0.0, 23.3)])
    p = []
    # The front range on Vaughan Street, to the main cornice, and its slate roof.
    p.append(part(s.box(0, 20.4, 0, 9), 0, CORNICE))
    p.append(part(s.box(0.3, 15.2, 0.3, 8.7), CORNICE, 16.5, 2.5, 'hipped'))
    # Pedimented dormers: three windows each, either side of the middle.
    p.append(part(s.box(1.0, 5.5, 0.2, 2.5), CORNICE, 17.0, 1.2, 'gabled'))
    p.append(part(s.box(9.5, 14.0, 0.2, 2.5), CORNICE, 17.0, 1.2, 'gabled'))
    # The entrance bay as a tower, its gable to the street, and the gold spire of 2010 over it.
    p.append(part(s.box(15.2, 20.4, 0, 6), CORNICE, 18.6, 2.6, 'gabled'))
    p.append(part(s.box(15.55, 20.05, 1.0, 5.5), 15.0, 24.5, 9.5, 'pyramidal'))
    # Behind the front: lower flat roofs, with a pitched gallery roof in the middle.
    p.append(part(s.box(0, 20.4, 9, 22.5), 0, 9.0))
    p.append(part(s.box(5, 12, 9, 20), 8.0, 12.0, 4.0, 'gabled'))
    # The concrete stair tube along the north-east party wall, with its long rooflight.
    p.append(part(s.ring([(16.5, 9), (20.4, 9), (20.4, 19.3), (23.8, 19.3), (23.8, 33.2), (20.0, 33.2), (20.0, 22.5),
                          (16.5, 22.5)]), 0, 12.5))
    # The lantern galleries and the cubic gallery, under one roof with a glazed lantern.
    p.append(part(s.ring([(0.0, 22.5), (20.0, 22.5), (20.0, 40.0), (1.8, 39.6), (1.9, 26.3), (0.0, 26.3)]), 0, 11.0))
    p.append(part(s.box(4, 17, 25.5, 36.5), 11.0, 12.5))
    # The rear block on Garage Street and the small yard building at the south-west corner.
    p.append(part(s.ring([(20.0, 33.2), (30.0, 33.2), (30.1, 41.4), (1.8, 40.6), (1.8, 39.6), (20.0, 40.0)]), 0, 9.5))
    p.append(part(s.box(-2.0, 0.0, 23.3, 26.1), 0, 5.0))
    return {
        'o': [outline],
        'p': p,
        'v': 142,
        'g': [
            '.#.........',
            '.#.........',
            '###........',
            '###.#...#..',
            '###########',
            '#.#.##.##.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#########',
            '#.#.#.#.#.#',
        ],
    }
