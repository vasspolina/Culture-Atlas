"""Winzavod Centre for Contemporary Art, 4-y Syromyatnicheskiy pereulok 1/8, Moscow (opened 2007 in the former Moscow
combine of grape and dessert wines, before that the Moskovskaya Bavariya brewery; brick industrial buildings of the
later 19th century, one of them dated to the 1870s in OpenStreetMap).

The record is an organisation, the art centre; by the organisation rule it is drawn as the buildings it runs: the
seven brick halls of the former winery inside the centre's site (OpenStreetMap relation 12872031, tagged arts_centre,
"Центр современного искусства Винзавод"; English Wikipedia speaks of a complex of seven industrial buildings). They
are, by their OpenStreetMap addresses: building 6 (the big L-shaped block on the south-west), 7 (the narrow 1870s hall
across the yard), 8 (the middle block on the west side), 9 and 12 (the long pair on the east side), 14 (north-west)
and 10 (the small block at the south-east corner). The two sheds of a few square metres (buildings 21 and 22) and
Mruzovskiy 12A, a different address, are left out. Which of the centre's halls (Tsekh Krasnogo, Tsekh Belogo,
Bolshoe Vinokhranilishche, Brodilny Tsekh) is in which building was not established.

Sources: the OpenStreetMap outlines (traced well; taken over here simplified to their main corners); the Esri World
Imagery aerial view at zoom 18, which shows the roofs: building 9 as two hipped halls, the taller northern one with
its shaded north hip throwing onto building 12, building 12 hipped, building 6 a long hall with a separate dark
gabled strip on its south end and a lower wing with rows of roof lights on the east, building 8 a low pitched roof,
building 7 a gabled strip. No photograph from the street was seen. Published: nothing but the number of buildings and
OpenStreetMap's two storeys for buildings 6 to 9 and 14. Estimated from the two storeys and the shadows in the aerial
view (sun at about 45 degrees): eaves at 8 to 11 m, ridges at 11 to 16 m; the northern hall of building 9 is the tallest.

Where it stands: the record's pin (55.626, 37.606) is about 14.5 km south of the site, in Chertanovo; the centre's
yard is at about 55.7558, 37.6650, behind the Kursky railway station.

`along` runs north-north-west (bearing 354), with the long east side of the site; `out` runs east-north-east. The
origin is in the middle yard, at 55.7560, 37.6650; building 9 is at out 32 to 74, the railway side at out -55.
"""


def draw(h):
    s = h.site(354, 55.7560, 37.6650)
    part = h.part
    p = []

    b6 = s.ring([(-51.9, 14.2), (-45.3, 14.3), (-44.9, -3.3), (-43.1, -3.2), (-42.8, -16.7), (-5.4, -17.4),
                 (-5.0, -36.9), (-8.4, -37.0), (-8.6, -51.8), (-68.1, -53.2), (-68.3, -46.4), (-74.8, -46.5),
                 (-75.2, -31.6), (-79.8, -31.7), (-80.2, -13.8), (-78.2, -13.7), (-78.5, -7.1), (-73.4, -7.0),
                 (-73.8, 13.7)])
    b7 = s.ring([(12.6, -11.0), (0.2, -9.1), (-1.9, -55.1), (10.6, -55.7)])
    b8 = s.ring([(12.6, -11.0), (0.2, -9.1), (0.5, -3.4), (-1.8, -3.3), (-1.5, 2.2), (-5.0, 2.4), (-4.6, 13.2),
                 (1.2, 12.9), (1.5, 19.8), (6.8, 19.5), (7.0, 23.8), (55.2, 21.6), (55.0, 18.4), (59.8, 18.2),
                 (59.4, 9.9), (54.7, 10.1), (53.6, -14.3)])
    b9 = s.ring([(16.3, 73.7), (-38.3, 73.8), (-37.9, 63.5), (-32.0, 63.4), (-31.9, 37.5), (-32.1, 32.4),
                 (10.0, 32.5), (9.9, 35.8), (35.9, 35.1), (35.6, 74.1)])
    b12 = s.ring([(35.9, 35.1), (102.4, 32.0), (103.8, 57.0), (71.7, 57.9), (72.1, 70.1), (35.5, 70.5)])
    b14 = s.ring([(101.4, 6.6), (100.4, -16.4), (59.8, -14.6), (60.0, -9.6), (64.1, -9.7), (64.5, -1.0),
                  (80.4, -1.7), (80.8, 7.6)])
    b10 = s.ring([(-51.6, 37.4), (-31.9, 37.5), (-32.0, 57.8), (-45.5, 57.7), (-45.5, 65.1), (-51.7, 65.1)])

    # Building 6: the walls of the whole block, then the long hall on the west, the dark gabled strip on its south
    # end, and the lower east wing with its roof lights.
    p.append(part(b6, 0, 8))
    p.append(part(s.box(-68.0, -8.5, -51.8, -17.5), 8, 13.5, 4.0, 'gabled'))
    p.append(part(s.box(-80.0, -68.0, -46.0, -14.0), 8, 12.5, 3.5, 'gabled'))
    p.append(part(s.box(-73.6, -45.5, -16.5, 13.8), 8, 10.5, 2.5, 'hipped'))
    # Building 7: the 1870s hall across the yard, gabled along its length.
    p.append(part(b7, 0, 11, 3.5, 'gabled'))
    # Building 8: walls to the eaves, a low pitched roof on its main body.
    p.append(part(b8, 0, 10))
    p.append(part(s.box(0.5, 54.5, -13.5, 18.0), 10, 12.5, 2.5, 'gabled'))
    # Building 9: the walls, then two hipped halls, the northern one the tallest of the site.
    p.append(part(b9, 0, 9))
    p.append(part(s.box(-11.0, 35.7, 32.6, 73.9), 9, 16.5, 5.5, 'hipped'))
    p.append(part(s.box(-32.0, -11.0, 32.6, 55.0), 9, 13.0, 4.0, 'hipped'))
    # Building 12: the hipped hall north of building 9, lower where it narrows to the north.
    p.append(part(b12, 0, 9))
    p.append(part(s.box(36.0, 71.8, 32.5, 70.3), 9, 13.0, 4.0, 'hipped'))
    p.append(part(s.box(71.8, 102.5, 32.5, 57.5), 9, 12.5, 3.5, 'hipped'))
    # Building 14 and building 10.
    p.append(part(b14, 0, 11, 3.0, 'gabled'))
    p.append(part(b10, 0, 9, 3.0, 'hipped'))

    outline = [b6, b7, b8, b9, b12, b14, b10]
    g = [
        "...........",
        "....###....",
        "..#######..",
        ".#########.",
        ".#.#.#.#.#.",
        ".#########.",
        ".#.#.#.#.#.",
        ".#########.",
        ".##.###.##.",
        ".##.###.##.",
        "###########",
    ]
    return {'o': outline, 'p': p, 'v': 354, 'g': g}
