"""Atlanta Contemporary (Atlanta Contemporary Art Center), 535 Means Street NW, Westside, Atlanta.

A warehouse complex built in stages from about 1920 to 1950 (a 1950s truck repair works among them), bought and
renovated by the centre (then Nexus) after a 1987 capital campaign, in phases from 1989 to 1994; galleries and lobby
reworked by Knox Jolly and Luke Wilkinson (BLDGS), 2015. The centre occupies the whole complex: galleries, lecture
hall, resource room, shop and 18 artist studios (Studio Artist Program), so it has a building of its own.

Sources: OpenStreetMap way 270006390 (one building outline for the whole complex; the museum node, 535 Means Street,
lies inside it at the pin) and Esri World Imagery for how the outline divides into roofs; Wikimedia Commons photographs
of the entrance (white painted brick front, the name painted on its parapet over a recessed porch, a white gabled shed
behind), the long brick studio wall with its row of rooftop light monitors, and the open steel truss plaza to the west
(a roofless frame, not drawn). Published: 35,000 sq ft for the complex (Wikipedia); the mapped outline covers about
3,700 m2. Every height is an estimate from the photographs (one storey, about 6 m; monitors about 2 m above the roof;
the gabled sheds about 7 to 8.5 m at the ridge).

Frame: `along` runs at 114 degrees (east-south-east, with Means Street and the long north and south walls), from the
pin; `out` runs square to it towards Means Street (south-south-west). The entrance faces west-north-west, onto the
plaza, so the camera looks along 114.
"""


def draw(h):
    s = h.site(114)
    P = h.part
    outline = s.ring([(-7.7, 18.3), (-7.8, -4.4), (-17.2, -4.2), (-28.9, -12.9), (-8.7, -35.3), (-4.3, -18.3),
                      (43.3, -22.7), (44.2, -18.0), (52.4, -18.4), (52.1, -23.8), (81.6, -24.3), (81.5, -26.7),
                      (119.1, -30.4), (120.6, -6.1), (82.5, -2.0), (82.7, 0.2), (53.1, 1.5), (53.2, -2.0),
                      (42.9, -1.2), (42.9, -8.6), (25.8, -8.0), (25.7, -10.4), (17.8, -9.5), (17.6, 4.1),
                      (42.8, 3.4), (43.0, 13.6), (15.1, 13.3), (15.2, 18.2)])
    parts = [
        # west gallery block, the entrance front on its west face
        P(s.ring([(-7.7, 18.3), (-7.8, -4.4), (-4.3, -18.3), (17.7, -20.3), (17.8, -9.5), (17.6, 4.1),
                  (15.1, 13.3), (15.2, 18.2)]), 0, 6.0),
        # north-west studio wing, set askew along Bankhead Avenue
        P(s.ring([(-7.8, -4.4), (-17.2, -4.2), (-28.9, -12.9), (-8.7, -35.3), (-4.3, -18.3)]), 0, 5.5),
        # middle: flat link, then the white gabled shed seen behind the entrance
        P(s.ring([(17.7, -20.3), (25.8, -21.0), (25.7, -10.4), (17.8, -9.5)]), 0, 6.0),
        P(s.ring([(25.8, -21.0), (43.3, -22.7), (44.2, -18.0), (42.9, -8.6), (25.8, -8.0)]), 0, 8.5, 2.5, 'gabled'),
        # south shed on Means Street, corrugated pitched roof
        P(s.ring([(17.6, 4.1), (42.8, 3.4), (43.0, 13.6), (15.1, 13.3)]), 0, 7.0, 1.5, 'gabled'),
        # low link between the sheds and the east blocks
        P(s.ring([(44.2, -18.0), (52.4, -18.4), (53.2, -2.0), (42.9, -1.2), (42.9, -8.6)]), 0, 5.5),
        # dark-roofed warehouse
        P(s.ring([(52.1, -23.8), (81.6, -24.3), (82.7, 0.2), (53.1, 1.5)]), 0, 6.5),
        # east warehouse, white roof
        P(s.ring([(81.5, -26.7), (119.1, -30.4), (120.6, -6.1), (82.5, -2.0)]), 0, 7.0),
    ]
    # rooftop light monitors: two rows of three on the studio wing, three on the gallery block
    for a, o in [(-15.5, -12.5), (-11.0, -17.5), (-8.5, -22.5), (-20.5, -16.5), (-16.0, -21.5), (-12.5, -26.5)]:
        parts.append(P(s.box(a - 2.2, a + 2.2, o - 1.6, o + 1.6), 5.5, 7.5))
    for a, o in [(2.0, -6.0), (2.0, 2.0), (2.0, 10.0)]:
        parts.append(P(s.box(a - 3.0, a + 3.0, o - 1.8, o + 1.8), 6.0, 8.0))
    g = [
        '....####...',
        '...######..',
        '###########',
        '###########',
        '#..#..#..##',
        '#..#..#..##',
        '#..#..#..##',
    ]
    return {'o': [outline], 'p': parts, 'v': 114, 'g': g}
