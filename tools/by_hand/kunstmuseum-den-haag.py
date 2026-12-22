"""Kunstmuseum Den Haag (until 2019 the Gemeentemuseum), Stadhouderslaan 41, The Hague (H.P. Berlage, designed 1927 to
1931, built 1931 to 1935 and finished after his death in 1934 by E.E. Strasser; restored 1995 to 1998; the inner court
roofed over in 2014). Rijksmonument 461450.

A reinforced-concrete frame clad in yellow brick, in staggered volumes of different heights. A long, low covered
walkway runs from the Stadhouderslaan between two ponds to the entrance; there the building rises in stepped blocks
to the tower that carries the word MUSEUM. North of it, along the larger pond, the galleries stand in four wings round
an inner court, with glass saddle roofs over the exhibition rooms; a lower block projects to the east. The 1963
Schamhart wing (detached in the restoration) and the GEM / Fotomuseum building to the north-west are left out, as is
the Museon to the south.

Sources: the OpenStreetMap outline (way 615840702, named Kunstmuseum Den Haag, Wikidata Q1499958), used simplified as
the plan and as the outline; the monument register text (court with four wings on the left, the great hall on the
right, glass saddle roofs, stairs at the corners of the court); photographs on Wikimedia Commons: "Gemeente museum.jpg"
(from across the south pond: the walkway and the stepped entrance blocks), "Gemeente Museum Den Haag (8718727327).jpg"
(the gallery front along the north pond, tower at its end) and the RCE photograph 20085745 (the same front, older).
No heights are published that I found; all are estimated from the photographs by counting storeys against the
walkway (about 4 m): walkway 4.2 m, gallery walls 11 m with glass roofs to 15.5 m, the stepped entrance blocks 13 and
18 m, the MUSEUM tower 23 m, the east block 9 m, the covered court 13 m.

`along` runs north-north-west (bearing 341), parallel to the Stadhouderslaan and the long gallery front; `out` runs
east-north-east, away from the street, so the ponds lie at out = -45 to -75 and the walkway at along = -33 to -38. The
origin is the pin, which stands on the building, in the gallery block.
"""

PLAN = [(12.9, 63.6), (29.2, 63.7), (28.5, 58.7), (37.2, 59.7), (37.2, 52.8), (33.6, 52.7), (32.7, 36.2), (55.0, 36.7),
        (55.2, 14.4), (58.4, 12.4), (58.5, 4.9), (55.2, 2.8), (55.3, -26.2), (57.5, -26.2), (57.6, -36.1), (55.9, -37.7),
        (46.0, -37.8), (45.9, -35.6), (24.6, -35.8), (24.6, -36.9), (-6.3, -36.0), (-6.2, -38.2), (-15.6, -38.3),
        (-15.6, -36.1), (-26.1, -36.2), (-26.1, -39.5), (-30.7, -39.5), (-32.9, -42.2), (-32.7, -77.5), (-37.3, -77.9),
        (-38.4, -42.2), (-40.6, -39.6), (-45.3, -39.6), (-45.4, -34.4), (-47.7, -34.4), (-47.7, -32.2), (-49.8, -32.2),
        (-49.9, -15.2), (-55.4, -15.3), (-55.4, -7.3), (-47.1, -7.2), (-47.1, -10.5), (-43.3, -10.5), (-43.3, -7.2),
        (-40.3, -0.6), (-40.1, 8.2), (-38.2, 9.6), (-33.7, 9.7), (-31.8, 8.3), (-31.5, -0.5), (-28.4, -7.1),
        (-28.4, -10.4), (-15.7, -10.3), (-15.8, 2.3), (-18.0, 2.3), (-18.1, 13.8), (-15.9, 13.9), (-16.0, 36.2),
        (6.3, 36.0), (5.3, 52.5), (1.7, 52.5), (1.6, 59.5), (10.3, 58.6), (9.6, 63.6)]

WALL = 11.0       # gallery walls
RIDGE = 15.5      # top of the glass saddle roofs


def draw(h):
    s = h.site(341)
    P = h.part
    p = []
    # the covered walkway from the Stadhouderslaan, between the ponds
    p.append(P(s.box(-37.6, -32.8, -77.7, -39.5), 0, 4.2))
    # the entrance: the great hall and its pointed end, low
    p.append(P(s.ring([(-28.4, -10.4), (-28.4, -7.1), (-31.5, -0.5), (-31.8, 8.3), (-33.7, 9.7), (-38.2, 9.6),
                       (-40.1, 8.2), (-40.3, -0.6), (-43.3, -7.2), (-43.3, -10.5)]), 0, 9.0))
    p.append(P(s.box(-55.4, -47.1, -15.3, -7.2), 0, 6.0))
    # stepped entrance blocks rising to the MUSEUM tower
    p.append(P(s.ring([(-26.1, -39.5), (-26.1, -10.4), (-49.9, -10.4), (-49.9, -32.2), (-47.7, -34.4),
                       (-45.4, -39.6), (-40.6, -39.6), (-38.4, -42.2), (-32.9, -42.2), (-30.7, -39.5)]), 0, 13.0))
    p.append(P(s.box(-46.0, -27.0, -35.0, -14.0), 13.0, 18.0))
    p.append(P(s.box(-42.0, -30.0, -31.0, -19.0), 18.0, 23.0))
    p.append(P(s.box(-24.0, -16.0, -36.0, -26.0), 0, 15.0))      # stair block where the gallery front starts
    # the gallery wings round the inner court, glass saddle roofs (ridges along each wing)
    def wing(a0, a1, o0, o1):
        p.append(P(s.box(a0, a1, o0, o1), 0, RIDGE, RIDGE - WALL, 'gabled'))
    wing(-16.0, 55.3, -37.0, -20.0)      # along the pond
    wing(38.0, 56.0, -20.0, 36.5)        # north
    wing(-16.0, 55.0, 19.0, 36.2)        # east
    wing(-17.0, 6.0, -20.0, 19.0)        # south, next to the hall
    p.append(P(s.box(55.3, 57.6, -36.1, -26.2), 0, WALL))
    p.append(P(s.box(55.0, 58.5, 4.9, 12.4), 0, WALL))
    # stairs at the four corners of the court
    for a, o in ((6.0, -20.0), (6.0, 19.0), (38.0, -20.0), (38.0, 19.0)):
        p.append(P(s.box(a - 3.5, a + 3.5, o - 3.5, o + 3.5), 0, 14.0))
    # the inner court, roofed in glass in 2014
    p.append(P(s.box(6.0, 38.0, -20.0, 19.0), 0, 13.0))
    # the lower block to the east
    p.append(P(s.ring([(32.7, 36.2), (33.6, 52.7), (37.2, 52.8), (37.2, 59.7), (28.5, 58.7), (29.2, 63.7),
                       (12.9, 63.6), (9.6, 63.6), (10.3, 58.6), (1.6, 59.5), (1.7, 52.5), (5.3, 52.5), (6.3, 36.0)]),
               0, 9.0))
    return {
        'o': [s.ring(PLAN)],
        'p': p,
        'v': 345,
        'g': ['....###....',
              '....###....',
              '..######...',
              '..######...',
              '..########.',
              '..########.',
              '###########',
              '###########'],
    }
