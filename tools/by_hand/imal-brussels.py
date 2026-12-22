"""iMAL, Center for Digital Cultures and Technology, Quai des Charbonnages 30, Molenbeek-Saint-Jean, Brussels.

The record is the organisation; it is drawn as the building it occupies: the five-bay brick warehouse of the former
Farcy flour mill (early 20th century, reinforced concrete frame) on the canal quay. iMAL fills its ground floor and
the floors above the entrance; Central (Brussels) and NP2F (Paris) opened the ground floor to the quay with two large
glazed bays and cut a three-storey "aviary" through the slabs (competition 2016, reopened March 2020). Q-O2 shares
the address. The lower building to the north (no. 34) and the one to the south (no. 26-28) are neighbours, not drawn.

Sources: the OpenStreetMap node "iMAL Center for Digital Cultures & Technology" (50.854806, 4.341946) lies inside
building way 244919779, whose quay frontage (about 21 m) matches the five bays; address nodes 30 and 32 sit on it.
Photographs by Maxime Delvaux (wbarchitectures.be, divisare.com, Bollinger + Grohmann): a frontal view from across
the canal shows ground floor, four storeys of windows and an attic band of small arched windows under a straight
cornice, flat roof. Published: 1,500 m2 (Bollinger + Grohmann), the 7 m ground-floor void. Estimated: the height,
about 20 m, scaled from the frontal photograph against the 21 m frontage; the rear part of the footprint is taken
at the same height because no view of it was found.

Frame: `along` runs NNE along the quay facade from its south corner; `out` points ESE toward the canal, so the
building lies at negative `out`. The footprint is the mapped way 244919779.
"""


def draw(h):
    ring = [[4.3417041, 50.8548175], [4.3417591, 50.8548659], [4.3418741, 50.8549619], [4.3419116, 50.8549486],
            [4.3421085, 50.8548598], [4.3422247, 50.8548034], [4.3420768, 50.8546441], [4.3419226, 50.8547201],
            [4.3417041, 50.8548175]]
    s = h.site(30.4, 50.8546441, 4.3420768)
    front = s.of([4.3422247, 50.8548034])[0]   # about 20.6 m
    parts = [
        h.part(ring, 0, 19.4),                                   # the warehouse, five bays, flat roof
        h.part(s.box(0, front, -1.2, 0.25), 19.4, 20.2),   # attic cornice along the quay
    ]
    return {
        'o': [ring],
        'p': parts,
        'v': 300,
        'g': [
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#...#.#...#',
            '#...#.#...#',
        ],
    }
