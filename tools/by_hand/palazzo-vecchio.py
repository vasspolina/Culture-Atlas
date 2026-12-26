"""Palazzo Vecchio, Florence (attributed to Arnolfo di Cambio, from 1299; Salone dei Cinquecento, Cronaca, 1494; rear blocks, 16th century).

Plan: OpenStreetMap's outline, its three building parts and the tower's footprint (10.9 by 7 m), except the Cortile della
Dogana, which it maps as two small wells: here it is taken from the straight-down aerial (Esri World Imagery), about 10
by 24 m. Height published: the tower, 94 m to the vane. Everything else is estimated from photographs on Wikimedia
Commons: the view from the north-west across Piazza della Signoria ("Piazza della signoria, palazzo vecchio, veduta
01.jpg") for the medieval block (about 43 m to its merlons), its overhanging gallery, the tower's gallery and belfry,
the lower crenellated part and the Salone's gable; "Palazzo vecchio (retro).JPG" for the rear block's height; the aerial
for the roofs. The arch across Via della Ninna is left out. `along` runs up the piazza front from Via della Ninna,
bearing 13; `out` runs back from the piazza to Via dei Leoni; the front stands at out = -9.
"""


def draw(h):
    s = h.site(13, 43.7694, 11.2561)
    part = h.part
    p = []

    def court(pts, holes, base, top):
        p.append([[s.ring(pts)] + [s.ring(q) for q in holes], base, top, 0, '', None, 0])

    # The medieval block: rough stone walls round Michelozzo's court.
    michelozzo = [(-10.8, 11.3), (-11.5, 1.7), (-22.1, 2.1), (-22.4, 11.0)]
    court([(14.2, -9.6), (14.5, 19.2), (-35.7, 20.6), (-35.5, 17.9), (-30.9, -8.5)], [michelozzo], 0, 32.0)
    # Its covered gallery, carried out over the walls on corbels; the well over the court is wider up here.
    rim = [(15.8, -11.2), (16.1, 20.6), (-37.2, 21.6), (-37.0, 18.0), (-32.4, -10.0)]
    well = [(-9.0, -1.4), (-9.0, 15.0), (-28.0, 15.0), (-26.5, -4.5), (-19.5, -4.5), (-19.5, -1.4)]
    court(rim, [well], 32.0, 40.0)
    inner = [(14.6, -10.0), (14.9, 19.4), (-36.0, 20.4), (-35.8, 18.0), (-31.4, -8.8)]
    court(rim, [inner], 40.0, 41.4)
    p.append(part(s.box(-7.5, 13.5, -1.0, 18.5), 40.0, 42.6, 2.6, 'hipped'))
    # The merlons on the two sides that face the piazza.
    for i in range(12):
        a = 14.4 - i * 4.23
        p.append(part(s.box(a - 1.9, a + 0.6, -11.1, -9.9), 41.4, 43.2))
    for i in range(7):
        o = -6.5 + i * 4.2
        p.append(part(s.box(14.7, 15.9, o, o + 2.4), 41.4, 43.2))
    # The Tower of Arnolfo: it rises from the front, with its own overhanging gallery, a belfry and a small spire.
    p.append(part(s.box(-18.9, -8.0, -10.6, -1.7), 32.0, 65.0))
    p.append(part(s.box(-20.4, -6.5, -12.1, -0.2), 65.0, 74.0))
    p.append(part(s.box(-17.6, -9.3, -9.4, -2.9), 74.0, 83.5))
    p.append(part(s.box(-18.6, -8.3, -10.4, -1.9), 83.5, 87.5))
    p.append(part(s.box(-16.0, -10.9, -8.5, -3.8), 87.5, 94.0, 6.5, 'pyramidal'))
    # The lower crenellated part behind it, round the Cortile della Dogana.
    dogana = [(0.0, 20.8), (0.0, 30.5), (-24.0, 30.5), (-24.0, 21.0)]
    court([(14.5, 19.2), (17.3, 32.2), (-37.0, 34.5), (-39.1, 36.0), (-36.0, 20.6)], [dogana], 0, 31.0)
    court([(14.5, 19.2), (17.3, 32.2), (16.2, 32.2), (13.4, 19.2)], [], 31.0, 32.8)
    # The Salone dei Cinquecento: one long roof from the piazza side to the south, its gable showing to the north.
    p.append(part(s.ring([(17.3, 32.2), (22.4, 56.5), (-42.6, 57.0), (-39.1, 34.0)]), 0, 35.5, 4.5, 'gabled'))
    # The rear block to Via dei Leoni, round its own court.
    leoni = [(1.2, 82.4), (0.3, 61.0), (-15.5, 61.5), (-22.8, 77.4)]
    court([(22.4, 56.5), (26.9, 106.9), (-29.9, 95.0), (-55.5, 83.0), (-42.6, 56.5)], [leoni], 0, 28.0)
    p.append(part(s.ring([(22.4, 57.0), (26.9, 106.5), (2.6, 101.5), (0.6, 57.0)]), 28.0, 31.0, 3.0, 'hipped'))
    p.append(part(s.ring([(2.0, 83.5), (3.0, 101.6), (-29.8, 94.6), (-23.0, 78.5)]), 28.0, 31.0, 3.0, 'hipped'))
    p.append(part(s.ring([(-16.0, 57.0), (-23.5, 78.0), (-30.5, 94.0), (-55.0, 82.8), (-42.4, 57.0)]), 28.0, 31.0, 3.0, 'hipped'))
    o = [s.ring([(14.2, -9.6), (14.5, 19.2), (17.3, 32.2), (22.2, 55.2), (26.9, 106.9), (-29.9, 95.0), (-55.5, 83.0),
                 (-42.6, 56.3), (-39.4, 36.0), (-35.5, 17.9), (-30.9, -8.5)]),
         s.ring(michelozzo), s.ring(dogana), s.ring(leoni)]
    # Its mark: the crenellated block and the tower standing off its middle.
    mark = ['.....#.#...',
            '.....###...',
            '......#....',
            '......#....',
            '#.#.#.#.#.#',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.####.####.']
    # Seen from the piazza's north-west corner, the front and the north side together.
    return {'o': o, 'p': p, 'v': 135, 'g': mark}
