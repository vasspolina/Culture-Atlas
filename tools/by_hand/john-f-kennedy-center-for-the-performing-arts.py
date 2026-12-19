"""John F. Kennedy Center for the Performing Arts, Washington (Edward Durell Stone, opened 1971; the REACH, Steven Holl
Architects with BNIM, 2019).

A long white marble box on the Potomac, ringed by slender bronze columns under a deep flat canopy, with a set-back roof
terrace storey under a second, thinner roof slab. OpenStreetMap maps it well (way 66418634 and its parts): the walls,
the canopy at 21 to 22 m, the set-back storey at 22 to 29 m, the top slab at 29 to 30 m, a small rooftop box to 32 m
and some sixty 1 m columns. Here those volumes are kept at their mapped positions and heights; the walls lose a 1.8 m
gabled roof that no photograph shows (they stop flat under the canopy), and only every second column is drawn, on the
same lines, so the colonnade reads without some sixty parts. The river terrace on the west side is a low slab. South
of the building the three REACH pavilions stand on their mapped outlines (OSM ways 1019782779 to 1019782781); the rest
of the REACH lies under its grass slope and is not drawn. The outline `o` is the main building's mapped outline only
(with its west terrace): it is one polygon, so the pavilions are left out of it.

Published: 100 ft (30 m) high, 630 ft (190 m) long, 300 ft (91 m) wide (Wikipedia), which the mapped walls match
(192 by 92 m). Estimated: the pavilions' heights, from an aerial photograph of the REACH (Dezeen, 2019; Richard
Barnes): Skylight about 10 m, Welcome and River about 7 m. Views seen: that aerial from the south, and the river
facade from across the Potomac (Wikimedia Commons, "Kennedy Center - panoramio.jpg").

`along` runs north, up the river facade from the Concert Hall end to the Eisenhower Theater end; `out` runs east, from
the river to the entrance plaza. The building is centred at along 0, out 0.
"""


def draw(h):
    s = h.site(0, 38.8959005, -77.0556725)
    part = h.part
    p = []
    # The marble walls, to the underside of the canopy.
    p.append(part(s.box(-96.1, 96.1, -45.9, 45.9), 0, 21.0))
    # The canopy, overhanging the walls by about 9.6 m all round.
    p.append(part(s.box(-105.7, 105.7, -55.5, 55.5), 21.0, 22.0))
    # The set-back roof terrace storey, its overhanging top slab, and the rooftop box.
    p.append(part(s.box(-85.6, 85.5, -34.9, 34.8), 22.0, 29.0))
    p.append(part(s.box(-91.2, 91.7, -40.5, 40.8), 29.0, 30.0))
    p.append(part(s.box(-19.0, 19.1, 11.6, 33.5), 30.0, 32.0))
    # The columns under the canopy edge: every second one of those mapped, 1 m square, up to the canopy.
    def column(a, o):
        p.append(part(s.box(a - 0.5, a + 0.5, o - 0.5, o + 0.5), 0, 21.0))
    for i in range(-5, 6):
        a = 18.4 * i
        column(a, -50.5)
        column(a, 50.6)
    for o in (-50.5, -30.3, -10.1, 10.1, 30.3, 50.6):
        column(-100.9, o)
        column(101.0, o)
    # The river terrace along the west side.
    p.append(part(s.box(-105.7, 105.7, -70.2, -45.9), 0, 1.0))
    # The REACH pavilions, on their mapped outlines.
    welcome = [[-77.055501, 38.8945336], [-77.0555079, 38.8944786], [-77.0554516, 38.8944118], [-77.0551726, 38.8944828],
               [-77.0551243, 38.894489], [-77.0551243, 38.8945329], [-77.055501, 38.8945336]]
    skylight = [[-77.0559198, 38.8942611], [-77.0555446, 38.8942602], [-77.0554247, 38.8941165], [-77.0556137, 38.8941248],
                [-77.0556156, 38.8941382], [-77.0556723, 38.8941399], [-77.0557516, 38.8941361], [-77.0558412, 38.8941317],
                [-77.055921, 38.8941279], [-77.0559198, 38.8942611]]
    river = [[-77.0557346, 38.8937578], [-77.0556552, 38.8937867], [-77.0554466, 38.8935485], [-77.0555689, 38.8934997],
             [-77.0557346, 38.8937578]]
    p.append(part(welcome, 0, 7.0))
    p.append(part(skylight, 0, 10.0))
    p.append(part(river, 0, 7.0))
    outline = [[[-77.0550405, 38.8949496], [-77.0564829, 38.8949531], [-77.0564754, 38.8968528],
                [-77.055033, 38.8968494], [-77.0550405, 38.8949496]]]
    # Its mark: the top slab over the roof terrace storey, the canopy, the colonnade, the terrace.
    mark = ['.#########.',
            '..#.#.#.#..',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########']
    # Seen from the Potomac to the west-south-west: the river facade, with the south end and the REACH.
    return {'o': outline, 'p': p, 'v': 70, 'g': mark}
