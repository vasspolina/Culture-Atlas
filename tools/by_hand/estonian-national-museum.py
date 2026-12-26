"""Estonian National Museum (Eesti Rahva Muuseum), Raadi, Tartu (Dorell Ghotmeh Tane, 2016).

A long glass wedge that carries on the line of the Soviet airfield's runway: the roof rises from the concrete at the
north-east end to the entrance at the south-west, where it runs out over a deep, slanted recess.

Sources: OpenStreetMap relation 6109929 for the footprint, the two courts and the recess (71 m wide; 356 m from the roof's
front edge to the ends of the two arms); an Esri World Imagery view from above, for the roof's front edge, which the mapped outline
leaves out; the architects' ground-floor plan and four photographs published by Inexhibit and ArchDaily (the entrance
front, its corner, the north-west side, an aerial). Published: the roof rises from 3 m to 14 m. Estimated: the slope of the
soffit over the entrance, from about 4 m at the doors. The dip where a pond passes under the building is left out: the
map's ground is flat.
`along` runs up the runway to the north-east (bearing 66.9); `out` runs to the south-east.
"""


def draw(h):
    s = h.site(66.9, 58.3958, 26.7464)
    A0, A1, O0, O1 = -180.0, 176.0, -35.6, 36.8
    p = []

    def z(a):
        return round(14 - 11 * (a - A0) / (A1 - A0), 2)

    def slab(ring, base=0):
        a = [q[0] for q in ring]
        p.append([[s.ring(ring)], base, z(min(a)), round(z(min(a)) - z(max(a)), 2), 'skillion', 66.9, 0])

    def box(a0, a1, o0, o1):
        slab([(a0, o0), (a1, o0), (a1, o1), (a0, o1)])

    K = -139.6                                       # the doors, at the inner end of the recess
    # The two glass walls that close on the doors: the south-eastern runs out to the roof's corner.
    slab([(K, 11.3), (K, O1), (A0, O1)])
    slab([(K, O0), (K, -7.3), (-160, O0)])
    # The roof over the recess, its soffit rising outwards.
    def north(a):
        return O0 if a <= -160 else O0 + (a + 160) / (K + 160) * (-7.3 - O0)
    def south(a):
        return O1 - (a - A0) / (K - A0) * (O1 - 11.3)
    cuts = [K, -145, -150, -155, -160, -165, -170, -175, A0]
    for i, (a1, a0) in enumerate(zip(cuts, cuts[1:])):
        slab([(a0, north(a0)), (a1, north(a1)), (a1, south(a1)), (a0, south(a0))], round(4.2 + 8.9 * i / 7, 2))
    # The body, round its two courts.
    box(K, -101.2, O0, O1)
    box(-101.2, -94, O0, -21.6)
    box(-101.2, -94, -8.2, O1)
    box(-94, -70, O0, -21.6)
    box(-94, -70, -8.2, 11.7)
    box(-94, -67, 21.3, O1)
    box(-70, -67, O0, 11.7)
    box(-67, 108.5, O0, O1)
    # The two arms either side of the goods yard, down to the runway.
    box(108.5, A1, O0, -13.6)
    box(108.5, 164.7, 13.7, O1)
    o = s.ring([(A0, O0), (A1, O0), (A1, -13.6), (108.5, -13.6), (108.5, 13.7), (164.7, 13.7), (164.7, O1), (A0, O1)])
    mark = ['###########',
            '###########',
            '#.#######.#',
            '#..#####..#',
            '#...###...#',
            '#....#....#',
            '###########']
    # Seen from the south-west: the entrance under its raised roof, the long side running away.
    return {'o': [o], 'p': p, 'v': 30, 'g': mark}
