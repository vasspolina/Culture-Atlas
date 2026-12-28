"""Museo Municipal de Bellas Artes (library and museum), Calle Jose Murphy, Santa Cruz de Tenerife.

A long classical front facing the Plaza del Principe: a plain ground floor, above it a giant row of eleven half columns, in pairs beside the
door, under a heavy cornice; at the right end a plain bay. Behind it flat roofs round a court, the rest of the municipal block.
Plan: OpenStreetMap's outline; courts, roof steps and storeys (3, 2 and 1) from the national cadastre and the aerial (Esri).
Heights are estimated from street photographs against people beside the wall: ledge 4.6 m, top of the columns 10 m, cornice 12 m, good to
about 1 m; the back parts are set from their storeys (3 storeys 11.4 m, 2 storeys 8 m, 1 storey 4.6 m).
Left out: the busts, reliefs, flags, roof plant. The street falls a little to the north and is drawn level.
`along` runs north with the front (bearing 9.4), `out` runs east, from the pin the drawing was measured from.
"""


def draw(h):
    s = h.site(9.4, 28.468315, -16.249797)
    p = []
    L, C, T = 4.6, 10, 12
    # The front range: ground floor to the ledge, the wall behind the columns, the cornice over them
    corner = [(24.2, -7), (24, -8.2), (23.4, -8.8), (22.6, -9)]
    p.append(h.part(s.ring([(24, 3)] + corner + [(-15.6, -9), (-15.6, 4.6)]), 0, L))
    p.append(h.part(s.ring([(23.6, 3), (23.7, -6.6), (22.4, -8.1), (-15.6, -8.1), (-15.6, 4.6)]), L, C))
    p.append(h.part(s.ring([(24.2, 3), (24.5, -7), (24.2, -8.5), (23.5, -9.2), (22.6, -9.4), (-15.4, -9.4), (-15.4, 4.6)]), C, T))
    for a in (-14.6, -12.3, -7.6, -5.4, -1.5, 2.4, 6.3, 10.2, 14.1, 18, 21.9):
        p.append(h.part(s.circle(a, -8.3, .55, 10), L, C))
    # The plain bay at the south end
    p.append(h.part(s.box(-22.7, -15.4, -9, 4), 0, 11.2))
    # The return along the north street and the wings round the court
    p.append(h.part(s.ring([(17.2, 3), (24, 3), (23.1, 13.5), (16.5, 13.5)]), 0, 11.4))
    p.append(h.part(s.box(-15.6, -7.2, 4.6, 13.8), 0, 11.4))
    # The back of the block: the terrace, the lower yards
    p.append(h.part(s.ring([(23.2, 12.5), (22.1, 30.4), (12.8, 30.9), (12.5, 21.5), (-6.6, 22.4), (-7, 13.8)]), 0, 11.4))
    p.append(h.part(s.ring([(.2, 21.9), (.5, 31.4), (-2.7, 31.4), (-3, 22.2)]), 0, 11.4))
    p.append(h.part(s.ring([(12.6, 21.7), (12.8, 30.9), (.5, 31.4), (.2, 21.9)]), 0, 8.4))
    p.append(h.part(s.ring([(-21.5, 23.4), (-21.9, 13.9), (-7, 13.7), (-6.6, 22.7)]), 0, 8))
    p.append(h.part(s.ring([(-21.2, 32.3), (-21.5, 23.4), (-13.7, 23), (-13.4, 31.9)]), 0, 8))
    p.append(h.part(s.ring([(-13.4, 31.9), (-13.7, 23), (-3, 22.6), (-2.7, 31.4)]), 0, L))

    out = [(-22.7, -8.9), (22.6, -9.2), (23.5, -8.9), (24.2, -8.2), (24.3, -7.2), (22.1, 30.4), (-21.2, 32.3), (-22.2, 6.5), (-22.4, -1.3)]
    holes = [s.ring([(-7, 13.7), (16.5, 12.7), (17.1, 3.6), (-7.2, 4.6)]), s.box(-22, -15.6, 4, 13.9)]
    # The columned front: cornice, columns, ledge, ground floor with the door towards the right.
    mark = ['###########',
            '###########',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.###',
            '###########',
            '#.#.#.#.###',
            '#####.#####']
    return {'o': [s.ring(out)] + holes, 'p': p, 'v': 120, 'g': mark}
