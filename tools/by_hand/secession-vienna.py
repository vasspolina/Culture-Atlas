"""Secession, Friedrichstrasse 12, Vienna (Joseph Maria Olbrich, 1897 to 1898; restored after war damage, 1945 to 1964).

OpenStreetMap maps the building well in plan: a front block with its two wings on Friedrichstrasse, the square entrance
block with its four corner pylons and the laurel dome, the exhibition hall behind and its two side wings, and the glass
roofs over them. That plan is kept here, square to the frontage, but the glass roofs were mapped standing inside the
walls (from the ground to 8 m, under 8.3 m and 10 m parts) and so never showed; here they stand on the roofs.

Sources: the front elevation from Friedrichstrasse ("Secession 2016, Vienna.jpg"), the three-quarter view from the
south ("Wien - Secessionsgebaeude.JPG") and a close view of the dome ("Wiener Secessionsgebaeude.jpg"), Wikimedia
Commons; the footprint of about 40 m by 30 m (Wikipedia); the dome's width of about 8.5 m (visitingvienna.com) and its
2,500 gilded leaves (secession.at). No heights are published. They are measured on the front elevation, using the
25.6 m frontage for scale and correcting for the camera's distance (about 33 m) where a part stands behind the facade:
the wings 9.5 m, the inscription attic 12.2 m, the entrance block 13.5 m, the pylons 16 m, the top of the dome about
19.3 m. The hall and its side wings (10 m, 8.3 m) and the glass roofs' heights are OpenStreetMap's.

`along` runs along the frontage on Friedrichstrasse from its north-east corner (along = 12.8) to its south-west corner
(along = -12.8); `out` runs back from the facade (out = 0) north-west towards Getreidemarkt, to the rear wall at 36.3.
"""


def draw(h):
    s = h.site(226.7, 48.200383, 16.365937)
    part = h.part
    p = []
    # The front block on Friedrichstrasse: the two plain white wings either side of the entrance.
    p.append(part(s.box(-12.8, 12.8, 0, 9.6), 0, 9.5))
    # The inscription attic over the portal, standing forward of the entrance block.
    p.append(part(s.box(-5.1, 4.4, 0, 2.3), 0, 12.2))
    # The entrance block, a cube, and the four pylons at its corners.
    p.append(part(s.box(-5.4, 5.0, 2.2, 12.3), 0, 13.5))
    for a0, a1 in ((2.6, 5.0), (-5.4, -3.1)):
        for o0, o1 in ((2.2, 4.4), (10.1, 12.3)):
            p.append(part(s.box(a0, a1, o0, o1), 0, 16.0))
    # The laurel dome: a sphere about 8.5 m across between the pylons, its lower half sunk in the block's curved attic.
    p.append(part(s.circle(-0.3, 7.3, 4.25), 13.5, 15.0))
    p.append(part(s.circle(-0.3, 7.3, 4.25), 15.0, 19.3, 4.3, 'dome'))
    # The exhibition hall behind, with the T of its rear wing, and the two lower side wings.
    p.append(part(s.ring([(10.1, 36.3), (10.1, 27.6), (7.5, 27.6), (7.5, 9.7), (-8.6, 9.6), (-8.8, 27.4), (-10.8, 27.4),
                          (-10.8, 36.3)]), 0, 10.0))
    p.append(part(s.ring([(10.1, 27.6), (7.5, 27.6), (7.5, 9.7), (14.9, 9.8), (14.8, 30.3), (10.1, 30.3)]), 0, 8.3))
    p.append(part(s.ring([(-10.9, 30.0), (-15.3, 29.9), (-15.4, 9.6), (-8.6, 9.6), (-8.8, 27.4), (-10.8, 27.4)]), 0, 8.3))
    # The glass roofs, as OpenStreetMap places them, standing on the walls: the hall's long one, the rear wing's, and
    # one over each side wing.
    p.append(part(s.box(-4.5, 3.7, 14.8, 24.6), 10.0, 12.4, 2.4, 'gabled'))
    q = part(s.box(-7.5, 6.4, 29.5, 34.7), 10.0, 11.5, 1.5, 'gabled')
    q[6] = 1
    p.append(q)
    p.append(part(s.box(8.9, 12.5, 13.5, 26.3), 8.3, 9.8, 1.5, 'gabled'))
    p.append(part(s.box(-13.6, -9.8, 13.4, 26.2), 8.3, 9.8, 1.5, 'gabled'))
    # The ground it covers: OpenStreetMap's outline, squared to the frontage.
    o = s.ring([(10.1, 36.3), (10.1, 30.3), (14.8, 30.3), (14.9, 9.8), (12.7, 9.8), (12.8, 0.0), (-12.8, 0.0),
                (-12.8, 9.5), (-15.4, 9.5), (-15.3, 29.9), (-10.9, 30.0), (-10.8, 36.3)])
    # Its mark: the front, the dome between the pylons over the attic, the low wings and the portal.
    mark = ['....###....',
            '...#####...',
            '..#.###.#..',
            '..#.###.#..',
            '..#######..',
            '..#######..',
            '###########',
            '#####.#####',
            '####...####',
            '####...####',
            '###########']
    # The facade faces south-east onto Friedrichstrasse: the camera looks north-west at it.
    return {'o': [o], 'p': p, 'v': 317, 'g': mark}
