"""National Railway Museum, Leeman Road, York: the Great Hall, a former engine shed opened as the museum in 1975, with the North
Hall and Wonderlab wing beside it; and across Leeman Road the Station Hall, Benjamin Burleigh's goods station of 1875-77, four
gabled sheds behind a two-storey office block, part of the museum since 1990 (York Historic Environment Record MYO2005, the
listing 1407453, the museum's blog).

The outlines are OpenStreetMap's. Eaves, ridges and falls of every roof are measured on the Environment Agency's 1 m lidar
surface model, above the yards (16 m at the Great Hall, 15.6 m at the Station Hall); Leeman Road lies up to 2.5 m higher, so the entrance
block on that side stands less tall in life than here. Roof lights were placed on Esri's aerial picture. The west gables of
the Station Hall, two high outside and two lower between, follow Buttress Architects' photographs, the entrance canopy the
Art Fund's; the office block follows the listing's description (nine windows wide, a projection of two in the middle) and the
lidar, not a photograph. The canopy's posts and the depth of its roof are estimated; the outsides of the Great Hall and the
North Hall are known only from above. Left out: the new Central Hall (not finished in the pictures), the workshop north-west of
the Station Hall, the Bullnose Building and the sheds joined to the end of the Station Hall's side range.
Two frames from one point: G for the Great Hall (`along` south-east, bearing 143), S for the Station Hall (`along` east,
bearing 77); `out` runs to the right of each, south-west in G and south in S.
"""


def draw(h):
    G, S = h.site(143, 53.9598, -1.09771), h.site(77, 53.9598, -1.09771)
    part = h.part

    def lean(ring, base, top, roof, falls):
        return [[ring], base, top, roof, 'skillion', falls, 0]

    def gable(ring, base, top, roof, falls):
        return [[ring], base, top, roof, 'gabled', falls, 0]

    p = [
        # The Great Hall under one wide roof, with the glazed strip along its ridge.
        gable(G.box(-67.5, 51.5, -159.6, -84.0), 0, 20.6, 10.0, 53),
        gable(G.box(-50.0, -10.6, -127.4, -116.4), 18.6, 21.0, 1.5, 53),
        gable(G.box(-9.6, 30.6, -127.4, -116.4), 18.6, 21.0, 1.5, 53),
        # The North Hall, falling away from the Great Hall, and Wonderlab, falling the other way from the same ridge.
        lean(G.box(-4.7, 101.7, -187.0, -160.2), 0, 10.5, 2.2, 53),
        lean(G.box(51.5, 101.6, -160.2, -136.0), 0, 10.5, 2.3, 233),
        part(G.box(2.6, 69.0, -195.2, -187.0), 0, 4.0),
        part(G.box(69.0, 90.8, -194.8, -187.0), 0, 5.8),
        # The entrance side on Leeman Road: two gabled roofs, the flat-roofed link, and the canopy on its posts.
        gable(G.box(-53.7, -21.0, -84.0, -76.8), 0, 8.9, 1.8, 53),
        gable(G.box(-53.7, -21.0, -76.8, -65.4), 0, 10.1, 2.6, 53),
        part(G.box(-21.0, -12.2, -89.8, -84.0), 0, 12.6),
        part(G.box(-76.0, -53.7, -99.4, -74.5), 0, 6.5),
        part(G.box(-65.8, -53.7, -74.5, -61.3), 0, 6.5),
        part(G.box(-70.6, -53.7, -61.3, -53.2), 5.9, 6.9),
        # The Station Hall: the lean-to range along the north, then four gabled sheds.
        lean(S.box(-17.3, 91.4, 36.9, 49.4), 0, 6.2, 1.7, 347),
        gable(S.box(-17.3, 91.2, 49.4, 64.4), 0, 10.9, 3.4, 167),
        gable(S.box(-17.3, 91.2, 64.4, 76.6), 0, 10.2, 2.7, 167),
        gable(S.box(-17.3, 91.2, 76.6, 88.6), 0, 10.2, 2.7, 167),
        gable(S.box(-17.3, 91.2, 88.6, 103.2), 0, 10.9, 3.4, 167),
        gable(S.box(-25.8, -17.3, 71.6, 79.4), 0, 6.8, 1.8, 167),
        # The office block at the town end, with its middle projection and steps.
        part(S.box(90.6, 101.9, 59.6, 92.6), 10.2, 10.9),
        part(S.box(91.0, 101.5, 60.0, 92.2), 0, 13.2, 2.4, 'hipped'),
        gable(S.box(95.0, 104.1, 72.4, 79.7), 0, 13.2, 2.0, 167),
        part(S.box(104.1, 107.0, 73.6, 78.5), 0, 1.2),
    ]
    for a, o in ((-70.0, -53.8), (-62.2, -53.8), (-54.3, -53.8), (-70.0, -60.6)):
        p.append(part(G.box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 0, 5.9))
    great = G.ring([(99.5, -136.1), (101.8, -144.0), (101.6, -185.5), (90.8, -185.5), (90.8, -194.8), (2.6, -195.2), (2.3, -185.3), (-5.0, -185.2),
                    (-4.7, -162.2), (-1.7, -158.7), (-67.3, -159.5), (-67.7, -99.5), (-76.0, -99.5), (-76.1, -74.5), (-65.8, -74.4), (-65.8, -61.3),
                    (-70.5, -61.3), (-70.6, -53.2), (-53.7, -53.1), (-53.7, -65.5), (-21.1, -65.3), (-21.0, -84.0), (51.1, -83.6), (51.7, -135.8)])
    station = S.ring([(91.8, 36.9), (91.0, 60.0), (101.5, 60.0), (101.5, 72.4), (104.1, 72.4), (104.1, 79.7), (101.3, 79.7), (101.3, 92.2), (91.0, 92.2),
                      (91.0, 103.3), (-17.4, 103.1), (-17.3, 79.4), (-25.9, 79.3), (-25.8, 71.6), (-17.3, 71.6), (-17.3, 36.6)])
    # The twin brick gables of the Station Hall with their arched doors.
    mark = ['...........',
            '..#.....#..',
            '.###...###.',
            '#####.#####',
            '###########',
            '###########',
            '##...#...##',
            '#.....#...#',
            '#.....#...#',
            '#.....#...#']
    return {'o': [great, station], 'p': p, 'v': 290, 'g': mark}
