"""MASP, Museu de Arte de São Paulo Assis Chateaubriand, Avenida Paulista 1578 (Lina Bo Bardi; engineer José Carlos de
Figueiredo Ferraz; built 1957-1968).

From the aerial view over Avenida Paulista on Wikimedia Commons ("Vista aérea de la Avenida Paulista de São Paulo 05.jpg")
and the view across the free span from its northwest end ("Vão Livre do MASP 01.jpg"), with the figures in the
building's Wikipedia articles: a glazed concrete box of two gallery floors hung from two red frames, each two pillars
and a deep beam that runs over the roof, leaving a free span of 74 m between the pillars and 8 m clear under the box.
Published: the 74 m span and the 8 m clearance; the 24.75 m overall height is OpenStreetMap's (the top of the beams).
Estimated from the photographs: the box's top at 20.5 m, the beams 4 m above the roof and running 1.5 m down into it,
the transverse roof ribs (1.1 m high, about every 4.7 m), and the glazed lobby under the northwest end.
The box (71.4 m by 30 m) and the four pillars (3.0 m by 2.8 m, outside the box's two ends, under the beams) are
OpenStreetMap's outline, which is right. The low wing under the belvedere stands below the level of the avenue and is
left out. `along` runs down Avenida Paulista from the northwest end of the box (corner 0 of the outline) to the
southeast; `out` runs away from the avenue, from the box's northeast face (out = 0) to its southwest face (out = 30).
The record's pin is across the avenue, about 45 m northeast of the box's middle.
"""


def draw(h):
    o = h.mapped['o']
    c0 = o[0][0]
    s = h.site(133.806, c0[1], c0[0])
    part = h.part
    L, W = 71.4, 30.0             # the box
    under, roof, top = 8.0, 20.5, 24.75
    p = []
    # The box: two gallery floors, glass between concrete bands, 8 m over the plaza.
    p.append(part(s.box(0, L, 0, W), under, roof))
    # The two red frames: a pillar outside each end of the box and a deep beam over the roof joining them.
    for o0, o1 in ((5.1, 7.9), (23.0, 25.9)):
        p.append(part(s.box(-3.0, 0, o0, o1), 0, top))
        p.append(part(s.box(L, L + 3.1, o0, o1), 0, top))
        p.append(part(s.box(-3.0, L + 3.1, o0, o1), roof - 1.5, top))
    # The roof's transverse ribs, across the box between and beyond the beams.
    a = 2.4
    while a < L - 1:
        p.append(part(s.box(a, a + 0.8, 0.6, W - 0.6), roof, roof + 1.1))
        a += 4.7
    # Under the northwest end: the glazed lobby with the stair up into the box; the rest of the span is open.
    p.append(part(s.box(-1.0, 8.0, 6.0, 24.0), 0, 4.5))
    # Its mark on the map: the long face from the avenue, the box hung between two pillars under the beam.
    mark = ['###########',
            '#.#######.#',
            '#.#######.#',
            '#.#######.#',
            '#.........#',
            '#.........#',
            '#.........#',
            '#.........#']
    # Seen from Avenida Paulista: the camera looks southwest at the long northeast face.
    return {'o': o, 'p': p, 'v': 220, 'g': mark}
