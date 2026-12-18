"""Norval Foundation, 4 Steenberg Road, Tokai, Cape Town (dhk Architects, opened 2018).

There is no mapped file. Sources: OpenStreetMap (way 1281907357, the untagged building under the museum's node, and way
1281907366, tagged building=roof, the canopy on its road side), Esri World Imagery at zoom 19 (it agrees with both
outlines to within two metres), dhk's drawings published on ArchDaily (site plan, ground floor plan, west and east
elevations), and photographs by Wieland Gleich (ArchDaily) and by dhk (designboom) of the west front across the
wetland. Written accounts (designboom, ArchDaily) describe a long gallery between two parallel off-shutter concrete
walls on a granite-clad podium over the basement parking, a glazed double-height atrium in the middle with the main
stair and lifts, the double-height sculpture gallery at the north end, the restaurant at the south end with a timber
deck over the wetland, and a thin flat roof that overhangs all round and carries a field of solar panels.

What is drawn: the podium; the gallery block, about 110 m by 25 m (from the drawings, set inside the roof); the
overhanging roof in OpenStreetMap's outline, about 113.6 m by 30 m; the atrium across the middle, rising above the roof
on the wetland side and as a clad tower on the road side; the plant room on the roof; the two low canopies on the road
side over the entrance court and the service rooms, the south one in OpenStreetMap's roof outline; the deck at the
south end of the west front. No height is published. The heights are scaled from the elevations, taking the roof's
length as OpenStreetMap's: the roof about 9 m above the road and 11 m above the wetland, here 10.6 m over a 2 m
podium; the atrium about 2 m above the roof; the canopies about 5 to 5.8 m. Plan sizes of the atrium, the canopies and
the deck are estimates from the imagery and the drawings (within two or three metres).

`along` runs north, with Steenberg Road and the long walls (bearing 0.45); `out` runs east, towards the road. The pin is
OpenStreetMap's node for the museum and sits on the building, in the atrium's tower on the road side.
"""


def draw(h):
    s = h.site(0.45)
    part = h.part
    p = []
    # The granite podium under the whole block.
    p.append(part(s.box(-59.5, 51.5, -30.0, -4.0), 0, 2.0))
    # The gallery block between the two long concrete walls, two storeys.
    p.append(part(s.box(-59.0, 51.0, -29.0, -4.5), 2.0, 10.0))
    # The roof: a thin slab that overhangs all round (OpenStreetMap's outline of the building's main range).
    p.append(part(s.box(-60.8, 52.8, -31.8, -1.4), 10.0, 10.6))
    # The solar field on the roof: low rows of panel frames.
    for a0 in range(-56, 49, 8):
        if -12 < a0 < 6:
            continue
        p.append(part(s.box(a0, a0 + 4.5, -27.0, -6.0), 10.6, 11.2))
    # The atrium across the middle: glazed on the wetland side, rising above the roof; on the road side a clad tower
    # with the lifts.
    p.append(part(s.box(-8.0, 4.0, -29.0, -4.5), 2.0, 12.6))
    p.append(part(s.box(-8.0, 4.0, -4.5, 6.0), 0, 12.0))
    # The plant room on the roof, north of the atrium.
    p.append(part(s.box(17.0, 24.5, -12.0, -6.5), 10.6, 12.6))
    # The road side, north of the atrium: rooms behind slatted screens under a low canopy, and a stair at the end.
    p.append(part(s.box(5.0, 40.0, -4.5, 4.0), 0, 4.8))
    p.append(part(s.box(4.0, 45.6, -4.5, 6.0), 4.8, 5.4))
    p.append(part(s.box(41.0, 45.6, -4.5, 3.5), 0, 4.8))
    # The road side, south of the atrium: the curved-walled service rooms and the entrance court under the wing-like
    # canopy, which OpenStreetMap outlines as a roof, widening to the south.
    p.append(part(s.box(-36.0, -8.0, -4.5, 4.5), 0, 5.2))
    canopy = s.ring([(-52.8, -1.7), (-53.2, 11.7), (-44.8, 9.8), (-35.6, 8.0), (-26.5, 6.8), (-17.5, 6.1), (-9.9, 5.7),
                     (-8.0, 5.6), (-8.0, -1.4)])
    p.append(part(canopy, 5.2, 5.9))
    # The timber deck of the restaurant at the south end of the west front, at the podium's height above the wetland.
    p.append(part(s.box(-48.5, -13.0, -36.0, -29.0), 0, 2.0))
    # The ground the building covers: the main range, the road-side strip and the south canopy.
    o = s.ring([(-60.7, -31.8), (-61.0, -1.8), (-52.8, -1.7), (-53.2, 11.7), (-44.8, 9.8), (-35.6, 8.0), (-26.5, 6.8),
                (-17.5, 6.1), (-9.9, 5.7), (-7.0, 5.6), (45.6, 6.0), (45.7, -1.1), (52.6, -1.0), (52.8, -30.9)])
    # Its mark: the west front, long and low under the thin roof, with the atrium rising in the middle.
    mark = ['....###....',
            '###########',
            '.#########.',
            '.#..###..#.',
            '.#########.',
            '###########']
    # Seen from the wetland and the sculpture garden, as in the photographs: the camera looks east-north-east.
    return {'o': [o], 'p': p, 'v': 70, 'g': mark}
