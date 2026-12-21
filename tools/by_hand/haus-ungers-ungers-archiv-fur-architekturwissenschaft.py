"""Haus Ungers, Belvederestraße 60, Cologne-Müngersdorf: O. M. Ungers's own house and office (built from 1958, finished
1959), with the library cube added in the rear of the plot in 1989/90. Since 2007 it holds the Ungers Archiv für
Architekturwissenschaft (UAA).

The house is an unplastered clinker-brick end of terrace at the corner of Belvederestraße and Quadrather Straße. It is
built of interlocking flat-roofed cubes, and its eaves follow the gabled terrace (no. 58) it joins on the south-east.
On the street front the north-west block is the tallest of the brick volumes, with a one-storey piece at the corner.
The south-east half is lower, with a set-back white band of clerestory windows on top, against the neighbour's roof.
Behind the house, on Quadrather Straße, stands the library: a closed cube faced in black Eifel basalt, two storeys high
inside, which rises above a brick wing and garden wall about one storey high.

Sources: OpenStreetMap way 140007065 ("UAA", Belvederestraße 60, the house) and way 252832478 (Quadrather Straße 2, a
9.4 m square behind it, which is the cube's footprint). Both outlines are kept as mapped. The UAA's page
"Architektur" gives the dates, materials, the gable-following eaves and the double-height library. Photographs seen,
all on Wikimedia Commons: "Köln Müngersdorf - Belvederestr. 60 - 6700" and "Ungers House" (the brick front from
Belvederestraße), and "Ungers Archive for Architectural Research" (the basalt cube over the brick wall, from Quadrather
Straße). No heights are published. All heights are estimated from those photographs, scaled from the doors and the
brick courses: corner piece 4 m, north-west block 7.6 m, south-east block 6.8 m, clerestory band to 8.6 m, link wing
3.3 m, cube 9.4 m, taken as tall as it is wide since the cube is described as strictly cubic. The link wing that fills
the 4 m between the house and the cube is from the photograph of the cube and is not mapped.

Frame: h.site(324) at the record's pin: `along` runs north-west, down Belvederestraße towards Quadrather Straße; `out`
runs north-east, from Belvederestraße into the plot, in metres. The street front faces south-west, so the view opens
looking north-east with the cube showing above the house.
"""

HOUSE = [[6.8749976, 50.9427761], [6.8749887, 50.9427843], [6.8749872, 50.9427835], [6.8749562, 50.9428117],
         [6.8749016, 50.9427881], [6.8748959, 50.9427705], [6.8749295, 50.9427588], [6.8748987, 50.9427453],
         [6.8749439, 50.9427042], [6.8749249, 50.9426958], [6.874946, 50.9426768], [6.8749531, 50.94268],
         [6.8750144, 50.9426243], [6.8750251, 50.9426287], [6.8751524, 50.942684], [6.8751126, 50.9427202],
         [6.8751301, 50.9427279], [6.8751096, 50.9427466], [6.8751131, 50.9427482], [6.8750556, 50.9428012],
         [6.8749976, 50.9427761]]
CUBE = [[6.8750764, 50.9428483], [6.875152, 50.9427784], [6.8752638, 50.9428258], [6.8751876, 50.942896],
        [6.8750764, 50.9428483]]


def draw(h):
    s = h.site(324)
    link = s.box(-26.2, -17.0, -10.2, -5.7)
    p = [
        h.part(s.box(-20.1, -15.0, -20.9, -9.9), 0, 4.0),       # one-storey corner piece towards Quadrather Straße
        h.part(s.box(-26.9, -24.3, -24.2, -10.1), 0, 7.6),      # north-west block, the tallest brick volume
        h.part(s.box(-24.3, -20.0, -22.4, -10.1), 0, 7.6),      # its north-west end, set back from the front
        h.part(s.box(-34.5, -26.9, -23.8, -10.4), 0, 6.8),      # south-east block, eaves as the terrace beside it
        h.part(s.box(-34.4, -26.9, -21.5, -11.5), 6.8, 8.6),    # set-back clerestory band on its roof
        h.part(link, 0, 3.3),                                    # brick wing between house and cube
        h.part(CUBE, 0, 9.4),                                    # the black basalt library cube, 1989/90
    ]
    g = ['...#####...',
         '...#####...',
         '...#####...',
         '.########..',
         '.##########',
         '.##########',
         '.#.......##',
         '.##########',
         '.###.######',
         '###########']
    return {'o': [HOUSE, CUBE, link], 'p': p, 'v': 54, 'g': g}
