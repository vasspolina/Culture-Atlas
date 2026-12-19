"""Casa sobre el Arroyo (Casa del Puente), Quintana 3998, Mar del Plata (Amancio Williams with Delfina Galvez Bunge,
1943 to 1945, for the composer Alberto Williams; restored and reopened as a museum in 2023).

Sources: the photographs on Wikimedia Commons "Casa del Puente MDP.jpg" (the long side, looking along the stream) and
"Casa del Puente 2012 (detalle)-2.jpg" (an end, with its piers), Williams's own worm's-eye elevation and two exploded
isometrics reproduced by socks-studio.com, and OpenStreetMap's footprint (way 1338664624, 27.5 by 9.6 m), which fits
the published size. Published: the house is 27 m long and 9 m wide (English Wikipedia; casasobreelarroyo project
page), its floor sits about 3 m above the ground, the infobox height is 6 m (Spanish Wikipedia), and the parabolic arch
spans 18.30 m with a rise of 2.44 m (a structural study found by search). Estimated from the photographs and the
elevation: the solid band of the main floor (2.9 to 4.3 m), the glazed band set just inside it (to 6.1 m), the thin
roof slab (to 6.4 m) over the same plan, the arch's thickness, the transverse ribs between the arch and the floor,
the piers under each end beyond the arch's feet, and the water tank on the roof.

The arch is centred under the box, which overhangs it by about 4 m at each end; the arch is drawn as stepped slabs
along a parabola. `along` runs the length of the house from its northwest end to its southeast end (bearing 114.5),
across the Arroyo Las Chacras, which runs under the middle; `out` runs across it, positive to the south-southwest.
The house's middle is the middle of the mapped footprint, about 2 m from the pin.
"""


def draw(h):
    s0 = h.site(114.5)
    lon, lat = s0.at(0.44, -1.8)
    s = h.site(114.5, lat, lon)
    part = h.part
    L, W = 13.7, 4.5                 # half length, half width
    under, band, glass, roof = 2.9, 4.3, 6.1, 6.4
    p = []
    # The arch: a parabola of 18.3 m span and 2.44 m rise, its feet a little above the low ground of the banks, its
    # crown touching the underside of the floor, in steps; full width under the house.
    half, rise, foot, thick = 9.15, 2.44, 0.1, 0.36
    n = 9
    def intrados(x):
        return foot + rise * (1 - (x / half) ** 2)
    for i in range(n):
        x0, x1 = half * i / n, half * (i + 1) / n          # x0 nearer the crown
        base = round(max(0.0, intrados(x1) if i < n - 1 else 0.0), 2)
        top = round(min(under, intrados(x0) + thick), 2)
        for sign in (1, -1):
            a0, a1 = sorted((sign * x0, sign * x1))
            p.append(part(s.box(a0, a1, -W + 0.2, W - 0.2), base, top))
    # The thin ribs that carry the floor down to the arch.
    for a in (-6.4, -3.6, 3.6, 6.4):
        p.append(part(s.box(a - 0.15, a + 0.15, -W + 0.4, W - 0.4), round(intrados(a) + thick - 0.1, 2), under))
    # Beyond each foot of the arch: the stair hall's piers under the end of the box, set back from both long sides.
    for a0, a1 in ((-10.9, -9.3), (9.3, 10.9)):
        p.append(part(s.box(a0, a1, -W + 0.8, -0.6), 0, under))
        p.append(part(s.box(a0, a1, 0.6, W - 0.8), 0, under))
    # The house: the solid band of the main floor, the glazed band just inside it, and the thin roof slab.
    p.append(part(s.box(-L, L, -W, W), under, band))
    p.append(part(s.box(-L + 0.3, L - 0.3, -W + 0.3, W - 0.3), band, glass))
    p.append(part(s.box(-L, L, -W, W), glass, roof))
    # On the roof, the water tank, a little off the middle.
    p.append(part(s.box(1.5, 4.5, -1.2, 0.6), roof, 7.4))
    o = s.box(-L, L, -W, W)
    # Its mark: the long box on its low arch over the stream.
    mark = ['...........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '.#.#####.#.',
            '.##.....##.',
            '.#.......#.']
    # Seen from the park on the Quintana side, looking south-southwest at the long side and the arch.
    return {'o': [o], 'p': p, 'v': 204.5, 'g': mark}
