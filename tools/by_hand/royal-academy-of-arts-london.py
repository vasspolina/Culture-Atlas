"""Royal Academy of Arts, Burlington House, Piccadilly, London, with 6 Burlington Gardens behind it.

Burlington House is a 17th-century mansion refaced in Palladian style by Colen Campbell (about 1717 to 1720). Sydney
Smirke added the third storey with its statue niches and built the top-lit Main Galleries on the garden behind it
(1867 to 1874). Banks and Barry built the Piccadilly range, with its arched gateway under a tower, and the east and west
wings around the courtyard (1868 to 1873); the learned societies use those. The Annenberg Courtyard lies between. To the
north the galleries run back to 6 Burlington Gardens (James Pennethorne, 1866 to 1870, built for the University of
London). The Academy has used that building since 2001 and opened the Weston Bridge link to it in 2018.

Sources: the OpenStreetMap multipolygon "Burlington House" (outer way 217873682, courtyard way 289751275) and the
way "Royal Academy" (6 Burlington Gardens, 96237005). These are footprints only, with no heights. Also used: Esri World
Imagery at zoom 19 (the courtyard, the gallery roof lights, the glazed dome of the Central Hall and the skylights of
Burlington Gardens) and Wikimedia Commons photographs. The photographs show the Piccadilly front from east and west
("Burlington House, Piccadilly.jpg", "2017 Burlington House 01.jpg", geograph 4460650) and the courtyard front
("Burlington House courtyard edited.jpg", "Burlington House Royal Academy of Arts London.jpg").

Published: the dates and architects. Plan positions come from the mapped outlines, simplified. No heights are
published. These are estimated from storey counts in the photographs. The courtyard front has three storeys at 20 m,
with corner pavilions raised to 22 m. The Piccadilly range and the courtyard wings stand at 19 m, the range's end
pavilions at 21.5 m and its tower over the gateway at 27 m. Gallery roofs and lanterns are 15 to 17 m, below the
courtyard front, which hides them in every courtyard photograph. The Central Hall dome tops out at 20 m. 6 Burlington
Gardens is 19 m, with its centre at 21 m. The link between the galleries and Burlington Gardens is 10 m.

`along` runs east-north-east along the Piccadilly front (bearing 62). `out` runs south-south-east, towards Piccadilly,
so the site lies at negative out. The code below uses depth d = -out, measured from the Piccadilly front: the courtyard
runs from d 16 to 64, the main block from 64 to 86, the galleries to 124, and Burlington Gardens from 137 to 178.
The origin is the south-west corner of the Piccadilly front, by Burlington Arcade.
"""

ORIGIN = (51.5084666, -0.1390733)   # south-west corner of the Piccadilly front


def draw(h):
    s = h.site(62, *ORIGIN)
    P = h.part

    def B(a0, a1, d0, d1):
        return s.box(a0, a1, -d0, -d1)

    def R(pts):
        return s.ring([(a, -d) for a, d in pts])

    p = [
        # Piccadilly range (Banks and Barry), its end pavilions and the tower over the gateway
        P(B(-15, 36, 0, 16), 0, 19),
        P(R([(-25.7, 0), (-15, 0), (-15, 16), (-25.7, 16)]), 0, 21.5),
        P(B(36, 46, 0, 16), 0, 21.5),
        P(B(-0.5, 14.5, -0.5, 13), 0, 25.5),
        P(B(1, 13, 0.5, 12), 25.5, 27.5, 1.5, 'hipped'),
        # courtyard wings, west (along Burlington Arcade) and east (against Albany)
        P(R([(-25.7, 16), (-12, 16), (-13, 61), (-28.7, 61)]), 0, 19),
        P(B(25, 39, 16, 61), 0, 19),
        # Burlington House main block: courtyard front with corner pavilions, Smirke's third storey
        P(B(-8, 19, 64, 84), 0, 20),
        P(B(-17, -8, 63, 86), 0, 22),
        P(B(19, 28, 63, 86), 0, 22),
        P(R([(-28.7, 61), (-17, 61), (-17, 88), (-30, 88)]), 0, 17),
        P(B(28, 40, 61, 88), 0, 17),
        # glazed roof of the Sackler Wing behind the main block's attic
        P(B(-6, 17, 84, 90), 15, 18.5, 2.5, 'gabled'),
        # Main Galleries (Smirke), top-lit, with roof lanterns, and the domed Central Hall
        P(R([(-30, 88), (42, 88), (42, 124), (-33, 124)]), 0, 15),
        P(B(-26, -8, 92, 104), 15, 17, 2, 'gabled'),
        P(B(14, 38, 92, 104), 15, 17, 2, 'gabled'),
        P(B(-26, -8, 112, 121), 15, 17, 2, 'gabled'),
        P(B(14, 38, 112, 121), 15, 17, 2, 'gabled'),
        P(s.circle(3, -108, 6), 15, 17),
        P(s.circle(3, -108, 5.5), 17, 20, 3, 'dome'),
        # link to Burlington Gardens (the Weston Bridge range)
        P(R([(-33.1, 124), (33.3, 127), (32.9, 135.3), (-33.5, 132.3)]), 0, 10),
        # 6 Burlington Gardens (Pennethorne), its raised centre and roof lights
        P(R([(-34.4, 137), (35.6, 138.2), (35.7, 156.1), (34.9, 173), (33.2, 177.5), (-36, 174.1)]), 0, 19),
        P(B(-12, 10, 160, 177), 0, 21),
        P(B(-26, -10, 142, 150), 19, 20.5, 1.5, 'gabled'),
        P(B(8, 24, 142, 150), 19, 20.5, 1.5, 'gabled'),
    ]

    outline = [
        R([(-25.7, 0), (46, 0), (46, 11.3), (40.6, 17), (37.2, 24.4), (45.6, 25.6), (43, 44.2), (38.6, 48.8),
           (43.3, 61.4), (38.4, 70.4), (39.8, 83.1), (36.7, 91.2), (40.3, 118.8), (39.9, 127.4), (-33.1, 123.8),
           (-28.9, 64.3), (-25.7, 13.1)]),
        R([(-33.1, 124), (33.3, 127), (32.9, 135.3), (-33.5, 132.3)]),
        R([(-34.4, 137), (35.6, 138.2), (35.7, 156.1), (34.9, 173), (33.2, 177.5), (-36, 174.1)]),
    ]

    # the courtyard front: corner pavilions with their raised attic, three storeys of windows
    mark = [
        '###.....###',
        '###########',
        '#.##.#.##.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': outline, 'p': p, 'v': 332, 'g': mark}
