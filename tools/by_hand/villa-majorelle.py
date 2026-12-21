"""Villa Majorelle, 1 rue Louis-Majorelle, Nancy (Henri Sauvage with Lucien Weissenburger, 1901-1902).

Sources: the general view of the restored north facade from above the street (Wikimedia Commons, "Villa Majorelle Nancy
vue générale de la façade Nord rénovée 2020.jpg"), the south and east facades after restoration (Commons), and the
French Wikipedia article (three levels: ground floor, first floor, attic studio under a gabled roof; about 24.5 by
17.4 m). The footprint is OpenStreetMap's (way 43323114, the cadastre's outline, about 21.5 by 14 m), kept as it is.
All heights are estimates from the photograph: eaves about 10 m, the big west gable over the studio's arched window to
about 18.5 m, the chimney stacks to about 19.5 m. Seen from the street (north), left to right: a low east wing with the
glass canopy, the smaller gable with the pink glazed attic, a dormer, then the tall pointed gable above the arched
terrace bay. `along` runs east-north-east with the north facade (bearing 70), `out` runs south, into the garden; the
north facade is at out = -6.
"""


def draw(h):
    s = h.site(70)
    part = h.part
    p = []
    # The main body under a hipped slate roof, and its front strip to the west of the small gable.
    p.append(part(s.box(-10.6, 10.6, -4.5, 8.3), 0, 14.5, 4.5, 'hipped'))
    p.append(part(s.box(-10.6, -0.4, -5.9, -4.5), 0, 10.0))
    # The east wing: lower, with its own hipped roof; the glass canopy over the door on the street side.
    p.append(part(s.box(5.2, 10.6, -4.5, 3.0), 0, 13.0, 3.0, 'hipped'))
    p.append(part(s.box(6.0, 9.0, -6.0, -4.5), 2.6, 3.0))
    # The small gable with the pink glazed attic, its end to the street (ridge running back into the house).
    p.append(part(s.box(-0.4, 5.2, -7.3, 2.0), 0, 15.0, 5.0, 'gabled'))
    # The dormer between the two gables.
    p.append(part(s.box(-3.2, -0.6, -6.2, -2.0), 9.5, 13.0, 2.5, 'gabled'))
    # The tall west gable over the studio's arched window, its steep roof starting at the first floor.
    p.append(part(s.box(-10.6, -3.2, -6.0, 3.5), 0, 18.5, 9.0, 'gabled'))
    # The raised terrace in front of the arched bay, with its stair down to the garden.
    p.append(part(s.box(-10.0, -3.4, -8.6, -6.0), 0, 1.4))
    # Chimney stacks: beside the west gable, behind its apex, and between the small gable and the dormer.
    p.append(part(s.box(-11.4, -10.6, -0.5, 0.5), 0, 19.0))
    p.append(part(s.box(-6.4, -5.6, 3.5, 4.3), 12.0, 19.5))
    p.append(part(s.box(-1.0, -0.2, -2.0, -1.2), 12.0, 17.6))
    p.append(part(s.box(4.0, 4.8, 4.0, 4.8), 12.0, 16.8))
    outline = [[6.1637053, 48.68549], [6.1638362, 48.6855238], [6.1638436, 48.6855379], [6.163879, 48.6855461],
               [6.1639066, 48.6855412], [6.1639147, 48.6855283], [6.1639278, 48.6855314], [6.1639837, 48.6855446],
               [6.1640066, 48.685504], [6.1640331, 48.685457], [6.1640165, 48.6854526], [6.1640272, 48.6854329],
               [6.1639345, 48.6854094], [6.1639304, 48.6854147], [6.1638432, 48.6853894], [6.1638317, 48.6854068],
               [6.1637632, 48.6853894], [6.1637425, 48.6854254], [6.1637263, 48.6854536], [6.1637053, 48.68549]]
    # Its mark: the north facade, the small gable at left and the tall pointed gable over the arched bay at right.
    mark = ['........#..',
            '.......###.',
            '..#...#####',
            '.###..##.##',
            '#####.#...#',
            '#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '######...##',
            '######...##']
    # Seen from the street, as in the photographs: the camera looks south-south-east at the north facade.
    return {'o': [outline], 'p': p, 'v': 160, 'g': mark}
