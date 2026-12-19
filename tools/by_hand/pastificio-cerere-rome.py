"""Fondazione Pastificio Cerere, Via degli Ausoni 7, San Lorenzo, Rome (the Cerere semolina mill and pasta factory, 1905;
production ended about 1960; artists' studios from the 1970s; the foundation's seat since 2005).

Where it stands: the record's pin (41.8985, 12.5185) is about 170 m south-east of the building, a block away. The factory
fills the western half of the block between Via Tiburtina, Via degli Ausoni, Piazza dei Sanniti and Via dei Volsci: its
fronts are on Piazza dei Sanniti (scaffolded and wrapped with Agostino Iacurci's print for the 2021 restoration, Artribune),
Via Tiburtina and Via degli Ausoni (the 2010 facade works), and the restaurant Pastificio San Lorenzo is in its ground floor
at Via Tiburtina 196. OpenStreetMap maps it as two untagged buildings (way 369362613 on the piazza, relation 5488523 on the
Tiburtina corner, with a small light-well); there is no mapped file for this record, so their outlines were read from the
OpenStreetMap API and are used as the outline here.

Views seen: the restored corner on Piazza dei Sanniti with SEMOLERIA / CERERE / PASTIFICIO on its attic (Artribune, 2024):
five storeys under a heavy cornice and one above it, with a parapet; a drone view of the same front under the 2021
scaffold, with a lower wing under a red hipped roof running behind it up Via degli Ausoni and a block of about the same
height to its east; the arched gateway on Via degli Ausoni with CERERE over it (Artribune, 2013); the courtyard with its
stacked footbridges (Ministry of Culture, Luoghi del Contemporaneo); Esri aerial imagery, which shows red hipped roofs
along Via Tiburtina. No heights are published: all are estimated from storey counts (ground floor about 5 m, upper
factory floors about 4.3 m). The courtyard with the footbridges could not be placed on the mapped outlines and is not
drawn. No photograph or aerial view seen shows a chimney, so none is drawn.

`along` runs east along the Piazza dei Sanniti front from its corner with Via degli Ausoni; `out` runs square to it,
south, so the building lies at negative `out`; Via degli Ausoni runs from (0, 0) to (-31.7, -34.9), Via Tiburtina from
there to (-6.6, -58.2).
"""

# The two mapped buildings, [lon, lat] (OpenStreetMap way 369362613 and the outer way of relation 5488523).
PIAZZA = [[12.5170857, 41.8991576], [12.5170083, 41.8992401], [12.5170019, 41.8992368], [12.5167937, 41.8991331],
          [12.5167426, 41.8991896], [12.5167084, 41.8991724], [12.5167606, 41.8991143], [12.5167081, 41.8990879],
          [12.5166574, 41.8991467], [12.5166308, 41.8991333], [12.5166837, 41.8990741], [12.5165901, 41.8990265],
          [12.5165338, 41.8990845], [12.5164511, 41.8990428], [12.5165539, 41.8989322], [12.5168463, 41.8989027],
          [12.5171708, 41.8990667], [12.5170857, 41.8991576]]
TIBURTINA = [[12.5167426, 41.8991896], [12.5167979, 41.8992174], [12.5168995, 41.8992685], [12.5168669, 41.8993045],
             [12.5168911, 41.8993166], [12.5168852, 41.8993231], [12.516905, 41.899333], [12.5168815, 41.8993589],
             [12.5167334, 41.8992843], [12.516715, 41.8993081], [12.5165729, 41.8994574], [12.5165114, 41.8994256],
             [12.5162339, 41.899282], [12.5164511, 41.8990428], [12.5165338, 41.8990845], [12.5166308, 41.8991333],
             [12.5166574, 41.8991467], [12.5167084, 41.8991724], [12.5167426, 41.8991896]]


def draw(h):
    # The frame's origin is the mapped corner of Via degli Ausoni and Piazza dei Sanniti.
    s = h.site(98, 41.8989322, 12.5165539)
    part = h.part
    p = []
    # The factory block on the piazza: five storeys under the cornice, one above it, and the lettered parapet; its depth
    # runs back to the light-wells that OpenStreetMap cuts into the north side.
    tall = [(-10.1, -11.0), (0.0, 0.0), (24.5, -0.1), (30.0, -5.1), (8.5, -17.1), (1.5, -10.8), (-4.0, -16.6)]
    p.append(part(s.ring(tall), 0, 23.5))
    # The cornice line, a shallow band standing proud of both street fronts.
    p.append(part(s.ring([(-10.6, -10.6), (0.0, 0.6), (24.8, 0.5), (27.0, -1.5), (24.0, -0.6), (0.4, -0.5), (-9.6, -11.4)]), 18.2, 19.0))
    # Roof housings on the terrace (the stair head seen above the corner).
    p.append(part(s.box(9.0, 15.0, -9.0, -4.0), 23.5, 26.0))
    p.append(part(s.box(18.0, 22.0, -6.0, -3.0), 23.5, 25.0))
    # The rest of the mapped building, towards Via dei Volsci: about as high as the factory block in the drone view,
    # between the light-wells on its north side.
    east = [(30.0, -5.1), (48.6, -22.0), (40.2, -31.0), (32.6, -39.2), (32.1, -38.7), (16.6, -25.0), (11.6, -30.6),
            (9.0, -28.3), (14.2, -22.5), (10.3, -18.9), (5.2, -24.9), (3.2, -23.1), (8.5, -17.1)]
    p.append(part(s.ring(east), 0, 21.0))
    p.append(part(s.box(30.0, 36.0, -24.0, -18.0), 21.0, 23.5))
    # The lower wing behind it on Via degli Ausoni, four storeys under a red hipped roof; it stops at the small light-well.
    p.append(part(s.ring([(-10.1, -11.0), (-24.0, -26.4), (-18.1, -31.8), (-4.2, -16.4)]), 0, 20.0, 4.0, 'hipped'))
    # The Via Tiburtina corner, also under red hipped roofs in the aerial view.
    p.append(part(s.ring([(-31.7, -34.9), (-6.6, -58.2), (1.6, -49.4), (-24.0, -26.4)]), 0, 21.0, 4.0, 'hipped'))
    # The inner ranges round the light-well, between the street wings and the factory block, kept lower.
    inner = [(-4.2, -16.4), (3.2, -23.1), (5.2, -24.9), (9.0, -28.3), (11.6, -30.6), (15.7, -34.3), (23.2, -41.0),
             (20.0, -44.7), (21.8, -46.3), (21.2, -46.9), (22.6, -48.2), (20.3, -50.8), (9.3, -40.9), (7.4, -43.4),
             (1.6, -49.4), (-18.1, -31.8)]
    p.append(part(s.ring(inner), 0, 15.0))
    # Its mark: the lettered attic over the windowed factory front and the gateway arch.
    mark = ['###########',
            '#.........#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '####...####',
            '####...####']
    # Seen from Piazza dei Sanniti, as in the photograph of the lettered corner: the camera looks north-north-east.
    return {'o': [PIAZZA, TIBURTINA], 'p': p, 'v': 30, 'g': mark}
