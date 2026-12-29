"""Emil Schumacher Museum, Museumsplatz 1, Hagen (Lindemann Architekten, Mannheim, 2009; ruhr-tourismus.de): a concrete gallery block
inside a clear rectangular glass shell, with a lower glass foyer joining it to the Osthaus Museum, which is drawn in the same frame in
osthaus-museum-hagen.py.

Measured: plan from North Rhine-Westphalia's open building model (LoD2), heights from the state's 0.5 m surface model (glass shell 18.1 m,
foyer 10.4 m), roof light from the state aerial.
Seen: the street corner, both long sides, the foyer side, the group from the air.
Estimated: thickness of the roof edge and how far the roof light stands above the roof. The glass shell is drawn closed; the concrete
block and the stairs that show through it are not drawn.

`along` runs south-east (bearing 134) away from the Osthaus Museum, `out` runs south-west.
"""


def draw(h):
    s = h.site(134, 51.3560, 7.4732)
    b, r, part = s.box, s.ring, h.part
    shell = [(20.2, .6), (63.7, 1.2), (63.3, 23.9), (20.0, 23.2)]
    inner = [(20.8, 1.2), (63.1, 1.8), (62.7, 23.3), (20.6, 22.6)]
    p = [part(r([(12.6, .4), (20.2, .6), (20.0, 23.2), (12.6, 23.1)]), 0, 10.4),    # foyer
         part(r(shell), 0, 17.6), part(r(inner), 17.6, 17.9)]                       # glass shell and roof
    for i in range(4):                                                             # its open top edge
        j = (i + 1) % 4
        p.append(part(r([shell[i], shell[j], inner[j], inner[i]]), 17.6, 18.2))
    p.append(part(b(29, 56, 5.2, 20.2), 17.9, 18.1))                                # roof light
    mark = ['...........',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    o = [r([(12.6, .4), (63.7, 1.2), (63.3, 23.9), (12.6, 23.1)])]
    # From the street corner in the south: the long side runs left towards the Osthaus Museum.
    return {'o': o, 'p': p, 'v': 350, 'g': mark}
