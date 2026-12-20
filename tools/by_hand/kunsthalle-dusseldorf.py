"""Kunsthalle Dusseldorf, Grabbeplatz 4, Dusseldorf (Konrad Beckmann and Christoph Brockes after a design from the office
of Friedrich Tamms, opened 1967; renovated by rheinflugel to 2002; listed November 2024).

One house shared by two institutions: the Kunsthalle in its western half and the Kunstverein fur die Rheinlande und
Westfalen in its eastern half (their names stand on the front, the Kunstverein's on the left, the Kunsthalle's on the
right as seen from the square). No other drawing in tools/by_hand covers it; K20 (kunstsammlung-nordrhein-westfalen.py)
stands across the Grabbeplatz to the north and does not touch it.
A windowless brutalist block clad in exposed-aggregate concrete panels under a crenellated concrete parapet, raised
over a recessed plinth of black basalt; the front to the Grabbeplatz faces north, split by a slightly taller middle bay
with the glazed entrance, a window above and a metal relief between; a terrace with steps leads up from the square.
The upper halls are top-lit by rows of glazed roof lights running east-west, a longer group over the Kunsthalle and a
shorter one over the Kunstverein, either side of a middle spine with a light well and the roof plant.

Sources: OpenStreetMap (way 147842161, Grabbeplatz 4, outline from the ALK NRW cadastre, start_date 1967, 2 levels),
German Wikipedia (architects, dates, the basalt plinth, the parapet, the saw-tooth roof lights, the Beuys stovepipe on
the side to the Kay-und-Lore-Lorentz-Platz), Wikimedia Commons photographs "Kunsthalle Dusseldorf-5746.jpg" (the
front, head on) and "Aussenansicht Kunsthalle Dusseldorf 2025 - 9820.jpg" (from the north-east, with the roof lights),
Esri World Imagery at zoom 19 (the rows of roof lights: five in the west group, six in the east, and the middle spine).
Published: dates, architects, materials. Plan: the cadastre outline. Estimated from the head-on photograph, scaled by
the front's mapped width of about 36 m: the wall 13.5 m above the street (12 m above the terrace), the middle bay
0.7 m higher, the plinth 2.6 m, set back 1.5 m under the front; the roof lights 1.8 m above the parapet; the plant
box 2.3 m above the middle bay. The roof lights are placed from the aerial view, whose proportions were fitted to the
cadastre outline (the imagery sits some metres off).

Frame: metres east (e) and north (n) of the record's pin, written as (e, n); the front to the Grabbeplatz is the north
side at n = 8 to 11.5; St. Andreas stands to the west, Mutter-Ey-Strasse to the south.
"""

WALL = 13.5     # the parapet of the two halves
BAY = 14.2      # the middle bay
PLINTH = 2.6    # the black basalt plinth under the overhanging block
LIGHT = 1.8     # the glazed roof lights above the parapet


def draw(h):
    s = h.site(0)
    part = h.part

    def ring(pts):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    # The cadastre outline.
    outline = [(6.6, 10.9), (5.3, 10.2), (5.4, 8.4), (2.5, 8.2), (-0.4, 8.0), (-0.6, 11.3), (-1.4, 11.2), (-2.5, 10.4),
               (-17.5, 9.5), (-16.8, -4.7), (-15.5, -25.8), (-19.6, -26.0), (-19.2, -32.4), (-5.3, -31.6),
               (20.3, -30.3), (18.2, 11.5)]

    p = []
    # The recessed basalt plinth: the front stands 1.5 m behind the block above it.
    p.append(part(ring([(-16.0, 8.5), (18.0, 9.8), (20.3, -30.3), (-5.3, -31.6), (-19.2, -32.4), (-19.6, -26.0),
                        (-15.5, -25.8), (-15.4, -4.7)]), 0, PLINTH))
    # The Kunsthalle's half, to the west.
    p.append(part(ring([(-17.5, 9.5), (-2.5, 10.4), (-2.5, -31.4), (-5.3, -31.6), (-19.2, -32.4), (-19.6, -26.0),
                        (-15.5, -25.8), (-16.8, -4.7)]), PLINTH, WALL))
    # The middle bay with the entrance, a little taller.
    p.append(part(ring([(-2.5, 8.6), (6.6, 8.6), (6.6, -30.9), (-2.5, -31.4)]), PLINTH, BAY))
    # The Kunstverein's half, to the east.
    p.append(part(ring([(6.6, 10.9), (18.2, 11.5), (20.3, -30.3), (6.6, -30.9)]), PLINTH, WALL))

    # The roof lights: five long rows over the Kunsthalle, six shorter over the Kunstverein.
    for i in range(5):
        n1 = 7.5 - i * 7.3
        p.append(part(box(-16.0, -3.5, n1 - 3.6, n1), WALL, WALL + LIGHT, LIGHT, 'gabled'))
    for i in range(6):
        n1 = 7.8 - i * 5.9
        p.append(part(box(7.5, 16.0, n1 - 3.4, n1), WALL, WALL + LIGHT, LIGHT, 'gabled'))
    # The roof plant on the middle spine and the glazed light well behind it.
    p.append(part(box(-0.5, 5.0, -6.5, -1.5), BAY, BAY + 2.3))
    p.append(part(box(-0.5, 3.5, -18.0, -8.0), BAY, BAY + 0.6))

    return {
        'o': [ring(outline)],
        'p': p,
        'v': 180,
        'g': ['...........',
              '....###....',
              '###########',
              '####...####',
              '####...####',
              '####...####',
              '####...####',
              '####...####',
              '###########',
              '.###...###.',
              '###########'],
    }
