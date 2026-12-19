"""Schauspielhaus Bochum, Koenigsallee 15 (Gerhard Graubner, 1951 to 1953; Kammerspiele on his plans, 1966).

The house stands on the east side of the Koenigsallee with its glass foyer facing west-south-west: a front about 34 m
wide, glazed between two brick pylons under a thin projecting roof, and set back above it a plain brick block that
carries the name. Behind the foyer the brick body, ribbed with pilasters, runs back about 45 m along the Koenigsallee
and to the north-east; behind it the low back-stage wings close round a yard. The Kammerspiele (1966), an octagonal drum
clad in vertical metal fins under a shallow copper roof, joins it at the south.

Sources: the photographs on Wikimedia Commons ("Schauspielhaus Bochum 2019.jpg", "Schauspielhaus Bochum,
Nachtaufnahme.JPG" and "Bochum Schauspielhaus.jpg", the front from the south-west; "Kammerspiele Bochum.JPG", the
drum from the street; "Bochum 070503 058 00.jpg", the name block over the roofs from the south), the Esri aerial view,
and OpenStreetMap, whose outlines (from the land register) are kept here: the house (way 834729773, height 20 m,
year 1953), the name block (28 m), the back wings (3 storeys, taken as 9.6 m) and the Kammerspiele (way 162805441).
The heights 20 m and 28 m are OpenStreetMap's; they agree with the photographs (a car beside the front gives about
19 m to the cornice). The Kammerspiele's 13 m walls and 16 m roof, the back wings' height and the foyer roof's
depth are estimates from the photographs. The pilaster ribs in the outline are smoothed to 0.5 m.

Rings below are in metres east and north of the pin. For the foyer roof, `along` runs down the front from its north
corner to its south one (bearing 149) and `out` runs out of the front towards the street (bearing 239).
"""

# The house as OpenStreetMap outlines it (pilaster ribs smoothed), metres east, north of the pin.
MAIN = [(-25.4, 53.5), (-27.7, 56.7), (-30.1, 54.4), (-28.2, 52.2), (-33.4, 48.3), (-41.7, 43.7), (-42.9, 46.4),
        (-46.0, 45.2), (-42.9, 39.2), (-33.5, -2.0), (-28.6, 0.6), (-14.1, -23.4), (-13.5, -22.9), (-9.9, -28.1),
        (-1.9, -21.9), (15.3, -11.6), (12.3, -6.8), (24.1, -0.1), (8.5, 23.9), (8.9, 25.2), (-23.6, 51.3)]
# The block with the name, set back 3.6 m behind the glass and as wide as the front.
NAME_BLOCK = [(-12.3, -19.5), (-31.3, 10.2), (-29.2, 11.2), (-27.7, 14.0), (-22.4, 18.4), (-12.3, 21.4), (8.9, -11.9),
              (-5.6, -21.7), (-9.9, -23.9)]
# The back-stage wings: one round the yard, one to the south-east.
BACK_YARD = [(24.1, -0.1), (12.3, -6.8), (16.8, -14.0), (23.4, -10.0), (32.7, -25.0), (8.3, -39.4), (12.5, -46.6),
             (15.3, -48.6), (20.0, -56.2), (51.9, -36.4), (25.4, 6.1), (21.4, 3.6)]
BACK_SE = [(41.1, -19.0), (61.4, -53.1), (75.2, -44.4), (54.5, -11.1)]
# The ground all of these cover.
OUTLINE = [(-25.4, 53.5), (-27.7, 56.7), (-30.1, 54.4), (-28.2, 52.2), (-33.4, 48.3), (-41.7, 43.7), (-42.9, 46.4),
           (-46.0, 45.2), (-42.9, 39.2), (-33.5, -2.0), (-28.6, 0.6), (-14.1, -23.4), (-13.5, -22.9), (-9.9, -28.1),
           (-1.9, -21.9), (13.4, -12.4), (15.3, -11.6), (16.8, -14.0), (23.4, -10.0), (32.7, -25.0), (8.3, -39.4),
           (12.5, -46.6), (15.3, -48.6), (20.0, -56.2), (51.9, -36.4), (61.4, -53.1), (75.2, -44.4), (54.5, -11.1),
           (41.1, -19.0), (25.4, 6.1), (21.4, 3.6), (8.5, 23.9), (8.9, 25.2), (-23.6, 51.3)]
# The Kammerspiele: the drum, and the low wing at its south-east corner.
KAMMER = [(-1.9, -22.0), (-3.5, -23.4), (-9.9, -28.1), (-12.0, -29.2), (-15.7, -32.1), (-21.5, -38.6), (-19.4, -46.7),
          (-12.9, -52.1), (-4.9, -49.8), (-0.1, -48.4), (8.3, -39.4), (11.0, -37.4), (1.0, -20.6)]
KAMMER_SE = [(-0.1, -48.4), (0.4, -46.9), (4.3, -51.8), (12.5, -46.6), (8.3, -39.4)]


def draw(h):
    s0 = h.site(0)                 # along = north, out = east, at the pin

    def ring(pts):
        return s0.ring([(n, e) for e, n in pts])
    part = h.part
    p = [part(ring(MAIN), 0, 20.0),
         part(ring(NAME_BLOCK), 20.0, 28.0),
         part(ring(BACK_YARD), 0, 9.6),
         part(ring(BACK_SE), 0, 9.6)]
    # The foyer's thin roof, running the full 34 m of the front and standing 1.6 m out over the steps.
    a = s0.at(0.6, -28.6)
    s = h.site(149, a[1], a[0])
    p.append(part(s.box(0, 34.0, -1.0, 1.6), 19.3, 20.2))
    # The Kammerspiele: walls of fins to 13 m under a shallow copper roof; its low wing.
    p.append(part(ring(KAMMER), 0, 16.0, 3.0, 'pyramidal'))
    p.append(part(ring(KAMMER_SE), 0, 6.0))
    # Its mark: the name block over the glass front, its columns between the two pylons.
    mark = ['..#######..',
            '..#######..',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from the Koenigsallee crossing, looking east-north-east at the glass front.
    return {'o': [ring(OUTLINE), ring(KAMMER[:10] + KAMMER_SE[1:4] + KAMMER[10:])], 'p': p, 'v': 55, 'g': mark}
