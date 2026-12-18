"""Gewandhaus zu Leipzig, Augustusplatz 8 (Rudolf Skoda with Eberhard Goeschel, Volker Sieg and Winfried Sziegoleit,
1977 to 1981).

OpenStreetMap maps the concert hall well in plan (assets/buildings/gewandhaus-zu-leipzig.json, relation "Gewandhaus",
wikidata Q519613): the stone-clad block of the Grosser Saal tapering away from the square, the foyer strip along its
north front, the low wings either side, the hexagonal Mendelssohn-Saal at the south-west corner and a light court. Its
heights (wings 12 m, body 17 m, Mendelssohn-Saal 22 m, Grosser Saal 17 to 33 m) are kept. What it lacks is the front
as the square sees it, from the night view across the Mendebrunnen (Wikimedia Commons, "Das Gewandhaus und der
Mendebrunnen in Leipzig bei Nacht.jpg") and the aerial view from the City-Hochhaus ("CityHochhausLeipzig.JPG"): a glazed
foyer front that leans out as it rises, under the cantilevered stone block, which stands on it at about 21.5 m, with
a shop floor set back beneath, and a low faceted roof on the block. Heights read off the photograph, scaled to the
mapped 33 m: ground floor 4.5 m, glass to 21.5 m, roof eaves 32 m, roof 1.5 m; all estimates. `along` runs along the
square front from west-north-west to east-south-east (bearing 102); `out` runs south-south-west, into the building; the
front of the stone block is at out = -37.6, the foyer's back wall at out = -30.6.
"""


def draw(h):
    s = h.site(102, 51.33781, 12.38061)
    part = h.part
    # The mapped rings in metres (along, out), copied here so that rewriting the mapped file cannot change them.
    outline = [s.ring([(-31.4, -30.5), (-29.0, -37.6), (18.4, -37.8), (21.2, -30.6), (28.0, -30.6), (33.2, -15.2),
                       (13.9, 43.9), (-20.2, 44.2), (-22.3, 51.6), (-52.9, 50.6), (-66.9, 11.5), (-57.8, 8.3),
                       (-58.1, 7.1), (-57.8, 5.8), (-62.1, 4.4), (-50.4, -30.2)]),
               s.ring([(-44.2, 1.1), (-31.5, 1.1), (-27.4, 13.3), (-48.2, 13.6)])]
    p = []
    # Kept as mapped: the Mendelssohn-Saal (22 m), the two low wings (12 m) and the main body (17 m).
    p.append(part(s.ring([(-49.2, 14.2), (-53.9, 26.6), (-48.1, 43.9), (-28.1, 43.9), (-22.0, 26.5), (-26.6, 14.0)]),
                  0, 22.0))
    p.append(part(s.ring([(-18.7, 38.3), (-20.2, 44.2), (13.9, 43.9), (33.2, -15.2), (28.0, -30.6), (19.3, -30.6),
                          (21.3, -24.8), (26.7, -24.8), (30.0, -15.2), (12.3, 38.1)]), 0, 12.0))
    p.append(part(s.ring([(-50.4, -30.2), (-62.1, 4.4), (-57.8, 5.8), (-48.1, -24.7), (-31.1, -24.8), (-29.3, -30.5)]),
                  0, 12.0))
    p.append(part(s.ring([(-31.1, -24.8), (-29.3, -30.5), (19.3, -30.6), (21.3, -24.8), (26.7, -24.8), (30.0, -15.2),
                          (12.3, 38.1), (-18.7, 38.3), (-22.3, 51.6), (-52.9, 50.6), (-66.9, 11.5), (-57.8, 8.3),
                          (-58.1, 7.1), (-57.8, 5.8), (-48.1, -24.7)]), 0, 17.0))
    # The foyer front between the wings: a set-back shop floor, then the glass in two leaning tiers.
    p.append(part(s.ring([(-25.5, -34.4), (16.3, -34.5), (17.8, -30.6), (-27.0, -30.6)]), 0, 4.5))
    p.append(part(s.ring([(-26.5, -36.2), (17.0, -36.2), (18.6, -30.6), (-28.0, -30.6)]), 4.5, 13.0))
    p.append(part(s.ring([(-27.5, -37.2), (17.8, -37.2), (19.4, -30.6), (-29.0, -30.6)]), 13.0, 21.5))
    # The stone block of the Grosser Saal: its front band carried over the foyer from 21.5 m, the rest on the body.
    p.append(part(s.ring([(-29.0, -37.6), (18.4, -37.8), (21.2, -30.6), (-31.3, -30.6)]), 21.5, 32.0))
    p.append(part(s.ring([(-31.3, -30.6), (21.2, -30.6), (24.1, -22.9), (9.1, 22.2), (-18.8, 22.3), (-33.9, -22.7)]),
                  17.0, 32.0))
    # Its low faceted roof, over the whole block.
    p.append(part(s.ring([(-29.0, -37.6), (18.4, -37.8), (24.1, -22.9), (9.1, 22.2), (-18.8, 22.3), (-33.9, -22.7)]),
                  32.0, 33.5, 1.5, 'hipped'))
    # Its mark: the stone block over the glass foyer, the low wings at either side.
    mark = ['...........',
            '.#########.',
            '.#########.',
            '.#########.',
            '..#######..',
            '..#.#.#.#..',
            '#.#.#.#.#.#',
            '#.#######.#',
            '##.#.#.#.##',
            '###########']
    # Seen from Augustusplatz, as in the photographs: the camera looks south-south-west at the glass front.
    return {'o': outline, 'p': p, 'v': 192, 'g': mark}
