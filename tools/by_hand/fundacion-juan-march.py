"""Fundación Juan March, Castelló 77, Madrid (José Luis Picardo, opened 24 January 1975).

A square block of white stone with rounded corners, on the corner of Calle de Castelló and Calle de Padilla. Above a
recessed, dark-glazed ground floor (the exhibition hall), six storeys are wrapped in bands of stone, each with a ribbon
window that runs round the corners, and a stone parapet with a second, set-back rounded rim on top. The entrance front
faces east onto Castelló, behind a paved forecourt with Chillida's Lugar de Encuentros VI; the old house to the west
abuts it; the garden lies to the south.

Sources: Wikimedia Commons, "Fundación Juan March (Madrid) 01.jpg" (from the north-east corner, Castelló and Padilla),
"Fundación Juan March (Madrid) 02.jpg" (a side front behind its garden fence), "Madrid - Fundación Juan March 3.jpg"
(the Castelló front, looking up from the forecourt) and "Juanmarchinstitute.jpg" (from the garden); the Esri World
Imagery tiles at zoom 19 (the rounded roof rim, a set-back ring and low plant on the roof); OpenStreetMap way 320458766
(named Fundación Juan March, Wikidata Q29043218), whose outline fits the aerial view and which holds the main entrance
node, Castelló 77, on its east side (the record's pin is that node). Published: the architect and date, 18,000 m2
built and 1,700 m2 of garden (Spanish Wikipedia). Measured from the OpenStreetMap outline: 38.1 m along Castelló by
38.4 m deep, the corners rounded (radius taken as 5 m from the photographs; the outline gives 3 to 5 m), and a low
annex 9 m by 4 m on the west side towards the south. Counted from the photographs: the ground floor and six banded
storeys. Estimated: ground floor 5.0 m, storeys 3.6 m (stone band 2.4 m, window ribbon 1.2 m set in 0.5 m), parapet to
28.4 m, rim to 29.2 m; the ground floor set back 1.5 m under the stone on the three free sides; the annex 4.5 m high;
the roof plant 2.2 m above the parapet (seen from above only, hidden from the street).

`along` runs south down Castelló from the north-east corner's line (Padilla side at along = -18.8, garden side at
19.3); `out` runs west from the Castelló front (out = 0.2) to the party wall (out = 38.6).
"""
import math


def draw(h):
    s = h.site(183.3, 40.43121, -3.68122)
    part = h.part

    def rrect(a0, a1, o0, o1, r, n=6):
        """A rectangle with its four corners rounded to radius r."""
        pts = []
        for ca, co, d0 in ((a1 - r, o1 - r, 0), (a0 + r, o1 - r, 90), (a0 + r, o0 + r, 180), (a1 - r, o0 + r, 270)):
            for i in range(n + 1):
                t = math.radians(d0 + 90 * i / n)
                pts.append((ca + r * math.cos(t), co + r * math.sin(t)))
        return s.ring(pts)

    A0, A1, O0, O1, R = -18.8, 19.3, 0.2, 38.6, 5.0
    p = []
    # The ground floor: dark glass set back under the stone on Castelló, Padilla and the garden side.
    p.append(part(rrect(A0 + 1.5, A1 - 1.5, O0 + 1.5, O1, 3.5), 0, 5.0))
    # The low annex on the west side, towards the garden.
    p.append(part(s.box(8.5, 17.7, 37.0, 42.8), 0, 4.5))
    # Six storeys: a band of stone, then a ribbon window set in under the next band.
    z = 5.0
    for _ in range(6):
        p.append(part(rrect(A0, A1, O0, O1, R), z, z + 2.4))
        p.append(part(rrect(A0 + 0.5, A1 - 0.5, O0 + 0.5, O1 - 0.5, R - 0.5), z + 2.4, z + 3.6))
        z += 3.6
    # The parapet, and the set-back rounded rim above it.
    p.append(part(rrect(A0, A1, O0, O1, R), z, 28.4))
    p.append(part(rrect(A0 + 2.3, A1 - 2.3, O0 + 2.3, O1 - 2.3, R - 2.0), 28.4, 29.2))
    # Plant on the roof, behind the rim.
    p.append(part(s.box(-11.0, 8.0, 10.0, 27.0), 28.4, 30.6))
    # The ground it covers: OpenStreetMap's outline (way 320458766).
    o = [[-3.6812741, 40.4310385], [-3.6816323, 40.431054], [-3.6816567, 40.4310602], [-3.6816729, 40.4310707],
         [-3.6817338, 40.4310731], [-3.6817298, 40.4311547], [-3.6816999, 40.4311543], [-3.6816818, 40.4311541],
         [-3.6816656, 40.4313557], [-3.6816567, 40.4313699], [-3.6816364, 40.4313866], [-3.6816144, 40.431394],
         [-3.6815917, 40.4313959], [-3.681266, 40.4313816], [-3.6812481, 40.4313773], [-3.6812335, 40.4313699],
         [-3.6812205, 40.4313575], [-3.6812124, 40.4313402], [-3.6812224, 40.4312084], [-3.6812335, 40.4310614],
         [-3.6812377, 40.4310554], [-3.6812408, 40.4310509], [-3.6812538, 40.431041], [-3.6812741, 40.4310385]]
    # Its mark: the rounded white block in stripes of stone and window, on its recessed base.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '...........',
            '###########',
            '...........',
            '###########',
            '...........',
            '###########',
            '...........',
            '.#########.']
    # Looking west across Castelló at the entrance front.
    return {'o': [o], 'p': p, 'v': 273, 'g': mark}
