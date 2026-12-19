"""Le Confort Moderne, 185 rue du Faubourg du Pont-Neuf, Poitiers (a 19th-century foundry, later the warehouse of an
appliance dealer, "Confort 2000"; arts venue since 1985; rebuilt for the City of Poitiers by Nicole Concordet,
2016 to December 2017, 4,076 m2).

The building is a cluster of industrial sheds on a slope, all under low-pitched metal roofs whose ridges run north-west
to south-east. The main block is three gabled bays about 10 m wide and 40 m long, with skylight strips on their
south-west slopes and a low flat band along the north-east side. At the south-east end of these bays a strip about
16 m deep is roofed with triangular glass facets that zigzag in plan (the "sheds" of the 2017 rebuilding), and beyond
it stands a lower hall of the same bays. A second gabled wing of three bays runs along the south-west side, with a
flat band and a raised box between it and the main block. On the north-west a row of small single-storey rooms
stands across a lane, which is roofed with more glass triangles, as the cadastre maps them. Photographs of the yard
show white painted walls and corrugated cladding.

Sources: the IGN orthophoto (zoom 19, about 0.2 m a pixel), which shows the bays, the skylight strips and both rows
of glass triangles; IGN BD TOPO building heights (the main block 8.0 m to the lowest roof edge, roof top 119.0 m over
ground of 108.8 to 111 m; the south-east hall 6.8 m, its roof top 118.5 m; the north-west part 9.4 m, its roof top
118.9 m); Wikimedia Commons photographs by Xi WEG of the yard (2011 to 2015, before the rebuilding); French
Wikipedia and L'Architecture d'Aujourd'hui for the history and the floor area. The outline is OpenStreetMap's
(cadastre), which matches the orthophoto, and so are the glass triangles (cadastre "roof" ways). Published: the floor
area and the BD TOPO heights. Measured from the orthophoto: the bay widths (7.5, 17.7, 27.8 and 39.3 m out, matching
the cadastre's triangles), the lengths of the bays and wings. Estimated: eaves 7 to 7.5 m and ridges 9 to 9.5 m on the
main bays and the south-west wing, 6 m and 7.5 m on the south-east hall, the flat bands 6 to 7 m, the raised box 8.5 m,
the glass triangles rising 3 to 3.5 m, the row of small rooms 4 m.

`along` runs south-east along the north-east side from the north corner; `out` runs south-west, across the bays.
"""

# OpenStreetMap's outline of the building (way 52404935, from the cadastre) and of the row of small rooms (55138004).
MAIN = [[0.3595371, 46.5730284], [0.3597706, 46.5732133], [0.3599188, 46.5731438], [0.3599548, 46.5731793],
        [0.3600365, 46.5731892], [0.3600388, 46.5731778], [0.3601129, 46.5732073], [0.3601531, 46.5732394],
        [0.3602007, 46.5732109], [0.3602913, 46.5732839], [0.3602802, 46.5732900], [0.3604696, 46.5734350],
        [0.3606361, 46.5733331], [0.3605499, 46.5732649], [0.3604640, 46.5731969], [0.3603655, 46.5731189],
        [0.3603229, 46.5730852], [0.3602912, 46.5731035], [0.3601931, 46.5730254], [0.3603134, 46.5729536],
        [0.3603269, 46.5729638], [0.3603714, 46.5729991], [0.3605590, 46.5731522], [0.3607144, 46.5732742],
        [0.3607926, 46.5733366], [0.3606190, 46.5734420], [0.3606132, 46.5734382], [0.3605305, 46.5734856],
        [0.3604863, 46.5735124], [0.3604098, 46.5735566], [0.3601352, 46.5737122], [0.3600752, 46.5736625],
        [0.3599922, 46.5735938], [0.3599084, 46.5735244], [0.3598269, 46.5734570], [0.3597649, 46.5734056],
        [0.3596612, 46.5734650], [0.3593615, 46.5731374], [0.3594045, 46.5731085]]
ROOMS = [[0.3599545, 46.5738342], [0.3596233, 46.5735565], [0.3597115, 46.5735066], [0.3597621, 46.5735489],
         [0.3598459, 46.5736189], [0.3599294, 46.5736886], [0.3599703, 46.5737228], [0.3600415, 46.5737823]]


def draw(h):
    # The north corner of the building, where the north-east side meets the north-west side.
    s = h.site(130, 46.5737122, 0.3601352)

    def gable(ring, base, top, roof):
        # Ridges run along the bays (north-west to south-east): the slopes fall toward 40 and 220 degrees.
        q = h.part(ring, base, top, roof, 'gabled')
        q[5] = 40
        return q

    def west(o):
        # The slanting south-west end of the building, from (-10.1, 44.4) to (-4.2, 87.1).
        return -10.1 + (o - 44.4) * 5.9 / 42.7

    p = []
    # The low flat band along the north-east side, with its skylights.
    p.append(h.part(s.box(0, 56.3, 0, 7.5), 0, 7))
    # The three gabled bays of the main block, and the narrow flat bay beside them.
    for o0, o1 in ((7.5, 17.7), (17.7, 27.8), (27.8, 39.3)):
        p.append(gable(s.box(0, 39.5, o0, o1), 0, 9.5, 2))
    p.append(h.part(s.box(0, 34.9, 39.3, 44.4), 0, 7.5))
    # The strip roofed with glass at the south-east end of the bays: a low body, and the glass triangles that rise
    # from it (their bases on the main block, their points on the south-east hall).
    p.append(h.part(s.box(39.4, 56.3, 7.5, 44.2), 0, 6))
    for tri in (((39.4, 7.4), (56.5, 7.7), (42.3, 12.4)),
                ((42.3, 12.4), (56.3, 17.7), (41.9, 22.5)),
                ((41.9, 22.5), (56.1, 27.8), (41.6, 33.3)),
                ((41.6, 33.3), (56.0, 39.3), (41.2, 44.2))):
        p.append(h.part(s.ring(tri), 6, 9.2, 3.2, 'pyramidal'))
    # The lower hall at the south-east end, the same bays continued.
    for o0, o1 in ((-0.3, 7.7), (7.7, 17.7), (17.7, 27.8), (27.8, 39.3), (39.3, 49.2)):
        p.append(gable(s.box(56.3, 65.3, o0, o1), 0, 7.5, 1.5))
    p.append(gable(s.box(52.6, 64.8, 49.2, 55.8), 0, 7.5, 1.5))
    # Between the main block and the south-west wing: a flat band, and a raised box on it.
    p.append(h.part(s.ring([(west(44.4), 44.4), (34.8, 44.4), (32.6, 50.3), (31.6, 49.5), (27.6, 54.3),
                            (27.8, 57.0), (west(57.0), 57.0)]), 0, 7))
    p.append(h.part(s.box(22, 32, 44.4, 52), 0, 8.5))
    # The south-west wing: three gabled bays, and the low band at its south-east end.
    for o0, o1 in ((57.0, 67.0), (67.0, 77.0), (77.0, 87.4)):
        p.append(gable(s.ring([(west(o0), o0), (14.1, o0), (14.0, o1), (west(o1), o1)]), 0, 9.4, 2.2))
    p.append(h.part(s.ring([(14.1, 57.0), (27.8, 57.0), (28.0, 59.1), (14.3, 60.5)]), 0, 6))
    # The row of small single-storey rooms across the lane on the north-west.
    rooms = ROOMS + [ROOMS[0]]
    p.append(h.part(rooms, 0, 4))
    # The lane between them: a flat canopy at its north end and three glass triangles, from the rooms up to the block.
    p.append(h.part(s.ring([(0, -1.2), (0, 7.2), (-10.4, 7.2), (-10.5, -1.4)]), 3.6, 4.2))
    for tri in (((0.0, 7.2), (-10.4, 12.1), (0.1, 17.1)),
                ((0.1, 17.1), (-10.3, 22.2), (0.1, 27.2)),
                ((0.1, 27.2), (-10.2, 32.3), (0.2, 36.9))):
        p.append(h.part(s.ring(tri), 4, 7, 3, 'pyramidal'))
    p.append(h.part(s.ring([(0.2, 36.9), (0.2, 44.4), (-10.1, 44.4), (-10.1, 43.0)]), 3.6, 4.2))
    # Its mark: a row of gabled sheds over the long white walls, the glass triangles in front.
    mark = ['...........',
            '...........',
            '.#...#...#.',
            '###.###.###',
            '###########',
            '#.........#',
            '#.##.##.#.#',
            '#.##.##.#.#',
            '###########',
            '.#.#.#.#.#.',
            '###########']
    # Looking north from the approach off the rue du Faubourg du Pont-Neuf, at the south-east hall and the wing.
    return {'o': [MAIN + [MAIN[0]], rooms], 'p': p, 'v': 345, 'g': mark}
