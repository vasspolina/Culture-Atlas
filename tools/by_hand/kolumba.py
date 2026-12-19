"""Kolumba, Kolumbastraße 4, Cologne (Peter Zumthor; competition 1997, built 2003-2007), over the ruins of St. Kolumba
and around Gottfried Böhm's chapel Madonna in den Trümmern (1950), which stands inside the excavation hall.

Sources: the photograph from the corner of Kolumbastraße and Brückenstraße (Wikimedia Commons, "Kolumba.jpg"); the
architect's plans, sections and west elevation as reproduced by ArchEyes; the published descriptions (nextroom,
Architectural Record): a three-storey block from which three towers rise, north, east and south, over an excavation
hall about 12 m high (its columns are 12 m, published). The footprint is OpenStreetMap's (way 23799547), which matches
the architect's ground plan: the north wing along Kolumbastraße, the walled garden east of it (open, not drawn), the
excavation hall in the south with the old church's apse on its east side, and the roofless ruin of the old sacristy
in the south-east corner (5 m in OpenStreetMap). Heights are estimates, scaled from the sections and the elevation
with the 12 m hall and the 54 m street front as rulers, and checked against people in the photograph: the south
tower over the chapel's street entrance 25.5 m, the set-back north tower 24 m, the wing's street wall 20.5 m, the
block over the hall 18 m, the east tower about 21 m. The chapel and the ruins inside are under the block and not drawn.
Positions are in metres from the pin: `along` runs north and `out` runs east (Kolumbastraße, the west front, runs
nearly due north).
"""


def draw(h):
    s = h.site(0)           # along = north, out = east
    part = h.part

    def ring(pts):          # pts as (east, north)
        return s.ring([(n, e) for e, n in pts])

    p = []
    # The block over the excavation hall, its walls rising unbroken from the ruins to the roof (filter brick below).
    hall = [(-2.2, -5.0), (12.7, -4.2), (26.5, -2.8), (35.9, -1.8), (36.4, -7.0), (36.9, -12.0), (38.5, -12.4),
            (42.8, -13.7), (43.1, -17.7), (42.6, -18.4), (38.6, -20.7), (37.1, -27.7), (35.0, -37.5), (20.0, -32.8),
            (12.0, -31.2), (3.6, -29.5), (-0.5, -28.8), (-0.8, -23.5), (-1.6, -16.8)]
    p.append(part(ring(hall), 0, 18.0))
    # The north wing along Kolumbastraße, with the entrance: its street wall at 20.5 m.
    wing = [(-2.2, -5.0), (12.7, -4.2), (12.1, 7.1), (11.5, 20.9), (11.4, 23.1), (7.0, 22.9), (7.1, 25.6),
            (-3.9, 25.1), (-2.3, -0.6)]
    p.append(part(ring(wing), 0, 20.5))
    # The north tower, set back from the street, running from the wing's north end over the hall's north edge.
    p.append(part(ring([(3.0, -12.0), (12.8, -12.0), (12.2, 7.0), (11.6, 22.0), (2.2, 22.0)]), 0, 24.0))
    # The south tower on the corner, over the chapel's entrance and the old church's Gothic portal.
    p.append(part(ring([(-1.6, -16.4), (12.6, -16.4), (12.0, -31.2), (3.6, -29.5), (-0.5, -28.8), (-0.8, -23.5)]), 0, 25.5))
    # The east tower, over the south-east of the hall, beside the old apse.
    p.append(part(ring([(23.0, -15.0), (38.0, -15.0), (38.6, -20.7), (37.1, -27.7), (35.6, -34.8), (23.0, -31.0)]), 0, 21.0))
    # The roofless ruin of the old sacristy, south-east corner: four walls 5 m high.
    sac = [(35.0, -37.5), (41.2, -39.8), (43.5, -28.9), (37.1, -27.7)]
    for i in range(4):
        (e0, n0), (e1, n1) = sac[i], sac[(i + 1) % 4]
        de, dn = e1 - e0, n1 - n0
        L = (de * de + dn * dn) ** 0.5
        ie, inn = -dn / L * 0.8, de / L * 0.8      # 0.8 m inwards (the ring runs anticlockwise)
        p.append(part(ring([(e0, n0), (e1, n1), (e1 + ie, n1 + inn), (e0 + ie, n0 + inn)]), 0, 5.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [(-0.8, -23.5), (-0.5, -28.8), (3.6, -29.5), (12.0, -31.2), (20.0, -32.8), (35.0, -37.5), (41.2, -39.8),
         (43.5, -28.9), (37.1, -27.7), (38.6, -20.7), (42.6, -18.4), (43.1, -17.7), (42.8, -13.7), (38.5, -12.4),
         (36.9, -12.0), (36.4, -7.0), (35.9, -1.8), (26.5, -2.8), (12.7, -4.2), (12.1, 7.1), (11.5, 20.9), (11.4, 23.1),
         (7.0, 22.9), (7.1, 25.6), (-3.9, 25.1), (-2.3, -0.6), (-1.6, -16.8)]
    # Its mark: the corner as in the photograph, the south tower with its window band between the lower wings.
    mark = ['...#####...',
            '...#...#...',
            '...#####...',
            '...#####...',
            '.#.#####...',
            '##########.',
            '###########',
            '##.#.#.#.##',
            '###########',
            '#.###.#####',
            '#.###.#####']
    # Seen from the corner of Kolumbastraße and Brückenstraße: the camera looks north-east at both fronts.
    return {'o': [ring(o)], 'p': p, 'v': 45, 'g': mark}
