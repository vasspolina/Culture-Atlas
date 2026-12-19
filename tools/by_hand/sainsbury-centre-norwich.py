"""Sainsbury Centre, University of East Anglia, Norwich (Norman Foster and Wendy Cheesman, Foster Associates, 1974-78;
the underground Crescent Wing, 1991).

The building is a single long shed. Steel trusses span about 34 m (Structurae, Norman Foster Foundation), and the walls
and roof are one deep latticework zone that holds the services. Both short ends are glass, set back behind the frame.
The Crescent Wing lies underground east of the shed. Above ground only its curved glazed front shows, cut into the
slope that falls toward the lake. A glazed footbridge on columns runs from the shed's north-east side to the raised
walkways of the Lasdun campus.

Sources: OpenStreetMap way 31469784 "Sainsbury Museum and Art Centre" (wikidata Q7400532), which matches the roof on
the Esri World Imagery aerial. The 1991 curved front is building way 130786603 and the bridge is footway way 31111262
(bridge=yes, layer 1). Both match the aerial. Photograph seen: Wikimedia Commons "Sainsbury Centre building with
rainbow.jpg", the glazed south-east end with the bridge at the right. Published: end-wall glass panels 7.3 m high
(Historic England list entry 1409810, as quoted), a span of 34 m, 36 bays. Taken from the mapped outline: 132.6 m by
37.8 m. Estimated from the photograph: the roof truss zone about 2.7 m deep over the glass, so the shed is 10.3 m high.
Also estimated: the end glass set back about 2.4 m (the depth of the frame's side posts), the bridge deck at about
4.3 m, and the Crescent Wing's front about 3.5 m above the ground outside it.

Frame: h.site(131.3) at the pin, which lies on the shed's middle line. `along` runs down the shed from the north-west
end (along -51.8) to the south-east end (80.7). `out` runs square to it, toward the south-west lawn. The north-east
side is at out -18.9 and the south-west side at 18.9.
"""
import math

A0, A1, O0, O1 = -51.8, 80.7, -18.9, 18.9     # the shed, from the mapped outline
TOP, GLASS, POST = 10.3, 7.6, 2.4              # roof height, top of the end glass, depth of the frame


def draw(h):
    s = h.site(131.3)
    part = h.part
    p = []
    # The clad body between the two glass ends.
    p.append(part(s.box(A0 + POST, A1 - POST, O0, O1), 0, TOP))
    # Each end: the frame stands proud of the recessed glass, a deep truss across the top and a post at each side.
    for a0, a1 in ((A0, A0 + POST), (A1 - POST, A1)):
        p.append(part(s.box(a0, a1, O0, O1), GLASS, TOP))
        p.append(part(s.box(a0, a1, O0, O0 + POST), 0, GLASS))
        p.append(part(s.box(a0, a1, O1 - POST, O1), 0, GLASS))
    # The footbridge from the north-east side to the campus walkways (OpenStreetMap way 31111262), and two columns.
    b0, b1 = (60.8, O0), (112.2, -68.8)
    da, do = b1[0] - b0[0], b1[1] - b0[1]
    L = math.hypot(da, do)
    na, no = -do / L * 1.75, da / L * 1.75
    p.append(part(s.ring([(b0[0] + na, b0[1] + no), (b1[0] + na, b1[1] + no), (b1[0] - na, b1[1] - no),
                          (b0[0] - na, b0[1] - no)]), 4.3, 5.6))
    for f in (0.33, 0.66):
        ca, co = b0[0] + da * f, b0[1] + do * f
        p.append(part(s.box(ca - 0.4, ca + 0.4, co - 0.4, co + 0.4), 0, 4.3))
    # The Crescent Wing's curved glazed front, the only part of it above ground (OpenStreetMap way 130786603).
    crescent = [(107.9, 47.0), (113.5, 41.3), (119.9, 34.3), (125.6, 26.6), (130.3, 18.0), (134.2, 8.7), (136.4, -0.5),
                (137.4, -9.5), (137.2, -18.2), (137.3, -25.7), (138.6, -25.6), (143.1, -25.6), (142.9, -15.1),
                (142.8, -6.9), (141.7, 0.7), (139.9, 8.8), (137.7, 15.5), (134.4, 23.1), (130.1, 30.6), (124.1, 38.0),
                (117.4, 45.3), (111.7, 51.1)]
    cring = s.ring(crescent)
    p.append(part(cring, 0, 3.5))
    # Its mark: the glazed end in its deep trussed frame.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # Seen from the lawn to the south-east, as in the photograph: the glass end, with the north-east side receding.
    return {'o': [s.box(A0, A1, O0, O1), cring], 'p': p, 'v': 285, 'g': mark}
