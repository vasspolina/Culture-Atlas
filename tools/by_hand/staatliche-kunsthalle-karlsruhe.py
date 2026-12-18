"""Staatliche Kunsthalle Karlsruhe, Hans-Thoma-Strasse 2 (Heinrich Huebsch, 1836 to 1846; wings by Josef Durm, 1890 to
1896, and Heinrich Amersbach, 1908 to 1909; third and fourth wings by Heinz Mohl, opened 1990).

OpenStreetMap outlines the four wings round their court well (multipolygon 13042785, checked against aerial imagery),
but stands them at 12 to 14 m with steep gabled roofs. Sources: photographs on Wikimedia Commons (the entrance front on
Hans-Thoma-Strasse with its pedimented centre, "KarlsruherKunsthalle.jpg"; the corners at Hans-Thoma-Strasse and at
Schlossplatz, "Hans-Thoma-Strasse 2 Karlsruhe 1.JPG", "Karlsruhe-Kunsthalle-02-2018-gje.jpg"; the garden side,
"Kunsthalle Karlsruhe beim Botanischen Garten (2013).jpg"; the view from the palace tower) and an oblique aerial
view (Esri World Imagery). Published: the dates and architects, and the four-wing plan round a court. Estimated from
the photographs: the two tall storeys to the cornice, 17.5 m (the ground floor about 8.4 m, scaled from the entrance
doorway); the low hipped roofs, about 4.5 m; the pediments over the entrance and over the corner pavilion facing the
palace; the top-lit hall on the north-west (Mohl) wing, about 24 m at its glazed ridge. The court is left open: its
glass roof belongs to the renovation under way since 2021. Positions are OpenStreetMap's.

`along` runs down the entrance front on Hans-Thoma-Strasse, from its north-west corner (along = 0) south-east to the
corner on Waldstrasse (along = 74); `out` runs square to it, positive towards the street (south-west), negative into the
block towards the palace side; the court lies between along = 18 and 55, out = -21 and -38.
"""

OUTER = [(41.3, 1.9), (43.7, 1.8), (43.9, 0.8), (45.3, 0.8), (45.3, 0.0), (74.1, 0.0), (71.6, -53.2), (66.4, -53.2),
         (66.4, -54.2), (59.5, -54.2), (59.6, -53.1), (54.4, -53.1), (54.5, -51.7), (22.8, -51.6), (22.9, -46.5),
         (22.1, -46.4), (22.1, -51.9), (18.7, -51.9), (18.8, -46.2), (17.7, -46.2), (17.6, -57.4), (-0.1, -57.3),
         (0.2, -18.0), (1.1, -18.0), (0.0, 0.0), (28.4, 0.0), (28.4, 0.8), (30.1, 0.7), (30.2, 1.9)]
COURT = [(17.8, -20.6), (54.9, -20.8), (54.8, -40.0), (51.2, -40.0), (51.2, -37.6), (22.8, -37.5), (22.8, -43.5),
         (22.1, -43.5), (22.1, -39.6), (18.8, -39.6), (18.7, -43.6), (17.7, -43.6)]


def draw(h):
    s = h.site(141.53, 49.012035, 8.399408)
    part = h.part
    wall, roof = 17.5, 4.5
    p = []
    # The entrance front on Hans-Thoma-Strasse (Huebsch): two tall storeys under a low hipped roof.
    p.append(part(s.box(0, 74.1, -20.6, 0), 0, wall + roof, roof, 'hipped'))
    # Its centre: the entrance with the balcony, standing forward, under a low pediment facing the street.
    p.append(part(s.box(28.4, 45.3, -18.0, 1.9), 0, wall + 3.5, 3.5, 'gabled'))
    # The south-east wing on Waldstrasse, in Huebsch's manner.
    p.append(part(s.ring([(54.9, -20.6), (73.1, -20.7), (71.6, -53.2), (54.4, -53.1)]), 0, wall + roof, roof, 'hipped'))
    # The wing towards the palace, its long skylit roof over the galleries.
    p.append(part(s.box(22.8, 54.9, -51.7, -37.5), 0, wall + 4.0, 4.0, 'gabled'))
    # The corner pavilion on the palace side, with its pediment.
    p.append(part(s.box(59.5, 66.4, -54.2, -36.0), 0, wall + 3.0, 3.0, 'gabled'))
    # The north-west wing (Mohl): two storeys, and over them the top-lit hall with its hipped, glass-ridged roof.
    p.append(part(s.box(-0.1, 17.7, -57.3, -18.0), 0, 14.0))
    p.append(part(s.box(1.5, 16.2, -50.0, -24.0), 14.0, 24.0, 4.0, 'hipped'))
    # The glass link between the north-west wing and the palace-side wing.
    p.append(part(s.box(18.7, 22.1, -51.9, -39.6), 0, 7.9, 1.5, 'gabled'))
    # Glass lanterns over the two staircases of the front wing.
    for a, o in ((9.0, -12.0), (52.0, -14.0)):
        p.append(part(s.box(a - 2.5, a + 2.5, o - 2.5, o + 2.5), wall + 2.0, wall + 5.0, 2.5, 'pyramidal'))
    outline = [s.ring(OUTER), s.ring(COURT)]
    # Its mark: the long front with the pedimented entrance in the middle.
    mark = ['....###....',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Hans-Thoma-Strasse, looking north-east at the entrance front.
    return {'o': outline, 'p': p, 'v': 52, 'g': mark}
