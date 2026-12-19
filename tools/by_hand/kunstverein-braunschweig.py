"""Kunstverein Braunschweig: Villa Salve Hospes, Lessingplatz 12 (Peter Joseph Krahe, 1805-08).

A classicist villa: one block of two storeys over a high basement under a hipped slate roof with three chimneys on the
ridge. On the street (north) front a central risalit of three bays carries a pediment over the Ionic portal with the
inscription, reached by a straight stone stair; on the garden (south) front a wider risalit with a great arched niche
carries a flat gable, with a stair terrace before it. Sources: OpenStreetMap's footprint (way 23100102, tagged Villa
Salve Hospes, Krahe, 1808), which matches the photographs: a block 29.1 m by 15.3 m, the street risalit 10 m wide and
1.7 m proud, the garden risalit 14.8 m wide and 1.3 m proud; Wikimedia Commons photographs of the street front
("Braunschweig Brunswick Salve Hospes Total (2006).JPG", "Villa Salve Hospes (Braunschweig).jpg",
"Villa Salve Hospes.jpg", Mebes "Um 1800" plate 181) and of the garden side ("Datei-Braunschweig Villa Salve Hopes
Rueckseite (2010).JPG"), and the German Wikipedia article. No heights are published: the main cornice at about 11.5 m,
the pediment at about 13.5 m, the roof ridge at about 15.5 m and the chimneys at about 17 m are measured from the
frontal photographs against the 29.1 m width; the stairs are estimated. The two single-storey arcaded wings that
flank the forecourt on the street (one of them the Kunstverein's Remise) stand apart from the villa and are not drawn.
`along` runs east-south-east along the fronts, from the west end (-14.55) to the east end (14.55); `out` runs
south-south-west, from the street front (-7.65) to the garden front (7.65), measured from the middle of the block.
"""


def draw(h):
    s = h.site(108.3, 52.257781, 10.5251332)
    part = h.part
    W, D = 14.55, 7.65           # half the block's length and depth
    EAVE, RIDGE = 11.5, 15.5
    p = []
    # The block: high basement and two storeys to the main cornice, under a hipped roof.
    p.append(part(s.box(-W, W, -D, D), 0, RIDGE, RIDGE - EAVE, 'hipped'))
    # The street risalit with its pediment; the gable faces the street, its ridge running back into the main roof.
    q = part(s.box(-5.0, 5.0, -D - 1.7, -D + 4.0), 0, 13.5, 13.5 - EAVE, 'gabled')
    q[6] = 1
    p.append(q)
    # The garden risalit, its wall carried up a little above the cornice under a flat gable.
    q = part(s.box(-7.7, 7.1, D - 3.0, D + 1.3), 0, 14.2, 1.9, 'gabled')
    q[6] = 1
    p.append(q)
    # Three chimneys on the ridge, one behind the pediment and one to each side.
    for a in (-5.4, 0.0, 5.4):
        p.append(part(s.box(a - 0.65, a + 0.65, -0.65, 0.65), 13.0, 17.0))
    # The street stair: a broad stone base and the straight flight up to the portal landing.
    p.append(part(s.box(-6.3, 6.3, -D - 6.2, -D - 1.7), 0, 1.0))
    p.append(part(s.box(-3.4, 3.4, -D - 5.0, -D - 1.7), 1.0, 2.0))
    p.append(part(s.box(-3.4, 3.4, -D - 3.0, -D - 1.7), 2.0, 2.9))
    # The garden terrace before the arched niche, with its flight down to the lawn.
    p.append(part(s.box(-6.3, 5.7, D + 1.3, D + 4.8), 0, 2.8))
    p.append(part(s.box(5.7, 9.7, D + 1.3, D + 4.8), 0, 1.2))
    # The ground the villa covers, as OpenStreetMap outlines it.
    o = [[10.5251965, 52.2576956], [10.5251907, 52.2576847], [10.5249842, 52.2577266], [10.52499, 52.2577374],
         [10.5248948, 52.2577568], [10.5249653, 52.2578876], [10.5250993, 52.2578605], [10.5251071, 52.2578749],
         [10.5252466, 52.2578466], [10.5252388, 52.2578322], [10.5253716, 52.2578052], [10.5253011, 52.2576743],
         [10.5251965, 52.2576956]]
    # Its mark: the street front, chimneys over the hipped roof and pediment, two rows of windows, the stair.
    mark = ['.#...#...#.',
            '.#..###..#.',
            '..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '...#####...']
    # Seen from Lessingplatz, as in the photographs: the camera looks south-south-west at the street front.
    return {'o': [o], 'p': p, 'v': 198, 'g': mark}
