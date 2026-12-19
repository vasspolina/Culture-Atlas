"""H'ART Museum, Amstel 51, Amsterdam: the Amstelhof (1681-1683, design credited to the city carpenter Hans Petersom; the
rear altered in 1718; rebuilt inside as the Hermitage Amsterdam by Hans van Heeswijk, 2007-2009).

The footprint is the Amstelhof as OpenStreetMap maps it (relation 3604193, old_name Amstelhof, from the Dutch building
register): a closed block 102.8 m along the Amstel and 69 m deep round one big courtyard, with a range 39 m long that
stands out at the back. The heights are from the 3D BAG model of that building (NL.IMBAG.Pand.0363100012165553): the
walls to about 10.4 m, steep roofs (about 53 degrees) on every face, inside and out, with flat tops at 14.2 m, and
chimneys to about 18 m. Photographs used: the Amstel front from across the river (Wikimedia Commons, "Exterieur -
Amsterdam - 20014001 - RCE.jpg"; "Hermitage amsterdam panorama.jpg"; "Amsterdam Amstelhof seen from Blauwbrug.jpg"):
a long brick front of basement, two storeys and dormers under a slate roof hipped at both ends, a pediment with an
oculus over the three middle bays (about 12 m wide, its foot at the cornice and its apex near the roof top; the 3D BAG
model shows it at the same place and width), and four tall chimneys with lantern caps, set in pairs symmetrically about
the middle. The chimney positions come from the photographs and the 3D BAG peaks (one is at along = -89, out = 2; two
more stand on the back range at -57 and -24); their caps (to about 18.6 m) are estimated from the photographs. The
low pavilion in the courtyard and the porch at the back are from the register outline, 3 m high in the 3D BAG model.
`along` runs up the Amstel quay, north-north-west, from the Nieuwe Herengracht end (along = -92) to the Nieuwe
Keizersgracht end (10.8); `out` runs from the Amstel front (out = -2.6) back towards the Weesperstraat.
"""


def draw(h):
    s = h.site(342.7, 52.36565, 4.90221)
    part = h.part
    p = []
    wall, top, steps = 10.4, 14.2, 4

    def wing(a0, a1, o0, o1, wall=wall, top=top):
        # Brick walls to the cornice, then a steep roof on all four faces, stepped in to a flat top.
        p.append(part(s.box(a0, a1, o0, o1), 0, wall))
        rise = (top - wall) / steps
        for i in range(steps):
            d = (i + 0.5) * 0.7
            p.append(part(s.box(a0 + d, a1 - d, o0 + d, o1 - d), wall + i * rise, wall + (i + 1) * rise))

    # The four ranges round the courtyard: the Amstel front, the two canal sides (each 23 m deep), the back.
    wing(-92.0, 10.8, -2.6, 6.7)
    wing(-92.0, -69.0, -2.6, 66.3)
    wing(-12.3, 10.8, -2.6, 66.3)
    wing(-92.0, 10.8, 56.6, 66.3)
    # The range that stands out at the back, towards the Weesperstraat, and the low porch on it.
    wing(-60.2, -21.1, 56.6, 74.2, top=14.5)
    p.append(part(s.box(-45.3, -36.1, 74.2, 77.0), 0, 3.0))
    # The low pavilion with a round end at the courtyard's north side.
    p.append(part(s.box(-18.4, -12.3, 34.4, 39.9), 0, 3.0))
    p.append(part(s.circle(-19.2, 37.2, 1.7, 16), 0, 3.0))
    # The pediment over the three middle bays, its gable to the Amstel.
    q = part(s.box(-46.6, -34.6, -2.8, 6.0), wall, 14.3, 14.3 - wall, 'gabled')
    q[6] = 1
    p.append(q)
    # The four tall chimneys on the front range, with a cornice and a pointed lantern cap each.
    for a in (-89.0, -66.0, -15.2, 7.8):
        p.append(part(s.box(a - 0.9, a + 0.9, 1.4, 3.2), 12.0, 16.7))
        p.append(part(s.box(a - 1.2, a + 1.2, 1.1, 3.5), 16.7, 17.1))
        p.append(part(s.box(a - 0.8, a + 0.8, 1.5, 3.1), 17.1, 18.6, 1.5, 'pyramidal'))
    # The two plain chimneys on the back range.
    for a in (-57.3, -24.0):
        p.append(part(s.box(a - 0.8, a + 0.8, 69.7, 71.3), 13.0, 17.8))
    # The ground it covers, as OpenStreetMap outlines it: the block, and the courtyard as a hole.
    outer = s.ring([(-92.0, -2.5), (-42.1, -2.8), (-42.1, -4.0), (-39.2, -4.0), (-39.2, -2.8), (10.8, -2.6),
                    (10.6, 62.9), (9.7, 62.9), (9.7, 66.2), (-21.1, 66.2), (-21.1, 74.2), (-36.1, 74.4),
                    (-36.1, 76.9), (-45.3, 77.0), (-45.3, 74.4), (-60.2, 74.2), (-60.2, 66.2), (-92.0, 66.2)])
    inner = s.ring([(-69.0, 6.7), (-12.2, 6.6), (-12.3, 34.4), (-18.4, 34.4), (-20.9, 37.1), (-18.4, 39.9),
                    (-12.3, 39.9), (-12.4, 56.6), (-69.0, 56.7)])
    # Its mark: the long Amstel front, the pediment in the middle of the roof, four chimneys standing in pairs.
    mark = ['.#.#...#.#.',
            '.#.#...#.#.',
            '.#########.',
            '#####.#####',
            '####.#.####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from across the Amstel: the camera looks east-north-east at the long front.
    return {'o': [outer, inner], 'p': p, 'v': 73, 'g': mark}
