"""Stedelijk Museum Breda, Boschstraat 22: the former Oudemannenhuis ("De Beyerd").

Street front of 1643 (stonemason Laurens Drijfhout): a two-storey Dutch-classicist brick wing with a hipped roof, three
pedimented dormers, and a hexagonal roof turret over the gate. The back wings were rebuilt by Jan Stuyt in 1932-1934
and demolished in 2005. Hans van Heeswijk replaced them with a flat-roofed white gallery building, one storey above
ground and one below, round a courtyard behind the old wing. It opened in 2008 as the Graphic Design Museum (later
MOTI), and since 2017 it has been the Stedelijk Museum Breda.
Sources: the photograph of the street front on Wikimedia Commons ("20240126-ROH07359 (1).jpg"); the Oranjeboom
yearbook 75 (2022) article on the Oudemannenhuis, with its aerial photographs of 2005 (before) and 2009 (after) and
a 2007 construction photograph; and OpenStreetMap's footprint (way 267777505, the BAG outline, start date 2007).
The pin is OpenStreetMap's museum node, inside the footprint.
Positions come from that footprint: the street front is 32 m long. Every height is an estimate, read from the
photographs: eaves of the old wing about 9 m, ridge 15 m, turret about 21 m with its spire, new galleries 7.5 m.
The depth of the old wing (11 m), its two short back arms and the place of the courtyard are read from the 2009
aerial view and the construction photograph.
`along` runs north-east along the Boschstraat front, from its west corner; `out` runs south-east, into the block.
"""


def draw(h):
    s = h.site(62, 51.5896392, 4.7810102)
    part = h.part
    p = []
    F0, F1, D = -14.2, 17.6, 8.0          # the old wing: front at out = -3.2, back at out = 8
    mid = (F0 + F1) / 2
    # Van Heeswijk's white gallery building round the courtyard (court: along -6..8, out 8..21).
    p.append(part(s.ring([(-14.8, D), (-6, D), (-6, 47.9), (-16.5, 47.6)]), 0, 7.5))
    p.append(part(s.ring([(-6, 21), (8, 21), (8, 46.5), (4.0, 48.4), (-6, 47.9)]), 0, 7.5))
    p.append(part(s.ring([(8, D), (22.4, D), (23.5, 10.4), (21.8, 11.2), (24.0, 15.9), (25.8, 15.1), (34.7, 34.2),
                          (8.5, 46.3), (8, 46.5)]), 0, 7.5))
    # The 1643 wing: two tall storeys under a hipped roof.
    p.append(part(s.box(F0, F1, -3.2, D), 0, 15.0, 6.0, 'hipped'))
    # Its two short back arms (the U of the old front wing), gabled towards the courtyard.
    p.append(part(s.box(F0, F0 + 7.5, D - 2, 15.5), 0, 12.5, 3.5, 'gabled'))
    p.append(part(s.box(F1 - 7.5, F1, D - 2, 15.5), 0, 12.5, 3.5, 'gabled'))
    # Three pedimented dormers on the street slope.
    for a in (-8.4, mid, 11.8):
        p.append(part(s.box(a - 1.4, a + 1.4, -2.4, 1.2), 8.6, 12.0, 1.2, 'gabled'))
    # The hexagonal turret over the gate: drum, open bell stage, pear-shaped cap and spire.
    to = 2.4
    p.append(part(s.circle(mid, to, 1.7, 6), 12.5, 16.0))
    p.append(part(s.circle(mid, to, 1.5, 6), 16.0, 17.8))
    p.append(part(s.circle(mid, to, 1.3, 12), 17.8, 19.6, 1.8, 'onion'))
    p.append(part(s.circle(mid, to, 0.35, 8), 19.6, 21.0, 1.4, 'cone'))
    # The ground it covers, as OpenStreetMap (BAG) outlines it.
    o = s.ring([(8.5, 46.3), (4.0, 48.4), (-16.5, 47.6), (-14.8, 6.1), (-14.5, -1.6), (-14.2, -3.3), (-7.3, -3.0),
                (-7.4, -1.2), (-5.0, -1.1), (-4.9, -3.1), (17.6, -3.2), (23.5, 10.4), (21.8, 11.2), (24.0, 15.9),
                (25.8, 15.1), (34.7, 34.2)])
    # Its mark: the street front, hipped roof with three dormers and the turret on the ridge.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '..#######..',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    # Seen from the Boschstraat: the front faces north-west, so the camera looks south-east.
    return {'o': [o], 'p': p, 'v': 152, 'g': mark}
