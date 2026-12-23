"""Studio Voltaire, 1A Nelsons Row, Clapham, London: a Victorian former Methodist chapel (mission hall) used as the
gallery since 1999, with the low industrial buildings behind it that hold the artists' studios. All of it was
renovated and joined up by Matheson Whiteley, 2019 to 2021 (reopened October 2021).

The record is the organisation, but the organisation occupies this group of buildings and nothing else here, so it is
drawn. OpenStreetMap maps only a point for the gallery (node 4723196972, on the chapel) and no building outline. The
plan was read from Esri World Imagery (zoom 19), checked against the OpenStreetMap outlines of the mansion flats at
1 to 15 Nelsons Row next door, which it matches. Two photographs of the new entrance garden (Maris Mezulis for
Matheson Whiteley; French & Tye) show the chapel's brick side wall and steep slate roof running along the garden, a
single-storey brick block at the garden's end and a metal-clad block rising behind it. The gallery's own text
describes the chapel as red brick with three arched windows and a steep slate roof.

Published: nothing in metres except the studio building's 515 m2 floor area. Estimated: the chapel about 11.5 m deep
and 14.5 m wide on the street, its gable on Nelsons Row and its ridge running back from the street (the two roof
slopes, one lit and one in shade, show this in the aerial); walls 5 m, ridge 11.5 m. The block behind and beside the
chapel, with two large roof lights, 6.5 m. The studio building further back (rows of small roof lights, one for each
studio over the new mezzanine), 8.5 m, with a raised clerestory strip across it to 10 m.

`along` runs north-east (bearing 64), from Nelsons Row into the site along the chapel's sides; `out` runs
south-south-east along the street, from the chapel's north-west front corner (the origin) towards the bend where the
entrance garden and the mansion flats are. The pin stands on the chapel.
"""


def draw(h):
    s = h.site(64, 51.462142, -0.134758)

    def add(pts, base, top, roof=0, shape='', across=0):
        q = h.part(s.ring(pts), base, top, roof, shape)
        q[6] = across
        return q

    p = []
    # The chapel: gable on Nelsons Row, ridge running back from the street (across its longer side).
    p.append(add([(0, 0), (11.7, -0.5), (10.9, 14.1), (-0.7, 14.7)], 0, 11.5, 6.5, 'gabled', 1))
    # The single-storey block wrapping the chapel's back and north side, with the big roof lights.
    p.append(add([(11.7, -0.5), (12.3, -8.0), (25.5, -9.5), (29.5, 16.3), (12.8, 17.7), (10.9, 14.1)], 0, 6.5))
    # The studio building behind, with the new mezzanine under its replaced roof.
    p.append(add([(25.5, -9.5), (40.5, -7.0), (44.5, 15.5), (29.5, 16.3)], 0, 8.5))
    # Its raised clerestory strip.
    p.append(add([(37.2, -6.8), (40.1, -6.4), (43.5, 15.4), (40.3, 15.6)], 8.5, 10))

    o = [s.ring([(0, 0), (11.7, -0.5), (12.3, -8.0), (25.5, -9.5), (40.5, -7.0), (44.5, 15.5), (29.5, 16.3),
                 (12.8, 17.7), (10.9, 14.1), (-0.7, 14.7)])]

    g = ['.....#.....',
         '....###....',
         '...#####...',
         '..#######..',
         '.#########.',
         '###########',
         '##.##.##.##',
         '##.##.##.##',
         '##.##.##.##',
         '###########',
         '###########']

    # The camera looks north-north-east from the street at the chapel's gable and the garden side.
    return {'o': o, 'p': p, 'v': 40, 'g': g}
