"""National Museum of Albreda (the slavery museum at Albreda and Juffureh): the Maurel Frères building, a trading
house of the 1840s, one storey of rendered brick under a single low gabled roof.

Measured: the plan, from OpenStreetMap (way 261712922, 28.2 by 14.1 m, inside the museum ground mapped as "Maurel
Frères Building"); the Esri aerial (zoom 17 only) shows the long pale roof there. The pin lies about 15 m north-west
of the middle of the building, between it and the square arcaded house next door.
Seen: photographs from Alamy ("Albreda slave museum"), Access Gambia and Africa Image Library, each with the board
"Exhibition on the slave trade" or the plate "Maurel Frères S.A." on the wall: the long front with three arched
double doors and two windows, the gable end behind the statue, the arcaded house to its right in the wider view.
Estimated, from the doors (about 2.8 m, beside visitors) and the gable end square on: the eaves at 4.6 m, the ridge
at 7.8 m.
`along` runs east-north-east along the door front, `out` south-south-east, through the building.
"""


def draw(h):
    s = h.site(60.7, 13.336226, -16.382260)
    part = h.part
    ring = s.box(-14.1, 14.1, -7.05, 7.05)
    p = [part(ring, 0, 4.6),
         part(s.box(-14.3, 14.3, -7.4, 7.4), 4.6, 7.8, 3.2, 'gabled')]
    mark = ['...........',
            '...........',
            '....###....',
            '..#######..',
            '###########',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##...##.#',
            '#.##.#.##.#',
            '###########']
    return {'o': [ring], 'p': p, 'v': 150.7, 'g': mark}
