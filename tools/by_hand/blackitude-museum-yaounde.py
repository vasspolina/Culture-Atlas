"""Blackitude Museum (Musee La Blackitude), Yaounde: an older town building behind the stands of the Boulevard du 20 Mai, altered for
the museum (visit-yaounde.com), its name painted across the front. No architect or date was found.

Which building: OpenStreetMap ties way 420509981 to the museum, and Wikipedia's coordinates fall on it. The photographs agree with it
from above: a rust-coloured roof with one pale box on it, an unmade lane along the front behind the stands, a low neighbour at the
right end, and the white and red tower of the Djeuga Palace beyond that end.

Sources: photographs of the front (Wikipedia; Tripadvisor; discover-cameroon.com), Esri's and Bing's aerial views.
Counted and measured: a low ground storey and two storeys over it. The gate at the right end, taken as 2.1 m, gives 10.9 m from the
ground there to the eaves; the mouldings between the storeys stand at 3.4 and 6.9 m. The plan, 20.3 by 27.5 m, is the mean of the two aerial views, which lean
opposite ways; OpenStreetMap's outline runs 9 m further back, over a yard wall.
Estimated: the roof, sheets of a very low slope, is drawn flat; the back half, under the same roof, is given the same height.
Left out: the balconies, the box on the roof, the yard wall and gate.

`along` runs south-east with the front, `out` south-west, out of it to the lane.
"""


def draw(h):
    s = h.site(135, 3.864206, 11.518345)
    p = [h.part(s.box(-9.0, 11.3, -20.0, 7.5), 0, 10.9),
         h.part(s.box(-9.1, 11.4, -20.6, 8.9), 10.9, 11.3)]      # the roof, carried out over the front
    mark = ['###########',
            '.#########.',
            '.#.##.##.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#########.',
            '.#######.#.',
            '.#######.#.']
    return {'o': [s.box(-9.0, 11.3, -20.0, 7.5)], 'p': p, 'v': 60, 'g': mark}
