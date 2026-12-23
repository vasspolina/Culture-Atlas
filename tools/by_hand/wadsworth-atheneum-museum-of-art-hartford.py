"""Wadsworth Atheneum Museum of Art, 600 Main Street, Hartford: five joined buildings on the block between Main Street
(west), Atheneum Square North (north), Prospect Street (east) and Burr Mall (south).

- Wadsworth Building, 1842-44, Ithiel Town and Alexander Jackson Davis: the Gothic Revival "castle" on Main Street at
  the north-west corner, a five-bay front with two tall crenellated towers flanking a crenellated centre bay, lower
  corner towers and crenellated walls between.
- Colt Memorial, 1906-10, Benjamin Wistar Morris: Tudor, south of the castle on Main Street, set back from it.
- Morgan Memorial, 1910-15, Morris: Beaux-Arts, pale marble, the whole south range, its long balustraded front facing
  Burr Mall (and Calder's Stegosaurus); the skylit Morgan Great Hall in its middle.
- Avery Memorial, 1934, Morris & O'Connor: the north-east corner on Atheneum Square North and Prospect Street, round
  the glass-roofed Avery Court.
- Goodwin Building, 1965-69: on Prospect Street between the Avery and the Morgan.
An open court sits between the Colt, the Morgan and the Avery.

Sources: the OpenStreetMap multipolygon "Wadsworth Atheneum" (relation 12429125, outline and court, no heights), kept as
the outline; Esri World Imagery at zoom 19 for the roofs (the Avery Court's glass hip, the Great Hall's long skylit
roof, the castle's towers); Wikimedia Commons photographs of the castle front from Main Street and of the Morgan's south
front from Burr Mall; Wikipedia and Connecticut historic-building pages for the names, dates and order of the wings.
The jogs in the mapped west front give the castle's towers: the two tall ones 3.6 m wide, the centre bay 7.2 m, the
front about 31 m. No heights are published: all are estimated from the photographs (the castle door arch, about 5 m,
as the scale): castle walls 15 m, centre bay 19 m, tall towers 22 m, corner towers 17 m; Colt 17 m; Morgan 20 m with
21 m end pavilions and a 24 m Great Hall roof; Avery 20 m with a 3 m glass hip; Goodwin 18 m. Which wing is which on
the east side (Avery against Goodwin) is read from the descriptions and the aerial, not from a plan.

Frame: h.site(13) at the pin, `along` runs north-north-east with Main Street, `out` runs east-south-east, from the Main
Street front (out about -44) to Prospect Street (out 38). The pin stands on the Avery's west part, on the building.
"""

OUTER = [(9.7, -23.8), (10.3, -23.8), (10.3, -21.2), (7.8, -21.2), (7.8, -19.9), (8.2, -19.9), (8.2, -18.2), (7.0, -18.2),
         (7.0, 6.7), (10.9, 6.7), (11.0, 14.1), (8.8, 14.1), (8.8, 31.1), (10.6, 31.1), (10.6, 38.4), (-31.4, 38.4),
         (-31.5, 25.3), (-31.9, 25.3), (-32.5, 26.0), (-33.3, 26.5), (-34.1, 26.7), (-34.9, 26.8), (-35.8, 26.7),
         (-36.6, 26.4), (-37.8, 25.4), (-37.9, 31.3), (-47.0, 31.3), (-47.0, 34.1), (-59.7, 34.1), (-59.6, 31.5),
         (-68.7, 31.4), (-68.7, 13.5), (-64.3, 13.5), (-64.2, -15.8), (-68.4, -15.8), (-68.4, -33.7), (-59.3, -33.7),
         (-59.3, -36.4), (-46.4, -36.4), (-46.4, -33.7), (-37.4, -33.6), (-37.5, -27.0), (-31.6, -27.0), (-30.7, -28.2),
         (-27.4, -28.2), (-26.5, -27.0), (-20.0, -27.0), (-20.0, -40.6), (-20.6, -40.7), (-20.6, -43.3), (-17.9, -43.3),
         (-18.0, -42.1), (-12.2, -42.1), (-12.2, -45.1), (-8.6, -44.8), (-8.6, -42.5), (-1.4, -42.4), (-1.4, -44.8),
         (2.2, -44.8), (2.2, -42.0), (7.7, -42.0), (7.7, -43.2), (10.4, -43.2), (10.4, -40.6), (9.8, -40.6)]
COURT = [(-12.8, -13.9), (-16.0, -13.9), (-16.0, -12.6), (-20.4, -12.6), (-20.4, -13.1), (-21.3, -13.1), (-21.2, -14.0),
         (-42.8, -13.7), (-42.9, 3.9), (-25.5, 3.9), (-25.5, 6.4), (-16.7, 6.4), (-16.7, 5.5), (-14.8, 5.5),
         (-14.8, 6.3), (-12.8, 6.3)]


def draw(h):
    s = h.site(13)
    P = h.part
    p = []
    # Wadsworth Building, the castle: body, then its front on Main Street
    p.append(P(s.ring([(-20.0, -14.0), (10.3, -14.0), (10.3, -40.6), (-20.0, -40.6)]), 0, 15))
    p.append(P(s.box(-12.2, 2.2, -42.5, -14.0), 0, 15))
    p.append(P(s.box(-8.6, -1.4, -42.5, -36.0), 0, 19))           # crenellated centre bay
    p.append(P(s.box(-12.2, -8.6, -45.0, -40.5), 0, 22))          # the two tall towers
    p.append(P(s.box(-1.4, 2.2, -44.8, -40.3), 0, 22))
    p.append(P(s.box(-20.6, -17.0, -43.3, -39.5), 0, 17))         # corner towers
    p.append(P(s.box(7.0, 10.4, -43.2, -39.5), 0, 17))
    p.append(P(s.box(-12.0, 6.0, -34.0, -20.0), 15, 16.5, 1.5, 'hipped'))   # skylight on the castle roof
    # Colt Memorial, set back on Main Street
    p.append(P(s.box(-37.5, -20.0, -27.0, -14.0), 0, 17))
    # Morgan Memorial, the south range on Burr Mall
    p.append(P(s.ring([(-64.2, -33.7), (-43.0, -33.7), (-43.0, 6.4), (-47.0, 6.4), (-47.0, 13.5), (-64.2, 13.5)]), 0, 20))
    p.append(P(s.box(-46.4, -37.5, -36.4, -14.0), 0, 20))
    p.append(P(s.box(-68.4, -46.4, -36.4, -15.8), 0, 21))          # west pavilion, front on Main Street
    p.append(P(s.box(-68.7, -47.0, 13.5, 34.1), 0, 21))            # east pavilion, on Prospect Street
    p.append(P(s.box(-61.0, -47.0, -13.0, 11.0), 20, 24, 4, 'gabled'))      # the Great Hall's skylit roof
    # Goodwin Building, Prospect Street
    p.append(P(s.ring([(-47.0, 6.4), (-31.5, 6.4), (-31.5, 25.3), (-37.8, 25.4), (-37.9, 31.3), (-47.0, 31.3)]), 0, 18))
    # Avery Memorial, the north-east corner, round the glass-roofed Avery Court
    p.append(P(s.ring([(-12.8, -14.0), (7.0, -14.0), (7.0, 6.7), (10.9, 6.7), (11.0, 14.1), (8.8, 14.1), (8.8, 31.1),
                       (10.6, 31.1), (10.6, 38.4), (-31.4, 38.4), (-31.5, 6.4), (-12.8, 6.4)]), 0, 20))
    p.append(P(s.box(-24.0, 3.0, 9.0, 31.0), 20, 23, 3, 'hipped'))
    outline = [s.ring(OUTER), s.ring(COURT)]
    mark = ["..##...##..",
            "..##.#.##..",
            "..#######..",
            "#.#######.#",
            "###########",
            "###########",
            "####.#.####",
            "###.###.###",
            "###.###.###"]
    return {'o': outline, 'p': p, 'v': 103, 'g': mark}
