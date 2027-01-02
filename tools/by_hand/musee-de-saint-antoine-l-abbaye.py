"""Musee de Saint-Antoine-l'Abbaye: the Noviciat of the abbey, 17th and 18th centuries (structurae), which has housed the
department's museum since 1980 (tourist office plan, 2026).

It is one length of the long four-storey range behind the abbey church. Drawn: from the party wall with the Maison de
l'Abbe to the end of the pavilion with the big pediment, where the museum's banner hangs beside the arched passage.
OpenStreetMap names this outline as the museum but stops it at the passage, in the middle of the pediment; the
pavilion is drawn whole (8 m more), since half a pediment would be wrong. Left out: the same range on both
sides (Maison de l'Abbe; the Professoir) and the tall wing of the Arche community. The museum also shows exhibitions in
the former stables on the Grande cour, a separate building that is not drawn.

Measured: outline from OpenStreetMap, roof heights, ridge and pediment from IGN's LiDAR HD, taken as absolute heights
less the forecourt on the church side (379.4 m): eaves 15.8, ridge 18, pediment 18.8 m. The ground behind is 2 m higher.
Scaled from a photograph of the front (gralon.net): the passage, 3 m wide and about 4.5 m high.
Left out: the carving in the pediment, chimneys, the ramp and its balustrade.

Frame: h.site(45) at 45.1766, 5.2164: `along` runs NE, away from the church, `out` SE along the front.
"""


def draw(h):
    s = h.site(45, 45.1766, 5.2164)
    P, r = h.part, s.ring

    def sl(edge, line, low, high, base=0):      # a block under one sloping roof, `low` at the edge, `high` at the line
        q = s.slope(edge, line, low, high)
        q[1] = base
        if line[0] == line[1]:
            q[0] = [r([*edge, line[0]])]
        return q
    f, m, k = -4.4, 2.9, 8.7        # church-side wall, ridge, back wall
    p = []
    for a, b, base in ((12.9, 57, 0), (57, 60.1, 4.5), (60.1, 65.6, 0)):
        p += [sl([(f, a), (f, b)], [(m, a), (m, b)], 15.8, 18, base), sl([(k, a), (k, b)], [(m, a), (m, b)], 15.7, 18, base)]
    # pediment: its ridge runs back into the main roof
    p += [sl([(f, 47.5), (m, 47.5)], [(f, 56.5), (m, 56.5)], 15.8, 18.8, 15.7),
          sl([(f, 65.5), (m, 65.5)], [(f, 56.5), (m, 56.5)], 15.8, 18.8, 15.7)]
    # the long plain front, the pediment and the passage
    return {'o': [r([(f, 12.9), (k, 12.9), (k, 65.6), (f, 65.6)])], 'p': p, 'v': 45, 'g': [
        '........#..',
        '......#####',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#..##',
        '########.##']}
