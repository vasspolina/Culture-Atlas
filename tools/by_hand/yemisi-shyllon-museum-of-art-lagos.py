"""Yemisi Shyllon Museum of Art, Pan-Atlantic University, Ibeju-Lekki, Lagos (Jess Castellote, built 2018-19, opened 2019).

One closed two-storey box in stained concrete, burnt orange, with no windows. Its one gesture is a wedge cut out from
under the south-west corner: the corner floats, and the underside of the box slopes down from it along both faces, over
the glazed entrance, which sits back in the cut on the south face. Sources: the construction photographs and two
renderings published by Livinspaces (2019; the built cut differs from the rendering, which shows it on one face only),
and Esri World Imagery for the roof and the plaza. Published: about 900 m2 over two floors and a 10 m high internal
volume (Livinspaces, Google Arts & Culture). Estimated from the photographs against people: 12.5 m overall; the
corner's underside at about 4.2 m; the cut running about 20 m along the south face, where the underside is about 2.3 m
when it meets the solid wall, and about 12 m up the west face, where it comes down to the ground. The depth the glass
stands back under the cut (5 m south, 4 m west) is a guess. Which corner floats: the paved plaza and the gazebo lie to
the south and south-west in the aerial view, and the photograph that looks along the west face sees the low building
south-west of the museum past the floating corner.
The footprint is OpenStreetMap's (way 746433964, named for the museum): 32 m east-west by 30 m north-south, square to
the compass, which matches the roof in the aerial view to within its usual few metres of offset; the pin is on it.
`along` runs east along the south face from its west end; `out` runs south, so the building lies at out = -30 to 0.
"""


def draw(h):
    s = h.site(90, 6.4880632, 3.8548772)    # the south-west corner
    part = h.part
    W, D, top = 32.0, 30.0, 12.5            # east-west, north-south, height

    def box(a0, a1, n0, n1):                # along (east) and north from the corner
        return s.box(a0, a1, -n0, -n1)

    p = []
    ds, dw = 5.0, 4.0                       # how far the glass stands back under the cut: south face, west face
    ls, lw = 20.0, 12.0                     # how far the cut runs: along the south face, up the west face
    hc, he = 4.2, 2.3                       # the underside at the corner, and where the south cut ends

    # The closed body: everything but the strips the cut runs under.
    p.append(part(box(dw, W, ds, D), 0, top))
    p.append(part(box(ls, W, 0, ds), 0, top))
    p.append(part(box(0, dw, lw, D), 0, top))
    # Over the south cut: slices whose underside falls from the corner to where it meets the wall.
    n = 4
    for i in range(n):
        a0, a1 = dw + (ls - dw) * i / n, dw + (ls - dw) * (i + 1) / n
        z = hc - (hc - he) * ((a0 + a1) / 2) / ls
        p.append(part(box(a0, a1, 0, ds), round(z, 2), top))
    # The floating corner.
    p.append(part(box(0, dw, 0, ds), hc - 0.2, top))
    # Over the west cut: the underside falls from the corner to the ground.
    n = 3
    for i in range(n):
        n0, n1 = ds + (lw - ds) * i / n, ds + (lw - ds) * (i + 1) / n
        z = hc * (1 - ((n0 + n1) / 2) / lw)
        p.append(part(box(0, dw, n0, n1), round(max(z, 0.1), 2), top))
    o = box(0, W, 0, D)
    # Its mark: the box seen from the plaza, the dark wedge of the entrance cut under its corner.
    mark = ['###########',
            '###########',
            '###########',
            '###########',
            '#####..####',
            '####.....##',
            '##.......##']
    # Seen from the plaza to the south-west, as in the photographs: the camera looks north-east at the floating corner.
    return {'o': [o], 'p': p, 'v': 45, 'g': mark}
