"""Taragaon Museum (Taragaon Next), Kathmandu: the brick hostel by the architect Carl Pruscha, a museum since 2014. Low
flat-roofed rooms under barrel vaults with round glazed ends stand along a paved lane, beside one long vaulted gallery;
north of a sunken court four studio houses slope down side by side behind a tall wall with a blind circle; the cafe
house stands to the east and a larger sloping house closes the south end.

From photographs of the lane from the cafe roof, of the court, the circle wall, the studio houses and the south house
(Anuj Daga's blog, Round City, ArchDaily, Flickr). The plan is measured on the Esri aerial and matched to the photographs
by the way each roof slopes and by the shadows; OpenStreetMap's outline fits the south house, and lies 4 to 6 m too far
west for the others. No height is published: people in the photographs give the circle wall about 6 m, the south house
7.4 m, the vaults about 4.2 m and the rooms 3 m, all estimates, as are the walls round the yard north of the cafe. The number and place of the
vaults west of the lane are read through deep shadow and may be off by a metre or two. Left out: the small unidentified
building to the south-east, the garden walls and the sunken court itself.
`along` runs 11.5 degrees south of east, across the lane; `out` runs down the lane, southwards.
"""
import math


def draw(h):
    b = 101.5
    lat, lon = 27.7205307, 85.3562140
    s = h.site(b, lat, lon)
    su, cu = math.sin(math.radians(b)), math.cos(math.radians(b))
    p = []

    def at(x, y):
        """A point of the aerial (12.5 pixels to the metre, 500, 500 at the middle) in the frame."""
        e, n = (x - 500) / 12.5, (500 - y) / 12.5
        return e * su + n * cu, e * cu - n * su

    def box(x, y, along, out, base, top, roof=0, shape='', down=None):
        a, o = at(x, y)
        q = h.part(s.box(a - along / 2, a + along / 2, o - out / 2, o + out / 2), base, top, roof, shape)
        q[5] = down
        p.append(q)

    def span(a0, a1, o0, o1, base, top, roof=0, shape='', down=None):
        q = h.part(s.box(a0, a1, o0, o1), base, top, roof, shape)
        q[5] = down
        p.append(q)

    # --- The four studio houses: a high back, then a long roof falling east to the path, a lower one beside it.
    for x, y in ((676, 277), (661, 346), (647, 415), (633, 484)):
        a, o = at(x, y)
        span(a - 11.0, a - 7.0, o - 1.7, o + 1.7, 0, 5.7)
        span(a - 7.0, a - 0.6, o - 1.7, o + 1.7, 0, 5.7, 3.8, 'skillion', b)
        span(a - 9.5, a - 5.0, o - 3.8, o - 1.7, 0, 4.2)
        span(a - 5.0, a, o - 3.8, o - 1.7, 0, 4.2, 2.7, 'skillion', b)
        span(a - 0.6, a + 0.4, o - 1.7, o + 1.7, 0, 1.4)
    # The end wall to the court, higher than the roofs, with the great blind circle.
    a, o = at(633, 484)
    span(a - 12.2, a - 6.9, o + 1.7, o + 2.2, 0, 6.2)
    span(a - 6.9, a, o + 1.7, o + 2.2, 0, 6.2, 3.7, 'skillion', b)
    span(a, a + 1.2, o + 1.7, o + 2.2, 0, 2.2)
    for r, z0, z1 in ((0.9, 1.0, 1.5), (1.5, 1.5, 2.0), (1.65, 2.0, 3.3), (1.5, 3.3, 3.8), (0.9, 3.8, 4.3)):
        span(a - 9.4 - r, a - 9.4 + r, o + 2.2, o + 2.4, z0, z1)

    # --- The long vaulted gallery east of the lane.
    box(545, 697, 4.4, 15.6, 0, 4.1, 1.9, 'round')
    box(545, 697, 5.2, 14.8, 0, 2.5)
    # --- The rooms west of the lane: flat roofs, with vaults running across them.
    for x, y, w, d in ((440, 545, 6.6, 6.0), (452, 618, 6.6, 6.0), (434, 690, 7.2, 5.6), (424, 757, 6.6, 5.2)):
        box(x, y, w, d, 0, 3.0)
    for x, y in ((436, 541), (452, 612), (432, 684)):
        box(x, y, 7.6, 3.8, 0, 4.4, 1.9, 'round')
    # The room by itself to the north-west.
    box(352, 452, 7.4, 7.0, 0, 3.0)
    box(362, 440, 3.9, 7.8, 0, 4.4, 1.9, 'round')

    # --- The cafe house: a terrace over the ground floor, the upper storey behind it, a walled yard to the north.
    box(690, 592, 8.4, 5.8, 0, 3.4)
    box(794, 612, 8.4, 5.8, 0, 6.4)
    box(742, 603, 1.2, 5.8, 3.4, 5.0)
    a0, o0 = at(664, 420)
    a1, o1 = at(846, 590)
    span(a0, a1, o0, o0 + 0.4, 0, 3.0)
    span(a1 - 0.4, a1, o0, o1 - 2.0, 0, 3.0)

    # --- The south house, on OpenStreetMap's outline: low rooms, a stepped middle, the peak, the long fall eastwards.
    q = h.site(b, 27.7200363 + 15.05 / 111320, 85.3566196 - 45.8 / 98555)

    def south(a0, a1, o0, o1, base, top, roof=0, shape='', down=None):
        r = h.part(q.box(a0 - 12.75, a1 - 12.75, o0, o1), base, top, roof, shape)
        r[5] = down
        p.append(r)

    south(0, 4.2, -3.95, 3.95, 0, 3.3)
    south(4.2, 7.6, -3.4, 3.95, 0, 4.8)
    south(7.6, 14.4, -3.95, 3.95, 0, 6.4)
    south(14.4, 15.9, -3.95, 3.95, 0, 7.4)
    south(15.9, 23.0, -3.95, 3.95, 0, 7.4, 4.5, 'skillion', b)
    south(23.0, 25.5, -3.4, 3.4, 0, 2.9)

    def outline(x, y, along, out):
        a, o = at(x, y)
        return s.box(a - along / 2, a + along / 2, o - out / 2, o + out / 2)

    a, o = at(655, 380)
    return {
        'o': [s.box(a - 11.8, a + 0.8, o - 12.4, o + 10.8), outline(545, 697, 5.2, 15.6), outline(438, 652, 7.4, 23.5),
              outline(352, 452, 7.4, 7.0), outline(742, 602, 16.8, 5.8), q.box(-12.75, 12.75, -3.95, 3.95)],
        'p': p,
        'v': 330,
        'g': ['####.......',
              '#####......',
              '######.....',
              '#..####....',
              '....####...',
              '....#####..',
              '....######.',
              '#..########',
              '###########'],
    }
