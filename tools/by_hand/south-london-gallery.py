"""South London Gallery, 65 Peckham Road, Camberwell: the Main Gallery of 1891 (Godfrey Pinkerton) and, in front of it on
the street, the gallery's end of Maurice Adams's front range of 1896-8 (the Passmore Edwards South London Art Gallery
and Technical Institute, Grade II), with the stone entrance bay under its own pediment.

Sources: the OpenStreetMap outline of the gallery (way 67163594, 'South London Gallery', 65-67 Peckham Road) and its
glazed roof part (way 596180046); the front range as OSM maps it (C Block, way 596180048, whose east end is the
gallery's bay); Esri aerial imagery (a hipped slate roof over the hall with a long glazed lantern east of centre, a row
of rooflights over a low link, then the slated front range); Commons/Geograph photographs of the Peckham Road front
(geograph 1445890, 1441923, 5751453) and the Historic England list entry (3 storeys and basement, slate roof behind a
parapet, the gallery entrance a stone bay with a scrolled panel). The SLG's own page dates the Main Gallery to 1891.
No published heights: all are estimated from the photographs (storeys about 4.5 m, parapet about 15.5 m, the bay's
pediment about 19.5 m) and the hall's single tall storey from the aerial view. Plan positions are OSM's.

The rest of Adams's range (Camberwell College of Arts, 61-63) to the west, the house at 67 (cafe), the 2010 6a
buildings behind and the Fire Station annexe across the road (82 Peckham Road) are not drawn.

Frame: `along` runs with Peckham Road, east-north-east (bearing 70); `out` runs square to it, towards the road
(south-south-east). The hall spans out -8.6 to 8.6, the street front faces out = 34.
"""


def draw(h):
    s = h.site(70)
    P = h.part
    parts = [
        # the Main Gallery: one tall top-lit hall under a hipped slate roof
        P(s.box(-8.0, 8.0, -8.6, 8.6), 0, 12.0, 4.0, 'hipped'),
        # its glazed lantern (OSM's glass roof part)
        P(s.box(0.8, 6.6, -5.8, 7.6), 9.5, 13.2, 1.2, 'gabled'),
        # the low link with a row of rooflights between hall and front range
        P(s.box(-8.0, 8.0, 8.6, 16.2), 0, 5.0),
        # the gallery's end of the 1896-8 front range: three storeys, parapet, slate roof
        P(s.box(-8.0, 8.0, 16.2, 32.4), 0, 19.0, 3.5, 'mansard'),
        # the stone entrance bay, projecting, under its pediment
        P(s.box(0.5, 6.5, 26.0, 34.4), 0, 19.5, 3.0, 'gabled'),
        # banded chimney beside the bay
        P(s.box(-2.0, -0.4, 23.0, 24.6), 15.0, 22.5),
    ]
    o = [s.ring([(-8.0, -8.6), (8.0, -8.6), (8.0, 32.4), (6.5, 32.4), (6.5, 34.4), (0.5, 34.4), (0.5, 32.4), (-8.0, 32.4)])]
    g = [
        '.....#.....',
        '....###....',
        '...#####...',
        '...#.#.#...',
        '...#####...',
        '...#.#.#...',
        '..#######..',
        '...#####...',
        '...##.##...',
        '...#...#...',
        '..#######..',
    ]
    return {'o': o, 'p': parts, 'v': 340, 'g': g}
