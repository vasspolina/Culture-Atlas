"""Fundação Fernando Leite Couto, Avenida Kim Il Sung 961, Sommerschield, Maputo: a two-storey white house,
credited to Pancho Guedes. It has been the foundation's seat since the foundation opened on 15 April 2015. No
building date is published.

Sources: OpenStreetMap way 470130499, named Fundação Fernando Leite Couto, tagged arts centre, house number 961,
Wikidata Q27464902. Its outline is a clean rectangle about 17.8 by 14.5 m with the ridge side along the avenue, and
the north-east third stands 2.4 m further forward towards the street. Esri World Imagery (z19), laid over that
outline, shows it on an orange-tiled roof with a ridge running with the avenue, about 2 m behind the middle. The
Wikimedia Commons photograph "Fundação Leite Couto (23201500644).jpg" shows the street front from across
Avenida Kim Il Sung, which is the only view seen. It shows a white house of two storeys. The main block has a
low-pitched orange tiled gable roof, white gable walls at both ends and a deep eave. Under the eave is an upper-floor
balcony with a rail. A narrower white wing on the right (north-east) has its own small tiled roof. In front, on the
street line, is a white wall about the height of a storey carrying the foundation's name, a slatted wooden gate to
its right and a slatted fence to its left.

Published: no sizes or heights. Estimated from the photograph: ground floor 3.3 m, the upper floor's eave at 6.4 m,
the main ridge at 8.4 m (a pitch of about 17 degrees), the wing's walls at 6.8 m and its ridge at 8.2 m, the street
wall 2.8 m, the gate 2.6 m, the fence 2.0 m. The ground outline is OpenStreetMap's. The street wall's line is placed
from the aerial, on the inner edge of the pavement about 12 m in front of the pin.

`s` is a frame at the pin, bearing 33, with Avenida Kim Il Sung: `along` runs north-east along the avenue, `out`
runs south-east towards it. The house spans along -10.7 to 7.1 and out -7.25 to 4.8. The wing (along 0.6 to 7.1)
reaches out 7.24. The street wall, gate and fence stand at out 11.6 to 11.9.
"""

OUTLINE = [[32.5956946, -25.9602011], [32.595594, -25.9601422], [32.5956912, -25.9600081], [32.5958122, -25.960079],
           [32.595777, -25.9601276], [32.5957566, -25.9601156], [32.5956946, -25.9602011]]
FALL = 123   # the gable roofs fall towards the avenue and away from it; the ridges run with it


def draw(h):
    s = h.site(33)
    part = h.part
    main_roof = part(s.box(-11.2, 1.0, -7.7, 5.4), 6.4, 8.4, 2.0, 'gabled')     # deep eaves all round
    wing_roof = part(s.box(1.2, 6.6, -6.8, 5.6), 6.8, 8.2, 1.4, 'gabled')       # set back behind the wing's front wall
    main_roof[5] = wing_roof[5] = FALL
    p = [
        part(OUTLINE, 0, 3.3),                          # ground floor over the whole mapped outline
        part(s.box(-10.7, 0.6, -7.25, 3.4), 3.3, 6.4),  # the main block's upper floor, behind the balcony
        part(s.box(-10.0, 0.6, 3.4, 4.8), 3.2, 3.8),    # the balcony slab and its solid edge
        main_roof,
        part(s.box(0.6, 7.1, -7.22, 7.24), 0, 6.8),     # the north-east wing, its white walls up to the roof
        wing_roof,
        part(s.box(-9.5, 1.0, 11.6, 11.9), 0, 2.8),     # the street wall with the foundation's name
        part(s.box(1.0, 5.0, 11.6, 11.8), 0, 2.6),      # the slatted wooden gate
        part(s.box(-17.0, -9.5, 11.6, 11.8), 0, 2.0),   # the slatted fence to the left
    ]
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 303,
        'g': [
            '...........',
            '....#####..',
            '..#######..',
            '.#########.',
            '.#.......##',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '...........',
            '#######.##.',
            '#######.##.',
        ],
    }
