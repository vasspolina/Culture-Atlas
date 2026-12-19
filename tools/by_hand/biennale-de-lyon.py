"""Biennale de Lyon: Hall 1 of Les Grandes Locos, the former SNCF locomotive workshops (technicentre d'Oullins) at
La Mulatière, 25 ter quai Pierre Semard.

The record is an association that stages a biennial across several venues. Its address is Les Grandes Locos, and since
2024 the contemporary-art biennial has had its main exhibition there, in Hall 1 (the Métropole de Lyon leases Hall 1
from SNCF for 2024 to 2027; Métropole press kit, April 2024). The pin lies about 3 m off Hall 1's east wall, so Hall 1
is drawn. macLYON and the other venues are separate records. The other halls of the site are not drawn.

Hall 1 is one of the three large halls of the workshops, built from the 1920s on (CAUE leaflet, as quoted in search
results). It has three equal naves side by side, running north-south. Each has a segmental barrel roof on a concrete
frame, with glazed gable ends to the south and north. A low lean-to runs along the north part of the east wall, and a
one-storey annex with a red roof stands against the wall's south part.

Sources: OpenStreetMap way 79891069 "Hall 1" (traced from the Métropole's 8 cm orthophoto, no heights). It gives the
outline and the narrow strip along the north-east side. The Esri World Imagery aerial shows three barrel roofs with
glazed crowns, the dark lean-to strip and the red-roofed annex, which is not mapped. Photographs seen: Wikimedia Commons
"La Mulatière - Les Grandes Locos - Hall 1" (from the south-east), "... Lyon Street Food Festival 2024 - Vue sur le
Hall 1" (the south front, straight on) and "... Esplanade et vue sur le Hall 1" (from the south-west), and the designboom
interior "overview of Les Grande Locos, Hall 1" (2024).
Published: one Biennale space has a ceiling reaching 21 m (The Art Newspaper France, 2 April 2024; the hall is not
named). Estimated: the three naves are each a third of the mapped 78.4 m width (26.1 m). In the straight-on photograph,
scaled to that width, the crowns stand at about 21 m and the arches spring at about 14.5 m. That fits the 21 m figure,
so the crown is taken as 21 m. The lean-to (6 m) and the annex (4.5 m) are estimated from the south-east photograph.

Frame: h.site(88.2) at the hall's south-west corner (the first node of way 79891069). `along` runs east along the
south front, `out` runs south, so the hall lies at negative `out`, in metres.
"""

LAT, LON = 45.7204739, 4.8147667

# Way 79891069 in the frame (along, out), corner by corner, from OpenStreetMap.
OUTLINE = [(0.0, 0.0), (-0.1, -127.1), (78.0, -126.8), (78.0, -130.2), (84.7, -130.1), (84.6, -47.1), (78.4, -47.2),
           (78.5, -0.9)]


def draw(h):
    s = h.site(88.2, LAT, LON)
    part = h.part
    p = []
    # The three naves: walls to 14.5 m, a segmental barrel roof to 21 m, crown running north-south.
    width = 78.4 / 3
    for i in range(3):
        south = -0.8 if i == 2 else -0.3
        p.append(part(s.box(i * width, (i + 1) * width, -127.0, south), 0, 21.0, 6.5, 'round'))
    # The lean-to along the north part of the east wall, and the 3 m step at its north end.
    p.append(part(s.box(78.4, 84.65, -130.1, -47.2), 0, 6.0))
    # The one-storey annex with the red roof against the south part of the east wall (aerial, south-east photograph).
    annex = s.box(78.4, 84.6, -45.5, -9.0)
    p.append(part(annex, 0, 4.5))
    g = ['..#..#..#..',
         '.#.##.##.#.',
         '###########',
         '#.##.#.##.#',
         '#.##.#.##.#',
         '###########']
    # The south front faces south: the camera looks north, along the naves.
    return {'o': [s.ring(OUTLINE), annex], 'p': p, 'v': 358, 'g': g}
