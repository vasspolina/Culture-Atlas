"""De Appel, Amsterdam: Tempel, Tolstraat 160, Diamantbuurt (L.C. van der Vlugt of Brinkman & Van der Vlugt, built
1926 to 1929 as the temple of the Theosofische Vereniging; later cinema, library and mosque; rijksmonument 5737).

The record is an exhibition organisation; by the organisation rule it is drawn as the building it occupies. De Appel
gives Tolstraat 160, 1074 VM as its address (deappel.nl, "Plan your visit", read December 2026), where it moved in early
2024 from the former school at Schipluidenlaan 12. The record's pin is on the Tempel.

The building is a quarter circle in plan. Two straight concrete walls meet at a right angle at the south, at a square
tower. From the tower a fan of green roof panels between ribs falls to a flat band behind the curved upper front, which
is a strip of windows. In front of that, lower, runs the curved entrance floor towards the square on the Tolstraat.
Both straight walls end at the front in a small block that stands forward of the curve.

Sources: OpenStreetMap way 44451354 ('Tempel / de Appel'), kept as the outline, the entrance floor included. Heights and
radii: the national laser survey AHN (surface model, 0.5 m grid, PDOK), above the ground at 0.5 m NAP: entrance floor
3.7 m; flat band and end blocks 7.7 m, its front at 23.7 m from the apex; the fan from 7.7 m at a radius of 18.6 m to
about 15.7 m at 3.3 m; tower and round lantern 16.7 to 17 m; two upright fins 18.1 m; low aisles behind the straight
walls 3.6 m. Checked against the PDOK aerial (the ribs at 52, 35 and 16 degrees west and 2 degrees east of north; the
end blocks) and Commons photographs: "2023 Tolstraat 160, Asd (2)" and "Voormalige tempel van de Theosofische
Vereniging", vooraanzicht and zijaanzicht (the front from the north), RCE 20021157 and 20021158 (the rear walls and the
tower from the south).
Estimated: the size and exact place of the fins and the width of the low aisles (about 1.6 m), read from the survey and
the aerial. The aisles are not in the mapped outline. The neighbouring buildings at 154-156 and 182 are not drawn.

Frame: the site sits at the right-angle apex; `along` runs north, `out` east. Arc angles are compass bearings from
the apex: the west side wall runs out on about 292 degrees (-68), the east one on about 21.
"""

LAT, LON = 52.352421, 4.906482   # the apex
A0, A1 = -67.9, 21.3             # the side walls, as bearings from the apex
RIBS = (A0, -52, -35, -16, 2, A1)
LOBBY, BAND, FAN, TOWER, FIN, AISLE = 3.7, 7.7, 15.7, 16.8, 18.1, 3.6


def draw(h):
    s = h.site(0, LAT, LON)
    P = h.part

    def ring(*east_north):
        return s.ring([(n, e) for e, n in east_north])

    def facet(b0, b1):
        """One panel of the fan: a plane that falls outwards from the tower to the flat band."""
        q = P(s.arc(0, 0, 3.3, 18.6, b0, b1, 1), BAND, FAN, FAN - BAND, 'skillion')
        q[5] = round((b0 + b1) / 2) % 360
        return q

    o = [[[4.9066252, 52.352631], [4.9065002, 52.3524351], [4.9065208, 52.35243], [4.9064978, 52.3523972],
          [4.9064457, 52.3524099], [4.9064542, 52.3524229], [4.9061327, 52.3525029], [4.9060898, 52.352565],
          [4.9061288, 52.3525747], [4.9061466, 52.3525675], [4.9061584, 52.3525767], [4.9061774, 52.3525898],
          [4.9061909, 52.352598], [4.906205, 52.3526059], [4.9062196, 52.3526134], [4.9062427, 52.3526238],
          [4.9062586, 52.3526302], [4.9062754, 52.3526364], [4.9063104, 52.3526322], [4.9063051, 52.3526397],
          [4.9063333, 52.3526472], [4.9063386, 52.3526397], [4.9063577, 52.352645], [4.9063602, 52.3526578],
          [4.9063812, 52.3526614], [4.9063996, 52.3526639], [4.9064276, 52.3526665], [4.9064461, 52.3526676],
          [4.9064647, 52.3526682], [4.9064833, 52.3526683], [4.9065019, 52.3526679], [4.9065297, 52.3526662],
          [4.9065342, 52.3526788], [4.9065849, 52.3526922], [4.9066252, 52.352631]]]
    parts = [
        # the entrance floor, over the whole outline
        P(o[0], 0, LOBBY),
        # the hall behind the curved strip of windows, up to the flat band
        P(s.arc(0, 0, 1.5, 23.7, A0, A1, 30), LOBBY, BAND),
        # the blocks at the front ends of the straight walls
        P(ring((-25.1, 13.1), (-22.3, 14.2), (-19.5, 12.8), (-23.8, 9.3)), LOBBY, BAND),
        P(ring((5.7, 25.7), (8.8, 26.6), (9.7, 25), (9.3, 22.4), (5.7, 23)), LOBBY, BAND),
        # the low aisles behind the straight walls
        P(ring((-22.6, 8.6), (-2.5, 0), (-3.1, -1.5), (-23.2, 7.1)), 0, AISLE),
        P(ring((2.4, 4.4), (8.9, 21), (10.4, 20.4), (3.9, 3.8)), 0, AISLE),
    ]
    parts += [facet(a, b) for a, b in zip(RIBS, RIBS[1:])]
    parts += [
        # the round lantern, the tower at the apex and its two fins
        P(s.arc(0, 0, 0.5, 3.3, A0, A1, 10), BAND, TOWER),
        P(ring((2.6, 1), (1.1, -2.6), (-2.5, -1.2), (-1, 2.4)), 0, TOWER),
        P(ring((0.7, 1.9), (1.3, 3.5), (1.8, 3.3), (1.2, 1.7)), TOWER, FIN),
        P(ring((-1.9, 0.6), (-3.4, 1.2), (-3.2, 1.7), (-1.7, 1.1)), BAND, FIN),
    ]
    # The mark: the fan under its two fins, the strip of windows, the entrance floor.
    g = ['....#.#....',
         '....###....',
         '...#.#.#...',
         '..#..#..#..',
         '.#...#...#.',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#...###...#',
         '#...###...#',
         '###########']
    # Seen from the square to the north-north-west, on the axis of the quarter circle.
    return {'o': o, 'p': parts, 'v': 157, 'g': g}
