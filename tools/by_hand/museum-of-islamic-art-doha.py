"""Museum of Islamic Art, Doha (I. M. Pei, 2008), on its own island off the Corniche.

From photographs on Wikimedia Commons ("Doha, Museo de Arte Islámico 02.jpg", the view up the palm causeway;
"Museum of Islamic Art (6188166880).jpg", from the Corniche to the west; "IslamicArtMuseumDohaSkyline.jpg", from
above), an aerial picture, and OpenStreetMap's footprint. Published: five storeys in the main building, two in the
education wing, an atrium about 50 m high under the tower. Everything else is measured or estimated: the plan sizes
from the mapped footprint and the aerial picture (the tower, a 15.5 m square turned 45 degrees to the rest, is mapped),
the tier heights from the causeway photograph scaled by the tower's width, counted from the deck the building stands
on. OpenStreetMap gives the whole island one outline at 20 m and stands the tower 12 m west of the entrance axis; here
the stack is centred on the axis of the entrance, and the education wing runs 10 m further east than mapped, as its
roof does in the aerial picture. The sloping triangular facets between the tiers and the arched slots at the top of
the tower (the "eyes") are left out; the slots are in the mark.

`along` runs east-north-east (bearing 68) with the entrance front, from the low west block past the stack and the
arcaded court to the education wing; `out` runs south-south-east, towards the causeway and the Corniche. The pin
stands in the court; the stack's middle is at along = -26, out = 0, the entrance front at out = 33.
"""


def draw(h):
    s = h.site(68)
    part = h.part
    ca, co = -26.0, 0.0           # the middle of the stack, on the axis of the entrance

    def square(half, a=ca, o=co):
        return s.box(a - half, a + half, o - half, o + half)

    p = []
    # The low west block, over the water: service floors with rooflights, about a fifth of the whole height.
    p.append(part(s.box(-94, -55, -32, 33), 0, 10.0))
    # The stack. Its base, the corners left low.
    p.append(part(s.box(-55, 3, -32, 33), 0, 14.0))
    p.append(part(square(26), 14.0, 20.0))
    # Four tall bays, one in the middle of each side: the entrance front to the south with its arched portal,
    # the bay of the great window to the north, standing out over the water.
    p.append(part(s.box(ca - 11, ca + 11, 0, 33), 0, 29.0))
    p.append(part(s.box(ca - 11, ca + 11, -41, 0), 0, 29.0))
    p.append(part(s.box(-55, 3, co - 11, co + 11), 0, 29.0))
    # The square body between them, then a smaller square, then the octagon.
    p.append(part(square(20), 20.0, 29.0))
    p.append(part(square(16.5), 29.0, 33.0))
    c = 13.0 * 0.4142             # half a side of an octagon 26 m across
    p.append(part(s.ring([(ca + a, co + o) for a, o in ((13, -c), (13, c), (c, 13), (-c, 13), (-13, c), (-13, -c), (-c, -13), (c, -13))]),
                  33.0, 37.5))
    # The tower: a square turned 45 degrees, a corner to the entrance front.
    d = 15.5 / 2 ** 0.5
    p.append(part(s.ring([(ca + d, co), (ca, co + d), (ca - d, co), (ca, co - d)]), 37.5, 51.0))
    # The court between the stack and the education wing: an arcade on the south and a thinner one on the north,
    # open between its arches to the bay, and the pavilion in the middle of the fountains.
    p.append(part(s.box(3, 56, 21, 33), 0, 8.0))
    p.append(part(s.box(3, 56, -24, -20), 0, 8.0))
    p.append(part(s.box(3, 9, -20, 21), 0, 8.0))
    p.append(part(s.ring([s.of(q) for q in h.mapped['p'][1][0][0][:-1]]), 0, 9.0, 3.0, 'pyramidal'))
    # The education wing: two storeys, with a light court in it.
    p.append(part(s.box(56, 100, -36, -20), 0, 13.0))
    p.append(part(s.box(56, 100, -6, 33), 0, 13.0))
    p.append(part(s.box(56, 66, -20, -6), 0, 13.0))
    p.append(part(s.box(80, 100, -20, -6), 0, 13.0))
    # The ground it covers.
    o = s.ring([(-94, 33), (-94, -32), (ca - 11, -32), (ca - 11, -41), (ca + 11, -41), (ca + 11, -32), (3, -32), (3, -24),
                (56, -24), (56, -36), (100, -36), (100, 33)])
    # Its mark: the stack seen square on to the entrance, the tower's corner forward with a slot either side, the portal below.
    mark = ['...#####...',
            '...#.#.#...',
            '...#####...',
            '..#######..',
            '..#######..',
            '.#########.',
            '.#########.',
            '###########',
            '#####.#####',
            '####...####']
    # Seen square on to the entrance front, from over the water to the south-south-east.
    return {'o': [o], 'p': p, 'v': 338, 'g': mark}
