"""ARKEN Museum of Contemporary Art, Skovvej 100, Ishøj (Søren Robert Lund, competition 1988, opened 15 March 1996;
entrance hall and sculpture gallery by Lund and workshops on the north side by C.F. Møller, 2008-09).

The building is a stranded ship in the dunes of Køge Bugt Strandpark: one long "art axis", 150 m long by the museum's
own figure, runs west to east and ends at the west in the prow, a pointed concrete wall that rises to a tip and leans
out over the plaza. The glazed entrance hall of 2009 sits in the angle south of the prow, a plain grey gallery box beside
it, a long glazed passage runs off to the south-east toward the bay, and lower two-storey blocks (offices, café,
workshops) line the north side. The "Art Island" of the 2010s is landscape (LYTT Architecture: canals and five bridges
that make the site an island), not a building; nothing is drawn for it.

Sources: OpenStreetMap way 25545183 (name Arken, wikidata Q673346), whose north and east edges are kept; Esri World
Imagery at zoom 19, from which the axis, the prow, the entrance hall, the box and the glazed passage were traced (OSM
leaves the prow and most of the entrance hall out); Wikimedia Commons photographs "ARKEN Museum of Modern Art
(19174110459).jpg", "(19174110250).jpg" and "(19174110024).jpg" (the entrance side from the plaza and from across the
canal), "Arken Museum.jpg", "Arken, Ishøj 2017-10-15.jpg", "Arken Museum for Moderne Kunst.jpg" (the prow from the
north-west before 2009) and "Ext8.jpg" (the whole north side from the canal, the wall rising westward to the tip).
Published: the 150 m axis, the opening and extension dates. Estimated from the photographs: the prow's tip about 20 m
(two and a half times the two-storey north block, about 8 m), its wall falling to about 11.5 m where the entrance hall
ends and to 8.5 m along the eastern half; the entrance hall 8 m; the grey box 10.5 m; the glazed passage 6 m.

Coordinates are written as metres east and north of the pin, through a frame with `along` = east and `out` = south.
The axis runs at bearing 93.5; its north wall follows n = 1.8 - 0.06 (e + 92).
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def R(pts):
        return s.ring([(e, -n) for e, n in pts])

    def north(e):                    # the axis's north wall
        return 1.8 - 0.06 * (e + 92)

    def wall_top(e):                 # the prow wall's top: steep over the entrance, then gentle
        if e <= -60:
            return 20.0 - 8.5 * (e + 103) / 43
        if e <= 15:
            return 11.5 - 3.0 * (e + 60) / 75
        return 8.5

    AXIS = 93.4                      # the bearing the wall's top falls toward
    p = []

    # The prow: a triangle in plan pointing west, its upper half leaning out 2.5 m over the plaza.
    p.append(part(R([(-102.0, -1.5), (-92.0, north(-92)), (-92.0, north(-92) - 5.0)]), 0, 12.0))
    p.append([[R([(-104.5, -1.2), (-92.0, north(-92)), (-92.0, north(-92) - 5.0)])], 12.0, 20.0,
              round(20.0 - wall_top(-92), 2), 'skillion', AXIS, 0])

    # The wall of the art axis, 5 m thick in plan, its top falling east in slices.
    cuts = [-92, -80, -70, -60, -40, -20, 0, 15]
    for a, b in zip(cuts, cuts[1:]):
        hi, lo = round(wall_top(a), 2), round(wall_top(b), 2)
        ring = R([(a, north(a)), (b, north(b)), (b, north(b) - 5.0), (a, north(a) - 5.0)])
        p.append([[ring], 0, hi, round(hi - lo, 2), 'skillion', AXIS, 0])
    p.append(part(R([(15, north(15)), (75, north(75)), (75, north(75) - 5.0), (15, north(15) - 5.0)]), 0, 8.5))

    # The gallery side of the axis, south of the wall, and the roofs between it and the box.
    p.append(part(R([(5, north(5) - 5.0), (75, north(75) - 5.0), (75, north(75) - 10.5), (5, north(5) - 10.5)]), 0, 7.0))
    p.append(part(R([(-50, north(-50) - 5.0), (5, north(5) - 5.0), (5, -15.5), (-47, -17.5)]), 0, 7.0))

    # The glazed entrance hall of 2009, in the angle between the prow and the box; its glass front faces the plaza.
    p.append(part(R([(-93.0, north(-93) - 5.0), (-50, north(-50) - 5.0), (-47, -17.5), (-79.5, -21.8), (-91, -14)]), 0, 8.0))

    # The grey gallery box beside the entrance, and the lower block behind it toward the passage.
    p.append(part(R([(-80.5, -22.0), (-47, -17.5), (-36, -24), (-29, -40), (-32, -47.5)]), 0, 10.5))
    p.append(part(R([(-47, -17.5), (27, -15.5), (-22, -46.0), (-32, -47.5), (-29, -40), (-36, -24)]), 0, 6.5))

    # The long glazed passage running south-east toward the bay, its glass roof falling toward the water.
    p.append(part(R([(-24, -46.5), (27, -15.5), (35, -16.5), (-14, -50.5)]), 0, 4.0))
    p.append([[R([(-24, -46.5), (27, -15.5), (35, -16.5), (-14, -50.5)])], 4.0, 6.0, 2.0, 'skillion', 146, 0])

    # The low block at the east end of the axis, on the bay side.
    p.append(part(R([(53.3, -14.6), (77.3, -12.7), (79.4, -22.2), (74.1, -23.3), (75.3, -29.0), (57.9, -33.2)]), 0, 6.0))

    # The north side: two-storey blocks as OpenStreetMap outlines them, about 8 m, with a taller block and plant rooms.
    p.append(part(R([(-62.0, north(-62)), (-63.8, 10.3), (-51.1, 13.4), (-29.2, 19.0), (-26.4, 7.6),
                     (-26.4, north(-26.4))]), 0, 8.0))
    p.append(part(R([(-26.4, north(-26.4)), (73.0, north(73)), (73.2, -2.0), (70.5, 3.1), (73.2, 4.5), (71.1, 13.0),
                     (82.9, 16.0), (81.4, 21.8), (92.9, 24.7), (89.6, 38.1), (91.6, 38.6), (90.1, 44.6), (84.4, 43.1),
                     (84.9, 41.2), (59.6, 34.9), (56.7, 46.7), (39.3, 42.3), (37.8, 48.4), (20.0, 43.9), (22.9, 32.2),
                     (-0.5, 26.4), (-1.8, 31.7), (-19.4, 27.3), (-15.1, 10.4), (-26.4, 7.6)]), 0, 8.0))
    p.append(part(R([(22.9, 32.2), (20.0, 43.9), (37.8, 48.4), (39.3, 42.3), (56.7, 46.7), (59.6, 34.9), (58.0, 24.0),
                     (25.0, 22.0)]), 8.0, 10.0))
    p.append(part(R([(25.5, 23.5), (31.5, 24.5), (29.5, 9.0), (23.5, 8.5)]), 8.0, 10.5))
    p.append(part(R([(65.0, 35.5), (84.0, 35.5), (84.0, 28.0), (65.0, 28.0)]), 8.0, 10.0))

    # The ground: OpenStreetMap's outline, with the prow and the entrance hall added at the west and the passage
    # straightened at the south.
    outline = [(-62.2, 3.7), (-63.8, 10.3), (-51.1, 13.4), (-50.6, 12.0), (-46.6, 14.3), (-29.2, 19.0), (-26.4, 7.6),
               (-15.1, 10.4), (-19.4, 27.3), (-1.8, 31.7), (-0.5, 26.4), (22.9, 32.2), (20.0, 43.9), (37.8, 48.4),
               (39.3, 42.3), (56.7, 46.7), (59.6, 34.9), (84.9, 41.2), (84.4, 43.1), (90.1, 44.6), (91.6, 38.6),
               (89.6, 38.1), (92.9, 24.7), (81.4, 21.8), (82.9, 16.0), (71.1, 13.0), (73.2, 4.5), (70.5, 3.1),
               (73.2, -2.0), (74.5, -1.0), (75.2, -3.1), (78.8, -1.7), (80.0, -3.8), (84.5, -2.8), (86.0, -8.6),
               (77.3, -12.7), (79.4, -22.2), (74.1, -23.3), (75.3, -29.0), (57.9, -33.2), (53.3, -14.6), (45.1, -15.4),
               (35.0, -16.5), (-14.0, -50.5), (-24.0, -46.5), (-32.0, -47.5), (-80.5, -22.0), (-91.0, -14.0),
               (-93.0, north(-93) - 5.0), (-102.0, -1.5), (-92.0, north(-92)), (-71.5, 1.7)]
    o = R(outline)

    # Its mark: the prow seen from the plaza, leaning out at its tip, its wall falling over the entrance to the box.
    mark = ['#..........',
            '##.........',
            '###........',
            '.###.......',
            '.####......',
            '.#####.....',
            '.######.###',
            '..#########',
            '..#########',
            '..#########',
            '###########']
    # Seen as in the photographs from the plaza and across the canal: the camera looks north-east at the prow's
    # south face, the glass entrance hall and the grey box.
    return {'o': [o], 'p': p, 'v': 45, 'g': mark}
