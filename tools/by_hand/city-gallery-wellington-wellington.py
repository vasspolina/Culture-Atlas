"""City Gallery Wellington / Te Whare Toi, Civic Square, Wellington (Gummer and Ford, 1935 to 1940, as the Central
Library; turned into the gallery in 1993; refurbished and extended at the back in 2008 to 2009, Stuart Gardyne).

A two-storey Art Deco block of reinforced concrete. Its long front, with the words CENTRAL LIBRARY cut into the
parapet frieze, runs along the north-eastern side of Civic Square and faces south-south-west. The entrance sits a
little left of the middle between two flat pylons. Each end has a bay that steps forward and rises a little above the
parapet. Small domed skylights stand on the roof behind the parapet.

Sources: OpenStreetMap way 263452531 "Wellington City Gallery / Te Whare Toi" (wikidata Q5123171, 2 levels, no
heights). Its outline is kept as the outline here and gives every plan position. Photographs seen: Wikimedia Commons
"City_Gallery.jpg" (the square front under the Kusama dots, from the south-west) and "Trapezegallery.jpg" (the front
and its south-east return, from the square). Published: two storeys, 1935 to 1940, 3,900 m2 of floor (Wikipedia).
Estimated from the photographs, scaled by people: a 13 m parapet, end bays 14 to 15 m, entrance pylons 14 m, rooftop
skylight domes about 2 m high. The rear wing and the angled block at the east corner (the 2009 additions are at the
back) are not seen in any photograph; they are drawn at 11 m and 8 m.

Frame: h.site(112.8) at the front's west corner (-41.2884742, 174.7769407): `along` runs east-south-east along the
square front, 55.7 m long; `out` runs square to it towards the square, so the building lies at negative `out`.
"""

LAT, LON = -41.2884742, 174.7769407

# The mapped outline, in (along, out) metres of the frame.
OUTLINE = [(4.8, -35.0), (4.8, -33.2), (4.9, -20.3), (0.1, -20.2), (0.0, 0.0), (12.9, 0.1), (22.1, 0.2), (27.5, 0.1),
           (33.6, 0.1), (55.7, 0.2), (55.7, -19.1), (59.1, -19.1), (49.4, -28.6), (47.9, -19.9), (44.6, -20.0),
           (44.7, -25.9), (41.8, -25.9), (41.0, -26.2), (40.9, -31.1), (37.8, -31.0), (37.8, -35.0), (34.2, -35.1),
           (34.2, -36.6), (21.6, -36.6), (21.6, -34.7)]


def draw(h):
    s = h.site(112.8, LAT, LON)
    P = h.part
    parts = [
        # the 1940 front block along the square
        P(s.box(0, 55.7, -20.1, 0.1), 0, 13),
        # end bays stepping forward and rising above the parapet
        P(s.box(-0.3, 5.0, -20.1, 0.5), 0, 14),
        P(s.box(50.4, 56.0, -19.1, 0.5), 0, 14.2),
        P(s.box(51.0, 55.4, -12, 0.0), 14.2, 15.2),
        # entrance pylons and the raised frieze over the door
        P(s.box(21.4, 22.6, -1.0, 0.6), 0, 14),
        P(s.box(27.0, 28.2, -1.0, 0.6), 0, 14),
        P(s.box(22.6, 27.0, -1.0, 0.2), 11.5, 13.6),
        # rear wing behind the west half
        P(s.ring([(4.8, -35.0), (4.9, -20.0), (44.6, -20.0), (44.7, -25.9), (41.8, -25.9), (41.0, -26.2),
                  (40.9, -31.1), (37.8, -31.0), (37.8, -35.0), (34.2, -35.1), (34.2, -36.6), (21.6, -36.6),
                  (21.6, -34.7)]), 0, 11),
        # angled block at the east corner
        P(s.ring([(47.9, -19.9), (59.1, -19.1), (49.4, -28.6)]), 0, 8),
    ]
    # domed skylights on the roof behind the parapet
    for a, o in ((12, -10), (24, -11), (36, -10), (46, -10)):
        parts.append(P(s.circle(a, o, 1.8, 16), 13, 15, 2, 'dome'))
    return {
        'o': [s.ring(OUTLINE)],
        'p': parts,
        'v': 22.8,
        'g': ['#.........#',
              '###########',
              '#.........#',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '#.........#',
              '#.#...#.#.#',
              '#.#...#.#.#',
              '#.#...#.#.#',
              '###########'],
    }
