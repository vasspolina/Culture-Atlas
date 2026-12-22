"""GAMeC, Galleria d'Arte Moderna e Contemporanea, Via San Tomaso 53, Bergamo: the former monastery of the Servite nuns
and the Dimesse with its church of Santa Maria del Paradiso (local builders, late 15th century), later the Caserma
Camozzi, restored for the gallery (opened 1991; full restoration 1997 to 1999). It faces the Accademia Carrara across
Piazza Giacomo Carrara. GAMeC is building a new home in the former Palazzetto dello Sport (works begun 2023, not yet
open in December 2026); the pin and the museum are still here, so this is the building drawn.

Sources: the Lombardia Beni Culturali record RL560-00005 (a long, rectangular stone-and-brick block; ground floor and
three upper floors; hipped tiled roofs; the long front to the square of three to four storeys, with three walled-up
15th-century arches beside the gateway and an 18th-century portal with a projecting cornice) and its photograph of
the street front; Wikimedia Commons "Galleria d'Arte Moderna e Contemporanea, GAMEC, Bergamo, Lombardia.jpg" (the
front from the gateway at no. 53 towards the plastered block with the portal and a lower end beyond) and "Bergamo -
Galleria d'arte moderna e contemporanea - GAMeC.jpeg" (the courtyard side: plastered walls with arched windows and a
round stair tower standing above the eaves). The outline is OpenStreetMap's two ways tagged with GAMeC's Wikidata id
(Q3757725): the long range on the square, a deeper block at its south-west end, a wing reaching back into the
courtyard, and a separate round-ended building in the courtyard, drawn here as the stair tower.

Published: the floor count (ground plus three) and the hipped tiled roofs. Estimated from the photographs: the four-
storey middle of the range, from the gateway to the plastered block, eaves 16 m with a 3.5 m roof; the lower ends
and the courtyard wing, three storeys, eaves 12 to 13 m; the round tower 17 m. Plan positions come from the mapped
outline, the long range squared off on its courtyard side.

`along` runs east-north-east (bearing 62) with the front on the square, which is at out = -10.5; `out` runs
south-south-east into the courtyard and towards Parco Suardi. The pin, the OpenStreetMap museum node, stands at the
origin, inside the range by the gateway at no. 53.
"""

OUTLINE = [
    [9.6767771, 45.7037711], [9.6767382, 45.7038761], [9.676066, 45.7036266], [9.6758572, 45.7035784],
    [9.675871, 45.7035589], [9.675934, 45.7035025], [9.6757248, 45.7034535], [9.6757837, 45.703336],
    [9.676009, 45.7033802], [9.6762075, 45.7034499], [9.6763472, 45.7033783], [9.6763932, 45.703256],
    [9.6764994, 45.7032782], [9.6764587, 45.7034153], [9.6763631, 45.7034561], [9.6763667, 45.7034857],
    [9.6763508, 45.7035006], [9.6763242, 45.7035018], [9.6762995, 45.7034944], [9.6762234, 45.7035253],
    [9.6763189, 45.7035821], [9.6763419, 45.7035747], [9.6764374, 45.7036402], [9.6764551, 45.703629],
    [9.6766692, 45.7037205], [9.6766568, 45.7037316], [9.6767771, 45.7037711],
]
TOWER = [
    [9.6765117, 45.7034628], [9.6765245, 45.7033708], [9.6765627, 45.7033718], [9.6766334, 45.7033936],
    [9.6766844, 45.7034232], [9.6767141, 45.7034549], [9.6767269, 45.7034954], [9.6765896, 45.7035181],
    [9.676574, 45.7034983], [9.6765627, 45.7034845], [9.6765344, 45.7034697], [9.6765117, 45.7034628],
]


def draw(h):
    s = h.site(62, 45.703653, 9.676426)
    P = h.part
    F = -10.5   # the front on the square
    p = [
        # the long range on the square
        P(s.ring([(20, F), (33.1, F), (30.3, 1.2), (20, 0.7)]), 0, 15, 3, 'hipped'),        # north-east end, 3 storeys
        P(s.ring([(-14, F), (20, F), (20, 2.4), (-14, 3.8)]), 0, 19.5, 3.5, 'hipped'),     # middle, 4 storeys
        P(s.ring([(-26.1, F), (-14, F), (-14, 3.8), (-25.8, 5.0)]), 0, 16, 3, 'hipped'),   # by the wing, 3 storeys
        # the deeper block at the south-west end
        P(s.ring([(-42.9, -13.4), (-26.1, F), (-25.6, 12.0), (-42.9, 11.6), (-41.6, -3.2), (-43.0, -11.0)]),
          0, 16, 3, 'hipped'),
        P(s.ring([(-41.6, -3.2), (-58.6, -6.0), (-60.7, 7.7), (-42.9, 11.6)]), 0, 14, 3, 'hipped'),
        # the wing reaching back into the courtyard
        P(s.ring([(-25.8, 5.0), (-14, 3.8), (-14.6, 17.1), (-10.2, 24.6), (-19.8, 24.1), (-25.6, 12.0)]),
          0, 15, 3, 'hipped'),
        P(s.ring([(-19.8, 24.1), (-10.2, 24.6), (-14.5, 39.5), (-23.0, 37.8)]), 0, 15, 3, 'hipped'),
        # the round stair tower in the courtyard
        P(TOWER, 0, 17, 0, 'flat'),
    ]
    return {
        'o': [OUTLINE, TOWER],
        'p': p,
        'v': 152,
        'g': [
            '...........',
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.##.#',
            '##.#.#.##.#',
        ],
    }
