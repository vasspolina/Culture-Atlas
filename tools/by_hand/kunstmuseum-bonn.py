"""Kunstmuseum Bonn, Bonn (Axel Schultes for BJSS, with Jurgen Pleuser; competition 1985, built 1988 to 1992).

A square block about 93 m a side (OpenStreetMap; the plan is published only as "square"), cut by a glazed diagonal
that runs from the south corner, past the round stair hall at the centre, to the north-west front, with an open court
along the Helmut-Kohl-Allee (north-east) side, a wedge-shaped open court at the south corner, and on the Museumsplatz
(south-east) front the famous flat roof slab carried on slender round columns over the entrance and the cafe. Sources:
German Wikipedia (square plan, diagonal axes, round stair hall), the Commons photographs "Kunstmuseum Bonn-9592.jpg"
(the slab and its columns from the Museumsplatz), "Kunstmuseum Bonn, Eingangsbereich-2633.jpg", "Kunstmuseum Bonn
(1).jpg" (the court under the slab, seen from the Bundeskunsthalle roof) and "Kunstmuseum exterior 1.jpg" (the open
court), and Esri aerial imagery, which shows the skylight fields, the diagonal, the stair drum, both courts, the slab
and the light discs above its columns.
OpenStreetMap's outline (relation 1517495) is right and is kept: the square, the north-east court and a light well as
holes, the wedge court cut out of the south corner. OpenStreetMap gives no height. All heights are estimates: the roof
and the slab at 12.5 m (the slab's underside about 11.3 m, scaled from a bicycle beside a column in the photograph from
the Bundeskunsthalle roof), skylight fields 1 m above the roof, the glazed diagonal kept 1.5 m below it so the cut
reads, the stair drum 1.5 m above the roof (its height is not seen in any view), the low entrance and cafe block under
the slab at 5.5 m (its roof is the terrace with the railing seen in the photographs). The slab's plan follows the
aerial view; its columns stand at the light discs the aerial view shows (11 of them, 0.8 m across, estimated).
The Bundeskunsthalle across the Museumsplatz is a separate building (bundeskunsthalle.py) and is left out.
`along` runs up the north-west front from the west corner to the north corner; `out` runs into the building, to the
south-east, so the Museumsplatz front with the slab is at out = 93.3.
"""


def draw(h):
    s = h.site(53.0, 50.7153032, 7.1199694)        # the west corner
    part = h.part
    # The mapped outline (OpenStreetMap), in along/out: the square with the wedge court and the stairs under the slab
    # on the Museumsplatz side; the north-east court; the light well.
    outer = [(93.3, 93.3), (29.8, 93.3), (29.7, 92.1), (36.1, 86.9), (31.3, 87.9), (29.9, 87.3), (29.6, 86.1),
             (30.6, 84.7), (31.8, 84.4), (38.1, 83.6), (38.5, 82.4), (29.1, 82.7), (35.1, 76.6), (46.6, 76.7),
             (47.6, 77.1), (48.3, 77.9), (48.6, 79.5), (46.7, 81.3), (66.0, 75.8), (26.4, 75.1), (26.1, 70.0),
             (26.6, 62.3), (-0.2, 90.3), (0, 0), (93.3, -0.3), (93.2, 10.1)]
    court = [(88.0, 62.3), (88.0, 10.2), (88.0, 1.9), (62.7, 27.2), (74.6, 27.2), (75.1, 68.9), (78.7, 66.3),
             (82.8, 64.1), (85.4, 63.0)]
    well = [(12.7, 12.5), (12.6, 24.8), (25.0, 24.9), (25.1, 12.6)]
    outline = [s.ring(outer), s.ring(court), s.ring(well)]
    roof = 12.5
    p = []
    # The galleries west of the diagonal: a triangle from the west corner, with the light well open.
    west = [(0, 0), (84.5, 0), (-0.2, 90.3)]
    p.append([[s.ring(west), s.ring(well)], 0, roof, 0, '', None, 0])
    # The galleries east of the diagonal, between the court and the slab.
    east = [(62.7, 27.2), (74.8, 27.2), (74.8, 74.0), (26.4, 74.0), (26.6, 62.3)]
    p.append(part(s.ring(east), 0, roof))
    # The glazed diagonal between them, narrowing to the point of the wedge court.
    p.append(part(s.ring([(84.5, 0), (88.0, 0), (88.0, 1.9), (26.6, 62.3)]), 0, roof - 1.5))
    # The narrow wing along the Helmut-Kohl-Allee, beyond the court.
    p.append(part(s.box(88.0, 93.3, 0, 93.3), 0, roof))
    # Skylight fields on the gallery roofs (the white strips of the aerial view), inset from the edges.
    for ring in ([(3, 3), (40, 3), (40, 10), (10, 10), (10, 30), (3, 30)],
                 [(42, 3), (76, 3), (49, 31), (42, 31)],
                 [(3, 32), (28, 32), (28, 57), (3, 80)],
                 [(30, 12), (40, 12), (40, 40), (30, 50)],
                 [(64, 30), (72, 30), (72, 71), (38, 71), (38, 58)]):
        p.append(part(s.ring(ring), roof, roof + 1.0))
    # The round stair hall on the diagonal at the centre, its drum above the roof.
    p.append(part(s.circle(43.3, 44.0, 5.0, 24), 0, roof + 1.5))
    # The low entrance and cafe block under the slab, its roof a terrace.
    p.append(part(s.ring([(29.0, 74.0), (74.8, 74.0), (74.8, 84.0), (48.0, 84.0), (38.5, 82.4), (29.0, 82.7)]),
                  0, 5.5))
    # The roof slab over the Museumsplatz front and the mouth of the court.
    slab = [(29.8, 93.3), (88.0, 93.3), (88.0, 62.3), (85.4, 63.0), (82.8, 64.1), (78.7, 66.3), (75.1, 68.9),
            (74.8, 74.0), (55.0, 74.0), (48.9, 79.2), (30.7, 82.5)]
    p.append(part(s.ring(slab), 11.3, roof))
    # Its columns, at the light discs seen from above.
    for a, o in ((36.0, 90.3), (38.9, 91.3), (58.4, 90.6), (59.7, 79.6), (63.5, 87.8), (67.6, 88.7), (69.7, 89.9),
                 (70.0, 92.2), (73.9, 85.4), (86.2, 75.3), (87.6, 73.6)):
        p.append(part(s.circle(a, o, 0.4, 10), 0, 11.3))
    # Its mark: the thin roof slab tapering to a point, on slender columns, over the low block.
    mark = ['##.........',
            '#######....',
            '###########',
            '#..#..#..#.',
            '####..#..#.',
            '####..#..#.',
            '####..#..#.']
    # From the Museumsplatz, looking north-west at the slab and its columns.
    return {'o': outline, 'p': p, 'v': 320, 'g': mark}
