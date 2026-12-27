"""Royal West of England Academy, Queen's Road, Bristol: a stepped classical front of 1857 facing the Victoria Rooms, with
an attic of carved lunettes, a group of figures on top and a chimney at each end of it. Interiors by Charles Underwood, front
by J. R. Hirst, altered in 1912 by S. S. Reay and H. Dare Bryan (Wikipedia, after the National Heritage List, 1282156).

Sources: OpenStreetMap's outline (way 91186164), which leaves out the ground floor's forward part; the Environment Agency's
1 m lidar surface; photographs of the front (Flickr 14088981, 14984000049, 19995679201, 9597639223); Esri's aerial view.
Measured by lidar, above the pavement: ground floor 6.4 m, first floor's balustrade 13.2 m, attic 16.7 m, great gallery ridge
18.2 m, side galleries' ridges 14 to 15.2 m, the low rear range 8 m; and the depth of the forward ground floor, 2.6 m.
Estimated from the photographs: the figures (19.4 m), chimneys (19.6 m), urns, niches left out.
`along` runs up Queen's Road along the front to the south (bearing 170); `out` runs from the building to the street, west.
"""
A, O = 170, 260


def draw(h):
    s = h.site(A)
    p = []

    def add(ring, base, top, roof=0, shape='', down=None):
        q = h.part(ring, base, top, roof, shape)
        q[5] = down
        p.append(q)

    c = -3.0                                                               # the front's middle
    # ground floor, standing forward, with its balustrade and porch
    add(s.box(-20.4, 14.4, 10.0, 16.9), 0, 5.6)
    add(s.box(-20.7, 14.7, 16.4, 17.2), 5.3, 5.7)
    add(s.box(-20.4, 14.4, 16.5, 16.9), 5.7, 6.5)
    add(s.box(c - 2.2, c + 2.2, 16.9, 17.8), 0, 5.7)
    add(s.box(c - 2.4, c + 2.4, 16.5, 18.0), 5.7, 6.6)
    add(s.box(c - 1.2, c + 1.2, 16.9, 17.6), 6.6, 7.8)                     # the royal arms
    # first floor
    add(s.box(-16.8, 10.8, 1.8, 14.0), 0, 12.3)
    add(s.box(-17.2, 11.2, 13.4, 14.4), 11.6, 12.3)                        # cornice
    for a0, a1 in ((-16.8, c - 7.0), (c + 7.0, 10.8)):
        add(s.box(a0, a1, 13.6, 14.0), 12.3, 13.2)                         # balustrade
    add(s.box(-16.8, -16.4, 2.2, 14.0), 12.3, 13.2)
    add(s.box(10.4, 10.8, 2.2, 14.0), 12.3, 13.2)
    for a in (-16.4, -15.0, -10.6, 4.6, 9.0, 10.4):
        add(s.circle(a, 13.8, 0.3, 8), 13.2, 14.3)                         # urns
    for a in (-16.2, -12.6, -10.2, -7.4, -4.6, -1.6, 1.3, 4.2, 6.6, 10.2):
        add(s.box(a - 0.35, a + 0.35, 14.0, 14.25), 6.4, 11.6)             # pilasters
    # attic, figures and chimneys
    add(s.box(c - 7.0, c + 7.0, 5.0, 13.9), 12.3, 15.9)
    add(s.box(c - 7.3, c + 7.3, 13.0, 14.2), 15.6, 15.9)
    add(s.box(c - 7.0, c + 7.0, 13.4, 13.9), 15.9, 16.8)
    add(s.box(c - 2.6, c + 2.6, 12.9, 13.9), 16.8, 17.5)
    add(s.box(c - 1.7, c + 1.7, 12.9, 13.9), 17.5, 18.6)
    add(s.box(c - 0.5, c + 0.5, 12.9, 13.9), 18.6, 19.4)
    for a in (c - 6.3, c + 6.3):
        add(s.box(a - 0.65, a + 0.65, 8.8, 12.4), 15.9, 19.2)
        add(s.box(a - 0.85, a + 0.85, 8.6, 12.6), 19.2, 19.7)
    for a in (c - 6.6, c - 4.2, c + 4.2, c + 6.6):
        add(s.circle(a, 13.6, 0.3, 8), 16.8, 17.9)
    # galleries behind, under hipped and glazed roofs
    add(s.box(-9.3, 9.6, -24.3, 1.8), 0, 12.4)
    add(s.box(-8.9, 2.4, -12.2, 5.0), 12.4, 18.3, 2.4, 'hipped', A)
    add(s.box(-9.0, 0.4, -24.0, -12.4), 12.4, 15.3, 2.7, 'hipped', A)
    add(s.box(0.6, 9.0, -23.8, -12.4), 12.4, 14.2, 1.7, 'hipped', A)
    add(s.box(2.8, 9.6, -12.2, 1.0), 12.4, 14.2, 1.7, 'hipped', A)
    add(s.box(4.4, 10.3, 2.4, 13.4), 12.3, 14.3, 1.8, 'hipped', A)
    add(s.box(-16.3, -10.4, 2.4, 13.4), 12.3, 14.4, 1.9, 'hipped', A)
    add(s.box(-6.6, 1.8, -35.7, -24.3), 0, 8.2, 2.6, 'gabled', A)
    add(s.box(1.8, 5.2, -29.2, -24.3), 0, 9.2)
    o = [(-20.4, 16.9), (-20.4, 10.0), (-16.8, 10.0), (-16.7, 1.8), (-9.3, 1.8), (-9.3, -24.3), (-6.6, -24.3), (-6.6, -35.7), (1.8, -35.7), (1.8, -29.2), (5.2, -29.2),
         (5.2, -24.3), (9.6, -24.3), (10.8, 10.0), (14.4, 10.0), (14.4, 16.9), (c + 2.2, 16.9), (c + 2.2, 17.8), (c - 2.2, 17.8), (c - 2.2, 16.9)]
    mark = ['..#..#..#..',
            '..#.###.#..',
            '..#######..',
            '..#.#.#.#..',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [s.ring(o)], 'p': p, 'v': 80, 'g': mark}
