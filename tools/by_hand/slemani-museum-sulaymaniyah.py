"""Slemani Museum, Salim Street, Sulaymaniyah.

From two photographs of the entrance (Wikimedia Commons; 964media) and Esri's aerial view, so the rest
is known only from above. One long low storey, 28 by 60 m, flat, with two square light wells sunk in
its roof; in front of it, towards Salim Street, a lower block with the doors in a recess between two stone-faced
wings, under a deep canopy that carries the museum's name. That
the entrance is this north end is inferred: the outline has the recess there, and the sun stands behind the canopy.

Shape and sizes are OpenStreetMap's, which maps the building 6 m west and 9 m south of where the aerial view shows it
against the streets; it is set down here where the aerial view has it. The addition behind it, south, which
OpenStreetMap leaves out of the museum, is left out. Estimated: the hall 5.5 m high (from its shadow, beside a
four-storey building's in the same picture), the front block 4.7 m, the canopy 3.4 to 4.7 m (from the people under it).
`along` runs north towards Salim Street, 18.3 degrees east of north, from the pin; `out` runs east.
"""


def draw(h):
    s = h.site(18.3)
    part = h.part
    p = []
    a0, a1, o0, o1 = -19.0, 41.5, -11.0, 17.2
    wells = [(-8.0, 1.6), (22.8, 32.4)]
    w0, w1 = -1.4, 7.6
    H = 5.0
    # The hall, built round its two light wells.
    p.append(part(s.box(a0, a1, o0, w0), 0, H))
    p.append(part(s.box(a0, a1, w1, o1), 0, H))
    for b0, b1 in ((a0, wells[0][0]), (wells[0][1], wells[1][0]), (wells[1][1], a1)):
        p.append(part(s.box(b0, b1, w0, w1), 0, H))
    # The wall round the roof, and the kerbs of the wells.
    for b in ((a0, a1, o0, o0 + 0.4), (a0, a1, o1 - 0.4, o1), (a0, a0 + 0.4, o0, o1), (a1 - 0.4, a1, o0, o1)):
        p.append(part(s.box(*b), H, H + 0.5))
    for c0, c1 in wells:
        for b in ((c0 - 0.3, c1 + 0.3, w0 - 0.3, w0), (c0 - 0.3, c1 + 0.3, w1, w1 + 0.3), (c0 - 0.3, c0, w0, w1), (c1, c1 + 0.3, w0, w1)):
            p.append(part(s.box(*b), H, H + 0.35))
    # The front block: a middle part behind the doors, a wing on each side.
    p.append(part(s.box(a1, 57.4, -2.6, 7.4), 0, 4.7))
    p.append(part(s.box(46.0, 63.0, -8.5, -2.6), 0, 4.7))
    p.append(part(s.box(46.0, 61.2, 7.4, 17.2), 0, 4.7))
    # The doors' step and the canopy between the wings.
    p.append(part(s.box(57.4, 64.0, -2.6, 7.4), 0, 0.5))
    p.append(part(s.box(57.4, 63.6, -2.6, 7.4), 3.4, 4.75))
    p.append(part(s.box(63.6, 63.9, -2.8, 7.6), 3.3, 5.0))
    mark = ['###########',
            '#.........#',
            '#.#.#.#.#.#',
            '#.........#',
            '###########',
            '##.......##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    out = [(a0, o0), (a1, o0), (a1, -2.6), (46.0, -2.6), (46.0, -8.5), (63.0, -8.5), (63.0, -2.6), (57.4, -2.6), (57.4, 7.4),
           (61.2, 7.4), (61.2, o1), (46.0, o1), (46.0, 7.4), (a1, 7.4), (a1, o1), (a0, o1)]
    return {'o': [s.ring(out)], 'p': p, 'v': 215, 'g': mark}
