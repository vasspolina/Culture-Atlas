"""Aomori Museum of Art, Aomori (Jun Aoki & Associates; competition 2000, built 2002-2005, opened 2006).

A white-painted brick volume laid over trenches cut in the ground beside the Sannai-Maruyama Jomon site; two floors
below ground and two above. Sources: Japanese Wikipedia (building area 7,130 m2, floor area 15,837 m2, 2 basements,
2 storeys), the OpenStreetMap footprint (way 295042305, 8,070 m2, unnamed; the museum node 青森県立美術館 stands inside
it), the 2011 aerial on Wikimedia Commons ("Aomori Prefectural Sports Park & Art Museum in 2011.jpg") and the views
from the lawn to the south-east (Commons "140913 Aomori Museum of Art Japan01s3.jpg", "...03n.jpg",
"Aomori Museum of Art.jpg"). The footprint is OpenStreetMap's, which matches the aerial: a broad main block, an east
wing and a south wing round the sunken trench court, a short link west towards the Sannai-Maruyama site.

Heights are estimated from the photographs (no published height): the south wing's end, the east wing and the main
block all top out at about 12 m (the south wing only looks taller because it stands nearer the lawn; nothing shows
above the east wing from there); the east wing's ground storey is recessed under a deep band, about 5.5 m. The
four-storey Aleko Hall void (16 m room height, Bauwelt) is mostly below ground and is not drawn above the roof.
`along` runs east, `out` runs south, metres from the pin.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def R(pts):              # points as (east, north)
        return s.ring([(x, -y) for x, y in pts])

    p = []
    # The main block: one flat white roof, its east side cut on the slant.
    p.append(part(R([(-52.2, -25.0), (-21.7, -24.4), (-21.7, -17.0), (18.5, -16.6), (18.3, 5.5), (21.6, 21.7),
                     (22.0, 23.6), (27.1, 42.7), (9.1, 42.9), (-3.5, 42.8), (-32.4, 42.9), (-52.5, 44.3)]), 0, 12.0))
    # The east wing: a recessed glazed ground storey under the deep white band, then the closed upper storey.
    p.append(part(R([(18.5, -18.6), (54.3, -19.2), (54.8, -35.3), (2.8, -35.4), (2.8, -18.6)]), 0, 5.5))
    p.append(part(R([(18.5, -16.6), (56.3, -17.2), (56.8, -37.3), (2.8, -37.4), (2.8, -17.0)]), 5.5, 12.0))
    # The pier that closes the east wing at its east end, full height.
    p.append(part(R([(52.3, -17.1), (56.3, -17.2), (56.8, -37.3), (52.8, -37.3)]), 0, 12.0))
    # The south wing: a closed white box standing straight on the lawn, its window to the south.
    p.append(part(R([(-21.7, -24.4), (2.8, -24.4), (2.8, -70.7), (-22.0, -70.6)]), 0, 12.0))
    # The north side: two lower blocks.
    p.append(part(R([(-52.5, 44.3), (-52.5, 54.8), (-38.7, 54.9), (-38.7, 42.8)]), 0, 8.0))
    p.append(part(R([(-32.4, 42.9), (-32.4, 60.9), (-3.9, 60.6), (-3.5, 42.8)]), 0, 8.0))
    # The low link running west towards the Sannai-Maruyama site.
    p.append(part(R([(-52.2, 30.0), (-101.4, 29.9), (-101.2, 43.2), (-84.0, 43.5), (-84.2, 34.0), (-52.4, 34.1)]),
                  0, 4.5))

    o = [R([(27.1, 42.7), (22.0, 23.6), (21.6, 21.7), (18.3, 5.5), (18.5, -16.6), (56.3, -17.2), (56.8, -37.3),
            (35.3, -37.4), (2.8, -37.4), (2.8, -70.7), (-22.0, -70.6), (-21.7, -24.4), (-52.1, -25.0), (-52.2, 30.0),
            (-101.4, 29.9), (-101.2, 43.2), (-84.0, 43.5), (-84.2, 34.0), (-52.4, 34.1), (-52.5, 44.3), (-52.5, 54.8),
            (-38.7, 54.9), (-38.7, 42.8), (-32.4, 42.9), (-32.4, 60.9), (-3.9, 60.6), (-3.5, 42.8), (9.1, 42.9)])]
    g = [
        '...........',
        '...........',
        '...........',
        '####.......',
        '###########',
        '#.##.......',
        '###########',
        '####......#',
        '###########',
    ]
    # Seen as from the lawn to the south-east: the south wing's end to the left, the east wing's long front behind.
    return {'o': o, 'p': p, 'v': 315, 'g': g}
