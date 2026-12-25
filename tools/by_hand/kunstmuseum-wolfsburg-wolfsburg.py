"""Kunstmuseum Wolfsburg, Hollerplatz 1, Wolfsburg (Schweger + Partner, Peter P. Schweger; opened 1994).

One thin, square glass-and-steel roof, 67.5 m a side and 18 m up, on a row of slender columns along its north-east and
north-west edges. It stands clear of the building under it: the galleries end 4 m below it, and only the 40 m square
central hall rises to meet it. In front of the galleries, under the roof's edge, stand a round glass stair hall at the
corner of the Hollerplatz, a flat canopy over the entrance, a row of four angled glass bays, and on the north-west the
glazed cafe with a terrace on top. A lower L-shaped wing closes the planted courtyard (the Japanese garden of 2007) on
the east, and a stone-clad bar runs along the south side past the roof's edge.

Sources: Lower Saxony's LoD2 building model (LGLN, 2024), whose ground plan and roofs are used throughout; its laser
surface and terrain models (DOM1 and DGM1, 2020); its orthophoto (DOP20). OpenStreetMap (relation 11362924) agrees in
plan to 1 to 3 m. Photographs on Wikimedia Commons: "Kunstmuseum Wolfsburg 2021" and "Kunstmuseum Wolfsburg Hollerplatz
A" (from the north), "Wolfsburg Kunstmuseum 2023" (from the west), "Blick auf Kunstmuseum Wolfsburg" (the corner).
Measured, above a ground of 65.3 m above sea level: the roof's rim 17.9 m, its glass pyramids (seven by seven, 8.1 m
wide, the 25 over the hall white) 19.0 m; the galleries 13.7 m where the laser came through the roof; the entrance and
the bays 7.0 m; the south bar 13.8 m, its plant box 15.3 m; the north-east arm and the east wing 6.9 m; the outside
lift 11.1 m; two low roofs in the courtyard 2.9 m and 4.8 m. Published (Wikipedia): the hall 40 m square and 16 m high.
Estimated: the roof 1.1 m deep, the columns 0.6 m thick (they stand on the roof's 8.1 m grid, eight a side, as the
photographs count), the canopy's front edge, and the cafe (6.9 m from the photograph, its upper storey 11.6 m from a
few laser points).

Frame: origin at the roof's north corner as OpenStreetMap maps it (the true corner is 1 m west and 7.6 m north of it);
`along` runs south-east-by-east along the roof's north-east edge (bearing 114), `out` runs south-south-west across it.
"""


def draw(h):
    s = h.site(114, 52.4190509, 10.7850002)
    P = h.part
    p = []
    # the roof, and its pyramids on an 8.1 m grid (LoD2 model)
    grid_a = [4.0, 12.5, 21.1, 29.2, 37.2, 45.2, 53.4, 61.2]
    grid_o = [-2.5, 5.7, 14.3, 22.5, 30.5, 38.6, 46.7, 54.2]
    p.append(P(s.box(-1.0, 66.6, -7.6, 60.1), 16.9, 18.0))
    for i in range(7):
        for j in range(7):
            p.append(P(s.box(grid_a[i], grid_a[i + 1], grid_o[j], grid_o[j + 1]), 18.0, 19.0, 1.0, 'pyramidal'))
    # its columns, along the north-east and north-west edges
    for a, o in [(a, -2.5) for a in grid_a] + [(4.0, o) for o in grid_o[1:]]:
        p.append(P(s.box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 0, 16.9))
    # the central hall, rising to the roof
    p.append(P(s.box(21.1, 61.2, 14.3, 54.2), 0, 16.9))
    # the galleries round it, and the bar along the south side, which turns the corner of the courtyard
    p.append(P(s.ring([(20.3, 5.7), (69.5, 5.7), (69.6, 54.3), (93.6, 54.3), (93.6, 65.7), (12.4, 65.7), (12.4, 54.2),
                       (21.1, 54.2), (21.1, 28.0), (16.5, 28.0), (16.5, 8.0), (20.3, 8.0)]), 0, 13.7))
    p.append(P(s.box(87, 91.5, 58, 64.5), 13.7, 15.3))
    # the round glass stair hall
    p.append(P(s.circle(16.5, 18.3, 10.8, 32), 0, 13.7))
    # the canopy over the entrance, and the four angled glass bays beside it
    p.append(P(s.box(13.0, 28.3, -1.0, 7.6), 6.3, 7.0))
    p.append(P(s.ring([(28.3, 5.7), (28.3, -1.9), (35.6, 0.5), (36.4, -1.9), (43.7, 0.5), (44.5, -1.9), (51.8, 0.5),
                       (52.6, -1.9), (61.2, 0.9), (61.2, 5.7)]), 0, 7.0))
    # the cafe with its terrace on the north-west, the storey set back above it, and the lift outside
    p.append(P(s.ring([(11.3, 27.4), (21.1, 27.4), (21.1, 54.2), (2.4, 54.2)]), 0, 6.9))
    p.append(P(s.box(10.5, 21.1, 38.0, 54.2), 6.9, 11.6))
    p.append(P(s.box(8.0, 11.0, 61.0, 64.5), 0, 11.1))
    # the lower wing round the courtyard, and the two low roofs in it
    p.append(P(s.box(69.5, 94.0, 5.7, 14.4), 0, 6.9))
    p.append(P(s.box(85.1, 93.3, 14.4, 54.3), 0, 6.9))
    p.append(P(s.box(69.6, 76.5, 20.0, 36.5), 0, 2.9))
    p.append(P(s.box(69.6, 85.1, 46.0, 54.3), 0, 4.8))

    o = [s.ring([(-1.0, -7.6), (66.6, -7.6), (66.6, 5.7), (94.0, 5.7), (93.6, 65.7), (12.4, 65.7), (12.4, 60.1),
                 (-1.0, 60.1)])]
    g = ['###########',
         '###########',
         '#.#.#.#.#.#',
         '#.........#',
         '#.#######.#',
         '#.#.....#.#',
         '#.#.....#.#',
         '#.#######.#']
    # Looking south-south-east from the Hollerplatz at the roof's north corner.
    return {'o': o, 'p': p, 'v': 160, 'g': g}
