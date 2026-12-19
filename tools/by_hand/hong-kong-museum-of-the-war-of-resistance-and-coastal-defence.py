"""Hong Kong Museum of the War of Resistance and Coastal Defence, Lei Yue Mun Redoubt, 175 Tung Hei Road, Shau Kei Wan.

The Royal Engineers built the redoubt in 1887 as the keep of Lei Yue Mun Fort: casemates dug into the top of the hill,
in a ring around an open courtyard, with a dry moat around them and an earth roof. When it became the Museum of Coastal
Defence (opened 2000) the courtyard was covered with a white fabric tent, and that tent is the building's only visible
volume. A published source gives its span as 42 m, which matches the satellite view (Esri World Imagery, about 41 m
across). Esri's view, two photographs from outside (Wikimedia Commons, "HKMCD Redoubt exterior 1.JPG" and "HKMCD
Reception Area from Redoubt.JPG") and three from the courtyard ("Hong Kong Museum of Coastal Defence, the Redoubt.jpg",
"... February 2023 Px3 076.jpg" and "... Px3 110.jpg") show the tent's form: a round membrane with a scalloped hem,
held at the eaves by A-frame posts over a band of glazing. It rises in a concave curve to a ring with a glazed oculus,
and a ring of masts inside the courtyard lifts it into lower peaks, each mast tipped with a lightning rod.

The positions come from OpenStreetMap, whose outlines sit about 13 m south-south-east of the Esri photograph and agree with
the street map. The tent is OSM's roof ring (way 184277025, a 43 m circle), drawn as a circle 21 m in radius. The
redoubt's earth-covered block takes the moat's outer wall (way 184277075) as its outline. Every height is an estimate
from the photographs: the earth roof stands 2.5 m above the ground around it, the glazed band and posts reach 6 m, the
mast peaks 14 m, and the oculus ring 18 m. There are four masts, as the photographs show. Their places are estimated:
the view from the north entrance ramp shows two peaks in front, one to each side, and two behind, so they stand on
the diagonals, 11 m from the middle. The open gun emplacements on the earth roof and the batteries along the trail have no parts.
`along` runs north from the middle of the tent; `out` runs east.
"""

MOAT = [[114.2352842, 22.2817321], [114.2354004, 22.281931], [114.2354688, 22.2819512], [114.2358614, 22.2820508],
        [114.2362357, 22.2816702], [114.2362098, 22.2814105], [114.2362044, 22.2813786], [114.2361926, 22.2813786],
        [114.2361858, 22.2812642], [114.2358466, 22.2812212], [114.2357089, 22.2814298], [114.2352842, 22.2817321]]


def draw(h):
    import math
    s = h.site(0, 22.2817866, 114.2356319)     # the middle of the tent
    part = h.part
    p = []
    # The redoubt: casemates under an earth roof, inside the moat.
    p.append(part([list(c) for c in MOAT], 0, 2.5))
    # The glazed band under the hem, set back a little from it.
    p.append(part(s.circle(0, 0, 19.5), 2.5, 5.0))
    # The tent: a concave cone in steps, from the hem to the oculus ring.
    z = 5.0
    for radius, top in ((21.0, 6.5), (18.5, 8.0), (15.5, 9.6), (12.5, 11.4), (9.5, 13.2), (7.0, 14.8), (4.8, 16.4), (3.2, 17.4)):
        p.append(part(s.circle(0, 0, radius), z, top))
        z = top
    p.append(part(s.circle(0, 0, 2.4, 16), z, 18.0))
    # The lower peaks over the four masts, halfway out on the diagonals (north-east, south-east, south-west, north-west).
    for i in range(4):
        t = math.radians(45 + 90 * i)
        a, o = 11.0 * math.cos(t), 11.0 * math.sin(t)
        p.append(part(s.circle(a, o, 4.5, 16), 9.6, 14.0, 4.4, 'cone'))
    # Its mark on the map: the white tent with its mast peaks, on the posts, over the redoubt.
    mark = ['.....#.....',
            '....###....',
            '..#.###.#..',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '###########']
    # Seen as a visitor comes up from the lift tower and the walkway to the north-west: the camera looks south-east.
    return {'o': [[list(c) for c in MOAT]], 'p': p, 'v': 135, 'g': mark}
