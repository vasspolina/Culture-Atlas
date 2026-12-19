"""Barbados Museum and Historical Society, St Ann's Garrison, Bridgetown: the former British Military Prison (built in
stages between 1817 and 1853; leased to the Society in 1933, galleries added 1935-1985).

Sources: OpenStreetMap's outline of the museum (way 340269759, named "Barbados Museum"), which is square in the frame
below and matches the red roofs on Esri's aerial imagery to about a metre; that imagery for the roof segments; two
photographs of the entrance front on Wikimedia Commons ("Barbados Museum and Historical Society (40626902093).jpg" and
"Historic Bridgetown and its Garrison-115163.jpg"). The front is the west face of the long west range, facing the lawn
and car park: two storeys with a two-tier timber verandah under a low hipped roof, broken by a brick gate pavilion with
a pediment and an arched passage into the courtyard; a single-storey brick wing projects towards the lawn at its south
end. The pavilion's place is the gabled projection on the aerial view. No heights are published: the eaves (8 m), the
pediment (10.8 m) and the ridges are estimated from the photographs (two storeys of about 4 m); which of the other
ranges have two storeys is estimated from their roofs and shadows on the aerial view, and the narrow arms east of the
courtyard are taken as single-storey galleries.

Frame: `along` runs north-northwest up the west range (bearing 344.7), from the outline's middle; `out` runs
east-northeast, away from the entrance front, which stands at out = -26.9.
"""


def draw(h):
    s = h.site(344.7, 13.083320, -59.602135)
    part = h.part
    p = []
    # The west range, the entrance front: rooms behind a two-tier verandah, the upper verandah floor, and one hipped
    # roof over both that reaches out to the verandah's edge.
    p.append(part(s.box(-18.7, 27.7, -24.6, -19.0), 0, 7.8))
    p.append(part(s.box(-18.4, -1.0, -26.9, -24.6), 3.9, 4.3))
    p.append(part(s.box(5.3, 27.4, -26.9, -24.6), 3.9, 4.3))
    p.append(part(s.box(-18.7, 27.7, -26.9, -19.0), 7.8, 10.3, 2.4, 'hipped'))
    # The gate pavilion: brick, a little forward of the verandah, its pediment facing the lawn.
    p.append(part(s.box(-1.0, 5.3, -27.6, -19.0), 0, 8.6))
    p.append(part(s.box(-1.0, 5.3, -27.6, -19.0), 8.6, 10.8, 2.2, 'gabled'))
    # The north range closing the courtyard, and its return down the east side, two storeys under hipped roofs.
    p.append(part(s.box(27.7, 37.8, -26.9, 1.7), 0, 10.3, 2.4, 'hipped'))
    p.append(part(s.box(16.8, 27.7, -4.6, 1.7), 0, 9.8, 2.0, 'hipped'))
    # The long narrow arm running east from it: a single-storey gallery.
    p.append(part(s.box(10.3, 15.0, -0.3, 37.8), 0, 5.8, 1.5, 'gabled'))
    # The south range, lower, and the single-storey wing that projects west towards the lawn.
    p.append(part(s.box(-29.5, -18.7, -26.9, -8.6), 0, 7.6, 2.0, 'hipped'))
    p.append(part(s.box(-25.4, -18.4, -37.3, -26.9), 0, 6.3, 1.8, 'gabled'))
    # The broad block at the courtyard's southeast corner, by the pin, and the galleries that run on east from it.
    p.append(part(s.box(-29.4, -8.3, -8.6, 11.7), 0, 9.4, 2.6, 'hipped'))
    p.append(part(s.box(-8.6, -2.9, 0.6, 22.3), 0, 5.6, 1.5, 'gabled'))
    p.append(part(s.box(-9.7, -4.5, 21.9, 37.8), 0, 5.6, 1.5, 'gabled'))
    o = [[-59.6024665, 13.0835832], [-59.6022117, 13.0836513], [-59.6021562, 13.0834541], [-59.6018354, 13.0835399],
         [-59.601824, 13.0834993], [-59.6021631, 13.0834087], [-59.6021789, 13.0834649], [-59.602217, 13.0834547],
         [-59.6022436, 13.0835492], [-59.6023713, 13.083515], [-59.6022582, 13.0831134], [-59.6021366, 13.0831459],
         [-59.6021619, 13.0832356], [-59.6021097, 13.0832496], [-59.6021229, 13.0832965], [-59.6019331, 13.0833473],
         [-59.6019291, 13.0833333], [-59.6017878, 13.083371], [-59.601775, 13.0833253], [-59.6019129, 13.0832885],
         [-59.6019158, 13.0832985], [-59.6020098, 13.0832734], [-59.6019589, 13.0830928], [-59.6023025, 13.083001],
         [-59.6023125, 13.0830364], [-59.602405, 13.0830116], [-59.602422, 13.0830719], [-59.6023294, 13.0830966],
         [-59.6024665, 13.0835832]]
    # Its mark: the entrance front, the pedimented gate between the two tiers of verandah.
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '#..#...#..#',
            '###########',
            '#..##.##..#',
            '#..#...#..#',
            '###########']
    # The camera looks east-northeast across the lawn at the entrance front.
    return {'o': [o], 'p': p, 'v': 75, 'g': mark}
