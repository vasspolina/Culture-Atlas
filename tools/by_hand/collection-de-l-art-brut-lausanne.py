"""Collection de l'Art Brut, in the Château de Beaulieu, Lausanne.

The visitor comes in from the avenue des Bergières, through a low range set across the end of an old barn whose clipped
gable carries the museum's name. South of the barn the château shows the garden one long front in three parts, two hipped
wings and a mansard-roofed middle; a square stair tower with a steep roof stands behind the east wing, whose attic is also
a gallery. The city of Lausanne's page gives the east wing to Rodolphe de Crousaz, 1763 to 1766, the rest of the front to
1767 to 1773, and the museum to 1976.

Measured: plan and roof heights from swisstopo's lidar surface and terrain models (2025 and 2021), read against the
swisstopo aerial photograph; OpenStreetMap's single outline stands one to two metres off them. Heights are above the garden
front; the courtyard by the museum's door lies about a metre higher. Seen in photographs (city of Lausanne, the museum,
Flickr, Wikimedia Commons): the entrance side, the tower from the north, the east front and the garden front.
Estimated: the lantern on the tower, the pediment of the east front, the size of the glazed entrance box.

`along` runs east-south-east with the garden front, `out` to its right, toward the garden.
"""


def draw(h):
    s = h.site(116.1, 46.52738, 6.62468)
    part, box = h.part, s.box

    def roof(ring, base, top, rise, shape, falls=None):
        q = part(ring, base, top, rise, shape)
        q[5] = falls
        return q

    east, south, west = 116.1, 206.1, 296.1
    p = []
    # The barn: tall roof along its length, with a clipped gable to the avenue.
    p.append(part(box(-4.6, 12.3, -3.6, 13), 0, 7.3))
    p.append(roof(box(-5.2, 12.8, -4, 13), 7.3, 13.6, 6.3, 'half-hipped', east))
    # The low entrance range across its end, a small gable over the door and the glazed box before it.
    p.append(roof(box(-17.8, 11.4, -7.4, -2.8), 0, 6.5, 1.1, 'gabled', south))
    p.append(roof(box(1.2, 4.7, -9, -4), 0, 7.4, 1.4, 'gabled', east))
    p.append(part(box(.4, 5.4, -10.4, -7.4), 0, 4.3))
    # The outbuilding to the west, its roof running down lower on the yard side.
    p.append(roof(box(-28, -18, -12.3, 1.2), 0, 10.3, 4.2, 'gabled', west))
    p.append(roof(box(-18, -15, -12.3, 1.2), 0, 6.3, 1, 'skillion', east))
    # The west wing of the garden front: one room deep, its roof cut off behind by the barn.
    p.append(part(box(-7.4, 11.5, 12.6, 20.4), 0, 8.1))
    p.append(roof(s.ring([(-7.9, 20.8), (-.4, 13), (11.5, 13), (11.5, 20.8)]), 8.1, 14, 5.9, 'skillion', south))
    p.append(roof(s.ring([(-7.9, 20.8), (-7.9, 13), (-.4, 13)]), 8.1, 14, 5.9, 'skillion', west))
    # The middle: a steep mansard slope, then a low hipped top; a small roof behind and a raised dormer before.
    p.append(part(box(11.5, 23.4, 11.8, 20.5), 0, 9))
    p.append(part(box(11.4, 23.5, 11.6, 21), 8.5, 9))
    for i in range(3):
        p.append(part(box(11.5 + .2 * i, 23.4 - .2 * i, 12.4 + .2 * i, 20.2 - .3 * i), 9 + .85 * i, 9.85 + .85 * i))
    p.append(roof(box(12, 22.9, 13, 19.5), 11.5, 13.3, 1.8, 'hipped'))
    p.append(roof(box(15, 20, 10.8, 15), 9, 12.6, 1.8, 'gabled', east))
    p.append(roof(box(16.5, 18.4, 18, 20.4), 9, 11.9, .7, 'round', east))
    # The east wing: a hipped block with a pediment on the garden front and one on the east.
    p.append(part(box(23.1, 41.3, -1.1, 20.4), 0, 8.2))
    p.append(roof(box(22.6, 41.8, -1.6, 20.8), 8.2, 15.3, 7.1, 'hipped'))
    p.append(roof(box(-2, 6, 16, 20.9), 8, 9.8, 1.7, 'gabled', east))
    p.append(roof(box(28.2, 36.2, 16, 20.9), 8, 9.8, 1.7, 'gabled', east))
    p.append(roof(box(37, 42, 5.4, 13.6), 0, 10.8, 2.5, 'gabled', south))
    # The stair tower: walls, a steep pyramid, the little lantern.
    p.append(part(box(30.2, 34.9, -3.7, 1), 0, 10.7))
    p.append(roof(box(29.7, 35.4, -4.2, 1.5), 10.7, 16.8, 6.1, 'pyramidal'))
    p.append(roof(box(32, 33.1, -1.9, -.8), 15.4, 17.9, 1, 'pyramidal'))

    outline = s.ring([(-28, -12.3), (-15, -12.3), (-15, -7.4), (.4, -7.4), (.4, -10.4), (5.4, -10.4), (5.4, -7.4), (11.4, -7.4),
                      (11.4, -3.6), (12.3, -3.6), (12.3, 11.8), (23.1, 11.8), (23.1, -1.1), (30.2, -1.1), (30.2, -3.7), (34.9, -3.7),
                      (34.9, -1.1), (41.3, -1.1), (41.3, 20.5), (-7.4, 20.5), (-7.4, 12.6), (-4.6, 12.6), (-4.6, -2.8), (-15, -2.8),
                      (-15, 1.2), (-28, 1.2)])
    # Its mark: the barn's clipped gable with two oval windows, over the low range and its door.
    mark = ['....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '###.###.###',
            '###########',
            '...........',
            '###########',
            '####...####',
            '####...####']
    # From the avenue, looking south-south-west, with the entrance and the tower.
    return {'o': [outline], 'p': p, 'v': 215, 'g': mark}
