"""Boise Art Museum, 670 West Julia Davis Drive, Julia Davis Park, Boise, Idaho (opened 1937 as the Boise Gallery of
Art, a WPA building; renovated 1972 and 1988; expanded 1997 with offices, storage, studios and a sculpture court).

The 1937 building is wrapped by the later work: from Julia Davis Drive (north-west) it reads as one low block of
concrete masonry with two red bands, a lean-to of standing-seam metal along the front on either side, and a tall
yellow portal framing the glass entrance in the middle. Behind, a raised core with skylight monitors. On the
sculpture court (the notch in the south-east side) stands the 1997 gallery: a long barrel-vaulted hall of pale
concrete with tall windows on its long side and a yellow portal on its gable.

Sources: OpenStreetMap way 449008123 "Boise Art Museum" (one part, building:levels 1, no heights), which matches the
roof on the Esri World Imagery aerial to about 1 m; its outline is kept. Photographs seen: Wikimedia Commons "Boise
Art Museum Panorama", "Boise Art Museum Entrance", "Boise Art Museum.JPG", "Boise Art Museum (1)" to "(3)" (all
the Julia Davis Drive front) and "Boise Art Museum Sculpture Garden" (the vaulted hall from the court). The aerial
shows the lean-to strips, the skylit core and the vault's position and size. No dimension is published: every
height is estimated from the photographs against the doors (about 2.4 m): front wall 4.6 m, lean-to up to 6.8 m,
portal 9 m, vault eaves about 8.5 m and crown 10.8 m.

Frame: h.site(35) at the pin: `along` runs north-east along the Julia Davis Drive front, `out` runs south-east, into
the building, in metres; the front wall stands at out = -18.
"""

BEARING = 35
FRONT, LEAN = -18.2, -13.0      # front wall line; where the lean-to meets the flat roof
BODY = 6.8                      # flat roof behind the lean-to (estimated)


def draw(h):
    s = h.site(BEARING)
    part = h.part
    o = [s.ring([(29.1, -18.1), (4.7, -18.0), (4.6, -22.2), (-5.2, -22.1), (-5.1, -18.5), (-30.4, -18.3),
                 (-30.4, -6.3), (-34.4, -6.3), (-34.2, 34.6), (5.1, 34.4), (5.1, 18.5), (28.0, 18.4), (28.0, 15.7),
                 (43.5, 15.6), (43.4, -0.6), (32.6, -0.5), (32.5, -5.9), (29.2, -5.9)])]
    falls = (BEARING - 90) % 360    # toward the street
    p = [
        # The lean-to roofs on either side of the portal, rising from the 4.6 m front wall.
        [[s.box(-30.4, -5.1, FRONT, LEAN)], 0, BODY, BODY - 4.6, 'skillion', falls, 0],
        [[s.box(4.7, 29.1, FRONT, LEAN)], 0, BODY, BODY - 4.6, 'skillion', falls, 0],
        # The main body behind them, up to the sculpture court and the north-east wing.
        part(s.ring([(29.1, LEAN), (-30.4, LEAN), (-30.4, 9.0), (-5.0, 9.0), (-5.0, 34.5), (5.1, 34.4),
                     (5.1, 18.5), (28.0, 18.4), (28.0, -5.9), (29.2, -5.9)]), 0, BODY),
        # The south-west range at the back, behind the vault, a little lower.
        part(s.ring([(-30.4, 9.0), (-30.4, -6.3), (-34.4, -6.3), (-34.2, 34.6), (-5.0, 34.5), (-5.0, 9.0)]), 0, 6.0),
        # The north-east wing on the court.
        part(s.ring([(28.0, 15.7), (43.5, 15.6), (43.4, -0.6), (32.6, -0.5), (32.5, -5.9), (28.0, -5.9)]), 0, 5.4),
        # Raised core with its two skylight monitors and the lantern over the middle.
        part(s.box(-13.0, 16.0, -12.0, 8.5), BODY, 7.8),
        part(s.box(11.0, 16.0, -5.0, 3.5), 7.8, 8.7),
        part(s.box(-14.0, -9.5, -4.5, 4.0), 7.8, 8.7),
        part(s.box(-3.5, 3.5, -3.5, 3.0), 7.8, 9.0),
        # The yellow entrance portal on the street, standing above the roofs.
        part(s.box(-5.2, 4.7, -22.2, LEAN), 0, 9.0),
        # The 1997 barrel-vaulted gallery on the sculpture court, its yellow gable portal on the south-east end.
        part(s.box(-5.0, 5.1, 9.0, 34.2), 0, 10.8, 2.3, 'round'),
        part(s.box(-3.8, 0.8, 34.2, 35.2), 0, 8.4),
    ]
    mark = ['...#####...',
            '...#...#...',
            '...#...#...',
            '.###...###.',
            '####...####',
            '####...####',
            '####...####']
    # Seen from Julia Davis Drive, looking south-east at the portal and the lean-to roofs.
    return {'o': o, 'p': p, 'v': 125, 'g': mark}
