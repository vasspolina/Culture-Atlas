"""Museum Frieder Burda, Lichtentaler Allee 8b, Baden-Baden (Richard Meier & Partners, with Peter W. Kruse; opened
2004).

A white box of three storeys over a basement, clad in powder-coated aluminium panels 75 x 120 cm, standing in the park
on the Lichtentaler Allee and joined on its north side by a glass bridge to Hermann Billing's Staatliche Kunsthalle
(1909). The Kunsthalle is not drawn by hand; the bridge stops at its wall.

Sources: OpenStreetMap's outline (way 141937367, from the state survey, LGL maps4bw), which matches the aerial
photograph (Esri World Imagery) and is kept as it is; the bridge as OpenStreetMap maps it (way 141937368). Photographs
on Wikimedia Commons: "Baden-Baden-Burda-Museum-1.jpg" (the east front from the allee, with the entrance canopy and
the sun louvres on the south face), "Sammlung Frieder Burda - Seitenansicht.JPG" and "Baden Baden - Lichtentaler
Allee - View SW on Museum Frieder Burda.jpg" (the north half of the east front: the hanging panel screen over the
glazed ground floor, the tall corner pier, the lower north wing and the bridge), "Baden-Baden-Frieder-Burda-Museum-
44-Bruecke zur Kunsthalle-2012-gje.jpg" (the bridge) and "...-45-Dach-2013-gje.jpg" (the roof). The roof's layout
(a rooflight over the west halls ringed by small skylights, a long raised strip over the east part, the lower north
wing) is read from the aerial photograph.

Published: three storeys over a basement, the panel size, a ground-floor hall over 12 m high, the entrance level one
storey below the Kunsthalle's and the bridge at the upper level. Estimated: the main parapet at 14.0 m (counted from
panel rows and the people at the entrance), the raised strip 1.8 m above it, the north wing 11.5 m, the panel screen
4.0 to 12.6 m, the glazed ground floor of the east front set back about 1.5 m under the block to 4.0 m, the canopy at 3.8 to 4.5 m, the bridge 3.6 to 7.2 m above the ground under it.

`along` runs north-north-east (bearing 3.7), with the east front on the allee and the bridge; `out` runs
east-south-east, towards the allee and the Oos. The origin is the pin, which stands on the building, near the middle
of the west halls. The main body runs from along -18.2 to 13.2 and out -17.3 to 17.6; the north wing from along 13.2
to 19.1; the bridge from along 19.2 to the Kunsthalle at 35.7.
"""

MAIN = 14.0      # the main parapet
NORTH = 11.5     # the north wing, where the bridge starts


def draw(h):
    s = h.site(3.7)
    part = h.part
    # The ground the building covers, as the survey outlines it (along, out).
    outline = s.ring([
        (13.2, -14.8), (13.2, -10.7), (15.1, -10.7), (15.1, -11.1), (17.8, -11.1), (17.8, -10.7), (18.6, -10.7),
        (18.6, -11.3), (19.1, -11.3), (19.1, 2.3), (20.3, 2.3), (20.3, 3.2), (19.0, 3.2), (19.0, 4.2), (19.2, 4.3),
        (19.2, 7.4), (19.2, 8.8), (18.6, 8.8), (18.6, 8.2), (17.8, 8.2), (17.8, 8.8), (14.9, 8.8), (14.9, 8.2),
        (13.1, 8.2), (13.2, 15.4), (9.4, 15.4), (9.4, 17.0), (10.6, 17.0), (10.6, 17.6), (2.8, 17.6), (2.8, 15.3),
        (-2.9, 15.3), (-2.9, 16.2), (-1.4, 16.2), (-1.4, 16.9), (-3.9, 16.9), (-3.9, 22.6), (-12.8, 22.6),
        (-12.8, 16.8), (-18.2, 16.8), (-18.2, 6.5), (-17.0, 6.5), (-17.0, 2.9), (-18.2, 2.9), (-18.2, 2.0),
        (-17.0, 2.0), (-17.0, -14.9), (3.3, -15.0), (3.3, -16.4), (2.5, -16.4), (2.5, -17.2), (11.0, -17.3),
        (11.0, -16.5), (10.1, -16.6), (10.1, -14.8)])
    p = []
    # The main body: on the ground floor the east front stands back behind columns, glazed, so that the white block
    # above hangs over it (the halls, the ramp hall on the east and the louvred south face, to the parapet).
    p.append(part(s.ring([
        (13.2, -14.8), (13.2, 15.4), (9.4, 15.4), (9.4, 15.0), (-17.0, 15.0), (-17.0, 16.8), (-18.2, 16.8),
        (-18.2, 6.5), (-17.0, 6.5), (-17.0, 2.9), (-18.2, 2.9), (-18.2, 2.0), (-17.0, 2.0), (-17.0, -14.9),
        (3.3, -15.0), (3.3, -16.4), (2.5, -16.4), (2.5, -17.2), (11.0, -17.3), (11.0, -16.5), (10.1, -16.6),
        (10.1, -14.8)]), 0, MAIN))
    p.append(part(s.ring([
        (9.4, 15.0), (9.4, 16.2), (2.8, 16.2), (2.8, 15.3), (-2.9, 15.3), (-2.9, 16.2), (-1.4, 16.2), (-1.4, 16.9),
        (-12.8, 16.9), (-12.8, 16.8), (-17.0, 16.8), (-17.0, 15.0)]), 4.0, MAIN))
    for a in (-13.5, 0.5):
        p.append(part(s.box(a - 0.25, a + 0.25, 16.2, 16.7), 0, 4.0))
    # The lower north wing between the main body and the bridge, with its stair tower at the north-east corner.
    p.append(part(s.ring([
        (13.2, -10.7), (15.1, -10.7), (15.1, -11.1), (17.8, -11.1), (17.8, -10.7), (18.6, -10.7), (18.6, -11.3),
        (19.1, -11.3), (19.1, 2.3), (20.3, 2.3), (20.3, 3.2), (19.0, 3.2), (19.0, 4.2), (19.2, 4.3), (19.2, 8.8),
        (13.2, 8.8)]), 0, NORTH))
    p.append(part(s.box(14.9, 19.2, 4.3, 8.8), NORTH, NORTH + 0.6))
    # The hanging panel screen on the east front, over the glazed ground floor, and the two posts under it.
    p.append(part(s.box(2.8, 10.6, 15.3, 17.6), 4.0, 12.6))
    for a in (4.0, 9.4):
        p.append(part(s.box(a - 0.25, a + 0.25, 16.9, 17.4), 0, 4.0))
    # The entrance canopy on the allee, a thin slab with a wall at its north end.
    p.append(part(s.box(-12.8, -3.9, 16.8, 22.6), 3.8, 4.5))
    p.append(part(s.box(-4.6, -3.9, 20.8, 22.6), 0, 3.8))
    # On the roof: the rooflight over the west halls, and the long raised strip over the ramp hall.
    p.append(part(s.box(-15.5, 10.1, -10.5, 0.0), MAIN, MAIN + 0.8))
    p.append(part(s.box(-14.8, 8.8, 7.9, 12.1), MAIN, MAIN + 1.8))
    # The glass bridge to the Kunsthalle, at the upper floor.
    p.append(part(s.ring([(19.2, 4.3), (33.9, 4.6), (33.9, 5.6), (35.7, 5.6), (35.7, 7.6), (19.2, 7.4)]), 3.6, 7.2))
    # The mark: the east front, the solid upper block over the glazed ground floor, the canopy, the bridge on the right.
    mark = ['..########.',
            '##########.',
            '#.######.#.',
            '#.######.#.',
            '#.######.##',
            '#.......###',
            '#.######.#.',
            '#.#....#.#.',
            '###########']
    # Seen from the Lichtentaler Allee, as in the photographs: the camera looks west-north-west at the east front.
    return {'o': [outline], 'p': p, 'v': 290, 'g': mark}
