"""Bielefelder Kunstverein in the Waldhof, Welle 61, Bielefeld (a noble town court of the Wolde and later the Ledebur
families; the present house 16th century, Weser Renaissance, with Gothic vaults inside; the Kunstverein, founded
1929, has its rooms here).

The record is an art association; by the organisation rule it is drawn as the building it occupies, the Waldhof at
Welle 61. OpenStreetMap outlines it (way 114392288, housename Waldhof, Welle 61; the pin stands inside it): a range
of about 23 m along the lane to the north, about 8 m deep, with a bay 5.4 m wide standing out 3.9 m to the south
into the cobbled court. The long roof runs on east over the neighbouring part of the court, Waldhof 9 (way
237718527), which is not drawn here. Sources: the photograph of the court front by Fred Dott, 2019 (Wikimedia
Commons, "Kunstverein Bielefeld (2019), Foto Fred Dott.jpg"), and Esri aerial imagery. The photograph shows the
court front: one tall storey over a raised basement, a steep tiled roof hipped at the west end with four dormers,
and, east of the four dormers, a cross wing with a Weser Renaissance gable of volutes and a finial; the aerial shows
the same bay on the south side, the hip at the west end and the hedge east of the bay.

Published: the outline (OpenStreetMap). Estimated from the photograph (door taken as 2.1 m): eaves 6 m, ridge
10.5 m, the cross wing's gable to 10.6 m with its finial to about 11.4 m, dormers about 1.5 m high.

`along` runs east (bearing 81) along the lane-side wall from the north-west corner; `out` runs south into the court,
so the court front is at out = 8.1 and the cross wing's gable at out = 12.
"""


def draw(h):
    s = h.site(81, 52.019206, 8.5284314)
    P = h.part
    o = s.ring([(0, 0), (23.2, 0), (23.2, 8.65), (16.83, 8.65), (16.83, 12.0), (11.42, 12.0), (11.42, 8.08), (0, 8.08)])
    parts = [
        # the range, gabled to the east, where its roof runs on over Waldhof 9
        P(s.ring([(0, 0), (23.2, 0), (23.2, 8.65), (0, 8.08)]), 0, 10.5, 4.5, 'gabled'),
        # its hipped west end
        P(s.box(0, 8.1, 0, 8.08), 0, 10.5, 4.5, 'hipped'),
        # cross wing with the volute gable, its roof running into the range
        P(s.box(11.42, 16.83, 4.1, 12.0), 0, 10.6, 3.8, 'gabled'),
        # the gable's raised middle and finial (the volute gable stands above the roof line)
        P(s.box(13.6, 14.65, 11.7, 12.0), 6.8, 11.4),
    ]
    # four dormers on the court side of the roof
    for a in (2.4, 5.0, 7.4, 9.6):
        parts.append(P(s.box(a - 0.6, a + 0.6, 6.0, 7.2), 6.6, 8.4, 0.6, 'gabled'))
    g = [
        '........#..',
        '.......###.',
        '..#####.#.#',
        '.#######..#',
        '###########',
        '#.#.#.##.##',
        '#.#.#.##.##',
        '#......#..#',
        '#.#.#.##.##',
        '#.....#####',
        '###########',
    ]
    return {'o': [o], 'p': parts, 'v': 351, 'g': g}
