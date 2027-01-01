"""Faisalabad Arts Council: the Nusrat Fateh Ali Khan Auditorium, in Iqbal Park off Race Course Road. The brick
house of the Punjab Council of the Arts in Faisalabad, with the hall named after the singer.

From photographs of the front across the forecourt, the hall's name in letters on the upper block (and, in one, the
council's name above it), and Esri's imagery. A two-storey brick front of nine bays, arcaded on both levels, the
upper arches open to the sky over a terrace; behind it the windowless block of the hall, its middle a little
higher than its two shoulders; a lower stage end behind. Only the hall's roof is in OpenStreetMap (way 1385875677);
the rest of the plan is measured on the imagery, where the forecourt shadow marks the front wall. Heights are read
from people at the foot of the front: the front about five people high, the hall about one and two thirds of that
in the view from far back. The sides and the back are known only from above.
`along` runs north-east with the front, `out` runs south-east, into the building, from the pin (its east corner).
"""


def draw(h):
    s = h.site(42)
    part = h.part
    p = []
    # The front: the ground floor under the terrace, the arcaded wall on the forecourt, the two side walls.
    p.append(part(s.box(-43.0, -1.0, 1.0, 21.0), 0, 4.6))
    p.append(part(s.box(-43.0, -1.0, 1.0, 2.6), 4.6, 9.0))
    p.append(part(s.box(-43.0, -41.4, 2.6, 21.0), 4.6, 9.0))
    p.append(part(s.box(-2.6, -1.0, 2.6, 21.0), 4.6, 9.0))
    # The hall: two shoulders and the higher middle.
    p.append(part(s.box(-37.1, -6.2, 21.0, 44.8), 0, 13.6))
    p.append(part(s.box(-32.0, -11.3, 21.0, 44.8), 13.6, 15.0))
    # The low strips beside the hall and the stage end.
    p.append(part(s.box(-43.0, -37.1, 21.0, 50.0), 0, 4.6))
    p.append(part(s.box(-6.2, -1.0, 21.0, 50.0), 0, 4.6))
    p.append(part(s.box(-37.1, -6.2, 44.8, 50.5), 0, 8.0))
    mark = ['...#####...',
            '..#######..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    o = [s.box(-43.0, -1.0, 1.0, 50.5)]
    # From the forecourt on the north-west, square on.
    return {'o': o, 'p': p, 'v': 132, 'g': mark}
