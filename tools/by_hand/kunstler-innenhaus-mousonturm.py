"""Kuenstler*innenhaus Mousonturm, Waldschmidtstrasse 4, Frankfurt am Main (the former factory tower of the J. G. Mouson
perfume and soap works, by Gaertner and Wollmann with F. Mouson, built 1923 to 1926; the rest of the works was pulled
down by 1976; converted to an arts centre with a new theatre hall, opened 1988; the hall rebuilt in 2012). A red
clinker-brick block of six storeys on the street, with two set-back storeys on top, and the slim crenellated tower at
its south corner.

Sources: OpenStreetMap way 40221486 ("Mousonturm", wikidata Q1797140, height 33), kept as the outline; the German
Wikipedia article (tower 33 m, 1923 to 1926, demolitions of 1976, theatre 1988 and 2012); Wikimedia Commons
photographs "Frankfurt Mousonturm.JPG" (from above the east corner: the long north-east front on Waldschmidtstrasse
with wide factory windows, the shorter south-east front of three bays with the tower at its far end, two set-back
storeys on top) and "Mousonturm Frankfurt.jpg" (the south-east front from the garden: the tower's broad brick face
with small triangular windows and a crenellated top, a bay beside it rising two storeys above the cornice, the
set-backs stepping away to the north-east); Esri World Imagery (the tower's square roof, the stepped roofs of the
block, a lower flat roof behind it to the south-west).

Published: the plan (mapped outline) and the tower's 33 m. Estimated from the photographs, by storeys of about 3.6 m:
the block's main cornice at 22 m, the first set-back storey to 25.5 m, the second to 28.5 m, the bay beside the tower
to 28.5 m; the tower about 10.5 by 7.5 m. The rear wing to the south-west (the theatre hall of 1988, rebuilt 2012)
is seen only from above; its 14 m is a guess.

`along` runs south-east (bearing 127) with the Waldschmidtstrasse front, from the record's pin; `out` runs square to
it, to the south-west. The street front lies at out -16.6 from along -18.9 to 13.3; the south-east front at along
13.3; the tower at along 3 to 13.4, out -2.5 to 5; the rear wing at along -14.4 to 2.3, out 0 to 24.
"""

OUTLINE = [
    [8.6987481, 50.1193713], [8.6986121, 50.1192539], [8.698676, 50.1192238], [8.6984627, 50.1190612],
    [8.6986345, 50.1189713], [8.6986538, 50.1189861], [8.6986834, 50.1189708], [8.6987076, 50.118977],
    [8.6987106, 50.1189918], [8.6987454, 50.119019], [8.6987154, 50.1190345], [8.6988024, 50.1191013],
    [8.698897, 50.1190544], [8.6989395, 50.1190497], [8.6991087, 50.1191976], [8.6987481, 50.1193713]]


def draw(h):
    s = h.site(127, 50.11915, 8.69882)
    part = h.part
    p = []
    # The six-storey block on the street (L-shaped in plan: the north-west end runs back to out -0.3).
    block = s.ring([(-18.9, -16.6), (13.3, -16.6), (13.3, -2.5), (3.0, -2.5), (3.0, 5.0), (-13.2, 5.0),
                    (-13.2, -0.4), (-18.9, -0.3)])
    p.append(part(block, 0, 22))
    # First set-back storey.
    p.append(part(s.ring([(-17.4, -15.0), (11.8, -15.0), (11.8, -2.5), (3.0, -2.5), (3.0, 3.8), (-11.8, 3.8),
                          (-11.8, -1.8), (-17.4, -1.8)]), 22, 25.5))
    # Second set-back storey, smaller again.
    p.append(part(s.box(-14.5, 8.5, -12.5, 2.5), 25.5, 28.5))
    # The bay beside the tower, rising flush with the south-east front.
    p.append(part(s.box(3.0, 13.3, -6.5, -2.5), 22, 28.5))
    # The tower, with its crenellated parapet drawn as a thin rim.
    p.append(part(s.box(3.0, 13.4, -2.5, 5.0), 0, 32))
    p.append(part(s.box(3.0, 13.4, -2.5, -1.9), 32, 33))
    p.append(part(s.box(3.0, 13.4, 4.4, 5.0), 32, 33))
    p.append(part(s.box(3.0, 3.6, -1.9, 4.4), 32, 33))
    p.append(part(s.box(12.8, 13.4, -1.9, 4.4), 32, 33))
    # The rear wing (theatre hall) to the south-west.
    hall = s.ring([(-13.2, 5.0), (2.3, 5.1), (1.8, 14.8), (4.5, 14.9), (4.4, 18.8), (5.2, 20.2), (4.2, 21.8),
                   (1.5, 21.7), (1.4, 23.9), (-14.4, 23.2)])
    p.append(part(hall, 0, 14))
    return {
        'o': [OUTLINE],
        'p': p,
        'v': 260,
        'g': ['#.#........',
              '###........',
              '###........',
              '####.......',
              '####.###...',
              '##########.',
              '##########.',
              '##########.',
              '##########.',
              '##########.',
              '##########.'],
    }
