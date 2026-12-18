"""Capital Museum, 16 Fuxingmenwai Dajie, Beijing (Jean-Marie Duthilleul of AREP with Cui Kai of the China Architecture
Design and Research Group; designed 2001, opened 2006).

OpenStreetMap maps it as one flat rectangle, 169 by 90 m, with no height: the size of the great roof, which the aerial
imagery shows at the same size (displaced a few metres south by the camera's lean). Published figures (Baidu Baike,
CADG, a structural paper on the roof): about 152 m east to west and 66 m north to south above ground, about 41 m high,
the ceremonial hall 34 m high, the roof cantilevered up to 21 m to the north over the plaza on Chang'an Avenue. From the
photographs (Wikimedia Commons: "Capital Museum (20200821160736).jpg" from the footbridge on the avenue, "Capital Museum
in Beijing.jpg" from the north-east corner, "2008 Capital Museum, Beijing 01.jpg" from the north-west, "Capital Museum
at dusk 20150829.JPG" of the south side) and the imagery: a long box under the flat roof, its north face a stone wall
(estimated 25 m) with a glazed band above; the east face glazed, with a dark stone tower at its south end; an elm-clad
box at the north-west corner; and the bronze oval hall, about 30 by 38 m at the top, which leans north, pierces the
north face, hangs out under the roof as a pointed bowl and rises through the roof as a drum (top estimated 46 m). The
body's depth is estimated at 60.5 m, the oval's lean taking the published 66 m; the south overhang (8 m), the tower,
the elm box, the drum's top and the low barrel roof on the west half of the roof are estimates from the photographs.
`along` runs east along the north face; `out` runs south, away from the avenue; the roof's middle is at 0, 0.
"""
import math


def draw(h):
    s = h.site(90.4, 39.9050194, 116.3358736)
    part = h.part
    north, south, west, east = -23.5, 37.0, -76.0, 76.0       # the body under the roof
    p = []
    # The body, to the underside of the roof, and the stone wall on the avenue a little proud of the glazed band.
    p.append(part(s.box(west, east, north, south), 0, 36.5))
    p.append(part(s.box(-58, east, north - 0.8, north), 0, 25.0))
    # The elm box at the north-west corner and the dark tower at the south end of the glazed east face.
    p.append(part(s.box(west - 2.5, -57, north - 1.5, 1), 0, 35.0))
    p.append(part(s.box(east - 4, east + 3.5, 26, 40), 0, 28.0))
    # The roof: a flat slab whose underside rises towards its thin edge, in three steps.
    p.append(part(s.box(west - 4, east + 4, north - 8, south + 4), 36.5, 38.4))
    p.append(part(s.box(-80, 80, -38, 41), 38.4, 39.7))
    p.append(part(s.box(-84.4, 84.4, -44.9, 44.9), 39.7, 41.0))
    # The low barrel roof over the west galleries.
    p.append(part(s.box(-56.5, -23, -20.5, 6), 41.0, 44.0, 3.0, 'round'))
    # The bronze oval: slices of an ellipse 30 m east to west and 34 m north to south, leaning north about 15 degrees,
    # so that it crosses the north face 9 m up and stands 7 m out from it under the roof; its drum rises above the roof.
    a, b, lean, ca = 15.0, 17.0, 0.26, 49.0

    def oval(z0, z1, grow=0.0):
        zm = (z0 + z1) / 2
        co = north - lean * (zm - 9.0) + b
        pts = [(ca + (a + grow) * math.cos(2 * math.pi * i / 32), co + (b + grow) * math.sin(2 * math.pi * i / 32)) for i in range(32)]
        return part(s.ring(pts), z0, z1)
    zs = [9.0, 14.0, 19.0, 24.0, 29.0, 33.0, 36.5]
    for z0, z1 in zip(zs, zs[1:]):
        p.append(oval(z0, z1))
    p.append(oval(41.0, 44.5, 1.2))
    p.append(oval(44.5, 46.0))
    # Its mark: the north face from the avenue, the roof slab, the drum above it and the bronze bowl hanging under it.
    mark = ['..####.....',
            '###########',
            '.#.......#.',
            '.#.####..#.',
            '.##.##.###.',
            '.###..####.',
            '.#########.',
            '.#########.']
    outline = [[116.3348888, 39.905427], [116.3368649, 39.9054175], [116.3368583, 39.9046117],
               [116.3348822, 39.9046212], [116.3348888, 39.905427]]
    # Seen from the plaza on Chang'an Avenue: the camera looks south at the north face.
    return {'o': [outline], 'p': p, 'v': 180, 'g': mark}
