"""San Antonio Museum of Art, 200 West Jones Avenue: the Lone Star Brewery brewhouse (1903-04), converted by Cambridge
Seven Associates (opened 1981), with later wings by Overland Partners (Nelson A. Rockefeller Center for Latin American
Art, 1998; Asian art wing, 2005).

Sources: the view from the car park across Jones Avenue (Wikimedia Commons, "Lone Star Brewery (1 of 1).jpg"): the
West Tower on the left, with a taller corner block and its turret, the East Tower on the right, a low two-storey entrance
block between them and the glass skybridge across at about the fourth floor; "SAMA (1).JPG" and "SAMA (2).JPG" (the
street front looking southeast, with the glass box standing behind the brick wall next to the West Tower); and Esri
World Imagery, which gives every footprint below (OpenStreetMap's outline is a rough sketch here, and offset). Published:
the towers are five storeys (the National Register nomination); the Rockefeller wing is 30,000 sq ft. Estimated from
the photograph, scaled from the two-storey entrance block at about 11 m: West Tower 26.5 m, its corner block 32 m and
the turret 36.5 m; East Tower 25 m with a raised middle to 27.5 m; the skybridge from 15 to 19 m; the glass box 19 m.
Heights of the wings behind and to the southeast are estimates from the aerial view. The sources I found do not say
which of the two later wings (the long block behind toward the river, or the skylit block at the southeast end) is the
Rockefeller wing; both are drawn. The river-landing pergola and pavilions are left out.
`along` runs southeast down Jones Avenue from the pin; `out` runs square to it, toward the avenue (southwest); the street
front is at out = 7.5 to 10.
"""


def draw(h):
    s = h.site(132, 29.43728, -98.48214)
    part = h.part
    p = []
    # The brewhouse front on Jones Avenue: the West Tower, its taller corner block and turret.
    p.append(part(s.box(-26, -13, -7, 9.4), 0, 26.5))
    p.append(part(s.box(-37.5, -26, -7, 9.4), 0, 32.0))
    p.append(part(s.box(-29.5, -26, -6.5, -3), 32.0, 36.5))
    # A stair tower behind it (the new dark steel stairs of 1981).
    p.append(part(s.box(-29, -23, -13.7, -7), 0, 20.0))
    # The low entrance block between the towers, under a metal roof, and the skybridge above it.
    p.append(part(s.box(-13, 13, -17, 8.75), 0, 13.5, 2.5, 'hipped'))
    p.append(part(s.box(-13, 13, -2.5, 2.5), 15.0, 19.2))
    # The East Tower, with its raised middle, the low annex beside it and the blocks behind it.
    p.append(part(s.box(8, 13, -1, 8.75), 0, 14.6))
    p.append(part(s.box(13, 28, -1, 10), 0, 25.0))
    p.append(part(s.box(19.5, 24.5, 4, 10), 25.0, 27.5))
    p.append(part(s.box(13, 28, -15.6, -1), 0, 15.0))
    p.append(part(s.box(28, 43, -15.6, 10), 0, 18.0))
    # Northwest of the West Tower: the brick front with the glass box behind it, and the block at the end of the row.
    p.append(part(s.box(-67.5, -37.5, -9.4, 7.5), 0, 11.0))
    p.append(part(s.box(-60, -37.5, -9.4, 1), 11.0, 19.0))
    p.append(part(s.box(-90, -67.5, -13.75, 7.5), 0, 10.0))
    # The wing behind, toward the river, across a court.
    p.append(part(s.box(-30, 10.6, -38.75, -23.75), 0, 12.0))
    p.append(part(s.box(-39.4, -30, -38.75, -16.25), 0, 9.0))
    # The southeast end: a round-roofed link, the long block that runs back toward the river, the skylit galleries.
    p.append(part(s.box(43, 50.6, -5, 8.75), 0, 9.0, 3.0, 'round'))
    p.append(part(s.box(50.6, 65, -38, 10), 0, 14.0))
    p.append(part(s.box(65, 92, -4, 8.75), 0, 9.0))
    p.append(part(s.box(67, 87, -1, 5.5), 9.0, 11.5, 2.5, 'round'))
    front = [(-90, 7.5), (-37.5, 7.5), (-37.5, 9.4), (-13, 9.4), (-13, 8.75), (13, 8.75), (13, 10), (43, 10), (43, 8.75),
             (50.6, 8.75), (50.6, 10), (65, 10), (65, 8.75), (92, 8.75), (92, -4), (65, -4), (65, -38), (50.6, -38),
             (50.6, -5), (43, -5), (43, -15.6), (13, -15.6), (13, -17), (-13, -17), (-13, -7), (-23, -7), (-23, -13.7),
             (-29, -13.7), (-29, -7), (-37.5, -7), (-37.5, -9.4), (-67.5, -9.4), (-67.5, -13.75), (-90, -13.75)]
    rear = [(-39.4, -16.25), (-30, -16.25), (-30, -23.75), (10.6, -23.75), (10.6, -38.75), (-39.4, -38.75)]
    # Its mark: the two towers, the turret on the left, the skybridge and the low block between them.
    mark = ['.#.........',
            '##.........',
            '####...####',
            '####...####',
            '###########',
            '####...####',
            '####...####',
            '###########',
            '###########']
    # Seen from Jones Avenue, as in the photographs: the camera looks northeast at the towers.
    return {'o': [s.ring(front), s.ring(rear)], 'p': p, 'v': 42, 'g': mark}
