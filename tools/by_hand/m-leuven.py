"""M Leuven, Leopold Vanderkelenstraat 28, Leuven (Stephane Beel, 2004 to 2009, joining the old buildings of the
Stedelijk Museum Vander Kelen-Mertens into one complex round a garden).

The complex fills the block between Leopold Vanderkelenstraat and Savoyestraat. On the street, from north-west to
south-east: a low entrance block, the classicist portico of the Vicus Artium (the old Arts Faculty; six Tuscan columns
under a pediment, the museum's main entrance), the raised plaza over a half-sunken floor with its glass dome, and the
Sint-Ivocollege (two storeys and a mansard roof, eleven bays, Inventaris Onroerend Erfgoed 42165). Behind the plaza
runs Beel's long travertine volume, its roof the roof terrace with a canopy; at its north-west end stands a taller
block over the garden, and behind the Sint-Ivocollege a block of top-lit galleries. Across the garden, with its oak,
are the neoclassical Vander Kelen-Mertens house (the remaining wing of the Savoy College), the narrow gallery wing of
1928 and 1937 running back towards Savoyestraat, and Beel's second tower, with sloping tops.

Sources: the mapped outline (OpenStreetMap way 379769432, "M-Museum", from the Flemish GRB) for the footprint and the
plan positions; the Flemish elevation model DHMV II (1 m DSM and DTM, flown 2013 to 2015, after the museum opened)
for every height, read against the street level, about 30 m above sea level; Esri aerial imagery for the roofs
(the dome, the mansard, the pitched gallery roof); Wikimedia Commons photographs of the street front with the portico
and plaza, of the garden side, of the tower from the garden and of the roof terrace ("Museumsite Leuven.jpg",
"Museum M Leuven 01.jpg" to "03.jpg", "20091017 leuven museumM01.jpg" to "03.jpg" and others); Onroerend Erfgoed
inventory entries 126781 and 42165 for which building is which. No heights are published: all are read from the
elevation model and are good to about a metre. Estimated from photographs: the portico (columns 7 m, pediment to 11 m),
the dome (3.5 m over the plaza), the canopy as a thin slab at 17.3 to 18 m. The long volume's garden face is set where
the elevation model has it, about 3 m inside the mapped outline. The open passage under the long volume to the garden
is left solid.

`along` runs south-east down Leopold Vanderkelenstraat (bearing 133.6), from the north corner of the mapped outline on
the street, next to no. 26; `out` runs south-west from the street front into the block, so the garden lies at out = 32
to 50 and the Vander Kelen-Mertens house at out = 50 to 66. The pin stands in the street about 6 m in front of the
plaza.
"""

OUTLINE = [
    [4.7038953, 50.8786230], [4.7038254, 50.8785978], [4.7037633, 50.8786765], [4.7036234, 50.8788234],
    [4.7037021, 50.8788624], [4.7037282, 50.8788753], [4.7037664, 50.8788429], [4.7037373, 50.8788293],
    [4.7037103, 50.8788166], [4.7038888, 50.8786373], [4.7040626, 50.8787207], [4.7043001, 50.8785259],
    [4.7042034, 50.8784774], [4.7042232, 50.8784611], [4.7043531, 50.8785314], [4.7044258, 50.8784777],
    [4.7045798, 50.8785608], [4.7043076, 50.8787620], [4.7040789, 50.8788791], [4.7039805, 50.8789520],
    [4.7039381, 50.8789835], [4.7041557, 50.8790857], [4.7042208, 50.8790368], [4.7042663, 50.8790015],
    [4.7042837, 50.8789892], [4.7043004, 50.8789953], [4.7043176, 50.8789824], [4.7043482, 50.8789959],
    [4.7043911, 50.8790149], [4.7044335, 50.8790428], [4.7044919, 50.8790813], [4.7049109, 50.8788161],
    [4.7052321, 50.8786361], [4.7047992, 50.8783993], [4.7048393, 50.8783673], [4.7047183, 50.8783036],
    [4.7045145, 50.8784602], [4.7043138, 50.8783489], [4.7041895, 50.8782929], [4.7041724, 50.8783139],
    [4.7041047, 50.8783971], [4.7042039, 50.8784515], [4.7041402, 50.8785035], [4.7040549, 50.8784580],
    [4.7039760, 50.8785563], [4.7038953, 50.8786230]]

TERRACE = 15.0     # the long volume's roof, the roof terrace
PLAZA = 3.0        # the raised plaza on the street


def draw(h):
    s = h.site(133.6, 50.8790813, 4.7044919)

    def p(pts, base, top, roof=0, shape='', direction=None, across=0):
        return [[s.ring(pts)], base, top, roof, shape, direction, across]

    parts = [
        # On the street, north-west to south-east: the low entrance block beside no. 26
        p([(0, 0), (7.5, 0.2), (7.5, 17), (-1.3, 16.4), (-0.8, 13.9), (0, 10.3)], 0, 6),
        # the Vicus Artium portico: step, six Tuscan columns, entablature and pediment (ridge square to the street)
        p([(8.6, 0.2), (23.4, 0.4), (23.4, 8), (8.6, 8)], 0, 0.6),
        p([(8.6, 0.2), (23.4, 0.4), (23.4, 8), (8.6, 8)], 7.0, 11.0, 2.6, 'gabled', None, 1),
        # the travertine volume behind the portico, the entrance hall
        p([(8.6, 8), (23.4, 8), (23.4, 17.2), (8.6, 17.2)], 0, TERRACE),
        # the raised plaza over the half-sunken floor, and its glass dome
        p([(23.4, 0.4), (41.7, 1.1), (42.2, 22.5), (23.4, 22.5)], 0, PLAZA),
        [[s.circle(28.5, 11.5, 4.5, 24)], PLAZA, 6.5, 3.5, 'dome', None, 0],
        # the Sint-Ivocollege: two storeys and a mansard roof
        p([(41.7, 1.1), (71.8, 0.1), (70.4, 15), (42.2, 15)], 0, 16.0, 6.0, 'mansard'),
        # Beel's long volume behind the plaza, its roof the terrace, with the canopy on columns
        p([(-4, 17.4), (23.4, 17.2), (23.4, 22.5), (45, 22.5), (45, 34), (23.4, 33.5), (-4, 32)], 0, TERRACE),
        p([(20, 23), (31, 23), (31, 30.5), (20, 30.5)], 17.3, 18.0),
        # the taller block at its north-west end, over the garden
        p([(-17.5, 16.0), (-4, 17.4), (-4, 32), (-20.0, 31.5)], 0, 25.0),
        # the top-lit galleries behind the Sint-Ivocollege, and the low yard on the south-east side
        p([(42.2, 15), (66, 15), (66, 38), (68.0, 40.1), (72.5, 40.8), (71.2, 51.8), (48.8, 49.0), (45, 48.6),
           (45, 22.5), (42.2, 22.5)], 0, 18.0),
        p([(66, 15), (70.4, 15), (68.0, 38), (66, 38)], 0, 4.0),
        # Beel's second tower across the garden: the half falling south-east from 25 m, the half rising to 21 m
        p([(32, 51), (46, 52.4), (46, 64.6), (32, 64.2)], 0, 25.0, 3.0, 'skillion', 133.6),
        p([(32, 64.2), (46, 64.6), (45.1, 78.2), (42.6, 77.4), (32.8, 73.9)], 0, 21.0, 3.0, 'skillion', 313.6),
        # the Vander Kelen-Mertens house, neoclassical, hipped roof, with a lower rear part
        p([(5.8, 49.9), (32, 53.9), (32, 64.2), (4.8, 65.9), (3.4, 65.0)], 0, 16.5, 5.0, 'hipped'),
        p([(14, 66.0), (26.4, 64.0), (25.6, 71.4), (14, 67.3)], 0, 12.0),
        # the gallery wing of 1928 and 1937 running back towards Savoyestraat
        p([(-24.4, 62.9), (-23.4, 55.9), (-23.1, 53.6), (-18.6, 54.4), (-19.5, 59.2), (3.4, 65.0), (4.8, 65.9),
           (3.2, 71.3), (-6.0, 68.0)], 0, 10.0),
    ]
    # the six columns of the portico
    for a in (9.6, 12.2, 14.8, 17.4, 20.0, 22.6):
        parts.append([[s.circle(a, 1.2, 0.5, 10)], 0.6, 7.0, 0, '', None, 0])

    return {
        'o': [OUTLINE],
        'p': parts,
        'v': 224,
        'g': [
            '###........',
            '###........',
            '###....#...',
            '###...###..',
            '###..#####.',
            '###.#######',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###.#.#.#.#',
            '###########',
        ],
    }
