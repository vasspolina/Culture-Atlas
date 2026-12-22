"""Baku Museum of Modern Art, Yusif Safarov Street 5, Khatai district (concept and design by the artist Altay
Sadigzade, opened 20 March 2009).

The record's pin (40.383, 49.877) lies about 1.25 km north-east of the museum. The building is placed from the
OpenStreetMap museum node (4356471292, wikidata Q1678321: 40.37809, 49.86461) and Wikidata's coordinates, which agree,
and from Esri World Imagery: a low block with a gridded glass roof on the east side of the dark glass Baku Palace tower,
its long east front on a paved sculpture plaza beside the avenue, the north end under a band of louvres. OpenStreetMap
maps this block as the north arm of an L tagged "Baku Palace Apartments", 14 levels; the tower itself is the separate
2-level outline to the west, so the tags are swapped there. The tower is not drawn: it is not the museum.

Seen: the entrance photograph on the Azerbaijani Wikipedia ("Bakı Müasir İncəsənət Muzeyi.jpg": a glazed ground floor
with angled mullions, silver diagonal struts and sculptures in front, a dark banded storey over it), Commons views of
the plaza ("Outside - panoramio.jpg", "Good Times - panoramio (1).jpg"), interior photographs of the skylit white hall
and its white staircase (eurasia.travel), and the aerial view. Published: two storeys, white, open plan, metal
structures. Estimated: the plan (east front 54.5 m from OpenStreetMap's edge; depth 22 m at the south and 16 m at the
north from the aerial view, where the tower's top hides the west edge), the heights (ground floor 5 m, upper storey to
10.5 m, the glass roof's ridge 12.5 m) and the struts' places.

`along` runs north-north-west up the east front from its south-east corner; `out` runs east-north-east, out onto the
plaza; the building lies at out < 0.
"""


def draw(h):
    s = h.site(348.4, 40.3780196, 49.8647356)
    part = h.part
    L = 54.5

    def depth(a):                       # the west edge, from 22 m deep at the south to 16 m at the north
        return 22.0 - 6.0 * a / L

    def slab(a0, a1, o_front):
        return s.ring([(a0, -depth(a0)), (a1, -depth(a1)), (a1, o_front), (a0, o_front)])

    p = []
    # The glazed ground floor.
    p.append(part(slab(0, L, 0.0), 0, 5.0))
    # The upper storey, a dark band that runs a little out over the plaza.
    p.append(part(slab(0, L, 1.2), 5.0, 10.5))
    # The glass roof over the hall: a low gabled skylight, ridge running with the front.
    p.append(part(s.ring([(4, -depth(4) + 3), (43, -depth(43) + 3), (43, -2.5), (4, -2.5)]), 10.5, 12.5, 2.0, 'gabled'))
    # The louvres over the north end: thin fins across the roof.
    for i in range(7):
        a = 45.0 + i * 1.4
        p.append(part(s.ring([(a, -depth(a) + 0.5), (a + 0.45, -depth(a) + 0.5), (a + 0.45, 0.8), (a, 0.8)]), 10.5, 11.6))
    # The silver struts on the plaza in front of the entrance, leaning on the front.
    for a in (12.0, 20.0, 28.0, 36.0):
        p.append(part(s.box(a, a + 0.6, 1.8, 2.4), 0, 7.0))
    o = slab(0, L, 0.0)
    # Its mark: the dark upper band over the glazed ground floor and its slanting mullions, struts in front.
    mark = ['....#.#.#..',
            '###########',
            '###########',
            '###########',
            '...........',
            '#.#..#..#.#',
            '#..#.#.#..#',
            '#.#..#..#.#',
            '#..#.#.#..#',
            '###########']
    # From the plaza, as in the photographs: the camera looks west-south-west at the east front.
    return {'o': [o], 'p': p, 'v': 258, 'g': mark}
