"""Bonnefanten, Avenue Céramique 250, Maastricht (Aldo Rossi with Umberto Barbieri, 1990-1995).

From the view across the Maas from the west bank (Wikimedia Commons, "20130504 Maastricht Céramique seen from West bank
of the Meuse 01 Bonnefantenmuseum.JPG"), the cut-away model in the museum ("Bonnefantenmuseum, Maastricht,
Schnittmodell.jpg") and the Dutch Wikipedia article: an E-shaped plan open to the river, brick wings of three storeys
either side of a four-storey central wing that holds the long stair hall, and at its river end the zinc-clad tower,
28 m high (published). The plan is OpenStreetMap's: its outline and the rings of the wings, the central wing, the stair
hall, the two stair turrets and the drum (about 15 m across) are kept. Heights are estimated from the photograph and the
model, scaled to the 28 m tower: side wings about 15 m to the parapet under a low pitched roof, central wing about
18.5 m, the pale stone base of the tower 9.5 m, the zinc body bulging slightly to about 15 m wide, the ring balcony at
about 22.5 m and a short cone to the top. OpenStreetMap's own heights (12.8 m, 16 m, a 19.2 m tower) were storey counts.
The frame is metres from the pin: `along` runs north, `out` east; the wings run east-west, the river is to the west.
"""


def draw(h):
    lat, lon = h.pin
    s = h.site(0)
    part = h.part

    def ring(en):
        r = [s.at(n, e) for e, n in en]
        return r + [r[0]]

    p = []
    # The two side wings, brick, three storeys, a low pitched roof behind the parapet.
    north = [(-11, 35), (-10, 23), (42, 30), (41, 42)]
    south = [(-2, -26), (-1, -38), (52, -30), (50, -19)]
    p.append(part(ring(north), 0, 16.5, 1.5, 'gabled'))
    p.append(part(ring(south), 0, 16.5, 1.5, 'gabled'))
    # The back of the E: the links from the central wing to each side wing, at the wings' parapet height.
    p.append(part(ring([(30, 12), (27, 27), (42, 30), (46, 14)]), 0, 15.0))
    p.append(part(ring([(32, -4), (52, -1), (50, -19), (34, -20)]), 0, 15.0))
    # The central wing, four storeys, and the glazed pergola over the stair hall that runs down its middle.
    p.append(part(ring([(-5, 0), (-6, 7), (50, 15), (51, 9), (52, -1), (32, -4), (-4, -9)]), 0, 18.5))
    p.append(part(ring([(4, 2), (5, -2), (33, 2), (32, 6)]), 18.5, 19.6))
    # The joint between wing and tower and the two brick stair turrets that flank the tower.
    p.append(part(ring([(-11, -1), (-5, 0), (-4, -3), (-11, -4)]), 0, 12.0))
    p.append(part(ring([(-7, 0), (-7, 2), (-8, 3), (-9, 2), (-10, 1), (-9, -1)]), 0, 19.2))
    p.append(part(ring([(-8, -3), (-9, -5), (-9, -6), (-6, -6), (-6, -5), (-7, -3)]), 0, 19.2))
    # The tower: the stone drum, the zinc body bulging a little, the ring balcony and the cone.
    ta, to = -3.5, -18.5
    p.append(part(s.circle(ta, to, 7.4), 0, 9.5))
    z = 9.5
    for radius, top in ((7.3, 12.5), (7.6, 16.0), (7.7, 19.5), (7.4, 21.5), (7.0, 22.4)):
        p.append(part(s.circle(ta, to, radius), z, top))
        z = top
    p.append(part(s.circle(ta, to, 8.0), 22.4, 22.9))
    p.append(part(s.circle(ta, to, 6.4), 22.9, 28.0, 5.1, 'cone'))
    o = ring([(-11, -1), (-5, 0), (-6, 8), (30, 12), (27, 27), (-12, 21), (-14, 36), (42, 44), (46, 14), (50, 15), (52, -1),
              (49, -2), (53, -32), (-3, -40), (-5, -25), (34, -20), (32, -4), (-4, -9), (-4, -3), (-11, -4), (-13, -9),
              (-18, -11), (-22, -10), (-25, -7), (-26, -3), (-24, 1), (-21, 3), (-17, 4), (-14, 2)])
    # Its mark: the tower with its balcony and cone between the low brick wings, as seen from the Maas.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '...#####...',
            '...#####...',
            '...#####...',
            '##.#####.##',
            '##.#####.##',
            '###########',
            '###########']
    # Seen from the west bank of the Maas: the camera looks east along the central wing at the tower.
    return {'o': [o], 'p': p, 'v': 82, 'g': mark}
