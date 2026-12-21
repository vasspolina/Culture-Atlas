"""Villa Beer (Haus Beer), Wenzgasse 12, Vienna-Hietzing (Josef Frank and Oskar Wlach, summer 1929 to September 1930).

From the photographs on Wikimedia Commons (category Haus Beer: the street front in 2026, "Villa-beer-2026.jpg"; the two
street corners, "Villa Beer.jpg" and "Haus Beer 1.JPG" from the north-west, "Haus Beer 2.JPG" from the south-west; the
garden side, "Haus Beer Gartenseite.JPG") and the German Wikipedia article (four storeys, about 800 m2 of floor space).
The footprint is OpenStreetMap's (way 219244649, named Villa Beer), which matches the photographs: a white cube of
about 29 by 14.5 m with a box (the Erker with the round window) standing out 3 m from the street front on two thin
posts, a bay on the garden side, and the north-east corner cut back. Only the floor space is published; every height
is estimated from the photographs: the flat roof at about 12.5 m all round (three rows of windows over a plinth on the
street, the roof terrace on the garden side), the Erker from about 2.6 to 10.5 m, the ground floor about 4 m, the open
north-west corner on a post, and the stair head on the roof about 1.5 m. Railings, terraces and the pergola frame on
the roof are left out.
`along` runs north-north-east up Wenzgasse (bearing 23); `out` runs away from the street into the garden; the street
front is at out = -5.8, the Erker's face at out = -8.9.
"""


def draw(h):
    s = h.site(23, 48.185022, 16.293173)
    part = h.part
    p = []
    # The ground floor: open at the north-west corner, with the hall's bay on the garden side.
    p.append(part(s.ring([(-14.2, -5.8), (11.0, -5.8), (11.0, -2.5), (14.9, -2.5), (14.9, 4.9), (13.6, 4.9), (13.6, 7.6),
                          (3.6, 7.6), (3.6, 11.7), (-1.7, 11.7), (-1.7, 8.6), (-14.2, 8.6)]), 0, 4.0))
    # The corner post under the open north-west corner.
    p.append(part(s.box(14.5, 14.9, -5.8, -5.4), 0, 4.0))
    # The upper floors: the cube, its garden face set back a little over the ground floor, the north-east corner cut.
    p.append(part(s.ring([(-14.2, -5.8), (14.9, -5.8), (14.9, 4.9), (13.6, 4.9), (13.6, 7.6), (-14.2, 7.6)]), 4.0, 12.5))
    # The Erker on the street front, with the round window, on two posts.
    p.append(part(s.box(-4.4, 5.3, -8.9, -5.8), 2.6, 10.5))
    p.append(part(s.box(-4.4, -4.0, -8.9, -8.5), 0, 2.6))
    p.append(part(s.box(4.9, 5.3, -8.9, -8.5), 0, 2.6))
    # The stair head on the roof terrace.
    p.append(part(s.box(-1.0, 2.5, 1.0, 4.0), 12.5, 14.0))
    outline = [(14.9, -5.6), (14.7, 4.9), (13.6, 5.0), (13.6, 7.5), (3.8, 7.6), (3.6, 11.7), (-1.7, 11.8), (-1.9, 8.6),
               (-14.2, 8.7), (-14.2, -5.9), (-4.4, -5.8), (-4.4, -8.9), (5.3, -8.8), (5.4, -5.8)]
    o = s.ring(outline)
    # Its mark: the street front, the Erker box with its round window standing on two posts.
    mark = ['###########',
            '###########',
            '#..#####..#',
            '#..#...#..#',
            '#..#.#.#..#',
            '#..#...#..#',
            '#..#####..#',
            '###.....###',
            '###.#.#.###']
    # Seen from Wenzgasse: the street front faces west-north-west, so the camera looks east-south-east.
    return {'o': [o], 'p': p, 'v': 113, 'g': mark}
