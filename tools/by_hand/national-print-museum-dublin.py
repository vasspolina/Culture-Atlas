"""The National Print Museum, Dublin: the old garrison chapel of Beggars Bush Barracks, one plain gabled stone hall with a gabled porch, and a
glass cafe at its back.

Built in the mid 1860s (History Ireland). The entrance gable faces north-west, with the porch in its middle; against the other gable stands a
white conservatory with cut corners and a pointed glass roof, the cafe, joined by a narrow neck. Plan: OpenStreetMap's outlines of the chapel
and the cafe. Seen: the entrance gable, porch and long north-east side in a photograph of January 2016 (pilgrimagemedievalireland.com, a visit
to the museum; its signs are beside the door), the conservatory in an Irish Times photograph, the roofs in Esri's aerial of June 2025.
Measured on the 2016 photograph, whose camera was worked out from the corners of the mapped plan: eaves 5.4 m, ridge 9.3; porch 4.7 m wide
and 2 m deep, eaves 4.1, ridge 5.5. Estimated: the conservatory, 2.6 to 4.2 m, from its door. Left out: the chimney on the gable and the
kiosk in the yard.
`along` runs with the gable end (bearing 64.5), `out` south-east, from 53.33518 N, 6.23544 W.
"""


def draw(h):
    s = h.site(64.5, 53.33518, -6.23544)
    cafe = [(-3.6, 10.5), (7.6, 10.5), (7.6, 15.7), (6, 17.4), (-2.2, 17.4), (-3.6, 16)]
    p = []

    def gabled(a0, a1, o0, o1, eaves, ridge):           # a block with its ridge running with `out`
        m = (a0 + a1) / 2
        p.append(h.part(s.box(a0, a1, o0, o1), 0, eaves))
        for a in (a0, a1):
            p.append(s.slope(((a, o0), (a, o1)), ((m, o0), (m, o1)), eaves, ridge))
    gabled(-3.7, 10, -10.4, 9, 5.4, 9.3)                # chapel
    gabled(.8, 5.5, -12.4, -10.4, 4.1, 5.5)             # porch
    p.append(h.part(s.box(0.4, 6.6, 9, 10.5), 0, 2.6))  # neck and cafe
    p.append(h.part(s.ring(cafe), 0, 4.2, 1.6, 'pyramidal'))
    o = [(-3.7, -10.4), (.8, -10.4), (.8, -12.4), (5.5, -12.4), (5.5, -10.4), (10, -10.4), (10, 9), (6.6, 9), (6.6, 10.5), (7.6, 10.5), (7.6, 15.7),
         (6, 17.4), (-2.2, 17.4), (-3.6, 16), (-3.6, 10.5), (0.4, 10.5), (0.4, 9), (-3.7, 9)]
    # The entrance gable: round window over the porch and its door.
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '..###.###..',
            '.#########.',
            '#####.#####',
            '###.....###',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': [s.ring(o)], 'p': p, 'v': 190, 'g': mark}
