"""Musee d'Art et d'Histoire, Geneva (Marc Camoletti, competition 1900, built 1904 to 1910, opened 15 October 1910).

A Beaux-Arts block around one square court, on the old ramparts at Rue Charles-Galland 2, between the Boulevard
Emile-Jaques-Dalcroze and the Boulevard Helvetique, which lie lower. OpenStreetMap outlines it well (relation 1289171:
the outer ring and the court), with no heights; the rings are used here as they are. Sources: the French and English
Wikipedia articles (a square of about 60 m a side round a court, four storeys, lanterns on the top floor; the main
facade on Rue Charles-Galland, with Paul Amlehn's sculptures on its crown and corners) and two photographs on Wikimedia
Commons: the main facade from the Promenade de l'Observatoire, and the north-west side from the Boulevard Jaques-Dalcroze.
The mapped outer ring measures about 68.5 by 66.5 m and the court about 30 by 27 m. Heights are estimated from the main-facade
photograph against that width: cornice about 16 m above Rue Charles-Galland, attic balustrade 18.5 m, glazed hipped
roofs behind it to about 22 m, the corner pavilions' attics 20 m and the central crown with its sculpture group to
about 25 m. The ground falls a storey to the two boulevards; the model stands everything on one level, from the
Charles-Galland side.

`along` runs south-east down the main facade from its north corner (Rue Charles-Galland at the Boulevard
Jaques-Dalcroze); `out` runs south-west from that facade into the building.
"""

OUTER = [[6.1507373, 46.1991499], [6.1512192, 46.1994907], [6.1512264, 46.1995167], [6.1512863, 46.1995581],
         [6.1513302, 46.1995884], [6.1516457, 46.1993732], [6.1516629, 46.1993612], [6.1519627, 46.1991532],
         [6.1518603, 46.1990821], [6.1518326, 46.199081], [6.1513506, 46.1987392], [6.1507373, 46.1991499]]
COURT = [[6.1510607, 46.1991387], [6.1513317, 46.1989552], [6.1515799, 46.1991275], [6.1513042, 46.199317],
         [6.1510607, 46.1991387]]


def draw(h):
    s = h.site(135, 46.1995884, 6.1513302)     # the north corner of the main facade
    part = h.part
    L, W = 68.5, 66.5                            # the block, along and out, as the mapped ring measures
    a0c, a1c, o0c, o1c = 20.3, 49.9, 22.8, 50.0  # the court, as mapped
    p = [[[OUTER, COURT], 0, 18.5, 0, '', None, 0]]
    # The glazed hipped roofs of the four wings, behind the attic balustrade.
    inset = 1.5
    for a0, a1, o0, o1 in ((inset, L - inset, inset, o0c - inset), (inset, L - inset, o1c + inset, W - inset),
                           (inset, a0c - inset, inset, W - inset), (a1c + inset, L - inset, inset, W - inset)):
        p.append(part(s.box(a0, a1, o0, o1), 18.5, 22.0, 3.5, 'hipped'))
    # Main facade on Rue Charles-Galland: the two corner pavilions with their sculptures.
    for a0, a1 in ((-1.0, 7.0), (L - 7.0, L + 1.0)):
        p.append(part(s.box(a0, a1, -1.2, 9.0), 0, 20.0))
        p.append(part(s.box(a0 + 2.5, a1 - 2.5, -0.5, 3.0), 20.0, 23.0))
    # The central frontispiece round the arched entrance, its crown and Amlehn's group.
    mid = L / 2
    p.append(part(s.box(mid - 7.5, mid + 7.5, -1.5, 8.0), 0, 20.5))
    p.append(part(s.box(mid - 5.0, mid + 5.0, -0.8, 4.0), 20.5, 22.5))
    p.append(part(s.box(mid - 2.0, mid + 2.0, 0.0, 3.0), 22.5, 25.5, 1.5, 'pyramidal'))
    # The flight of steps to the door.
    p.append(part(s.box(mid - 6.0, mid + 6.0, -6.0, -1.5), 0, 1.5))
    mark = ['.....#.....',
            '....###....',
            '#..#####..#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.###.#.#',
            '###########',
            '....###....']
    # Seen from Rue Charles-Galland, looking south-west at the main facade.
    return {'o': [OUTER, COURT], 'p': p, 'v': 225, 'g': mark}
