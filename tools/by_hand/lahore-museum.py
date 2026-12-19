"""Lahore Museum, The Mall (Shahrah-e-Quaid-e-Azam), Lahore (Bhai Ram Singh with John Lockwood Kipling, 1890-94).

The red-brick Mughal-Gothic building on the south side of The Mall: a long two-storey front with a parapet, a square
central tower with four domed corner turrets under a ribbed dome and lantern, a lower domed pavilion on each side of
the tower, a white marble entrance porch in front of it, and top-lit galleries behind under light pitched roofs. The
Zamzama gun on The Mall in front is not part of the building.

Sources: OpenStreetMap's footprint (way 792447292, "Lahore Museum"), which matches Esri World Imagery at zoom 19 in
size and place; that imagery for the roofs (E-W pitched gallery roofs either side of a N-S central hall under the
tower, flat roofs on the end blocks, lower blocks behind); photographs on Wikimedia Commons: "Front View of Lahore
Museum.jpg", "Lahore Museum, Lahore.jpg", "Lahore Museum - panoramio.jpg" and "Lahore Museum Front View.jpg" (from
across The Mall). No heights are published: all are estimated from the photographs, scaled from the porch (7.4 m,
from a person standing in it) and the two storeys of the front: front parapet 13.5 m, side pavilions 14.5 m with domes
to 19.5 m, tower body 17.5 m, turret domes 24.5 m, main dome 27 m, lantern 30.5 m. The tower's and pavilions' widths are
read from the photographs against the 22.6 m central projection of the footprint; the porch (not in the footprint)
from the photographs.

`along` runs east along the front (bearing 92.5, square to the footprint's walls); `out` runs south, into the
building; the front faces north onto The Mall at out = -19 to -26, the porch to out = -31.
"""


def draw(h):
    s = h.site(92.5)
    part = h.part
    p = []
    box = s.box

    # The west end block (with its forward end pavilion) and the east end blocks, flat behind the parapet.
    p.append(part(box(-53.0, -38.8, -22.2, 16.7), 0, 13.5))
    p.append(part(box(24.5, 40.9, -22.3, -14.2), 0, 13.5))
    p.append(part(box(30.0, 38.5, -14.2, 16.3), 0, 13.5))
    p.append(part(box(38.5, 51.8, -14.2, 10.1), 0, 13.5))
    # The front range between the end blocks and the centre.
    p.append(part(box(-38.8, -19.9, -19.0, -14.0), 0, 13.5))
    p.append(part(box(2.7, 24.5, -14.2, -10.0), 0, 13.5))
    # The galleries behind the front: rows of pitched roofs running east-west, below the parapet.
    for o0, o1 in ((-14.0, -7.8), (-7.8, -1.6), (-1.6, 4.5)):
        p.append(part(box(-38.8, -13.6, o0, o1), 0, 14.0, 2.0, 'gabled'))
    for o0, o1 in ((-10.0, -3.5), (-3.5, 3.0), (3.0, 9.5), (9.5, 16.0)):
        p.append(part(box(-3.6, 30.0, o0, o1), 0, 14.0, 2.0, 'gabled'))
    # The central hall under the tower, its pitched roof running north-south.
    p.append(part(box(-13.6, -3.6, -14.2, 29.0), 0, 15.0, 2.5, 'gabled'))
    # Lower blocks behind, as the footprint has them.
    p.append(part(box(-38.8, -13.6, 4.5, 16.7), 0, 10.0))
    p.append(part(box(-38.4, -27.6, 16.7, 23.6), 0, 8.0))
    p.append(part(box(-27.6, -0.6, 16.7, 37.9), 0, 8.0))
    p.append(part(box(3.2, 16.4, 16.0, 29.0), 0, 8.0))
    p.append(part(box(16.4, 39.5, 16.3, 28.4), 0, 8.0))
    p.append(part(box(16.4, 19.7, 28.4, 34.4), 0, 6.0))
    p.append(part(box(13.0, 34.1, 34.4, 40.5), 0, 7.0))

    # The centre: a domed pavilion each side of the tower, its dome on a short drum.
    for a0, a1 in ((-19.9, -14.4), (-2.8, 2.7)):
        p.append(part(box(a0, a1, -25.8, -13.0), 0, 14.5))
        p.append(part(s.circle((a0 + a1) / 2, -21.5, 2.5, 24), 14.5, 19.5, 4.0, 'dome'))
    # The tower, its window stage set in between the four corner turrets, the dome and the lantern.
    ta, to = -8.6, -20.0
    p.append(part(box(-14.4, -2.8, -25.8, -14.2), 0, 17.5))
    p.append(part(box(-12.6, -4.6, -24.0, -16.0), 17.5, 20.5))
    for da in (-4.5, 4.5):
        for do in (-4.5, 4.5):
            p.append(part(s.circle(ta + da, to + do, 1.4, 16), 17.5, 24.5, 2.5, 'dome'))
    p.append(part(s.circle(ta, to, 3.4), 20.5, 22.0))
    p.append(part(s.circle(ta, to, 3.4), 22.0, 27.0, 5.0, 'dome'))
    p.append(part(s.circle(ta, to, 1.2, 16), 27.0, 30.5, 1.7, 'dome'))
    # The white marble porch in front of the tower.
    p.append(part(box(-15.1, -2.1, -31.0, -25.8), 0, 7.4))
    # Small domed turrets at the corners of the two forward end pavilions.
    for a, o in ((-52.0, -21.2), (-39.8, -21.2), (25.5, -21.3), (39.9, -21.3)):
        p.append(part(s.circle(a, o, 1.1, 12), 0, 16.5, 2.0, 'dome'))

    # The ground it covers: OpenStreetMap's footprint, with the porch added.
    outline = [(38.5, 10.1), (38.5, 16.3), (39.5, 16.3), (39.5, 28.4), (19.7, 28.4), (19.7, 34.4), (34.1, 34.4),
               (34.1, 40.5), (14.7, 40.5), (13.0, 38.7), (13.0, 36.2), (14.7, 34.4), (16.4, 34.4), (16.4, 29.0),
               (3.2, 29.0), (3.2, 31.1), (-0.6, 31.1), (-0.6, 37.9), (-27.6, 37.9), (-27.6, 23.6), (-38.4, 23.6),
               (-38.4, 16.7), (-52.8, 16.7), (-51.6, -16.4), (-53.2, -16.7), (-53.0, -22.1), (-38.8, -22.3),
               (-38.8, -17.3), (-41.2, -17.3), (-41.2, -14.2), (-34.3, -14.2), (-34.3, -19.0), (-19.9, -19.0),
               (-19.9, -25.8), (-15.1, -25.8), (-15.1, -31.0), (-2.1, -31.0), (-2.1, -25.8), (2.7, -25.8),
               (2.7, -18.5), (-1.1, -18.5), (-3.7, -16.2), (-5.0, -16.2), (-5.0, -14.2), (26.5, -14.2),
               (26.5, -17.3), (24.5, -17.3), (24.6, -22.3), (40.9, -22.3), (40.9, -17.3), (38.5, -17.3),
               (38.5, -14.2), (51.8, -14.2), (51.8, 10.1)]
    # Its mark: the front from The Mall, the lantern and dome over the turrets, the pavilion domes, the long front.
    mark = ['.....#.....',
            '....###....',
            '..#.###.#..',
            '..#######..',
            '.#.#####.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from The Mall: the camera looks south at the front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 182, 'g': mark}
