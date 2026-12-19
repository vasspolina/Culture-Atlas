"""Worcester Art Museum, 55 Salisbury Street, Worcester, Massachusetts.

One block between Salisbury Street (north), Tuckerman Street (east), Institute Road (south) and Lancaster Street
(west), built in five campaigns: the original building of 1897-98 (Stephen C. Earle; light Roman brick, a fourth floor
added in 1938-40); a two-storey rear wing of 1921 with three skylit galleries; the limestone Salisbury Street building
of 1931-33 (William T. Aldrich), set in front of the original, galleries round the skylit Renaissance Court; the
L-shaped concrete Higgins Education Wing of 1970 (The Architects Collaborative) round the Stoddard courtyard, with the
Lancaster Street entrance; and the three-storey Hiatt Wing of 1983 (Irwin A. Regent) on the east side of the original.

Sources: the museum's own building history page (wings, dates, storeys, floor areas); Wikipedia; photographs on
Wikimedia Commons ("Worcester Art Museum (Massachusetts).jpg", the Salisbury Street front; the panoramio views from
Salisbury, Tuckerman and Lancaster Streets, which show the 1933 front and side, the original building's west wall
behind it at about the same height, and the lower Higgins wing); the 1898 building in the Library of Congress photograph;
Esri aerial imagery for the roofs (the copper hipped roofs round the 1933 building's glazed court, the three skylights of
the 1921 wing, the roof monitors along Institute Road). The ground is OpenStreetMap's outline (way 89633213), which
fits the aerial view; the division into wings is read from the roofs. No heights are published: the 1933 parapet at
15.2 m is scaled from the front photograph (width 46.4 m), the rest are estimates from photographs, storeys and shadows.

`along` runs east along the Salisbury Street front from its northwest corner; `out` runs south, into the block.
"""


def draw(h):
    s = h.site(99.5, 42.2736233, -71.8021749)
    part = h.part
    R, B = s.ring, s.box
    p = []
    # The 1933 Salisbury Street building: a two-storey limestone block to a flat parapet.
    p.append(part(R([(0, 0), (46.4, 0.1), (47.2, 35.0), (0.5, 35.0)]), 0, 15.2))
    # Its copper roofs, hipped and low behind the parapet, on the three gallery wings round the court.
    p.append(part(B(0.6, 45.8, 0.6, 10.5), 15.2, 17.4, 2.2, 'hipped'))
    p.append(part(B(0.6, 11.0, 10.5, 33.0), 15.2, 17.4, 2.2, 'hipped'))
    p.append(part(B(35.8, 46.4, 10.5, 34.4), 15.2, 17.4, 2.2, 'hipped'))
    # The Renaissance Court's glazed hipped roof, rising above the wings.
    p.append(part(B(11.0, 35.8, 9.0, 28.0), 15.2, 19.5, 4.3, 'hipped'))
    # The original building of 1898 behind it, with the fourth floor of 1938-40: flat roof, about the 1933 parapet.
    p.append(part(R([(0.5, 35), (39.3, 35), (39.3, 62.2), (2.2, 62.2)]), 0, 15.8))
    p.append(part(B(13, 22, 46, 52), 15.8, 17.0, 1.2, 'hipped'))      # its skylight
    # The Hiatt Wing of 1983 on its east side, three storeys, its corner cut on the diagonal toward Tuckerman Street.
    p.append(part(R([(39.3, 35), (60.7, 34.9), (61.1, 54.8), (56.1, 59.4), (50.2, 59.7), (50.3, 62.4), (39.3, 62.2)]), 0, 13.0))
    # The two-storey rear wing of 1921 with its three gabled skylights.
    p.append(part(B(6.0, 39.4, 62.2, 75.7), 0, 8.5))
    for a in (9.0, 17.0, 25.0):
        p.append(part(B(a, a + 6.6, 63.0, 75.0), 8.5, 10.7, 2.2, 'gabled'))
    # The Higgins Education Wing of 1970: concrete, an L round the courtyard, along Lancaster Street and Institute Road.
    p.append(part(R([(-5.5, 58.0), (2.2, 58.0), (2.2, 62.2), (6.0, 62.2), (6.1, 109.4), (-4.0, 109.4), (-5.0, 73.2)]), 0, 10.5))
    p.append(part(R([(-4.0, 109.4), (44.2, 109.4), (44.1, 105.6), (62.5, 105.6), (62.8, 111.8), (54.3, 111.9),
                     (54.5, 117.0), (-3.7, 117.0)]), 0, 10.5))
    # Its south band along Institute Road: lower, under a row of sloping roof monitors over the studios.
    p.append(part(R([(-3.7, 117.0), (54.5, 117.0), (54.5, 126.2), (-3.4, 127.1)]), 0, 7.0))
    for a0, a1 in ((-3.5, 7.5), (11.0, 33.0), (37.5, 50.5)):
        ring = R([(a0, 117.5), (a1, 117.5), (a1, 126.3), (a0, 126.5)])
        p.append([[ring], 7.0, 10.0, 3.0, 'skillion', 9.5, 0])
    # The ground, as OpenStreetMap outlines it.
    o = [[-71.8016197, 42.2735539], [-71.8018977, 42.2735886], [-71.8021749, 42.2736233], [-71.8022641, 42.273107],
         [-71.8023119, 42.2731122], [-71.8023573, 42.2731172], [-71.8023819, 42.2729826], [-71.8024699, 42.272502],
         [-71.8017752, 42.2724246], [-71.8017484, 42.2725516], [-71.8016466, 42.2725396], [-71.8016382, 42.2725948],
         [-71.8018578, 42.2726226], [-71.801865, 42.2725899], [-71.8023207, 42.2726453], [-71.8022545, 42.2729434],
         [-71.8020414, 42.2729175], [-71.8018544, 42.2728948], [-71.8018289, 42.273014], [-71.8016974, 42.2729962],
         [-71.8016935, 42.2730198], [-71.8016223, 42.273014], [-71.8015527, 42.2730474], [-71.8015175, 42.2732242],
         [-71.8016801, 42.2732442]]
    # Its mark: the Salisbury Street front, cornice, pilastered upper storey between end bays, three doors, the steps.
    mark = ['###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
            '..#######..']
    # Seen from Salisbury Street near the Tuckerman Street corner: the camera looks south-southwest at the front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 200, 'g': mark}
