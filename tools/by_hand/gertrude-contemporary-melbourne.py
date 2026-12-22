"""Gertrude Contemporary, 21-31 High Street, Preston South, Melbourne.

The organisation (founded in Fitzroy in the 1980s) moved in 2017 into a single-storey retail furniture showroom built in
1983, which it occupies whole: Edition Office refitted the inside as galleries, sixteen studios and offices, all on one
level. So the record stands for this building, not a tenancy in someone else's.

Where it stands: OpenStreetMap node 6017236262 (name Gertrude Contemporary, 21-31 High Street) sits on the pin, inside
OpenStreetMap way 433203211 (building=yes, no name), a rectangle of about 46 by 39 m between the Cedar Bakery (35 High
Street) to the north and the Nine High apartment block (3-15 High Street) to the south. That outline is used as it is.

Sources: the OpenStreetMap outline; the gallery's own photograph of the inside (exposed roof trusses over a suspended
grid, ceiling about 4 m); a Time Out photograph of the High Street front at night, looking south: one storey behind a
tall corrugated parapet, a glazed shopfront under a deep soffit, a raised entrance box clad in corrugated sheet, and the
black "GERTRUDE CONTEMPORARY" pylon rising above it, with Nine High towering behind; and a PGAV rendering of the pylon.
Published: the 1983 date, one storey, the address. Estimated from the photographs: parapet 6.5 m, roof behind it 5.5 m,
entrance box 7.2 m, soffit at 3.4 m, pylon 10 m with its arm at 8.5-9.5 m. The rear (west) face is seen in no
photograph and is given the roof height.

Frame: origin at the mapped north-east corner on High Street; `along` runs south down the street front (bearing 187),
`out` runs west into the depth of the building.
"""


def draw(h):
    s = h.site(187, -37.7513055, 145.0017086)
    P = h.part
    o = s.box(0, 46, 0, 38.8)
    parts = [
        # the showroom hall behind, low roof hidden by the parapet
        P(s.box(0, 46, 6, 38.8), 0, 5.5),
        # the street front: shopfront and the tall corrugated parapet above it
        P(s.box(0, 46, 0, 6), 0, 6.5),
        # the deep soffit over the glazed shopfront
        P(s.box(0, 21, -1.6, 0), 3.2, 3.5),
        P(s.box(28, 46, -1.6, 0), 3.2, 3.5),
        # the raised entrance box, clad in corrugated sheet, stepping out over the stairs
        P(s.box(21, 28, -2.2, 7), 0, 7.2),
        # the black pylon with the name, and its arm reaching back over the roof
        P(s.box(28.4, 29.4, -1.2, 0), 0, 10),
        P(s.box(28.4, 29.4, 0, 6), 8.5, 9.5),
    ]
    g = ['...........',
         '.......####',
         '.......#...',
         '.......#...',
         '.....###...',
         '#######.###',
         '#######.###',
         '#..#..#.#..',
         '#..#..#.#..',
         '#..#..#.#..',
         '###########']
    return {'o': [o], 'p': parts, 'v': 277, 'g': g}
