"""Kunsthalle Mainz, Am Zollhafen 3-5 (the boiler and machine house of the harbour, Eduard Kreyssig, 1887; converted
and extended with the green glass tower by Guenter Zamp Kelp, opened 1 March 2008).

A long single-storey brick hall of red and yellow brick with sandstone rustication, a low metal roof, and on its
south-east side a square pavilion carrying a stone dome with a lantern. At its south-west end stands the 2008 tower,
narrow on the street (about 6.7 m) and deep (about 19 m), clad in green glass with a window strip at the top, leaning
7 degrees. The massing was read from Wikimedia Commons photographs ("Kunsthalle Mainz.jpg", "Kunsthalle-Mainz.jpg",
"Mainz Kunsthalle.jpg", "Kunsthalle MZ 01.JPG", "Kunsthalle MZ 02.JPG") and the OpenStreetMap outline, which is a
clean rectangle here and is kept: hall 68.4 by 16.7 m, the tower, the dome pavilion's bay, and a low annex at the
north-east end.

Published (German Wikipedia): the tower's 21 m and its 7 degree lean; 840 m2 of galleries. Estimated from the
photographs (people at the door for scale): the street front's cornice at 6.5 m beside the tower and 8 m along the
rest with its frieze, the roof ridge 2 m above; the dome pavilion to 10.5 m, the dome 4 m, the lantern 1.5 m; the
annex 4 m. The direction of the lean is not published: the photographs suggest the tower tips towards the street
(north-west, out < 0), so its top overhangs the entrance by about 2.6 m; that is the least sure part of the drawing.

`along` runs north-east (bearing 40.5) along the street front, from the tower's inner wall (along = 0) to the annex
(along = 76); `out` runs south-east, from the street front (out = 0; the tower stands forward to out = -2.3) to the
back of the hall (out = 16.7). The pin stands on the hall just beside the tower.
"""
import math


def draw(h):
    s = h.site(40.5, 50.012054, 8.262246)
    part = h.part
    outline = s.ring([
        (-6.7, -2.3), (0.1, -2.3), (0.0, 0.0), (68.4, 0.1), (68.5, 0.8), (76.0, 0.9), (76.0, 15.4), (68.5, 15.4),
        (68.4, 16.7), (22.3, 16.6), (22.2, 17.9), (14.1, 17.9), (14.1, 16.7), (-6.7, 16.7)])
    p = []
    # The hall: the lower bay beside the tower, then the main length with the frieze, each with a low metal roof.
    p.append(part(s.box(0, 14.1, 0, 16.7), 0, 8.5, 2.0, 'gabled'))
    p.append(part(s.box(14.1, 68.4, 0, 16.7), 0, 10.0, 2.0, 'gabled'))
    # The annex at the north-east end.
    p.append(part(s.ring([(68.4, 0.1), (68.5, 0.8), (76.0, 0.9), (76.0, 15.4), (68.5, 15.4), (68.4, 16.7)]), 0, 4.0))
    # The dome pavilion on the back side, its bay standing out from the back wall, the dome and the lantern.
    p.append(part(s.box(14.1, 22.2, 5.0, 17.9), 0, 10.5))
    p.append(part(s.box(14.6, 21.7, 7.4, 15.5), 10.5, 11.3))
    p.append(part(s.circle(18.15, 11.45, 3.6, 16), 11.3, 15.3, 4.0, 'dome'))
    p.append(part(s.circle(18.15, 11.45, 0.8, 8), 15.0, 16.5, 0.8, 'dome'))
    # The tower, 21 m, leaning 7 degrees towards the street: stacked slices, each set forward by tan 7 per metre.
    n, top = 7, 21.0
    lean = math.tan(math.radians(7))
    for i in range(n):
        z0, z1 = top * i / n, top * (i + 1) / n
        d = -lean * (z0 + z1) / 2
        p.append(part(s.box(-6.7, 0.0, -2.3 + d, 16.7 + d), z0, z1))
    return {
        'o': [outline],
        'p': p,
        'v': 120,
        'g': [
            '.......###.',
            '......####.',
            '......####.',
            '......####.',
            '.....####..',
            '.....####..',
            '..#..####..',
            '.###.####..',
            '#########..',
            '#########..',
            '#########..',
        ],
    }
