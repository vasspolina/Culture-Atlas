"""Art Encounters Foundation, Casa ISHO, Bulevardul Take Ionescu 46C, Timisoara: the foundation's own building and
permanent seat since January 2018, one of the first buildings of the ILSA wool factory, built 1904 to 1905 and by
its look the factory's offices; reworked to museum standards to a concept by Attila KIM Architects and reopened as
the Art Encounters centre in September 2026. The foundation also runs the Art Encounters Biennial in many venues
across the city; only this, its own house, is drawn. The ISHO offices, pavilion and Parkside towers round it are not
part of it.

Sources: OpenStreetMap way 482285974 ("Casa ISHO", addr 46C), kept as the outline: a plain rectangle of about 33.2 by
13.4 m with its long side running north-north-east; the node "Fundatia Art Encounters" (tourism=gallery) stands on
it. Photographs: artencounters.ro (2019, "Art Encounters Foundation outside", from the south-east, and 2017, "Casa
Isho", square on the east front): a rendered two-storey house with an attic under red tiles; at the south end a steep
cross gable facing east, flush with the front; a long roof with its ridge along the front and three roof lights; a
square stair tower a storey higher under a steep pyramid, a little proud of the front, about three-fifths of the way
north; a second cross gable facing east at the north end. Esri aerial imagery: the red roof with the gables on the
east side and the open garden to the east, the boulevard to the west. Agerpres press release (30 July 2026): the
2026 renovation and its architects.

Published: none of the dimensions; the plan is the mapped one. Estimated from the photographs, scaled by the entrance
door at 2.4 m: eaves 8.2 m; the long roof's ridge 13.4 m; the cross gables' apexes 14.6 m; the tower about 4 m
square, walls 11.6 m, pyramid to 16.2 m; the south gable bay 8.2 m wide, the north one 8 m.

`along` runs north-north-east (bearing 20.7) with the long east front, from the building's south-west corner (along
0) to its north end (along 33.2); `out` runs square to it, to the east-south-east, from the boulevard side (out 0) to
the garden front (out 13.4), which is the side it is known from.
"""

OUTLINE = [[21.2438304, 45.7612021], [21.243769, 45.7610867], [21.2437199, 45.7609945], [21.2436816, 45.7609226],
           [21.243844, 45.7608805], [21.2439929, 45.76116], [21.2438304, 45.7612021]]

EAVE = 8.2
D = 13.4        # depth, boulevard side to garden front


def draw(h):
    s = h.site(20.7, 45.7609226, 21.2436816)
    part = h.part
    p = []
    # The long body: two storeys and an attic, ridge along the front.
    body = part(s.box(0.1, 33.1, 0.05, D - 0.05), 0, 13.4, 13.4 - EAVE, 'gabled')
    p.append(body)
    # The cross gables at either end, ridges running east-west, gables facing the garden and the boulevard.
    p.append(part(s.box(0, 8.2, 0, D), 0, 14.6, 14.6 - EAVE, 'gabled'))
    p.append(part(s.box(25.2, 33.2, 0, D), 0, 14.6, 14.6 - EAVE, 'gabled'))
    # The stair tower on the garden front, a little proud of it, under a steep pyramid.
    p.append(part(s.box(16.4, 20.4, D - 3.2, D + 0.8), 0, 16.2, 16.2 - 11.6, 'pyramidal'))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 290.7,
        'g': [
            '...........',
            '......#....',
            '.#...###...',
            '###..###.#.',
            '###..###.#.',
            '#####.##.##',
            '###########',
            '###########',
            '#.#.#.##.#.',
            '###########',
            '###########',
        ],
    }
