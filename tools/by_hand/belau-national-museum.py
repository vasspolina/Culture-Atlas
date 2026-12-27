"""Belau National Museum, Koror: the museum building.

Museum plan: OpenStreetMap's outline, read with Esri's aerial (which lies some 5 m south of it). Shapes: three Flickr
photographs of the entrance on the north and of the east side: a low flat-topped range with the name on it wraps the
north-east corner of a taller hall with a wide low roof; farther south the hall has a white metal gabled roof; a
separate long low range under a red roof lies along the west side.
The bai, the painted meeting house in the garden, is not drawn: no map or source places it. The mark shows its gable.
No height is published: hall eaves about 6.3 m, low range 4 m, all estimated from doors.
`along` runs east and `out` south from the pin.
"""


def draw(h):
    s = h.site(90, 7.336608, 134.4763422)
    part = h.part
    p = []
    # The hall behind the entrance and its low hipped roof.
    p.append(part(s.box(-4.6, 11.0, -22.6, 3.0), 0, 6.3))
    p.append(part(s.box(-5.6, 12.0, -23.4, 3.0), 6.3, 8.0, 1.6, 'hipped'))
    # The low range round its north-east corner, with a flat top and a cut corner.
    low = [(2.0, -24.4), (10.3, -24.0), (16.3, -17.0), (16.5, 3.0), (11.0, 3.0), (11.0, -22.6), (2.0, -22.6)]
    p.append(part(s.ring(low), 0, 4.0))
    # The southern half of the hall under its metal gable, a lean-to on its east side, and the splayed south end.
    p.append(part(s.box(-4.6, 11.0, 3.0, 20.0), 0, 8.6, 2.2, 'gabled'))
    p.append(part(s.box(11.0, 16.6, 3.0, 20.0), 0, 3.4))
    p.append(part(s.ring([(3.2, 20.0), (16.6, 20.0), (16.7, 29.6), (12.2, 29.6)]), 0, 3.4))
    # The west range.
    p.append(part(s.box(-16.3, -6.8, -16.8, 6.0), 0, 5.0, 1.8, 'gabled'))
    p.append(part(s.box(-14.8, -7.8, 6.0, 16.1), 0, 4.8, 1.6, 'gabled'))
    outline = [(-4.6, -22.6), (2.0, -22.6), (2.0, -24.4), (10.3, -24.0), (16.3, -17.0), (16.7, 29.6), (12.2, 29.6), (3.2, 20.0), (-4.6, 20.0), (-4.6, 6.1), (-6.8, 6.0),
               (-7.8, 16.1), (-14.8, 16.1), (-16.3, 6.0), (-16.3, -16.8), (-6.8, -16.8), (-6.8, 5.0), (-4.6, 5.0)]
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '....###....',
            '...##.##...',
            '...#...#...',
            '..##.#.##..',
            '..#..#..#..',
            '.#########.',
            '..#.....#..',
            '..#######..']
    return {'o': [s.ring(outline)], 'p': p, 'v': 215, 'g': mark}
