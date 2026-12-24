"""Magasin III, Stockholm: the former free-port warehouse Magasin 3, Frihamnsgatan 28, Frihamnen.

Åke Tengelin designed it in 1925 for Stockholms frihamn, which opened in 1926. The building is a brick warehouse of
about six storeys: a long north wing whose upper floors stand out over a loading arcade of white columns, and a deeper
block behind it whose west front, the one with the big "3", is cut by dark pilasters. A square roof lantern stands at
the corner where the two meet, and a one-storey annex with a low dark roof lies in front of the west face. The museum
used two floors of it; its public programme in Stockholm closed in May 2024 (sv.wikipedia).

Where it stands: OpenStreetMap way 23918205 (name Magasin 3, wikidata Q10575219), about 59.3428, 18.1201. The record's
pin (59.31, 18.1) is a rounded figure about 3.8 km to the south-west, in Södermalm, so `--check` reports every corner as
over 1500 m from the pin until the pin is moved.

Sources: the OpenStreetMap outline (used as it is for the footprint and every wall line), and Wikimedia Commons
photographs: "Magasin 3 Frihamnen 1926.jpg" (north-west corner when new), "Magasin 3, Stockholms frihamn, 2022.jpg",
"Magasin 3 Frihamn.jpg" (both north-west, wing and west front), "Stockholms frihamn 2011 Magsin 3.jpg" (west front with
the annex) and "Magasin3.JPG" (the entrance canopy). Published: architect, date, the footprint. Estimated from the
photographs (storeys counted, a loading-floor storey of about 5 m and upper storeys of about 3.8 m): wing 23 m, main
block 24.5 m, south stair bay 22 m, lantern top 29 m, annex 5.5 m. The east end (along 81-107 m) is seen in no photograph
I had and is given the wing's height.

Frame: origin at the mapped north-west corner of the wing; `along` runs east-north-east (bearing 63.1) with the north
front, `out` runs south-south-east into the depth of the building.
"""


def draw(h):
    s = h.site(63.1, 59.3429228, 18.1192621)
    P = h.part
    o = s.ring([(0, 0), (0, 4.8), (-5.4, 4.8), (-5.4, 27.8), (-33.2, 27.8), (-33.1, 43.4), (-2.7, 43.4), (-2.6, 56.9),
                (90.1, 56.9), (90.1, 49.8), (107.5, 49.8), (107.4, 11.9), (80.9, 11.9), (80.9, 0)])
    parts = [
        # the north wing: loading floor set back behind the arcade, upper floors out to the street line
        P(s.ring([(0, 4.5), (80.9, 4.5), (80.9, 18), (-5.4, 18), (-5.4, 4.8), (0, 4.8)]), 0, 5),
        P(s.ring([(0, 0), (80.9, 0), (80.9, 18), (-5.4, 18), (-5.4, 4.8), (0, 4.8)]), 5, 23),
        # the pilastered main block and its slightly lower south stair bay
        P(s.box(-5.4, 80.9, 18, 49.8), 0, 24.5),
        P(s.box(-2.7, 90.1, 49.8, 56.9), 0, 22),
        # the east end (not photographed: wing height)
        P(s.box(80.9, 107.4, 11.9, 49.8), 0, 23),
        # the lantern on the roof at the corner of wing and block, and plant boxes beside it
        P(s.box(6, 13, 15, 22), 24.5, 29),
        P(s.box(20, 26, 24, 29), 24.5, 26.5),
        P(s.box(50, 56, 30, 35), 24.5, 26.5),
        # the one-storey annex in front of the west face, low dark roof
        P(s.box(-33.2, -5.4, 27.8, 43.4), 0, 5.5, 1.5, 'hipped'),
        # the entrance canopy along the west face
        P(s.box(-9.5, -5.4, 6, 27.8), 3.6, 4.2),
    ]
    # the white columns of the loading arcade under the north wing
    for i in range(16):
        a = 2.5 + i * 5.1
        parts.append(P(s.box(a - 0.4, a + 0.4, 0.6, 1.4), 0, 5))
    g = ['......##...',
         '......##...',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#####',
         '#.#.#.#####']
    return {'o': [o], 'p': parts, 'v': 110, 'g': g}
