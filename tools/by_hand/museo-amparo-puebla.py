"""Museo Amparo, 2 Sur 708, Puebla: colonial buildings (the former Hospital de San Juan de Letrán and the houses beside
it) joined as a museum in 1991, remade by TEN Arquitectos (Enrique Norten), 2013.

Plan: TEN Arquitectos' roof plan (ArchDaily 341974, TEN_Nivel_3), fitted on Esri World Imagery at 24 corners (courts,
pavilion, street corner, auditorium) that agree within about 2 m. The plot is about 59 m along 2 Sur, up to the church
of San Juan de Letrán, whose nave and tiled dome on the 7 Oriente corner are not the museum, and wider behind it.
Heights: read at the scale bars of TEN's three sections, above the pavement of 2 Sur: roof terrace about 10.5 to 11 m
with its street parapet a metre higher, glass pavilion 15.3 m, rear ranges 8.3 to 9.4 m, auditorium block walls 11.2 m
round a low two-slope roof (which the aerial view also shows).
Photographs: Luis Gordoa from above 2 Sur (street front, plain parapet, pavilion set back) and on the terrace; the
pavilion under construction from two sides (one glass storey over the terrace, thin flat roof with an overhang);
Wikimedia Commons for the 2 Sur / 9 Oriente corner and a courtyard open to the sky. The corner house's small court has
a flat glass roof on cables; the three large courts are open.
Left out: the lift tower with the museum's sign in the sections (about 21 m), which no photograph or aerial view seen
shows; planters and trees. Estimated: the low rooms on 9 Oriente between the corner house and the auditorium, the
ranges round the 7 Oriente court (no section cuts them), and the ground, drawn level although it falls to the back.
`along` runs up 2 Sur from the 9 Oriente corner (OpenStreetMap's corner) towards 7 Oriente; `out` runs from 2 Sur into
the block, along 9 Oriente.
"""


def draw(h):
    s = h.site(28, 19.040638, -98.1988033)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, top, base=0):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    def ranges(a0, a1, o0, o1, court, front, rest):
        """Four flat-roofed ranges round an open court (a0, a1, o0, o1); `front` is the one nearest 2 Sur."""
        c0, c1, d0, d1 = court
        block(a0, a1, o0, d0, front)
        block(a0, a1, d1, o1, rest)
        block(a0, c0, d0, d1, rest)
        block(c1, a1, d0, d1, rest)

    # The corner house, its small court under a flat glass roof, and the rooms behind round an open court.
    ranges(0, 19.2, 0, 30, (5.7, 14.2, 10.7, 19.3), 11.0, 11.0)
    block(5.7, 14.2, 10.7, 19.3, 11.4)
    ranges(0, 19.2, 30, 48.3, (10.1, 18.3, 36.9, 47.5), 10.5, 10.5)
    # The long house on 2 Sur, whose roof is the terrace, and the terrace behind it.
    block(19.2, 33.9, 0, 5, 10.5)
    block(33.9, 58.7, 0, 12.8, 10.5)
    block(33.9, 55.2, 12.8, 18.8, 10.5)
    block(33.9, 51.2, 18.8, 46, 10.5)
    # The street parapets: 2 Sur, and the corner house's return on 9 Oriente.
    block(0, 19.2, 0, 0.7, 12.0, 11.0)
    block(0, 0.7, 0.7, 30, 12.0, 11.0)
    block(19.2, 58.7, 0, 0.7, 11.5, 10.5)
    # The terrace's two glazed roof lights, over the lobby and by the back wall.
    block(37.9, 45.7, 23.5, 36.8, 11.1, 10.5)
    block(34.4, 45.5, 41.0, 45.6, 11.1, 10.5)
    # TEN's glass hall, rising one storey over the terrace, and its thin overhanging roof.
    block(19.2, 33.9, 5, 46.8, 15.0)
    block(18.4, 34.7, 4.2, 47.6, 15.3, 15.0)
    # The first court, beside the church: the terrace closes its near side.
    block(55.2, 67, 12.8, 18.8, 10.9)
    block(64.3, 67, 18.8, 39.7, 10.9)
    block(51.2, 67, 39.7, 46, 10.9)
    # The two rear courts, side by side.
    ranges(26.2, 51.2, 47.6, 83.5, (31.4, 49.3, 53.5, 78.5), 8.3, 9.4)
    ranges(51.2, 83, 46, 83, (55.7, 71.3, 54.8, 76.8), 9.4, 9.4)
    # The back on 9 Oriente: low rooms, then the auditorium block, a two-slope roof inside higher walls.
    block(0, 26.2, 48.3, 55, 8.5)
    block(0, 26.2, 55, 65.7, 4.5)
    for o0, o1, falls in ((66.2, 74.6, 298), (74.6, 83.0, 118)):
        q = part(s.box(0.5, 25.7, o0, o1), 0, 9.7, 0.7, 'skillion')
        q[5] = falls
        p.append(q)
    for wall in ((0, 26.2, 65.7, 66.2), (0, 26.2, 83.0, 83.5), (0, 0.5, 66.2, 83.0), (25.7, 26.2, 66.2, 83.0)):
        block(*wall, 11.2)

    o = [s.at(a, b) for a, b in ((0, 0), (58.7, 0), (58.7, 12.8), (67, 12.8), (67, 46), (83, 46), (83, 83.2),
                                 (0, 83.5))]
    mark = [
        '...#####...',
        '...#...#...',
        '...#####...',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [o + [o[0]]], 'p': p, 'v': 80, 'g': mark}
