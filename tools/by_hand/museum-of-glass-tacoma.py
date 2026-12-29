"""Museum of Glass, 1801 Dock Street, Tacoma, Washington, on the Thea Foss Waterway.

A leaning steel cone, the hot shop, at the south end of a long low concrete building whose roof is a public
terrace: from the bridge level on the west the terrace steps and slopes down round the cone to the waterfront on the east and
south. A flat triangular canopy stands over the end of the footbridge.

Everything is measured, on the county's laser survey of 2020 (WA_PierceCounty_1_2020), above Dock Street at the west wall:
cone 28.2 m (circles fitted to it at each height: radius 14.7 at the foot, 2.3 at the top, its middle moving 7 m east
and 9 m north on the way up), west terrace 10.6, middle terrace 7.3, canopy 15.7, the north rooms' sloping roofs 14.6 to 10.9.
The waterfront side stands 1.6 m higher than Dock Street.
OpenStreetMap's outline (way 30679724) was checked on Esri's aerial; it agrees to about 1 m but
leaves out the outer ramp along the waterfront. Photographs: loc.getarchive.net, pacificnwseasons.blogspot.com, alamy.com, pnwsights.com, from
the south, the west, the terrace and the water. Estimated: the canopy's thickness, 1.0.
Left out: the Bridge of Glass, which is not the museum's, the pools and glass sculpture, planters, rails and the round vents.

`along` runs east (bearing 81.3) from the record's pin, `out` runs south.
"""


def draw(h):
    b = 81.3
    s = h.site(b, 47.2456, -122.434)
    B = lambda a0, a1, o0, o1, z0, z1: h.part(s.box(a0, a1, o0, o1), z0, z1)

    def slope(a0, a1, o0, o1, top, low, way):       # way: the bearing the roof falls along
        q = h.part(s.box(a0, a1, o0, o1), 0, top, round(top - low, 1), 'skillion')
        q[5] = way % 360
        return q
    south, east, north = b + 90, b, b - 90
    p = [
        B(-17.2, 2.8, -65, 0.5, 0, 10.6),
        B(-19, -17.2, -75, -35, 0, 6.7),
        slope(-13, 1.2, -91, -65, 14.6, 10.9, south),
        B(-8.4, -3, -88.5, -67, 10.9, 14.2),
        B(-17.2, -13, -87, -65, 0, 10.7),
        B(-20.8, -14.8, -83, -75, 0, 10.7), B(-14.8, -12.7, -81.5, -76.5, 0, 15.2),
        slope(1.2, 21, -91, -65, 9.3, 7.6, south),
        B(2.8, 21, -65, -28, 0, 7.3),
        slope(21, 25.3, -88, -28, 8.3, 3.5, north),
        slope(2.8, 14, -28, -2, 10.5, 8.3, east), B(14, 25.3, -28, -10, 0, 8.3),
        slope(8, 25.3, -10, 29, 8.3, 1.6, south),
        h.part(s.ring([(25.3, -50), (35.3, -39.5), (25.3, -27)]), 0, 5.2),
        B(-20.8, -13.5, -24.5, -15.5, 0, 14.7),
        h.part(s.ring([(-19.3, -35.5), (-4.6, -21.2), (-19.3, -6.8)]), 14.7, 15.7),
    ]
    n = 20
    for i in range(n):                              # the cone, as thin discs
        z0, z1 = 28.2 * i / n, 28.2 * (i + 1) / n
        m = (z0 + z1) / 2 - 14
        p.append(h.part(s.circle(0.18 + .272 * m, 4.64 - .345 * m, 8.85 - .47 * m, 32), round(z0, 2), round(z1, 2)))
    o = [(-13, -91), (21, -91), (21, -88), (25.3, -88), (25.3, -50), (35.3, -39.5), (25.3, -27), (25.3, 29), (8, 29), (8, 19.5),
         (3.5, 22.5), (-3.5, 23.8), (-10.5, 21.8), (-16, 17), (-18.3, 9.5), (-17.2, 3), (-17.2, -6.8), (-19.3, -6.8), (-20.8, -15.5), (-20.8, -24.5), (-19.3, -35.5),
         (-19, -75), (-20.8, -75), (-20.8, -83), (-17.2, -83), (-17.2, -87), (-13, -87)]
    return {'o': [s.ring(o)], 'p': p, 'v': 40, 'g': [
        '......##...',
        '......##...',
        '.....####..',
        '.....####..',
        '#.##.#####.',
        '#####.####.',
        '.###.######',
        '.##.#######',
        '###.#######',
        '##.########']}
