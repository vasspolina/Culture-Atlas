"""Museum Beelden aan Zee, Harteveltstraat 1, Scheveningen (Wim Quist, 1994), built into the dune round the royal
pavilion De Wandelingh, later Paviljoen Von Wied (A. Noordendorp, 1826-27, rijksmonument).

Sources: the footprints OpenStreetMap takes from the Dutch building register (BAG): the museum, start date 1994, a
multipolygon whose outer ring wraps two halves, a south-western and a north-eastern one, each ending in a round
terrace, with the pavilion (1827) and one long patio left as holes; and an aerial photograph from the dune (Wikimedia
Commons, "Netherlands, The Hague (Scheveningen), Museum Beelden aan Zee (2).jpg") showing the pavilion standing above
the museum's flat concrete-walled terraces, one tall storey under a slate hipped roof with chimneys, on a railed
terrace. nl.wikipedia says the museum lies under the raised dune and is not seen from the beach or
the boulevard. No heights are published: the museum's roof terraces at 6 m above the street, the pavilion's floor at
about 7 m, its eaves at 13 m and its roof to 16.5 m are estimates from the photograph.

`along` runs north-east, with the pavilion's long side; `out` runs south-east, inland, so the sea is at out < 0. The
pavilion's main block spans along -9.7 to 11.3, out -5.7 to 5.0, with a five-sided bay to the sea and a shallow
projection on the land side, as the BAG outline has them.
"""

# The museum as the BAG outlines it, in metres east and north of the pin.
MUSEUM = [(-42.3, -24.9), (-42.2, -21.3), (-42.1, -20.4), (-41.5, -16.8), (-40.6, -13.3), (-39.2, -9.9), (-37.5, -6.6),
          (-36.4, -4.8), (-34.2, -1.9), (-34.0, -1.6), (-25.4, -10.2), (-19.5, -4.2), (-19.5, 11.0), (-10.2, 20.5),
          (4.1, 20.7), (8.5, 25.2), (0.2, 33.4), (1.1, 34.2), (3.8, 36.6), (6.8, 38.8), (10.0, 40.5), (13.4, 41.9),
          (16.8, 42.9), (20.4, 43.6), (24.1, 43.9), (27.7, 43.8), (30.4, 43.5), (34.0, 42.7), (37.5, 41.6), (40.9, 40.0),
          (44.1, 38.1), (47.1, 35.9), (54.8, 43.7), (62.2, 36.4), (60.5, 34.6), (65.8, 29.3), (57.0, 20.4), (55.6, 23.9),
          (53.9, 27.1), (51.8, 30.2), (49.0, 33.4), (31.8, 15.9), (36.1, 11.7), (27.6, 3.1), (25.9, 4.7), (20.9, -0.4),
          (24.4, -3.9), (25.1, -5.0), (25.5, -6.3), (25.5, -7.6), (25.1, -8.9), (24.4, -10.0), (23.3, -10.8),
          (22.1, -11.3), (20.8, -11.5), (19.5, -11.2), (18.3, -10.5), (17.8, -10.0), (17.0, -10.8), (14.6, -8.4),
          (9.7, -13.4), (12.1, -15.8), (11.3, -16.5), (11.9, -17.2), (12.6, -18.4), (12.8, -19.7), (12.6, -21.1),
          (12.1, -22.3), (11.2, -23.3), (10.1, -24.0), (8.8, -24.4), (7.5, -24.3), (6.2, -23.9), (5.1, -23.1),
          (1.7, -19.8), (-3.4, -24.9), (-1.6, -26.5), (-10.1, -35.1), (-3.7, -41.3), (-18.6, -56.5), (-21.7, -55.4),
          (-24.0, -54.2), (-26.5, -52.7), (-28.4, -51.4), (-31.1, -49.1), (-34.4, -45.7), (-36.8, -42.5), (-38.6, -39.2),
          (-40.3, -35.0), (-41.6, -30.4), (-42.1, -26.9)]
PATIO = [(-31.2, -40.2), (-27.5, -44.0), (-13.6, -29.5), (-17.3, -25.9)]
PAVILION = [(11.5, 4.5), (7.2, 0.2), (7.7, -0.3), (1.5, -6.6), (1.0, -6.1), (-3.3, -10.4), (-10.9, -2.9), (-6.8, 1.3),
            (-9.5, 3.9), (-9.4, 7.8), (-6.8, 10.5), (-2.9, 10.5), (-0.2, 7.9), (3.8, 12.0)]


def draw(h):
    s = h.site(45)
    part = h.part

    def ring(pts):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    p = []
    # The museum: the flat terraces over the galleries, the dune raised round them; the pavilion and the patio open.
    p.append([[ring(MUSEUM), ring(PATIO), ring(PAVILION)], 0, 6.0, 0, '', None, 0])
    # The low concrete parapets along the two curved sides, arcs of 34.4 m radius fitted to the BAG outline.
    p.append(part(s.arc(-22.5, 11.3, 33.2, 34.4, 160, 264), 6.0, 7.2))
    p.append(part(s.arc(24.4, 10.9, 33.2, 34.4, -88, -6), 6.0, 7.2))
    # The stair on the land side (the monument register names it), up from the terraces to the pavilion's door.
    p.append(part(s.box(-2.0, 3.6, 5.7, 8.7), 6.0, 6.35))
    p.append(part(s.box(-2.0, 3.6, 5.7, 7.7), 6.35, 6.7))
    # De Wandelingh: one tall storey on the terrace, under a hipped slate roof.
    p.append(part(s.box(-9.7, 11.3, -5.7, 5.0), 0, 16.5, 3.5, 'hipped'))
    # The five-sided bay towards the sea, with its own lower roof.
    p.append(part(s.ring([(5.4, -5.7), (5.4, -9.5), (2.6, -12.2), (-1.1, -12.2), (-4.0, -9.5), (-3.9, -5.7)]), 0, 15.0, 2.0, 'pyramidal'))
    # The shallow projection on the land side, where the stair comes up.
    p.append(part(s.box(-3.6, 5.2, 5.0, 5.7), 0, 13.0))
    # Two chimneys above the roof.
    p.append(part(s.box(-6.5, -5.5, -0.8, 0.2), 14.0, 17.6))
    p.append(part(s.box(7.0, 8.0, -0.8, 0.2), 14.0, 17.6))
    mark = ['...........',
            '....###....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#######..',
            '###########',
            '#.........#',
            '###########']
    # Seen as in the photograph from the dune: the camera looks south-west at the pavilion over the terraces.
    return {'o': [ring(MUSEUM)], 'p': p, 'v': 210, 'g': mark}
