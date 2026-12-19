"""Collection Lambert, 5 rue Violette, Avignon: two 18th-century town houses joined as one museum. The Hotel de
Caumont (begun 1720 by Jean-Baptiste Franque, halted by the plague, finished to plans by his son Francois II Franque,
1751; converted by Rudy Ricciotti for the museum's opening in 2000) and, to the west, the Hotel de Montfaucon (also
18th century), joined to it by new white windowless buildings by Berger & Berger (Cyrille and Laurent Berger),
2012 to 2015.

There is no mapped file for this record; OpenStreetMap (read from the API) maps the two houses as two outlines that
share an edge, both from the cadastre: 'Collection Lambert' (alt_name Hotel de Caumont, 2 levels, way 83774997) and
'Hotel de Montfaucon' (3 levels, way 83752591), with no heights. Their rings are kept here, written in metres.
The massing was read from satellite imagery (Esri World Imagery, zoom 19) and photographs: Wikimedia Commons
"Hotel Caumont 2.JPG" and "Hotel Caumont 3.JPG" (two-storey ashlar fronts with tall French windows, a central
pediment, a low Provencal tile roof, a lawn before the pedimented range) and "Avignon Hotel de Montfaucon.jpg" (an old
photograph), and Berger & Berger's own photographs (divisare, Dezeen: the open courts with white marble walls, the
atrium with its spiral stair). Caumont is a hotel between court and garden: the corps de logis is the south range,
with the cour d'honneur (two great plane trees) to the north, opening on the rue Violette through a gateway between
two low ranges with curved quadrant walls, and the wooded garden to the south towards the boulevard Raspail; a gallery
wing runs on the east side, with a long roof light in its roof. Montfaucon is an L of a west range on the side street
and a south range with a pediment over the lawn; on the rue Violette side of its court stands the new high gallery
(Dezeen: 5.5 m clear, a coffered ceiling with a grid of square roof lights, seen from above as a white grid), and
between the two houses' courts runs the new middle block; at its south end the atrium, lit only by its 4 m oculus,
which shows from the air as a ring in a dark flat roof.

Published: the 4 m oculus, the 5.5 m clear height of the high gallery, the two and three levels OpenStreetMap
gives. Plan positions are taken from the mapped outlines and placed against the imagery. Estimated from the
photographs: the eaves of the two-storey ranges at 12 m (tall ground floor, tall first floor, entablature) and
their hipped tile roofs about 3.5 m high; the low ranges on the rue Violette at 6 and 9 m; the new blocks at 10 m
(the marble walls of the courts read about three panels high) and the atrium at 12 m.
`along` runs east-south-east (bearing 108), with the rue Violette; `out` runs south-south-west, from the street
(out = -25) to the garden fronts (out = 15). The pin is at along 0, out 0, at the junction of the middle block and
the atrium, on the building.
"""


def draw(h):
    s = h.site(108)
    part = h.part
    p = []

    def add(pts, base, top, roof=0, shape='flat'):
        p.append(part(s.ring(pts), base, top, roof, shape))

    # Hotel de Caumont.
    # The corps de logis, between the court and the wooded garden, with its small avant-corps on the garden side.
    add([(4.8, -1.6), (46.1, -5.2), (43.6, 11.8), (6.1, 15.6)], 0, 15.5, 3.5, 'hipped')
    add([(19.8, 11.0), (30.0, 10.0), (30.0, 13.2), (28.2, 15.6), (22.3, 16.3), (19.8, 14.2)], 0, 13.5, 1.5, 'hipped')
    # The east gallery wing.
    add([(42.5, -20.5), (52.4, -20.9), (54.1, 5.4), (44.8, 6.2)], 0, 14.0, 3.0, 'hipped')
    # The two ranges on the rue Violette either side of the gateway: the east one, and the lower west one.
    add([(27.6, -25.8), (51.1, -27.1), (52.0, -20.5), (31.4, -18.5)], 0, 11.5, 2.5, 'hipped')
    add([(-9.0, -24.1), (15.9, -25.7), (13.0, -17.3), (-8.0, -16.6)], 0, 8.0, 2.0, 'hipped')

    # Hotel de Montfaucon.
    # The west range on the side street, and the south range with its pediment over the lawn.
    add([(-43.3, -22.1), (-29.0, -22.6), (-27.4, 0.4), (-37.8, 1.5)], 0, 15.0, 3.0, 'hipped')
    add([(-37.8, 1.5), (-7.2, -1.8), (-5.3, 9.3), (-35.2, 15.2)], 0, 15.0, 3.0, 'hipped')

    # Berger & Berger's blocks (2015): the high gallery on the rue Violette side of the Montfaucon court, its grid of
    # roof lights standing a little above the roof, the middle block between the two courts, and the atrium.
    add([(-29.0, -22.6), (-11.0, -24.0), (-11.0, -15.6), (-28.4, -15.0)], 0, 10.0)
    add([(-26.5, -21.8), (-12.0, -22.9), (-12.0, -18.0), (-26.2, -17.3)], 10.0, 10.8)
    add([(-11.0, -24.0), (-9.0, -24.1), (-8.0, -16.6), (-11.0, -15.6)], 0, 10.0)
    add([(-9.8, -16.6), (-4.0, -16.8), (-4.0, -1.5), (-7.2, -1.8)], 0, 10.0)
    add([(-7.2, -1.8), (6.0, -1.6), (5.3, 10.0), (1.4, 14.1), (-5.1, 11.4), (-5.3, 9.3), (-6.2, 3.7)], 0, 12.0)
    p.append(part(s.circle(-1.0, 7.0, 2.0, 24), 12.0, 12.3))

    caumont = s.ring([(15.9, -25.7), (-11.1, -24.0), (-9.8, -16.6), (-7.2, -1.8), (-6.2, 3.7), (-5.3, 9.3),
                      (-5.1, 11.4), (1.4, 14.1), (5.3, 10.0), (6.1, 15.6), (19.8, 14.2), (22.3, 16.3), (28.2, 15.6),
                      (30.0, 13.2), (43.6, 11.8), (43.0, 6.3), (48.0, 6.0), (54.1, 5.4), (53.6, -4.0), (53.0, -14.2),
                      (52.4, -20.9), (51.1, -27.1), (27.6, -25.8), (26.7, -23.3), (29.7, -22.0), (31.4, -18.4),
                      (43.2, -19.1), (46.1, -5.2), (34.6, -4.2), (32.3, -2.3), (16.5, -0.7), (13.7, -2.2),
                      (2.0, -1.5), (0.9, -16.5), (12.8, -17.3), (13.4, -20.4), (16.0, -22.6)])
    montfaucon = s.ring([(-11.1, -24.0), (-18.2, -23.7), (-24.9, -22.5), (-31.1, -22.6), (-43.3, -22.1),
                         (-37.1, 4.7), (-35.2, 15.2), (-5.3, 9.3), (-6.2, 3.7), (-7.2, -1.8), (-27.0, 1.8),
                         (-30.4, -13.4), (-25.9, -13.6), (-9.8, -16.6)])

    mark = [
        '.....#.....',
        '...#####...',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
    ]
    # The camera looks south-south-west from the rue Violette, into the cour d'honneur.
    return {'o': [caumont, montfaucon], 'p': p, 'v': 198, 'g': mark}
