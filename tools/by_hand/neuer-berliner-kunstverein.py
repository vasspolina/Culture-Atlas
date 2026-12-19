"""Neuer Berliner Kunstverein (n.b.k.), Chausseestraße 128/129, Berlin-Mitte: the whole tenement block it rents in.

The n.b.k. moved here from Charlottenburg in 1994 and has its exhibition rooms on the ground floor and first floor of a
residential block on the west side of Chausseestraße, between the Dorotheenstädtischer Friedhof (no. 126) and the corner
house at Hannoversche Straße (no. 131). It has no building of its own, so the drawing is the whole block the pin sits on:
OpenStreetMap way 24733508 (ALKIS outline, 5 storeys, address nodes 128 and 129 both inside it).

Sources: the OpenStreetMap outline and storey count (from the Berlin ALKIS cadastre); an Esri World Imagery aerial view,
which shows a street-front block with a red-tiled mansard roof and dormers on both slopes, a flat grey top strip, and
the roof in two sections, a kink near the middle where the two house lots (128 and 129) meet. No street photograph of
the block was found (the Commons photo of no. 131 shows the corner house next door, not this block).

Published: the outline (56 m along the street, 16 m deep, three small rear projections to about 18 m) and the five
storeys. Estimated: eaves at 18.5 m (five tall old-Berlin storeys), the mansard rising 5 m to 23.5 m, the rear
projections (stair towers) flat at the eaves height, and the split of the roof at the lot line.

Frame: `along` runs NNW up Chausseestraße (bearing 326.3) from the pin; `out` runs ENE, towards the street, so the
street front is at out = +5.5 and the courtyard side at out = -10.6. The camera looks WSW at the street front.
"""

OUTLINE = [[13.385911, 52.5278334], [13.3859354, 52.5278427], [13.3859515, 52.5278276], [13.3859874, 52.5277937],
           [13.3860966, 52.5276907], [13.3860771, 52.5276841], [13.3861096, 52.5276516], [13.3863442, 52.5277289],
           [13.3862074, 52.5278539], [13.386203, 52.5278579], [13.3861495, 52.5279068], [13.3860998, 52.5279522],
           [13.3858842, 52.5281492], [13.3856596, 52.528074], [13.3856906, 52.5280434], [13.3857113, 52.5280516],
           [13.3857233, 52.5280409], [13.3857206, 52.5280397], [13.385892, 52.5278811], [13.3858713, 52.5278733],
           [13.385911, 52.5278334]]

EAVES, RIDGE = 18.5, 23.5


def draw(h):
    s = h.site(326.3)
    front, back = 5.5, -10.6
    parts = [
        # no. 129 (south lot) and no. 128 (north lot): walls to the eaves, mansard roof with a flat top
        h.part(s.box(-28.1, 1.0, back, front), 0, RIDGE, RIDGE - EAVES, 'mansard'),
        h.part(s.box(1.0, 28.1, back, front), 0, RIDGE, RIDGE - EAVES, 'mansard'),
        # rear projections on the courtyard side (stair towers), flat at the eaves
        h.part(s.box(-26.5, -22.3, -12.5, back), 0, EAVES),
        h.part(s.box(-2.2, 3.0, -12.5, back), 0, EAVES),
        h.part(s.box(24.1, 29.6, -12.0, back), 0, EAVES),
    ]
    return {
        'o': [OUTLINE],
        'p': parts,
        'v': 236,
        'g': [
            '...........',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#..#####..#',
            '#..#####..#',
        ],
    }
