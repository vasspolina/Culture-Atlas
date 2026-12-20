"""The Bowes Museum, Newgate, Barnard Castle (Jules Pellechet with John Edward Watson, for John and Joséphine Bowes;
built 1869-92), a French Second Empire château.

Sources: OpenStreetMap's footprint of the museum (way 185405576, "The Bowes Museum", Grade I), which fits the front as
the photographs show it; the Historic England listing text (1292074): a front of 3:5:4:5:3 window ranges, end
pavilions, a centre pavilion, two-storey links, and a steep pseudo-mansard roof, hipped over the pavilions and
convex-hipped over the centre; the view of the garden front from the south-west (Wikimedia Commons, "Bowes
Museum.jpg"); a 1901 account of about 50 ft high. The plan (about 87 by 39 m) is OpenStreetMap's. Heights are
estimated from the photograph, scaled to the links' cornice at about 16 m above the terrace (the 50 ft): links'
cornice 21 m and mansard 27 m, centre pavilion's cornice 26 m and roof 33 m, end pavilions' cornice 26 m and their tall
roofs 36 m over the front half of each, all above the garden. The balustraded terrace in front (5 m high, about
6 m deep past the pavilions) is estimated from the photograph. `along` runs east-south-east along the garden front (bearing 110); `out` runs
south-south-west, out of the front towards the gardens; the frame's origin is the footprint's middle.
"""

LAT, LON = 54.542031, -1.915565
T = 5.0   # the terrace: the ground floor stands on it, the gardens lie below


def draw(h):
    s = h.site(110.1, LAT, LON)
    part = h.part
    p = []
    # The terrace along the garden front, beyond both end pavilions.
    p.append(part(s.box(-46.5, 46.5, 4.0, 22.0), 0, T))
    # The main block: the two-storey links and the deep range behind them, under a steep mansard.
    p.append(part(s.box(-28.6, 27.9, -22.2, 4.8), 0, T + 22.0, 6.0, 'mansard'))
    p.append(part(s.box(-32.3, -28.6, -22.2, -12.5), 0, T + 16.0))
    p.append(part(s.box(27.9, 32.0, -22.2, -13.4), 0, T + 16.0))
    # The centre pavilion: three storeys and the convex-hipped roof over the entrance arch.
    p.append(part(s.box(-8.5, 9.1, -7.3, 10.3), 0, T + 21.0))
    p.append(part(s.box(-8.5, 9.1, -7.3, 10.3), T + 21.0, T + 28.0, 7.0, 'mansard'))
    p.append(part(s.box(-6.0, 6.6, -4.8, 7.8), T + 21.0, T + 23.5))
    # The end pavilions: three storeys, the tall, nearly square pavilion roof over the front half of each; the back
    # half stands at the links' height under a hipped roof.
    for a0, a1, o0, o1 in ((-43.2, -28.6, -12.5, 15.8), (27.9, 43.5, -13.5, 16.5)):
        p.append(part(s.box(a0, a1, o0, o1 - 15.0), 0, T + 21.0, 5.0, 'hipped'))
        p.append(part(s.box(a0, a1, o1 - 15.6, o1), 0, T + 21.0))
        p.append(part(s.box(a0, a1, o1 - 15.6, o1), T + 21.0, T + 31.0, 10.0, 'mansard'))
    # The chimney stacks that stand on the links' roofs beside the centre and the pavilions.
    for a in (-26.0, -11.0, 11.5, 25.5):
        p.append(part(s.box(a - 1, a + 1, -4, -2), T + 24.0, T + 29.0))
    # The ground the building covers, as OpenStreetMap outlines it, in along/out.
    outline = [(-32.3, -22.2), (32.0, -22.2), (32.0, -13.4), (40.1, -13.5), (40.2, -8.1), (41.6, -8.1), (41.6, 2.0),
               (43.5, 2.0), (43.5, 16.5), (27.9, 16.5), (27.9, 4.8), (9.1, 4.9), (9.1, 10.3), (-8.5, 10.2), (-8.5, 4.8),
               (-28.6, 4.8), (-28.6, 15.8), (-43.2, 15.8), (-43.3, 3.4), (-41.5, 3.4), (-41.4, -6.5), (-40.0, -6.4),
               (-40.1, -12.5), (-32.3, -12.5)]
    # Its mark: the garden front, two tall pavilion roofs, the centre's roof between, the long links.
    mark = ['#.........#',
            '##...#...##',
            '##..###..##',
            '###.###.###',
            '###########',
            '###########',
            '###########',
            '###########',
            '...........',
            '###########']
    # The garden front faces south-south-west; the camera looks north-north-east at it, a little from the west.
    return {'o': [s.ring(outline)], 'p': p, 'v': 30, 'g': mark}
