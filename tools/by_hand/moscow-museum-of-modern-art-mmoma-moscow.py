"""Moscow Museum of Modern Art, main venue: the Gubin house, Petrovka 25 (Matvey Kazakov, 1793-1799; rebuilt 1823-1828).

The record is the museum, an organisation with several venues in Moscow; the pin stands on its main venue, the Gubin
house, and only that house is drawn (the estate's rear wing and the 1930s side wing are other buildings).
From the Wikimedia Commons photographs "MMOMA_Facade.jpg" (the whole street front, straight on) and
"Petrovka25_MMOMA.jpg" (the low end wing and the main block behind it, from the courtyard side), the Russian Wikipedia
article on the house (three-storey centre, four Corinthian columns in antis on the middle risalit, lower side wings on
the street line) and OpenStreetMap's outline (way 47138172), which is right: a 45.5 m main block on the line of
Petrovka, two 8 m end wings set back 1.1 m, the whole 20.6 m deep. No heights are published: the main cornice at
about 17 m, the pediment to about 21.6 m and the wings' cornice at about 11 m are measured off the straight-on
photograph against the 62 m frontage; the depth of the portico (about 1.8 m) and the roofs are estimates.
`along` runs down Petrovka, south-southeast, from the north wing's front corner side; `out` runs away from the street,
west-southwest; the main block's front is at out = 0.
"""


def draw(h):
    s = h.site(150, 55.767214, 37.614221)
    part = h.part
    p = []
    # The main block: three storeys, a low hipped roof.
    p.append(part(s.box(0, 45.5, 0, 21.7), 0, 19.5, 2.5, 'hipped'))
    # The two end wings, two storeys, set back from the street.
    p.append(part(s.box(-8.6, 0, 1.1, 21.7), 0, 13.0, 2.0, 'hipped'))
    p.append(part(s.box(45.5, 53.7, 1.1, 21.7), 0, 13.0, 2.0, 'hipped'))
    # The middle risalit: the rusticated ground floor under the portico, the two antae, four columns between them.
    a0, a1 = 12.2, 33.3
    p.append(part(s.box(a0, a1, -1.8, 0), 0, 5.5))
    p.append(part(s.box(a0, a0 + 1.8, -1.8, 0), 5.5, 16.2))
    p.append(part(s.box(a1 - 1.8, a1, -1.8, 0), 5.5, 16.2))
    gap = (a1 - a0 - 3.6) / 4
    for i in range(4):
        p.append(part(s.circle(a0 + 1.8 + gap * (i + 0.5), -1.0, 0.55, 12), 5.5, 16.2))
    # The entablature and the pediment over it, its ridge running back from the street.
    p.append(part(s.box(a0, a1, -1.8, 0), 16.2, 17.0))
    ped = part(s.box(a0, a1, -1.8, 7.0), 17.0, 21.6, 4.6, 'gabled')
    ped[6] = 1
    p.append(ped)
    o = s.ring([(-8.6, 21.7), (-8.6, 1.1), (0, 1.1), (0, 0), (45.5, 0), (45.5, 1.1), (53.7, 1.1), (53.7, 21.7)])
    # Its mark: the pediment over four columns, the three-storey block and the low wings.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '.#.#.#.#.#.',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '###########']
    # The street front faces east-northeast onto Petrovka: the camera looks west-southwest at it.
    return {'o': [o], 'p': p, 'v': 240, 'g': mark}
