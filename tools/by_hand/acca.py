"""ACCA, the Australian Centre for Contemporary Art, 111 Sturt Street, Southbank (Wood Marsh, 2002).

The building is a cluster of rusted-steel volumes with leaning walls and few openings, in the shape of a reversed L
round a sand-coloured courtyard that opens to Sturt Street and has the brick Malthouse Theatre on its south side.
ACCA's galleries take the long north wing, from a sharp prow on Sturt Street eastward; Chunky Move's studios sit
above part of it; the east wing, running south to the Malthouse, holds the theatre's workshops (Playbox in the
architects' drawings). OpenStreetMap outlines the whole as one building (way 45461060) with no heights; the outline
agrees with the roofs in Esri's aerial imagery and is kept as the ground.

Sources: the architects' site plan, plans and photographs on ArchDaily (Gollings, Swalwell, Bennetts); Wikimedia
Commons, "Australian Centre for Contemporary Art-Sturt Street view.jpg", "Australian Center of Contemporary Art
(ACCA)- Entrance.JPG", "- Side.JPG", "- Side 2.JPG" and "- Court Yard.JPG"; the roof blocks traced from Esri World
Imagery at zoom 20. Published: an 8 m gallery ceiling (ACCA's venue hire material). Estimated from people and cars
in the photographs: the Sturt Street front about 9.5 m, level to the prow's tip in the straight-on view; the
low walls to the north forecourt about 7.5 m; the box over the north entrance about 11 m, its underside about
3.3 m; the bar with the solar panels 10 m; the workshop wing 9 m. The prow's sloping canopy over the glass entry,
the leaning of the walls and the triangular blade under the north box are left out or squared off.

Positions are in metres east and north of the pin, read off the imagery and the mapped outline; the pin stands on
the north wing's roof. The red lattice tower north-east of the building is the CityLink tunnel's, not ACCA's, and is
not drawn.
"""

OUTLINE = [(144.9672563, -37.8264385), (144.9673774, -37.8264611), (144.9673811, -37.8263615), (144.9675728, -37.826482),
           (144.967651, -37.8265093), (144.9675792, -37.8266374), (144.967573, -37.8266351), (144.967482, -37.8269405),
           (144.9674756, -37.8270032), (144.9672097, -37.8269863), (144.9671909, -37.8269773), (144.9673063, -37.8267413),
           (144.9673171, -37.8267446), (144.9673505, -37.8266328), (144.9672312, -37.8266106), (144.9672299, -37.8266414),
           (144.967205, -37.8266407), (144.9672024, -37.8267005), (144.9668533, -37.8266909), (144.9668614, -37.8267352),
           (144.9668652, -37.8267417), (144.9667824, -37.8267721), (144.9667786, -37.8267656), (144.9666471, -37.8268011),
           (144.9664986, -37.8268324), (144.9665418, -37.8267744), (144.9666248, -37.8266602), (144.9666047, -37.8266563),
           (144.9666111, -37.8266357), (144.9665982, -37.8266332), (144.9666109, -37.8265922), (144.966792, -37.8265334),
           (144.9667994, -37.8265477), (144.9669953, -37.8264891), (144.9669921, -37.8264749), (144.9670707, -37.826464),
           (144.9670721, -37.8264042), (144.9672104, -37.8264299), (144.9672648, -37.8264101)]


def draw(h):
    s = h.site(0)                      # along = north, out = east
    part = h.part

    def en(pts):                       # a ring from (east, north) pairs
        return s.ring([(n, e) for e, n in pts])

    p = []
    # The west wedge: the Sturt Street front from the north-west corner to the prow at the south-west tip.
    p.append(part(en([(-36.5, -18.1), (-28.0, 7.5), (-15.3, 9.8), (-13.0, -3.5), (-5.2, -6.8)]), 0, 9.5))
    # The bar with the solar panels, running east-north-east from the wedge.
    p.append(part(en([(-13.0, -3.5), (-13.0, 9.4), (17.7, 7.9), (19.6, -4.3), (-5.2, -4.8)]), 0, 10.0))
    # The lower north range behind the forecourt wall, between the wedge and the box.
    p.append(part(en([(-15.3, 9.8), (-11.0, 15.7), (0.4, 19.6), (5.1, 21.6), (12.6, 21.0), (13.0, 8.6), (-13.0, 9.4)]), 0, 7.5))
    # The tall box with the roof lights, the largest gallery; its north edge hangs over the entrance from the forecourt.
    p.append(part(en([(13.0, 21.0), (13.0, 8.6), (19.4, 9.4), (40.0, 5.2), (42.8, 21.4), (31.3, 25.0), (26.5, 24.5)]), 0, 11.0))
    p.append(part(en([(13.4, 21.0), (13.4, 29.2), (26.5, 26.8), (31.3, 28.6), (42.8, 21.4), (31.3, 25.0), (26.5, 24.5)]), 3.3, 11.0))
    # The link between the box and the workshop wing at the head of the courtyard.
    p.append(part(en([(19.6, -4.3), (19.4, 9.4), (40.0, 5.2), (38.9, 3.9), (26.0, 3.9), (25.8, -2.7)]), 0, 8.0))
    # The workshop wing, running south to the Malthouse; its north end, with roof lights, turns towards the forecourt.
    p.append(part(en([(42.8, 21.4), (62.0, 15.8), (58.4, 4.6), (39.7, 4.7)]), 0, 9.0))
    p.append(part(en([(39.7, 4.7), (58.4, 4.6), (50.4, -29.4), (49.8, -36.4), (26.4, -34.5), (24.8, -33.5), (34.9, -7.3)]), 0, 9.0))

    o = [[x, y] for x, y in OUTLINE]
    # Its mark: the Sturt Street front, the blades at its north end and the prow over the glass entry.
    mark = ['..........#',
            '.........##',
            '#.#.######.',
            '#.#.######.',
            '#.#.#####..',
            '#.#.####...',
            '#.#.###.#..',
            '#.#.##..##.',
            '#.#.#...###']
    # Seen from Sturt Street a little south of square: the camera looks east-north-east at the prow and the courtyard.
    return {'o': [o + [o[0]]], 'p': p, 'v': 70, 'g': mark}
