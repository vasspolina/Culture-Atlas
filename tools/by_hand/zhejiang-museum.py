"""Zhejiang Provincial Museum, Gushan site, Hangzhou (main exhibition hall of the 1993 rebuilding; architect not found).

The record is the museum's Gushan (Solitary Hill) site on Gushan Road by West Lake, rebuilt and enlarged in 1993 as a
group of Jiangnan-style halls joined by covered walks, with the Wenlan Pavilion compound to the west and the Zhejiang
West Lake Gallery to the east. The pin (the OpenStreetMap museum node) sits on the group's main hall, the one seen from
the south gate: a three-storey hall in grey tile and red-brown timberwork, with a deep eave over the second floor, a
set-back top storey under a hipped roof with a gable raised at its middle, and a gabled porch in front. OpenStreetMap
maps only flat outlines with no heights (ways 548331879, the hall, and 548331884, the walk and porch in front of it);
those rings are kept here. The heights are estimates from photographs on Wikimedia Commons (the front from the south
gate, 2012 and 2024; the front and east side from the lawn to the south-east, 2012): ground floor to about 5 m, second
floor eave at 10 m, top storey walls to 13.5 m, ridge at about 16.5 m and the middle gable at about 18 m. No height or
plan dimension is published that I found. `along` runs east-north-east along the front (bearing 75.5); `out` runs
south-south-east, out of the front towards the lake; the hall stands between out = -8 and out = 11.
"""


def draw(h):
    s = h.site(75.5)
    part = h.part
    hall = s.ring([(-20.0, -7.7), (-20.4, 10.7), (16.3, 10.8), (16.6, -7.9)])
    walk = s.ring([(-22.8, 17.9), (-7.0, 18.0), (-6.5, 16.1), (-4.3, 16.3), (-4.3, 10.8), (0.8, 10.8), (0.7, 16.1),
                   (2.8, 16.2), (3.0, 18.5), (13.2, 18.9), (13.4, 14.2), (23.6, 14.6), (23.6, 24.3), (-11.7, 24.2),
                   (-11.7, 20.9), (-22.8, 20.6)])
    p = []
    # The hall to the second-floor eave, with the eave standing out round it.
    p.append(part(hall, 0, 10.0))
    p.append(part(s.box(-21.8, 18.2, -9.4, 12.4), 9.4, 10.4, 0.6, 'hipped'))
    # The covered walk along the front, under a low lean-to roof.
    p.append(part(walk, 0, 4.2))
    # The porch at the door, under its own roof.
    p.append(part(s.box(-8.5, 5.1, 10.8, 19.0), 0, 7.5, 2.5, 'hipped'))
    # The set-back top storey under a hipped roof, and the gable raised at its middle, facing the lake.
    p.append(part(s.box(-17.0, 13.6, -5.5, 8.4), 10.4, 13.5))
    p.append(part(s.box(-18.6, 15.2, -7.0, 9.9), 13.5, 16.5, 3.0, 'hipped'))
    p.append(part(s.box(-8.2, 4.8, -6.0, 10.6), 13.5, 18.0, 4.5, 'gabled'))
    # Its mark: the front, with the middle gable, the two eaves and the porch.
    mark = ['.....#.....',
            '....###....',
            '#.#######.#',
            '.#########.',
            '..#.#.#.#..',
            '###########',
            '.#.#.#.#.#.',
            '.#.#####.#.',
            '.#.#...#.#.',
            '###########']
    # Seen from the south gate, looking north-north-west at the front.
    return {'o': [hall, walk], 'p': p, 'v': 345.5, 'g': mark}
