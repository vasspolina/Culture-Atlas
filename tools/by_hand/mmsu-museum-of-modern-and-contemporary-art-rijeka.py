"""MMSU, Museum of Modern and Contemporary Art Rijeka, in the H-building of the former Rikard Bencic factory,
Kresimirova 26c (built in the 1890s for the tobacco factory; refurbished for the museum by Dinko Peracic, opened
September 2017).

The museum's own history page and the City of Rijeka's project page place it in the H-building, not the T-building:
the T-building was the subject of the 2001-2002 competition for the museum, a plan later dropped (that building is
now being rebuilt for the City Library, further north in the complex, and is not drawn here). The H-building is two
parallel wings running back from Kresimirova ulica, joined by a lower cross wing halfway along, with a low
one-storey link between the wing ends on the street. OpenStreetMap maps the two wings (ways 279351356 and 279351357,
three levels) and the museum's node (26c) stands inside the west wing; the plan was read against Esri satellite
imagery, which shows two hipped roofs, the cross wing at the middle with open courts north and south of it, and the
low link on the street. A Wikimedia Commons street photograph of the complex ("Rijeka, Croatia September 2026 -
16.jpg") shows its three-storey yellow and brick factory fronts.

Published: ground floor, first and second floors and an attic (City of Rijeka); 1,550 sq m refurbished in the first
phase. Plan positions are the mapped outlines. Estimated: eaves at 15 m (three tall factory storeys), hipped roofs
rising 5 to 6 m over the attic, the cross wing at 13 m with a gabled roof, the street link at 5 m. The red strip in
front of the west wing on the imagery is left out (not established what it is).

`along` runs east-south-east along Kresimirova ulica (bearing 104), `out` runs south-south-west towards the street,
so the street front is at out = 4 to 6 and the wings run back to out = -53 (west) and -57 (east). The origin is the
museum's pin, on the street end of the west wing.
"""

EAVE = 15.0


def draw(h):
    s = h.site(104, 45.33052, 14.43183)
    part = h.part
    west = s.ring([(-10.9, -53.3), (-12.9, -2.0), (-12.8, 4.5), (7.4, 4.1), (7.1, -5.2), (9.0, -52.5)])
    east = s.ring([(24.7, -57.1), (46.5, -55.4), (39.6, 6.2), (19.9, 3.8), (20.5, -4.6)])
    link = s.ring([(7.4, 4.1), (19.9, 3.8), (20.5, -4.6), (7.1, -5.2)])
    cross = s.ring([(8.4, -37.0), (22.3, -37.0), (21.4, -23.0), (7.9, -23.0)])
    outline = s.ring([(-10.9, -53.3), (-12.9, -2.0), (-12.8, 4.5), (19.9, 3.8), (39.6, 6.2), (46.5, -55.4),
                      (24.7, -57.1), (22.3, -37.0), (8.4, -37.0), (9.0, -52.5)])
    p = [
        part(west, 0, EAVE + 5.0, 5.0, 'hipped'),
        part(east, 0, EAVE + 6.0, 6.0, 'hipped'),
        part(cross, 0, 13.0 + 4.0, 4.0, 'gabled'),
        part(link, 0, 5.0),
    ]
    g = [
        "..#.....#..",
        ".###...###.",
        "#####.#####",
        "#####.#####",
        "#####.#####",
        "###########",
        "###########",
    ]
    return {'o': [outline], 'p': p, 'v': 20, 'g': g}
